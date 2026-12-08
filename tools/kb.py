#!/usr/bin/env python3
"""kb.py - công cụ quản lý kho tri thức bản vẽ nội thất TTTA.

Lệnh:
  validate              Kiểm frontmatter mọi bản ghi và luật theo schema/vocab.yaml
  index                 Tạo exports/index.json, exports/index.csv, docs/INDEX.md
  examples              Xuất exports/examples/<bo_nao>.jsonl (định dạng qc-finding,
                        dùng làm examples.jsonl cho các skill ai-*)
  candidates            Liệt kê dạng lỗi đủ ngưỡng để rút luật (skill qc-rut-luat)
  sync-rules <rules.yaml>
                        Chép danh sách mã luật của tool vào schema/rules-index.json
  import-phan-hoi <file.jsonl>... [--thu]
                        Nhập phản hồi QC của tool thành bản ghi PH (bỏ qua dòng đã nhập)
  bundle [--out dist]   Đóng gói kb.zip + manifest.json cho tool QC tải về
  new <loai> "<tiêu đề>" [--du-an MSCT]
                        Tạo bản ghi mới từ template, tự cấp ID

Chạy từ gốc repo hoặc bất kỳ đâu: python tools/kb.py validate
Yêu cầu: Python 3.9+, PyYAML (pip install -r tools/requirements.txt)
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Thiếu PyYAML: pip install -r tools/requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
VOCAB_PATH = ROOT / "schema" / "vocab.yaml"
KNOWLEDGE = ROOT / "knowledge"
RULES = ROOT / "rules"
EXPORTS = ROOT / "exports"
TEMPLATES = ROOT / "templates"
RULES_INDEX = ROOT / "schema" / "rules-index.json"

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)

COMMON_REQUIRED = [
    "id", "loai", "tieu_de", "trang_thai", "bo_mon", "hang_muc", "giai_doan",
    "muc", "vai", "bo_nao", "mo_ta_loi", "nguon",
]
EXTRA_REQUIRED = {
    "comment-qltk": ["noi_dung_goc", "vi_tri", "trang_thai_xu_ly"],
    "checklist": ["cau_hoi"],
    "tieu-chuan": ["van_ban", "dieu_khoan"],
    "phan-hoi-qc": ["vi_tri", "danh_gia"],
}
# Phản hồi từ tool không mang giai đoạn
OPTIONAL_BY_TYPE = {"phan-hoi-qc": {"giai_doan", "bo_mon"}}
LIST_FIELDS = ["bo_mon", "hang_muc", "giai_doan", "ma_to", "can_cu", "anh",
               "luat_lien_quan", "tags"]
RULE_FUNCS = {"sheet_has_text", "sheet_forbids_text", "tag_has_definition",
              "red_short_codes_defined", "material_tags_defined"}
# Chỉ lesson và comment là "lần gặp lỗi thật"; tiêu chuẩn/checklist không tính vào cụm
OCCURRENCE_TYPES = {"lesson", "comment-qltk", "phan-hoi-qc"}
BO_NAO_SRC = {"ai-vatlieu": "AI-Vật liệu", "ai-pccc": "AI-PCCC",
              "ai-giacong": "AI-Gia công", "ai-y-do": "AI-Ý đồ"}


# ---------------------------------------------------------------- tiện ích
def load_vocab() -> dict:
    with VOCAB_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def slugify(text: str, maxlen: int = 60) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:maxlen].rstrip("-") or "ban-ghi"


def to_jsonable(v):
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()
    if isinstance(v, dict):
        return {k: to_jsonable(x) for k, x in v.items()}
    if isinstance(v, list):
        return [to_jsonable(x) for x in v]
    return v


def as_list(v):
    if v is None or v == "":
        return []
    return v if isinstance(v, list) else [v]


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


class Record:
    def __init__(self, path: Path, meta: dict, body: str):
        self.path, self.meta, self.body = path, meta, body

    @property
    def id(self) -> str:
        return str(self.meta.get("id", ""))


def read_records() -> tuple[list[Record], list[str]]:
    recs, errs = [], []
    for p in sorted(KNOWLEDGE.rglob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        text = p.read_text(encoding="utf-8")
        m = FM_RE.match(text)
        if not m:
            errs.append(f"{rel(p)}: không có frontmatter YAML (--- ... ---)")
            continue
        try:
            meta = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            errs.append(f"{rel(p)}: YAML lỗi: {e}")
            continue
        if not isinstance(meta, dict):
            errs.append(f"{rel(p)}: frontmatter phải là mapping")
            continue
        recs.append(Record(p, meta, m.group(2)))
    return recs, errs


def read_rules() -> tuple[list[tuple[Path, dict]], list[str]]:
    out, errs = [], []
    for p in sorted(RULES.rglob("*.y*ml")) + sorted(RULES.rglob("*.json")):
        try:
            text = p.read_text(encoding="utf-8")
            data = json.loads(text) if p.suffix == ".json" else yaml.safe_load(text)
        except Exception as e:  # noqa: BLE001
            errs.append(f"{rel(p)}: không đọc được: {e}")
            continue
        if data:
            out.append((p, data))
    return out, errs


def load_rules_index() -> dict:
    if not RULES_INDEX.exists():
        return {}
    return {r["id"]: r for r in json.loads(RULES_INDEX.read_text(encoding="utf-8"))["luat"]}


# ---------------------------------------------------------------- validate
def validate_record(r: Record, vocab: dict) -> list[str]:
    e, m, where = [], r.meta, rel(r.path)
    loai = m.get("loai")
    for k in COMMON_REQUIRED + EXTRA_REQUIRED.get(loai, []):
        if k in OPTIONAL_BY_TYPE.get(loai, set()):
            continue
        if m.get(k) in (None, "", []):
            e.append(f"{where}: thiếu trường bắt buộc '{k}'")
    if loai not in vocab["loai"]:
        e.append(f"{where}: loai '{loai}' không có trong vocab")
        return e
    spec = vocab["loai"][loai]
    if not re.fullmatch(rf"{spec['prefix']}-\d{{4}}", r.id):
        e.append(f"{where}: id '{r.id}' phải dạng {spec['prefix']}-0000")
    if not r.path.name.startswith(r.id + "-") and r.path.stem != r.id:
        e.append(f"{where}: tên file phải bắt đầu bằng id '{r.id}-'")
    if not rel(r.path).startswith(spec["thu_muc"] + "/"):
        e.append(f"{where}: loai {loai} phải nằm trong {spec['thu_muc']}/")

    for k in LIST_FIELDS:
        if k in m and m[k] is not None and not isinstance(m[k], list):
            e.append(f"{where}: '{k}' phải là danh sách [..]")

    def check_enum(field, allowed, multi=False):
        vals = as_list(m.get(field)) if multi else [m.get(field)]
        for v in vals:
            if v in (None, ""):
                continue
            if v not in allowed:
                e.append(f"{where}: {field} = '{v}' không hợp lệ (cho phép: {', '.join(map(str, allowed))})")

    check_enum("trang_thai", vocab["trang_thai"])
    check_enum("bo_mon", vocab["bo_mon"], multi=True)
    check_enum("hang_muc", vocab["hang_muc"], multi=True)
    check_enum("giai_doan", vocab["giai_doan"], multi=True)
    check_enum("muc", list(vocab["muc"]))
    check_enum("vai", vocab["vai"])
    check_enum("bo_nao", vocab["bo_nao"])
    check_enum("kiem_tu_dong", vocab["kiem_tu_dong"])
    check_enum("nhom", vocab["nhom"])
    check_enum("danh_gia", vocab["danh_gia"])
    if loai in ("comment-qltk", "phan-hoi-qc"):
        check_enum("trang_thai_xu_ly", vocab["trang_thai_xu_ly"])
    hl = m.get("hieu_luc_tu")
    if hl not in (None, "") and not isinstance(hl, dt.date):
        e.append(f"{where}: hieu_luc_tu '{hl}' phải là ngày YYYY-MM-DD")

    for t in as_list(m.get("ma_to")):
        if not re.fullmatch(vocab["ma_to_regex"], str(t)):
            e.append(f"{where}: ma_to '{t}' sai dạng (ví dụ \"104\", \"305.2\", \"108A\"); nhớ để trong ngoặc kép")
    dl = m.get("dang_loi")
    if dl and not re.fullmatch(vocab["dang_loi_regex"], str(dl)):
        e.append(f"{where}: dang_loi '{dl}' phải dạng nhom.ten-ngan (viết thường, không dấu)")
    if m.get("kiem_tu_dong") in ("co-the", "can-ai") and m.get("trang_thai") == "da-duyet" and not dl:
        e.append(f"{where}: bản ghi đã duyệt có thể tự động hoá cần 'dang_loi' để gom cụm rút luật")

    nguon = m.get("nguon")
    if isinstance(nguon, dict):
        check_val = nguon.get("loai")
        if check_val and check_val not in vocab["nguon_loai"]:
            e.append(f"{where}: nguon.loai '{check_val}' không hợp lệ")
    elif nguon is not None:
        e.append(f"{where}: 'nguon' phải là mapping (loai, du_an, nguoi, ngay, file)")

    for img in as_list(m.get("anh")):
        if not (ROOT / str(img)).exists():
            e.append(f"{where}: ảnh '{img}' không tồn tại")
    return e


def validate_rule(p: Path, d: dict, known_ids: set[str], vocab: dict) -> list[str]:
    e, where = [], rel(p)
    if not isinstance(d, dict):
        return [f"{where}: phải là mapping"]
    if d.get("hop_dong") != "rut-luat/v1":
        e.append(f"{where}: hop_dong phải là 'rut-luat/v1'")
    for k in ("bo_nao", "dang"):
        if not d.get(k):
            e.append(f"{where}: thiếu '{k}'")
    if d.get("dang") and not re.fullmatch(vocab["dang_loi_regex"], str(d["dang"])):
        e.append(f"{where}: dang '{d['dang']}' sai dạng")
    if "khong_rut_duoc" in d:
        return e
    luat = d.get("luat")
    if not isinstance(luat, dict):
        return e + [f"{where}: thiếu khối 'luat' (hoặc 'khong_rut_duoc')"]
    for k in ("ten", "kiem", "can_cu", "vai", "sua", "tham_so"):
        if luat.get(k) in (None, "", {}):
            e.append(f"{where}: luat thiếu '{k}'")
    if luat.get("kiem") and luat["kiem"] not in RULE_FUNCS:
        e.append(f"{where}: luat.kiem '{luat['kiem']}' không phải hàm ghép được của tool")
    if luat.get("vai") and luat["vai"] not in vocab["vai"]:
        e.append(f"{where}: luat.vai '{luat['vai']}' không hợp lệ")
    for k in ("id", "muc", "trang_thai", "nguon"):
        if k in luat:
            e.append(f"{where}: luat không được tự đặt '{k}' (tool tự đặt)")
    for key, val in (luat.get("tham_so") or {}).items():
        if key.startswith("mau") and isinstance(val, str):
            try:
                re.compile(val)
            except re.error as ex:
                e.append(f"{where}: regex tham_so.{key} lỗi: {ex}")
    for rid in as_list(d.get("tu_ban_ghi")):
        if rid not in known_ids:
            e.append(f"{where}: tu_ban_ghi '{rid}' không tìm thấy trong knowledge/")
    return e


def cmd_validate(_args) -> int:
    vocab = load_vocab()
    recs, errs = read_records()
    ids = defaultdict(list)
    for r in recs:
        errs += validate_record(r, vocab)
        ids[r.id].append(rel(r.path))
    for i, paths in ids.items():
        if len(paths) > 1:
            errs.append(f"id trùng '{i}': {', '.join(paths)}")
    rules, rerrs = read_rules()
    errs += rerrs
    known = set(ids)
    for p, d in rules:
        errs += validate_rule(p, d, known, vocab)
    rule_names = {Path(p).stem for p, _ in rules}
    tool_ids = set(load_rules_index())
    for r in recs:
        for lid in as_list(r.meta.get("luat_lien_quan")):
            if str(lid) in tool_ids or any(str(lid) in n for n in rule_names):
                continue
            msg = f"{rel(r.path)}: luat_lien_quan '{lid}' không có trong rules/ hay schema/rules-index.json"
            if tool_ids:
                errs.append(msg)
            else:
                print("  cảnh báo:", msg, "(chưa chạy sync-rules)")
    if errs:
        print(f"LỖI ({len(errs)}):")
        for x in errs:
            print("  -", x)
        return 1
    print(f"OK: {len(recs)} bản ghi, {len(rules)} luật hợp lệ.")
    return 0


# ---------------------------------------------------------------- index
INDEX_COLS = ["id", "loai", "tieu_de", "trang_thai", "bo_mon", "hang_muc", "giai_doan",
              "ma_to", "muc", "vai", "nhom", "bo_nao", "dang_loi", "kiem_tu_dong", "du_an", "path"]


def flat(r: Record) -> dict:
    m = r.meta
    nguon = m.get("nguon") if isinstance(m.get("nguon"), dict) else {}
    return {
        "id": r.id, "loai": m.get("loai"), "tieu_de": m.get("tieu_de"),
        "trang_thai": m.get("trang_thai"),
        "bo_mon": as_list(m.get("bo_mon")), "hang_muc": as_list(m.get("hang_muc")),
        "giai_doan": as_list(m.get("giai_doan")),
        "ma_to": [str(x) for x in as_list(m.get("ma_to"))],
        "muc": m.get("muc"), "vai": m.get("vai"), "nhom": m.get("nhom") or "",
        "bo_nao": m.get("bo_nao"),
        "dang_loi": m.get("dang_loi") or "", "kiem_tu_dong": m.get("kiem_tu_dong"),
        "du_an": nguon.get("du_an") or "", "path": rel(r.path),
    }


def cmd_index(_args) -> int:
    vocab = load_vocab()
    recs, errs = read_records()
    if errs:
        print("\n".join(errs))
        return 1
    rows = [flat(r) for r in recs]
    EXPORTS.mkdir(exist_ok=True)
    full = [{**to_jsonable(r.meta), "path": rel(r.path), "noi_dung": r.body.strip()} for r in recs]
    (EXPORTS / "index.json").write_text(
        json.dumps({"tao_luc": dt.date.today().isoformat(), "so_ban_ghi": len(full),
                    "ban_ghi": full}, ensure_ascii=False, indent=2), encoding="utf-8")
    with (EXPORTS / "index.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=INDEX_COLS, lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: "; ".join(v) if isinstance(v, list) else v for k, v in row.items()})

    lines = ["# Mục lục kho tri thức", "",
             f"_Tự sinh bởi `python tools/kb.py index` ngày {dt.date.today():%d/%m/%Y}. Không sửa tay._", "",
             f"Tổng: **{len(rows)}** bản ghi.", ""]
    by_muc = defaultdict(int)
    for row in rows:
        by_muc[row["muc"]] += 1
    lines.append("| Mức | Số bản ghi |")
    lines.append("|---|---|")
    for k, name in vocab["muc"].items():
        lines.append(f"| {k} – {name} | {by_muc.get(k, 0)} |")
    lines.append("")
    for loai, spec in vocab["loai"].items():
        sub = [x for x in rows if x["loai"] == loai]
        lines += [f"## {spec['mo_ta']} ({len(sub)})", ""]
        if not sub:
            lines += ["_Chưa có._", ""]
            continue
        lines += ["| ID | Tiêu đề | Hạng mục | Giai đoạn | Tờ | Mức | Vai | Bộ não | Trạng thái |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for x in sub:
            link = "../" + x["path"]
            lines.append(
                f"| [{x['id']}]({link}) | {x['tieu_de']} | {', '.join(x['hang_muc'])} | "
                f"{', '.join(x['giai_doan'])} | {', '.join(x['ma_to'])} | {x['muc']} | {x['vai']} | "
                f"{x['bo_nao']} | {x['trang_thai']} |")
        lines.append("")
    (ROOT / "docs" / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Đã ghi exports/index.json, exports/index.csv, docs/INDEX.md ({len(rows)} bản ghi).")
    return 0


# ---------------------------------------------------------------- examples
def cmd_examples(args) -> int:
    recs, errs = read_records()
    if errs:
        print("\n".join(errs))
        return 1
    out_dir = EXPORTS / "examples"
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.jsonl"):  # xoá bản cũ để không lẫn ví dụ nháp
        old.unlink()
    groups = defaultdict(list)
    for r in recs:
        m = r.meta
        if m.get("bo_nao") not in BO_NAO_SRC or m.get("loai") not in OCCURRENCE_TYPES:
            continue
        if m.get("trang_thai") != "da-duyet" and not args.ca_nhap:
            continue
        if m.get("danh_gia"):
            verdict = "sai" if m["danh_gia"] == "khong_phai_loi" else "dung"
        else:
            verdict = "sai" if m.get("trang_thai_xu_ly") == "Không phải lỗi" else "dung"
        nguon = m.get("nguon") or {}
        loc = m.get("vi_tri") or " · ".join(str(t) for t in as_list(m.get("ma_to")))
        issue = str(m.get("mo_ta_loi", "")).strip()
        groups[m["bo_nao"]].append({
            "n": f"A{len(groups[m['bo_nao']]) + 1}",
            "sev": "KN" if m.get("muc") == "KN" else "LR",  # AI chỉ được LR/KN
            "src": BO_NAO_SRC[m["bo_nao"]],
            "conf": "cao",
            "ref": None,
            "loc": loc,
            "issue": issue if issue.startswith("[AI]") else f"[AI] {issue}",
            "basis": "; ".join(map(str, as_list(m.get("can_cu")))) or "Kinh nghiệm TTTA",
            "fix": str(m.get("cach_sua", "")),
            "role": m.get("vai"),
            "status": "Mở",
            "x": 0, "y": 0, "w": 0, "h": 0,
            "verdict": verdict,
            "why": f"{r.id} · {m.get('dang_loi', '')} · nguồn {nguon.get('loai', '')} "
                   f"{nguon.get('du_an', '')} {to_jsonable(nguon.get('ngay', ''))}".strip(),
        })
    for bo_nao, items in groups.items():
        p = out_dir / f"{bo_nao}.jsonl"
        p.write_text("\n".join(json.dumps(i, ensure_ascii=False) for i in items) + "\n", encoding="utf-8")
        print(f"{rel(p)}: {len(items)} ví dụ")
    if not groups:
        print("Chưa có bản ghi đã duyệt nào gán bộ não ai-* (dùng --ca-nhap để xuất cả bản nháp).")
    return 0


# ---------------------------------------------------------------- candidates
def cmd_candidates(args) -> int:
    recs, errs = read_records()
    if errs:
        print("\n".join(errs))
        return 1
    clusters = defaultdict(list)
    for r in recs:
        m = r.meta
        if m.get("loai") in OCCURRENCE_TYPES and m.get("dang_loi") \
                and m.get("trang_thai") != "loai-bo" \
                and m.get("kiem_tu_dong") in ("co-the", "can-ai"):
            clusters[(m.get("bo_nao"), m["dang_loi"])].append(r)
    lines = ["# Ứng viên rút luật QC", "",
             f"_Ngưỡng: ≥ {args.min} bản ghi và ≥ {args.min_du_an} dự án. "
             f"Tự sinh bởi `python tools/kb.py candidates` ngày {dt.date.today():%d/%m/%Y}._", "",
             "Dạng lỗi đạt ngưỡng: gửi các bản ghi này cho skill **qc-rut-luat** để viết nháp luật, "
             "lưu kết quả vào `rules/drafts/`.", "",
             "| Bộ não | Dạng lỗi | Bản ghi | Dự án | Đạt | Kiểm tự động | ID |",
             "|---|---|---|---|---|---|---|"]
    found = 0
    for (bo_nao, dang), rs in sorted(clusters.items(), key=lambda kv: -len(kv[1])):
        du_an = {(r.meta.get("nguon") or {}).get("du_an") for r in rs} - {None, ""}
        ok = len(rs) >= args.min and len(du_an) >= args.min_du_an
        found += ok
        kinds = sorted({str(r.meta.get("kiem_tu_dong")) for r in rs})
        lines.append(f"| {bo_nao} | `{dang}` | {len(rs)} | {len(du_an)} | {'✅' if ok else '—'} | "
                     f"{', '.join(kinds)} | {', '.join(r.id for r in rs)} |")
    # Nguồn ④: luật cứng bị người QC đánh giá khác "Đúng"
    idx = load_rules_index()
    per_rule = defaultdict(lambda: defaultdict(int))
    for r in recs:
        m = r.meta
        if m.get("loai") == "phan-hoi-qc" and m.get("bo_nao") == "luat-cung":
            for lid in as_list(m.get("luat_lien_quan")) or ["?"]:
                per_rule[lid][m.get("danh_gia")] += 1
    if per_rule:
        lines += ["", "## Luật cứng bị báo sai hoặc sai mức (nguồn ④)", "",
                  "Luật có nhiều `khong_phai_loi`: xem lại ngưỡng hoặc thêm ngoại lệ. "
                  "Nhiều `sai_muc`: xem lại `muc` trong rules.yaml.", "",
                  "| Luật | Tên | Đúng | Sai mức | Sai vị trí | Không phải lỗi |",
                  "|---|---|---|---|---|---|"]
        def bad(kv):
            return -(kv[1]["khong_phai_loi"] * 2 + kv[1]["sai_muc"] + kv[1]["sai_vi_tri"])
        for lid, c in sorted(per_rule.items(), key=bad):
            ten = idx.get(lid, {}).get("ten", "")
            lines.append(f"| {lid} | {ten} | {c['dung']} | {c['sai_muc']} | {c['sai_vi_tri']} | {c['khong_phai_loi']} |")
    EXPORTS.mkdir(exist_ok=True)
    (EXPORTS / "ung-vien-rut-luat.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[2:]))
    print(f"\n{found} dạng lỗi đạt ngưỡng. Đã ghi exports/ung-vien-rut-luat.md")
    return 0


# ---------------------------------------------------------------- sync-rules
def cmd_sync_rules(args) -> int:
    src = Path(args.rules_yaml)
    data = yaml.safe_load(src.read_text(encoding="utf-8"))
    luat = []
    for l in data.get("luat", []):
        luat.append({k: to_jsonable(l.get(k)) for k in
                     ("id", "ten", "nhom", "muc", "vai", "kiem", "giai_doan", "hieu_luc_tu",
                      "trang_thai", "can_du_lieu", "nguon") if l.get(k) not in (None, "", [])})
    out = {"nguon": "ttta_qc/rules/rules.yaml", "phien_ban": data.get("phien_ban"),
           "so_tay": data.get("so_tay"), "dong_bo_luc": dt.date.today().isoformat(), "luat": luat}
    RULES_INDEX.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    cho = sum(1 for l in luat if l.get("trang_thai") == "cho_du_lieu")
    vocab_nhom = set(load_vocab()["nhom"])
    moi = sorted({l.get("nhom") for l in luat} - vocab_nhom - {None})
    print(f"Đã ghi {rel(RULES_INDEX)}: rules.yaml {out['phien_ban']}, {len(luat)} luật ({cho} chờ dữ liệu).")
    if moi:
        print("  Nhóm mới chưa có trong vocab.yaml, cần thêm:", ", ".join(moi))
    return 0


# ---------------------------------------------------------------- import-phan-hoi
NHOM_HANG_MUC = {"Khung tên": "khung-ten", "Mã tờ · danh mục": "bia-danh-muc", "Mã hoá": "ky-hieu-quy-uoc",
                 "Ký hiệu": "ky-hieu-quy-uoc", "Revision": "revision", "Kích thước": "kich-thuoc",
                 "Định vị · tham chiếu": "dinh-vi", "Cửa · PCCC": "cua"}
DANH_GIA_XU_LY = {"khong_phai_loi": "Không phải lỗi"}


def _yaml_dump(meta: dict) -> str:
    return yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=1000)


def cmd_import_phan_hoi(args) -> int:
    vocab = load_vocab()
    idx = load_rules_index()
    recs, errs = read_records()
    if errs:
        print("\n".join(errs))
        return 1
    da_co = {(r.meta.get("nguon") or {}).get("ma_phan_hoi"): r for r in recs
             if r.meta.get("loai") == "phan-hoi-qc"}
    spec = vocab["loai"]["phan-hoi-qc"]
    nums = [int(r.id.split("-")[1]) for r in recs if re.fullmatch(r"PH-\d{4}", r.id)]
    nxt = max(nums) + 1 if nums else 1
    # Tool ghi mỗi lần bấm một dòng: gom theo (dự án, run, tờ, số), giữ đánh giá mới nhất
    moi_nhat: dict[str, dict] = {}
    for f in args.files:
        for line in Path(f).read_text(encoding="utf-8-sig").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            ma = f"{row.get('du_an')}|{row.get('run')}|{row.get('to')}|{row.get('n')}"
            if ma not in moi_nhat or str(row.get("luc", "")) >= str(moi_nhat[ma].get("luc", "")):
                moi_nhat[ma] = row
    them = bo = sua = 0
    for ma, row in moi_nhat.items():
            if ma in da_co:
                r = da_co[ma]
                ng = r.meta.get("nguon") or {}
                if str(row.get("luc", "")) > str(ng.get("luc", "")) and \
                        row.get("danh_gia") != r.meta.get("danh_gia"):
                    r.meta["danh_gia"] = row.get("danh_gia")
                    r.meta["muc_moi"] = row.get("muc_moi")
                    r.meta["trang_thai_xu_ly"] = DANH_GIA_XU_LY.get(row.get("danh_gia"), "Mở")
                    ng["luc"] = row.get("luc")
                    if not args.thu:
                        r.path.write_text("---\n" + _yaml_dump(r.meta) + "---\n" + r.body, encoding="utf-8")
                    sua += 1
                else:
                    bo += 1
                continue
            src = str(row.get("src") or "")
            rule_id = src[5:] if src.startswith("RULE-") else ""
            rinfo = idx.get(rule_id, {})
            bo_nao = row.get("bo_nao") or "luat-cung"
            if bo_nao not in vocab["bo_nao"]:
                bo_nao = "qc-ban-ve-ttta"
            nhom = rinfo.get("nhom") or ""
            dang = row.get("dang") or (f"luat.{rule_id.lower()}" if rule_id else "")
            muc_goc = row.get("muc")
            muc = row.get("muc_moi") or muc_goc
            if muc not in vocab["muc"]:
                muc = "LR"
            vai = rinfo.get("vai") if rinfo.get("vai") in vocab["vai"] else "KTV"
            van_de = str(row.get("van_de") or "").strip()
            ngay = str(row.get("luc") or "")[:10] or dt.date.today().isoformat()
            new_id = f"PH-{nxt:04d}"
            nxt += 1
            meta = {
                "id": new_id, "loai": "phan-hoi-qc",
                "tieu_de": (van_de[:110] + "…") if len(van_de) > 110 else van_de,
                "trang_thai": "nhap",
                "hang_muc": [NHOM_HANG_MUC.get(nhom, "khac")],
                "ma_to": [], "vi_tri": row.get("vi_tri") or row.get("to") or "",
                "muc": muc, "vai": vai, "nhom": nhom or None, "bo_nao": bo_nao,
                "dang_loi": dang or None,
                "kiem_tu_dong": "da-co-luat" if rule_id else "can-ai",
                "danh_gia": row.get("danh_gia"),
                "muc_goc": muc_goc, "muc_moi": row.get("muc_moi"),
                "trang_thai_xu_ly": DANH_GIA_XU_LY.get(row.get("danh_gia"), "Mở"),
                "mo_ta_loi": van_de, "cach_sua": row.get("de_xuat") or "",
                "can_cu": [row["can_cu"]] if row.get("can_cu") else [],
                "nguon": {"loai": "qc-noi-bo", "du_an": row.get("du_an") or "",
                          "run": row.get("run") or "", "to": row.get("to") or "",
                          "ban_tool": row.get("ban") or "", "ngay": ngay,
                          "file": row.get("file") or "", "luc": row.get("luc") or "",
                          "ma_phan_hoi": ma},
                "anh": [], "luat_lien_quan": [rule_id] if rule_id else [], "tags": [],
            }
            meta = {k: v for k, v in meta.items() if v is not None}
            folder = ROOT / spec["thu_muc"] / slugify(str(row.get("du_an") or "khac")).upper()
            path = folder / f"{new_id}-{slugify(van_de or 'phan-hoi')}.md"
            body = f"\n## Ghi chú của người QC\n{row.get('ghi_chu') or '_Không có._'}\n"
            if args.thu:
                print("  +", rel(path), "·", row.get("danh_gia"), "·", rule_id or bo_nao)
            else:
                folder.mkdir(parents=True, exist_ok=True)
                path.write_text("---\n" + _yaml_dump(meta) + "---\n" + body, encoding="utf-8")
            them += 1
    print(f"{'(thử) ' if args.thu else ''}Thêm {them}, cập nhật {sua} (đánh giá đổi), "
          f"bỏ qua {bo} phản hồi đã có.")
    return 0


# ---------------------------------------------------------------- bundle
def cmd_bundle(args) -> int:
    """Gói cho tool QC: chỉ bản ghi đã duyệt, luật đã duyệt, ví dụ ai-*, vocab."""
    import hashlib
    import subprocess
    import zipfile

    recs, errs = read_records()
    if errs:
        print("\n".join(errs))
        return 1
    rc = cmd_examples(argparse.Namespace(ca_nhap=False))
    if rc:
        return rc
    approved = [r for r in recs if r.meta.get("trang_thai") == "da-duyet"]
    out = Path(args.out)
    if not out.is_absolute():
        out = ROOT / out
    out.mkdir(parents=True, exist_ok=True)
    try:
        commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        commit = ""
    knowledge = [{**to_jsonable(r.meta), "path": rel(r.path), "noi_dung": r.body.strip()}
                 for r in approved]
    zpath = out / "kb.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("knowledge.json", json.dumps(knowledge, ensure_ascii=False, indent=2))
        z.write(VOCAB_PATH, "vocab.yaml")
        for p in sorted((EXPORTS / "examples").glob("*.jsonl")):
            z.write(p, f"examples/{p.name}")
        for p in sorted((RULES / "learned").glob("*.y*ml")):
            z.write(p, f"rules/{p.name}")
    manifest = {
        "schema": "ttta-kb/v1",
        "tao_luc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "commit": commit,
        "so_ban_ghi": len(knowledge),
        "so_luat": len(list((RULES / "learned").glob("*.y*ml"))),
        "sha256": hashlib.sha256(zpath.read_bytes()).hexdigest(),
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                                       encoding="utf-8")
    print(f"Đã đóng gói {rel(zpath) if zpath.is_relative_to(ROOT) else zpath}: "
          f"{manifest['so_ban_ghi']} bản ghi đã duyệt, {manifest['so_luat']} luật.")
    return 0


# ---------------------------------------------------------------- new
def cmd_new(args) -> int:
    vocab = load_vocab()
    if args.loai not in vocab["loai"]:
        print(f"loai phải là một trong: {', '.join(vocab['loai'])}")
        return 1
    spec = vocab["loai"][args.loai]
    recs, _ = read_records()
    nums = [int(r.id.split("-")[1]) for r in recs
            if re.fullmatch(rf"{spec['prefix']}-\d{{4}}", r.id)]
    new_id = f"{spec['prefix']}-{(max(nums) + 1 if nums else 1):04d}"
    folder = ROOT / spec["thu_muc"]
    if args.loai == "comment-qltk" and args.du_an:
        folder = folder / slugify(args.du_an).upper()
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{new_id}-{slugify(args.tieu_de)}.md"
    tpl = (TEMPLATES / f"{args.loai}.md").read_text(encoding="utf-8")
    tpl = re.sub(r"^id: \S+", f"id: {new_id}", tpl, count=1, flags=re.M)
    tieu_de = args.tieu_de.replace('"', "'")
    tpl = re.sub(r'^tieu_de: ".*"', f'tieu_de: "{tieu_de}"', tpl, count=1, flags=re.M)
    tpl = re.sub(r"ngay: \d{4}-\d{2}-\d{2}", f"ngay: {dt.date.today().isoformat()}", tpl)
    if args.du_an:
        tpl = re.sub(r'du_an: "[^"]*"', f'du_an: "{args.du_an}"', tpl, count=1)
    path.write_text(tpl, encoding="utf-8")
    print(rel(path))
    return 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Quản lý kho tri thức bản vẽ TTTA")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate").set_defaults(fn=cmd_validate)
    sub.add_parser("index").set_defaults(fn=cmd_index)
    p = sub.add_parser("examples")
    p.add_argument("--ca-nhap", action="store_true", help="xuất cả bản ghi chưa duyệt")
    p.set_defaults(fn=cmd_examples)
    p = sub.add_parser("candidates")
    p.add_argument("--min", type=int, default=3, help="số bản ghi tối thiểu (mặc định 3)")
    p.add_argument("--min-du-an", type=int, default=2, help="số dự án tối thiểu (mặc định 2)")
    p.set_defaults(fn=cmd_candidates)
    p = sub.add_parser("sync-rules")
    p.add_argument("rules_yaml")
    p.set_defaults(fn=cmd_sync_rules)
    p = sub.add_parser("import-phan-hoi")
    p.add_argument("files", nargs="+")
    p.add_argument("--thu", action="store_true", help="chỉ in, không ghi file")
    p.set_defaults(fn=cmd_import_phan_hoi)
    p = sub.add_parser("bundle")
    p.add_argument("--out", default="dist")
    p.set_defaults(fn=cmd_bundle)
    p = sub.add_parser("new")
    p.add_argument("loai")
    p.add_argument("tieu_de")
    p.add_argument("--du-an", default="")
    p.set_defaults(fn=cmd_new)
    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())

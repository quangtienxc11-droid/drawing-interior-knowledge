#!/usr/bin/env python3
"""Xuất kho tri thức ra trang tra cứu tĩnh: <out>/data.json + ảnh + index.html (từ tools/viewer.html)."""
from __future__ import annotations

import json
import os
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb  # noqa: E402

out = Path(sys.argv[1] if len(sys.argv) > 1 else "dist-viewer")
if not out.is_absolute():
    out = kb.ROOT / out
(out / "img").mkdir(parents=True, exist_ok=True)
vocab = kb.load_vocab()
recs, errs = kb.read_records()
if errs:
    sys.exit("\n".join(errs))

def pick(m, keys):
    return {k: kb.to_jsonable(m.get(k)) for k in keys if m.get(k) not in (None, "", [])}

KEYS = ["id", "loai", "tieu_de", "trang_thai", "bo_mon", "hang_muc", "giai_doan", "ma_to", "loai_ban_ve", "muc", "vai",
        "nhom", "bo_nao", "dang_loi", "kiem_tu_dong", "kiem_bang", "mo_ta_loi", "cach_sua", "can_cu", "luat_lien_quan",
        "vi_tri", "danh_gia", "van_ban", "dieu_khoan", "trich_dan", "cau_hoi", "trang_thai_xu_ly"]
cm_by_dl = defaultdict(list)
for r in recs:
    if r.meta.get("loai") in ("comment-qltk", "phan-hoi-qc") and r.meta.get("dang_loi"):
        cm_by_dl[r.meta["dang_loi"]].append(r)

items, comments = [], []
for r in recs:
    m = r.meta
    if m.get("loai") == "comment-qltk":
        ng = m.get("nguon") or {}
        comments.append([r.id, m.get("mo_ta_loi", ""), ng.get("du_an", ""), m.get("vi_tri", ""),
                         m.get("dang_loi") or "", ng.get("nguoi", ""), ng.get("file", ""),
                         ",".join(kb.as_list(m.get("loai_ban_ve"))), m.get("kiem_bang") or ""])
        continue
    d = pick(m, KEYS)
    imgs = []
    for p in kb.as_list(m.get("anh")):
        src = kb.ROOT / p
        if src.exists():
            shutil.copyfile(src, out / "img" / src.name)
            imgs.append("img/" + src.name)
    d["anh"] = imgs
    if m.get("loai") == "lesson" and m.get("dang_loi"):
        cs = cm_by_dl.get(m["dang_loi"], [])
        d["dem"] = len(cs)
        d["du_an"] = Counter((c.meta.get("nguon") or {}).get("du_an") for c in cs).most_common()
    if m.get("loai") in ("tieu-chuan", "checklist"):
        ps = set()
        for a, b in re.findall(r"tr\.\s*(\d+)(?:\s*[–-]\s*(\d+))?", str(m.get("dieu_khoan", ""))):
            ps |= set(range(int(a), int(b or a) + 1))
        if ps:
            d["trang"] = sorted(ps)
    if m.get("loai") == "phan-hoi-qc":
        d["du_an"] = (m.get("nguon") or {}).get("du_an")
    items.append(d)

# Sổ tay TTTA (PDF gốc không vào git): SOTAY_PDF=<đường dẫn> để kèm ảnh từng trang + PDF vào trang tra cứu
sotay = None
pdf = os.environ.get("SOTAY_PDF")
if pdf and Path(pdf).exists():
    import pypdfium2 as pdfium
    (out / "sotay").mkdir(exist_ok=True)
    doc = pdfium.PdfDocument(pdf)
    for i in range(len(doc)):
        dst = out / "sotay" / f"p{i + 1}.jpg"
        if not dst.exists():
            pg = doc[i]
            pg.render(scale=1800 / pg.get_width()).to_pil().convert("RGB").save(dst, quality=78, optimize=True)
    shutil.copyfile(pdf, out / "sotay" / "SoTay_TTTA.pdf")
    sotay = {"so_trang": len(doc), "pdf": "sotay/SoTay_TTTA.pdf"}

idx = kb.load_rules_index()
data = {
    "muc": vocab["muc"], "items": items, "sotay": sotay,
    "lbv": {k: v["ten"] for k, v in vocab.get("loai_ban_ve", {}).items()},
    "kb": vocab.get("kiem_bang", {}),
    "dl": {k: v.get("ten", "") for k, v in kb.load_dang_loi().items()}, "comments": comments,
    "rules": {"phien_ban": json.loads(kb.RULES_INDEX.read_text(encoding="utf-8")).get("phien_ban") if idx else "",
              "so_luat": len(idx), "cho": sum(1 for v in idx.values() if v.get("trang_thai") == "cho_du_lieu")},
}
(out / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
shutil.copyfile(kb.ROOT / "tools" / "viewer.html", out / "index.html")
print(f"{out}: {len(items)} bản ghi, {len(comments)} comment, {len(list((out / 'img').iterdir()))} ảnh")

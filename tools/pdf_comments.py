#!/usr/bin/env python3
"""Trích comment markup (Bluebeam/Acrobat) từ PDF bản vẽ đã được QLTK check.

Dùng:
  python tools/pdf_comments.py <file.pdf>... --msct 8395 [--out raw/_trich] [--anh]

Mỗi PDF cho ra <out>/<tên-file>.jsonl, mỗi dòng một comment có chữ:
  file, trang, ma_to (đọc từ chữ trên trang), tac_gia, loai_annot, noi_dung, rect, ngay,
  co_nghia (False với comment chỉ là số đo / dấu ?), anh (đường dẫn ảnh cắt nếu --anh)
Ảnh cắt vùng quanh comment (cần pypdfium2) lưu ở <out>/anh/.
Kết quả là dữ liệu thô để người hoặc AI phân loại trước khi tạo bản ghi CMT.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader

# Mã tờ hay gặp: 09-1131, D-17.03, F1-LB.101, B1.A.104, A-101 …
MA_TO_RE = re.compile(r"\b(?:[A-Z0-9]{1,3}[-.][A-Z0-9]{1,3}[.-]\d{2,3}(?:\.\d+)?|\d{2}-\d{4}|[A-Z]{1,2}-\d{2}\.\d{2})\b")
VO_NGHIA_RE = re.compile(r"^[\s?!.,:;\-+x×*/0-9()]*$")
BO_QUA_TAC_GIA = {"AutoCAD SHX Text"}


def doc_ma_to(text: str) -> str:
    found = MA_TO_RE.findall(text or "")
    return found[-1] if found else ""


_CACHE: dict = {}


def cat_anh(pdf_path: Path, trang: int, rect, out: Path, pad: float = 60) -> str:
    """Cắt ảnh vùng quanh rect (toạ độ PDF), xử lý trang xoay và mediabox lệch gốc."""
    try:
        import pypdfium2 as pdfium
    except ImportError:
        return ""
    key = (str(pdf_path), trang)
    if key not in _CACHE:
        _CACHE.clear()
        doc = pdfium.PdfDocument(str(pdf_path))
        page = doc[trang - 1]
        scale = 1.5
        _CACHE[key] = (page.render(scale=scale).to_pil(), page.get_mediabox(), page.get_rotation(), scale)
    img, (mx0, my0, mx1, my1), rot, sc = _CACHE[key]
    x1, y1, x2, y2 = [float(v) for v in rect]
    pts = [(x1 - pad, y1 - pad), (x2 + pad, y2 + pad)]

    def tf(x, y):
        if rot == 90:
            return (y - my0) * sc, (x - mx0) * sc
        if rot == 180:
            return (mx1 - x) * sc, (y - my0) * sc
        if rot == 270:
            return (my1 - y) * sc, (mx1 - x) * sc
        return (x - mx0) * sc, (my1 - y) * sc
    (ax, ay), (bx, by) = tf(*pts[0]), tf(*pts[1])
    W, H = img.size
    box = (max(0, int(min(ax, bx))), max(0, int(min(ay, by))),
           min(W, int(max(ax, bx))), min(H, int(max(ay, by))))
    if box[2] - box[0] < 5 or box[3] - box[1] < 5:
        return ""
    out.parent.mkdir(parents=True, exist_ok=True)
    img.crop(box).save(out)
    return out.as_posix()


GIAI_DOAN_RE = [("CD", r"THI CÔNG|SHOP DRAWING|CONSTRUCTION"), ("DD", r"KỸ THUẬT|DESIGN DEVELOPMENT"),
                ("SD", r"SƠ PHÁC|CONCEPT|SCHEMATIC|Ý TƯỞNG")]


def doc_giai_doan(text: str) -> str:
    t = (text or "").upper()
    for gd, pat in GIAI_DOAN_RE:
        if re.search(pat, t):
            return gd
    return ""


def _chu_trang(pdf: Path, r: PdfReader, i: int) -> str:
    """Chữ trên trang i (đếm từ 1). Ưu tiên pdfium (nhanh hơn pypdf nhiều lần trên bản vẽ)."""
    try:
        import pypdfium2 as pdfium
        doc = _CACHE.get(("doc", str(pdf)))
        if doc is None:
            doc = _CACHE[("doc", str(pdf))] = pdfium.PdfDocument(str(pdf))
        return doc[i - 1].get_textpage().get_text_range() or ""
    except Exception:  # noqa: BLE001
        try:
            return r.pages[i - 1].extract_text() or ""
        except Exception:  # noqa: BLE001
            return ""


def trich(pdf: Path, msct: str, out_dir: Path, anh: bool) -> list[dict]:
    r = PdfReader(str(pdf))
    rows = []
    giai_doan = doc_giai_doan(_chu_trang(pdf, r, 1))
    for i, page in enumerate(r.pages, 1):
        annots = page.get("/Annots") or []
        if not annots:
            continue
        ma_to = doc_ma_to(_chu_trang(pdf, r, i))
        for k, ref in enumerate(annots):
            a = ref.get_object()
            st = str(a.get("/Subtype", ""))
            if st in ("/Popup", "/Link"):
                continue
            noi_dung = str(a.get("/Contents") or "").replace("\r", "\n").strip()
            tac_gia = str(a.get("/T") or "")
            if not noi_dung or tac_gia in BO_QUA_TAC_GIA:
                continue
            rect = [round(float(v), 1) for v in a.get("/Rect", [0, 0, 0, 0])]
            row = {
                "file": pdf.name, "msct": msct, "giai_doan": giai_doan, "trang": i, "ma_to": ma_to,
                "tac_gia": tac_gia, "loai_annot": st.lstrip("/"),
                "noi_dung": re.sub(r"[ \t]+", " ", noi_dung),
                "rect": rect, "ngay": str(a.get("/M") or "")[2:10],
                "co_nghia": not VO_NGHIA_RE.match(noi_dung) and len(re.findall(r"[^\W\d_]", noi_dung)) >= 4,
            }
            if anh and row["co_nghia"]:
                row["anh"] = cat_anh(pdf, i, rect, out_dir / "anh" / f"{pdf.stem}_p{i}_{k}.png")
            row["stt"] = k
            rows.append(row)
    return rows


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", nargs="+")
    ap.add_argument("--msct", default="")
    ap.add_argument("--out", default="raw/_trich")
    ap.add_argument("--anh", action="store_true", help="cắt ảnh vùng comment (cần pypdfium2)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for f in a.pdf:
        p = Path(f)
        rows = trich(p, a.msct, out, a.anh)
        (out / f"{p.stem}.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        n = sum(r["co_nghia"] for r in rows)
        print(f"{p.name}: {len(rows)} comment, {n} có nội dung")
    return 0


if __name__ == "__main__":
    sys.exit(main())

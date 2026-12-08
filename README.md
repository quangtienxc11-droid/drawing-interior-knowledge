# Kho tri thức bản vẽ nội thất TTTA

Nơi gom **lesson learned, kinh nghiệm, comment của QLTK, tiêu chuẩn và checklist kiểm bản vẽ** thành bản ghi có cấu trúc, để:

1. Đội vẽ (KTS, KTV) tra cứu lỗi hay gặp trước khi trình.
2. Người QC dùng làm căn cứ khi rà soát theo DES-03-13 / PL01 / PL02.
3. **Tool QC bản vẽ** dùng làm dữ liệu: ví dụ few-shot cho các bộ não AI (`ai-vatlieu`, `ai-pccc`, `ai-giacong`, `ai-y-do`) và nguồn để rút luật cứng qua skill `qc-rut-luat`.

Mỗi bản ghi là **một file Markdown có frontmatter YAML**: người đọc được, Git so sánh được, máy đọc được.

## Cấu trúc thư mục

```
.
├── knowledge/                 # DỮ LIỆU CHÍNH – mỗi file là một bản ghi
│   ├── lessons/               # LL-xxxx  lesson learned, kinh nghiệm
│   ├── comments-qltk/<MSCT>/  # CMT-xxxx comment QLTK/CĐT, chia theo dự án
│   ├── checklists/            # CL-xxxx  từng mục kiểm (câu hỏi Có/Không)
│   ├── standards/             # STD-xxxx điều khoản DES-03-13, PL01, PL02, QCVN, TCVN
│   └── phan-hoi-qc/<MSCT>/    # PH-xxxx  phản hồi người QC trên tool (nhập từ phan-hoi/*.jsonl)
├── rules/
│   ├── drafts/                # luật nháp do qc-rut-luat viết (hợp đồng rut-luat/v1)
│   └── learned/               # luật đã chạy bóng và được duyệt
├── raw/                       # file nguồn thô (PDF comment, Excel checklist…) – KHÔNG đẩy lên Git
│   └── MANIFEST.csv           # danh sách file nguồn + nơi lưu gốc (Drive/ACC/NAS)
├── assets/images/             # ảnh cắt minh hoạ lỗi, đặt tên <ID>_<n>.png
├── templates/                 # mẫu cho từng loại bản ghi và luật
├── schema/vocab.yaml          # từ điển giá trị hợp lệ (bộ môn, hạng mục, mức, vai…)
├── tools/kb.py                # kiểm schema, tạo mục lục, xuất dữ liệu cho tool QC
├── exports/                   # file tự sinh: index.json/csv, examples/*.jsonl, ứng viên rút luật
└── docs/                      # hướng dẫn, mục lục INDEX.md (tự sinh)
```

## Bắt đầu nhanh

```bash
pip install -r tools/requirements.txt

# Tạo bản ghi mới (tự cấp ID, điền ngày)
python tools/kb.py new lesson "Cửa chống cháy phải có xác nhận NCC trước khi phát hành CD"
python tools/kb.py new comment-qltk "Thiếu dim tổng tủ J-301" --du-an 2601

# Sau khi sửa: kiểm và làm lại mục lục
python tools/kb.py validate
python tools/kb.py index

# Dữ liệu cho tool QC
python tools/kb.py examples        # exports/examples/<bo_nao>.jsonl (chỉ bản ghi đã duyệt)
python tools/kb.py candidates      # dạng lỗi lặp ≥3 lần, ≥2 dự án → gửi qc-rut-luat
```

Mục lục đầy đủ: [docs/INDEX.md](docs/INDEX.md). Giải thích từng trường: [docs/schema.md](docs/schema.md). Quy trình nhập liệu và duyệt: [docs/quy-trinh.md](docs/quy-trinh.md).

## Liên kết với tool QC và các skill

| Trường trong bản ghi | Dùng ở đâu |
|---|---|
| `muc` (NT/CS/LR/KN/NP), `vai` | Khớp `sev`, `role` trong `qc.json` / `qc-finding.schema.json` |
| `bo_nao` + `dang_loi` | Khoá gom cụm lỗi, giống `(bộ não, dạng lỗi)` của vòng tự học `qc-rut-luat` |
| `kiem_tu_dong` | `co-the` = đọc được từ chữ/mã/khung tên → ứng viên luật cứng; `can-ai` = cần bộ não AI |
| `exports/examples/ai-*.jsonl` | Chép vào `examples.jsonl` của skill bộ não tương ứng (định dạng qc-finding, đã kiểm schema) |
| `rules/*.yaml` | Định dạng `ket-qua.json` của hợp đồng `rut-luat/v1`, nhập bằng **Luật học được › Nhập nháp** |

## Nối với tool QC (ttta_qc + add-in Open PDF Studio)

Repo đứng **trước cổng kiểm 6 điều**: nó là kho nguồn ②–⑥, còn add-in vẫn chạy offline và chỉ đọc `rules.yaml`.

```bash
TOOL="D:/OneDrive/Máy tính/TTTA QC"
# 1. Đồng bộ mã luật của tool (để luat_lien_quan được kiểm, báo cáo có tên luật)
python tools/kb.py sync-rules "$TOOL/ttta_qc_reader/ttta_qc/rules/rules.yaml"
# 2. Nhập phản hồi người QC (mỗi lần bấm một dòng; tool giữ đánh giá mới nhất, không nhập trùng)
python tools/kb.py import-phan-hoi "$TOOL"/ops-addin/phan-hoi/*.jsonl
# 3. Xem luật cứng bị báo sai / sai mức (nguồn ④) và dạng lỗi đủ ngưỡng rút luật (nguồn ③)
python tools/kb.py candidates
```

| Nguồn trên sơ đồ | Trong repo |
|---|---|
| ② Sổ tay DES-03-13 · PL01 · PL02 | `STD` có `kiem_tu_dong: co-the` |
| ③ Vòng tự học AI → luật | `candidates` → `qc-rut-luat` → `rules/drafts/` → `luat-hoc.yaml` |
| ④ Báo sai "Không phải lỗi" | `PH` từ `import-phan-hoi`, bảng "Luật cứng bị báo sai" |
| ⑤ Quy ước dự án · profile | `CMT` theo MSCT; lặp ≥ 2 dự án → đề xuất luật chung |
| ⑥ RFI · lỗi xưởng · hiện trường | `LL` với `nguon.loai: su-co-cong-truong` |

## Quy ước

- Viết tiếng Việt có dấu trong nội dung; **khoá và giá trị mã** viết thường không dấu theo `schema/vocab.yaml`.
- Mã tờ luôn để trong ngoặc kép: `ma_to: ["104", "305.2"]`.
- Không đưa thông tin mật của CĐT (giá, hợp đồng) vào bản ghi; chỉ trích phần kỹ thuật cần thiết.
- File gốc (PDF, DWG, XLSX) để ở Drive/ACC; repo chỉ giữ đường dẫn trong `raw/MANIFEST.csv` và `nguon.file`.
- Tài liệu xuất ra Word/PDF/hình dùng font **Times New Roman**.

## Kiểm tự động

GitHub Actions chạy `kb.py validate` ở mỗi lần push / pull request (`.github/workflows/validate.yml`).

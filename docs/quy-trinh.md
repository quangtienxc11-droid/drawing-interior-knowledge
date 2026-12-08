# Quy trình nhập và duyệt tri thức

## 1. Thu thập
- File comment, checklist, biên bản gom vào thư mục nguồn (Drive/ACC). Ghi mỗi file một dòng vào `raw/MANIFEST.csv`.
- Mỗi comment / bài học tách thành **một bản ghi** (một lỗi một file), không gộp cả bảng comment vào một file.

## 2. Nhập
- `python tools/kb.py new <loai> "<tiêu đề>" [--du-an MSCT]` rồi điền frontmatter.
- Ảnh minh hoạ cắt vùng lỗi, lưu `assets/images/<ID>_1.png`, khai trong `anh`.
- Gán `bo_nao`, `dang_loi`, `kiem_tu_dong` theo câu hỏi: lỗi này đọc được từ chữ/mã/khung tên không (→ `luat-cung`, `co-the`), hay cần phán đoán hình học/gia công/thẩm mỹ (→ `ai-*`, `can-ai`)?

## 3. Duyệt
- Tạo nhánh, commit, mở pull request. CI chạy `kb.py validate`.
- BIM Manager hoặc QLKT duyệt nội dung, đổi `trang_thai: da-duyet`, merge.

## 4. Đưa vào tool QC
- `kb.py examples` → chép `exports/examples/ai-*.jsonl` vào `examples.jsonl` của skill bộ não tương ứng.
- `kb.py candidates` → dạng lỗi đạt ngưỡng: gửi các bản ghi cho skill `qc-rut-luat`, lưu kết quả vào `rules/drafts/<dang>.yaml`.
- Nhập nháp vào tool (**Luật học được › Nhập nháp**), chạy bóng; khi duyệt thì chuyển file sang `rules/learned/`, cập nhật `luat_lien_quan` và `kiem_tu_dong: da-co-luat` ở các bản ghi liên quan.

## 5. Bảo trì
- Tiêu chuẩn có phiên bản mới: thêm bản ghi STD mới, bản cũ đổi `loai-bo` (không xoá).
- Mỗi quý chạy `kb.py candidates` và xem lại 3–5 lỗi lặp nhiều nhất để đào tạo đội vẽ.

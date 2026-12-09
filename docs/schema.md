# Giải thích trường frontmatter

Giá trị hợp lệ của các trường liệt kê nằm trong [`schema/vocab.yaml`](../schema/vocab.yaml). `python tools/kb.py validate` báo lỗi khi sai.

## Trường chung (mọi loại bản ghi)

| Trường | Bắt buộc | Kiểu | Ý nghĩa |
|---|---|---|---|
| `id` | ✓ | chuỗi | `LL-0001`, `CMT-0001`, `CL-0001`, `STD-0001`. Tên file bắt đầu bằng id |
| `loai` | ✓ | enum | `lesson`, `comment-qltk`, `checklist`, `tieu-chuan`, `phan-hoi-qc` |
| `tieu_de` | ✓ | chuỗi | Một câu, viết như lời dặn |
| `trang_thai` | ✓ | enum | `nhap` → `da-duyet` (hoặc `loai-bo`) |
| `bo_mon` | ✓ | danh sách | fitout, furniture, kien-truc, ket-cau, mep, pccc, ffe, trang-tri, chung |
| `hang_muc` | ✓ | danh sách | vach, san, tran, cua, wc, fur-co-dinh, fur-roi… |
| `giai_doan` | ✓ | danh sách | SD, DD, CD |
| `ma_to` |  | danh sách chuỗi | Mã tờ DES-03-13: "104", "305.2", "108A" |
| `loai_ban_ve` |  | danh sách | bia-quy-uoc, mat-bang, mat-bang-tran, mat-bang-mep, mat-dung, chi-tiet, cua, ve-sinh, cau-thang, fur-co-dinh, fur-roi, trang-tri. `kb.py chuan-hoa` tự suy từ mã tờ (khoảng mã trong vocab), rồi tên file, rồi hạng mục |
| `muc` | ✓ | enum | NT Nghiêm trọng, CS Cần sửa, LR Cần làm rõ, KN Khuyến nghị, NP Ngoài phạm vi |
| `vai` | ✓ | enum | Chủ trì, QLKT, KTS, KTV – người phải xử lý |
| `nhom` |  | enum | Nhóm luật như trong rules.yaml: Khung tên, Mã tờ · danh mục, Revision… |
| `hieu_luc_tu` |  | ngày | Ngày hiệu lực của yêu cầu (cổng điều 2); hồ sơ phát hành trước ngày này hạ mức KN |
| `bo_nao` | ✓ | enum | luat-cung, ai-vatlieu, ai-pccc, ai-giacong, ai-y-do, qc-ban-ve-ttta |
| `dang_loi` |  | chuỗi | Phải có trong bảng tra **`schema/danh-muc-dang-loi.yaml`** (validate bắt buộc). Comment chưa khớp chủ đề nhận `khac.chua-phan-loai`. **Cùng một dạng lỗi phải dùng chung mã** để gom cụm. Bắt buộc khi đã duyệt và `kiem_tu_dong` là co-the/can-ai |
| `kiem_tu_dong` |  | enum | co-the, can-ai, thu-cong, da-co-luat |
| `kiem_bang` |  | enum | luat, ai, ca-hai, nguoi. Tự suy: co-the/da-co-luat → luat; can-ai có `luat_lien_quan` → ca-hai; can-ai → ai; thu-cong → nguoi. Bản nháp được tính lại mỗi lần chuẩn hoá, bản đã duyệt giữ giá trị người sửa |
| `mo_ta_loi` | ✓ | chuỗi | Lỗi là gì, thấy ở đâu |
| `cach_sua` |  | chuỗi | Cách sửa đúng |
| `can_cu` |  | danh sách | Văn bản + điều khoản. Không bịa số trang |
| `nguon` | ✓ | mapping | `loai`, `du_an` (MSCT), `nguoi`, `ngay`, `file`, (`dot`, `lan_qc` với comment) |
| `anh` |  | danh sách | Đường dẫn trong `assets/images/` |
| `luat_lien_quan` |  | danh sách | Mã luật trong `rules/` hoặc `rules.yaml` của tool |
| `tags` |  | danh sách | Tự do |

## Trường riêng

| Loại | Trường bắt buộc thêm | Trường gợi ý |
|---|---|---|
| `comment-qltk` | `noi_dung_goc` (chép nguyên văn), `vi_tri` (mã tờ + trục/tag), `trang_thai_xu_ly` (Mở, Đã sửa, Chưa sửa, Sửa sai, Không phải lỗi) | |
| `checklist` | `cau_hoi` | `cach_kiem`, `dat_khi` |
| `tieu-chuan` | `van_ban`, `dieu_khoan` | `phien_ban`, `hieu_luc`, `trich_dan` |
| `phan-hoi-qc` | `vi_tri`, `danh_gia` (dung, sai_muc, sai_vi_tri, khong_phai_loi); không bắt buộc `giai_doan`, `bo_mon` | `muc_goc`, `muc_moi`; `nguon.ma_phan_hoi` = dự án\|run\|tờ\|số, dùng để chống nhập trùng. Do `kb.py import-phan-hoi` tạo, không nhập tay |

`luat_lien_quan` được kiểm với `rules/` và `schema/rules-index.json` (tạo bằng `kb.py sync-rules`).

## Đặt mã `dang_loi`

Mã lấy từ bảng tra `schema/danh-muc-dang-loi.yaml`. Cần mã mới: thêm mục `ma`, `ten`, `hang_muc` vào bảng tra trong cùng PR. `hang_muc` cũng là danh sách cố định trong `schema/vocab.yaml`.

Comment trong `vi_tri` có số tờ dạng `F4-BR-400`, `B1.1.110` thì `kb.py chuan-hoa` (và mọi lệnh import) tự tách `ma_to` = `"400"`, `"110"`.

Nhóm gợi ý: `chung`, `khungten`, `danhmuc`, `thamchieu`, `kichthuoc`, `vatlieu`, `vach`, `san`, `tran`, `cua`, `wc`, `furniture`, `giacong`, `pccc`, `mep`, `ydo`, `revision`.
Trước khi tạo mã mới, tìm trong `exports/index.csv` xem đã có mã tương đương chưa.

## Luật (`rules/*.yaml`)

Theo `ket-qua.json` của hợp đồng `rut-luat/v1`. Thêm khoá `tu_ban_ghi` để truy về bản ghi tri thức làm căn cứ. Không đặt `id`, `muc`, `trang_thai`, `nguon` trong `luat` (tool tự đặt).

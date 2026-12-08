# Ứng viên rút luật QC

_Ngưỡng: ≥ 3 bản ghi và ≥ 2 dự án. Tự sinh bởi `python tools/kb.py candidates` ngày 08/12/2026._

Dạng lỗi đạt ngưỡng: gửi các bản ghi này cho skill **qc-rut-luat** để viết nháp luật, lưu kết quả vào `rules/drafts/`.

| Bộ não | Dạng lỗi | Bản ghi | Dự án | Đạt | Kiểm tự động | ID |
|---|---|---|---|---|---|---|
| ai-giacong | `giacong.thieu-kich-thuoc-tong` | 1 | 1 | — | can-ai | CMT-0001 |
| ai-vatlieu | `vatlieu.len-chan-tuong-hai-ma` | 1 | 0 | — | co-the | LL-0001 |
| luat-cung | `thamchieu.to-khong-ton-tai` | 1 | 0 | — | co-the | LL-0002 |

## Luật cứng bị báo sai hoặc sai mức (nguồn ④)

Luật có nhiều `khong_phai_loi`: xem lại ngưỡng hoặc thêm ngoại lệ. Nhiều `sai_muc`: xem lại `muc` trong rules.yaml.

| Luật | Tên | Đúng | Sai mức | Sai vị trí | Không phải lỗi |
|---|---|---|---|---|---|
| TB-01 | Mã giai đoạn trong mã hồ sơ khớp ô Giai đoạn của khung tên | 1 | 4 | 0 | 1 |
| SET-01 | Mã bản vẽ đủ 3 cấp [Tầng]-[Khu].[Số tờ], đúng dấu '-' và '.' (vd F1-LB.101) | 0 | 0 | 0 | 2 |
| CODE-03 | Mã cửa theo hệ D-xx (cửa kiến trúc D-00); hậu tố L/R chỉ dùng ở giai đoạn CD | 0 | 0 | 0 | 2 |
| GRID-01 | Mặt bằng có trục định vị theo cả hai phương | 0 | 0 | 0 | 1 |
| REV-01 | Ký hiệu revision trên bản vẽ phải có dòng tương ứng trong bảng revision | 5 | 0 | 0 | 1 |
| TXT-02 | Hồ sơ song ngữ: tiếng Việt ghi trước tiếng Anh (trừ khi hợp đồng quy định khác) | 0 | 2 | 0 | 0 |
| REF-01 | Mặt bằng phải có ký hiệu tham chiếu mặt đứng / mặt cắt / chi tiết | 0 | 1 | 0 | 0 |
| TXT-01 | Không sai chính tả trong khung tên | 0 | 1 | 0 | 0 |
| TB-02 | Khung tên đủ trường: tên công trình, mã dự án, hạng mục, đơn vị tham gia, tên bản vẽ, mã bản vẽ, ngày xuất | 2 | 0 | 0 | 0 |

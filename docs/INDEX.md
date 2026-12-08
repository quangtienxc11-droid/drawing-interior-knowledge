# Mục lục kho tri thức

_Tự sinh bởi `python tools/kb.py index` ngày 08/12/2026. Không sửa tay._

Tổng: **1017** bản ghi.

| Mức | Số bản ghi |
|---|---|
| NT – Nghiêm trọng | 91 |
| CS – Cần sửa | 532 |
| LR – Cần làm rõ | 317 |
| KN – Khuyến nghị | 77 |
| NP – Ngoài phạm vi | 0 |

## Lesson learned, kinh nghiệm rút ra (33)

| ID | Tiêu đề | Hạng mục | Giai đoạn | Tờ | Mức | Vai | Bộ não | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| [LL-0001](../knowledge/lessons/LL-0001-len-chan-tuong-gop-mot-ma-sk.md) | Len chân tường chỉ tag một mã SK, vật liệu đưa vào ghi chú | san, vat-lieu | DD, CD | 107 | CS | KTV | ai-vatlieu | nhap |
| [LL-0002](../knowledge/lessons/LL-0002-tham-chieu-toi-to-khong-ton-tai.md) | Mọi ghi chú 'xem bảng/tờ…' phải trỏ tới tờ có thật trong danh mục 001 | bia-danh-muc, tran | DD, CD | 001, 111 | CS | KTV | luat-cung | nhap |
| [LL-0003](../knowledge/lessons/LL-0003-khong-hatch-vat-lieu-trong-ruot-tu-tren-mat-dung-m.md) | Không hatch vật liệu trong ruột tủ trên mặt đứng, mặt cắt fur | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0004](../knowledge/lessons/LL-0004-hatch-xam-pham-vi-khong-trien-khai-de-phan-biet-vo.md) | Hatch xám phạm vi không triển khai để phân biệt với phạm vi thiết kế | dinh-vi, hien-trang | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0005](../knowledge/lessons/LL-0005-hatch-vat-lieu-sai-dam-qua-hoac-tran-vao-o-cua.md) | Hatch vật liệu sai, đậm quá hoặc tràn vào ô cửa | san, vach | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0006](../knowledge/lessons/LL-0006-chi-the-hien-mot-net-chenh-cote-o-cua-chi-co-net-k.md) | Chỉ thể hiện một nét chênh cote; ở cửa chỉ có nét khi thật sự có chênh cote | san | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0007](../knowledge/lessons/LL-0007-truc-dinh-vi-net-dam-dung-ten-truc-kien-truc-ty-le.md) | Trục định vị nét đậm, đúng tên trục kiến trúc, tỷ lệ chữ phù hợp | dinh-vi | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0008](../knowledge/lessons/LL-0008-tat-fur-rem-dam-tren-mb-dinh-vi-va-mb-tran-tong-gi.md) | Tắt fur, rèm, dầm trên MB định vị và MB trần tổng; giảm nét fur cho đỡ rối | dinh-vi, tran | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0009](../knowledge/lessons/LL-0009-gop-to-don-hinh-cho-gon-khi-khong-roi-mb-tran-tong.md) | Gộp tờ, dồn hình cho gọn khi không rối (MB trần tổng + hoàn thiện trần, nhiều MĐ chung một tờ) | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [LL-0010](../knowledge/lessons/LL-0010-moi-ma-vat-lieu-den-ky-hieu-tren-ban-ve-phai-co-gh.md) | Mọi mã vật liệu, đèn, ký hiệu trên bản vẽ phải có ghi chú và khớp bảng ghi chú | vat-lieu, ky-hieu-quy-uoc | DD, CD |  | CS | KTV | luat-cung | nhap |
| [LL-0011](../knowledge/lessons/LL-0011-cua-vach-tuong-cua-kien-truc-dung-ky-hieu-d-00-w0x.md) | Cửa, vách, tường của kiến trúc dùng ký hiệu D-00 / W0x, không đánh mã nội thất | cua, vach | DD, CD |  | CS | KTV | luat-cung | nhap |
| [LL-0012](../knowledge/lessons/LL-0012-vi-tri-khong-dieu-chinh-phai-ve-dung-mb-kien-truc.md) | Vị trí không điều chỉnh phải vẽ đúng MB kiến trúc; chỗ điều chỉnh phải khoanh mây | hien-trang | DD, CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [LL-0013](../knowledge/lessons/LL-0013-dim-co-chu-dich-theo-module-kich-thuoc-tong-va-kic.md) | Dim có chủ đích: theo module, kích thước tổng và kích thước cần sản xuất, không dim chi chít | kich-thuoc | DD, CD |  | CS | KTV | ai-giacong | nhap |
| [LL-0014](../knowledge/lessons/LL-0014-kich-thuoc-va-hinh-ve-phai-khop-giua-mb-kich-thuoc.md) | Kích thước và hình vẽ phải khớp giữa MB kích thước, mặt đứng, mặt cắt và chi tiết | kich-thuoc | DD, CD |  | NT | KTS | ai-giacong | nhap |
| [LL-0015](../knowledge/lessons/LL-0015-cau-thang-buc-san-khau-ve-du-bac-dung-cong-thuc-ba.md) | Cầu thang, bục, sân khấu: vẽ đủ bậc, đúng công thức bậc và đúng số bậc kiến trúc | cau-thang | DD, CD |  | NT | KTS | ai-giacong | nhap |
| [LL-0016](../knowledge/lessons/LL-0016-xac-dinh-khoa-tu-cho-tung-tu-khoa-rieng-khong-chun.md) | Xác định khóa tủ cho từng tủ; khóa riêng, không chung với tay nắm | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [LL-0017](../knowledge/lessons/LL-0017-ghi-va-kiem-do-day-kinh-kinh-ep-vai-gl-xx-phu-hop.md) | Ghi và kiểm độ dày kính (kính ép vải, GL-xx) phù hợp cấu tạo | vat-lieu | DD, CD |  | LR | KTS | ai-vatlieu | nhap |
| [LL-0018](../knowledge/lessons/LL-0018-canh-tu-mdf-chay-profile-roi-son-phu-khong-dong-ch.md) | Cánh tủ MDF chạy profile rồi sơn phủ, không đóng chỉ gỗ; đồng bộ profile cánh | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [LL-0019](../knowledge/lessons/LL-0019-chieu-cao-thanh-treo-tu-ao-1900-du-treo-ao-dai-tre.md) | Chiều cao thanh treo: tủ áo ≥ 1900 (đủ treo áo dài), treo khăn 1200–1400, gương tâm ~1500 | fur-co-dinh, wc | DD, CD |  | CS | KTS | ai-giacong | nhap |
| [LL-0020](../knowledge/lessons/LL-0020-tu-khu-uot-sink-vanity-bep-dung-van-nhua-mdf-chong.md) | Tủ khu ướt (sink, vanity, bếp) dùng ván nhựa, MDF chống ẩm hoặc plywood kháng nước | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [LL-0021](../knowledge/lessons/LL-0021-the-hien-lien-ket-gia-co-chong-lat-khoang-ho-lap-d.md) | Thể hiện liên kết, gia cố, chống lật, khoảng hở lắp đặt khả thi khi gia công | fur-co-dinh, fur-roi | DD, CD |  | CS | KTS | ai-giacong | nhap |
| [LL-0022](../knowledge/lessons/LL-0022-ty-le-hinh-dang-so-luong-phai-khop-3d-concept-cho.md) | Tỷ lệ, hình dáng, số lượng phải khớp 3D/concept; chỗ chưa rõ hỏi lại concept | khac | DD, CD |  | LR | KTS | ai-y-do | nhap |
| [LL-0023](../knowledge/lessons/LL-0023-diem-duoi-va-ron-gach-dat-o-cho-khuat-can-doi-the.md) | Điểm đuổi và ron gạch: đặt ở chỗ khuất, cân đối, thể hiện trên MB hoàn thiện sàn | san, vach | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0024](../knowledge/lessons/LL-0024-kiem-pheu-thu-huong-doc-san-ve-pheu-va-va-cham-dam.md) | Kiểm phễu thu, hướng dốc sàn về phễu và va chạm dầm ở WC, ban công, sân | wc, san | DD, CD |  | NT | KTS | ai-giacong | nhap |
| [LL-0025](../knowledge/lessons/LL-0025-phoi-hop-tran-voi-den-dieu-hoa-thiet-bi-gan-tran-t.md) | Phối hợp trần với đèn, điều hoà, thiết bị gắn trần; thiết bị MEP do team MEP bố trí | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [LL-0026](../knowledge/lessons/LL-0026-dong-bo-cao-do-tran-chi-tran-chi-vach-va-hoc-rem.md) | Đồng bộ cao độ trần, chỉ trần, chỉ vách và hốc rèm | tran, rem-tham | DD, CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [LL-0027](../knowledge/lessons/LL-0027-khung-ten-khoang-trang-truoc-sau-dau-ten-du-an-va.md) | Khung tên: khoảng trắng trước/sau dấu '-', tên dự án và hạng mục đồng bộ, số tờ khớp danh mục | khung-ten, bia-danh-muc | DD, CD |  | CS | Chủ trì | luat-cung | nhap |
| [LL-0028](../knowledge/lessons/LL-0028-cua-the-hien-ngach-ban-le-net-nhe-ghi-chu-chieu-mo.md) | Cửa: thể hiện ngạch, bản lề nét nhẹ, ghi chú chiều mở, khung đố đủ dày vách | cua | DD, CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [LL-0029](../knowledge/lessons/LL-0029-chi-ve-cai-can-mat-dung-thay-gi-ve-nay-phu-kien-th.md) | Chỉ vẽ cái cần: mặt đứng thấy gì vẽ nấy, phụ kiện/thiết bị/fur nét đứt, không vẽ hình không cần | khac | DD, CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [LL-0030](../knowledge/lessons/LL-0030-kiem-kich-thuoc-cong-nang-quay-ban-ghe-giuong-loi.md) | Kiểm kích thước công năng: quầy, bàn, ghế, giường, lối đi, số chỗ làm việc | fur-co-dinh, fur-roi | DD, CD |  | LR | KTS | ai-y-do | nhap |
| [LL-0031](../knowledge/lessons/LL-0031-vach-tieu-am-cach-am-xac-dinh-phong-co-yeu-cau-va.md) | Vách tiêu âm, cách âm: xác định phòng có yêu cầu và ghi chú cấu tạo | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [LL-0032](../knowledge/lessons/LL-0032-dong-bo-chi-tiet-giua-cac-tu-cac-tang-cac-can-cung.md) | Đồng bộ chi tiết giữa các tủ, các tầng, các căn cùng loại; chỉnh theo comment đã có | fur-co-dinh | DD, CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [LL-0033](../knowledge/lessons/LL-0033-chon-dung-ty-le-va-vi-tri-mat-cat-de-the-hien-kich.md) | Chọn đúng tỷ lệ và vị trí mặt cắt để thể hiện kích thước thật và cấu tạo | fur-co-dinh | DD, CD |  | KN | KTV | qc-ban-ve-ttta | nhap |

## Comment của QLTK/QLKT/CĐT trên bản vẽ (953)

| ID | Tiêu đề | Hạng mục | Giai đoạn | Tờ | Mức | Vai | Bộ não | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| [CMT-0145](../knowledge/comments-qltk/8395/CMT-0145-cua-kien-truc.md) | cửa kiến trúc? | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0146](../knowledge/comments-qltk/8395/CMT-0146-cua-kien-truc.md) | cửa kiến trúc? | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0147](../knowledge/comments-qltk/8395/CMT-0147-cua-kien-truc.md) | cửa kiến trúc? | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0148](../knowledge/comments-qltk/8395/CMT-0148-hatch-ky-hieusoc-cheo-va-ghi-chu-tuong-bao-kien-tr.md) | hatch ký hiệusọc chéo và ghi chú TƯỜNG BAO KIẾN TRÚC! | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0149](../knowledge/comments-qltk/8395/CMT-0149-ky-hieu-d-00-cho-cua-kien-truc.md) | ký hiệu D-00 cho cửa kiến trúc! | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0150](../knowledge/comments-qltk/8395/CMT-0150-truy-cote-goc-0-000-lay-o-dau.md) | truy cote gốc +-0.000 lấy ở đâu? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0151](../knowledge/comments-qltk/8395/CMT-0151-cua-ra-ban-cong-co-ngach-da-khong.md) | cửa ra ban công có ngạch đá không? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0152](../knowledge/comments-qltk/8395/CMT-0152-hatch-ky-hieu-soc-cheo-va-ghi-chu-tuong-bao-kien-t.md) | hatch ký hiệu sọc chéo và ghi chú TƯỜNG BAO KIẾN TRÚC! | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0153](../knowledge/comments-qltk/8395/CMT-0153-cua-kien-truc.md) | cửa kiến trúc | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0154](../knowledge/comments-qltk/8395/CMT-0154-cua-kien-truc.md) | cửa kiến trúc | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0155](../knowledge/comments-qltk/8395/CMT-0155-cua-kien-truc.md) | cửa kiến trúc | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0156](../knowledge/comments-qltk/8395/CMT-0156-ky-hieu-d-00-cho-cua-kien-truc.md) | ký hiệu D-00 cho cửa kiến trúc! | cua, vach | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0157](../knowledge/comments-qltk/8395/CMT-0157-1-net-chenh-cote-voi-ben-ngoai.md) | 1 nét chênh cote với bên ngoài! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0158](../knowledge/comments-qltk/8395/CMT-0158-truy-cote-0-000-o-dau.md) | truy cote +-0.000 ở đâu? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0159](../knowledge/comments-qltk/8395/CMT-0159-cua-ra-ban-cong-co-ngach-da-khong.md) | cửa ra ban công có ngạch đá không? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0160](../knowledge/comments-qltk/8395/CMT-0160-1-net-chenh-cote.md) | 1 nét chênh cote! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0161](../knowledge/comments-qltk/8395/CMT-0161-net-gi-a.md) | nét gì á? | khac | DD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0501](../knowledge/comments-qltk/8395/CMT-0501-dong-bo-cach-ghi-ten-da-ten-hang-muc.md) | đồng bộ cách ghi tên DA & tên hạng mục | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0502](../knowledge/comments-qltk/8395/CMT-0502-hinh-nay-la-thap-nao-con-2-thap-kia-dau.md) | hình này là tháp nào? còn 2 tháp kia đâu? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0503](../knowledge/comments-qltk/8395/CMT-0503-phai-co-du-mbdv-cua-3-thap-a-b-c.md) | phải có đủ MBĐV của 3 tháp A, B, C! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0504](../knowledge/comments-qltk/8395/CMT-0504-kiem-tra-pheu-san-co-can-dam-be-tong-khong.md) | kiểm tra: phễu sàn có cấn dầm bê tông không? | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0505](../knowledge/comments-qltk/8395/CMT-0505-tat-fur-tat-rem.md) | tắt fur, tắt rèm! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0506](../knowledge/comments-qltk/8395/CMT-0506-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0507](../knowledge/comments-qltk/8395/CMT-0507-kiem-tra-co-thay-dam-bt-khong.md) | kiểm tra có thấy dầm BT không? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0508](../knowledge/comments-qltk/8395/CMT-0508-kiem-tra-vi-tri-vien-duoi-voi-mb.md) | kiểm tra vị trí viên đuổi với MB? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0509](../knowledge/comments-qltk/8395/CMT-0509-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0510](../knowledge/comments-qltk/8395/CMT-0510-chuan-treo-khan-1200-1400.md) | chuẩn treo khăn 1200~1400 | fur-co-dinh, wc | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0511](../knowledge/comments-qltk/8395/CMT-0511-dong-bo-cach-ghi-ten-da-ten-hang-muc.md) | đồng bộ cách ghi tên DA & tên hạng mục | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0512](../knowledge/comments-qltk/8395/CMT-0512-hinh-nay-la-thap-nao-con-2-thap-kia-dau.md) | hình này là tháp nào? còn 2 tháp kia đâu? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0513](../knowledge/comments-qltk/8395/CMT-0513-phai-co-du-mbdv-cua-3-thap-a-b-c.md) | phải có đủ MBĐV của 3 tháp A, B, C! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0514](../knowledge/comments-qltk/8395/CMT-0514-vi-co-ca-vach-kinh.md) | vì có cả vách kính | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0515](../knowledge/comments-qltk/8395/CMT-0515-tat-net-dam.md) | tắt nét dầm! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0516](../knowledge/comments-qltk/8395/CMT-0516-ve-canh-cua-mo-ra-de-biet-vl-hoan-thien-ngach-cua.md) | vẽ cánh cửa mở ra để biết vl hoàn thiện ngạch cửa (nếu có) | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0517](../knowledge/comments-qltk/8395/CMT-0517-doi-duoi-san-nho-kiem-tra-op-gach-chi-tiet-wc.md) | dời đuổi sàn, nhớ kiểm tra ốp gạch Chi tiết WC! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0518](../knowledge/comments-qltk/8395/CMT-0518-kiem-tra-pheu-san-co-can-dam-be-tong-khong.md) | kiểm tra: phễu sàn có cấn dầm bê tông không? | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0519](../knowledge/comments-qltk/8395/CMT-0519-tat-net-dam.md) | tắt nét dầm! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0520](../knowledge/comments-qltk/8395/CMT-0520-thuoc-fur-chi-ve-net-dut.md) | thuộc fur, chỉ vẽ nét đứt! | khac | DD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0521](../knowledge/comments-qltk/8395/CMT-0521-phong-ngu-co-dam-di-qua-co-dong-tran-khong.md) | phòng ngủ có dầm đi qua! có đóng trần không? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0522](../knowledge/comments-qltk/8395/CMT-0522-tat-rem.md) | tắt rèm! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0523](../knowledge/comments-qltk/8395/CMT-0523-thay-net-dam-bt.md) | thấy nét dầm BT? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0524](../knowledge/comments-qltk/8395/CMT-0524-co-rem.md) | có rèm? | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0525](../knowledge/comments-qltk/8395/CMT-0525-phong-ngu-co-dam-di-qua-co-dong-tran-khong.md) | phòng ngủ có dầm đi qua! có đóng trần không? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0526](../knowledge/comments-qltk/8395/CMT-0526-hat-vien-duoi-day-them.md) | hat viên đuổi dày thêm! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0527](../knowledge/comments-qltk/8395/CMT-0527-kiem-tra-vi-tri-vien-duoi-voi-mb.md) | kiểm tra vị trí viên đuổi với MB? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0528](../knowledge/comments-qltk/8395/CMT-0528-guong-treo-cao-qua-san-den-tim-guong-1500.md) | gương treo cao quá! sàn đến tim gương~1500 | fur-co-dinh, wc | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0529](../knowledge/comments-qltk/8395/CMT-0529-thanh-treo-khan-cao-qua.md) | thanh treo khăn cao quá! | fur-co-dinh, wc | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0530](../knowledge/comments-qltk/8395/CMT-0530-hat-vien-duoi-day-them.md) | hat viên đuổi dày thêm! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0531](../knowledge/comments-qltk/8395/CMT-0531-dong-bo-cach-ghi-ten-da-ten-hang-muc.md) | đồng bộ cách ghi tên DA & tên hạng mục | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0532](../knowledge/comments-qltk/8395/CMT-0532-hinh-nay-la-thap-nao-con-2-thap-kia-dau.md) | hình này là tháp nào? còn 2 tháp kia đâu? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0533](../knowledge/comments-qltk/8395/CMT-0533-phai-co-du-mbdv-cua-3-thap-a-b-c.md) | phải có đủ MBĐV của 3 tháp A, B, C! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0534](../knowledge/comments-qltk/8395/CMT-0534-kiem-tra-pheu-san-co-can-dam-be-tong-khong.md) | kiểm tra: phễu sàn có cấn dầm bê tông không? | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0535](../knowledge/comments-qltk/8395/CMT-0535-xu-ly-ngach-cua.md) | xử lý ngạch cửa? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0536](../knowledge/comments-qltk/8395/CMT-0536-xu-ly-ngach-cua.md) | xử lý ngạch cửa? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0537](../knowledge/comments-qltk/8395/CMT-0537-gach-lat-cung-1-phuong.md) | gạch lát cùng 1 phương! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0538](../knowledge/comments-qltk/8395/CMT-0538-cap-nhat-dam-bt-cac-vi-tri-tran-c0.md) | cập nhật dầm BT, các vị trí trần C0 | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0539](../knowledge/comments-qltk/8395/CMT-0539-tat-rem.md) | tắt rèm! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0540](../knowledge/comments-qltk/8395/CMT-0540-thay-dam-be-tong.md) | thấy dầm bê tông? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0541](../knowledge/comments-qltk/8395/CMT-0541-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0542](../knowledge/comments-qltk/8395/CMT-0542-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0543](../knowledge/comments-qltk/8395/CMT-0543-kiem-tra-vi-tri-vien-duoi-voi-mb.md) | kiểm tra vị trí viên đuổi với MB? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0544](../knowledge/comments-qltk/8395/CMT-0544-sai-ky-hieu-view.md) | sai ký hiệu view! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0545](../knowledge/comments-qltk/8395/CMT-0545-neu-quay-lai-so-1-thi-them-chu-wc.md) | nếu quay lại số 1 thì thêm chữ WC | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0546](../knowledge/comments-qltk/8395/CMT-0546-treo-khan-thap-xuong-chuan-treo-khan-1200-1400.md) | treo khăn thấp xuống chuẩn treo khăn 1200~1400 | fur-co-dinh, wc | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0907](../knowledge/comments-qltk/8395/CMT-0907-chinh-loi-word-khoang-trang-truoc-sau-dau.md) | chỉnh lỗi word khoảng trắng trước & sau dấu - | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0908](../knowledge/comments-qltk/8395/CMT-0908-loi-word.md) | Lỗi word | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0909](../knowledge/comments-qltk/8395/CMT-0909-thu-gon-pham-vi-thap-d.md) | thu gọn phạm vi tháp D | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0910](../knowledge/comments-qltk/8395/CMT-0910-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0911](../knowledge/comments-qltk/8395/CMT-0911-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0912](../knowledge/comments-qltk/8395/CMT-0912-rut-lai-pham-vi-gon-hon.md) | rút lại phạm vi gọn hơn! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0913](../knowledge/comments-qltk/8395/CMT-0913-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0914](../knowledge/comments-qltk/8395/CMT-0914-kien-truc-hoan-thien.md) | KIẾN TRÚC HOÀN THIỆN | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0915](../knowledge/comments-qltk/8395/CMT-0915-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0916](../knowledge/comments-qltk/8395/CMT-0916-duoi-vien-nay-de-phia-cua-dep.md) | đuổi viên này để phía cửa đẹp! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0917](../knowledge/comments-qltk/8395/CMT-0917-duoi-o-day-khong-bi-diem-xau-de-op-vach.md) | đuổi ở đây không bị điểm xấu, dễ ốp vách! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0918](../knowledge/comments-qltk/8395/CMT-0918-doc-nay-la-tam-nuoc-tran-ra-ngoai.md) | dốc này là tắm nước tràn ra ngoài! | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0919](../knowledge/comments-qltk/8395/CMT-0919-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0920](../knowledge/comments-qltk/8395/CMT-0920-dem-dim-vo-trong-chuyen-tag-ra-ngoai-hoac-khong-di.md) | đem dim vô trong, chuyển tag ra ngoài! hoặc không dim, nếu có dự định triển khai WC! | kich-thuoc | DD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0921](../knowledge/comments-qltk/8395/CMT-0921-2-tu-nay-nen-ve-kich-thuoc-bang-nhau-mac-du-khong.md) | 2 tủ này nên vẽ kích thước bằng nhau, mặc dù không triển khai nhưng vẽ rõ ý đồ! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0922](../knowledge/comments-qltk/8395/CMT-0922-nen-ve-2-giuong-giong-nhau.md) | nên vẽ 2 giường giống nhau! | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0923](../knowledge/comments-qltk/8395/CMT-0923-chinh-may-giat-nhich-vo-cach-tuong-100.md) | chỉnh máy giặt nhích vô, cách tường 100! | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0924](../knowledge/comments-qltk/8395/CMT-0924-hoi-lai-concept-bo-tri-2-tu-lanh-a.md) | hỏi lại Concept: bố trí 2 tủ lạnh à? | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0925](../knowledge/comments-qltk/8395/CMT-0925-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0926](../knowledge/comments-qltk/8395/CMT-0926-neu-co-mb-tran-tong-co-mep-thi-tat-fur-o-mb-nay.md) | nếu có MB trần tổng (có MEP) thì tắt fur ở MB này! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0927](../knowledge/comments-qltk/8395/CMT-0927-net-mo-hoac-tat.md) | nét mờ hoặc tắt! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0928](../knowledge/comments-qltk/8395/CMT-0928-khoang-trang-truoc-sau.md) | khoảng trắng trước & sau | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0929](../knowledge/comments-qltk/8395/CMT-0929-chinh-theo-can-2pn-2wc.md) | chỉnh theo căn 2PN + 2WC | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0930](../knowledge/comments-qltk/8395/CMT-0930-chinh-theo-can-2pn-2wc.md) | chỉnh theo căn 2PN + 2WC | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0931](../knowledge/comments-qltk/8395/CMT-0931-chinh-theo-com-can-2pn-2wc.md) | chỉnh theo com. căn 2PN + 2WC | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0932](../knowledge/comments-qltk/8395/CMT-0932-kien-truc-hoan-thien.md) | KIẾN TRÚC HOÀN THIỆN | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0933](../knowledge/comments-qltk/8395/CMT-0933-duoi-ben-day-on-hon.md) | đuổi bên đây ổn hơn! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0934](../knowledge/comments-qltk/8395/CMT-0934-duoi-o-day-op-vach-dep-hon.md) | đuổi ở đây ốp vách đẹp hơn! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0935](../knowledge/comments-qltk/8395/CMT-0935-doc-nay-la-tam-nuoc-tran-ra-ngoai.md) | dốc này là tắm nước tràn ra ngoài! | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0936](../knowledge/comments-qltk/8395/CMT-0936-neu-cung-da-thi-ma-so-bep-may-hut-mui-nay-phai-kha.md) | nếu cùng DA, thì mã số bếp & máy hút mùi này phải khác căn 2PN+2WC, vì nó nhỏ hơn! | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0937](../knowledge/comments-qltk/8395/CMT-0937-ve-kich-thuoc-dong-bo-fur-o-can-2pn-2wc-mac-du-fur.md) | vẽ kích thước đồng bộ fur ở căn 2PN+2WC mặc dù fur không triển khai! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0938](../knowledge/comments-qltk/8395/CMT-0938-net-mo-hoac-tat.md) | nét mờ hoặc tắt! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0939](../knowledge/comments-qltk/8395/CMT-0939-chinh-khoang-trang-truoc-sau-dau.md) | chỉnh khoảng trắng trước & sau dấu - | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0940](../knowledge/comments-qltk/8395/CMT-0940-chinh-theo-can-2pn-2wc.md) | chỉnh theo căn 2PN + 2WC | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0941](../knowledge/comments-qltk/8395/CMT-0941-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0942](../knowledge/comments-qltk/8395/CMT-0942-net-chenh-cote.md) | nét chênh cote? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0943](../knowledge/comments-qltk/8395/CMT-0943-kien-truc-hoan-thien.md) | KIẾN TRÚC HOÀN THIỆN? | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0944](../knowledge/comments-qltk/8395/CMT-0944-net-chenh-cote.md) | nét chênh cote? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0945](../knowledge/comments-qltk/8395/CMT-0945-dong-bo-2-tu-ao-kich-thuoc-nhau.md) | đồng bộ 2 tủ áo kích thước = nhau! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0946](../knowledge/comments-qltk/8395/CMT-0946-bo-tri-2-phong-giong-nhau.md) | bố trí 2 phòng giống nhau! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0947](../knowledge/comments-qltk/8395/CMT-0947-chenh-cote-wc.md) | chênh cote WC? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0948](../knowledge/comments-qltk/8395/CMT-0948-chinh-khoang-trang-truoc-sau-dau.md) | chỉnh khoảng trắng trước & sau dấu - | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0949](../knowledge/comments-qltk/8395/CMT-0949-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0950](../knowledge/comments-qltk/8395/CMT-0950-net-chenh-cote.md) | nét chênh cote? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0951](../knowledge/comments-qltk/8395/CMT-0951-net-chenh-cote.md) | nét chênh cote? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0952](../knowledge/comments-qltk/8395/CMT-0952-kien-truc-hoan-thien.md) | KIẾN TRÚC HOÀN THIỆN? | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0953](../knowledge/comments-qltk/8395/CMT-0953-line-doc-nen-giong-nhau.md) | line dốc nên giống nhau! | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0002](../knowledge/comments-qltk/8432/CMT-0002-chinh-theo-comment-ben-fitout.md) | chỉnh theo comment bên fitout! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0003](../knowledge/comments-qltk/8432/CMT-0003-canh-bep-nam-giua-chup-may-hut-mui.md) | canh bếp nằm giữa chụp máy hút mùi! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0004](../knowledge/comments-qltk/8432/CMT-0004-cua-so-kien-truc.md) | CỬA SỔ KIẾN TRÚC | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0005](../knowledge/comments-qltk/8432/CMT-0005-cua-so-kien-truc.md) | CỬA SỔ KIẾN TRÚC | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0006](../knowledge/comments-qltk/8432/CMT-0006-len-chan-lam-go.md) | len chân làm gỗ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0007](../knowledge/comments-qltk/8432/CMT-0007-kiem-tra-vi-tri-bep-may-hut-mui.md) | kiểm tra vị trí bếp & máy hút mùi! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0008](../knowledge/comments-qltk/8432/CMT-0008-chi-thung-tu-sink-lam-van-nhua-con-lai-lam-mdf-cho.md) | chỉ thùng tủ sink làm ván nhựa, còn lại làm MDF chống ẩm hoặc plywood! | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0009](../knowledge/comments-qltk/8432/CMT-0009-su-dung-mdf-chong-am-cho-tu-bep.md) | SỬ DỤNG MDF CHỐNG ẨM CHO TỦ BẾP | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0010](../knowledge/comments-qltk/8432/CMT-0010-khong-lam-bang-mep.md) | không làm bằng mép! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0011](../knowledge/comments-qltk/8432/CMT-0011-cau-tao-nhu-dong-tam-cap-noc.md) | cấu tạo như đóng tấm cập nóc! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0012](../knowledge/comments-qltk/8432/CMT-0012-3-option-den-tu-bep-tam-day-day-25-moc-ranh-den-ta.md) | 3 option đèn tủ bếp: - tấm đáy dày 25, móc rãnh đèn, - tấm đáy thụt lên để che đèn - hoặc chọn đèn profile gắn | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0013](../knowledge/comments-qltk/8432/CMT-0013-cua-so-kien-truc.md) | CỬA SỔ KIẾN TRÚC | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0014](../knowledge/comments-qltk/8432/CMT-0014-cat-qua-day-de-thay-ke-ly.md) | cắt qua đây để thấy kệ ly! | fur-co-dinh | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0015](../knowledge/comments-qltk/8432/CMT-0015-dung-hatch-trong-ruot.md) | đừng hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0016](../knowledge/comments-qltk/8432/CMT-0016-dung-hatch-trong-ruot.md) | đừng hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0017](../knowledge/comments-qltk/8432/CMT-0017-khong-can-ve.md) | không cần vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0018](../knowledge/comments-qltk/8432/CMT-0018-khong-can-ve.md) | không cần vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0019](../knowledge/comments-qltk/8432/CMT-0019-tu-dung-gi-ma-lam-lon.md) | tủ đựng gì mà làm lớn? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0020](../knowledge/comments-qltk/8432/CMT-0020-binh-tu-thung-tu-bep-chuan-sau-600.md) | binh từ thùng tủ bếp chuẩn sâu 600! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0021](../knowledge/comments-qltk/8432/CMT-0021-chi-module-thung-sink-lam-van-nhua.md) | chỉ module thùng sink làm ván nhựa! | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0022](../knowledge/comments-qltk/8432/CMT-0022-module-900x600.md) | module 900x600 | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0023](../knowledge/comments-qltk/8432/CMT-0023-module-900x600.md) | module 900x600 | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0024](../knowledge/comments-qltk/8432/CMT-0024-dung-hatch-trong-ruot.md) | đừng hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0025](../knowledge/comments-qltk/8432/CMT-0025-dung-hatch-trong-ruot.md) | đừng hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0026](../knowledge/comments-qltk/8432/CMT-0026-khong-can-ve.md) | không cần vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0027](../knowledge/comments-qltk/8432/CMT-0027-dim-nhieu-qu-khong-doc-duoc-muon-dim-gi.md) | dim nhiều qu, không đọc được muốn dim gì? | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0028](../knowledge/comments-qltk/8432/CMT-0028-phai-binh-module-giong-nhau.md) | phải binh module giống nhau! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0029](../knowledge/comments-qltk/8432/CMT-0029-binh-theo-module-tu-bep.md) | binh theo module tủ bếp! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0030](../knowledge/comments-qltk/8432/CMT-0030-dim-gi.md) | dim gì? | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0031](../knowledge/comments-qltk/8432/CMT-0031-khong-dim-chi-chit.md) | không dim chi chít! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0032](../knowledge/comments-qltk/8432/CMT-0032-chon-phu-kien-lap-tu.md) | chọn phụ kiện lắp tủ? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0033](../knowledge/comments-qltk/8432/CMT-0033-dung-hatch-trong-ruot.md) | đừng hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0034](../knowledge/comments-qltk/8432/CMT-0034-mat-dung-thay-gi-ve-nay-khong-ve-tum-lum.md) | mặt đứng thấy gì vẽ nấy, không vẽ tùm lum! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0035](../knowledge/comments-qltk/8432/CMT-0035-ve-chi-tiet-1-canh-cua.md) | vẽ chi tiết 1 cánh cửa! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0036](../knowledge/comments-qltk/8432/CMT-0036-cho-nay-phai-nho-ra.md) | chỗ này phải nhô ra! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0037](../knowledge/comments-qltk/8432/CMT-0037-dim-te-le-khong-biet-muon-dim-gi-luon.md) | dim tè le! không biết muốn dim gì luôn! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0038](../knowledge/comments-qltk/8432/CMT-0038-tam-nay-em-su-dung-9-thoi.md) | tấm này em sử dụng 9 thôi! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0039](../knowledge/comments-qltk/8432/CMT-0039-khuc-nay-em-xai-tam-9mm-thoi.md) | khúc này em xài tấm 9mm thôi! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0040](../knowledge/comments-qltk/8432/CMT-0040-khong-hatch-vat-lieu-trong-tu.md) | không hatch vật liệu trong tủ! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0041](../knowledge/comments-qltk/8432/CMT-0041-dong-bo-tat-ca-profile-canh-tu-20x60.md) | đồng bộ tất cả profile cánh tủ 20x60! | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0042](../knowledge/comments-qltk/8432/CMT-0042-kich-thuoc-tu-lanh.md) | kích thước tủ lạnh? | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0043](../knowledge/comments-qltk/8432/CMT-0043-thiet-bi-ve-net-dut.md) | thiết bị vẽ nét đứt! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0044](../knowledge/comments-qltk/8432/CMT-0044-chon-duong-noi-qua-kho-van.md) | chọn đường nối, quá khổ ván! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0045](../knowledge/comments-qltk/8432/CMT-0045-binh-chia-dot-ke-ngang-nhau.md) | binh chia đợt kệ ngang nhau? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0046](../knowledge/comments-qltk/8432/CMT-0046-chi-lien-ket-vo-dau.md) | chỉ liên kết vô đâu? | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0047](../knowledge/comments-qltk/8432/CMT-0047-dim-du-kich-thuoc-canh-tu.md) | dim đủ kích thước cánh tủ | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0048](../knowledge/comments-qltk/8432/CMT-0048-khong-ve.md) | không vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0049](../knowledge/comments-qltk/8432/CMT-0049-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0050](../knowledge/comments-qltk/8432/CMT-0050-thiet-bi-ve-net-dut.md) | thiết bị vẽ nét đứt! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0051](../knowledge/comments-qltk/8432/CMT-0051-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0052](../knowledge/comments-qltk/8432/CMT-0052-ve-gi.md) | vẽ gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0053](../knowledge/comments-qltk/8432/CMT-0053-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0054](../knowledge/comments-qltk/8432/CMT-0054-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0055](../knowledge/comments-qltk/8432/CMT-0055-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0056](../knowledge/comments-qltk/8432/CMT-0056-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0057](../knowledge/comments-qltk/8432/CMT-0057-guong-phai-lien-tuc.md) | gương phải liên tục! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0058](../knowledge/comments-qltk/8432/CMT-0058-khong-khop.md) | không khớp! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0059](../knowledge/comments-qltk/8432/CMT-0059-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0060](../knowledge/comments-qltk/8432/CMT-0060-nen-tu-vanity-su-dung-van-nhua-hoac-plywood-khang.md) | nền tủ vanity sử dụng ván nhựa hoặc plywood kháng nước! | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0061](../knowledge/comments-qltk/8432/CMT-0061-hop-20x20-hoac-25x25-hoac-inox-dap.md) | hộp 20x20 hoặc 25x25, hoặc inox dập! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0062](../knowledge/comments-qltk/8432/CMT-0062-moc-treo-inox-hoac-ngam-am-duong.md) | móc treo inox hoặc ngàm âm dương! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0063](../knowledge/comments-qltk/8432/CMT-0063-nhich-tu-vo-1-xiu-de-chong-nuoc.md) | nhích tù vô 1 xíu để chống nước! | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0064](../knowledge/comments-qltk/8432/CMT-0064-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0065](../knowledge/comments-qltk/8432/CMT-0065-chi-thach-cao-son-nuoc.md) | chỉ thạch cao sơn nước! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0066](../knowledge/comments-qltk/8432/CMT-0066-hatch-lai-van-go-doc.md) | hatch lại vân gỗ dọc! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0067](../knowledge/comments-qltk/8432/CMT-0067-nen-binh-cung-kich-thuoc-cau-tao-voi-ke-tu-bep-co.md) | nên binh cùng kích thước & cấu tạo với kệ tủ bếp! có thể thay đổi hình dáng trụ inox! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0068](../knowledge/comments-qltk/8432/CMT-0068-tam-mat-top-phu-qua-canh.md) | tấm mặt top phủ qua cánh! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0069](../knowledge/comments-qltk/8432/CMT-0069-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0070](../knowledge/comments-qltk/8432/CMT-0070-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0071](../knowledge/comments-qltk/8432/CMT-0071-kiem-tra-co-can-vach-dau-giuong-khong.md) | kiểm tra có cấn vách đầu giường không? | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0072](../knowledge/comments-qltk/8432/CMT-0072-nen-lam-go-cnc.md) | nên làm gỗ CNC | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0073](../knowledge/comments-qltk/8432/CMT-0073-ve-chi-tiet-d-de-biet-canh-cua.md) | vẽ Chi tiết D (để biết cánh cửa) | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0074](../knowledge/comments-qltk/8432/CMT-0074-co-khoa-tu-khong.md) | có khóa tủ không? | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0075](../knowledge/comments-qltk/8432/CMT-0075-kiem-tra-day-kinh-gl-02.md) | kiểm tra dày kính GL-02? | vat-lieu | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0076](../knowledge/comments-qltk/8432/CMT-0076-ray-gan-canh-truot.md) | ray gắn cánh trượt? | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0077](../knowledge/comments-qltk/8432/CMT-0077-khong-can-ve.md) | không cần vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0078](../knowledge/comments-qltk/8432/CMT-0078-nen-lam-go-cnc.md) | nên làm gỗ CNC | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0079](../knowledge/comments-qltk/8432/CMT-0079-binh-tam-nen-di-suot.md) | binh tấm nền đi suốt! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0080](../knowledge/comments-qltk/8432/CMT-0080-chi-tran-thach-cao-son-nuoc.md) | chỉ trần thạch cao sơn nước! | tran, rem-tham | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0081](../knowledge/comments-qltk/8432/CMT-0081-ve-chi-tiet-d-de-biet-canh-cua.md) | vẽ Chi tiết D (để biết cánh cửa) | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0082](../knowledge/comments-qltk/8432/CMT-0082-bo-luon-canh-nay.md) | bỏ luôn cánh này! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0083](../knowledge/comments-qltk/8432/CMT-0083-kiem-tra-day-kinh-gl-02.md) | kiểm tra dày kính GL-02? | vat-lieu | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0084](../knowledge/comments-qltk/8432/CMT-0084-moc-treo-inox-hoac-ngam-am-duong.md) | móc treo inox hoặc ngàm âm dương | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0085](../knowledge/comments-qltk/8432/CMT-0085-ve-phu-kien-net-dut.md) | vẽ phụ kiện nét đứt! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0086](../knowledge/comments-qltk/8432/CMT-0086-binh-bang-nhau-va-chan-so.md) | binh bằng nhau và chẵn số! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0087](../knowledge/comments-qltk/8432/CMT-0087-da-quartz-day-15.md) | đá QUARTZ dày 15! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0088](../knowledge/comments-qltk/8432/CMT-0088-da-cat-chi-tiet-khong-dim-chi-chit-o-mat-dung.md) | đã cắt chi tiết, không dim chi chít ở mặt đứng! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0089](../knowledge/comments-qltk/8432/CMT-0089-chi-go-a-180x230.md) | CHỈ GỖ a=180X230 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0090](../knowledge/comments-qltk/8432/CMT-0090-chi-go-a-180x230.md) | CHỈ GỖ a=180X230 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0091](../knowledge/comments-qltk/8432/CMT-0091-ve-dong-bo-1-5.md) | vẽ đồng bộ 1/5 | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0092](../knowledge/comments-qltk/8432/CMT-0092-lo-trong-gia-treo-tv.md) | lỗ trống giá treo TV | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0093](../knowledge/comments-qltk/8432/CMT-0093-qua-kho-van.md) | quá khổ ván! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0094](../knowledge/comments-qltk/8432/CMT-0094-chia-xuong-cho-noi-van.md) | chia xương chỗ nối ván! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0095](../knowledge/comments-qltk/8432/CMT-0095-ve-moc-inox-lien-ket-hoac-ngam-am-duong.md) | vẽ móc inox liên kết hoặc ngàm âm dương! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0096](../knowledge/comments-qltk/8432/CMT-0096-don-gian-chi-da.md) | đơn giản chỉ đá! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0097](../knowledge/comments-qltk/8432/CMT-0097-ve-cung-ty-le-bo-cuc-thang-hang-de-so-sanh.md) | vẽ cùng tỷ lệ, bố cục thẳng hàng để so sánh! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0098](../knowledge/comments-qltk/8432/CMT-0098-tinh-chan-lam-roi-dieu-chinh-chieu-cao-canh-tu.md) | tính chẵn lam rồi điều chỉnh chiều cao cánh tủ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0099](../knowledge/comments-qltk/8432/CMT-0099-khong-khop.md) | không khớp! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0100](../knowledge/comments-qltk/8432/CMT-0100-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0101](../knowledge/comments-qltk/8432/CMT-0101-dong-bo-chi-tiet-profile-voi-fur-tang-1.md) | đồng bộ chi tiết profile với fur tầng 1! | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0102](../knowledge/comments-qltk/8432/CMT-0102-go-cnc.md) | gỗ CNC | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0103](../knowledge/comments-qltk/8432/CMT-0103-co-khoa-tu-khong.md) | có khóa tủ không? | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0104](../knowledge/comments-qltk/8432/CMT-0104-kiem-tra-day-kinh-ep-vai.md) | kiểm tra dày kính ép vải! | vat-lieu | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0105](../knowledge/comments-qltk/8432/CMT-0105-kiem-tra-day-kinh-ep-vai.md) | kiểm tra dày kính ép vải! | vat-lieu | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0106](../knowledge/comments-qltk/8432/CMT-0106-hatch-lai-van-go-o-cac-do-ngang.md) | hatch lại vân gỗ ở các đố ngang! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0107](../knowledge/comments-qltk/8432/CMT-0107-bo-hatch-trong-ruot-tu.md) | bỏ hatch trong ruột tủ! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0108](../knowledge/comments-qltk/8432/CMT-0108-bo-hatch.md) | bỏ hatch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0109](../knowledge/comments-qltk/8432/CMT-0109-canh-khong-dung-tran-duoc.md) | cánh không đụng trần được! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0110](../knowledge/comments-qltk/8432/CMT-0110-binh-co-ngan-du-treo-ao-dai.md) | binh có ngăn đủ treo áo dài! | fur-co-dinh, wc | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0111](../knowledge/comments-qltk/8432/CMT-0111-khoa.md) | khóa? | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0112](../knowledge/comments-qltk/8432/CMT-0112-kiem-tra-day-kinh-ep-vai.md) | kiểm tra dày kính ép vải! | vat-lieu | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0113](../knowledge/comments-qltk/8432/CMT-0113-khong-can-ve.md) | không cần vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0114](../knowledge/comments-qltk/8432/CMT-0114-den-o-dau-khong-khop-voi-mat-cat-b-b.md) | đèn ở đâu? không khớp với mặt cắt B-B! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0115](../knowledge/comments-qltk/8432/CMT-0115-khoa.md) | khóa? | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0116](../knowledge/comments-qltk/8432/CMT-0116-su-dung-lai-nhung-chi-da-co-nhe.md) | sử dụng lại những chỉ đã có nhé! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0117](../knowledge/comments-qltk/8432/CMT-0117-khong-hatch.md) | không hatch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0118](../knowledge/comments-qltk/8432/CMT-0118-khong-hatch.md) | không hatch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0119](../knowledge/comments-qltk/8432/CMT-0119-doi-vi-tri-cat-b-b.md) | đổi vị trí cắt B-B | fur-co-dinh | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0120](../knowledge/comments-qltk/8432/CMT-0120-khong-dim-chi-chit.md) | không dim chi chít! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0121](../knowledge/comments-qltk/8432/CMT-0121-canh-mo-phai-cung-chieu-voi-cua-tu-lanh.md) | cánh mở phải cùng chiều với cửa tủ lạnh! | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0122](../knowledge/comments-qltk/8432/CMT-0122-chi-tiet-khong-on.md) | chi tiết không ổn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0123](../knowledge/comments-qltk/8432/CMT-0123-khong-gan-duoc-ban-le.md) | không gắn được bản lề! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0124](../knowledge/comments-qltk/8432/CMT-0124-ve-khong-khop-kho-hieu.md) | vẽ không khớp, khó hiểu! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0125](../knowledge/comments-qltk/8432/CMT-0125-khong-hatch.md) | không hatch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0126](../knowledge/comments-qltk/8432/CMT-0126-khong-hatch.md) | không hatch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0127](../knowledge/comments-qltk/8432/CMT-0127-nang-thanh-treo-len-1900.md) | nâng thanh treo lên 1900 | fur-co-dinh, wc | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0128](../knowledge/comments-qltk/8432/CMT-0128-hatch-van-go-doc.md) | hatch vân gỗ dọc! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0129](../knowledge/comments-qltk/8432/CMT-0129-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0130](../knowledge/comments-qltk/8432/CMT-0130-khong-hatch-trong-ruot.md) | không hatch trong ruột! | fur-co-dinh | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0131](../knowledge/comments-qltk/8432/CMT-0131-chinh-theo-comment-tu-ao-tang-1.md) | chỉnh theo comment tủ áo tầng 1! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0132](../knowledge/comments-qltk/8432/CMT-0132-binh-dong-bo-chi-tiet-voi-tu-ao-tang-1.md) | binh đồng bộ chi tiết với tủ áo tầng 1! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0133](../knowledge/comments-qltk/8432/CMT-0133-nang-thanh-treo-cao-len.md) | nâng thanh treo cao lên! | fur-co-dinh, wc | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0134](../knowledge/comments-qltk/8432/CMT-0134-khong-co-cho-du-treo-ao-dai.md) | không có chỗ đủ treo áo dài! | fur-co-dinh, wc | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0135](../knowledge/comments-qltk/8432/CMT-0135-khoa.md) | khóa? | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0136](../knowledge/comments-qltk/8432/CMT-0136-dong-bo-chi-tiet.md) | đồng bộ chi tiết! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0137](../knowledge/comments-qltk/8432/CMT-0137-khoa.md) | khóa? | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0138](../knowledge/comments-qltk/8432/CMT-0138-canh-tu-mdf-25-chay-profile-roi-son-phu-hoac-dan-g.md) | cánh tủ: MDF 25 chạy profile, rồi sơn phủ hoặc dán giấy luôn! không đóng chỉ gỗ! | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0139](../knowledge/comments-qltk/8432/CMT-0139-dim-kich-thuoc-tung-module-tu-khong-dim-lung-tung.md) | dim kích thước từng module tủ, không dim lung tung! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0140](../knowledge/comments-qltk/8432/CMT-0140-chinh-theo-comment-tu-ao-tang-1.md) | chỉnh theo comment tủ áo tầng 1! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0141](../knowledge/comments-qltk/8432/CMT-0141-dong-bo-chi-tiet.md) | đồng bộ chi tiết! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0142](../knowledge/comments-qltk/8432/CMT-0142-khong-can-ve.md) | không cần vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0143](../knowledge/comments-qltk/8432/CMT-0143-dong-bo-chi-tiet-canh-tu.md) | đồng bộ chi tiết cánh tủ! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0144](../knowledge/comments-qltk/8432/CMT-0144-mdf-chay-profile-roi-son-phu-luon-khong-dong-chi-g.md) | MDF chạy profile, rồi sơn phủ luôn! không đóng chỉ gỗ! | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0562](../knowledge/comments-qltk/8432/CMT-0562-so-luong-ban-ve-trong-ho-so-stt-va-tong-so-ban-ve.md) | số lượng bản vẽ trong hồ sơ, STT và tổng số bản vẽ phải khớp với nhau! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0563](../knowledge/comments-qltk/8432/CMT-0563-kiem-tra-toan-bo-khung-ten.md) | kiểm tra toàn bộ khung tên! | khung-ten, bia-danh-muc | CD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0564](../knowledge/comments-qltk/8432/CMT-0564-cat-o-bac-7.md) | cắt ở bậc 7 | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0565](../knowledge/comments-qltk/8432/CMT-0565-tu-bac-8-ve-net-dut.md) | từ bậc 8 vẽ nét đứt! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0566](../knowledge/comments-qltk/8432/CMT-0566-chinh-bac-kien-truc-phai-khoanh-may.md) | chỉnh bậc kiến trúc phải khoanh mây! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0567](../knowledge/comments-qltk/8432/CMT-0567-vach-kien-truc-lam-gi-co-ma-w0b.md) | vách kiến trúc làm gì có mà W0b? | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0568](../knowledge/comments-qltk/8432/CMT-0568-chenh-cote.md) | chênh cote? | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0569](../knowledge/comments-qltk/8432/CMT-0569-chenh-cote.md) | chênh cote? | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0570](../knowledge/comments-qltk/8432/CMT-0570-khong-dieu-chinh-thi-phai-ve-lai-nhu-mb-kien-truc.md) | không điều chỉnh thì phải vẽ lại như MB kiến trúc, hoặc xóa ở MB kiến trúc nếu thấy không liên quan! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0571](../knowledge/comments-qltk/8432/CMT-0571-neu-duoc-thi-giu-tuong-nay-cua-kien-truc-doi-chi-m.md) | nếu được thì giữ tường này của kiến trúc, dời chi mà dời có chút xíu! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0572](../knowledge/comments-qltk/8432/CMT-0572-khong-khop-mb-kich-thuoc.md) | không khớp MB kích thước! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0573](../knowledge/comments-qltk/8432/CMT-0573-net-gi.md) | nét gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0574](../knowledge/comments-qltk/8432/CMT-0574-kiem-tra-khong-on.md) | kiểm tra, không ổn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0575](../knowledge/comments-qltk/8432/CMT-0575-net-chenh-cote.md) | nét chênh cote? | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0576](../knowledge/comments-qltk/8432/CMT-0576-vach-hoan-thien-vua-trat.md) | VÁCH HOÀN THIỆN VỮA TRÁT | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0577](../knowledge/comments-qltk/8432/CMT-0577-ghi-chu-neu-khong-son-lot.md) | ghi chú nếu không sơn lót! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0578](../knowledge/comments-qltk/8432/CMT-0578-can-dim-day-tuong-xay-moi.md) | cần dim dày tường xây mới! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0579](../knowledge/comments-qltk/8432/CMT-0579-ve-tay-vin-cau-thang.md) | vẽ tay vịn cầu thang! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0580](../knowledge/comments-qltk/8432/CMT-0580-vien-duoi-de-ben-mbht-san.md) | viên đuổi để bên MBHT sàn! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0581](../knowledge/comments-qltk/8432/CMT-0581-cho-nay-bi-lo-gach.md) | chỗ này bị lỡ gạch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0582](../knowledge/comments-qltk/8432/CMT-0582-duoi-bi-lo-gach.md) | đuổi bị lỡ gạch! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0583](../knowledge/comments-qltk/8432/CMT-0583-bo-tri-moi-ben-3-ghe-di-em-khi-ngoi-dau-ban-thi-ng.md) | bố trí mỗi bên 3 ghế đi em, khi ngồi đầu bàn thì người ta kéo lại, | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0584](../knowledge/comments-qltk/8432/CMT-0584-ghi-sai.md) | ghi sai! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0585](../knowledge/comments-qltk/8432/CMT-0585-ghi-sai.md) | ghi sai! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0586](../knowledge/comments-qltk/8432/CMT-0586-ghi-sai.md) | ghi sai! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0587](../knowledge/comments-qltk/8432/CMT-0587-ghi-sai.md) | ghi sai! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0588](../knowledge/comments-qltk/8432/CMT-0588-ghe-ngan-lai-dat-giua-tuong-thi-dep-hon.md) | ghế ngắn lại, đặt giữa tường thì đẹp hơn! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0589](../knowledge/comments-qltk/8432/CMT-0589-net-gi-phai-dong-bo-tat-ca-mb.md) | nét gì? phải đồng bộ tất cả MB | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0590](../knowledge/comments-qltk/8432/CMT-0590-net-gi.md) | nét gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0591](../knowledge/comments-qltk/8432/CMT-0591-da-cau-thang-dau.md) | dạ cầu thang đâu? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0592](../knowledge/comments-qltk/8432/CMT-0592-da-cau-thang.md) | dạ cầu thang? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0593](../knowledge/comments-qltk/8432/CMT-0593-ve-gi.md) | vẽ gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0594](../knowledge/comments-qltk/8432/CMT-0594-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0595](../knowledge/comments-qltk/8432/CMT-0595-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0596](../knowledge/comments-qltk/8432/CMT-0596-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0597](../knowledge/comments-qltk/8432/CMT-0597-giong-nhau-khong.md) | giống nhau không? | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0598](../knowledge/comments-qltk/8432/CMT-0598-ghi-chu-chi-tran.md) | ghi chú chỉ trần! | tran, rem-tham | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0599](../knowledge/comments-qltk/8432/CMT-0599-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0600](../knowledge/comments-qltk/8432/CMT-0600-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0601](../knowledge/comments-qltk/8432/CMT-0601-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0602](../knowledge/comments-qltk/8432/CMT-0602-xuatt-hien-net-la.md) | xuấtt hiện nét lạ? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0603](../knowledge/comments-qltk/8432/CMT-0603-giat-cap-can-doi-giuong-dep-hon.md) | giật cấp cân đối giường đẹp hơn! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0604](../knowledge/comments-qltk/8432/CMT-0604-den-lech-ban-an-chinh-lai-ban-an.md) | đèn lệch bàn ăn, chỉnh lại bàn ăn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0605](../knowledge/comments-qltk/8432/CMT-0605-nhich-den-giua-cua.md) | nhích đèn giữa cửa! | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0606](../knowledge/comments-qltk/8432/CMT-0606-giat-cap-can-doi-giuong-dep-hon.md) | giật cấp cân đối giường đẹp hơn! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0607](../knowledge/comments-qltk/8432/CMT-0607-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0608](../knowledge/comments-qltk/8432/CMT-0608-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0609](../knowledge/comments-qltk/8432/CMT-0609-thieu-ghi-chu.md) | thiếu ghi chú! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0610](../knowledge/comments-qltk/8432/CMT-0610-thieu-ghi-chu.md) | thiếu ghi chú! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0611](../knowledge/comments-qltk/8432/CMT-0611-co-dieu-chinh-vi-tri.md) | có điều chỉnh vị trí! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0612](../knowledge/comments-qltk/8432/CMT-0612-thieu-ghi-chu.md) | thiếu ghi chú! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0613](../knowledge/comments-qltk/8432/CMT-0613-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0614](../knowledge/comments-qltk/8432/CMT-0614-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0615](../knowledge/comments-qltk/8432/CMT-0615-he-thong-dieu-hoa-khong-khi.md) | HỆ THỐNG ĐIỀU HÒA KHÔNG KHÍ | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0616](../knowledge/comments-qltk/8432/CMT-0616-dhkk.md) | ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0617](../knowledge/comments-qltk/8432/CMT-0617-dhkk.md) | ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0618](../knowledge/comments-qltk/8432/CMT-0618-dieu-chinh-vi-tri.md) | điều chỉnh vị trí! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0619](../knowledge/comments-qltk/8432/CMT-0619-len-tang-2-thi-thay-du-bac-thang.md) | lên tầng 2 thì thấy đủ bậc thang! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0620](../knowledge/comments-qltk/8432/CMT-0620-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0621](../knowledge/comments-qltk/8432/CMT-0621-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0622](../knowledge/comments-qltk/8432/CMT-0622-khong-khop-kich-thuoc.md) | không khớp kích thước! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0623](../knowledge/comments-qltk/8432/CMT-0623-net-gi.md) | nét gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0624](../knowledge/comments-qltk/8432/CMT-0624-khong-dieu-chinh-thi-phai-ve-giong-kien-truc.md) | không điều chỉnh thì phải vẽ giống kiến trúc! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0625](../knowledge/comments-qltk/8432/CMT-0625-keo-ra-lay-het-ban-cong.md) | kéo ra lấy hết ban công! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0626](../knowledge/comments-qltk/8432/CMT-0626-keo-ra-lay-het-ban-cong.md) | kéo ra lấy hết ban công! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0627](../knowledge/comments-qltk/8432/CMT-0627-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0628](../knowledge/comments-qltk/8432/CMT-0628-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0629](../knowledge/comments-qltk/8432/CMT-0629-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0630](../knowledge/comments-qltk/8432/CMT-0630-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0631](../knowledge/comments-qltk/8432/CMT-0631-chinh-vach-de-fur-2-ben-bang-nhau.md) | chỉnh vách, để fur 2 bên bằng nhau! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0632](../knowledge/comments-qltk/8432/CMT-0632-ve-du-cau-thang.md) | vẽ đủ cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0633](../knowledge/comments-qltk/8432/CMT-0633-ve-du-cau-thang.md) | vẽ đủ cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0634](../knowledge/comments-qltk/8432/CMT-0634-phong-nay-thieu-tv.md) | phòng này thiếu TV? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0635](../knowledge/comments-qltk/8432/CMT-0635-ve-du-cau-thang.md) | vẽ đủ cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0636](../knowledge/comments-qltk/8432/CMT-0636-ve-du-cau-thang.md) | vẽ đủ cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0637](../knowledge/comments-qltk/8432/CMT-0637-net-gi-nhieu-the.md) | nét gì nhiều thế? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0638](../knowledge/comments-qltk/8432/CMT-0638-o-cua-chi-co-net-chenh-cote.md) | ở cửa chỉ có nét chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0639](../knowledge/comments-qltk/8432/CMT-0639-chinh-khop-mb-kich-thuoc.md) | chỉnh khớp MB kích thước! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0640](../knowledge/comments-qltk/8432/CMT-0640-net-chenh-cote.md) | nét chênh cote? | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0641](../knowledge/comments-qltk/8432/CMT-0641-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0642](../knowledge/comments-qltk/8432/CMT-0642-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0643](../knowledge/comments-qltk/8432/CMT-0643-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0644](../knowledge/comments-qltk/8432/CMT-0644-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0645](../knowledge/comments-qltk/8432/CMT-0645-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0646](../knowledge/comments-qltk/8432/CMT-0646-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0647](../knowledge/comments-qltk/8432/CMT-0647-tat-rem.md) | tắt rèm! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0648](../knowledge/comments-qltk/8432/CMT-0648-tat-fur.md) | tắt fur | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0649](../knowledge/comments-qltk/8432/CMT-0649-tat-fur.md) | tắt fur | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0650](../knowledge/comments-qltk/8432/CMT-0650-tat-fur.md) | tắt fur | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0651](../knowledge/comments-qltk/8432/CMT-0651-tat-fur.md) | tắt fur | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0652](../knowledge/comments-qltk/8432/CMT-0652-tat-fur.md) | tắt fur | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0653](../knowledge/comments-qltk/8432/CMT-0653-tat-fur.md) | tắt fur | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0654](../knowledge/comments-qltk/8432/CMT-0654-ghi-chu-chi-tran.md) | ghi chú chỉ trần? | tran, rem-tham | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0655](../knowledge/comments-qltk/8432/CMT-0655-deu-400-dep-hon.md) | đều 400 đẹp hơn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0656](../knowledge/comments-qltk/8432/CMT-0656-ve-cau-thang-con-tang-3.md) | vẽ cầu thang, còn tầng 3 | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0657](../knowledge/comments-qltk/8432/CMT-0657-ve-cau-thang-con-tang-3.md) | vẽ cầu thang, còn tầng 3 | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0658](../knowledge/comments-qltk/8432/CMT-0658-giat-cap-deu-dep-hon.md) | giật cấp đều đẹp hơn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0659](../knowledge/comments-qltk/8432/CMT-0659-tran-thach-cao-duc.md) | TRẦN THẠCH CAO ĐÚC | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0660](../knowledge/comments-qltk/8432/CMT-0660-co-lien-quan-khong.md) | có liên quan không? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0661](../knowledge/comments-qltk/8432/CMT-0661-truc-dam-len.md) | trục đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0662](../knowledge/comments-qltk/8432/CMT-0662-chinh-den-lien-quan-khi-chinh-tran.md) | chỉnh đèn liên quan, khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0663](../knowledge/comments-qltk/8432/CMT-0663-chinh-khi-chinh-tran.md) | chỉnh khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0664](../knowledge/comments-qltk/8432/CMT-0664-chinh-khi-chinh-tran.md) | chỉnh khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0665](../knowledge/comments-qltk/8432/CMT-0665-ve-dung-cau-thang.md) | vẽ đúng cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0666](../knowledge/comments-qltk/8432/CMT-0666-ve-dung-cau-thang.md) | vẽ đúng cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0667](../knowledge/comments-qltk/8432/CMT-0667-chinh-den-lien-quan-khi-chinh-tran.md) | chỉnh đèn liên quan, khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0668](../knowledge/comments-qltk/8432/CMT-0668-truc-dam-len.md) | trục đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0669](../knowledge/comments-qltk/8432/CMT-0669-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0670](../knowledge/comments-qltk/8432/CMT-0670-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0671](../knowledge/comments-qltk/8432/CMT-0671-thieu-ghi-chu-l01-l02-l03-l05-lt-14.md) | thiếu ghi chú: L01; L02; L03; L05; LT-14 | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0672](../knowledge/comments-qltk/8432/CMT-0672-chinh-khi-chinh-tran.md) | chỉnh khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0673](../knowledge/comments-qltk/8432/CMT-0673-chinh-khi-chinh-tran.md) | chỉnh khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0674](../knowledge/comments-qltk/8432/CMT-0674-ve-dung-cau-thang.md) | vẽ đúng cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0675](../knowledge/comments-qltk/8432/CMT-0675-ve-dung-cau-thang.md) | vẽ đúng cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0676](../knowledge/comments-qltk/8432/CMT-0676-he-thong-dhkk.md) | HỆ THỐNG ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0677](../knowledge/comments-qltk/8432/CMT-0677-he-thong-dhkk.md) | HỆ THỐNG ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0678](../knowledge/comments-qltk/8432/CMT-0678-dhkk.md) | ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0679](../knowledge/comments-qltk/8432/CMT-0679-chinh-khi-chinh-tran.md) | chỉnh khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0680](../knowledge/comments-qltk/8432/CMT-0680-chinh-khi-chinh-tran.md) | chỉnh khi chỉnh trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0681](../knowledge/comments-qltk/8432/CMT-0681-ve-dung-cau-thang.md) | vẽ đúng cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0682](../knowledge/comments-qltk/8432/CMT-0682-ve-dung-cau-thang.md) | vẽ đúng cầu thang | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0683](../knowledge/comments-qltk/8432/CMT-0683-tang-3-cau-thang-ket-thuc-ve-lai-cho-dung.md) | Tầng 3 cầu thang kết thúc, vẽ lại cho đúng! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0684](../knowledge/comments-qltk/8432/CMT-0684-kien-truc-khong-co-vach-nay.md) | kiến trúc không có vách này! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0685](../knowledge/comments-qltk/8432/CMT-0685-cua-nay-khong-giong-kien-truc.md) | cửa này không giống kiến trúc? | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0686](../knowledge/comments-qltk/8432/CMT-0686-kien-truc-co-cua.md) | kiến trúc có cửa? | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0687](../knowledge/comments-qltk/8432/CMT-0687-tat-ca-nhung-vi-tri-khong-danh-dau-dieu-chinh-phai.md) | tất cả những vị trí không đánh dấu điều chỉnh phải vẽ đúng kiến trúc! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0688](../knowledge/comments-qltk/8432/CMT-0688-tay-vin-cau-thang.md) | tay vịn cầu thang? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0689](../knowledge/comments-qltk/8432/CMT-0689-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0690](../knowledge/comments-qltk/8432/CMT-0690-tay-vin-cau-thang-chinh-luon-o-tang-1-2.md) | tay vịn cầu thang, chỉnh luôn ổ tầng 1, 2 | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0691](../knowledge/comments-qltk/8432/CMT-0691-kiem-tra-net-vach-ngoai.md) | kiểm tra nét vách ngoài! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0692](../knowledge/comments-qltk/8432/CMT-0692-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0693](../knowledge/comments-qltk/8432/CMT-0693-chenh-cote.md) | chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0694](../knowledge/comments-qltk/8432/CMT-0694-vien-duoi-chuyen-qua-mb-hoan-thien-san.md) | viên đuổi chuyển qua MB hoàn thiện sàn! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0695](../knowledge/comments-qltk/8432/CMT-0695-kiem-tra-bo-sung-cac-pheu-san-ngoai-san-cua-kien-t.md) | kiểm tra bổ sung các phễu sàn ngoài sân của kiến trúc | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0696](../knowledge/comments-qltk/8432/CMT-0696-len-chan-gach-ngoai-san.md) | len chân gạch ngoài sân? | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0697](../knowledge/comments-qltk/8432/CMT-0697-khong-bo-tri-sat-vach-duoc-a.md) | không bố trí sát vách được à? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0698](../knowledge/comments-qltk/8432/CMT-0698-bep-ngoai-troi.md) | BẾP NGOÀI TRỜI? | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0699](../knowledge/comments-qltk/8432/CMT-0699-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0700](../knowledge/comments-qltk/8432/CMT-0700-1-net-chenh-cote.md) | 1 nét chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0701](../knowledge/comments-qltk/8432/CMT-0701-1-net-chenh-cote.md) | 1 nét chênh cote! | san | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0702](../knowledge/comments-qltk/8432/CMT-0702-cap-nhat-sofa-3d.md) | cập nhật sofa 3D! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0703](../knowledge/comments-qltk/8432/CMT-0703-khong-ve-ghe-khuat-trong-ban.md) | không vẽ ghế khuất trong bàn! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0704](../knowledge/comments-qltk/8432/CMT-0704-tat-rem.md) | tắt rèm | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0705](../knowledge/comments-qltk/8432/CMT-0705-tat-rem.md) | tắt rèm | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0706](../knowledge/comments-qltk/8432/CMT-0706-tat-rem.md) | tắt rèm | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0707](../knowledge/comments-qltk/8432/CMT-0707-tat-rem.md) | tắt rèm | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0708](../knowledge/comments-qltk/8432/CMT-0708-tat-rem.md) | tắt rèm | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0709](../knowledge/comments-qltk/8432/CMT-0709-tat-rem.md) | tắt rèm | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0710](../knowledge/comments-qltk/8432/CMT-0710-tran-kien-truc.md) | TRẦN KIẾN TRÚC | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0711](../knowledge/comments-qltk/8432/CMT-0711-ve-du-net-ngoai-ban-cong.md) | vẽ đủ nét ngoài ban công! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0712](../knowledge/comments-qltk/8432/CMT-0712-ve-du-net-ngoai-ban-cong.md) | vẽ đủ nét ngoài ban công! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0713](../knowledge/comments-qltk/8432/CMT-0713-tran-kien-truc.md) | TRẦN KIẾN TRÚC | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0714](../knowledge/comments-qltk/8432/CMT-0714-tat-fur.md) | tắt fur! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0715](../knowledge/comments-qltk/8432/CMT-0715-chinh-den-can-doi.md) | chỉnh đèn cân đối! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0716](../knowledge/comments-qltk/8432/CMT-0716-giua-cua.md) | giữa cửa! | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0717](../knowledge/comments-qltk/8432/CMT-0717-giua-cua.md) | giữa cửa! | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0718](../knowledge/comments-qltk/8432/CMT-0718-chinh-bo-sung-dim-sau-khi-chinh-den-can-doi.md) | chỉnh & bổ sung dim sau khi chỉnh đèn cân đối! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0719](../knowledge/comments-qltk/8432/CMT-0719-l-05-la-spotlight.md) | L-05 là spotlight! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0720](../knowledge/comments-qltk/8432/CMT-0720-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0721](../knowledge/comments-qltk/8432/CMT-0721-co-bo-tri-den-ngoai-nha-khong.md) | có bố trí đèn ngoài nhà không? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0722](../knowledge/comments-qltk/8432/CMT-0722-chinh-bo-sung-dim-sau-khi-chinh-den-can-doi.md) | chỉnh & bổ sung dim sau khi chỉnh đèn cân đối! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0723](../knowledge/comments-qltk/8432/CMT-0723-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0724](../knowledge/comments-qltk/8432/CMT-0724-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0725](../knowledge/comments-qltk/8432/CMT-0725-thieu-l-04.md) | thiếu L-04 | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0726](../knowledge/comments-qltk/8432/CMT-0726-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0727](../knowledge/comments-qltk/8432/CMT-0727-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0728](../knowledge/comments-qltk/8432/CMT-0728-truc-dinh-vi-dam-len.md) | trục định vị đậm lên! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0729](../knowledge/comments-qltk/8432/CMT-0729-chinh-dim-sau-khi-chinh-den-can-doi.md) | chỉnh dim sau khi chỉnh đèn cân đối! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0730](../knowledge/comments-qltk/8432/CMT-0730-he-thong-dhkk.md) | HỆ THỐNG ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0731](../knowledge/comments-qltk/8432/CMT-0731-dhkk.md) | ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0732](../knowledge/comments-qltk/8432/CMT-0732-he-thong-dhkk.md) | HỆ THỐNG ĐHKK | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0733](../knowledge/comments-qltk/8432/CMT-0733-phai-khop.md) | phải khớp! | kich-thuoc | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0734](../knowledge/comments-qltk/8432/CMT-0734-hatch-giong-nhau-giong-ky-hieu-o-ghi-chu.md) | hatch giống nhau & giống ký hiệu ở ghi chú! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0735](../knowledge/comments-qltk/8432/CMT-0735-ly-do-khoanh-may.md) | lý do khoanh mây? | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0736](../knowledge/comments-qltk/8432/CMT-0736-so-bac-sai-voi-mb-kien-truc.md) | số bậc sai với MB kiến trúc! | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0737](../knowledge/comments-qltk/8432/CMT-0737-chenh-cote.md) | chênh cote? | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0738](../knowledge/comments-qltk/8432/CMT-0738-bac-thang-net-thay.md) | bậc thang nét thấy! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0739](../knowledge/comments-qltk/8432/CMT-0739-kiem-tra-ve-khung-do-cua-full-day-vach.md) | kiểm tra: vẽ khung đố cửa full dày vách | cua | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0740](../knowledge/comments-qltk/8432/CMT-0740-sai-so-bac.md) | sai số bậc! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0741](../knowledge/comments-qltk/8432/CMT-0741-kiem-tra-tl-02-vi-tri-gach-mau-nhat-dang-bi-lung-t.md) | kiểm tra TL-02: vị trí gạch màu nhạt đang bị lung tung không phân biệt được! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0742](../knowledge/comments-qltk/8432/CMT-0742-bac-thang-son-vai-bua-la-troc-het-chon-go-mau-nhat.md) | bậc thang sơn vài bữa là tróc hết! Chọn gỗ màu nhạt đánh PU hoặc ốp đá màu kem! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0743](../knowledge/comments-qltk/8432/CMT-0743-chot-nhung-so-can-dim.md) | chốt những số cần dim! | kich-thuoc | DD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0744](../knowledge/comments-qltk/8432/CMT-0744-cao-do.md) | cao độ? | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0745](../knowledge/comments-qltk/8432/CMT-0745-kiem-tra-gach-san-wc2.md) | kiểm tra gạch sàn WC2? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0746](../knowledge/comments-qltk/8432/CMT-0746-kiem-tra-gach-san-wc2.md) | kiểm tra gạch sàn WC2? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0747](../knowledge/comments-qltk/8432/CMT-0747-kiem-tra-khong-phai-rem-cuon.md) | kiểm tra: không phải rèm cuộn! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0748](../knowledge/comments-qltk/8432/CMT-0748-chi-tran-the-hien-ben-day.md) | chỉ trần thể hiện bên đây! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0749](../knowledge/comments-qltk/8432/CMT-0749-chi-tran-ghi-ben-mbht-tran.md) | chỉ trần ghi bên MBHT trần! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0750](../knowledge/comments-qltk/8432/CMT-0750-tran-c3-lam-thach-cao-ron-am-son-nuoc-dep-hon-lam.md) | trần C3 làm thạch cao ron âm sơn nước đẹp hơn! làm trần MDF phải xử lý mối nối ván! | fur-co-dinh, fur-roi | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0751](../knowledge/comments-qltk/8432/CMT-0751-chi-nhua-de-lam-vach-chi-tran-lam-chi-thach-cao.md) | chỉ nhựa để làm vách, chỉ trần làm chỉ thạch cao! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0752](../knowledge/comments-qltk/8432/CMT-0752-sao-khong-cho-tran-cao-dong-bo-bang-nhau.md) | sao không cho trần cao đồng bộ bằng nhau? | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0753](../knowledge/comments-qltk/8432/CMT-0753-mdung-1-cat-qua-cau-thang-dau-co-cho-nao-view-thay.md) | MĐứng 1 cắt qua cầu thang, đâu có chỗ nào view thấy được cầu thang như này! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0754](../knowledge/comments-qltk/8432/CMT-0754-ghi-chu-dat-ten-chi-vach-phan-vach-ngoai-son-nuoc.md) | ghi chú & đặt tên chỉ vách, phần vách ngoài sơn nước EP-02, chỉ vách nên làm chỉ nhựa sơn nước luôn! | vat-lieu, ky-hieu-quy-uoc | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0755](../knowledge/comments-qltk/8432/CMT-0755-co-lam-chi-khung-bao-cua-khong.md) | có làm chỉ khung bao cửa không? | cua | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0756](../knowledge/comments-qltk/8432/CMT-0756-2-tran-nen-cao-nhau-de-2-chi-tran-giong-nhau.md) | 2 trần nên cao = nhau để 2 chỉ trần giống nhau! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0757](../knowledge/comments-qltk/8432/CMT-0757-hoan-thien-vach.md) | hoàn thiện vách? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0758](../knowledge/comments-qltk/8432/CMT-0758-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0759](../knowledge/comments-qltk/8432/CMT-0759-ve-du-chi-vach-nhu-m-dung-3-cat-qua.md) | vẽ đủ chỉ vách như M Đứng 3 cắt qua! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0760](../knowledge/comments-qltk/8432/CMT-0760-truc-chu-so-ty-le-nho-lai-cho-phu-hop-voi-hinh-ve.md) | trục & chữ số tỷ lệ nhỏ lại, cho phù hợp với hình vẽ! (chỉnh hết các MBĐV) | dinh-vi | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0761](../knowledge/comments-qltk/8432/CMT-0761-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0762](../knowledge/comments-qltk/8432/CMT-0762-xu-ky-chi-tran.md) | xử ký chỉ trần! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0763](../knowledge/comments-qltk/8432/CMT-0763-co-chi-vach-khong-bo-sung-mdung-2.md) | có chỉ vách không? bổ sung MĐứng 2! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0764](../knowledge/comments-qltk/8432/CMT-0764-ghi-chu-rem-hoac-tat.md) | ghi chú rèm hoặc tắt! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0765](../knowledge/comments-qltk/8432/CMT-0765-ghi-chu-rem-hoac-tat.md) | ghi chú rèm hoặc tắt! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0766](../knowledge/comments-qltk/8432/CMT-0766-nen-binh-dong-bo-cao-do-hoc-rem.md) | nên binh đồng bộ cao độ hốc rèm! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0767](../knowledge/comments-qltk/8432/CMT-0767-khong-phai-rem-cuon-khong-tha-tu-tren-tran.md) | không phải rèm cuộn, không thả từ trên trần! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0768](../knowledge/comments-qltk/8432/CMT-0768-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0769](../knowledge/comments-qltk/8432/CMT-0769-vach-dau-giuong-nen-trien-khai-theo-fur-fix.md) | vách đầu giường nên triển khai theo fur fix! | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0770](../knowledge/comments-qltk/8432/CMT-0770-khong-khop.md) | không khớp! | kich-thuoc | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0771](../knowledge/comments-qltk/8432/CMT-0771-giam-net.md) | giảm nét! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0772](../knowledge/comments-qltk/8432/CMT-0772-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0773](../knowledge/comments-qltk/8432/CMT-0773-chi-vach-phai-cao-dong-bo.md) | chỉ vách phải cao đồng bộ! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0774](../knowledge/comments-qltk/8432/CMT-0774-kiem-tra-ty-le-bon-cau-bi-nho-qua.md) | kiểm tra tỷ lệ bồn cầu! (bị nhỏ quá!) | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0775](../knowledge/comments-qltk/8432/CMT-0775-kiem-tra-gach-op-3d-300x600.md) | kiểm tra gạch ốp 3D: 300x600? | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0776](../knowledge/comments-qltk/8432/CMT-0776-giam-net-fur-nhe.md) | giảm nét fur nhẹ! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0777](../knowledge/comments-qltk/8432/CMT-0777-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0778](../knowledge/comments-qltk/8432/CMT-0778-kiem-tra-ty-le-bon-cau.md) | kiểm tra tỷ lệ bồn cầu! | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0779](../knowledge/comments-qltk/8432/CMT-0779-kiem-tra-hinh-dang-guong-soi-voi-3d.md) | kiểm tra hình dáng gương soi với 3D! | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0780](../knowledge/comments-qltk/8432/CMT-0780-kiem-tra-gach-op-vach-voi-3d-300x600.md) | kiểm tra gạch ốp vách với 3D: 300x600? | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0781](../knowledge/comments-qltk/8432/CMT-0781-giam-net-fur-nhe.md) | giảm nét fur nhẹ! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0782](../knowledge/comments-qltk/8432/CMT-0782-thanh-lien-ket-giu-dau-kinh-khong-the-la-thanh-u-n.md) | thanh liên kết giữ đầu kính, không thể là thanh U nhỏ xíu! | vat-lieu | DD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0783](../knowledge/comments-qltk/8432/CMT-0783-hatch-giong-nhau.md) | hatch giống nhau! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0784](../knowledge/comments-qltk/8432/CMT-0784-chenh-cote.md) | chênh cote! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0785](../knowledge/comments-qltk/8432/CMT-0785-dieu-chinh-kien-truc.md) | ĐIỀU CHỈNH KIẾN TRÚC | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0786](../knowledge/comments-qltk/8432/CMT-0786-khoanh-may-ben-mbkt.md) | khoanh mây bên MBKT! | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0787](../knowledge/comments-qltk/8432/CMT-0787-neu-ben-mbkt-khong-co-thi-dung-ve.md) | nếu bên MBKT không có thì đừng vẽ! | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0788](../knowledge/comments-qltk/8432/CMT-0788-kiem-tra-op-vach-300x600-phu-hop-hon.md) | kiểm tra: ốp vách 300x600 phù hợp hơn! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0789](../knowledge/comments-qltk/8432/CMT-0789-chinh-vach-de-chan-fur.md) | chỉnh vách để chẵn fur | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0790](../knowledge/comments-qltk/8432/CMT-0790-kiem-tra-gach-san-gach-op-vach-khac-nhau.md) | kiểm tra gạch sàn & gạch ốp vách khác nhau? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0791](../knowledge/comments-qltk/8432/CMT-0791-gach-kich-thuoc-lon-khong-lat-do-doc-duoc.md) | gạch kích thước lớn không lát đổ dốc được! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0792](../knowledge/comments-qltk/8432/CMT-0792-pheu-san-ban-cong-dau.md) | phễu sàn ban công đâu? | wc, san | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0793](../knowledge/comments-qltk/8432/CMT-0793-vien-duoi-de-ben-mbht-san.md) | viên đuổi để bên MBHT sàn! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0794](../knowledge/comments-qltk/8432/CMT-0794-len-chan-ngoai-ban-cong.md) | len chân ngoài ban công? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0795](../knowledge/comments-qltk/8432/CMT-0795-dim-gi.md) | dim gì? | kich-thuoc | DD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0796](../knowledge/comments-qltk/8432/CMT-0796-dim-gi.md) | dim gì? | kich-thuoc | DD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0797](../knowledge/comments-qltk/8432/CMT-0797-bi-lo-ra-khoi-hoc-rem.md) | bị ló ra khỏi hốc rèm! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0798](../knowledge/comments-qltk/8432/CMT-0798-tinh-lai-2-fur-nay-de-dieu-chinh-vach.md) | tính lại 2 fur này để điều chỉnh vách! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0799](../knowledge/comments-qltk/8432/CMT-0799-xem-comment-tang-1.md) | xem comment tầng 1! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0800](../knowledge/comments-qltk/8432/CMT-0800-dim-hoc-rem.md) | dim hốc rèm? | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0801](../knowledge/comments-qltk/8432/CMT-0801-dong-bo-chi-tiet-2500.md) | đồng bộ chi tiết +2500 | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0802](../knowledge/comments-qltk/8432/CMT-0802-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0803](../knowledge/comments-qltk/8432/CMT-0803-view-cat-qua-bac-thang.md) | view cắt qua bậc thang! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0804](../knowledge/comments-qltk/8432/CMT-0804-binh-chi-o-cau-thang-khong-on-xem-mat-dung-3-tang.md) | binh chỉ ở cầu thang không ổn! (xem Mặt đứng 3 Tầng 1) | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0805](../knowledge/comments-qltk/8432/CMT-0805-ve-cat-dung-view-cau-thang-binh-chi-vach-dung.md) | vẽ cắt đúng view cầu thang, binh chỉ vách đúng! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0806](../knowledge/comments-qltk/8432/CMT-0806-ve-fur-net-dut.md) | vẽ fur nét đứt! | khac | DD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0807](../knowledge/comments-qltk/8432/CMT-0807-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0808](../knowledge/comments-qltk/8432/CMT-0808-vach-dau-giuong.md) | VÁCH ĐẦU GIƯỜNG | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0809](../knowledge/comments-qltk/8432/CMT-0809-ghi-chu-chi-vach.md) | ghi chú chỉ vách? | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0810](../knowledge/comments-qltk/8432/CMT-0810-ne-view-thay-tron-cua-khong-thay-tu-nay.md) | né view, thấy trọn cửa, không thấy tủ này! | fur-co-dinh | DD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0811](../knowledge/comments-qltk/8432/CMT-0811-khong-su-dung-giuong-1500.md) | không sử dụng giường 1500! | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0812](../knowledge/comments-qltk/8432/CMT-0812-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0813](../knowledge/comments-qltk/8432/CMT-0813-vach-dau-giuong.md) | VÁCH ĐẦU GIƯỜNG | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0814](../knowledge/comments-qltk/8432/CMT-0814-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0815](../knowledge/comments-qltk/8432/CMT-0815-giam-net.md) | giảm nét! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0816](../knowledge/comments-qltk/8432/CMT-0816-chia-13-mui-theo-3d.md) | chia 13 múi theo 3D | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0817](../knowledge/comments-qltk/8432/CMT-0817-vach-dau-giuong.md) | VÁCH ĐẦU GIƯỜNG | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0818](../knowledge/comments-qltk/8432/CMT-0818-binh-tu-vua-khop-hoc-rem.md) | binh tủ vửa khớp hốc rèm! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0819](../knowledge/comments-qltk/8432/CMT-0819-ve-deu-khoang-cach.md) | vẽ đều khoảng cách! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0820](../knowledge/comments-qltk/8432/CMT-0820-chinh-mb-vach-lai-1-xiu-la-on.md) | chỉnh MB vách lại 1 xíu là ổn! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0821](../knowledge/comments-qltk/8432/CMT-0821-tag-cao-do.md) | tag cao độ | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0822](../knowledge/comments-qltk/8432/CMT-0822-dong-bo-chi-tiet.md) | đồng bộ chi tiết? | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0823](../knowledge/comments-qltk/8432/CMT-0823-dong-bo-chi-tiet.md) | đồng bộ chi tiết! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0824](../knowledge/comments-qltk/8432/CMT-0824-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0825](../knowledge/comments-qltk/8432/CMT-0825-thanh-lien-ket-giu-dau-kinh-khong-the-la-thanh-u-n.md) | thanh liên kết giữ đầu kính, không thể là thanh U nhỏ xíu! | vat-lieu | DD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0826](../knowledge/comments-qltk/8432/CMT-0826-dong-bo-cach-ghi-voi-tang-1.md) | đồng bộ cách ghi với Tầng 1 | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0827](../knowledge/comments-qltk/8432/CMT-0827-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0828](../knowledge/comments-qltk/8432/CMT-0828-thanh-lien-ket-giu-dau-kinh-khong-the-la-thanh-u-n.md) | thanh liên kết giữ đầu kính, không thể là thanh U nhỏ xíu! | vat-lieu | DD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0829](../knowledge/comments-qltk/8432/CMT-0829-ron-gach-chia-trot-quot.md) | ron gạch chia trớt quớt! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0830](../knowledge/comments-qltk/8432/CMT-0830-kiem-tra-voi-mb.md) | kiểm tra với MB! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0831](../knowledge/comments-qltk/8432/CMT-0831-chinh-hatch-co-be-tong.md) | chỉnh hatch cộ bê tông! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0832](../knowledge/comments-qltk/8432/CMT-0832-chi-cham-tu-bac-dau.md) | chỉ chấm từ bậc đầu! | cau-thang | DD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0833](../knowledge/comments-qltk/8432/CMT-0833-cho-nao-khong-thay-doi-thi-ve-giong-mb-kien-truc.md) | chỗ nào không thay đổi thì vẽ giống MB kiến trúc! | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0834](../knowledge/comments-qltk/8432/CMT-0834-dim-day-tuong-moi.md) | dim dày tường mới! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0835](../knowledge/comments-qltk/8432/CMT-0835-chinh-dam-net-tuong-phia-ngoai.md) | chỉnh đậm nét tường phía ngoài! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0836](../knowledge/comments-qltk/8432/CMT-0836-kiem-tra-vi-tri-ong-thoat-o-mb-kien-truc-bo-tri-ph.md) | kiểm tra vị trí ống thoát ở MB kiến trúc! bố trí phễu sàn sân thượng? | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0837](../knowledge/comments-qltk/8432/CMT-0837-kiem-tra-kien-truc-phia-lan-can-co-lam-len-chan-kh.md) | kiểm tra kiến trúc: phía lan can có làm len chân không? | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0838](../knowledge/comments-qltk/8432/CMT-0838-chinh-hoc-rem-vua-sat-cua-de-mat-dung-dep.md) | chỉnh hốc rèm vừa sát cửa để mặt Đứng đẹp! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0839](../knowledge/comments-qltk/8432/CMT-0839-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0840](../knowledge/comments-qltk/8432/CMT-0840-2-ben-bang-nhau.md) | 2 bên bằng nhau! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0841](../knowledge/comments-qltk/8432/CMT-0841-chinh-hoc-rem-vua-sat-cua.md) | chỉnh hốc rèm vừa sát cửa! | tran, rem-tham | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0842](../knowledge/comments-qltk/8432/CMT-0842-mbdv-co-fur.md) | MBĐV có fur! | dinh-vi, tran | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0843](../knowledge/comments-qltk/8432/CMT-0843-giam-net-chi-tiet-fur-cho-do-roi.md) | giảm nét chi tiết fur cho đỡ rối! | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0844](../knowledge/comments-qltk/8432/CMT-0844-giam-ghe-bar.md) | giảm ghế bar! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0845](../knowledge/comments-qltk/8432/CMT-0845-3d-khong-co-ghe-bar-hoi-lai-concept.md) | 3D: không có ghế bar, Hỏi lại Concept! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0846](../knowledge/comments-qltk/8432/CMT-0846-goi-400x400x120.md) | GỐI 400X400X120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0847](../knowledge/comments-qltk/8432/CMT-0847-goi-400x400x120.md) | GỐI 400X400X120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0848](../knowledge/comments-qltk/8432/CMT-0848-goi-400x400x120-fa.md) | GỐI 400X400X120 FA-...? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0849](../knowledge/comments-qltk/8432/CMT-0849-goi-400x400x120.md) | GỐI 400X400X120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0850](../knowledge/comments-qltk/8432/CMT-0850-giang-chan-lam-kim-loai-10x15-son-cung-mau-dep-hon.md) | giằng chân làm kim loại 10x15, sơn cùng màu đẹp hơn, làm gỗ 15x20 sẽ bị gãy! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0851](../knowledge/comments-qltk/8432/CMT-0851-chua-khe-ranh-o-chan-go-18-du-de-lien-ket-giang-ch.md) | chừa khe rãnh ở chân gỗ 18 đủ để liên kết giằng chân! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0852](../knowledge/comments-qltk/8432/CMT-0852-nen-lam-mat-veneer-vien-chi-go.md) | nên làm mặt veneer, viền chỉ gỗ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0853](../knowledge/comments-qltk/8432/CMT-0853-chinh-ty-le-ghe.md) | chỉnh tỷ lệ ghế! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0854](../knowledge/comments-qltk/8432/CMT-0854-goi-400x400x120.md) | GỐI 400X400X120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0855](../knowledge/comments-qltk/8432/CMT-0855-goi-400x400x120.md) | GỐI 400X400X120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0856](../knowledge/comments-qltk/8432/CMT-0856-ve-ty-le-1-10-ve-du-mat-ben.md) | vẽ tỷ lệ 1/10, vẽ đủ mặt bên! | fur-co-dinh | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0857](../knowledge/comments-qltk/8432/CMT-0857-khong-co-gi-dac-biet-de-ve-1-5.md) | không có gì đặc biệt để vẽ 1/5! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0858](../knowledge/comments-qltk/8432/CMT-0858-vach-dau-giuong.md) | VÁCH ĐẦU GIƯỜNG | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0859](../knowledge/comments-qltk/8432/CMT-0859-su-dung-nem-kich-thuoc-tieu-chuan.md) | sử dụng nệm kích thước tiêu chuẩn! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0860](../knowledge/comments-qltk/8432/CMT-0860-ngoi-voi-ban-cao-750.md) | ngồi với bàn cao 750! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0861](../knowledge/comments-qltk/8432/CMT-0861-chinh-not-dan-nong-mot-cho-dung.md) | chỉnh nốt đan nong mốt cho đúng! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0862](../knowledge/comments-qltk/8432/CMT-0862-kiem-tra-chieu-cao-mat-quay-quay-co-dat-bep-nau-ne.md) | kiểm tra chiều cao mặt quầy! quầy có đặt bếp nấu nên chiều cao thường 900, | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0863](../knowledge/comments-qltk/8432/CMT-0863-xem-lai-tieu-chuan-bai-training-cua-anh-trung.md) | xem lại tiêu chuẩn bài training của Anh Trung! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0864](../knowledge/comments-qltk/8432/CMT-0864-phong-nay-thieu-tv.md) | phòng này thiếu TV? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0865](../knowledge/comments-qltk/8432/CMT-0865-chi-am-quy-cach.md) | chỉ âm, quy cách? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0866](../knowledge/comments-qltk/8432/CMT-0866-khong-lam-mat-ban-nho-len.md) | không làm mặt bàn nhô lên! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0867](../knowledge/comments-qltk/8432/CMT-0867-sat-gia-co.md) | sắt gia cố | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0868](../knowledge/comments-qltk/8432/CMT-0868-chi-go-20x25-wd-04.md) | CHỈ GỖ 20X25 WD-04 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0869](../knowledge/comments-qltk/8432/CMT-0869-mat-veneer-vien-chi-go.md) | mặt veneer, viền chỉ gỗ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0870](../knowledge/comments-qltk/8432/CMT-0870-chi-go-20x25-wd-04.md) | CHỈ GỖ 20X25 WD-04 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0871](../knowledge/comments-qltk/8432/CMT-0871-dung-boc-vai-doan-nay-lam-melamine-van-go-cung-mau.md) | đừng bọc vải đoạn này! làm melamine vân gỗ cùng màu WD-04 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0872](../knowledge/comments-qltk/8432/CMT-0872-vat-giuong-lam-mdf-melamin-trang-thoi-chinh-luon-g.md) | vạt giường làm MDF melamin trắng thôi! chỉnh luôn giường ở tầng 1 nha! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0873](../knowledge/comments-qltk/8432/CMT-0873-truc-thep-gia-co-25x25.md) | trục thép gia cố 25x25 | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0874](../knowledge/comments-qltk/8432/CMT-0874-4-phia-giong-nhau.md) | 4 phía giống nhau! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0875](../knowledge/comments-qltk/8432/CMT-0875-da-lam-day-20-thoi.md) | đá làm dày 20 thôi! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0876](../knowledge/comments-qltk/8432/CMT-0876-chi-go-20x25-wd-04.md) | CHỈ GỖ 20X25 WD-04 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0877](../knowledge/comments-qltk/8432/CMT-0877-veneer-vien-chi-go.md) | veneer viền chỉ gỗ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0878](../knowledge/comments-qltk/8432/CMT-0878-chi-da-giong-nhau.md) | chỉ đá giống nhau! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0879](../knowledge/comments-qltk/8432/CMT-0879-hoc-tu-ngan-lai.md) | hộc tủ ngắn lại! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0880](../knowledge/comments-qltk/8432/CMT-0880-dim-khong-khop-mb.md) | dim không khớp MB! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0881](../knowledge/comments-qltk/8432/CMT-0881-tang-kich-thuoc-giang-chan.md) | tăng kích thước giằng chân! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0882](../knowledge/comments-qltk/8432/CMT-0882-chua-trang-dung-hatch-pt-02-roi-qua.md) | chừa trắng, đừng hatch PT-02, rối quá! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0883](../knowledge/comments-qltk/8432/CMT-0883-mdf-son-khong-son-veneer.md) | MDF sơn, không sơn veneer! | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0884](../knowledge/comments-qltk/8432/CMT-0884-khong-can-ve-net-dut-chi-tiet-ben-trong-giai-doan.md) | không cần vẽ nét đứt chi tiết bên trong! giai đoạn CD sẽ có Mặt cắt! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0885](../knowledge/comments-qltk/8432/CMT-0885-vat-lieu-khong-lien-quan.md) | vật liệu không liên quan?? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0886](../knowledge/comments-qltk/8432/CMT-0886-chua-trang-dung-hatch-pt-02-roi-qua.md) | chừa trắng, đừng hatch PT-02, rối quá! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0887](../knowledge/comments-qltk/8432/CMT-0887-3d-co-chi-vien.md) | 3D có chỉ viền! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0888](../knowledge/comments-qltk/8432/CMT-0888-ve-mat-ben-khong-khop-m-bang.md) | vẽ Mặt bên không khớp M bằng! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0889](../knowledge/comments-qltk/8432/CMT-0889-khong-can-ve-net-dut-chi-tiet-ben-trong-giai-doan.md) | không cần vẽ nét đứt chi tiết bên trong! giai đoạn CD sẽ có Mặt cắt! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0890](../knowledge/comments-qltk/8432/CMT-0890-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0891](../knowledge/comments-qltk/8432/CMT-0891-cung-mat-phang-khong-co-ron-se-rat-xau.md) | cùng mặt phẳng, không có ron sẽ rất xấu! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0892](../knowledge/comments-qltk/8432/CMT-0892-kiem-tra-chinh-ro-va-phu-hop-voi-so-luong-ban-ve.md) | kiểm tra: chỉnh rõ và phù hợp với số lượng bản vẽ! | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0893](../knowledge/comments-qltk/8432/CMT-0893-khung-ten.md) | khung tên? | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0894](../knowledge/comments-qltk/8432/CMT-0894-bang-qghi-chu-chung-nay-danh-cho-fitout-khong-su-d.md) | bảng qghi chú chung này dành cho fitout, không sữ dụng cho fur! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0895](../knowledge/comments-qltk/8432/CMT-0895-khung-ten.md) | khung tên? | khung-ten, bia-danh-muc | DD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0896](../knowledge/comments-qltk/8432/CMT-0896-bang-quy-uoc-vat-lieu-nay-danh-cho-fitout-ve-fur-k.md) | bảng quy ước vật liệu này dành cho fitout, vẽ fur, không có quy ước ký hiệu này! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0897](../knowledge/comments-qltk/8432/CMT-0897-3d-ong-tron.md) | 3D ống tròn? | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0898](../knowledge/comments-qltk/8432/CMT-0898-chinh-giang-lien-ket-phia-trong-chan-khong-khoet-s.md) | chỉnh giằng liên kết phía trong chân, không khoét sâu làm yếu chân! | fur-co-dinh, fur-roi | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0899](../knowledge/comments-qltk/8432/CMT-0899-chon-quy-cach-ong.md) | chọn quy cách ống! | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0900](../knowledge/comments-qltk/8432/CMT-0900-goi-tua-lung-600x400x150.md) | GỐI TỰA LƯNG 600X400X150 | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0901](../knowledge/comments-qltk/8432/CMT-0901-goi-tua-lung-600x400x150.md) | GỐI TỰA LƯNG 600X400X150 | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0902](../knowledge/comments-qltk/8432/CMT-0902-gia-co-de-chong-lat.md) | GIA CỐ ĐẾ CHỐNG LẬT | fur-co-dinh, fur-roi | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0903](../knowledge/comments-qltk/8432/CMT-0903-chinh-kich-thuoc-ghe.md) | chỉnh kích thước ghế! | fur-co-dinh, fur-roi | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0904](../knowledge/comments-qltk/8432/CMT-0904-chinh-ty-le-chan-chong-lat.md) | chỉnh tỷ lệ chân chống lật! | fur-co-dinh, fur-roi | DD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0905](../knowledge/comments-qltk/8432/CMT-0905-ho-so-trien-khai-thiet-ke-thi-cong.md) | HỒ SƠ TRIỂN KHAI THIẾT KẾ THI CÔNG | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0906](../knowledge/comments-qltk/8432/CMT-0906-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | DD |  | CS | KTV | luat-cung | nhap |
| [CMT-0162](../knowledge/comments-qltk/8436/CMT-0162-tu-van-bo-sung-cap-nhat-thiet-ke-noi-that-tang-1-k.md) | TƯ VẤN BỔ SUNG & CẬP NHẬT THIẾT KẾ NỘI THẤT_TẦNG 1 - KHU LOBBY | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0163](../knowledge/comments-qltk/8436/CMT-0163-tang-1-khu-lobby.md) | TẦNG 1 - KHU LOBBY | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0164](../knowledge/comments-qltk/8436/CMT-0164-khong-co-trong-day.md) | không có trong đây? | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0165](../knowledge/comments-qltk/8436/CMT-0165-cat-thang-theo-quy-dinh-o-bac-thu-7.md) | cắt thang theo quy định ở bậc thứ 7! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0166](../knowledge/comments-qltk/8436/CMT-0166-200-duoc-khong-em.md) | 200 được không em? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0167](../knowledge/comments-qltk/8436/CMT-0167-op-850-de-cot-vuong-luon.md) | ốp 850 để cột vuông luôn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0168](../knowledge/comments-qltk/8436/CMT-0168-ve-cau-thang-cat-quy-dinh-o-bac-thu-7-se-thay-lat.md) | Vẽ cầu thang cắt quy định ở bậc thứ 7 sẽ thấy lát sàn dưới dạ thang! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0169](../knowledge/comments-qltk/8436/CMT-0169-tuong-tu-cau-thang-ben-trai.md) | tương tự cầu thang bên trái! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0170](../knowledge/comments-qltk/8436/CMT-0170-nguoc-huong-view-voi-chi-tiet-san-f5.md) | ngược hướng view với Chi tiết sàn F5 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0171](../knowledge/comments-qltk/8436/CMT-0171-thieu-l-06.md) | thiếu L-06? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0172](../knowledge/comments-qltk/8436/CMT-0172-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0173](../knowledge/comments-qltk/8436/CMT-0173-kiem-tra-neu-vi-tri-den-ok-roi-thi-chinh-fur-theo.md) | kiểm tra: nếu vị trí đèn OK rồi thì chỉnh fur theo đèn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0174](../knowledge/comments-qltk/8436/CMT-0174-co-chinh-vi-tri-fur.md) | có chỉnh vị trí fur! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0175](../knowledge/comments-qltk/8436/CMT-0175-thieu-mb-den-san-vach-do-noi-that.md) | thiếu MB đèn sàn, vách & đồ nội thất? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0176](../knowledge/comments-qltk/8436/CMT-0176-ve-md-duoi-de-co-kich-thuoc-that-o-day.md) | vẽ MĐ duỗi để có kích thước thật ở đây! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0177](../knowledge/comments-qltk/8436/CMT-0177-keo-view-toi-vach-kinh.md) | kéo view tới vách kính | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0178](../knowledge/comments-qltk/8436/CMT-0178-den-spotlight-chieu-len.md) | ĐÈN SPOTLIGHT CHIẾU LÊN? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0179](../knowledge/comments-qltk/8436/CMT-0179-ghi-khop-voi-chi-tiet.md) | ghi khớp với chi tiết! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0180](../knowledge/comments-qltk/8436/CMT-0180-co-truc-doi-xung-roi-neu-khong-co-gi-khac-nhau-thi.md) | có trục đối xứng rồi, nếu không có gì khác nhau thì không cần vẽ bản này! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0181](../knowledge/comments-qltk/8436/CMT-0181-ve-chung-voi-md-a1-thi-khong-can-ve-2-md-nay.md) | vẽ chung với MĐ A1 thì không cần vẽ 2 MĐ này! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0182](../knowledge/comments-qltk/8436/CMT-0182-mdf-chong-am-40x150.md) | MDF CHỐNG ẨM 40x150 | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0183](../knowledge/comments-qltk/8436/CMT-0183-khong-khop.md) | không khớp! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0184](../knowledge/comments-qltk/8436/CMT-0184-view-rong-ra-moi-khop-md.md) | view rộng ra mới khớp MĐ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0185](../knowledge/comments-qltk/8436/CMT-0185-thua-xuong.md) | thừa xương! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0186](../knowledge/comments-qltk/8436/CMT-0186-thua-xuong.md) | thừa xương! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0187](../knowledge/comments-qltk/8436/CMT-0187-ve-ty-le-lon-phai-ve-dung-cau-tao.md) | vẽ tỷ lệ lớn phải vẽ đúng cấu tạo! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0188](../knowledge/comments-qltk/8436/CMT-0188-hoan-thien-mat-dua-ra-ngoai-vach-kinh.md) | hoàn thiện? mặt đưa ra ngoài vách kính? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0189](../knowledge/comments-qltk/8436/CMT-0189-thua-xuong.md) | thừa xương! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0190](../knowledge/comments-qltk/8436/CMT-0190-chinh-bo-tri-xuong-cho-hop-ly.md) | chỉnh bố trí xương cho hợp lý! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0191](../knowledge/comments-qltk/8436/CMT-0191-su-dung-xuong-thanh-phu-cua-tran-thach-cao-dong-ta.md) | sừ dụng xương thanh phụ của trần thạch cao, đóng tạo hộp! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0192](../knowledge/comments-qltk/8436/CMT-0192-khong-khop-ky-hieu-mb-tran.md) | không khớp ký hiệu MB trần! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0193](../knowledge/comments-qltk/8436/CMT-0193-thach-cao-9mm-bo-cong.md) | THẠCH CAO 9mm BO CONG | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0194](../knowledge/comments-qltk/8436/CMT-0194-thua-xuong.md) | Thừa xương | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0195](../knowledge/comments-qltk/8436/CMT-0195-thach-cao-9mm-bo-cong-ep-02.md) | THẠCH CAO 9mm BO CONG EP-02 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0196](../knowledge/comments-qltk/8436/CMT-0196-thach-cao-9mm-bo-cong-ep-02.md) | THẠCH CAO 9mm BO CONG EP-02 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0197](../knowledge/comments-qltk/8436/CMT-0197-khong-khop-ky-hieu-mb-tran.md) | không khớp ký hiệu MB trần! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0198](../knowledge/comments-qltk/8436/CMT-0198-bo-xuong.md) | bỏ xương! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0199](../knowledge/comments-qltk/8436/CMT-0199-chi-tc-duc-hoac-dan-may-lop-thach-cao-roi-dong-luo.md) | chỉ TC đúc hoặc dán mấy lớp thạch cao rồi đóng lưới bả mastic, chứ không làm khung xương! hoặc binh chi tiết đ | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0200](../knowledge/comments-qltk/8436/CMT-0200-trich-1-bac-phong-lon-1-10-dim-kich-thuoc.md) | trích 1 bậc, phóng lớn 1/10 & dim kích thước! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0201](../knowledge/comments-qltk/8436/CMT-0201-cat-chi-tiet-qua-bac-dau-tien-vi-tri-chinh-giua.md) | cắt chi tiết qua bậc đầu tiên, vị trí chính giữa! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0202](../knowledge/comments-qltk/8436/CMT-0202-lan-can-phai-tinh-qua-day-chu.md) | lan can phải tính qua đây chứ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0203](../knowledge/comments-qltk/8436/CMT-0203-cat-chi-tiet-qua-bac-chieu-toi.md) | cắt chi tiết qua bậc chiếu tới! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0204](../knowledge/comments-qltk/8436/CMT-0204-vat-lieu-san-chieu-toi.md) | vật liệu sàn chiếu tới? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0205](../knowledge/comments-qltk/8436/CMT-0205-net-2-ben-phai-giong-nhau.md) | nét 2 bên phải giống nhau! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0206](../knowledge/comments-qltk/8436/CMT-0206-bang-tay-vin-khong-lam-thach-cao.md) | bảng tay vịn không làm thạch cao! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0207](../knowledge/comments-qltk/8436/CMT-0207-lay-chi-tiet-cat-nhu-nay-cat-qua-giua-bac-ve-du-ba.md) | lấy chi tiết cắt như này cắt qua giữa bậc, vẽ đủ bậc đầu tiên và bậc thứ 2! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0208](../knowledge/comments-qltk/8436/CMT-0208-cao-qua-dau-nguoi-lam-sao-su-dung-tay-vin.md) | cao quá đầu người làm sao sử dụng tay vịn? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0209](../knowledge/comments-qltk/8436/CMT-0209-phai-co-lop-lot-cemboard-hoac-van-ep-chiu-nuoc.md) | phải có lớp lót: cemboard hoặc ván ép chịu nước | fur-co-dinh, wc, vat-lieu | CD |  | CS | KTS | ai-vatlieu | nhap |
| [CMT-0210](../knowledge/comments-qltk/8436/CMT-0210-cau-tao-da-day-18-20mm-lop-keo-dan-chuyen-dung-lop.md) | cấu tạo: - Đá dày 18~20mm - Lớp keo dán chuyên dụng - Lớp lót dày 9~12mm - Bậc thép kiến trúc - Khung thép kiế | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0211](../knowledge/comments-qltk/8436/CMT-0211-vach-kien-truc-hay-id.md) | vách kiến trúc hay ID? | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0212](../knowledge/comments-qltk/8436/CMT-0212-quy-cach-vuong-tron.md) | quy cách vuông, tròn? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0213](../knowledge/comments-qltk/8436/CMT-0213-tu-van-bo-sung-cap-nhat-thiet-ke-noi-that-tang-2-k.md) | TƯ VẤN BỔ SUNG & CẬP NHẬT THIẾT KẾ NỘI THẤT_TẦNG 2 - KHU HỘI NGHỊ | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0214](../knowledge/comments-qltk/8436/CMT-0214-tang-2-khu-hoi-nghi.md) | TẦNG 2 - KHU HỘI NGHỊ | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0215](../knowledge/comments-qltk/8436/CMT-0215-thiet-ke-noi-that.md) | THIẾT KẾ NỘI THẤT | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0216](../knowledge/comments-qltk/8436/CMT-0216-tang-2-khu-hoi-nghi.md) | TẦNG 2 - KHU HỘI NGHỊ | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0217](../knowledge/comments-qltk/8436/CMT-0217-dim-day-tuong-de-lam-cua.md) | dim dày tường để làm cửa! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0218](../knowledge/comments-qltk/8436/CMT-0218-sao-khong-lam-bang-nhau.md) | sao không làm bằng nhau? | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0219](../knowledge/comments-qltk/8436/CMT-0219-bang-nhau.md) | bằng nhau? | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0220](../knowledge/comments-qltk/8436/CMT-0220-ve-luon-san-khau-va-dim-kich-thuoc-o-day.md) | vẽ luôn sân khấu và dim kích thước ở đây! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0221](../knowledge/comments-qltk/8436/CMT-0221-cac-kich-thuoc-phai-dim-khop-voi-mat-dung.md) | các kích thước phải dim khớp với Mặt đứng! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0222](../knowledge/comments-qltk/8436/CMT-0222-neu-khong-thay-doi-so-nay-phai-khop-voi-mb-kien-tr.md) | nếu không thay đổi, số này phải khớp với MB kiến trúc! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0223](../knowledge/comments-qltk/8436/CMT-0223-tham-cuon-thi-khong-can-ke-caro-va-khong-can-diem.md) | thảm cuộn thì không cần kẻ caro! và không cần điểm đuổi! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0224](../knowledge/comments-qltk/8436/CMT-0224-co-bi-nham-khong.md) | có bị nhầm không? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0225](../knowledge/comments-qltk/8436/CMT-0225-kich-thuoc-san-khau-trien-khai-o-dau.md) | kích thước sân khấu triển khai ở đâu? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0226](../knowledge/comments-qltk/8436/CMT-0226-net-gi.md) | nét gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0227](../knowledge/comments-qltk/8436/CMT-0227-san-khau-cao-300-thi-chi-2-bac-thoi.md) | sân khấu cao 300 thì chỉ 2 bậc thôi! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0228](../knowledge/comments-qltk/8436/CMT-0228-bo-tri-can-loi-di-nhu-nay-la-khong-on.md) | bố trí cấn lối đi, như này là không ổn! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0229](../knowledge/comments-qltk/8436/CMT-0229-thuoc-ngoai-phong-hoi-nghi.md) | thuộc ngoài phòng hội nghị? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0230](../knowledge/comments-qltk/8436/CMT-0230-thieu-ghi-chu-ban-tiec-ghe-tiec-ghi-chu-neu-khong.md) | thiếu ghi chú bàn tiệc & ghế tiệc? Ghi chú nếu không thiết kế! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0231](../knowledge/comments-qltk/8436/CMT-0231-san-khau.md) | SÂN KHẤU | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0232](../knowledge/comments-qltk/8436/CMT-0232-3d-tru-hoa-hinh-vuong.md) | 3D: trụ hoa hình vuông! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0233](../knowledge/comments-qltk/8436/CMT-0233-dai-bieu-di-tren-tham-dan-toi-san-khau-thi-leo-len.md) | Đại biểu đi trên thảm dẫn, tới sân khấu thì leo lên! (vì không có bậc phía trước!) | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0234](../knowledge/comments-qltk/8436/CMT-0234-gan-tuong-thi-khong-de-o-mb-tran.md) | gắn tường thì không để ở MB trần! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0235](../knowledge/comments-qltk/8436/CMT-0235-thieu-ghi-chu-l-02.md) | thiếu ghi chú L-02? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0236](../knowledge/comments-qltk/8436/CMT-0236-thieu-bo-tri-den-san-khau.md) | thiếu bố trí đèn sân khấu? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0237](../knowledge/comments-qltk/8436/CMT-0237-khe-rem-san-khau.md) | khe rèm sân khấu? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0238](../knowledge/comments-qltk/8436/CMT-0238-phai-co-bac-chinh-len-san-khau-hoi-lai-concept.md) | phải có bậc chính lên sân khấu! hỏi lại Concept! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0239](../knowledge/comments-qltk/8436/CMT-0239-tu-phuc-vu-khong-cao-toi-tran-phai-hoan-thien-vach.md) | tủ phục vụ không cao tới trần, phải hoàn thiện vách sau lưng tủ! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0240](../knowledge/comments-qltk/8436/CMT-0240-tinh-vat-lieu-rem-keo-ngang-khi-mo-co-che-man-hinh.md) | tính vật liệu rèm kéo ngang, khi mở có che màn hình không? | tran, rem-tham | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0241](../knowledge/comments-qltk/8436/CMT-0241-kiem-tra-cac-kich-thuoc-phai-dim-khop-voi-mat-bang.md) | Kiểm tra: các kích thước phải dim khớp với Mặt bằng kích thước! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0242](../knowledge/comments-qltk/8436/CMT-0242-net-cat-qua-tran-ve-dam-len.md) | nét cắt qua trần vẽ đậm lên! | fur-co-dinh | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0243](../knowledge/comments-qltk/8436/CMT-0243-ron-tran-ron-vach-phai-khop-nhau.md) | ron trần & ron vách phải khớp nhau! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0244](../knowledge/comments-qltk/8436/CMT-0244-bo-ron.md) | bỏ ron! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0245](../knowledge/comments-qltk/8436/CMT-0245-vach-tieu-am.md) | VÁCH TIÊU ÂM | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0246](../knowledge/comments-qltk/8436/CMT-0246-vach-tieu-am.md) | VÁCH TIÊU ÂM | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0247](../knowledge/comments-qltk/8436/CMT-0247-vach-tieu-am.md) | VÁCH TIÊU ÂM | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0248](../knowledge/comments-qltk/8436/CMT-0248-kiem-tra-cac-kich-thuoc-phai-dim-khop-voi-mat-bang.md) | Kiểm tra: các kích thước phải dim khớp với Mặt bằng kích thước! Nhữn vị trí không thay đổi, phải khớp kích thư | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0249](../knowledge/comments-qltk/8436/CMT-0249-bac-len-tu-loi-chinh-hoi-concept.md) | bậc lên từ lối chính? hỏi Concept! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0250](../knowledge/comments-qltk/8436/CMT-0250-tinh-lai-rem-se-che-mot-phan-man-hinh-khi-mo-rem.md) | tính lại: rèm sẽ che một phần màn hình khi mở rèm! | tran, rem-tham | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0251](../knowledge/comments-qltk/8436/CMT-0251-den-san-khau-hoi-vu.md) | đèn sân khấu (hỏi Vũ) | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0252](../knowledge/comments-qltk/8436/CMT-0252-rem-se-che-khuat-1-phan-man-hinh.md) | rèm sẽ che khuất 1 phần màn hình! | tran, rem-tham | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0253](../knowledge/comments-qltk/8436/CMT-0253-bac-cap.md) | bậc cấp? | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0254](../knowledge/comments-qltk/8436/CMT-0254-chua-co-kich-thuoc-san-khau-o-dau-co-the-ve-rong-m.md) | chưa có kích thước sân khấu ở đâu, có thể vẽ rộng MB sân khấu để dim kích thước sân khấu! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0255](../knowledge/comments-qltk/8436/CMT-0255-neu-tam-tieu-am-thi-phai-ghi-chu.md) | nếu tấm tiêu âm thì phải ghi chú! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0256](../knowledge/comments-qltk/8436/CMT-0256-kiem-tra-vo-mb-san.md) | kiểm tra vớ MB sàn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0257](../knowledge/comments-qltk/8436/CMT-0257-vach-tieu-am.md) | VÁCH TIÊU ÂM | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0258](../knowledge/comments-qltk/8436/CMT-0258-vach-tieu-am.md) | VÁCH TIÊU ÂM | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0259](../knowledge/comments-qltk/8436/CMT-0259-rut-ngan-view-cho-khop-voi-chi-tiet-b.md) | rút ngắn view cho khớp với Chi tiết b | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0260](../knowledge/comments-qltk/8436/CMT-0260-ron-o-day-hoac-dong-thut-vo-5mm.md) | ron ở đây hoặc đóng thụt vô 5mm! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0261](../knowledge/comments-qltk/8436/CMT-0261-lam-thanh-1-to-hop-chi-dan-veneer.md) | làm thành 1 tổ hợp chỉ dán veneer! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0262](../knowledge/comments-qltk/8436/CMT-0262-dan-giay-qua-ranh-am-nay-rat-kho-phai-co-nep-giang.md) | dán giấy qua rảnh âm này rất khó, phải có nẹp giằng! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0263](../knowledge/comments-qltk/8436/CMT-0263-nen-bo-ron.md) | nên bỏ ron! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0264](../knowledge/comments-qltk/8436/CMT-0264-vach-tieu-am.md) | VÁCH TIÊU ÂM | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0265](../knowledge/comments-qltk/8436/CMT-0265-xuong.md) | xương? | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0266](../knowledge/comments-qltk/8436/CMT-0266-doi-xuong-thach-cao-vao-day.md) | dời xương thạch cao vào đây | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0267](../knowledge/comments-qltk/8436/CMT-0267-md-ung-nay-khong-co-go-2-beb-nep.md) | MĐ ứng này, không có gờ 2 bêb nẹp! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0268](../knowledge/comments-qltk/8436/CMT-0268-chi-tiet-khong-khop.md) | chi tiết không khớp! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0269](../knowledge/comments-qltk/8436/CMT-0269-bac-khong-dung-cong-thuc-di-vap-te.md) | bậc không đúng công thức, đi vấp té! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0270](../knowledge/comments-qltk/8436/CMT-0270-san-khau-cao-300-lam-2-bac-moi-bac-cao-150.md) | sân khấu cao 300, làm 2 bậc, mỗi bậc cao 150! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0271](../knowledge/comments-qltk/8436/CMT-0271-kiem-tra-ngach-da-nay-khong-phai-170.md) | kiểm tra: ngạch đá này không phải 170! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0272](../knowledge/comments-qltk/8436/CMT-0272-kiem-tra-day-vach-tren-mb-kien-truc.md) | kiểm tra dày vách trên MB kiến trúc! | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0273](../knowledge/comments-qltk/8436/CMT-0273-ve-lai-xuong-san-khau-cho-dung.md) | vẽ lại xương sân khấu cho đúng! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0274](../knowledge/comments-qltk/8436/CMT-0274-lien-ket-vo-dau.md) | liên kết vô đâu? | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0275](../knowledge/comments-qltk/8436/CMT-0275-phia-ngoai-vach-kinh-thay-xuong-tran-a.md) | phía ngoài vách kính, thấy xương trần à? | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0276](../knowledge/comments-qltk/8436/CMT-0276-bo-ron-nay-di-o-tren-cao-kho-nhin-thay.md) | bỏ ron này đi, ở trên cao khó nhìn thấy! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0277](../knowledge/comments-qltk/8436/CMT-0277-dong-tam-thach-cao-toi-tran-hoan-thien-son-nuoc-tr.md) | đóng tấm thạch cao tới trần, hoàn thiện sơn nước trước! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0278](../knowledge/comments-qltk/8436/CMT-0278-cau-tao-melamine-2-lop-van.md) | cấu tạo melamine 2 lớp ván! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0279](../knowledge/comments-qltk/8436/CMT-0279-cau-tao-melamine-2-lop-van.md) | cấu tạo melamine 2 lớp ván! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0280](../knowledge/comments-qltk/8436/CMT-0280-mau-xanh-la-thach-cao.md) | màu xanh là thạch cao! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0281](../knowledge/comments-qltk/8436/CMT-0281-chi-tiet-h-120x120.md) | Chi tiết h 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0282](../knowledge/comments-qltk/8436/CMT-0282-chi-tiet-l-220x120.md) | Chi tiết L 220x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0283](../knowledge/comments-qltk/8436/CMT-0283-chi-tiet-l-120x120.md) | Chi tiết L 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0284](../knowledge/comments-qltk/8436/CMT-0284-chi-tiet-l-220x120.md) | Chi tiết L 220x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0285](../knowledge/comments-qltk/8436/CMT-0285-chi-tiet-h-120x120.md) | Chi tiết h 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0286](../knowledge/comments-qltk/8436/CMT-0286-chi-tiet-h-120x120.md) | Chi tiết h 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0287](../knowledge/comments-qltk/8436/CMT-0287-chi-tiet-h-120x120.md) | Chi tiết H 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0288](../knowledge/comments-qltk/8436/CMT-0288-module-hoa-chi-tiet-cau-tao.md) | module hóa chi tiết cấu tạo! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0289](../knowledge/comments-qltk/8436/CMT-0289-nen-bo-ron.md) | nên bỏ ron! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0290](../knowledge/comments-qltk/8436/CMT-0290-chi-tiet-h-100x100.md) | chi tiết H 100x100 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0291](../knowledge/comments-qltk/8436/CMT-0291-chi-tiet-h-120x120.md) | chi tiết H 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0292](../knowledge/comments-qltk/8436/CMT-0292-chi-tiet-l-220x120.md) | Chi tiết L 220x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0293](../knowledge/comments-qltk/8436/CMT-0293-chi-tiet-l-120x120.md) | Chi tiết L 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0294](../knowledge/comments-qltk/8436/CMT-0294-chi-tiet-h-120x120.md) | chi tiết H 120x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0295](../knowledge/comments-qltk/8436/CMT-0295-kiem-tra-cho-nay-tren-mb-hoan-thien-tran.md) | kiểm tra chỗ này trên MB hoàn thiện trần! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0296](../knowledge/comments-qltk/8436/CMT-0296-chia-ron-vat-lieu.md) | chia ron vật liệu? | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0297](../knowledge/comments-qltk/8436/CMT-0297-chi-tiet-l-220x120.md) | Chi tiết L 220x120 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0298](../knowledge/comments-qltk/8436/CMT-0298-mau-xanh-la-thach-cao-dong-tran.md) | màu xanh là thạch cao đòng trần! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0299](../knowledge/comments-qltk/8436/CMT-0299-khi-khong-phan-biet-canh-mo-trai-phai-thi-ghi-chu.md) | khi không phân biệt cánh mở trái/phải thì ghi chú câu này: CHIỀU BẢN LỀ ĐÓNG MỞ CỬA XEM TRÊN MẶT BẰNG VÁCH & C | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0300](../knowledge/comments-qltk/8436/CMT-0300-tu-van-bo-sung-cap-nhat-thiet-ke-noi-that-tang-1-k.md) | TƯ VẤN BỔ SUNG & CẬP NHẬT THIẾT KẾ NỘI THẤT_TẦNG 1 - KHU LOBBY - FURNITURE | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0301](../knowledge/comments-qltk/8436/CMT-0301-concept-chinh-quay-cho-2-nguoi-tiep-tan.md) | Concept chỉnh quầy cho 2 người tiếp tân! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0302](../knowledge/comments-qltk/8436/CMT-0302-chinh-fur-cho-4-nguoi.md) | chỉnh fur cho 4 người! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0303](../knowledge/comments-qltk/8436/CMT-0303-chinh-lai-bo-tri-theo-den-tran.md) | chỉnh lại bố trí theo đèn trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0304](../knowledge/comments-qltk/8436/CMT-0304-concept-muon-chinh-quay-rong-hon-cho-2-nguoi-lam-v.md) | Concept muốn chỉnh quầy rộng hơn cho 2 người làm việc | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0305](../knowledge/comments-qltk/8436/CMT-0305-hoa-van-280x280.md) | HOA VĂN 280X280 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0306](../knowledge/comments-qltk/8436/CMT-0306-hoa-van-140x140.md) | HOA VĂN 140X140 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0307](../knowledge/comments-qltk/8436/CMT-0307-tu-kich-thuoc-nay-chinh-lai-cac-hinh-lien-quan.md) | Từ kích thước này chỉnh lại các hình liên quan! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0308](../knowledge/comments-qltk/8436/CMT-0308-chinh-theo-quay-j-101a.md) | chỉnh theo quầy J-101A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0309](../knowledge/comments-qltk/8436/CMT-0309-ve-cung-cau-tao-voi-2-quay-j-101a-b.md) | vẽ cùng cấu tạo với 2 quầy J-101A,B | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0310](../knowledge/comments-qltk/8436/CMT-0310-concept-muon-dieu-chinh-cho-4-nguoi-lam-viec.md) | Concept muốn điều chỉnh cho 4 người làm việc! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0311](../knowledge/comments-qltk/8436/CMT-0311-hoa-van-cnc-280x280.md) | HOA VĂN CNC 280X280 | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0312](../knowledge/comments-qltk/8436/CMT-0312-hoa-van-cnc-140x140.md) | HOA VĂN CNC 140X140 | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0313](../knowledge/comments-qltk/8436/CMT-0313-tu-2-hoc-keo-cho-2-nguoi-su-dung.md) | tủ 2 hộc kéo cho 2 người sử dụng! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0314](../knowledge/comments-qltk/8436/CMT-0314-tu-kich-thuoc-nay-chinh-lai-cac-hinh-lien-quan.md) | Từ kích thước này chỉnh lại các hình liên quan! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0315](../knowledge/comments-qltk/8436/CMT-0315-kich-thuoc-nem-ngoi.md) | kích thước nệm ngồi! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0316](../knowledge/comments-qltk/8436/CMT-0316-ve-chan-giong-md-chinh-luon.md) | vẽ chân giống MĐ chính luôn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0317](../knowledge/comments-qltk/8436/CMT-0317-chan-vuong-dau-tren-50x50-dau-duoi-25x25.md) | chân vuông, đầu trên 50x50, đầu dưới 25x25 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0318](../knowledge/comments-qltk/8436/CMT-0318-veneer-dan-phu-qua.md) | veneer dán phủ qua! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0319](../knowledge/comments-qltk/8436/CMT-0319-de-2-ben-dong-mau.md) | để 2 bên đồng màu! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0320](../knowledge/comments-qltk/8436/CMT-0320-3d-co-vien-xung-quanh.md) | 3D có viền xung quanh | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0321](../knowledge/comments-qltk/8436/CMT-0321-nem-1400x600x150.md) | nệm 1400x600x150 | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0322](../knowledge/comments-qltk/8436/CMT-0322-ve-cat-qua-day-moi-co-kich-thuoc-that.md) | vẽ cắt qua đây mới có kích thước thật! | fur-co-dinh | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0323](../knowledge/comments-qltk/8436/CMT-0323-ve-mat-cat-khong-can-ve-mat-ben.md) | vẽ Mặt cắt, không cần vẽ Mặt bên! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0324](../knowledge/comments-qltk/8436/CMT-0324-chinh-huong-tam.md) | chỉnh hướng tâm! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0325](../knowledge/comments-qltk/8436/CMT-0325-khong-khop.md) | không khớp | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0326](../knowledge/comments-qltk/8436/CMT-0326-tu-van-bo-sung-cap-nhat-thiet-ke-noi-that-tang-2-k.md) | TƯ VẤN BỔ SUNG & CẬP NHẬT THIẾT KẾ NỘI THẤT_TẦNG 2 - KHU HỘI NGHỊ - FURNITURE | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0327](../knowledge/comments-qltk/8436/CMT-0327-chinh-2-bac.md) | chỉnh 2 bậc! | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0328](../knowledge/comments-qltk/8436/CMT-0328-chinh-theo-comment-fur-khu-sanh-don.md) | chỉnh theo comment Fur Khu Sảnh đón! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0329](../knowledge/comments-qltk/8436/CMT-0329-chinh-theo-comment-fur-khu-sanh-don.md) | chỉnh theo comment Fur Khu Sảnh đón! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0330](../knowledge/comments-qltk/8436/CMT-0330-chinh-theo-comment-fur-khu-sanh-don.md) | chỉnh theo comment Fur Khu Sảnh đón! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0331](../knowledge/comments-qltk/8436/CMT-0331-chinh-theo-comment-fur-khu-sanh-don.md) | chỉnh theo comment Fur Khu Sảnh đón! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0332](../knowledge/comments-qltk/8436/CMT-0332-canh-truot-giau-canh.md) | CÁNH TRƯỢT GIẤU CÁNH | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0333](../knowledge/comments-qltk/8436/CMT-0333-dim-kich-thuoc-tong-cua-tu-khong-ke-cap-hong.md) | dim kích thước tổng của tủ không kể cập hông! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0334](../knowledge/comments-qltk/8436/CMT-0334-canh-truot-giau-canh.md) | CÁNH TRƯỢT GIẤU CÁNH | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0335](../knowledge/comments-qltk/8436/CMT-0335-tay-nam-dau.md) | Tay nắm đâu? | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0336](../knowledge/comments-qltk/8436/CMT-0336-khoang-ho-nho-qua-khong-an-toan-khi-lap-dat.md) | khoảng hở nhỏ quá, không an toàn khi lắp đặt! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0337](../knowledge/comments-qltk/8436/CMT-0337-tay-nam.md) | tay nắm? | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0338](../knowledge/comments-qltk/8436/CMT-0338-tang-khoang-ho-lap-dat.md) | tăng khoảng hở lắp đặt! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0339](../knowledge/comments-qltk/8436/CMT-0339-dim-kich-thuoc-tu-khong-ke-cap-hong.md) | dim kích thước tủ không kể cập hông! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0340](../knowledge/comments-qltk/8436/CMT-0340-tay-nam.md) | tay nắm? | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0341](../knowledge/comments-qltk/8436/CMT-0341-chinh-theo-comment-j-204.md) | chỉnh theo comment J-204! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0342](../knowledge/comments-qltk/8436/CMT-0342-bo-sung-bia-ghi-chu-ky-hieu-danh-muc-thong-ke-ban.md) | BỒ SUNG : BÌA, GHI CHÚ KÝ HIỆU, DANH MỤC THỐNG KẾ BẢN VẼ | khung-ten, bia-danh-muc | CD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0343](../knowledge/comments-qltk/8436/CMT-0343-tang-1-khu-sanh-don.md) | TẦNG 1 - KHU SẢNH ĐÓN | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0344](../knowledge/comments-qltk/8436/CMT-0344-dinh-vi-cho-dung-pham-vi-trien-khai-2-ben-co-ra-to.md) | định vị cho đúng: phạm vi triển khai 2 bên có ra tới đây không? | dinh-vi, hien-trang | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0345](../knowledge/comments-qltk/8436/CMT-0345-tang-1-khu-sanh-don.md) | TẦNG 1- KHU SẢNH ĐÓN | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0346](../knowledge/comments-qltk/8436/CMT-0346-bo-chua-khu-1-cho-nay.md) | BỎ CHỮA KHU 1 CHỖ NÀY | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0347](../knowledge/comments-qltk/8436/CMT-0347-bo-mb-dinh-vi-nay.md) | BỎ MB ĐỊNH VỊ NÀY | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0348](../knowledge/comments-qltk/8436/CMT-0348-ramp-doc.md) | RAMP DỐC | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0349](../knowledge/comments-qltk/8436/CMT-0349-ramp-doc.md) | RAMP DỐC | cau-thang | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0350](../knowledge/comments-qltk/8436/CMT-0350-chinh-net-xem-sanh-thuong-mai.md) | Chỉnh nét! (xem sảnh thương mại) | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0351](../knowledge/comments-qltk/8436/CMT-0351-phai-khop-ten-truc.md) | phải khớp tên trục! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0352](../knowledge/comments-qltk/8436/CMT-0352-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0353](../knowledge/comments-qltk/8436/CMT-0353-don-mat-bang-kich-thuoc-dan-len-to-nay-cho-gon.md) | DỒN MẶT BẰNG KÍCH THƯỚC DÀN LÊN TỜ NÀY CHO GỌN | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0354](../knowledge/comments-qltk/8436/CMT-0354-w0c-tuong-thap-kien-truc-w0d-lan-can-kien-truc.md) | W0c: TƯỜNG THẤP KIẾN TRÚC W0d: LAN CAN KIẾN TRÚC | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0355](../knowledge/comments-qltk/8436/CMT-0355-khong-hieu-muon-ve-gi.md) | không hiểu muốn vẽ gì? | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0356](../knowledge/comments-qltk/8436/CMT-0356-hatch-pham-vi-khong-trien-khai.md) | hatch phạm vi không triển khai! | dinh-vi, hien-trang | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0357](../knowledge/comments-qltk/8436/CMT-0357-bo-mbdv-bo-cuc-don-2-hinh-trong-1-ban-ve.md) | bỏ MBĐV, bố cục dồn 2 hình trong 1 bản vẽ! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0358](../knowledge/comments-qltk/8436/CMT-0358-truc-bi-chong-net.md) | trục bị chồng nét! | dinh-vi | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0359](../knowledge/comments-qltk/8436/CMT-0359-kiem-tra-lai-net-hach-da-gach-bi-dam.md) | KIỂM TRA LẠI NÉT HACH ĐÁ-GACH BỊ ĐẬM | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0360](../knowledge/comments-qltk/8436/CMT-0360-hach-xam-den-khu-ngoai-vi-nhu-vay-de-de-nhin.md) | HACH XÁM ĐEN KHU NGOẠI VI NHƯ VẬY ĐỂ DỄ NHÌN | dinh-vi, hien-trang | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0361](../knowledge/comments-qltk/8436/CMT-0361-an-net.md) | ẨN NÉT | dinh-vi, tran | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0362](../knowledge/comments-qltk/8436/CMT-0362-hatch-loi.md) | hatch lỗi! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0363](../knowledge/comments-qltk/8436/CMT-0363-cho-nay-khong-lam-da-se-lam-truot-xe-lan.md) | chỗ này không làm đá sẽ làm trượt xe lăn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0364](../knowledge/comments-qltk/8436/CMT-0364-hoan-thien-theo-kien-truc.md) | hoàn thiện theo kiến trúc? | hien-trang | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0365](../knowledge/comments-qltk/8436/CMT-0365-luu-y-da-bao-lien-quan-mep-va-bo-tri-thiet-bi-den.md) | LƯU Ý: ĐÃ BÁO LIÊN QUAN MEP VÀ BỐ TRÍ THIẾT BỊ ĐÈN, KO BỎ VÀO, TEAM MEP SẼ BỐ TRÍ THEO KIẾN TRUC VÀ Ý ĐỒ CONCE | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0366](../knowledge/comments-qltk/8436/CMT-0366-net-gi-day.md) | NÉT GÌ ĐÂY | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0367](../knowledge/comments-qltk/8436/CMT-0367-mat-bang-tran-tong-hoan-thien-tran.md) | MẶT BẰNG TRẦN TỒNG- HOÀN THIỆN TRẦN | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0368](../knowledge/comments-qltk/8436/CMT-0368-them-vat-lieu-hoan-thien-son-nuoc-ngoai-troi-da-no.md) | THÊM VẬT LIỆU HOÀN THIỆN SƠN NƯỚC NGOÀI TRỜI ĐÃ NOTE | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0369](../knowledge/comments-qltk/8436/CMT-0369-khong-can-hatch-chi-1-net-bao-don-gian.md) | không cần hatch, chỉ 1 nét bao đơn giản! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0370](../knowledge/comments-qltk/8436/CMT-0370-gop-chung-tran-tong.md) | GỘP CHUNG TRẦN TỔNG | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0371](../knowledge/comments-qltk/8436/CMT-0371-lien-quan-mep-va-bo-tri-thiet-bi-den-ko-bo-vao-tea.md) | LIÊN QUAN MEP VÀ BỐ TRÍ THIẾT BỊ ĐÈN, KO BỎ VÀO, TEAM MEP SẼ BỐ TRÍ THEO KIẾN TRUC VÀ Ý ĐỒ CONCEPT | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0372](../knowledge/comments-qltk/8436/CMT-0372-tang-1-khu-cafe-ngoai-troi.md) | TẦNG 1-KHU CAFE NGOÀI TRỜI | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0373](../knowledge/comments-qltk/8436/CMT-0373-bo-khu-o-day-dieu-chinh-tuong-tu-cac-ban-ve-phia-s.md) | BỎ KHU Ở ĐÂY, ĐIỀU CHỈNH TƯƠNG TỰ CÁC BẢN VẼ PHÍA SAU | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0374](../knowledge/comments-qltk/8436/CMT-0374-don-2-hinh-mb-chung-1-ban-ve.md) | dồn 2 hình MB chung 1 bản vẽ! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0375](../knowledge/comments-qltk/8436/CMT-0375-gom-thanh-2-to-nhu-vay-cho-gon.md) | GOM THÀNH 2 TỜ NHƯ VẬY CHO GỌN | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0376](../knowledge/comments-qltk/8436/CMT-0376-w0d-lan-can-kien-truc.md) | W0d: LAN CAN KIẾN TRÚC | cua, vach | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0377](../knowledge/comments-qltk/8436/CMT-0377-bo-dinh-vi-nay.md) | BỎ ĐỊNH VỊ NÀY | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0378](../knowledge/comments-qltk/8436/CMT-0378-kiem-tra-net-hach-bi-dam-qua.md) | KIỂM TRA NÉT HACH BỊ ĐẠM QUÁ | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0379](../knowledge/comments-qltk/8436/CMT-0379-kiem-tra-phai-pheu-thu-san-khong-danh-doc-san-ve-p.md) | kiểm tra phải phễu thu sàn không? đánh dốc sàn về phía phễu thu hoặc ghi chú! | wc, san | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0380](../knowledge/comments-qltk/8436/CMT-0380-vat-lieu-khong-khop-ghi-chu.md) | vật liệu không khớp ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0381](../knowledge/comments-qltk/8436/CMT-0381-bo-line-den.md) | BỎ LINE ĐÈN | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0382](../knowledge/comments-qltk/8436/CMT-0382-mb-tran-tong-hoan-thien-tran-gop-chung-1-mb.md) | MB TRẦN TỔNG- HOÀN THIỆN TRẦN -> GỘP CHUNG 1 MB | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0383](../knowledge/comments-qltk/8436/CMT-0383-mb-tran-tong-hoan-thien-tran-gop-chung-1-mb.md) | MB TRẦN TỔNG- HOÀN THIỆN TRẦN -> GỘP CHUNG 1 MB | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0384](../knowledge/comments-qltk/8436/CMT-0384-hatch-vien-duoi.md) | hatch viên đuổi! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0385](../knowledge/comments-qltk/8436/CMT-0385-loi-hatch-gach.md) | lỗi hatch gạch | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0386](../knowledge/comments-qltk/8436/CMT-0386-bo-tri-du-cac-thiet-bi-khac.md) | bố trí đủ các thiết bị khác! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0387](../knowledge/comments-qltk/8436/CMT-0387-giua-cua-giua-tranh.md) | giữa cửa & giữa tranh | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0388](../knowledge/comments-qltk/8436/CMT-0388-giua-cua.md) | giữa cửa | cua | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0389](../knowledge/comments-qltk/8436/CMT-0389-lam-tron-so.md) | làm tròn số! | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0390](../knowledge/comments-qltk/8436/CMT-0390-thieu-l-05-l-08.md) | thiếu L-05, L-08? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0391](../knowledge/comments-qltk/8436/CMT-0391-hoi-mep-lap-mieng-lanh-ntn.md) | hỏi MEP lắp miệng lạnh ntn? | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0392](../knowledge/comments-qltk/8436/CMT-0392-len-chan-de-an-toan-khi-su-dung.md) | len chân để an toàn khi sử dụng! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0393](../knowledge/comments-qltk/8436/CMT-0393-go-cung-mau-lm-01.md) | GỖ CÙNG MÀU LM-01 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0394](../knowledge/comments-qltk/8436/CMT-0394-khong-khop-mb-tran.md) | không khớp MB trần! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0395](../knowledge/comments-qltk/8436/CMT-0395-khong-khop-ky-hieu-ghi-chu.md) | không khớp ký hiệu ghi chú! | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0396](../knowledge/comments-qltk/8436/CMT-0396-tang-truoc-khu-sau-chinh-tuong-tu-cac-ban-ve-duoi.md) | TẦNG TRƯỚC -KHU SAU, CHỈNH TƯƠNG TỰ CÁC BẢN VẼ DƯỚI | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0397](../knowledge/comments-qltk/8436/CMT-0397-tuong-tu-bo-sung-them-bia-ghi-chu-thong-ke-ban-ve.md) | TƯƠNG TỰ BỔ SUNG THÊM BIA, GHI CHÚ, THỐNG KÊ BẢN VẼ..) | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0398](../knowledge/comments-qltk/8436/CMT-0398-chinh-ve-truc-2-chu-so-dong-bo-tat-ca-cac-khu-khac.md) | chỉnh về trục 2 chữ số, đồng bộ tất cả các khu khác! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0399](../knowledge/comments-qltk/8436/CMT-0399-keo-dim-ra-de-not-fitout-nhin-roi-qua.md) | KÉO DIM RA, ĐÈ NÓT FITOUT NHÌN RỐI QUÁ | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0400](../knowledge/comments-qltk/8436/CMT-0400-dong-bo-size-dim.md) | đồng bộ size dim! | fur-co-dinh | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0401](../knowledge/comments-qltk/8436/CMT-0401-chi-co-net-o-cua-khi-co-chenh-cote.md) | chỉ có nét ở cửa khi có chênh cote! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0402](../knowledge/comments-qltk/8436/CMT-0402-loi-hatch.md) | lỗi hatch! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0403](../knowledge/comments-qltk/8436/CMT-0403-loi-hatch.md) | lỗi hatch! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0404](../knowledge/comments-qltk/8436/CMT-0404-chi-co-net-o-cua-khi-co-chenh-cote.md) | chỉ có nét ở cửa khi có chênh cote! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0405](../knowledge/comments-qltk/8436/CMT-0405-loi-hatch.md) | lỗi hatch! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0406](../knowledge/comments-qltk/8436/CMT-0406-loi-hatch.md) | lỗi hatch! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0407](../knowledge/comments-qltk/8436/CMT-0407-dim-lai-het-cac-vach-khu-con-lai-de-doi-chieu-co-k.md) | DIM LẠI HẾT CÁC VÁCH KHU CÒN LẠI ĐỂ ĐỐI CHIẾU CÓ KHÁC SO VỚI KIẾN TRÚC KHÔNG? | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0408](../knowledge/comments-qltk/8436/CMT-0408-ve-cung-1-kich-thuoc.md) | VỀ CÙNG 1 KÍCH THƯỚC | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0409](../knowledge/comments-qltk/8436/CMT-0409-chi-co-net-o-cua-khi-co-chenh-cote.md) | chỉ có nét ở cửa khi có chênh cote! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0410](../knowledge/comments-qltk/8436/CMT-0410-loi-hatch.md) | lỗi hatch? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0411](../knowledge/comments-qltk/8436/CMT-0411-chinh-net-truc.md) | chỉnh nét trục! | dinh-vi | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0412](../knowledge/comments-qltk/8436/CMT-0412-chinh-net-truc.md) | chỉnh nét trục! | dinh-vi | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0413](../knowledge/comments-qltk/8436/CMT-0413-chinh-net-truc.md) | chỉnh nét trục! | dinh-vi | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0414](../knowledge/comments-qltk/8436/CMT-0414-chi-co-net-o-cua-khi-co-chenh-cote.md) | chỉ có nét ở cửa khi có chênh cote! | san | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0415](../knowledge/comments-qltk/8436/CMT-0415-loi-hatch.md) | lỗi hatch! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0416](../knowledge/comments-qltk/8436/CMT-0416-chua-co-thiet-ke-khong-note-vat-lieu-ghi-chu-phong.md) | CHƯA CÓ THIẾT KẾ, KHÔNG NOTE VẬT LIỆU GHI CHÚ PHÒNG CÔ DÂU | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0417](../knowledge/comments-qltk/8436/CMT-0417-net-hach-bi-lem-nhem-qua-vien-gach-tl-11-hach-xam.md) | NÉT HACH BỊ LEM NHEM QUÁ, VIỀN GẠCH TL -11 HACH XÁM NHẸ ĐỂ TÁCH GẠCH TL-10 | dinh-vi, hien-trang | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0418](../knowledge/comments-qltk/8436/CMT-0418-cac-ky-kieu-ghi-chu-the-hien-theo-hang-truc-de-de.md) | CÁC KÝ KIỆU GHI CHÚ THỂ HIỆN THEO HÀNG -TRUC ĐỂ DỄ NHÌN | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0419](../knowledge/comments-qltk/8436/CMT-0419-cao-do-ron-noi-da.md) | cao độ?, ron nối đá? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0420](../knowledge/comments-qltk/8436/CMT-0420-kiem-tra-net-gi-o-day.md) | kiểm tra nét gì ở đây! | khac | DD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0421](../knowledge/comments-qltk/8436/CMT-0421-ngach-cua.md) | ngạch cửa? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0422](../knowledge/comments-qltk/8436/CMT-0422-ngach-cua.md) | ngạch cửa? | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0423](../knowledge/comments-qltk/8436/CMT-0423-3-loai-gach.md) | (3 LOẠI GẠCH?) | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0424](../knowledge/comments-qltk/8436/CMT-0424-doi-duoi-on-hon.md) | dời đuổi ổn hơn! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0425](../knowledge/comments-qltk/8436/CMT-0425-kiem-tra-chinh-ghi-chu-cho-nao-st-04-cho-nao-st-05.md) | kiểm tra & chỉnh ghi chú, chỗ nào ST-04? chỗ nào ST-05? | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0426](../knowledge/comments-qltk/8436/CMT-0426-chinh-net-truc.md) | chỉnh nét trục! | dinh-vi | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0427](../knowledge/comments-qltk/8436/CMT-0427-duoi-xau.md) | đuổi xấu! | san, vach | DD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0428](../knowledge/comments-qltk/8436/CMT-0428-lien-quan-mep-va-bo-tri-thiet-bi-den-de-trong-ko-b.md) | LIÊN QUAN MEP VÀ BỐ TRÍ THIẾT BỊ ĐÈN (ĐỂ TRỐNG) , KO BỎ VÀO, TEAM MEP SẼ BỐ TRÍ THEO KIẾN TRUC VÀ Ý ĐỒ CONCEPT | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0429](../knowledge/comments-qltk/8436/CMT-0429-do-tu-mep-hoan-thien-vach-can-lai-tran-giat-cap.md) | DO TỪ MÉP HOÀN THIỆN VÁCH, CÂN LẠI TRẦN GIẬT CẤP | khac | DD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0430](../knowledge/comments-qltk/8436/CMT-0430-mai-kinh-khoang-thep-thuoc-kien-truc.md) | MÁI KÍNH KHOANG THÉP - THUỘC KIẾN TRÚC | hien-trang | DD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0431](../knowledge/comments-qltk/8436/CMT-0431-lien-quan-mep-va-bo-tri-thiet-bi-den-de-trong-ko-b.md) | LIÊN QUAN MEP VÀ BỐ TRÍ THIẾT BỊ ĐÈN (ĐỂ TRỐNG) , KO BỎ VÀO, TEAM MEP SẼ BỐ TRÍ THEO KIẾN TRUC VÀ Ý ĐỒ CONCEPT | khac | DD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0432](../knowledge/comments-qltk/8436/CMT-0432-bo-sung-bia-ghi-chu-ky-hieu-danh-muc-thong-ke-ban.md) | BỒ SUNG : BÌA, GHI CHÚ KÝ HIỆU, DANH MỤC THỐNG KẾ BẢN VẼ | khung-ten, bia-danh-muc | CD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0433](../knowledge/comments-qltk/8436/CMT-0433-tang-truoc-khu-sau-chinh-tuong-tu-cac-ban-ve-duoi.md) | TẦNG TRƯỚC -KHU SAU, CHỈNH TƯƠNG TỰ CÁC BẢN VẼ DƯỚI | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0434](../knowledge/comments-qltk/8436/CMT-0434-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0435](../knowledge/comments-qltk/8436/CMT-0435-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0436](../knowledge/comments-qltk/8436/CMT-0436-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0437](../knowledge/comments-qltk/8436/CMT-0437-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0438](../knowledge/comments-qltk/8436/CMT-0438-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0439](../knowledge/comments-qltk/8436/CMT-0439-hach-gach-bi-dam-qua.md) | HACH GACH BỊ ĐẬM QUÁ | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0440](../knowledge/comments-qltk/8436/CMT-0440-hach-gach-tl-09-an-vao-o-cua.md) | HACH GACH TL-09 ĂN VÀO Ô CỬA | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0441](../knowledge/comments-qltk/8436/CMT-0441-2-ben-xoay-doc-vien-gach-de-khong-bi-chia-ron-nhie.md) | 2 BÊN XOAY DỌC VIÊN GẠCH ĐỂ KHÔNG BỊ CHIA RON NHIỀU NÁT GẠCH | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0442](../knowledge/comments-qltk/8436/CMT-0442-2-ben-xoay-doc-vien-gach-de-khong-bi-chia-ron-nhie.md) | 2 BÊN XOAY DỌC VIÊN GẠCH ĐỂ KHÔNG BỊ CHIA RON NHIỀU NÁT GẠCH | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0443](../knowledge/comments-qltk/8436/CMT-0443-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0444](../knowledge/comments-qltk/8436/CMT-0444-ngach-cua.md) | ngạch cửa? | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0445](../knowledge/comments-qltk/8436/CMT-0445-lien-quan-mep-va-bo-tri-thiet-bi-den-de-trong-ko-b.md) | LIÊN QUAN MEP VÀ BỐ TRÍ THIẾT BỊ ĐÈN (ĐỂ TRỐNG) , KO BỎ VÀO, TEAM MEP SẼ BỐ TRÍ THEO KIẾN TRUC VÀ Ý ĐỒ CONCEPT | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0446](../knowledge/comments-qltk/8436/CMT-0446-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0447](../knowledge/comments-qltk/8436/CMT-0447-lien-quan-mep-va-bo-tri-thiet-bi-den-de-trong-ko-b.md) | LIÊN QUAN MEP VÀ BỐ TRÍ THIẾT BỊ ĐÈN (ĐỂ TRỐNG) , KO BỎ VÀO, TEAM MEP SẼ BỐ TRÍ THEO KIẾN TRUC VÀ Ý ĐỒ CONCEPT | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0448](../knowledge/comments-qltk/8436/CMT-0448-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0449](../knowledge/comments-qltk/8436/CMT-0449-sanh-thang-may-hanh-lang-a.md) | SẢNH THANG MÁY+HÀNH LANG A | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0450](../knowledge/comments-qltk/8436/CMT-0450-ve-md-doan-hanh-lang-b-tu-truc-07-den-qua-truc-10.md) | vẽ MĐ đoạn hành lang B từ trục 07 đến qua trục 10 & ngược lại! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0451](../knowledge/comments-qltk/8436/CMT-0451-ban-le-ve-nhe-lai-hoac-khong-ve.md) | bản lề vẽ nhẹ lại hoặc không vẽ! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0452](../knowledge/comments-qltk/8436/CMT-0452-ban-le-ve-nhe-lai-hoac-khong-ve-cua-mo-vao-trong-k.md) | bản lề vẽ nhẹ lại hoặc không vẽ! cửa mở vào trong không thấy bản lể! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0453](../knowledge/comments-qltk/8436/CMT-0453-du-ve-suot-md-khong-tach-ra.md) | đủ vẽ suốt MĐ, không tách ra! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0454](../knowledge/comments-qltk/8436/CMT-0454-gop-2-md-bo-cuc-chung-1-ban-ve.md) | gộp 2 MĐ bố cục chung 1 bản vẽ! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0455](../knowledge/comments-qltk/8436/CMT-0455-du-ve-suot-md-khong-tach-ra.md) | đủ vẽ suốt MĐ, không tách ra! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0456](../knowledge/comments-qltk/8436/CMT-0456-gop-2-md-bo-cuc-chung-1-ban-ve.md) | gộp 2 MĐ bố cục chung 1 bản vẽ! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0457](../knowledge/comments-qltk/8436/CMT-0457-khong-ve.md) | không vẽ! | khac | CD |  | KN | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0458](../knowledge/comments-qltk/8436/CMT-0458-ve-ban-le-cua-nhe-lai-hoac-khong-ve-cua-mo-vao-tro.md) | vẽ bản lề cửa nhẹ lại hoặc không vẽ! cửa mở vào trong nên không thấy bản lề! | fur-co-dinh, fur-roi | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0459](../knowledge/comments-qltk/8436/CMT-0459-khong-hatch-cua-thang-may.md) | không hatch cửa thang máy! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0460](../knowledge/comments-qltk/8436/CMT-0460-noi-lien-md-khong-tach-ra.md) | nối liền MĐ, không tách ra! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0461](../knowledge/comments-qltk/8436/CMT-0461-gop-2-md-bo-cuc-chung-1-ban-ve.md) | gộp 2 MĐ bố cục chung 1 bản vẽ! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0462](../knowledge/comments-qltk/8436/CMT-0462-kiem-tra-sai-dinh-vi.md) | kiểm tra sai định vị! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0463](../knowledge/comments-qltk/8436/CMT-0463-gop-2-md-bo-cuc-chung-1-ban-ve.md) | gộp 2 MĐ bố cục chung 1 bản vẽ! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0464](../knowledge/comments-qltk/8436/CMT-0464-noi-lien-md-khong-tach-ra.md) | nối liền MĐ, không tách ra! | bia-danh-muc | CD |  | KN | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0465](../knowledge/comments-qltk/8436/CMT-0465-kiem-tra-sai-dinh-vi.md) | kiểm tra sai định vị! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0466](../knowledge/comments-qltk/8436/CMT-0466-tang-1-khu-cafe-lounge.md) | TẦNG 1 - KHU CAFE LOUNGE | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0467](../knowledge/comments-qltk/8436/CMT-0467-tang-1-khu-cafe-lounge.md) | TẦNG 1 - KHU CAFE LOUNGE | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0468](../knowledge/comments-qltk/8436/CMT-0468-dau-nay-co-trang-tri-em-dim-luon-di-luu-y-khop-kic.md) | Đầu này có trang trí, em dim luôn đi! lưu ý khớp kích thước MĐvách! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0469](../knowledge/comments-qltk/8436/CMT-0469-dim-kich-thuoc-vach-thach-cao-dong-moi.md) | dim kích thước vách thạch cao đóng mới? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0470](../knowledge/comments-qltk/8436/CMT-0470-doi-diem-duoi-gach-tl-03-qua-day-se-thay-can-doi-h.md) | dời điểm đuổi gạch TL-03 qua đây sẽ thấy cân đối hơn! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0471](../knowledge/comments-qltk/8436/CMT-0471-chi-co-2-loai-fur-trich-bo-ra-ngoai-ghi-chu-do-roi.md) | chỉ có 2 loại FUR, trích bộ ra ngoài ghi chú đỡ rối hơn! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0472](../knowledge/comments-qltk/8436/CMT-0472-nhich-ghe-lai-de-loi-di-rong-hon.md) | nhích ghế lại để lối đi rộng hơn! | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0473](../knowledge/comments-qltk/8436/CMT-0473-canh-quay-giua-tu-ruou.md) | canh quầy giữa tủ rượu! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0474](../knowledge/comments-qltk/8436/CMT-0474-khong-the-la-buc-trang-tri.md) | không thể là bục trang trí? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0475](../knowledge/comments-qltk/8436/CMT-0475-mb-khong-co-den-o-day.md) | MB, không có đèn ở đây! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0476](../knowledge/comments-qltk/8436/CMT-0476-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0477](../knowledge/comments-qltk/8436/CMT-0477-ellip-khong-phai-cung-tron-nen-khong-co-r.md) | ellip, không phải cung tròn nên không có R! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0478](../knowledge/comments-qltk/8436/CMT-0478-dim-gi-lung-lung.md) | dim gì lưng lửng? | kich-thuoc | CD |  | CS | KTV | ai-giacong | nhap |
| [CMT-0479](../knowledge/comments-qltk/8436/CMT-0479-tang-2-ben-de-ty-le-md-vach-giong-3d.md) | tăng 2 bên, để tỷ lệ MĐ vách giống 3D | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0480](../knowledge/comments-qltk/8436/CMT-0480-ty-le-khong-giong-3d.md) | tỷ lệ không giống 3D! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0481](../knowledge/comments-qltk/8436/CMT-0481-dong-bo-duoc.md) | đồng bộ được! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0482](../knowledge/comments-qltk/8436/CMT-0482-thiet-bi-gan-tran-ma-khong-bo-tri-len-tran-tong-la.md) | thiết bị gắn trần mà không bố trí lên trần tổng, là bị cấn đèn & các thiết bị khác! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0483](../knowledge/comments-qltk/8436/CMT-0483-ve-net-tran-vi-co-cac-thiet-bi-gan-tran.md) | vẽ nét trần vì có các thiết bị gắn trần! | tran, den-chieu-sang, dieu-hoa | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0484](../knowledge/comments-qltk/8436/CMT-0484-ky-hieu-khong-khop-chinh-di-01-hay-101.md) | ký hiệu không khớp! chỉnh đi 01 hay 101? | kich-thuoc | CD |  | NT | KTS | ai-giacong | nhap |
| [CMT-0485](../knowledge/comments-qltk/8436/CMT-0485-xem-lai-voi-ty-le-3d.md) | xem lại với tỷ lệ 3D! | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0486](../knowledge/comments-qltk/8436/CMT-0486-lay-chuan-dau-cua.md) | lấy chuẩn đầu cửa! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0487](../knowledge/comments-qltk/8436/CMT-0487-lien-quan-day-lat-gach-san.md) | liên quan dãy lát gạch sàn! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0488](../knowledge/comments-qltk/8436/CMT-0488-giay-dan-tuong-nay-gioi-han-toi-dau-wp-01-cho-nao.md) | giấy dán tường này giới hạn tới đâu? WP-01 chỗ nào? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0489](../knowledge/comments-qltk/8436/CMT-0489-hoa-van-in-tren-giay-dan-tuong-hay-la-gi.md) | hoa văn in trên giấy dán tường, hay là gì? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0490](../knowledge/comments-qltk/8436/CMT-0490-thieu-ghi-chu.md) | thiếu ghi chú? | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0491](../knowledge/comments-qltk/8436/CMT-0491-chon-den-dai-khoang-500-550.md) | chọn đèn dài khoảng 500~550 | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0492](../knowledge/comments-qltk/8436/CMT-0492-binh-lai-kich-thuoc-vach.md) | binh lại kích thước vách! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0493](../knowledge/comments-qltk/8436/CMT-0493-chi-tiet-a-chi-tiet-b-co-lien-quan-ve-thang-hang-v.md) | Chi tiết a & Chi tiết b có liên quan, vẽ thẳng hàng và nối lại với nhau, thêm nét của len chân để biết len châ | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0494](../knowledge/comments-qltk/8436/CMT-0494-cua-nay-da-tinh-cho-phong-hoi-nghi-1-dung-khong.md) | cửa này đã tính cho phòng Hội nghị 1, đúng không? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0495](../knowledge/comments-qltk/8436/CMT-0495-khoa-rieng-khong-chung-voi-tay-nam.md) | khóa riêng, không chung với tay nắm! | fur-co-dinh | CD |  | LR | KTS | ai-giacong | nhap |
| [CMT-0496](../knowledge/comments-qltk/8436/CMT-0496-phong-hoi-nghi-van-phong-kho-treo-pau-sanh-thuong.md) | PHÒNG HỘI NGHỊ, VĂN PHÒNG, KHO (TREO PAU), SẢNH THƯƠNG MẠI | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0497](../knowledge/comments-qltk/8436/CMT-0497-phong-hop-11-cho.md) | PHÒNG HỌP 11 CHỖ | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0498](../knowledge/comments-qltk/8436/CMT-0498-van-phong-phong-co-dau.md) | VĂN PHÒNG, PHÓNG CÔ DÂU | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0499](../knowledge/comments-qltk/8436/CMT-0499-cach-am.md) | CÁCH ÂM? | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0500](../knowledge/comments-qltk/8436/CMT-0500-kiem-tra-phong-nao-co-yeu-cau-cach-am.md) | kiểm tra phòng nào có yêu cầu cách âm? | vach | CD |  | LR | KTS | ai-vatlieu | nhap |
| [CMT-0547](../knowledge/comments-qltk/8436/CMT-0547-khoang-trang.md) | khoảng trắng! | khung-ten, bia-danh-muc | CD |  | CS | Chủ trì | luat-cung | nhap |
| [CMT-0548](../knowledge/comments-qltk/8436/CMT-0548-gia-treo-ao.md) | GIÁ TREO ÁO | fur-co-dinh, wc | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0549](../knowledge/comments-qltk/8436/CMT-0549-con-thieu-ghe-sofa-goc-ghe-don.md) | còn thiếu ghế sofa góc? ghế đôn? | fur-co-dinh, fur-roi | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0550](../knowledge/comments-qltk/8436/CMT-0550-hoi-lai-concept-len-chan.md) | hỏi lại Concept len chân? | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0551](../knowledge/comments-qltk/8436/CMT-0551-vi-tri-cong-tac-den-nguon-dien.md) | vị trí công tắc đèn? nguồn điện? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0552](../knowledge/comments-qltk/8436/CMT-0552-chi-go-40x50-wd-01.md) | CHỈ GỖ 40X50/WD-01? | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0553](../knowledge/comments-qltk/8436/CMT-0553-profile-khong-uon-luon-duoc.md) | profile không uốn lượn được! | fur-co-dinh | CD |  | KN | KTS | ai-giacong | nhap |
| [CMT-0554](../knowledge/comments-qltk/8436/CMT-0554-van-day-25-cat-uon-luon-theo-guong.md) | ván dày 25 cắt uốn lượn theo gương | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0555](../knowledge/comments-qltk/8436/CMT-0555-phai-ghi-chu-nguon-dien-cho-guong.md) | phải ghi chú nguồn điện cho gương! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0556](../knowledge/comments-qltk/8436/CMT-0556-2-ben-giong-nhau.md) | 2 bên giống nhau! | fur-co-dinh | CD |  | CS | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0557](../knowledge/comments-qltk/8436/CMT-0557-cai-nay-phai-fix-san-di-lien-voi-thanh-treo-ao-chu.md) | cái này phải fix sàn & đi liền với thanh treo áo, chứ không đặt tên loose fur! | vat-lieu, ky-hieu-quy-uoc | CD |  | CS | KTV | luat-cung | nhap |
| [CMT-0558](../knowledge/comments-qltk/8436/CMT-0558-dat-chung-ten-j-212-gia-treo-ao-gan-tran.md) | đặt chung TÊN: J-212_GIÁ TREO ÁO GẮN TRẦN | fur-co-dinh, wc | CD |  | CS | KTS | ai-giacong | nhap |
| [CMT-0559](../knowledge/comments-qltk/8436/CMT-0559-the-hien-sai-net-cong.md) | thể hiện sai nét cong! | khac | CD |  | LR | KTS | qc-ban-ve-ttta | nhap |
| [CMT-0560](../knowledge/comments-qltk/8436/CMT-0560-hoi-concept-co-nang-100-len-chan-khong.md) | hỏi Concept có nâng 100 = len chân không? | khac | CD |  | LR | KTS | ai-y-do | nhap |
| [CMT-0561](../knowledge/comments-qltk/8436/CMT-0561-ve-lam-sao-chan-ban-noi-tiep-trong-ellip-nay-la-du.md) | vẽ làm sao chân bàn nội tiếp trong ellip này là đủ! | san, vach | CD |  | CS | KTV | qc-ban-ve-ttta | nhap |
| [CMT-0001](../knowledge/comments-qltk/VI-DU/CMT-0001-vi-du-thieu-kich-thuoc-tong-tu.md) | [Ví dụ] Thiếu kích thước tổng tủ trên mặt đứng J-301 | fur-co-dinh, kich-thuoc | CD | 400 | CS | KTS | ai-giacong | nhap |

## Một mục kiểm trong checklist QC (1)

| ID | Tiêu đề | Hạng mục | Giai đoạn | Tờ | Mức | Vai | Bộ não | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| [CL-0001](../knowledge/checklists/CL-0001-ma-so-to-dung-mau.md) | Mã số tờ trong khung tên đủ 3 cấp và đúng dấu phân cách | khung-ten | SD, DD, CD |  | CS | KTV | luat-cung | nhap |

## Điều khoản tiêu chuẩn, quy chuẩn, quy định nội bộ (7)

| ID | Tiêu đề | Hạng mục | Giai đoạn | Tờ | Mức | Vai | Bộ não | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| [STD-0001](../knowledge/standards/STD-0001-ma-so-to-du-3-cap.md) | Mã số bản vẽ luôn đủ 3 cấp [Tầng]-[Khu].[Số tờ] | khung-ten, bia-danh-muc | SD, DD, CD |  | CS | KTV | luat-cung | nhap |
| [STD-0002](../knowledge/standards/STD-0002-kich-thuoc-chan-so.md) | Kích thước chẵn số: định vị thiết bị trần bội số 50 mm, chi tiết bội số 5 mm | kich-thuoc, tran | DD, CD | 112, 113 | CS | KTV | ai-giacong | nhap |
| [STD-0003](../knowledge/standards/STD-0003-mb-hoan-thien-tran-111-the-hien-cao-do-tran.md) | MB hoàn thiện trần (111) thể hiện cao độ trần so với cote ±0.000 và nét cắt giao vật liệu, cao độ | tran | SD, DD, CD | 111 | CS | KTV | luat-cung | nhap |
| [STD-0004](../knowledge/standards/STD-0004-mat-dung-vach-201-chia-tam-theo-kho-vat-lieu.md) | Mặt đứng vách (201) thể hiện đường chia tấm theo khổ vật liệu, dim module tấm và bề rộng ron | vach | DD, CD | 201 | CS | KTV | ai-giacong | nhap |
| [STD-0005](../knowledge/standards/STD-0005-wc-cao-do-tran-chan-gach-duoi-tu-tren-xuong.md) | WC: cao độ trần tính chẵn gạch, điểm đuổi gạch từ trên xuống, không cắt viên quá nhỏ (306.6, 306.7) | wc, tran, vach | DD, CD | 306.6, 306.7 | CS | KTS | ai-giacong | nhap |
| [STD-0006](../knowledge/standards/STD-0006-mb-tran-tong-den-chieu-diem-canh-tam.md) | MB trần tổng (110): đèn chiếu điểm canh tâm bàn, giường, tranh theo MB bố trí vật dụng 108 | tran, den-chieu-sang | SD, DD, CD | 110 | CS | KTS | ai-y-do | nhap |
| [STD-0007](../knowledge/standards/STD-0007-cd-tach-121-o-cam-122-dien-nhe.md) | Giai đoạn CD tách MB điện thành 121 (ổ cắm điện) và 122 (điện nhẹ) | dien, bia-danh-muc | CD | 120, 121, 122 | NT | Chủ trì | luat-cung | nhap |

## Phản hồi của người QC trên tool (nhập từ phan-hoi/*.jsonl) (23)

| ID | Tiêu đề | Hạng mục | Giai đoạn | Tờ | Mức | Vai | Bộ não | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| [PH-0001](../knowledge/phan-hoi-qc/DGH-BP12/PH-0001-khong-co-ky-hieu-mat-dung-mat-cat-chi-tiet-tham-chieu-tren-m.md) | Không có ký hiệu mặt đứng / mặt cắt / chi tiết tham chiếu trên mặt bằng (tờ 09-1101 có 4 ký hiệu) | dinh-vi |  |  | KN | KTV | luat-cung | nhap |
| [PH-0002](../knowledge/phan-hoi-qc/DGH-BP12/PH-0002-chi-co-truc-20-21-thieu-truc-phuong-con-lai-truc-chu-a-b-de.md) | Chỉ có trục 20, 21, thiếu trục phương còn lại (trục chữ (A, B…)) để định vị | dinh-vi |  |  | CS | KTV | luat-cung | nhap |
| [PH-0003](../knowledge/phan-hoi-qc/DGH-BP12/PH-0003-co-may-va-tam-giac-3-3-vi-tri-nhung-bang-revision-chi-ghi-to.md) | Có mây và tam giác △3 (3 vị trí) nhưng bảng revision chỉ ghi tới REV02 (06/10/2025) | revision |  |  | CS | KTV | luat-cung | nhap |
| [PH-0004](../knowledge/phan-hoi-qc/DGH-BP12/PH-0004-ma-giai-doan-ghi-dgh-bp12-sd-sd-trong-khi-o-giai-doan-ghi-co.md) | Mã giai đoạn ghi 'DGH-BP12-SD' (= SD) trong khi ô Giai đoạn ghi 'CONSTRUCTION DRAWING / BẢN VẼ THI CÔNG' (= CD… | khung-ten |  |  | KN | Chủ trì | luat-cung | nhap |
| [PH-0005](../knowledge/phan-hoi-qc/DGH-BP12/PH-0005-co-may-va-tam-giac-3-3-vi-tri-nhung-bang-revision-chi-ghi-to.md) | Có mây và tam giác △3 (3 vị trí) nhưng bảng revision chỉ ghi tới REV02 (06/10/2025) | revision |  |  | CS | KTV | luat-cung | nhap |
| [PH-0006](../knowledge/phan-hoi-qc/DGH-BP12/PH-0006-ma-giai-doan-ghi-dgh-bp12-sd-sd-trong-khi-o-giai-doan-ghi-co.md) | Mã giai đoạn ghi 'DGH-BP12-SD' (= SD) trong khi ô Giai đoạn ghi 'CONSTRUCTION DRAWING / BẢN VẼ THI CÔNG' (= CD… | khung-ten |  |  | KN | Chủ trì | luat-cung | nhap |
| [PH-0007](../knowledge/phan-hoi-qc/DGH-BP12/PH-0007-co-may-va-tam-giac-3-3-vi-tri-nhung-bang-revision-chi-ghi-to.md) | Có mây và tam giác △3 (3 vị trí) nhưng bảng revision chỉ ghi tới REV02 (06/10/2025) | revision |  |  | CS | KTV | luat-cung | nhap |
| [PH-0008](../knowledge/phan-hoi-qc/DGH-BP12/PH-0008-ma-giai-doan-ghi-dgh-bp12-sd-sd-trong-khi-o-giai-doan-ghi-co.md) | Mã giai đoạn ghi 'DGH-BP12-SD' (= SD) trong khi ô Giai đoạn ghi 'CONSTRUCTION DRAWING / BẢN VẼ THI CÔNG' (= CD… | khung-ten |  |  | CS | Chủ trì | luat-cung | nhap |
| [PH-0009](../knowledge/phan-hoi-qc/DGH-BP12/PH-0009-co-may-va-tam-giac-3-3-vi-tri-nhung-bang-revision-chi-ghi-to.md) | Có mây và tam giác △3 (3 vị trí) nhưng bảng revision chỉ ghi tới REV02 (06/10/2025) | revision |  |  | CS | KTV | luat-cung | nhap |
| [PH-0010](../knowledge/phan-hoi-qc/DGH-BP12/PH-0010-ma-giai-doan-ghi-dgh-bp12-sd-sd-trong-khi-o-giai-doan-ghi-co.md) | Mã giai đoạn ghi 'DGH-BP12-SD' (= SD) trong khi ô Giai đoạn ghi 'CONSTRUCTION DRAWING / BẢN VẼ THI CÔNG' (= CD… | khung-ten |  |  | KN | Chủ trì | luat-cung | nhap |
| [PH-0011](../knowledge/phan-hoi-qc/DGH-BP12/PH-0011-ma-giai-doan-ghi-dgh-bp12-sd-sd-trong-khi-o-giai-doan-ghi-co.md) | Mã giai đoạn ghi 'DGH-BP12-SD' (= SD) trong khi ô Giai đoạn ghi 'CONSTRUCTION DRAWING / BẢN VẼ THI CÔNG' (= CD… | khung-ten |  |  | CS | Chủ trì | luat-cung | nhap |
| [PH-0012](../knowledge/phan-hoi-qc/DGH-BP12/PH-0012-sai-chinh-ta-local-design-consultanl-author-supervision-cons.md) | Sai chính tả 'LOCAL DESIGN CONSULTANL & AUTHOR SUPERVISION' ('CONSULTANL' → 'CONSULTANT') | khung-ten |  |  | KN | Chủ trì | luat-cung | nhap |
| [PH-0013](../knowledge/phan-hoi-qc/DGH-BP12/PH-0013-khung-ten-thieu-ten-cong-trinh-ma-du-an-ten-ban-ve-ma-ban-ve.md) | Khung tên thiếu: tên công trình, mã dự án, tên bản vẽ, mã bản vẽ, đơn vị tham gia | khung-ten |  |  | CS | Chủ trì | luat-cung | nhap |
| [PH-0014](../knowledge/phan-hoi-qc/DGH-BP12/PH-0014-tieng-anh-ghi-truoc-tieng-viet-o-bo-mon-interior-noi-that-09.md) | Tiếng Anh ghi trước tiếng Việt – ô Bộ môn: 'INTERIOR / NỘI THẤT 09/2025' | khung-ten |  |  | KN | KTV | luat-cung | nhap |
| [PH-0015](../knowledge/phan-hoi-qc/DGH-BP12/PH-0015-khung-ten-thieu-ten-cong-trinh-ma-du-an-ten-ban-ve-ma-ban-ve.md) | Khung tên thiếu: tên công trình, mã dự án, tên bản vẽ, mã bản vẽ, đơn vị tham gia | khung-ten |  |  | CS | Chủ trì | luat-cung | nhap |
| [PH-0016](../knowledge/phan-hoi-qc/DGH-BP12/PH-0016-tieng-anh-ghi-truoc-tieng-viet-o-bo-mon-interior-noi-that-09.md) | Tiếng Anh ghi trước tiếng Việt – ô Bộ môn: 'INTERIOR / NỘI THẤT 09/2025' | khung-ten |  |  | KN | KTV | luat-cung | nhap |
| [PH-0017](../knowledge/phan-hoi-qc/DGH-BP12/PH-0017-co-may-va-tam-giac-3-3-vi-tri-nhung-bang-revision-chi-ghi-to.md) | Có mây và tam giác △3 (3 vị trí) nhưng bảng revision chỉ ghi tới REV02 (06/10/2025) | revision |  |  | CS | KTV | luat-cung | nhap |
| [PH-0018](../knowledge/phan-hoi-qc/DGH-BP12/PH-0018-ma-giai-doan-ghi-dgh-bp12-sd-sd-trong-khi-o-giai-doan-ghi-co.md) | Mã giai đoạn ghi 'DGH-BP12-SD' (= SD) trong khi ô Giai đoạn ghi 'CONSTRUCTION DRAWING / BẢN VẼ THI CÔNG' (= CD… | khung-ten |  |  | KN | Chủ trì | luat-cung | nhap |
| [PH-0019](../knowledge/phan-hoi-qc/DGH-BP12/PH-0019-ma-ban-ve-22-1101-khong-theo-dang-3-cap-tang-khu-so-to-vd-f1.md) | Mã bản vẽ '22-1101' không theo dạng 3 cấp [Tầng]-[Khu].[Số tờ] (vd F1-LB.101) | bia-danh-muc |  |  | KN | KTV | luat-cung | nhap |
| [PH-0020](../knowledge/phan-hoi-qc/DGH-BP12/PH-0020-co-12-ky-hieu-revision-3-tren-ban-ve-nhung-khong-doc-duoc-ba.md) | Có 12 ký hiệu revision △3 trên bản vẽ nhưng không đọc được bảng revision | revision |  |  | CS | KTV | luat-cung | nhap |
| [PH-0021](../knowledge/phan-hoi-qc/DGH-BP12/PH-0021-ma-cua-ma-cua-bc-2003-fc-1001b-fc-1001d-fc-1001e-fc-1001g-fc.md) | Mã cửa: mã cửa BC-2003, FC-1001b, FC-1001d, FC-1001e, FC-1001g, FC-1001h, FC-1001i, FC-1001j không theo hệ D-x… | cua |  |  | CS | KTV | luat-cung | nhap |
| [PH-0022](../knowledge/phan-hoi-qc/DGH-BP12/PH-0022-ma-cua-ma-cua-ch-2650-ch-2680-ch-2700-ch-2830-ch-2860-ch-290.md) | Mã cửa: mã cửa CH-2650, CH-2680, CH-2700, CH-2830, CH-2860, CH-2900, CH-3050 không theo hệ D-xx (cửa kiến trúc… | cua |  |  | CS | KTV | luat-cung | nhap |
| [PH-0023](../knowledge/phan-hoi-qc/DGH-BP12/PH-0023-ma-ban-ve-22-1104-khong-theo-dang-3-cap-tang-khu-so-to-vd-f1.md) | Mã bản vẽ '22-1104' không theo dạng 3 cấp [Tầng]-[Khu].[Số tờ] (vd F1-LB.101) | bia-danh-muc |  |  | KN | KTV | luat-cung | nhap |

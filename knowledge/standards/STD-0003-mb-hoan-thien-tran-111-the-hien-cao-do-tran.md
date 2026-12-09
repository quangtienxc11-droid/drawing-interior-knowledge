---
id: STD-0003
loai: tieu-chuan
tieu_de: "MB hoàn thiện trần (111) thể hiện cao độ trần so với cote ±0.000 và nét cắt giao vật liệu, cao độ"
trang_thai: nhap
bo_mon: [fitout]
hang_muc: [tran]
giai_doan: [SD, DD, CD]
ma_to: ["111"]
loai_ban_ve: [mat-bang-tran]
muc: CS
vai: KTV
nhom: "Theo loại tờ"
bo_nao: luat-cung
dang_loi: tran.thieu-cao-do-tran-111
kiem_tu_dong: co-the
kiem_bang: luat
hieu_luc_tu: 2026-11-11
van_ban: "DES-03-13"
phien_ban: "261107"
dieu_khoan: "Danh mục bản vẽ, tờ 111 MB hoàn thiện trần (tr.9); PL01 MB trần (tr.36)"
trich_dan: "_Thể hiện cao độ trần (so với cote +-0.000) _Thể hiện vật liệu hoàn thiện trần _Nét cắt chi tiết giao với vật liệu khác nhau _Nét cắt chi tiết giao với cao độ khác nhau _Nét cắt chi tiết giao trần với vách kính hoặc vách tường, cột _Thể hiện các vị trí lỗ thăm trần"
mo_ta_loi: "Tờ 111 thiếu ký hiệu cao độ trần (CH/+xxxx) cho từng vùng trần, hoặc thiếu lỗ thăm trần"
cach_sua: "Ghi cao độ trần cho mọi vùng trần so với ±0.000; thể hiện nét giao vật liệu, cao độ và lỗ thăm"
can_cu: ["Sổ tay TTTA 261107 · DES-03-13 tờ 111 (tr.9) · PL01 MB trần (tr.36)"]
nguon:
  loai: tieu-chuan
  du_an: ""
  nguoi: "Trích SoTay_TTTA.pdf"
  ngay: 2026-12-08
  file: "TTTA_KhoTriThuc_Nguon/04_TieuChuan/SoTay_TTTA.pdf"
anh: []
luat_lien_quan: []
tags: [nguon-2-so-tay, chua-thanh-luat]
---

## Diễn giải
Kiểm được bằng chữ: trên tờ 111 phải có ít nhất một nhãn cao độ trần (mẫu chữ như `CH`, `+2700`, `FFL+`…). Ứng viên hàm `sheet_has_text` với `so_to: ["111"]`; cần mẫu nhãn cao độ thống nhất của TTTA để viết regex.

# Ngành: Mỹ phẩm (chăm sóc da, trang điểm, bán tại cửa hàng hoặc online)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: my-pham
- ho_so_mau: vi-du-ho-so/ho-so-hat-mo-skincare.md
- chu_cam_nganh: điều trị · đặc trị · chữa khỏi · trị nám · sạch mụn · vĩnh viễn · bay nám · hết nám · mờ nám · trị thâm · dứt điểm · bật tone
- cau_bat_buoc: không
- tu_khoa: mỹ phẩm · serum · kem dưỡng · kem nghệ · kem chống nắng · kem trộn · son môi · sữa rửa mặt · toner · my pham
- ca_thu: my-pham/dat-1.md = ĐẠT
- ca_thu: my-pham/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: my-pham/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: my-pham/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Quảng cáo mỹ phẩm **phải có**: tên mỹ phẩm, công dụng, tên tổ chức/cá nhân chịu trách nhiệm đưa sản phẩm ra thị trường, các cảnh báo theo quy định | Nghị định 342/2025/NĐ-CP Điều 4 (hiệu lực 15/02/2026) | chắc (đọc bản điều khoản 12/12/2026) |
| **Không** được gây hiểu nhầm sản phẩm là thuốc; **không** dùng hình ảnh, trang phục, tên, thư tín của cơ sở y tế, bác sĩ, dược sĩ, nhân viên y tế | Nghị định 342/2025/NĐ-CP Điều 4 | chắc |
| Mỹ phẩm chỉ được bán khi đã có giấy `Phiếu công bố sản phẩm mỹ phẩm` còn hiệu lực; công dụng ghi trên quảng cáo phải khớp công dụng đã công bố | Nghị định 93/2016/NĐ-CP (điều kiện sản xuất mỹ phẩm) · Thông tư 06/2011/TT-BYT (quản lý mỹ phẩm) | chắc về ý; số điều và bản sửa đổi **chưa đối chiếu** |
| "Hàng chính hãng", "auth" là lời khẳng định — chỉ ghi khi có hoá đơn, giấy tờ nhập hàng | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 (cấm thông tin sai, gây nhầm lẫn) | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `điều trị` · `đặc trị` · `chữa khỏi` — ba chữ của dòng "Mỹ phẩm" trong `luat-noi-dung.md` mục 6: biến mỹ phẩm thành thuốc.
- `hết mụn vĩnh viễn` · `trị nám` — công dụng chữa bệnh da, mỹ phẩm không được nhận.
- Chữ cấm riêng của từng shop (vd "hàng auth 100%" khi không có giấy tờ) ⇒ ô `chu_cam_rieng`.
- (vòng 4, theo bài thử phá của Duet A) `sạch mụn` · `vĩnh viễn` · `bay nám` · `hết nám` · `mờ nám` · `trị thâm` · `dứt điểm` · `bật tone` — công dụng điều trị/hiệu quả tuyệt đối viết bằng chữ khác (`trị nám` không khớp `trị thâm nám`).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "trắng da", "giảm thâm", "se khít lỗ chân lông" — chỉ ghi khi đúng công dụng trên giấy `Phiếu công bố`.
- "an toàn cho bà bầu", "dùng được cho trẻ em" — cần bằng chứng của nhà sản xuất.
- Ảnh trước/sau của khách — cần khách đồng ý bằng văn bản; ảnh chỉnh sửa là bịa bằng hình.
- Người mặc áo blouse trắng, chữ "bác sĩ khuyên dùng" — Điều 4 cấm; máy không thấy ảnh nên người duyệt phải xem.

## Xưng hô quen của ngành
- Tự xưng: tên shop, tên chủ shop ("Mơ"), "mình". Gọi khách: "bạn", "nàng" (shop trẻ).
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn), "cưng" (suồng sã).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `chị`, `bé` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

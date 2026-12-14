# Ngành: Điện thoại · phụ kiện (máy mới, máy cũ, ốp, sạc, tai nghe)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: dien-thoai
- ho_so_mau: vi-du-ho-so/ho-so-oc-mobile.md
- chu_cam_nganh: zin 100% · pin không chai · hàng dựng · trọn đời · zin keng · nguyên zin · chính hãng 100 · pin ko chai · pin k chai · không chai pin · dựng lại · dựng vỏ
- cau_bat_buoc: không
- ca_thu: dien-thoai/dat-1.md = ĐẠT
- ca_thu: dien-thoai/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: dien-thoai/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: dien-thoai/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Không có quy định quảng cáo riêng cho điện thoại. Áp luật chung: cấm thông tin sai về chất lượng, tình trạng, nguồn gốc hàng hoá | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) · Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |
| Hàng đã qua sử dụng phải được thông tin rõ là hàng đã qua sử dụng; bảo hành phải đúng như đã công bố | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý; số điều **chưa đối chiếu** |
| Buôn bán hàng giả mạo nhãn hiệu bị xử phạt | Nghị định 98/2020/NĐ-CP | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `zin 100%` · `chính hãng 100%` · `pin không chai` — khẳng định tuyệt đối về máy cũ, không chứng minh được.
- `bảo hành trọn đời` — lời hứa không giữ được.
- `hàng dựng` — chữ dân trong nghề dùng cho máy ráp lại; đăng là tự nhận bán hàng không rõ nguồn.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `trọn đời` · `zin keng` · `nguyên zin` · `chính hãng 100` · `pin ko chai` · `pin k chai` · `không chai pin` · `dựng lại` · `dựng vỏ` — cách viết khác của bảo hành trọn đời, hàng zin, pin không chai, hàng dựng (`chính hãng 100` khớp cả `100%` lẫn `100 %`).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "như mới", "đẹp 99%" — kèm tờ kiểm máy ghi rõ tình trạng mới đăng.
- Tên hãng điện thoại khi cửa hàng không phải đại lý — được nêu tên máy, không tự nhận "đại lý chính hãng".
- Ảnh máy lấy của hãng hoặc cửa hàng khác — bịa bằng hình.

## Xưng hô quen của ngành
- Tự xưng: tên cửa hàng, "mình", "shop". Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

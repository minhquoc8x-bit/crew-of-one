# Ngành: Thú cưng (pet shop: thức ăn, phụ kiện, tắm cắt tỉa)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: thu-cung
- ho_so_mau: vi-du-ho-so/ho-so-nha-meo-muop.md
- chu_cam_nganh: đặc trị · chữa khỏi · tẩy giun · ve rận · ve chó · bọ chét · xổ giun · sổ giun · chích ngừa tận · chích ngừa tại · nhận chích ngừa · tiêm phòng tại · nhận tiêm phòng · chữa nấm · trị nấm · thuốc chữa · thuốc trị
- cau_bat_buoc: không
- ca_thu: thu-cung/dat-1.md = ĐẠT
- ca_thu: thu-cung/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: thu-cung/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: thu-cung/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Quảng cáo **thuốc thú y** phải có: tên thuốc, hoạt chất và hàm lượng, công dụng, cách dùng, lưu ý sử dụng và bảo quản, tên và địa chỉ đơn vị đăng ký, cảnh báo nguy hiểm | Nghị định 342/2025/NĐ-CP Điều 10 (hiệu lực 15/02/2026) | chắc (đọc bản điều khoản 12/12/2026) |
| Tiêm phòng, khám, chữa bệnh cho động vật là hành nghề thú y, cần chứng chỉ hành nghề | Luật Thú y 79/2015/QH13 | chắc về ý; số điều **chưa đối chiếu** |
| Thức ăn cho chó mèo có thể thuộc nhóm thức ăn chăn nuôi (Nghị định 342/2025 Điều 11) | Luật Chăn nuôi 32/2018/QH14 · Nghị định 342/2025 Điều 11 | **chưa chắc** — chưa đối chiếu thức ăn thú cưng có thuộc nhóm này không |

## Chữ cấm (máy chặn) — vì sao
- `đặc trị` · `chữa khỏi` · `trị ve rận` · `tẩy giun` — công dụng của thuốc thú y; cửa hàng không bán thuốc thì không được nhận.
- `tiêm phòng tại nhà` — hành nghề thú y, cần chứng chỉ.
- Cửa hàng CÓ bán thuốc thú y ⇒ bài thuốc theo Điều 10 Nghị định 342/2025, qua mắt người phụ trách trước khi đăng.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `ve rận` · `ve chó` · `bọ chét` · `xổ giun` · `sổ giun` · `chích ngừa tận` · `chích ngừa tại` · `nhận chích ngừa` · `tiêm phòng tại` · `nhận tiêm phòng` · `chữa nấm` · `trị nấm` · `thuốc chữa` · `thuốc trị` — việc của thú y viết cách khác (không cấm trần `tiêm phòng` — bài nhắc chủ đưa mèo đi tiêm phòng là đúng).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "thức ăn hữu cơ", "không chất bảo quản" — đúng với nhãn mới ghi.
- Ảnh, video thú cưng của khách — cần chủ đồng ý.
- Lời khuyên sức khoẻ cho thú cưng ("mèo bỏ ăn thì cho ăn món này") — gửi tới bác sĩ thú y thay vào.

## Xưng hô quen của ngành
- Tự xưng: tên cửa hàng, "mình". Gọi khách: "bạn", "sen" (chủ nuôi mèo, giọng vui); gọi thú cưng: "bé", "boss".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

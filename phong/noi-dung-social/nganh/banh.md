# Ngành: Tiệm bánh (bánh kem, bánh mì ngọt, bánh làm trong ngày)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: banh
- ho_so_mau: vi-du-ho-so/ho-so-tiem-banh.md
- chu_cam_nganh: chữa bệnh · tiểu đường · đái tháo đường · mỡ máu · huyết áp · đường huyết
- cau_bat_buoc: không
- ca_thu: banh/dat-1.md = ĐẠT
- ca_thu: banh/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: banh/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: banh/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Bánh tươi là **thực phẩm thường** (không phải thực phẩm bảo vệ sức khoẻ) ⇒ không có thủ tục đăng ký nội dung quảng cáo riêng, nhưng quảng cáo thực phẩm **phải nêu tên thực phẩm và tên, địa chỉ tổ chức/cá nhân chịu trách nhiệm** | Nghị định 342/2025/NĐ-CP Điều 5 (hiệu lực 15/02/2026) | chắc (đọc bản điều khoản 12/12/2026) |
| Không gắn công dụng chữa bệnh, "tốt cho người tiểu đường" cho thực phẩm thường — gây hiểu nhầm là thuốc | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15), điều cấm quảng cáo gây nhầm lẫn | chắc về ý; số khoản sau bản sửa 2025 **chưa đối chiếu** |
| "Không chất bảo quản", "100% tự nhiên" là lời khẳng định — chỉ ghi khi chứng minh được | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 (cấm thông tin sai, gây nhầm lẫn) | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `chữa bệnh` · `tiểu đường` — gán công dụng y tế cho bánh.
- Chữ cấm riêng của từng tiệm (lời hứa không giữ được, vd "giao trong 1 giờ") ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `đái tháo đường` · `mỡ máu` · `huyết áp` · `đường huyết` — tên bệnh/chỉ số máu khác ngoài `tiểu đường` — bài bánh gán công dụng cho người bệnh.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "ít đường", "ăn kiêng", "không béo" — chỉ ghi khi có công thức chứng minh; ⛔ kèm lời khuyên sức khoẻ.
- "an toàn tuyệt đối", "sạch 100%" — khẳng định không chứng minh được.
- Ảnh bánh của tiệm khác, ảnh mạng ⇒ bịa bằng hình (máy không thấy ảnh).

## Xưng hô quen của ngành
- Tự xưng: "Tiệm", "mình", tên tiệm. Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn, lệch với tiệm nhỏ).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

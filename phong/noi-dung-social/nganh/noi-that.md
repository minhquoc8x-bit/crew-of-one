# Ngành: Nội thất · gia dụng (bàn ghế, tủ kệ, đồ bếp)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: noi-that
- ho_so_mau: vi-du-ho-so/ho-so-xuong-go-nha-moc.md
- chu_cam_nganh: gỗ nguyên khối · bảo hành trọn đời · nguyên tấm · mối mọt không · không bao giờ mối · vĩnh viễn · không độc hại · an toàn tuyệt đối
- cau_bat_buoc: không
- ca_thu: noi-that/dat-1.md = ĐẠT
- ca_thu: noi-that/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: noi-that/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: noi-that/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Không có quy định quảng cáo riêng cho đồ nội thất. Cấm thông tin sai về chất liệu, chất lượng | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) · Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |
| Hàng hoá phải có nhãn ghi thành phần, chất liệu, xuất xứ, tên đơn vị chịu trách nhiệm | Nghị định 43/2017/NĐ-CP về nhãn hàng hoá (sửa bởi Nghị định 111/2021/NĐ-CP) | chắc về ý |
| Bảo hành phải đúng thời hạn, điều kiện đã công bố | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý; số điều **chưa đối chiếu** |

## Chữ cấm (máy chặn) — vì sao
- `gỗ nguyên khối` — gọi ván ghép, MDF là nguyên khối là sai chất liệu; xưởng đóng gỗ nguyên khối thật thì bỏ chữ này khỏi ô.
- `chống mối mọt vĩnh viễn` · `bảo hành trọn đời` · `không độc hại 100%` — lời hứa tuyệt đối không giữ được.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `nguyên tấm` · `mối mọt không` · `không bao giờ mối` · `vĩnh viễn` · `không độc hại` · `an toàn tuyệt đối` — cách nói khác của gỗ nguyên khối, chống mối vĩnh viễn, không độc hại (bỏ số `100%` cho khớp mọi cách viết).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "chống ẩm", "chống trầy" — đúng với loại ván, lớp phủ thật mới ghi.
- Ảnh phòng mẫu lấy từ mạng — bịa bằng hình.
- "Giá tận xưởng", "rẻ hơn" — so sánh với người khác, chữ "rẻ hơn" máy đã chặn chung.

## Xưng hô quen của ngành
- Tự xưng: tên xưởng, "xưởng", "mình". Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

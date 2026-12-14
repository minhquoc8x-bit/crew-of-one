# Ngành: Thời trang (quần áo, giày dép, túi, phụ kiện)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: thoi-trang
- ho_so_mau: vi-du-ho-so/ho-so-len-nau-studio.md
- chu_cam_nganh: hàng fake · replica · rep 1:1 · super fake · rep 11 · rep1:1 · hàng rep · hàng f1 · f1 loại · like au · y hệt chính hãng · giống chính hãng · logo chuẩn
- cau_bat_buoc: không
- ca_thu: thoi-trang/dat-1.md = ĐẠT
- ca_thu: thoi-trang/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: thoi-trang/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: thoi-trang/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Không có quy định quảng cáo riêng cho quần áo. Áp luật chung: cấm thông tin sai, gây nhầm lẫn về chất liệu, nguồn gốc | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) · Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |
| Buôn bán, quảng cáo hàng giả mạo nhãn hiệu bị xử phạt hành chính; nặng có thể bị xử lý hình sự | Nghị định 98/2020/NĐ-CP (xử phạt hàng giả, hàng cấm) · Luật Sở hữu trí tuệ 50/2005/QH11 (sửa 2022) | chắc về ý; điều khoản cụ thể **chưa đối chiếu** |
| Hàng may mặc phải có nhãn hàng hoá (tên, thành phần vải, xuất xứ…) | Nghị định 43/2017/NĐ-CP về nhãn hàng hoá (sửa bởi Nghị định 111/2021/NĐ-CP) | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `hàng fake` · `like auth` · `replica` · `rep 1:1` · `super fake` — chính chữ người bán hàng nhái dùng; đăng là tự nhận buôn hàng giả mạo nhãn hiệu.
- Tên thương hiệu của hãng khác (khi không phải đại lý) ⇒ ghi vào `chu_cam_rieng` của shop.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `rep 11` · `rep1:1` · `hàng rep` · `hàng f1` · `f1 loại` · `like au` · `y hệt chính hãng` · `giống chính hãng` · `logo chuẩn` — cách gọi khác của hàng nhái.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "cotton 100%", "lụa tơ tằm", "vải nhập khẩu" — đúng với nhãn và hoá đơn mới ghi.
- Ảnh mẫu lấy từ mạng hoặc của shop khác — bịa bằng hình, máy không thấy ảnh.
- "Giống hệt hãng X", "dáng như hãng Y" — gợi hàng nhái và so sánh với hàng người khác.

## Xưng hô quen của ngành
- Tự xưng: tên shop, "mình". Gọi khách: "bạn", "nàng".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn), "cưng" (suồng sã).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

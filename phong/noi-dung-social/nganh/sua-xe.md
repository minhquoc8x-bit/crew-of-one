# Ngành: Xe máy · sửa xe (tiệm sửa, thay nhớt, phụ tùng)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: sua-xe
- ho_so_mau: vi-du-ho-so/ho-so-tiem-xe-chu-tu.md
- chu_cam_nganh: độ pô · độ đèn · bảo hành trọn đời · độ bô · pô độ · bô độ · lên pô · bi cầu · trợ sáng · zin 100 · mãi mãi · vĩnh viễn
- cau_bat_buoc: không
- ca_thu: sua-xe/dat-1.md = ĐẠT
- ca_thu: sua-xe/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: sua-xe/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: sua-xe/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Cấm tự ý thay đổi kết cấu, tổng thành, hệ thống của xe khi không được phép (độ pô, độ đèn…) | Luật Trật tự, an toàn giao thông đường bộ 36/2024/QH15 (hiệu lực 01/01/2025) | chắc về ý; số điều **chưa đối chiếu** |
| Báo giá, phụ tùng thay phải đúng thực tế; không khẳng định sai về chất lượng phụ tùng | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |
| Phụ tùng giả mạo nhãn hiệu bị xử phạt | Nghị định 98/2020/NĐ-CP | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `độ pô` · `độ đèn` — thay đổi kết cấu xe trái phép; tiệm làm hoặc quảng cáo là tiếp tay vi phạm.
- `phụ tùng zin 100%` · `bảo hành trọn đời` — khẳng định tuyệt đối không chứng minh được.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `độ bô` · `pô độ` · `bô độ` · `lên pô` · `bi cầu` · `trợ sáng` · `zin 100` · `mãi mãi` · `vĩnh viễn` — độ xe trái phép viết cách khác, và bảo hành mãi mãi.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "phụ tùng chính hãng" — chỉ ghi khi có hoá đơn của nhà phân phối.
- Ảnh xe của khách — che biển số; biển số là thông tin của khách.
- "Sửa được mọi loại xe" — lời hứa rộng quá sức tiệm.

## Xưng hô quen của ngành
- Tự xưng: "Tiệm", tên chủ tiệm ("chú Tư"). Gọi khách: "bạn", "anh chị", "cô chú".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

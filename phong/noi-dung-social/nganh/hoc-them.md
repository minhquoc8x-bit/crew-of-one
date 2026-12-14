# Ngành: Học thêm · dạy kèm (lớp học thêm ngoài nhà trường, gia sư)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: hoc-them
- ho_so_mau: vi-du-ho-so/ho-so-nha-hoc-but-chi.md
- chu_cam_nganh: cam kết đỗ · bao đậu · chắc chắn đỗ · đảm bảo điểm · cam kết đậu · bao đỗ · chắc đỗ · chắc đậu · 100% học sinh · 100% đỗ · hoàn học phí · không đỗ hoàn
- cau_bat_buoc: không
- ca_thu: hoc-them/dat-1.md = ĐẠT
- ca_thu: hoc-them/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: hoc-them/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: hoc-them/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Dạy thêm có thu tiền ngoài nhà trường phải **đăng ký kinh doanh** và **công khai** trước khi tuyển sinh: môn học, thời lượng, địa điểm, hình thức, thời gian, danh sách người dạy, mức thu | Thông tư 29/2024/TT-BGDĐT (hiệu lực 14/02/2025) | chắc (tin chính thống); số điều **chưa đối chiếu**; có dự thảo sửa đổi 2026 **chưa chắc** đã ban hành |
| Giáo viên đang dạy ở trường dạy thêm ngoài trường phải báo hiệu trưởng; không dạy thêm có thu tiền cho học sinh lớp mình đang dạy | Thông tư 29/2024/TT-BGDĐT | chắc về ý; số điều **chưa đối chiếu** |
| Không hứa kết quả thi, điểm số — lời hứa không chứng minh được | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) · Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `cam kết đỗ` · `bao đậu` · `chắc chắn đỗ` · `đảm bảo điểm` — hứa kết quả không ai giữ được.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `cam kết đậu` · `bao đỗ` · `chắc đỗ` · `chắc đậu` · `100% học sinh` · `100% đỗ` · `hoàn học phí` · `không đỗ hoàn` — cách nói khác của cam kết đỗ, và lời hứa hoàn học phí theo kết quả thi.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- Tên, ảnh, điểm số của học sinh — cần ba mẹ đồng ý; ⛔ đăng ảnh mặt học sinh.
- "Giáo viên trường X dạy" — giáo viên đang dạy ở trường phải báo hiệu trưởng; người duyệt hỏi lại.
- Bài tuyển sinh thiếu môn học, lịch học, người dạy, mức thu — máy KHÔNG kiểm được bài đã CÓ đủ, người duyệt kiểm.

## Xưng hô quen của ngành
- Tự xưng: tên lớp, "cô", "thầy", "lớp mình". Gọi khách: "ba mẹ", "phụ huynh"; gọi học sinh: "các con", "các bạn".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý phụ huynh" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

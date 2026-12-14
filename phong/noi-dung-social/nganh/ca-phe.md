# Ngành: Cà phê (quán cà phê, cà phê rang xay bán lẻ)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: ca-phe
- ho_so_mau: vi-du-ho-so/ho-so-ca-phe-goc-pho.md
- chu_cam_nganh: giảm cân · thải độc · đốt mỡ · chữa bệnh · detox · thanh lọc · tan mỡ · giảm mỡ · xuống ký · eo thon · giảm-cân
- cau_bat_buoc: không
- ca_thu: ca-phe/dat-1.md = ĐẠT
- ca_thu: ca-phe/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: ca-phe/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: ca-phe/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Quảng cáo thực phẩm phải nêu **tên thực phẩm** và **tên, địa chỉ** người chịu trách nhiệm | Nghị định 342/2025/NĐ-CP Điều 5 (hiệu lực 15/02/2026) | chắc |
| Không gắn công dụng giảm cân, thải độc, chữa bệnh cho thực phẩm thường | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) — cấm quảng cáo gây nhầm lẫn | chắc về ý |
| "Nguyên chất", "không pha tạp" là lời khẳng định — chỉ ghi khi chứng minh được | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `giảm cân` · `thải độc` · `đốt mỡ` · `chữa bệnh` — gán công dụng sức khoẻ cho cà phê.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `detox` · `thanh lọc` · `tan mỡ` · `giảm mỡ` · `xuống ký` · `eo thon` · `giảm-cân` — cách nói khác của giảm cân/thải độc (gạch nối `giảm-cân` ghi riêng vì máy so chuỗi).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "nguyên chất", "sạch", "không tẩm ướp" — đúng với cách rang thật mới ghi.
- "Tỉnh táo cả ngày", "tốt cho tim" — lời khuyên sức khoẻ, không đăng.
- Ảnh vườn cà phê không phải vườn nhà cung cấp của quán — bịa bằng hình.

## Xưng hô quen của ngành
- Tự xưng: tên quán, "mình". Gọi khách: "bạn".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

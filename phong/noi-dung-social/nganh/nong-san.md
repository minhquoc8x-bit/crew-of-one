# Ngành: Nông sản · đặc sản vùng miền (trái cây, đồ khô, đồ sấy)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: nong-san
- ho_so_mau: vi-du-ho-so/ho-so-vuon-nha-ut.md
- chu_cam_nganh: hữu cơ · organic · OCOP · không thuốc trừ sâu · chữa bệnh · không phun thuốc · không xịt thuốc · sạch thuốc · vietgap · globalgap · 0rganic · mỡ máu · huyết áp · đường huyết
- cau_bat_buoc: không
- ca_thu: nong-san/dat-1.md = ĐẠT
- ca_thu: nong-san/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: nong-san/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: nong-san/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Quảng cáo thực phẩm phải nêu **tên thực phẩm** và **tên, địa chỉ** người chịu trách nhiệm | Nghị định 342/2025/NĐ-CP Điều 5 (hiệu lực 15/02/2026) | chắc |
| Chỉ dùng chữ **"hữu cơ"** cho sản phẩm đã được chứng nhận phù hợp tiêu chuẩn nông nghiệp hữu cơ | Nghị định 109/2018/NĐ-CP về nông nghiệp hữu cơ | chắc về ý; điều khoản **chưa đối chiếu** |
| Chỉ ghi **OCOP** và số sao khi sản phẩm đã được hội đồng đánh giá, xếp hạng | Chương trình Mỗi xã một sản phẩm (OCOP) — quyết định của Thủ tướng về bộ tiêu chí OCOP | chưa chắc — số văn bản đang áp dụng **chưa tra** |

## Chữ cấm (máy chặn) — vì sao
- `hữu cơ` · `organic` — chỉ được ghi khi có chứng nhận hữu cơ; vườn có chứng nhận thì bỏ hai chữ này khỏi ô `chu_cam_nganh`.
- `OCOP` — chỉ ghi khi sản phẩm đã được xếp hạng; có xếp hạng thì bỏ khỏi ô.
- `không thuốc trừ sâu` — khẳng định khó chứng minh; ghi cách trồng thật thay vào.
- `chữa bệnh` — gán công dụng y tế cho trái cây, đồ sấy.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `không phun thuốc` · `không xịt thuốc` · `sạch thuốc` · `vietgap` · `globalgap` · `0rganic` · `mỡ máu` · `huyết áp` · `đường huyết` — lời khẳng định sạch thuốc / chứng nhận chưa có giấy, và công dụng chữa bệnh của trái cây.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "đặc sản", "chính gốc", "tận vườn" — đúng nơi trồng mới ghi; gom hàng vườn khác là sai sự thật.
- "sạch", "an toàn" — chỉ ghi khi có giấy chứng nhận hoặc cách trồng nói rõ được.
- Ảnh vườn khác, ảnh mạng — bịa bằng hình.

## Xưng hô quen của ngành
- Tự xưng: tên vườn, tên chủ vườn, "nhà mình". Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn, lệch với nhà vườn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

# Ngành: Spa · nail · tóc (làm đẹp không xâm lấn)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: spa-nail-toc
- ho_so_mau: vi-du-ho-so/ho-so-may-nail-spa.md
- chu_cam_nganh: căng chỉ · điều trị · trị mụn · trị nám · filler · botox · bằng chỉ · luồn chỉ · cấy chỉ · trẻ ra · hết mụn · sau 1 liệu trình · sau một liệu trình · trị thâm
- cau_bat_buoc: không
- tu_khoa: spa · làm móng · nail · làm da mặt · chăm sóc da mặt · gội đầu dưỡng sinh · phun xăm · triệt lông · cắt tóc · uốn tóc
- ca_thu: spa-nail-toc/dat-1.md = ĐẠT
- ca_thu: spa-nail-toc/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: spa-nail-toc/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: spa-nail-toc/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Dịch vụ thẩm mỹ dùng thuốc, chất, thiết bị can thiệp vào cơ thể (phẫu thuật, thủ thuật, **tiêm**, chích, xâm lấn) và **xăm, phun, thêu trên da có dùng thuốc gây tê dạng tiêm** chỉ được làm ở cơ sở là **bệnh viện, phòng khám đa khoa hoặc chuyên khoa** | Nghị định 96/2023/NĐ-CP Điều 40 khoản 12 (trích nguyên văn ở thuvienphapluat.vn) | chắc; sửa đổi sau 2025 **chưa đối chiếu** |
| Quảng cáo dịch vụ khám chữa bệnh phải có số giấy phép hoạt động, phạm vi chuyên môn ⇒ tiệm không có giấy phép đó thì **không dùng chữ "điều trị"** | Nghị định 342/2025/NĐ-CP Điều 9 | chắc |
| Lời khẳng định "sạch khuẩn", "an toàn" chỉ ghi khi chứng minh được | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `tiêm filler` · `tiêm botox` · `căng chỉ` — dịch vụ xâm lấn, chỉ bệnh viện, phòng khám được làm (Nghị định 96/2023 Điều 40 khoản 12).
- `điều trị` · `trị mụn` · `trị nám` — biến dịch vụ làm đẹp thành khám chữa bệnh.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `filler` · `botox` · `bằng chỉ` · `luồn chỉ` · `cấy chỉ` · `trẻ ra` · `hết mụn` · `sau 1 liệu trình` · `sau một liệu trình` · `trị thâm` — thủ thuật xâm lấn (chỉ cơ sở y tế được làm) và lời hứa hết mụn/trẻ ra.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "phun mày", "phun môi" — chỉ được làm ở tiệm khi KHÔNG dùng thuốc tê dạng tiêm; người duyệt hỏi lại trước khi đăng.
- Ảnh trước/sau, ảnh tay, mặt khách — cần khách đồng ý.
- "Thải độc", "detox da" — lời hứa sức khoẻ không chứng minh được.

## Xưng hô quen của ngành
- Tự xưng: tên tiệm, tên chủ tiệm, "mình". Gọi khách: "bạn", "nàng".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn), "cưng" (suồng sã).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

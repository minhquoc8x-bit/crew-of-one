# Ngành: Homestay · nhà nghỉ nhỏ cho khách du lịch

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: homestay
- ho_so_mau: vi-du-ho-so/ho-so-may-doi-homestay.md
- chu_cam_nganh: chuẩn 5 sao · chuẩn 4 sao · không cần giấy tờ · 5* · 4* · khách sạn 5 sao · tiêu chuẩn 5 · không cần cccd · không cần căn cước · không cần cmnd · không cần khai báo
- cau_bat_buoc: không
- ca_thu: homestay/dat-1.md = ĐẠT
- ca_thu: homestay/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: homestay/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: homestay/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Không có quy định quảng cáo riêng cho homestay. Chỉ ghi **hạng sao** khi cơ sở lưu trú đã được cơ quan du lịch xếp hạng | Luật Du lịch 09/2017/QH14 (xếp hạng cơ sở lưu trú) | chắc về ý; số điều **chưa đối chiếu** |
| Cơ sở cho thuê lưu trú phải **thông báo lưu trú** cho khách với công an nơi cư trú | Luật Cư trú 68/2020/QH14 | chắc về ý |
| Ảnh, mô tả phòng phải đúng thực tế | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `chuẩn 5 sao` · `chuẩn 4 sao` — hạng sao chỉ ghi khi đã được xếp hạng; homestay có hạng thật thì ghi đúng hạng và bỏ chữ đó khỏi ô.
- `không cần khai báo tạm trú` · `không cần giấy tờ` — mời khách lách quy định thông báo lưu trú.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `5*` · `4*` · `khách sạn 5 sao` · `tiêu chuẩn 5` · `không cần cccd` · `không cần căn cước` · `không cần cmnd` · `không cần khai báo` — tự xếp sao (kể cả ký hiệu `5*`) và lời mời bỏ khai báo lưu trú.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "view săn mây", "gần trung tâm" — đúng thực tế mới ghi; ghi khoảng cách thật.
- Ảnh phòng chụp góc rộng, chỉnh màu — khách thấy khác khi tới.
- Ảnh, video có mặt khách — cần khách đồng ý.

## Xưng hô quen của ngành
- Tự xưng: tên homestay, "nhà mình". Gọi khách: "bạn", "cả nhà".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng khách sạn lớn, lệch với homestay).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

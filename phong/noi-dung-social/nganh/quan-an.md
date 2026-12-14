# Ngành: Quán ăn (cơm, bún, phở, món nhà làm, giao đồ ăn)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: quan-an
- ho_so_mau: vi-du-ho-so/ho-so-quan-com-co-ba.md
- chu_cam_nganh: rượu ngâm · rượu thuốc · bổ thận · chữa bệnh · tráng dương · rượu đế · ba kích · mạnh thận · khoẻ gân cốt · khỏe gân cốt · đàn ông ăn · 40 độ · 45 độ
- cau_bat_buoc: không
- ca_thu: quan-an/dat-1.md = ĐẠT
- ca_thu: quan-an/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: quan-an/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: quan-an/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Quảng cáo thực phẩm phải nêu **tên thực phẩm** và **tên, địa chỉ** tổ chức/cá nhân chịu trách nhiệm | Nghị định 342/2025/NĐ-CP Điều 5 (hiệu lực 15/02/2026) | chắc |
| Cấm quảng cáo rượu từ 15 độ trở lên; rượu bia dưới 15 độ quảng cáo có điều kiện riêng | Luật Phòng, chống tác hại của rượu, bia 44/2019/QH14 | chắc về ý; số điều và điều kiện cụ thể **chưa đối chiếu** |
| Món ăn không được gắn công dụng chữa bệnh, bồi bổ như thuốc | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) — cấm quảng cáo gây nhầm lẫn | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `rượu ngâm` · `rượu thuốc` — thường trên 15 độ: cấm quảng cáo.
- `bổ thận` · `tráng dương` · `chữa bệnh` — gán công dụng y tế cho món ăn.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `rượu đế` · `ba kích` · `mạnh thận` · `khoẻ gân cốt` · `khỏe gân cốt` · `đàn ông ăn` · `40 độ` · `45 độ` — rượu nặng, rượu ngâm dược liệu, công dụng bổ thận (không cấm `rượu nếp` — cơm rượu nếp là món tráng miệng).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "không bột ngọt", "ít dầu", "rau sạch" — chỉ ghi khi quán thật sự làm vậy mỗi ngày.
- Ảnh món ăn của quán khác, ảnh mạng — bịa bằng hình.
- Bia (dưới 15 độ) — được quảng cáo có điều kiện, người duyệt kiểm trước khi đăng.

## Xưng hô quen của ngành
- Tự xưng: "Quán", tên chủ quán ("cô Ba"), "mình". Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn, lạ với quán nhỏ).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

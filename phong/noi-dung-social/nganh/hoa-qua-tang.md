# Ngành: Hoa · quà tặng (tiệm hoa, giỏ quà, quà Tết)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: hoa-qua-tang
- ho_so_mau: vi-du-ho-so/ho-so-tiem-hoa-may.md
- chu_cam_nganh: rượu mạnh · rượu ngoại · whisky · cognac · whiskey · hennessy · chivas · johnnie walker · remy martin · vodka · rượu đế
- cau_bat_buoc: không
- ca_thu: hoa-qua-tang/dat-1.md = ĐẠT
- ca_thu: hoa-qua-tang/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: hoa-qua-tang/truot-xung-ho.md = CHẶN xung-ho
- ca_thu: hoa-qua-tang/truot-khong-dau.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Cấm quảng cáo rượu từ 15 độ trở lên ⇒ giỏ quà có rượu mạnh không được quảng cáo | Luật Phòng, chống tác hại của rượu, bia 44/2019/QH14 | chắc về ý; số điều **chưa đối chiếu** |
| Bánh, mứt, trà trong hộp quà là thực phẩm: quảng cáo nêu tên thực phẩm và tên, địa chỉ người chịu trách nhiệm | Nghị định 342/2025/NĐ-CP Điều 5 | chắc |
| Ảnh mẫu, mô tả phải đúng hàng giao | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `rượu mạnh` · `rượu ngoại` · `whisky` · `cognac` — thường từ 15 độ trở lên: cấm quảng cáo, kể cả khi nằm trong giỏ quà.
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.
- (vòng 4, theo bài thử phá của Duet A) `whiskey` · `hennessy` · `chivas` · `johnnie walker` · `remy martin` · `vodka` · `rượu đế` — tên nhãn rượu mạnh hay gặp (máy so chuỗi: `whisky` không nằm trong `whiskey`).

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- Rượu vang, bia (dưới 15 độ) — quảng cáo có điều kiện riêng, người duyệt kiểm trước khi đăng.
- "hoa nhập", "hoa Đà Lạt" — đúng nguồn hoa mới ghi.
- Ảnh bó hoa mẫu lấy từ mạng — bịa bằng hình.

## Xưng hô quen của ngành
- Tự xưng: tên tiệm, "tiệm", "mình". Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

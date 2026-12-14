# Việc (f) — Lãi từng đơn trên sàn (Shopee, TikTok Shop, Lazada…)
> Ý lấy từ `minhnv0807/ai-business-skills` (giấy phép MIT, Copyright (c) 2025 Over Powers Agency), skill `76-van-hanh-san-tmdt` bước 1 — viết lại cho người dùng Excel 2016 ở Việt Nam. Ghi công đủ: `NGUON-BEN-THU-BA.md` ở gốc gói.

Người bán trên sàn thấy doanh thu mà không thấy lãi: phí sàn, phí thanh toán, ship shop chịu, voucher, quảng cáo trừ dần từng đơn. Việc này dựng một sheet tính **lãi từng đơn** và **ROAS hoà vốn** (doanh thu quảng cáo tối thiểu cho mỗi đồng quảng cáo để không lỗ).

Luôn bắt đầu bằng FORM (SKILL.md luật 1): xin tiêu đề cột của file đơn hàng xuất từ trang người bán + vài dòng bịa. ⛔ xin file đơn thật — tên, số điện thoại, địa chỉ người mua là dữ liệu cá nhân của người khác.

## 1. Sheet THAM_SO — mỗi khoản phí một dòng, có tên, có ngày kiểm
| Khoản | Tỷ lệ (%) hoặc số tiền | Ngày kiểm | Chép từ đâu |
|---|---|---|---|
| Phí cố định Sàn A | [điền] | [ngày] | trang người bán → biểu phí |
| Phí thanh toán Sàn A | [điền] | [ngày] | như trên |
| (mỗi sàn, mỗi khoản một dòng) | | | |
- ⛔ gõ số % thẳng vào công thức. Mọi công thức trỏ vào THAM_SO ⇒ sàn đổi phí chỉ sửa một ô.
- ⛔ AI tự điền tỷ lệ phí của sàn từ trí nhớ: biểu phí đổi theo ngành hàng và theo đợt. Người dùng chép từ trang người bán, ghi ngày kiểm. Câu trả lời ghi rõ: "Tỷ lệ phí anh/chị chép từ trang người bán, ghi ngày kiểm cạnh mỗi dòng."
- File xuất của sàn **đã có cột số tiền phí từng đơn** ⇒ dùng số đó, bỏ cột tỷ lệ — số sàn đã trừ thật đúng hơn số tính lại.

## 2. Sheet DON — dữ liệu đơn + cột tính
Cột A–M theo file xuất (ví dụ ở `vi-du/don-san.csv`): Mã đơn · Sàn · Ngày · Trạng thái · Mặt hàng · Số lượng · Giá bán · Giá vốn · Phí sàn (%) · Phí thanh toán (%) · Ship shop chịu · Voucher shop · Quảng cáo phân bổ.
File không có cột tỷ lệ phí ⇒ thêm bằng tra cứu từ THAM_SO: `=VLOOKUP(B2;THAM_SO!$A$2:$B$20;2;0)`.

Làm sạch trước (công thức ở `cong-thuc.md`): giá bán dạng chữ `189.000` ⇒ cột phụ `=VALUE(SUBSTITUTE(G2;".";""))` rồi Paste Values đè lại; trạng thái có khoảng trắng thừa ⇒ công thức dưới đã bọc `TRIM`.

| Cột | Tên | Công thức dòng 2 (kéo xuống) |
|---|---|---|
| N | Doanh thu | `=IF(TRIM(D2)="Hoàn";0;F2*G2)` |
| O | Giá vốn | `=IF(TRIM(D2)="Hoàn";0;F2*H2)` |
| P | Phí sàn | `=N2*(I2+J2)/100` |
| Q | Lãi trước quảng cáo | `=N2-O2-P2-K2-IF(TRIM(D2)="Hoàn";0;L2)` |
| R | Lãi đơn | `=Q2-M2` |
| S | Cờ | `=IF(R2<0;"LỖ";"")` |

Tổng dưới bảng: lãi cả kỳ `=SUM(R2:R500)` · số đơn lỗ `=COUNTIF(S2:S500;"LỖ")` · **ROAS hoà vốn** `=SUM(N2:N500)/SUM(Q2:Q500)`.
Đơn hoàn: hàng về kho nên giá vốn, phí sàn, voucher không tính; shop vẫn mất ship và tiền quảng cáo đã chạy. Sàn nào thu phí cả đơn hoàn ⇒ thêm khoản đó vào THAM_SO.

## 3. Đọc kết quả cho người dùng
- **ROAS hoà vốn** = 1 ÷ biên lãi trước quảng cáo. Ví dụ 3,08: mỗi 1 đồng quảng cáo phải mang về ít nhất 3,08 đồng doanh thu thì kỳ đó mới không lỗ. ROAS trong trang quảng cáo của sàn thấp hơn số này ⇒ quảng cáo đang ăn hết lãi.
- Tổng lãi trước quảng cáo ≤ 0 ⇒ ROAS hoà vốn vô nghĩa (chia cho số âm): món đó lỗ trước cả khi chạy quảng cáo — xem lại giá bán hoặc voucher, đừng tăng quảng cáo.
- Đơn lỗ vì voucher shop (đơn nhỏ, voucher to) ⇒ gợi ý đặt giá trị đơn tối thiểu cho voucher. Chỉ nói điều số liệu cho thấy, ⛔ hứa lãi.
- Công thức chạy được trên Excel 2016, WPS, Google Sheets (chỉ dùng IF, TRIM, SUM, COUNTIF, VLOOKUP, VALUE, SUBSTITUTE).

## 4. Dữ liệu giả để thử
`vi-du/don-san.csv` (6 đơn bịa, tỷ lệ phí GIẢ ĐỊNH, cài bẫy: giá dạng chữ, trạng thái thừa khoảng trắng, một đơn hoàn, một đơn lỗ vì voucher). Đáp án tính bằng máy ở `vi-du/dap-an.json`, khoá `don_san`: tổng lãi 227.180 đ · đơn lỗ D004, D005 · ROAS hoà vốn 3,08.

Kết câu trả lời bằng **"Bước tiếp theo ở máy anh/chị:"** — 1. chép biểu phí vào THAM_SO kèm ngày kiểm · 2. dán đơn tháng này vào DON · 3. lọc cột S = LỖ, xem đơn nào lỗ vì sao.

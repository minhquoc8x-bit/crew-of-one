# Việc (e) — Báo cáo theo form công ty hoặc form riêng

Việc người dùng làm nhiều nhất. Cách làm: AI dựng **file mẫu có sẵn công thức** từ FORM → người dùng dán số thật vào file đó **ở máy mình** → báo cáo tự ra.

## Bước 1 — Hỏi (gom trong MỘT lượt)
1. Form của công ty hay form tự làm? Báo cáo kỳ nào (tuần/tháng/quý), nộp cho ai?
2. Dữ liệu nguồn từ đâu: xuất từ phần mềm (kế toán, bán hàng…) hay nhập tay? Một file hay nhiều file/sheet?
3. Máy dùng gì: Excel 2016/2019, Excel 365/2021, WPS, Google Sheets? (không biết ⇒ coi là Excel 2016)
4. FORM của **cả hai**: file NGUỒN (dữ liệu) và file BÁO CÁO (form phải nộp). Lấy bằng một trong ba cách:
   - (khuyên dùng) chạy `rut_form.ps1` rồi dán kết quả — xem `rut-form.md`;
   - gõ tay: tên sheet + dòng tiêu đề cột + 2 dòng bịa;
   - tải lên **file form đã xoá số** — chỉ sau khi làm đủ danh sách xoá dưới đây.

## Danh sách xoá trước khi tải form lên (nhắc nguyên văn khi người dùng muốn tải file)
- Số liệu kỳ trước còn trong form (chọn vùng số → Delete; giữ công thức).
- Tên công ty, mã số thuế, địa chỉ ở dòng tiêu đề phía trên bảng.
- Tên khách/nhà cung cấp/nhân viên trong bảng **và trong TÊN SHEET** (đổi thành KH01, KH02…).
- Sheet ẩn (chuột phải tab sheet → Unhide), ô ghi chú (Review → Delete comments), Name Manager.
- Liên kết tới file khác (Data → Edit Links → Break Link).
- Thông tin tác giả: File → Info → Check for Issues → Inspect Document → Remove All.
Lý do: form cũ hay còn số kỳ trước + tên công ty; tải lên là đã gửi.

## Bước 2 — Dựng file mẫu
Cấu trúc file `.xlsx` (tạo bằng code nếu có công cụ tạo file; không có thì đưa hướng dẫn dựng tay + công thức):
- Sheet **NHAP**: đúng tiêu đề cột của file nguồn, 5–10 dòng BỊA tô vàng, dòng 1 ghi "DỮ LIỆU GIẢ — xoá rồi dán số thật (Paste Special → Values)".
- Sheet **BAO_CAO**: đúng form phải nộp; ô số liệu là công thức đọc từ NHAP (thường `SUMIFS`, `COUNTIFS`), vùng tham chiếu dài sẵn (vd `NHAP!$D$2:$D$5000`) để dán dữ liệu dài hơn mẫu không phải sửa.
- Sheet **KIEM_TRA**: tổng nguồn, tổng báo cáo, chênh lệch, chữ "KHỚP"/"LỆCH" — `=IF(ABS(B2-B3)<1;"KHỚP";"LỆCH")`.
- Sheet **HUONG_DAN**: 5 dòng — dán vào đâu, kiểm ở đâu, lỗi hay gặp.
Giới hạn: chỉ hàm Excel 2016 (SKILL.md luật 2.2), công thức trong file dùng dấu `,`.

## Bước 3 — Bẫy phải xử lý ngay trong file mẫu
| Bẫy | Cách trong file mẫu |
|---|---|
| Ngày lưu dạng chữ `dd/mm/yyyy` (hay gặp ở file xuất phần mềm) | cột phụ `=IF(ISNUMBER(A2);A2;DATE(RIGHT(A2;4);MID(A2;4;2);LEFT(A2;2)))` |
| Số dạng chữ `1.000.000` | cột phụ `=IF(ISNUMBER(D2);D2;VALUE(SUBSTITUTE(D2;".";"")))` |
| Dòng cộng chen giữa bảng ("Cộng", "Tổng") | loại bằng điều kiện `SUMIFS(...;C:C;"<>Cộng*")` hoặc cột phụ đánh dấu dòng tổng |
| Khoảng trắng thừa trong mã/tên | so khớp trên cột phụ `=TRIM(B2)` |
| Tiêu đề 2 tầng, ô gộp, tiêu đề không ở dòng 1 | NHAP chỉ giữ MỘT dòng tiêu đề; hướng dẫn chép dữ liệu từ dòng đầu tiên dưới tiêu đề |
| File xuất phần mềm kế toán: vài dòng chữ trên bảng, tiêu đề không dấu, dòng "Tong cong" cuối | ghi rõ "xoá các dòng trên tiêu đề và dòng tổng cuối trước khi dán" |
| Tên có dấu gõ hai kiểu (trông giống nhau nhưng SUMIFS không khớp) | xem `viec-a-excel.md` mục làm sạch (Unikey chuyển mã) |
| Cột phông cũ TCVN3/VNI (chữ kiểu `Ghi chó`, `C«ng ty`) | Unikey → Công cụ chuyển mã, nguồn TCVN3 (ABC) hoặc VNI → đích Unicode |

## Bước 4 — Trả cho người dùng
1. File mẫu (hoặc công thức từng ô nếu không tạo được file).
2. Bảng ngắn: ô nào của báo cáo lấy từ cột nào của nguồn.
3. **Bước tiếp theo ở máy anh/chị:** mở file → xoá dòng giả ở NHAP → dán số thật (Paste Special → Values) → xem KIEM_TRA báo "KHỚP".
Lần sau làm kỳ mới: chỉ cần dán số mới vào NHAP — không cần chat lại.

## Ước lượng lượt (gói miễn phí)
Trọn một vòng thường 3–5 lượt: (1) hỏi FORM → (2) người dùng gửi FORM → (3) AI trả file mẫu → (4–5) sửa lỗi. Hết lượt sau bước 3: người dùng vẫn có file mẫu dùng được. Hết lượt trước bước 3: không mất dữ liệu (dữ liệu chưa từng rời máy), chỉ mất phần đã hỏi — lần sau dán lại FORM là làm tiếp.

# Việc (a) — Excel: gộp, làm sạch, đối chiếu, báo cáo tuần/tháng

Luôn bắt đầu bằng FORM (SKILL.md luật 1). Công thức lấy ở `cong-thuc.md`.

## Gộp nhiều file / nhiều sheet cùng cấu trúc
1. **Power Query (Excel 2016 trở lên, chính):** đặt các file vào một thư mục → Data → Get Data → From File → From Folder → Combine & Transform → Close & Load. Kỳ sau thả file mới vào thư mục → Data → Refresh All.
   - Excel 2010/2013: Power Query là add-in tải riêng; không có ⇒ cách tay.
   - WPS, Google Sheets: không có Power Query ⇒ cách tay (Google Sheets có thể dùng `={Sheet1!A2:F;Sheet2!A2:F}`).
2. **Cách tay (luôn chạy được):** tạo sheet GOP có đúng tiêu đề → chép dữ liệu từng file, dán nối tiếp (Paste Special → Values) → thêm cột "Nguồn" ghi tên file/tháng để còn lần ngược.
3. **VBA (phụ):** chỉ đưa khi người dùng hỏi và máy cho chạy macro; luôn kèm cách tay ở trên.

## Làm sạch
- Khoảng trắng thừa, ngày dạng chữ, số dạng chữ `1.000.000`: công thức ở `cong-thuc.md` mục Làm sạch, làm trên **cột phụ** rồi Paste Values đè lại.
- Dòng cộng/dòng trống chen giữa: lọc (Data → Filter) cột nội dung chứa "Cộng"/"Tổng" → xoá dòng → bỏ lọc.
- **Tên có dấu gõ hai kiểu** (dựng sẵn và tổ hợp — trông giống hệt nhau, nhưng SUMIFS/VLOOKUP coi là khác): chép cột → Unikey → Công cụ (Ctrl+Shift+F6) → nguồn "Unicode tổ hợp", đích "Unicode" → Chuyển mã → dán lại. Dấu hiệu: hai tên giống nhau mà `=A2=B2` ra FALSE, hoặc `=LEN(A2)` dài hơn số chữ thấy được.
- **Phông cũ TCVN3 (.VnTime) / VNI**: chữ hiện kiểu `C«ng ty`, `Ghi chó` ⇒ Unikey chuyển mã, nguồn TCVN3 (ABC) hoặc VNI Windows → đích Unicode. Rồi đổi phông ô sang Times New Roman/Arial.
- **CSV vỡ dấu** (mở đúp ra `NgÃ y`): đừng mở đúp. Data → From Text/CSV → File Origin chọn **65001: Unicode (UTF-8)** → Load. Excel đời cũ: Data → From Text → chọn 65001.
- File `.xls` đời cũ: File → Save As → Excel Workbook (*.xlsx) trước khi làm.

## Đối chiếu số liệu (vd: sổ kế toán với sao kê, file A với file B)
1. Xác định **khoá** chung (mã KH, số hoá đơn, số chứng từ). Chuẩn hoá khoá trước: TRIM, cùng kiểu (số hay chữ — `0123` khác `123`).
2. Sheet DOI_CHIEU: danh sách khoá (gộp hai bên, Data → Remove Duplicates) → cột tổng bên A (`SUMIFS`), cột tổng bên B, chênh lệch, KHỚP/LỆCH.
3. Cột "có bên kia không": `COUNTIF` (`cong-thuc.md` mục Tra cứu).
4. Kết quả trả người dùng: chỉ công thức + cách đọc; người dùng tự xem dòng LỆCH ở máy.

## Báo cáo tuần/tháng
- Cột ngày phải là ngày thật (không phải chữ) — kiểm bằng `=ISNUMBER(A2)`.
- Ô "Từ ngày"/"Đến ngày" gõ tay; mọi `SUMIFS` tham chiếu hai ô đó ⇒ kỳ sau chỉ đổi hai ô.
- Bảng tổng hợp nhanh không cần công thức: Insert → PivotTable (có trong Excel 2016, WPS; Google Sheets có "Pivot table").
- Báo cáo theo form có sẵn của công ty ⇒ chuyển sang `viec-e-bao-cao-form.md`.

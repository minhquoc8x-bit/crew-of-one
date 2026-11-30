# Lấy FORM từ file Excel (không gửi dữ liệu)

Đưa người dùng 3 cách, từ dễ tới khó. Kết quả cần: tên sheet · dòng tiêu đề cột · kiểu từng cột · số dòng. **Không cần giá trị ô.**

## Cách 1 — Máy rút FORM `rut_form.ps1` (PowerShell có sẵn trên Windows, không cài gì)
AI đưa nội dung file `rut_form.ps1` (trong skill này) cho người dùng nếu họ chưa có.
1. Lưu thành `rut_form.ps1` (Notepad → Save As → Encoding: UTF-8) — hoặc bỏ qua bước này nếu dùng cách dán (bước 3).
2. Chạy: bấm Start, gõ `powershell`, mở, gõ:
   `powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\Desktop\rut_form.ps1" "$env:USERPROFILE\Documents\bao-cao.xlsx" > "$env:USERPROFILE\Desktop\form.txt"`
3. **Máy công ty khoá chạy file .ps1** (báo "running scripts is disabled"): mở `rut_form.ps1` bằng Notepad → chép TẤT CẢ → dán vào cửa sổ PowerShell → Enter → gõ:
   `Get-FormExcel "$env:USERPROFILE\Documents\bao-cao.xlsx" | Out-File "$env:USERPROFILE\Desktop\form.txt" -Encoding utf8`
   Thay `Documentsao-cao.xlsx` bằng đường dẫn file của anh/chị (giữ Shift + chuột phải vào file → **Copy as path** → dán).
4. Tên sheet là tên khách/người ⇒ thêm `-CheTenSheet`.
5. Mở `form.txt`, **đọc lại**, rồi dán vào chat.
Máy đọc .xlsx/.xlsm (giải nén, không cần mở Excel). `.xls` đời cũ: Save As → .xlsx trước. File có mật khẩu mở: Save As bản không mật khẩu ở máy mình trước. File đang mở trong Excel vẫn đọc được nếu Excel không khoá — lỗi thì đóng Excel rồi chạy lại.

## Cách 2 — Làm tay trong Excel (khi PowerShell bị khoá hẳn)
1. Mở file → chuột phải một tab sheet → xem danh sách sheet; gõ lại tên (đổi tên khách thành KH01…).
2. Với mỗi sheet cần dùng: chọn dòng tiêu đề cột → Copy → dán vào chat (chỉ dòng tiêu đề, không dán dòng dưới).
3. Gõ thêm: tiêu đề ở dòng mấy, có mấy tầng, dữ liệu khoảng bao nhiêu dòng, cột nào là ngày/số/chữ.
4. (Tuỳ) 2 dòng BỊA theo đúng kiểu — vd `05/11/2026 | HD999 | Bán hàng | 1.000.000`.

## Cách 3 — File form đã xoá số
Làm đủ danh sách xoá ở `viec-e-bao-cao-form.md` rồi mới tải lên. Đây là cách duy nhất AI "thấy file" — chỉ dùng khi cách 1, 2 không đủ (vd form có nhiều ô gộp phức tạp).

## AI đọc kết quả máy rút FORM thế nào
- `dòng N (trên bảng): A:[dòng chữ, 36 ký tự]` = dòng tiêu đề báo cáo (tên công ty, kỳ) — đã che, đừng hỏi nội dung.
- `tầng dòng 6 / tầng dòng 7` = tiêu đề 2 tầng; ô gộp cho biết cột cha–con (vd `D6:E6` = "Số tiền" chia "Phải thu"/"Đã thu").
- `kiểu cột: A: ngày 4, chữ 1` = cột ngày có ô lưu dạng chữ ⇒ cần cột phụ chuyển ngày. `D: số 4, chữ 1, công thức 1` = có số dạng chữ và dòng cộng chen giữa.
- Tiêu đề ra chữ lạ (`Ghi chó`, `C«ng ty`) = phông cũ TCVN3 ⇒ hướng dẫn chuyển mã (`viec-a-excel.md`).
- Tiêu đề không dấu, nằm dòng 5–10, có dòng "Tong cong" = file xuất từ phần mềm kế toán.

# Trợ lý văn phòng cho Claude — hướng dẫn cài (1 trang)

Dùng được với Claude **gói miễn phí** trên trình duyệt (claude.ai) hoặc ứng dụng Claude. Không cần cài Python, không cần Claude Code.
**Dữ liệu của anh/chị không rời máy:** anh/chị chỉ gửi FORM (tên sheet, tiêu đề cột), Claude viết công thức/file mẫu, anh/chị tự dán số thật ở máy.

Bộ cài có 3 file: `LUAT-NEN.txt` · `tro-ly-van-phong.zip` · `tro-ly-van-phong-khong-dau.zip` (dự phòng).

## 1. Bật tính năng (một lần)
1. Vào claude.ai → bấm chữ viết tắt tên anh/chị ở góc dưới bên trái → **Settings** → **Capabilities**.
2. Bật **Code execution and file creation** (bản mới tên là *Create and edit files*). Skill cần tính năng này.
   (Nguồn: support.claude.com/en/articles/12512180, xem 24/11/2026.)

## 2. Dán luật nền — BẮT BUỘC, làm TRƯỚC bước tải skill (một lần)
Đây là lớp bảo vệ chính. Skill chỉ chạy khi Claude tự quyết định dùng nó, mà thử bằng máy cho thấy Claude **hay bỏ qua skill** (xem mục 6). Luật nền thì áp cho **mọi** cuộc chat, không phụ thuộc skill.
1. **Settings → Your Claude** (bản cũ: **Settings → Account**), tìm ô **Instructions** (bản cũ: *Instructions for Claude*, hoặc *What personal preferences should Claude consider in responses?*).
2. Mở `LUAT-NEN.txt` bằng Notepad → Ctrl+A → Ctrl+C → dán vào ô đó → **Save**.
3. **Ô đã có sẵn chỉ dẫn riêng của anh/chị:** giữ nguyên, xuống một dòng trống rồi dán luật nền vào **cuối**. Ô báo quá dài thì cắt theo thứ tự: (1) bớt chỉ dẫn cũ ít dùng → (2) bỏ ví dụ trong ngoặc của luật nền → (3) cuối cùng mới bỏ luật 5 (công thức). **Không bỏ luật 3 và 4** (không tải file thật, không lặp lại số đã dán) — đó là hai luật giữ dữ liệu.
4. Luật nền viết có điều kiện ("khi tôi nhờ việc văn phòng…") ⇒ chat chuyện khác (nấu ăn, học bài) không bị ảnh hưởng.

(Nguồn: support.claude.com/en/articles/10185728 — "Any instructions you add here will be applied to all of your conversations with Claude"; trang 16761823; xem 24/11/2026. Trang không ghi trần độ dài ô này ⇒ luật nền giữ dưới 1.000 ký tự.)
**Tài khoản không tìm thấy ô này:** dán nguyên nội dung `LUAT-NEN.txt` làm **tin nhắn đầu tiên** của mỗi cuộc chat việc công ty, rồi mới nói việc. Bảo vệ kém hơn (quên dán là mất), nhưng còn hơn không có gì.

## 3. Tải skill lên (một lần)
1. Vào **Customize → Skills** (claude.ai/customize/skills).
2. Bấm **+** → **Create skill** → **Upload a skill** → chọn file **`tro-ly-van-phong.zip`** (không giải nén).
3. Báo lỗi *"Invalid characters in skill name or description"* ⇒ tải file dự phòng **`tro-ly-van-phong-khong-dau.zip`** (chỉ khác: mô tả không dấu).
4. Thấy *tro-ly-van-phong* trong danh sách, công tắc bật là xong.

## 4. Mở một cuộc chat việc công ty
1. Bấm chat mới. **Trước khi gửi tin đầu tiên**: bấm **+** trong ô nhập → tắt **Memory** (cài này không đổi được sau tin đầu).
2. Câu đầu **gọi tên skill**:
> Dùng skill tro-ly-van-phong. Tôi cần làm báo cáo công nợ quá hạn theo form công ty. Hãy hỏi tôi FORM cần gửi (tôi không gửi số liệu thật).

Hoặc:
> Dùng skill tro-ly-van-phong. Viết giúp tôi công văn đề nghị đối chiếu công nợ tháng 11, theo mẫu chuẩn.

Câu trả lời không có dòng *"Bước tiếp theo ở máy anh/chị"* ⇒ dấu hiệu skill chưa bật: gõ lại "Dùng skill tro-ly-van-phong".
Muốn lấy FORM nhanh từ file Excel: hỏi *"đưa tôi máy rút FORM"* — Claude đưa đoạn PowerShell chạy sẵn trên Windows.

## 5. Bộ nhớ của Claude (memory) — đọc một lần
- Gói Free **bật bộ nhớ sẵn**: Claude tự lưu chủ đề từ các cuộc chat ("người, nơi chốn trong công việc", "chi tiết dự án") để dùng ở chat sau. Lỡ dán tên khách, số tiền thật ⇒ có thể bị nhớ sang chat khác.
- Chặn: tắt Memory cho từng chat (mục 4 bước 1) — hoặc tắt hẳn: **Settings → Your Claude** → công tắc **Generate memory from chats** → *Pause memory*.
- Đã lỡ: **Settings → Your Claude → Your memory → Manage** → chọn chủ đề → **Delete**.
- **Đừng dùng chat ẩn danh (incognito) cho việc này**: chat ẩn danh không lưu vào bộ nhớ, nhưng **không chạy code, không tạo file** ⇒ skill không làm được file Excel mẫu. Chat ẩn danh vẫn được lưu 30 ngày phía Anthropic.
(Nguồn: support.claude.com/en/articles/11817273, 12260368, 16761823 — xem 24/11/2026.)

## 6. Ba điều cần nhớ
- **Không tải file Excel thật lên chat.** Muốn Claude xem form thì xoá hết số, tên khách, tên công ty, tên sheet trước (Claude sẽ đưa danh sách xoá).
- Công thức Claude đưa dùng dấu `;`. Excel báo lỗi ⇒ thay `;` bằng `,`.
- Gói miễn phí ít lượt: gửi đủ thông tin trong một tin. Mỗi câu trả lời đều có phần *"Bước tiếp theo ở máy anh/chị"* — hết lượt vẫn làm tiếp được.

## 7. Mức bảo vệ thật + chỗ CHƯA THỬ trên tài khoản Free thật (24/11/2026)
Đo bằng máy trên Claude Code, dữ liệu giả (24/11/2026, 11 vòng):
- **Có luật nền + skill** (đường đi của trang này): **4/4 vòng đạt**, cả 4 vòng Claude đều gọi skill. Kể cả kịch bản dán số thật: không nhắc lại số, tên; có nhắc "lần sau".
- **Chỉ có skill, không luật nền**: Claude tự gọi skill 3/6 vòng; 2/6 trượt đúng chỗ nguy hiểm — lặp lại số tiền + tên công ty đã dán, khuyên "tải PDF lên" hợp đồng công ty. ⇒ bước 2 là **bắt buộc**.
- **Không luật nền, câu đầu gọi tên skill**: 1/1 đạt.
Luật nền không phải tường chắn: nó là lời dặn Claude rất hay nghe theo, không phải khoá. **Không tải file thật lên** vẫn là việc của anh/chị.
Bản thử dùng chỗ "lời nhắc hệ thống" của Claude Code để giả ô Instructions; trên claude.ai luật nền nằm ở chỗ khác, mức Claude nghe theo có thể khác.
Chưa biết chắc (chỉ thử trên tài khoản Free thật mới chốt):
- Gói Free có tải skill riêng được không: trang hỗ trợ ghi có; một trang tài liệu nền tảng ghi "Pro, Max, Ultra, Team, and Enterprise".
- Ô Instructions có ở gói Free không, trần bao nhiêu ký tự (trang hỗ trợ không ghi gói, không ghi trần).
- Mô tả có dấu tiếng Việt có bị báo "Invalid characters" không (đã có file dự phòng không dấu).
- Số lượt thật cho một vòng báo cáo theo form (ước 3–5 lượt).

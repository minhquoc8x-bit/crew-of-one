# 🗂️ PHÒNG VĂN PHÒNG — luật phòng (khung 1.3a · BH6 · 24/11/2026)

Phòng mẫu cho **nhân viên văn phòng Việt Nam** (DA-CHOT mục 11). Phòng này **chạy trên Claude.ai bằng skill, không qua Claude Code**:
người dùng chủ yếu dùng Claude gói miễn phí — không có Claude Code, nhưng có tải skill riêng + tạo file bằng code
(support.claude.com/en/articles/12512180, xem 24/11/2026: "Skills are available for users on Free, Pro, Max, Ultra, Team, and Enterprise plans").
Sản phẩm của phòng = skill `skill/tro-ly-van-phong/` đóng thành một zip (`dong_goi.py`) + một trang `HUONG-DAN.md`.
Cài độc lập: người dùng không cần đụng phần Claude Code của khung.

## 1. Cổng dữ liệu
1.1 **AI chỉ thấy FORM** (tên sheet, tiêu đề cột, kiểu dữ liệu, dữ liệu bịa); dữ liệu thật ở lại máy người dùng. — Lý do: DA-CHOT 11 "dữ liệu phải nằm trên máy của họ, không gửi lên AI".
1.2 **Tải file thật lên chat = đã gửi.** Skill không bao giờ xin file thật; chỉ xin file form đã xoá số + tên, hoặc kết quả máy rút FORM. — Lý do: Claude.ai tạo file bằng code = máy chạy code của AI đọc được file tải lên.
1.3 **Mở đầu mọi việc: hỏi FORM, không hỏi dữ liệu.** — Lý do: câu hỏi đầu định ra thứ người dùng gửi; hỏi "gửi file" là mời họ gửi dữ liệu.
1.4 **Người dùng lỡ dán số/tên thật ⇒ không lặp lại số/tên đó** trong câu trả lời và file tạo ra; gọi theo vị trí; nhắc một câu; làm tiếp. — Lý do: lặp lại là nhân bản dữ liệu vào lịch sử chat và file.
1.5 **Tóm tắt tài liệu (việc c) chia hai loại trước khi nhận**: *gửi được* (công khai hoặc đã tự che) / *không gửi* (che ở máy rồi gửi, hoặc AI đưa khung để người tự điền). — Lý do: tóm tắt phải đọc chữ; cấm tuyệt đối thì việc (c) chết.
1.0 **Luật giữ dữ liệu sống ở chỗ LUÔN được nạp, không chỉ trong skill**: `LUAT-NEN.txt` (≤ 1.000 ký tự) người dùng dán vào Settings → Your Claude → Instructions. — Lý do: BH6b đo không luật nền thì AI bỏ skill 3/6 vòng và lặp lại số thật; có luật nền 4/4 đạt. Đổi luật 1.2–1.4 hoặc 2.2–2.3 ⇒ sửa LUAT-NEN.txt cùng lúc.
1.6 **Tên sheet, dòng chữ trên bảng cũng là dữ liệu** (hay là tên khách, tên công ty) ⇒ máy rút FORM che dòng chữ trên bảng, có tuỳ chọn che tên sheet. — Lý do: file mẫu thật của phòng (BH6 chặng 0) đặt tên sheet theo tên khách.

## 2. Đồ chạy ở máy người dùng
2.1 **Không dựa Python** ở máy người dùng. Mặc định: công thức Excel + Power Query; VBA/PowerShell là phương án phụ, **luôn kèm cách làm tay**. — Lý do: nhân viên văn phòng gần như không có Python; máy công ty hay khoá macro và script.
2.2 **Công thức mặc định chạy được trên Excel 2016** (không XLOOKUP, FILTER, UNIQUE, SORT, LET, XMATCH, SEQUENCE, TEXTJOIN, CONCAT, IFS, MAXIFS, MINIFS, SWITCH); người dùng báo có 365/2021 mới dùng. — Lý do: file thật của phòng chỉ dùng IF/SUMIFS/SUMIF/DATE…, không có hàm mới; máy công ty VN còn nhiều Excel 2016.
2.3 **Công thức trong câu trả lời viết dấu `;`**, kèm câu "lỗi thì thay `;` bằng `,`"; công thức ghi vào file bằng code dùng `,`. — Lý do: máy cài vùng Việt Nam dùng `;`; file .xlsx luôn lưu công thức dạng tiếng Anh với `,`, Excel tự đổi khi mở.
2.4 **Máy rút FORM cho người dùng = PowerShell có sẵn** (`rut_form.ps1`, đọc .xlsx bằng giải nén), chạy được cả kiểu dán vào cửa sổ khi máy khoá file .ps1; .xls đời cũ ⇒ Save As .xlsx trước. — Lý do: ExecutionPolicy chặn chạy FILE .ps1, không chặn lệnh gõ/dán tay.
2.5 **WPS, Google Sheets**: chỉ dùng hàm có ở cả ba (bảng `cong-thuc.md`); Power Query/VBA không có ⇒ đưa cách tay. — Lý do: WPS và Google Sheets rất phổ biến ở VN.

## 3. Sáu việc
| Việc | Tệp skill | Đầu ra cho người dùng |
|---|---|---|
| (e) báo cáo theo form công ty/form riêng — **ưu tiên số 1** | `viec-e-bao-cao-form.md` | file mẫu NHAP / BAO_CAO / KIEM_TRA / HUONG_DAN, dán số thật ở máy |
| (a) Excel: gộp, làm sạch, đối chiếu, báo cáo tuần/tháng | `viec-a-excel.md`, `cong-thuc.md` | công thức + các bước Power Query / làm tay |
| (b) email, công văn, biên bản họp | `viec-b-van-ban.md`, `mau-van-ban.md` | văn bản có ô `[...]` điền ở máy |
| (c) tóm tắt tài liệu/PDF dài | `viec-c-tom-tat.md` | tóm tắt (tài liệu gửi được) hoặc khung tự điền |
| (d) slide | `viec-d-slide.md` | dàn ý → .pptx/outline, số liệu điền ở máy |
| (f) lãi từng đơn sàn TMĐT, ROAS hoà vốn (vòng 2 — ý từ ai-business-skills, MIT) | `viec-f-lai-tung-don.md`, `cong-thuc.md` | sheet THAM_SO (phí có tên + ngày kiểm) + sheet DON có công thức lãi từng đơn |
3.1 **(b) công văn: hỏi "mẫu công ty hay mẫu chuẩn"**; mẫu chuẩn theo Nghị định 30/2020/NĐ-CP (còn hiệu lực theo vcci.com.vn, luatminhkhue.vn — kiểm 24/11/2026). — Lý do: doanh nghiệp tư không bắt buộc theo NĐ 30 nhưng hay theo; mẫu công ty thắng mẫu chuẩn.
3.2 **Không bịa** người dự họp, con số, quyết định, hạn không có trong ghi chú người dùng ⇒ ghi `[cần chốt ...]`. — Lý do: văn bản hành chính ký ra là chịu trách nhiệm.

## 4. Gói miễn phí (ít lượt)
4.1 **Gom câu hỏi vào một lượt; mỗi câu trả lời là một kết quả dùng được ngay, kết bằng "Bước tiếp theo ở máy anh/chị:"**. — Lý do: hết lượt giữa chừng thì người dùng vẫn còn đồ dùng được (ước 3–5 lượt cho một vòng việc e).
4.2 **SKILL.md ngắn, tệp phụ chỉ nạp khi cần.** — Lý do: gói Free hạn mức thấp; mỗi lượt nạp SKILL.md tốn token.

## 5. Chữ nghĩa
5.1 AI xưng **"tôi"**, gọi người dùng **"anh/chị"** — từ câu đầu tiên, giữ suốt, ⛔ "em"/"mình"/"bạn" (BH6b: câu đầu N2-f xưng "em" rồi "tôi"; luật có ở cả `LUAT-NEN.txt` mục 6 lẫn skill vì skill không phải lúc nào cũng được gọi); văn bản hành chính theo giọng trang trọng; không thuật ngữ IT không giải thích. — Lý do: văn phòng VN quen giọng này; "bạn/mình" nghe như chat mạng xã hội.

## 6. Đồ nghề của phòng (trong khung)
- `skill/tro-ly-van-phong/` — skill (sản phẩm). ⛔ đặt vào `.claude/skills/` của khung (đó là Claude Code).
- `LUAT-NEN.txt` — luật nền dán vào ô Instructions (SẢN PHẨM, đi cạnh zip, không vào zip: nằm trong skill thì chỉ được đọc khi skill đã bật).
- `dong_goi.py` — đóng zip, kiểm luật frontmatter (name ≤ 64, chữ thường-số-gạch nối; description ≤ 200 ký tự).
- `vi-du/` — FORM GIẢ + dữ liệu GIẢ + `dap-an.json` (máy `tao_vi_du.py`, đồ của người dựng khung, cần Python; .xlsx giả sinh ra `_tam/van-phong-vi-du/`, không để trong khung).
- `KIEM-CHUNG.md` — điều kiện máy chấm được, tự cộng vào phiếu `· Phòng: van-phong`.
- ⛔ FORM thật của bất kỳ file khách nào vào khung (chỉ dùng FORM giả dựng theo kiểu).

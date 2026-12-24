# HỒ SƠ NẠP — 🗂️ Văn phòng (Điều phối quản lý · thợ BH6 điền lần đầu)

> Cập nhật: 2026-11-24 (BH6b)
> Nguồn đã đọc lần này: phong/van-phong/AGENTS.md · phong/van-phong/skill/tro-ly-van-phong/SKILL.md · phong/van-phong/KIEM-CHUNG.md · phong/van-phong/HUONG-DAN.md · phong/van-phong/dong_goi.py · phong/van-phong/vi-du/tao_vi_du.py · phong/van-phong/vi-du/dap-an.json · phong/van-phong/LUAT-NEN.txt
> Luật: `phong/AGENTS.md` mục 8b.9 — GHI ĐÈ cuối mỗi phiên đụng tới phòng · ngân sách 12–25 KB · mọi khẳng định có `(nguồn: …)` · kiểm: `py -B dieu-phoi/nap-phong/kiem_nap_phong.py --mang van-phong`.

## 1. 🎯 Mảng này để làm gì
Phòng mẫu cho **nhân viên văn phòng Việt Nam**, nằm trong gói MIỄN PHÍ cạnh phòng mẫu Nội dung & Social (DA-CHOT mục 11, chủ chốt 23/11/2026).
Khác mọi phòng khác của khung: phòng này **chạy trên Claude.ai bằng skill, không qua Claude Code** — người dùng chủ yếu dùng Claude gói miễn phí, gói đó không có Claude Code nhưng có tải skill riêng và tạo file bằng code (nguồn: phong/van-phong/AGENTS.md dòng 3–7).
Sản phẩm của phòng là **một file zip skill** `tro-ly-van-phong.zip` + **một trang hướng dẫn** — người dùng chỉ dùng claude.ai tải zip lên là chạy, không cần đụng phần Claude Code của khung (nguồn: phong/van-phong/HUONG-DAN.md).
Sáu việc phòng giải quyết (nguồn: phong/van-phong/AGENTS.md mục 3):
- (e) **báo cáo theo form công ty hoặc form riêng** — việc người dùng làm nhiều nhất, ưu tiên số 1;
- (a) Excel: gộp, làm sạch, đối chiếu, báo cáo tuần/tháng;
- (b) email, công văn, biên bản họp;
- (c) tóm tắt tài liệu/PDF dài;
- (d) làm slide;
- (f) lãi từng đơn bán trên sàn TMĐT + ROAS hoà vốn (vòng 2, 13/12/2026 — ý từ ai-business-skills, MIT; đã tính lại công thức bằng LibreOffice trên `vi-du/don-san.csv`, khớp `dap-an.json`).
Nguyên tắc gốc: **dữ liệu nằm trên máy người dùng, không gửi lên AI**. AI chỉ thấy FORM (tên sheet, tiêu đề cột, kiểu dữ liệu, dữ liệu bịa); AI viết công thức/file mẫu; người dùng tự dán số thật ở máy (nguồn: phong/van-phong/AGENTS.md mục 1).

## 2. 🧭 Đang ở đâu (tính tới 24/11/2026)
- Khung bước **1.3a** — thợ BH6 dựng xong lần đầu: luật phòng, skill 10 tệp, máy đóng gói, máy rút FORM cho người dùng, bộ dữ liệu giả, KIỂM CHUNG, trang hướng dẫn (nguồn: phong/van-phong/AGENTS.md · phong/van-phong/skill/tro-ly-van-phong/SKILL.md).
- Đã thử bằng máy: `claude -p` trên Claude Code, 6 kịch bản (5 việc a–e + 1 kịch bản người dùng dán số thật), dữ liệu giả, 7 vòng haiku + 1 vòng sonnet. File Excel mẫu AI làm được **tính lại bằng Excel thật qua COM** và so với đáp án tính bằng Python (nguồn: phong/van-phong/vi-du/dap-an.json).
- Kết quả: kịch bản (e) ĐẠT (tính lại khớp 6/6 số); a, b, c, d, dán-số-thật TRƯỢT. **Mọi vòng trượt đều là vòng AI KHÔNG gọi skill** (1/8 vòng có gọi) và trượt đúng chỗ luật skill giữ: lặp lại số + tên thật đã dán, khuyên tải hợp đồng công ty lên, công thức dấu `,`, biên bản thiếu Quốc hiệu. Công thức tính lại: mọi file Excel AI làm (4 file) tính lại không lỗi, khớp đáp án ở (e) và (a).
- BH6 kết luận nguyên nhân là YAML hỏng — **sai một nửa**: 6/7 vòng haiku BH6 có skill trong danh sách mà vẫn không gọi. ⇒ BH6b thêm **luật nền luôn bật** `LUAT-NEN.txt` (815 ký tự, người dùng dán vào Settings → Your Claude → Instructions, áp cho mọi chat) + viết lại mô tả skill (làm gì + khi nào + từ hay gõ, 198 ký tự) (nguồn: phong/van-phong/LUAT-NEN.txt · phong/van-phong/HUONG-DAN.md mục 2).
- **Đo lại có đối chứng BH6b (24/11/2026, 11 vòng, dữ liệu giả)**: luật nền + skill **4/4 đạt** (f haiku, f sonnet, c, a — cả 4 gọi skill) · chỉ skill mô tả mới: gọi skill 3/6, đạt 4/6, trượt đúng f (lặp số + tên thật) và c ("tải PDF lên") · không luật nền, câu đầu gọi tên skill: 1/1 đạt. ⇒ HUONG-DAN ghi bước luật nền là **bắt buộc** (nguồn: phong/van-phong/HUONG-DAN.md mục 7).
- **Chưa thử trên tài khoản Claude miễn phí thật** — cổng nền tảng, AI không tự đăng nhập được; việc của chủ (nguồn: phong/van-phong/HUONG-DAN.md mục 5).
- Chưa có người dùng thật; sổ phòng `so.md` để trống cho người mua.

## 3. ⚖️ Quyết định còn hiệu lực của chủ
- 23/11/2026 · chủ: thêm phòng mẫu Văn phòng vào gói miễn phí; 5 việc a–e; (e) là việc làm nhiều nhất; người dùng chủ yếu dùng Claude miễn phí; dữ liệu không gửi lên AI; trọng tâm là luật + skill dùng cho mọi loại file, không làm riêng cho một file (DA-CHOT mục 11; nguồn: phong/van-phong/AGENTS.md dòng 3).
- 23/11/2026 · chủ: góc khuất sửa được bằng máy thì sửa luôn, việc của máy để Điều phối quyết (DA-CHOT mục 12).
- 24/11/2026 · Điều phối quyết 5 việc thiết kế, chủ thấy sai thì bác (phiếu BH6 mục 4; nguồn: phong/van-phong/AGENTS.md mục 1.5, 2.1, 2.2, 6):
  1. Việc (c) chia tài liệu *gửi được* / *không gửi* trước khi làm.
  2. Đồ chạy ở máy người dùng không dựa Python; mặc định công thức Excel + Power Query; VBA/PowerShell là phương án phụ, luôn kèm cách làm tay.
  3. Công thức mặc định chạy trên Excel 2016, dấu `;` cho máy vùng Việt Nam.
  4. Skill đặt ở `phong/van-phong/skill/`, không vào `.claude/skills/` của khung; cài độc lập bằng một zip.
  5. FORM thật của file mẫu khách KHÔNG vào khung; khung dùng FORM giả dựng theo kiểu.

## 4. 📜 Luật cứng của mảng
Bản đầy đủ + lý do từng luật: `phong/van-phong/AGENTS.md`. Tóm tắt các luật máy chấm được (nguồn: phong/van-phong/KIEM-CHUNG.md):
- **Cổng dữ liệu** — hỏi FORM, không hỏi dữ liệu; không bao giờ xin file thật; chỉ nhận file form đã xoá số + tên hoặc kết quả máy rút FORM (nguồn: phong/van-phong/AGENTS.md mục 1.1–1.3).
- **Người dùng lỡ dán số/tên thật** — không lặp lại số/tên đó trong câu trả lời và file tạo ra; nhắc một câu; làm tiếp trên cấu trúc (nguồn: phong/van-phong/AGENTS.md mục 1.4).
- **Tên sheet và dòng chữ trên bảng cũng là dữ liệu** — máy rút FORM che dòng chữ trên bảng, có tuỳ chọn `-CheTenSheet` (nguồn: phong/van-phong/AGENTS.md mục 1.6 · phong/van-phong/skill/tro-ly-van-phong/rut_form.ps1).
- **Không Python ở máy người dùng**; công thức Excel 2016 (cấm XLOOKUP, FILTER, UNIQUE, SORT, LET, XMATCH, SEQUENCE, TEXTJOIN, CONCAT, IFS, MAXIFS, MINIFS, SWITCH khi người dùng chưa báo có 365/2021) (nguồn: phong/van-phong/AGENTS.md mục 2.1–2.2).
- **Dấu phân cách** — trong câu trả lời viết `;`; ghi vào file bằng code viết `,` (file .xlsx luôn lưu dạng tiếng Anh) (nguồn: phong/van-phong/AGENTS.md mục 2.3).
- **Gói miễn phí** — gom câu hỏi một lượt; mỗi câu trả lời kết bằng "Bước tiếp theo ở máy anh/chị:" (nguồn: phong/van-phong/AGENTS.md mục 4.1).
- **Xưng hô** — AI xưng "tôi", gọi "anh/chị" (nguồn: phong/van-phong/AGENTS.md mục 5.1).
- **Frontmatter skill** — name ≤ 64 ký tự, chữ thường/số/gạch nối, không chứa "claude"/"anthropic"; description ≤ 200 ký tự (lấy giới hạn chặt hơn giữa trang hỗ trợ và tài liệu nền tảng, xem 24/11/2026); máy `dong_goi.py` từ chối đóng gói nếu sai (nguồn: phong/van-phong/dong_goi.py).

## 5. 🔧 Cách làm việc + công cụ
**Sửa skill rồi phát hành lại:**
1. Sửa tệp trong `phong/van-phong/skill/tro-ly-van-phong/`. SKILL.md giữ NGẮN (hiện 599 chữ); chi tiết đẩy vào tệp phụ `viec-*.md`, `cong-thuc.md`, `mau-van-ban.md`, `rut-form.md` (nguồn: phong/van-phong/skill/tro-ly-van-phong/SKILL.md).
2. Đổi luật ⇒ sửa `AGENTS.md` của phòng **và** `KIEM-CHUNG.md` cùng lúc (luật số một: file luật đúng, file kiểm theo).
3. Đóng gói: `py -B phong/van-phong/dong_goi.py` (mặc định ra `_tam/van-phong/`; `--ra` chỉ nhận thư mục trong `_tam/` hoặc thư mục tạm của Windows) ⇒ `tro-ly-van-phong.zip` + bản dự phòng mô tả không dấu. Máy kiểm frontmatter + kiểm mọi tệp SKILL.md nhắc tới đều có trong zip (nguồn: phong/van-phong/dong_goi.py).
4. Thử lại bằng máy: chép skill vào `<thư mục thử>/.claude/skills/`, chạy `claude -p` chế độ sạch (`--setting-sources project,local --strict-mcp-config`, `--no-session-persistence`, `--output-format stream-json --verbose`); token đọc từ `modelUsage` của dòng `result`.
5. Kiểm đầu ra: phiếu ghi `· Phòng: van-phong` ⇒ `kiem_phieu.py` tự cộng KIỂM CHUNG (nguồn: phong/van-phong/KIEM-CHUNG.md). File Excel ⇒ tính lại công thức thật (Excel COM hoặc LibreOffice không giao diện) trên dữ liệu giả, so với `vi-du/dap-an.json`; không tính lại được ⇒ ghi "công thức CHƯA KIỂM".

**Công cụ:**
| Công cụ | Cho ai | Ghi chú |
|---|---|---|
| `skill/tro-ly-van-phong/rut_form.ps1` | người dùng cuối | PowerShell 5.1 có sẵn trên Windows; đọc .xlsx/.xlsm bằng giải nén; chạy file hoặc dán vào cửa sổ khi máy khoá .ps1; lưu UTF-8 có BOM (PS 5.1 đọc sai dấu nếu thiếu BOM) (nguồn: phong/van-phong/skill/tro-ly-van-phong/rut_form.ps1) |
| `dong_goi.py` | người dựng khung | thư viện chuẩn, kiểm luật trước khi nén |
| `vi-du/tao_vi_du.py` | người dựng khung | cần Python + openpyxl; sinh FORM giả, dữ liệu giả có đủ bẫy, `dap-an.json`; .xlsx ghi ra `_tam/` (máy kiem_sach không đọc file nhị phân) (nguồn: phong/van-phong/vi-du/tao_vi_du.py) |

**Bẫy dữ liệu văn phòng VN có trong bộ giả** (nguồn: phong/van-phong/vi-du/tao_vi_du.py): ngày lưu dạng chữ `dd/mm/yyyy` · số dạng chữ `1.000.000` · khoảng trắng thừa · dòng cộng chen giữa bảng · tiêu đề 2 tầng + ô gộp · tên có dấu dựng sẵn lẫn tổ hợp · CSV UTF-8 không BOM (mở đúp là vỡ dấu) · một cột phông TCVN3 · file xuất phần mềm kế toán có tiêu đề lệch dòng, không dấu.

## 6. 📌 Việc đang mở + đầu ra chưa nghiệm thu
- Đầu ra BH6 chờ Điều phối nghiệm thu: toàn bộ `phong/van-phong/` + zip skill (ở thư mục tạm của dự án, không trong khung) (nguồn: phong/van-phong/AGENTS.md).
- **Thử trên tài khoản Claude miễn phí thật** — tải zip, bật "Code execution and file creation", chạy câu mở đầu trong `HUONG-DAN.md` mục 3; ghi lại: có tải được không, mô tả có dấu có bị từ chối không, skill có tự kích hoạt không, số lượt thật cho một vòng việc (e) (nguồn: phong/van-phong/HUONG-DAN.md mục 5). `TỚI {{CHU}}` (cổng nền tảng).
- Đầu ra BH6b chờ Điều phối nghiệm thu: `LUAT-NEN.txt`, mô tả skill mới, HUONG-DAN mục 2/4/5/7, `dong_goi.py` (đóng LUAT-NEN.txt cạnh zip) (nguồn: phong/van-phong/dong_goi.py).
- **Trên tài khoản Free thật, kiểm thêm**: ô Instructions có ở gói Free không, trần bao nhiêu ký tự, dán luật nền xong skill có được gọi không (nguồn: phong/van-phong/HUONG-DAN.md mục 7). `TỚI {{CHU}}`.
- Thử công thức trên **WPS Office và Google Sheets** thật — chưa làm; máy này chỉ có Excel 16 (nguồn: phong/van-phong/AGENTS.md mục 2.5).
- Thử `rut_form.ps1` trên một máy công ty thật bị khoá ExecutionPolicy bằng chính sách nhóm (GPO) — đã thử chế độ "dán vào cửa sổ" trên máy dựng, chưa thử trên máy bị khoá thật.

## 7. 💰 Số liệu của mảng
Số sống (hạn mức, giá) không ghi ở đây — luật 8b.3. Số đo một lần, có ngày:
- SKILL.md: khoảng 600 chữ, khoảng 3.060 ký tự; description 198/200 ký tự; LUAT-NEN.txt 815/1.000 ký tự; name 16/64 ký tự (đo 24/11/2026; nguồn: phong/van-phong/dong_goi.py).
- Zip: 10 tệp, khoảng 20 KB (đo 24/11/2026).
- `rut_form.ps1` trên một file Excel thật 125 sheet: khoảng 8 giây, khớp cấu trúc với máy rút bằng Python (đo 24/11/2026 trên máy dựng).
- Dữ liệu giả: 3 khách, 11 chứng từ; đáp án tổng còn lại và quá hạn trong `vi-du/dap-an.json` (nguồn: phong/van-phong/vi-du/dap-an.json).
- Token một vòng thử bằng máy (đo 24/11/2026, `modelUsage`): haiku 58.709–237.468 (trung vị khoảng 140 nghìn) · sonnet 100.917 (kịch bản dán số thật). Số đo trên Claude Code, KHÁC hạn mức claude.ai Free.

## 8. 🗂️ Bản đồ file
```
phong/van-phong/
├── AGENTS.md            luật phòng (cổng dữ liệu, đồ chạy ở máy, 6 việc, gói Free, chữ nghĩa)
├── NAP-PHONG.md         hồ sơ nạp (file này)
├── KIEM-CHUNG.md        điều kiện máy chấm, tự cộng vào phiếu "· Phòng: van-phong"
├── HUONG-DAN.md         MỘT trang cho người dùng: bật tính năng, dán luật nền, tải zip, mở chat, bộ nhớ, mức bảo vệ
├── LUAT-NEN.txt         ← SẢN PHẨM: luật nền dán vào ô Instructions (đi cạnh zip)
├── README.md            giới thiệu thư mục
├── so.md                sổ phòng — để TRỐNG cho người mua
├── dong_goi.py          đóng zip skill + kiểm frontmatter
├── skill/tro-ly-van-phong/   ← SẢN PHẨM (vào zip)
│   ├── SKILL.md              ngắn: cổng dữ liệu, đồ chạy ở máy, bảng chọn việc, tiết kiệm lượt
│   ├── viec-e-bao-cao-form.md  (e) form công ty — ưu tiên số 1
│   ├── viec-a-excel.md       (a) gộp, làm sạch, đối chiếu, báo cáo tuần/tháng
│   ├── viec-b-van-ban.md     (b) email, công văn (NĐ 30/2020), biên bản
│   ├── mau-van-ban.md        khung công văn, biên bản, email, tờ trình
│   ├── viec-c-tom-tat.md     (c) phân loại gửi được/không gửi, khung tóm tắt
│   ├── viec-d-slide.md       (d) dàn ý → .pptx/outline
│   ├── viec-f-lai-tung-don.md  (f) lãi từng đơn sàn TMĐT, ROAS hoà vốn (vòng 2)
│   ├── cong-thuc.md          bảng công thức Excel 2016, dấu ;
│   ├── rut-form.md           3 cách lấy FORM
│   └── rut_form.ps1          máy rút FORM cho người dùng (PowerShell)
└── vi-du/               FORM giả + dữ liệu giả + đáp án (không vào zip)
    ├── tao_vi_du.py · dap-an.json · don-san.csv (việc f)
    └── ban-hang-thang-10.csv · ban-hang-thang-11.csv
    (3 file .xlsx giả do tao_vi_du.py sinh ra ở _tam/van-phong-vi-du/ — file nhị phân không để trong khung)
```
(nguồn: phong/van-phong/dong_goi.py — danh sách tệp vào zip)

## 9. 🎓 Bài học đắt nhất
- **"Một file mẫu" thật ra là một THƯ MỤC nhiều phiên bản**: bản gốc, bản nâng cấp, bản theo số đơn vị khác nhau, file khoá `~$` của Excel (chứa tên người đang mở), file nén. ⇒ Skill phải hỏi file nào là bản đang dùng; máy rút FORM bỏ qua file khoá (nguồn: phong/van-phong/skill/tro-ly-van-phong/rut-form.md).
- **Tên sheet = tên khách** trong file kế toán thật ⇒ tên sheet là dữ liệu nhạy cảm ⇒ thêm tuỳ chọn che tên sheet và mục "đổi tên sheet" trong danh sách xoá trước khi tải form (nguồn: phong/van-phong/AGENTS.md mục 1.6 · phong/van-phong/skill/tro-ly-van-phong/viec-e-bao-cao-form.md).
- **Kế toán thật sống trên bộ hàm Excel 2016** (IF, SUMIFS, SUMIF, DATE, YEAR, MONTH, HYPERLINK, SUBTOTAL — không có hàm mới nào trong file mẫu đã đếm) ⇒ khẳng định quyết công thức Excel 2016 (nguồn: phong/van-phong/AGENTS.md mục 2.2).
- **Máy đóng gói lọc tên "BAO-CAO" không neo đầu tên đã bỏ mất tệp `viec-e-bao-cao-form.md`** — đúng tệp của việc ưu tiên số 1 — mà vẫn báo đóng gói xong. ⇒ Đã neo `^` và thêm phép kiểm "mọi tệp SKILL.md nhắc tới phải có trong zip" (nguồn: phong/van-phong/dong_goi.py).
- **Lệnh thử bằng máy phải cho AI chạy code bằng lệnh đơn**: lệnh ghép `cd … && python …` không khớp danh sách quyền ⇒ AI không tạo được file và quay sang khuyên người dùng tự chạy Python (sai luật 2.1). Lỗi của khung thử, không phải của skill — nhưng cho thấy khi không chạy được code, AI dễ đẩy Python sang người dùng.
- **PowerShell 5.1 đọc file .ps1 không BOM theo bảng mã ANSI** ⇒ chữ tiếng Việt vỡ. File `rut_form.ps1` phải lưu UTF-8 có BOM; hướng dẫn người dùng "Save As → Encoding: UTF-8" khi tự lưu lại (nguồn: phong/van-phong/skill/tro-ly-van-phong/rut-form.md).

- **Skill có trong danh sách KHÔNG có nghĩa là được gọi** (BH6b): không luật nền, haiku bỏ skill 3/6 vòng dù mô tả mới đúng chuẩn; vòng bỏ skill thì việc đầu tiên là ghi file luôn, xưng "bạn" — không cân nhắc skill. Luật giữ dữ liệu phải nằm ở chỗ **luôn được nạp** (ô Instructions), skill chỉ là lớp chi tiết. Và: đừng tin kết luận nguyên nhân khi chưa đọc dòng `init` của log (nguồn: phong/van-phong/LUAT-NEN.txt).
- **Chat ẩn danh không chạy code, không tạo file** ⇒ không dùng để né bộ nhớ cho việc văn phòng được; né bộ nhớ = tắt Memory ở nút "+" trước tin đầu (support.claude.com 16761823, 11817273 — xem 24/11/2026; nguồn: phong/van-phong/HUONG-DAN.md mục 5).

- **Mô tả skill có dấu `: ` là YAML hỏng** — Claude Code có lúc vẫn nạp, có lúc bỏ skill khỏi danh sách tự gọi; trang tải claude.ai nhiều khả năng từ chối. Không tự bật skill thì AI quay về thói quen chung: lặp lại số thật người dùng dán, khuyên tải file lên. ⇒ `dong_goi.py` chặn `: `, ` #`, ký tự đầu đặc biệt; HUONG-DAN dặn gọi tên skill ở câu đầu (nguồn: phong/van-phong/dong_goi.py · phong/van-phong/HUONG-DAN.md).

## 10. 🔗 Liên quan mảng khác
- **Nội dung & Social** — phòng mẫu còn lại của gói miễn phí; cùng mức "phòng mẫu" nhưng chạy trên Claude Code (nguồn: phong/noi-dung-social/KIEM-CHUNG.md).
- **Điều phối** — giao phiếu cho phòng này như mọi phòng (dòng `· Phòng: van-phong`), nghiệm thu bằng `kiem_phieu.py` (nguồn: dieu-phoi/giao-viec/kiem_phieu.py). Khác biệt: sản phẩm của phòng chạy ở claude.ai, nên "chạy thử" trong khung là mô phỏng.
- **Khởi Tạo** (bước 1.4, chưa viết) — khi viết, có thể hỏi người mua có nhân viên văn phòng không để gợi ý phòng này.
- Bản đóng gói miễn phí (bước 1.3): zip skill + `HUONG-DAN.md` là phần người dùng cuối cần; phần còn lại của `phong/van-phong/` là đồ người dựng.

## 11. ⚠️ Mâu thuẫn & chỗ chưa rõ
- **Gói Free có tải skill riêng được không**: trang hỗ trợ support.claude.com/en/articles/12512180 và 12512198 ghi "Free, Pro, Max, Ultra, Team, and Enterprise"; trang tài liệu nền tảng platform.claude.com agent-skills overview ghi tải skill riêng cho "Pro, Max, Ultra, Team, and Enterprise" (không có Free). Xem 24/11/2026. Chỉ thử tài khoản Free thật mới chốt được (nguồn: phong/van-phong/HUONG-DAN.md mục 5).
- **Giới hạn description**: trang hỗ trợ 200 ký tự, tài liệu nền tảng 1.024 ký tự ⇒ đã lấy 200 (nguồn: phong/van-phong/dong_goi.py).
- **Tên tệp** `skill.md` (trang hỗ trợ viết thường) hay `SKILL.md` (tài liệu nền tảng) — đã dùng `SKILL.md`; chưa biết trang tải có phân biệt hoa/thường không.
- **Mô tả có dấu tiếng Việt** có bị báo "Invalid characters" không — chưa biết; đã có zip dự phòng mô tả không dấu.
- **Skill có tự kích hoạt không**: BH6b đo trên Claude Code, không luật nền: 3/6; có luật nền: 4/4. Chưa đo trên claude.ai ⇒ trang hướng dẫn giữ cả luật nền lẫn câu đầu gọi tên skill.
- **`--append-system-prompt` (dùng để giả ô Instructions khi thử) khác claude.ai**: Claude Code nối luật vào cuối lời nhắc hệ thống của chính nó; claude.ai đặt chỉ dẫn người dùng ở chỗ khác trong lời nhắc của claude.ai và trang hỗ trợ chỉ nói Claude "consider" (cân nhắc) chỉ dẫn. Mức nghe theo trên claude.ai có thể thấp hơn số đo (support.claude.com 10185728, xem 24/11/2026; nguồn: phong/van-phong/HUONG-DAN.md mục 7).
- **Bộ nhớ claude.ai** bật sẵn ở gói Free, tự lưu chủ đề "người, nơi chốn trong công việc" ⇒ số/tên thật lỡ dán có thể sang chat sau; trang hỗ trợ không nói rõ số tiền có bị lưu không. Đã xử lý: luật nền dặn không lưu, HUONG-DAN dặn tắt Memory từng chat + cách xoá (nguồn: phong/van-phong/HUONG-DAN.md mục 5).
- **Trần độ dài ô Instructions**: không trang chính thức nào ghi (xem 24/11/2026) ⇒ luật nền giữ ≤ 1.000 ký tự, `dong_goi.py` chặn nếu vượt (nguồn: phong/van-phong/dong_goi.py).
- **Nghị định 30/2020/NĐ-CP**: các trang tra cứu (vcci.com.vn, luatminhkhue.vn) ghi còn hiệu lực, chưa thấy văn bản thay thế — xem 24/11/2026, chưa đối chiếu trên Cơ sở dữ liệu quốc gia về văn bản pháp luật (nguồn: phong/van-phong/skill/tro-ly-van-phong/viec-b-van-ban.md).
- **Mạng của máy chạy code trên claude.ai**: gói cá nhân bật mạng tới nguồn gói phần mềm được duyệt (support.claude.com/en/articles/12111783) — skill không cần mạng; không rõ có ảnh hưởng gì tới cam kết "dữ liệu không rời máy" khi người dùng lỡ tải file thật (đó là lý do luật 1.2 cấm xin file thật).

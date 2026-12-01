# Một Người Một Đội — Crew of One · Bản Miễn phí

**Một Người Một Đội là tập hợp các AI Agent trong Claude Code làm việc và kiểm tra chéo lẫn nhau, để một người vận hành như cả một đội.** AI Agent điều phối giao việc, AI Agent chuyên môn làm, AI Agent kiểm định chấm bằng máy.

AI báo xong chưa chắc đã xong. Ngày 04/09/2026, một tác vụ tự động trong đội AI của người làm bộ báo "thành công" sau 84 giây, mà không tệp nào đổi. Vì vậy trong bộ này, việc giao qua AI Agent điều phối không tới tay bạn chỉ vì AI tự báo "xong": AI Agent kiểm định chấm tệp thật theo điều kiện ghi trong brief, và một guardrail (hàng rào an toàn) viết bằng code cấm nó đọc báo cáo tự khai của AI Agent làm bài.

Ví dụ với Bản Miễn phí: **Gõ một câu, có bài Facebook đúng giọng shop bạn, đã qua kiểm.**

<details>
<summary><b>In English</b></summary>

Crew of One is a set of AI agents in Claude Code that do the work and cross-check each other, so one person can run like a whole team. An orchestrator agent hands out the work, specialist agents do it, and a QA agent checks it with code.

An AI saying "done" doesn't mean it's done. On 4 September 2026, one of the maker's automated tasks reported success after 84 seconds and had changed no files. So here, work handed out by the orchestrator never reaches you just because an agent said it finished. The QA agent checks the real files against the conditions written in the brief, and a guardrail written in code blocks it from reading the specialist agent's own report.

This free edition has that core team plus two departments you can use right away. Content & Social: type one sentence, get a Facebook post in your shop's voice, checked by code for brand name, form of address, banned words, words banned in your industry's advertising and leftover template text; what code can't judge is flagged for you to read. Office: reports, Excel, official letters, running on claude.ai. The Full Edition adds Web, Video read in your own voice (needs an NVIDIA graphics card), YouTube, SEO/GEO, Sales funnel and Customer care: https://sapso.vn/mot-nguoi-mot-doi/

Needs Claude Code on Claude Pro (USD 20/month) and Python; not for Codex, not tested on Mac or Linux. **Rules and departments are written in Vietnamese**, for Vietnamese small businesses. MIT-licensed.

</details>

Một bộ tệp cài vào Claude Code trên máy Windows. Bạn điền hồ sơ doanh nghiệp một lần, sau đó giao việc bằng một câu rồi đọc kết quả.

Bản Miễn phí gồm đội lõi (AI Agent điều phối, AI Agent chuyên môn, AI Agent kiểm định, guardrail) và hai phòng dùng ngay: Nội dung & Social, Văn phòng. Bản Trọn bộ thêm sáu phòng: Web, Video đọc bằng giọng của chính bạn (cần card đồ hoạ NVIDIA), YouTube, SEO/GEO, Phễu khách hàng, Chăm sóc khách hàng.

Chưa dùng Claude Code bao giờ? Phòng Văn phòng trong gói chạy thẳng trên claude.ai: tải một skill lên là có trợ lý làm báo cáo, Excel, công văn.

**0đ, giấy phép MIT:** dùng, sửa, chia sẻ, kể cả cho việc kinh doanh. Phần chính cần Claude Code (tài khoản Claude Pro, 20 USD/tháng) và Python; mục "Bốn bước tới bài đầu tiên" ghi từng dòng lệnh để dán. Bộ dựng trên tính năng riêng của Claude Code nên không chạy trên Codex; Mac, Linux chưa thử. Người làm bộ: Châu Minh Quốc (Sạp Số).

Một việc thật, từ câu bạn gõ tới lúc bài về tay:

> `/giao-viec viết một bài Facebook kể chuyện lô kem chống nắng bị móp nắp tháng 3/2025`

1. AI Agent điều phối viết brief. Máy kiểm brief trước khi giao: 32 điều kiện.
2. AI Agent chuyên môn viết bài theo hồ sơ shop: tên, xưng hô, chữ cấm, chuyện thật.
3. AI Agent kiểm định chấm: 38 đạt · 0 trượt · 3 chỗ để bạn đọc.
4. Bạn đọc 3 chỗ đó rồi đăng. Máy không đăng thay bạn.

<sub>Lượt chạy thật ngày 30/11/2026 trên shop mẫu Hạt Mơ Skincare (hư cấu). Máy chấm này giống hệt ở hai bản.</sub>

## Claude viết hay một lần. Lần thứ hai lại phải mò.

Hôm qua Claude viết được một bài ưng ý. Hôm nay prompt cũ dán vào thì bài khác hẳn. Bạn sửa nửa trang chữ dặn dò, bài vẫn lúc được lúc không. Claude báo "xong rồi", mở ra thì thiếu.

Bản Miễn phí giữ cho mỗi lần giao việc chạy như nhau. Hồ sơ doanh nghiệp nằm cố định trong một tệp, brief nào cũng có điều kiện chấm, và một AI Agent kiểm định đọc bài trước bạn.

## Gõ một câu, nhận về thế này

Shop mẫu dựng ra để thử: Hạt Mơ Skincare, bán mỹ phẩm chăm da online, chưa có thật. Chữ trong ảnh chép nguyên từ lượt chạy.

![Câu giao việc, bài Facebook AI Agent chuyên môn viết cho shop mẫu Hạt Mơ Skincare, và kết luận máy chấm: đạt 38, trượt 0, cần mắt 3](docs/anh/1-mot-cau-giao-viec.png)
<sub>Câu giao: viết một bài Facebook kể chuyện lô kem chống nắng bị móp nắp tháng 3/2025. Bài không đăng, dòng cuối là ghi chú của chính bài.</sub>

Bài thử cố ý viết sai trên cùng hồ sơ, để xem máy chấm phản ứng:

![Bài cố ý viết sai: đặc trị, quý khách, cam kết hết mụn. Máy chấm kết luận KHÔNG ĐẠT, 7 trượt](docs/anh/3-bat-loi.png)
<sub>Máy chấm: KHÔNG ĐẠT · 7 trượt. Bắt "đặc trị" (chữ cấm theo luật quảng cáo mỹ phẩm), "quý khách" (sai xưng hô), "cam kết hết mụn" (chữ shop tự cấm), bài thiếu chuyện thật và thiếu dòng ghi cần duyệt pháp lý.</sub>

## Bạn được gì

### Chất lượng · Bài sai xưng hô, dính chữ cấm thì không tới tay bạn

Máy chấm từng điều kiện: tên thương hiệu, cặp xưng hô, chữ cấm chung, chữ bạn tự cấm, chữ cấm theo luật quảng cáo của ngành, chữ mẫu còn sót. Hồ sơ ghi shop chưa có khách mà bài viết "khách quen" là máy bắt. Chỗ máy không chấm được thì đánh dấu để bạn đọc.

![Bảng chấm bài đạt của shop mẫu Hạt Mơ Skincare, rút gọn: các điều kiện đều ĐẠT, 2 dòng CẦN MẮT](docs/anh/2-bang-kiem-dinh.png)
<sub>Bảng chấm thật của bài ở ảnh đầu, rút gọn còn các dòng tiêu biểu.</sub>

### Thời gian & token · Bớt 28% token vì không phải giao lại

Hồ sơ điền một lần, AI Agent điều phối tự chép vào brief. Việc rõ từ đầu nên thường xong ngay lượt đầu: một bài Facebook tốn ít hơn 28% token so với khi phải giao làm lại (đo một lần, model Sonnet). So với một câu chat thì vẫn tốn hơn, vì AI đọc luật trước khi viết. Bộ tắt sẵn những thứ Claude Code nạp mà nó không dùng tới, nên phần nạp sẵn mỗi lần chạy giảm 53% (trung vị 3 lần đo, model Haiku).

### Kỹ năng · Xem tận nơi một đội AI chạy ra sao

Brief thiếu điều kiện chấm thì máy không cho giao. AI Agent kiểm định chỉ nhận brief và bài làm, không đọc lời tự khen của AI Agent làm bài; lệnh cấm này là guardrail viết bằng code, không phải một câu dặn AI có thể quên. Mọi thứ là tệp chữ thường: mở ra đọc được, sửa được, chép sang việc khác được.

![Đường đi của một việc: bạn, AI Agent điều phối viết brief, AI Agent chuyên môn, AI Agent kiểm định, rồi mới tới bạn](docs/anh/4-duong-di-mot-viec.png)
<sub>Cùng việc bài Facebook ở trên. Điều kiện chấm trong ảnh chép từ bảng chấm thật của lượt chạy.</sub>

### Theo kịp AI · Học ba thứ Claude Code đang đẩy, trên việc thật

Agent con, skill, guardrail tự động: bạn thấy ba thứ đó ghép thành một đội trên chính việc của mình. Claude đổi gì thì sửa tệp chữ.

## Phần lõi, và hai phòng dùng ngay

| Phần | Làm gì |
|---|---|
| Đội lõi | AI Agent điều phối, AI Agent chuyên môn, AI Agent kiểm định, máy chấm, guardrail |
| Bộ nhớ phòng ban | Mỗi phòng một tệp tóm tắt, có máy kiểm |
| Máy quét khoá API lọt | Chạy trước khi bạn đẩy gì lên mạng |
| Phòng Nội dung & Social | Một câu ra một bài Facebook đúng giọng của bạn |
| Phòng Văn phòng | Báo cáo theo form, Excel, công văn, tóm tắt tài liệu, chạy trên claude.ai |

Phòng Văn phòng: bạn gửi form báo cáo, tiêu đề cột bảng Excel, mẫu công văn (không gửi số thật); Claude viết công thức, file mẫu, câu chữ, rồi bạn dán số thật trên máy mình. Cách cài lên claude.ai ở `phong/van-phong/HUONG-DAN.md`.

## Bốn bước tới bài đầu tiên

1. **Cài Claude Code và Python.**
   - Claude Code: mở PowerShell, dán `irm https://claude.ai/install.ps1 | iex`. Lần đầu mở, nó bật trình duyệt cho bạn đăng nhập tài khoản Claude.
   - Python 3.10 trở lên từ [python.org](https://www.python.org/downloads/), giữ dấu tick "py launcher". Hoặc trong PowerShell: `winget install -e --id Python.Python.3.12`. Mở cmd gõ `py --version`, ra số phiên bản là được. Python từ Microsoft Store không có lệnh `py`, mà không có `py` thì bộ không chạy (guardrail cố ý khoá lại).
2. **Tải zip, giải nén, bấm đúp `MO.bat`.**
   - Nút xanh **Code → Download ZIP** trên trang này. Trước khi giải nén: chuột phải tệp zip → Properties → tick **Unblock** → OK. Giải nén vào đâu cũng được, đường dẫn có dấu cách hay chữ có dấu vẫn chạy.
   - `MO.bat` nằm trong thư mục `crew-of-one-main` ("Extract All" có thể lồng thêm một thư mục cùng tên, mở vào tới chỗ thấy `MO.bat`). Windows cảnh báo vì tệp tải từ mạng chưa có chữ ký số: bấm **More info → Run anyway**. Claude Code hỏi có tin (*trust*) thư mục này không: chọn **Yes**, không thì máy chấm không chạy.
3. **Điền hồ sơ doanh nghiệp.** Mở `HO-SO-DOANH-NGHIEP.md` bằng Notepad, thay từng chỗ `{{…}}` bằng thông tin thật. Có sẵn hồ sơ tiệm bánh mẫu đã điền ở `vi-du-ho-so/ho-so-tiem-banh.md` để chép theo. Hồ sơ còn ô trống thì không giao việc được.
4. **Gõ `/giao-viec viết một bài Facebook giới thiệu shop`** trong cửa sổ Claude Code ở bước 2. AI Agent điều phối báo bài nằm ở đâu, dạng `dieu-phoi/giao-viec/<mã việc>/ra/bai-fb-1.md`, kèm kết quả chấm và chỗ bạn nên đọc lại.

Hôm sau mở lại `MO.bat` rồi gõ `/mo-phien`: AI Agent điều phối rà việc đang có và nhắc việc kế tiếp.

## Khi bạn muốn có video, giọng đọc, cả một kênh

Bản Miễn phí lo bài Facebook và giấy tờ văn phòng. Bản Trọn bộ thêm phòng Video (tả bằng lời, nhận video dọc đọc bằng giọng của bạn), phòng YouTube (kế hoạch kênh, video dài, Shorts, thumbnail), SEO/GEO, Web, Phễu khách hàng, Chăm sóc khách hàng, cùng Onboarding Agent chỉnh cả bộ theo ngành của bạn.

Kênh YouTube của người làm bộ do chính đội AI ấy làm, trước khi đóng gói thành bản này. **899.000đ, trả một lần.** Xem Bản Trọn bộ, nghe giọng đọc mẫu: https://sapso.vn/mot-nguoi-mot-doi/

## Hỏi đáp

**Miễn phí thật à, sau này có thu gì không?**
Thật. Giấy phép MIT, không cần tài khoản, không thu thêm.

**Claude Free dùng được không?**
Phần chính cần Claude Code, tức gói Pro trở lên. Riêng phòng Văn phòng chạy bằng skill trên claude.ai, Claude cho dùng skill ở cả gói Free; người làm bộ chưa thử trên một tài khoản Free thật (mới thử bằng model rẻ nhất, Haiku).

**AI có tự đăng bài không?**
Không. Bài nằm trong thư mục, bạn đọc rồi đăng tay.

**Vậy là tốn token hơn hay ít hơn?**
So với một câu chat thì tốn hơn, vì AI đọc luật trước khi làm; hạn mức Pro sẽ tụt nhanh hơn bạn quen. So với tự giao một việc rồi phải làm lại thì ít hơn 28% (một bài Facebook, model Sonnet, đo một lần). Phần nạp sẵn giảm 53% là trung vị 3 lần đo trên model Haiku. Một gói Pro viết được bao nhiêu bài thì chưa đo. Trong Claude Code, gõ `/usage` để xem hạn mức còn lại, `/context` để xem cái gì đang chiếm chỗ.

**Hồ sơ doanh nghiệp có bị gửi đi đâu không?**
Hồ sơ và bài nằm trên máy bạn. Khi làm việc, Claude đọc chúng như đọc mọi thứ bạn đưa Claude. Bộ bật sẵn cài đặt của Claude Code chặn AI đọc tệp ngoài thư mục bộ; muốn AI đọc tệp nào thì chép vào thư mục bộ.

**Máy quét khoá API trong bộ là gì?**
Khoá API là mật mã để dùng dịch vụ trả tiền theo lượt. Máy quét tìm khoá lỡ nằm trong tệp, trước khi bạn chia sẻ thư mục hay đưa lên GitHub.

**Dùng trên Mac được không?**
Người làm bộ mới thử trên Windows; Mac chưa thử. Bộ dựng trên tính năng riêng của Claude Code, nên không chạy trên Codex.

**Dùng xong có chắc bán được nhiều hơn?**
Không ai hứa được. Có ra tiền hay không là do cách bạn dùng.

**Ai làm ra bộ này?**
Người làm bộ: Châu Minh Quốc (Sạp Số), ở TP.HCM. Số Zalo ghi ở trang Bản Trọn bộ: https://sapso.vn/mot-nguoi-mot-doi/

## Giấy phép

Bản Miễn phí Một Người Một Đội (Crew of One) theo giấy phép **MIT** (xem `LICENSE`): dùng, sửa, chia sẻ đều được, kể cả cho việc kinh doanh, miễn giữ dòng bản quyền và giấy phép. Bản Trọn bộ có giấy phép riêng.

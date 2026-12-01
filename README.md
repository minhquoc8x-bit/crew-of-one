# Một Người Một Đội — Crew of One

**Gõ một câu, có bài Facebook đúng giọng tiệm bạn. Trước khi tới tay bạn, bài đã qua một đoạn code chấm từng lỗi.**

Hôm qua Claude viết được một bài ưng ý, hôm nay dán prompt cũ vào thì ra bài khác hẳn. Bản Miễn phí là bộ tệp cài vào Claude Code để chuyện đó bớt đi: một AI viết theo hồ sơ tiệm bạn điền sẵn, một AI khác chạy code chấm bài, chỗ code không chấm được thì đánh dấu cho bạn đọc.

**0đ, giấy phép MIT.** Cần máy Windows, tài khoản Claude Pro (20 USD/tháng) có Claude Code, và Python. Bộ dựng trên tính năng riêng của Claude Code nên không chạy trên Codex; Mac, Linux chưa thử. Cài xong thì giao việc bằng lệnh `/giao-viec`, sáu bước cài ở mục "Bắt đầu". Người làm bộ: Châu Minh Quốc (Sạp Số).

<details>
<summary><b>In English</b></summary>

Crew of One (free edition) is a set of files for Claude Code. You type one sentence and get a Facebook post in your business's voice. Before you see it, a second agent runs code that checks it for the wrong form of address, banned words, a price you didn't want posted and leftover template text, and flags what code can't judge. Your business profile is filled in once, every job comes with checks the code can run, and a hook blocks the checker from reading the writer's own claims.

Windows only, needs Claude Code on Claude Pro and Python; not for Codex, not tested on Mac or Linux. **Rules and departments are written in Vietnamese**, for Vietnamese small businesses. MIT-licensed. Full Edition: https://sapso.vn/mot-nguoi-mot-doi/

</details>

![Bài thử cố ý viết sai: lộ giá, chữ cấm, sót chữ mẫu. Máy chấm kết luận KHÔNG ĐẠT](docs/anh/3-bat-loi.png)
<sub>Bài cố ý viết sai trên một hồ sơ mẫu (tiệm sửa xe không có thật): ghi giá khi tiệm không đăng giá, "rẻ nhất", "số 1", để sót chữ mẫu chỗ tên tiệm. Code chấm đánh trượt 7 điều kiện, bài không tới tay chủ.</sub>

## Vì sao không chat thẳng với Claude

Chat thẳng thì bạn là người soát bài. Bạn thêm nửa trang dặn dò mà bài vẫn lúc được lúc không. Claude báo "xong rồi", mở ra thì thiếu tên tiệm, lại còn ghi cái giá bạn chưa muốn đăng. Bạn sửa "quý khách" thành "anh chị", xoá câu "rẻ nhất khu này", bảo viết lại.

Ở đây, lần nào Claude cũng đọc cùng một hồ sơ và bị chấm theo cùng một bộ điều kiện. Hồ sơ là một tệp bạn điền một lần: tên tiệm, cách xưng hô, chữ không được dùng, chuyện thật của tiệm. Bạn gõ `/giao-viec viết bài Facebook về chuyện tiệm báo giá trước khi làm`. Khi xong, AI Agent điều phối (AI nhận việc và chia việc) báo bài nằm ở đâu, code chấm ra sao, câu nào bạn nên đọc lại.

Một đoạn trong bài thật đội viết trên hồ sơ mẫu ở trên:

> Ở Tiệm Sửa Xe Hai Bánh Minh Phát, xem xong tiệm báo giá: xe bệnh gì, cần thay món gì. Anh chị đồng ý thì tiệm mới làm. Đồ thay ra để lại cho anh chị xem tận tay. (…)
> Tiệm mở từ năm 2019 mà vẫn có lần đoán trật như vậy đấy. Nên giờ chạy thử trước, báo sau.

![Một câu giao việc, AI Agent điều phối trả về bài Facebook đã qua kiểm định tự động](docs/anh/1-mot-cau-giao-viec.png)
<sub>Cùng hồ sơ mẫu. Ảnh dựng từ một lần chạy thử thật, bài không đăng.</sub>

## Code chấm bắt gì

Code chấm (máy chấm) đọc bài cùng hồ sơ và xét từng điều kiện: tên tiệm phải đúng từng chữ, xưng hô đúng cặp "tiệm – anh chị", không dính chữ cấm chung hay chữ bạn tự cấm, không có số tiền khi hồ sơ ghi "không đăng giá", không sót chữ mẫu `{{…}}`. Hồ sơ ghi tiệm chưa có khách mà bài viết "khách quen" thì cũng bị bắt. Văn có hay không thì code không chấm được, nên chỗ đó ghi "cần bạn đọc".

![Bảng kiểm định tự động: 31 điều kiện đạt, 0 trượt, 2 chỗ cần bạn đọc](docs/anh/2-bang-kiem-dinh.png)
<sub>Bảng chấm thật của bài ở ảnh trên, rút gọn còn các dòng tiêu biểu.</sub>

## Bên trong đội chạy thế nào

Việc nào giao đi cũng có một bản giao việc ngắn, gọi là brief: làm gì, cho ai, code sẽ chấm điều kiện nào. Brief thiếu điều kiện chấm thì không giao được. AI chấm bài chỉ được đọc brief và bài, không được đọc phần AI viết tự nhận xét về bài mình, nên không bị dắt mũi. Lệnh cấm này nằm trong code (guardrail, tức hàng rào an toàn), không phải một câu dặn mà AI có thể quên.

Đội chỉ dừng lại hỏi bạn ở bốn chỗ: khi đụng tới tiền; khi nền tảng bắt người thật làm (đăng nhập, gõ mã xác minh, bấm đăng); khi một bài sắp ra ngoài lần đầu dưới tên bạn; và khi đổi cấu trúc cả bộ. Chạy code chấm, cho viết lại khi trượt, ghi sổ thì đội tự làm.

![Đường đi của một việc: bạn, AI Agent điều phối, brief có điều kiện chấm, AI Agent chuyên môn, AI Agent kiểm định, rồi mới tới bạn](docs/anh/4-duong-di-mot-viec.png)
<sub>Brief trong ảnh là brief thật AI Agent điều phối viết cho bài Facebook ở trên (hồ sơ mẫu).</sub>

Mọi thứ là tệp chữ thường, mở bằng Notepad cũng đọc được. Đọc brief của vài việc là thấy cách viết một bản giao việc có điều kiện chấm, và dùng lại cách đó cho việc khác của bạn.

## Tốn bao nhiêu token

Đắt nhất là lúc AI làm sai rồi phải làm lại. Đo trên cùng một việc viết bài Facebook, một lần phải làm lại đội thêm gần 40% token; brief có sẵn hồ sơ và điều kiện chấm là để tránh lần đó. Bộ cũng tắt sẵn những công cụ và agent dựng sẵn mà Claude Code tự nạp vào mỗi phiên nhưng bộ không dùng, nên một vòng chạy thử tốn chưa tới một nửa so với trước khi tắt.

So với một câu chat thường thì vẫn tốn hơn, vì AI phải đọc luật và hồ sơ trước khi viết. Số đo cụ thể ở mục hỏi đáp.

## Hai phòng ban dùng được ngay

- **Phòng Nội dung & Social.** Một câu ra một bài Facebook đúng giọng của bạn, đã qua code chấm.
- **Phòng Văn phòng.** Bạn gửi form báo cáo, tiêu đề cột bảng Excel, mẫu công văn của công ty (không gửi số thật); Claude viết công thức, file mẫu, câu chữ, rồi bạn dán số thật trên máy mình. Phòng này chạy thẳng trên claude.ai, kể cả gói miễn phí: dán một đoạn luật nền vào cài đặt, tải một skill lên mục Skills. Từng bước ở `phong/van-phong/HUONG-DAN.md`.

## Bắt đầu

1. **Cài Claude Code.** Mở PowerShell, dán `irm https://claude.ai/install.ps1 | iex`. Lần đầu mở, nó bật trình duyệt cho bạn đăng nhập tài khoản Claude.
2. **Cài Python** từ [python.org](https://www.python.org/downloads/) (3.10 trở lên), giữ dấu tick "py launcher". Hoặc trong PowerShell: `winget install -e --id Python.Python.3.12`. Mở cmd gõ `py --version`, ra số phiên bản là được. Python từ Microsoft Store không có lệnh `py`, mà không có `py` thì bộ không chạy (hàng rào an toàn cố ý khoá lại).
3. **Tải bộ:** nút xanh **Code → Download ZIP** trên trang này. Trước khi giải nén: chuột phải tệp zip → Properties → tick **Unblock** → OK. Giải nén vào đâu cũng được, đường dẫn có dấu cách hay chữ có dấu vẫn chạy.
4. **Bấm đúp `MO.bat`** trong thư mục `crew-of-one-main` ("Extract All" có thể lồng thêm một thư mục cùng tên, mở vào tới chỗ thấy `MO.bat`). Windows cảnh báo vì tệp tải từ mạng chưa có chữ ký số: bấm **More info → Run anyway**. Cửa sổ Claude Code mở ra và hỏi có tin (*trust*) thư mục này không: chọn **Yes**, không thì code chấm không chạy.
5. **Điền hồ sơ.** Mở `HO-SO-DOANH-NGHIEP.md` ở thư mục gốc bằng Notepad, thay từng chỗ `{{…}}` bằng thông tin thật. Có sẵn một hồ sơ tiệm bánh đã điền ở `vi-du-ho-so/ho-so-tiem-banh.md` để chép theo. Hồ sơ còn ô trống thì không giao việc được.
6. **Giao bài đầu tiên:** trong cửa sổ Claude Code ở bước 4, gõ `/giao-viec viết một bài Facebook giới thiệu tiệm`. AI Agent điều phối báo đường dẫn bài, dạng `dieu-phoi/giao-viec/<mã việc>/ra/bai-fb-1.md`.

Hôm sau mở lại `MO.bat` rồi gõ `/mo-phien`: AI Agent điều phối rà lại việc đang có và nhắc việc kế tiếp.

## Khi bạn muốn có video, giọng đọc, cả một kênh

Bản Miễn phí lo bài Facebook và giấy tờ văn phòng. Bản Trọn bộ thêm những phòng làm ra video và kênh:

- **Phòng Video.** Bạn tả video muốn có như nói với người dựng. Phòng viết kịch bản, chấm kịch bản, đọc bằng chính giọng bạn (thu mẫu 15–25 giây), ráp hình, gắn phụ đề, xuất file dọc cho TikTok, Reels, Shorts.
- **Phòng YouTube.** Kế hoạch kênh, kịch bản video dài và Shorts, tiêu đề, mô tả, thumbnail.
- **SEO/GEO, Web, Phễu khách hàng, Chăm sóc khách hàng**, phòng nào cũng có code chấm riêng.
- **Onboarding Agent** hỏi bạn 11 câu về ngành, khách, cách bán, rồi đề xuất chỉnh luật cả bộ cho hợp ngành.
- Bản vá khi Claude đổi tính năng: người làm bộ sửa, bạn bấm một tệp để lên bản mới, hồ sơ và bài cũ giữ nguyên.

**899.000đ, trả một lần.** Video và giọng đọc mẫu xem ở trang Bản Trọn bộ: https://sapso.vn/mot-nguoi-mot-doi/

## Hỏi đáp

**Miễn phí thật à, sau này có thu gì không?**
Thật. Giấy phép MIT, không cần tạo tài khoản, không thu thêm.

**Một bài Facebook tốn bao nhiêu token? Pro có đủ không?**
Đo trên cùng một việc viết bài Facebook (model Sonnet, mỗi số một lần đo nên có dao động): xong một lượt tốn 740.934 token, phải làm lại tốn 1.027.404. Tắt đồ dựng sẵn không dùng: một vòng thử từ 842.524 xuống 396.467 token (Haiku, trung vị 3 lần). Một gói Pro viết được bao nhiêu bài trước khi chạm hạn mức thì chưa đo, nên không ghi số. Trong Claude Code, gõ `/usage` để xem hạn mức còn lại, `/context` để xem cái gì đang chiếm chỗ.

**Claude Free dùng được không?**
Phần chính cần Claude Code, tức gói Pro trở lên. Riêng phòng Văn phòng chạy bằng skill trên claude.ai; đã thử bằng model rẻ nhất (Haiku), chưa thử trên một tài khoản Free thật.

**AI có tự đăng bài không?**
Không. Bài nằm trong thư mục của việc đó, bạn đọc rồi đăng tay. Meta và TikTok cấm máy thao tác tài khoản thay người.

**Tôi có tệp ở chỗ khác trên máy thì sao?**
Bộ bật sẵn cài đặt của Claude Code chặn AI đọc tệp ngoài thư mục bộ. Muốn AI đọc tệp nào thì chép vào thư mục bộ.

**Máy quét khoá API trong bộ là gì?**
Khoá API là mật mã để dùng dịch vụ trả tiền theo lượt. Máy quét này tìm khoá lỡ nằm trong tệp, trước khi bạn chia sẻ thư mục hay đưa lên GitHub.

**Dùng xong có chắc bán được nhiều hơn?**
Không ai hứa được điều đó. Bộ giúp bài đều tay và ít lỗi; bán được hay không còn tuỳ hàng và cách bạn làm.

## Giấy phép

Bản Miễn phí Một Người Một Đội (Crew of One) theo giấy phép **MIT** (xem `LICENSE`): dùng, sửa, chia sẻ đều được, kể cả cho việc kinh doanh, miễn giữ dòng bản quyền và giấy phép. Bản Trọn bộ có giấy phép riêng.

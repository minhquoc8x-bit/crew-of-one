# Một Người Một Đội — Crew of One · gói miễn phí

Một người làm chủ, AI làm cả đội. Mở thư mục này bằng Claude Code là có một "Điều phối" nhận việc, viết phiếu giao cho thợ, rồi cho một người thứ hai chấm bài **bằng máy**. Người chấm không được đọc lời thợ khai — hook chặn hẳn, không phải dặn suông.

Cần: Windows · [Claude Code](https://code.claude.com/docs) với tài khoản Claude Pro trở lên · Python có lệnh `py`. Cách cài: 5 bước ở dưới.

Gói này tách ra từ hệ thống tôi dùng hằng ngày cho một doanh nghiệp nhỏ. Bản miễn phí giữ phần xương sống và hai phòng mẫu. Bản đủ (899.000đ, trả một lần) có thêm 6 phòng làm ra sản phẩm — Web, Video, YouTube, SEO/GEO, Phễu, Khách hàng — và một phòng hỏi ngách của bạn để sửa luật cho hợp: https://sapso.vn/mot-nguoi-mot-doi/

> **In English.** Crew of One ("Một Người Một Đội" in Vietnamese) is a folder of rules, hooks and small Python checkers that turns [Claude Code](https://code.claude.com/docs) into a one-person company's team: a coordinator writes a work order, a worker agent does it, and a separate reviewer checks the result with scripts — hooks stop the reviewer from reading the worker's own claims.
> You need Windows, Claude Code on a paid Claude plan (Pro or higher) and Python with the `py` launcher. The rules and the two sample departments (social posts, office paperwork) are written in Vietnamese for Vietnamese small businesses.
> This free edition is MIT-licensed (see `LICENSE`). The full paid edition, with six more departments, is sold at https://sapso.vn/mot-nguoi-mot-doi/

## Có gì trong gói

- **Điều phối + bốn cổng người.** AI tự quyết việc của máy. Chỉ dừng hỏi bạn ở bốn chỗ: tiêu tiền, chỗ nền tảng bắt người thật bấm, chữ lần đầu ra ngoài dưới tên bạn, đổi cấu trúc. Ngoài bốn chỗ đó mà nó còn hỏi thì là nó sai luật.
- **Phiếu giao việc → thợ → nghiệm thu bằng máy.** Mỗi phiếu phải có mục KIỂM viết trước khi giao: có tệp, đếm được, mới hơn phiếu, có đúng chữ cần có. Thiếu một trong bốn thì máy không cho giao.
- **Hồ sơ nạp phòng + máy kiểm hồ sơ.** Mở phòng nào thì đọc một tệp là làm được ngay, khỏi lục cả thư mục.
- **Máy quét khoá API lọt** trước khi bạn đẩy gì lên mạng.
- **Phòng Nội dung & Social.** Điền hồ sơ doanh nghiệp một lần (tên, cách xưng hô, chuyện nghề thật, cách chốt đơn), rồi gõ một lệnh là ra một bài Facebook. Máy chặn bài có chữ cấm, sai xưng hô, thiếu tên thương hiệu, sót chữ khuôn. Hồ sơ ghi chưa có khách mà bài lại kể chuyện khách — máy bắt được kiểu "một quán", "cho khách". Ý ngầm thì vẫn phải bạn đọc.
- **Phòng Văn phòng** cho nhân viên văn phòng: báo cáo theo form công ty, Excel, công văn, tóm tắt, slide. Phòng này chạy trên claude.ai bằng một skill tải lên, không cần Claude Code. Số liệu thật ở lại máy bạn — AI chỉ thấy tên cột.

Không có: phòng Web, Video, YouTube, SEO/GEO, Phễu, Khách hàng, Phòng Khởi Tạo, skill viết dài bản đủ. Mấy thứ đó ở gói đủ: https://sapso.vn/mot-nguoi-mot-doi/

## Cần gì

| Thứ | Để làm gì |
|---|---|
| Windows | Chỉ thử trên Windows. macOS/Linux chưa thử. |
| [Claude Code](https://code.claude.com/docs) + tài khoản Claude trả phí (Pro trở lên) | Chạy phần khung: Điều phối, thợ, nghiệm thu, phòng Nội dung & Social |
| Python cho Windows từ [python.org](https://www.python.org/downloads/) — phải có lệnh `py` | Máy kiểm và hook chặn của khung viết bằng Python |
| Claude gói miễn phí (claude.ai) | Đủ cho phòng Văn phòng |

⚠️ Python cài từ Microsoft Store **không có lệnh `py`**. Thiếu `py` thì hook chặn đóng cửa luôn: mọi công cụ của Claude Code bị từ chối, và `MO.bat` dừng ngay với một dòng báo lỗi. Cố ý vậy. Hook hỏng mà vẫn cho qua thì có hook cũng như không.

## Cài — 5 bước

1. Cài Claude Code (mở PowerShell, dán `irm https://claude.ai/install.ps1 | iex`). Lần đầu mở, nó bật trình duyệt cho bạn đăng nhập tài khoản Claude trả phí.
2. Cài Python từ python.org (bản 3.10 trở lên; hoặc trong PowerShell: `winget install -e --id Python.Python.3.12`), giữ dấu tick "py launcher". Mở cmd gõ `py --version` — ra số phiên bản là được.
3. Tải gói về (nút xanh **Code → Download ZIP** trên trang GitHub này). Trước khi giải nén: chuột phải tệp zip → Properties → tick **Unblock** → OK (khỏi bị Windows chặn `MO.bat` ở bước 4). Giải nén vào đâu cũng được; đường dẫn có dấu cách hay chữ có dấu vẫn chạy.
4. Bấm đúp **`MO.bat`** — nằm trong thư mục `crew-of-one-main` vừa giải nén ("Extract All" của Windows có thể lồng thêm một thư mục cùng tên, mở vào tới chỗ thấy `MO.bat`). Quên Unblock mà Windows hiện "Windows protected your PC" thì bấm **More info → Run anyway**. Claude Code hỏi có tin (trust) thư mục này không — chọn **có**. Quyền cho sẵn và máy chặn của khung chỉ chạy khi thư mục được tin.
5. Gõ **`/mo-phien`**. Từ đây Điều phối dẫn đường.

Muốn ra bài đăng đầu tiên: điền `HO-SO-DOANH-NGHIEP.md` ở thư mục gốc — một tệp cho mọi phòng (xem mẫu tiệm bánh ở `vi-du-ho-so/ho-so-tiem-banh.md`; gói đủ có lệnh `/khoi-tao` hỏi bạn một lượt rồi điền bằng máy), rồi gõ `/giao-viec viết một bài Facebook giới thiệu …`. Hồ sơ còn ô trống thì máy không cho viết — bài viết trên hồ sơ trống là bài đoán.
Phòng Văn phòng: làm theo `phong/van-phong/HUONG-DAN.md`.

## Giới hạn — nói trước cho khỏi mất công

- **Chỉ thử trên Windows**, với Claude Code. Chưa thử trên Codex hay AI khác. Luật viết bằng chữ thường trong `AGENTS.md`, AI khác đọc được, nhưng chạy được hay không thì chưa biết.
- **Phòng Văn phòng chưa thử trên một tài khoản Claude Free thật.** Đã thử luật và skill bằng Claude Code với model rẻ nhất (Haiku), chưa thử trên claude.ai gói Free. Free có tải skill được không, ô Instructions dài tới đâu — chưa chắc.
- **Token:** bản viết lại luật phòng Nội dung & Social tốn token giảm ~18% và ổn định hơn bản trước (đo 24/11/2026, cùng một việc viết bài, model Haiku). Một vòng viết bài vẫn tốn đáng kể vì thợ phải đọc luật — gói Pro sẽ thấy hạn mức tụt nhanh hơn chat thường.
- **AI không đăng bài cho bạn.** Bài nằm trong thư mục `ra/`, bạn đăng tay. Máy thao tác tài khoản mạng xã hội là thứ Meta và TikTok cấm.
- **Khung không đọc file ngoài thư mục của nó** (`blockReadsOutsideWorkingDirectories` trong `.claude/settings.json`). Muốn AI đọc file ở chỗ khác thì chép vào trong thư mục khung.
- Skill, plugin, ghi chú riêng trong tài khoản Claude của bạn vẫn được nạp vào mọi phiên và ăn token. Gõ `/context` để xem cái gì đang chiếm chỗ.

## Bản đầy đủ có phí

Gói này đủ để bạn ra bài đăng và giao việc cho AI có người chấm. Nếu doanh nghiệp còn cần web, video, kênh YouTube, khách tìm thấy trên Google, thì bản đủ có thêm:

- **6 phòng làm ra sản phẩm:** Web, Video, YouTube, SEO/GEO, Phễu (sản phẩm miễn phí kéo khách), Khách hàng.
- **Phòng Khởi Tạo** (lệnh `/khoi-tao`): hỏi bạn một lượt về ngành, khách, cách bán, rồi tự điền hồ sơ doanh nghiệp. Luật phòng nào cần sửa cho hợp ngành thì nó đề xuất từng chỗ. Bạn gật chỗ nào nó mới sửa chỗ đó.
- **Hai skill bản đủ:** `tao-website` (dựng web một tệp, chạy được khi mất mạng) và `viet-nhu-nguoi` (bản đầy đủ của luật viết rút gọn trong gói này).
- **Sổ án lệ thật**, đã làm sạch tên người và số liệu: những lần hệ thống làm hỏng, hỏng ở đâu, luật nào sinh ra từ lần đó.
- Hướng dẫn sử dụng, gửi qua email cho người mua.

Giá **899.000đ**, trả một lần, dùng trọn đời cho gói đã mua. Claude đổi tính năng làm khung chạy lệch thì bản vá miễn phí. Không hoàn tiền, nên đọc kỹ phần "Giới hạn" ở trên trước khi mua. Phần mã của người khác mà bản đủ cần (vd skill thiết kế, thư viện chuyển động) không nằm trong gói: máy cài liệt kê từng món kèm nguồn GitHub và giấy phép, bạn đồng ý món nào nó mới tải món đó.

Xem và mua: https://sapso.vn/mot-nguoi-mot-doi/

## Giấy phép

Gói miễn phí Một Người Một Đội (Crew of One) theo giấy phép **MIT** (xem `LICENSE`): dùng, sửa, chia sẻ đều được, kể cả cho việc kinh doanh, miễn giữ dòng bản quyền và giấy phép. Bản đủ có phí có giấy phép riêng.

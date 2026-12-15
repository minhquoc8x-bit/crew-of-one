# Một Người Một Đội — Crew of One · Bản Miễn phí

**Bài đăng đúng luật ngành của bạn, chấm xong mới tới tay bạn.**

Bạn gõ một câu trong Claude Code. Một AI Agent viết bài Facebook theo hồ sơ shop bạn. Một AI Agent khác soi từng chữ theo luật quảng cáo của ngành bạn; chỗ máy không tự phán được thì đánh dấu cho bạn đọc. Có sẵn 18 ngành bán lẻ và dịch vụ, thêm một trợ lý văn phòng chạy trên claude.ai.

**0đ, giấy phép MIT.** Cần máy Windows, Claude Code (gói Claude Pro, 20 USD/tháng) và Python. Bài nằm trong máy bạn; bạn đọc rồi tự đăng. Người làm bộ: Châu Minh Quốc (Sạp Số).

<details>
<summary><b>In English</b></summary>

Crew of One is a set of AI agents in Claude Code that write social posts for Vietnamese small businesses and check each other's work. An orchestrator agent writes the brief, a specialist agent writes the post, and a QA agent checks the actual file with code: brand name, form of address, banned words, words banned in your industry's advertising law, leftover template text. What code can't judge is flagged for you to read.

The free edition ships advertising rules for 18 retail and service industries, each with a fictional sample shop, plus an Office department that runs on claude.ai. The Full Edition adds Web, Video read in your own voice, YouTube, SEO/GEO, a website chatbot, customer care, and three workflows that pass work between departments in one command, asking you first before anything costs money or leaves your machine: https://sapso.vn/mot-nguoi-mot-doi/

Needs Claude Code on Claude Pro (USD 20/month) and Python; Windows only (the guardrails call `py`, which only Windows has); not for Codex. **Rules are written in Vietnamese.** MIT-licensed.

</details>

## Hợp với ai

| Bạn là | Đang cần | Bản Miễn phí làm gì |
|---|---|---|
| Chủ shop online tự viết bài mỗi tối | Bài đúng giọng shop, khỏi nghĩ lại từ đầu | Nạp hồ sơ shop một lần; bài nào cũng viết theo hồ sơ ấy, máy bắt sai tên shop, sai xưng hô |
| Người bán mỹ phẩm, thực phẩm chức năng, đồ mẹ & bé | Biết chữ nào cấm trước khi bấm đăng | Chặn chữ cấm theo luật ngành, đòi câu khuyến cáo khi luật bắt có, nhắc bài cần người phụ trách pháp lý đọc |
| Tiệm dịch vụ: spa, nail, tóc, học thêm, homestay, sửa xe | Bài kể đúng việc tiệm làm, không hứa quá tay | Luật riêng từng nghề, như giới hạn dịch vụ của spa hay việc công khai thông tin của lớp học thêm |
| Nhân viên văn phòng chưa dùng Claude Code | Báo cáo, Excel, công văn nhanh mà số thật không lên mạng | Phòng Văn phòng chạy trên claude.ai bằng một skill; AI chỉ thấy form, bạn dán số thật trên máy mình |

## Đội gồm những ai

```mermaid
flowchart TB
  BAN(["Bạn<br/>gõ một câu, đọc, tự đăng"])
  DP["AI Agent điều phối<br/>viết brief giao việc · máy kiểm brief"]
  CM["AI Agent chuyên môn<br/>làm đúng theo brief"]
  KD["AI Agent kiểm định<br/>chấm tệp thật bằng máy"]
  GR{{"Guardrail viết bằng code<br/>chưa chấm đạt thì không được báo xong"}}
  HS[("Hồ sơ doanh nghiệp<br/>+ luật ngành của bạn")]
  BN[("Bộ nhớ phòng ban<br/>+ bảng điều khiển")]
  subgraph PHONG["Hai phòng dùng ngay"]
    ND["Phòng Nội dung & Social<br/>bài Facebook, carousel, khuôn tuần"]
    VP["Phòng Văn phòng<br/>báo cáo, Excel, công văn · trên claude.ai"]
  end
  BAN --> DP
  HS --> DP
  DP --> CM
  CM --> ND
  ND --> KD
  KD --> GR
  GR --> BAN
  DP --- BN
  BAN -.-> VP
```

## Một bài đi qua những ai

```mermaid
flowchart LR
  A(["Bạn gõ<br/>/giao-viec viết một bài Facebook"]) --> B["AI Agent điều phối<br/>viết brief, ghi điều kiện đạt"]
  B --> C["AI Agent chuyên môn<br/>viết bài"]
  C --> D{"AI Agent kiểm định<br/>chạy máy chấm"}
  D -- "chưa đạt: trả lại đúng dòng trượt" --> C
  D -- "đạt" --> E["Bài về thư mục<br/>kèm bảng chấm + chỗ cần mắt"]
  E --> F(["Bạn đọc, sửa nếu muốn, tự đăng"])
```

## 18 ngành có sẵn

Lúc nạp hồ sơ, máy chọn ngành gần nhất với shop bạn rồi chỉnh máy chấm theo luật ngành đó. Ví dụ thực phẩm chức năng: bài phải có câu khuyến cáo "…không có tác dụng thay thế thuốc chữa bệnh", nên máy chặn "chữa khỏi" nhưng không chặn chính câu khuyến cáo.

| Ngành | Shop mẫu (hư cấu) | Luật quảng cáo riêng |
|---|---|---|
| Tiệm bánh | Tiệm Bánh Nhà Sóc | thực phẩm thường |
| Mỹ phẩm | Hạt Mơ Skincare | Nghị định 342/2025, Điều 4 |
| Thực phẩm chức năng | Góc Khoẻ Nhà Lam | Nghị định 342/2025, Điều 5; đăng ký nội dung quảng cáo |
| Mẹ & bé | Nhà Bông Mẹ Bé | Nghị định 100/2014, Điều 6; Nghị định 342/2025, Điều 6 |
| Spa · nail · tóc | Mây Nail & Spa | Nghị định 96/2023, Điều 40 (giới hạn dịch vụ) |
| Thời trang | Len Nâu Studio | luật chung; hàng giả, nhãn hiệu |
| Quán ăn | Quán Cơm Cô Ba | thực phẩm thường; rượu từ 15 độ cấm quảng cáo |
| Cà phê | Cà Phê Góc Phố Nhỏ | thực phẩm thường |
| Nông sản · đặc sản | Vườn Nhà Út | "hữu cơ", OCOP phải có chứng nhận |
| Điện thoại · phụ kiện | Ốc Mobile | hàng giả, bảo hành |
| Học thêm · dạy kèm | Nhà Học Bút Chì | Thông tư 29/2024 (công khai thông tin) |
| Thú cưng | Nhà Mèo Mướp | thuốc thú y theo Nghị định 342/2025, Điều 10 |
| Nội thất · gia dụng | Xưởng Gỗ Nhà Mộc | nhãn hàng hoá |
| Gốm · thủ công | Gốm Nhà Đất | gốm đựng thực phẩm theo quy chuẩn an toàn |
| Homestay | Mây Đồi Homestay | Luật Du lịch; khai báo lưu trú |
| Xe · sửa xe | Tiệm Xe Chú Tư | cấm độ xe trái phép |
| Sách · văn phòng phẩm | Nhà Sách Gà Con | Luật Xuất bản; quyền tác giả |
| Hoa · quà tặng | Tiệm Hoa Nhà Mây | giỏ quà có rượu từ 15 độ cấm quảng cáo |

Shop mẫu là doanh nghiệp hư cấu, để bạn xem một hồ sơ điền đủ trông ra sao. Bảng luật là lời nhắc để dừng lại kiểm, không thay tư vấn pháp lý. Shop bán hai ngành thì máy lấy luật ngành chính, chép thêm chữ cấm của ngành phụ.

## Bản Miễn phí có những gì

**Đội lõi**
- AI Agent điều phối: nhận câu bạn gõ, viết thành brief giao việc không quá 8 bước, có máy kiểm brief thiếu ô trước khi giao.
- AI Agent chuyên môn: làm đúng theo brief.
- AI Agent kiểm định: chấm tệp thật theo điều kiện trong brief, không đọc báo cáo tự khai.
- Guardrail (hàng rào an toàn) viết bằng code: chặn việc báo "xong" khi máy chưa chấm đạt.
- Bộ nhớ phòng ban: luật, việc đã làm, chỗ từng hỏng, nhớ qua các phiên.
- Bảng điều khiển: việc nào đang chạy, đạt, trượt; sơ đồ đội tự vẽ lại.
- Máy quét khoá API: tìm mật mã dịch vụ lỡ nằm trong tệp trước khi bạn chia sẻ thư mục hay đưa lên GitHub.
- `/nap-du-lieu`: tối đa 8 câu, khoảng 10 phút, chỉnh máy chấm theo ngành bạn.
- Máy đối chiếu câu kể về shop (`cong-cu/doi_chieu.py`): đánh số từng sự thật trong hồ sơ, tách mọi câu bài kể về shop, rồi buộc mỗi câu chỉ ra dòng hồ sơ nói điều đó. Câu không có chỗ dựa thì không qua. Máy không tự hiểu một câu bịa nghe hợp lý; nó bảo đảm không câu nào lọt qua mà chưa ai đối chiếu. Ở Bản Miễn phí bạn bảo AI Agent kiểm định chạy máy này khi cần; Bản Trọn bộ gắn sẵn nó vào quy trình Dựng thương hiệu.

**Phòng Nội dung & Social**
- Chấm bài thang 100, từ 85 trở lên mới qua, tối đa 3 vòng sửa.
- Soi bài Facebook: tên shop, xưng hô, chữ cấm chung, chữ cấm ngành, chữ khuôn còn sót.
- Soi khối khuyến cáo: câu khuyến cáo phải đứng riêng, đủ chữ.
- Soi nhãn AI: bài dùng ảnh AI phải có nhãn, theo Luật Trí tuệ nhân tạo 134/2025, Điều 11.
- Soi carousel 5–7 trang và khuôn bài cả tuần.
- Hai lằn ranh đỏ: không viết giá gạch ảo, không bịa đánh giá của người mua.
- Câu lệnh tạo ảnh đi kèm bài.
- Việc hằng tuần: lên kế hoạch tuần, làm nội dung, đặt lịch đăng, kiểm kênh TikTok.

**Phòng Văn phòng** (chạy trên claude.ai, kể cả gói Claude miễn phí)
- Báo cáo theo form công ty hoặc form riêng · Excel gộp, làm sạch, đối chiếu · email, công văn, biên bản họp · tóm tắt tài liệu · slide · lãi từng đơn bán trên sàn thương mại điện tử.
- Số thật ở lại máy bạn: AI chỉ thấy form, tiêu đề cột, dữ liệu bịa; bạn dán số thật trên máy mình. Cách cài lên claude.ai ở `phong/van-phong/HUONG-DAN.md`.

## Bài sai thì không tới tay bạn

Một bài cố ý viết sai, cùng hồ sơ shop mẫu Hạt Mơ Skincare:

> Kem chống nắng Hạt Mơ Skincare **đặc trị** mụn và thâm cho da dầu. **Quý khách** đặt ngay hôm nay, shop **cam kết hết mụn** sau 7 ngày. Hàng nhập từ nhà phân phối chính hãng, có hoá đơn. Nhắn tin Fanpage hoặc Zalo của shop để được tư vấn loại da trước khi đặt nhé.

![Bài cố ý viết sai: đặc trị, quý khách, cam kết hết mụn. Máy chấm kết luận KHÔNG ĐẠT, 7 trượt](docs/anh/3-bat-loi.png)

Máy chấm ra **KHÔNG ĐẠT · đạt 31 · trượt 7 · cần mắt 3**: thiếu chữ (56/80), thiếu hai chi tiết thật của shop, thiếu câu "cần người phụ trách pháp lý duyệt", có "quý khách", có "cam kết hết mụn", có "đặc trị". Bài viết đúng với cùng hồ sơ ấy ra 38 đạt, 0 trượt. Hai lượt đều chạy thật.

![Câu giao việc, bài Facebook AI Agent chuyên môn viết cho shop mẫu Hạt Mơ Skincare, và kết luận máy chấm: đạt 38, trượt 0, cần mắt 3](docs/anh/1-mot-cau-giao-viec.png)
<sub>Bài đạt của cùng shop mẫu. Bài không đăng; dòng cuối là ghi chú của chính bài.</sub>

Vì sao phải có AI Agent kiểm định riêng: ngày 04/09/2026, một tác vụ tự động trong đội AI của người làm bộ báo "thành công" sau 84 giây, mà không tệp nào thay đổi. Từ đó, trong bộ này, AI báo xong chưa phải là xong.

## Bốn bước tới bài đầu tiên

1. **Cài Claude Code và Python.**
   - Claude Code: mở PowerShell, dán `irm https://claude.ai/install.ps1 | iex`. Lần đầu mở, nó bật trình duyệt cho bạn đăng nhập tài khoản Claude.
   - Python 3.10 trở lên từ [python.org](https://www.python.org/downloads/), giữ dấu tick "py launcher". Hoặc trong PowerShell: `winget install -e --id Python.Python.3.12`. Mở cmd gõ `py --version`, ra số phiên bản là được. Python từ Microsoft Store không có lệnh `py`, mà không có `py` thì bộ không chạy (guardrail cố ý khoá lại).
2. **Tải zip, giải nén, bấm đúp `MO.bat`.**
   - Nút xanh **Code → Download ZIP** trên trang này. Trước khi giải nén: chuột phải tệp zip → Properties → tick **Unblock** → OK. Giải nén vào đâu cũng được, đường dẫn có dấu cách hay chữ có dấu vẫn chạy.
   - `MO.bat` nằm trong thư mục `crew-of-one-main` ("Extract All" có thể lồng thêm một thư mục cùng tên, mở vào tới chỗ thấy `MO.bat`). Windows cảnh báo vì tệp tải từ mạng chưa có chữ ký số: bấm **More info → Run anyway**. Claude Code hỏi có tin (*trust*) thư mục này không: chọn **Yes**, không thì máy chấm không chạy.
   - Không chắc máy đã sẵn sàng, hoặc AI cứ hỏi xin phép từng lệnh: bấm đúp `KIEM-MAY.bat`. Chỗ nào hỏng nó in mã lỗi (L01, L02…); cách sửa từng mã ở `LOI-HAY-GAP.md`.
3. **Gõ `/nap-du-lieu`** trong cửa sổ Claude Code.
   - AI Agent điều phối hỏi bạn một lượt, tối đa 8 câu: tên shop, bán gì cho ai, xưng hô, kênh chốt đơn, giá để ở đâu, chuyện nghề có thật. Bạn trả lời một tin, hoặc đưa tệp giới thiệu shop sẵn có. Máy ghi vào `HO-SO-DOANH-NGHIEP.md`, chọn ngành gần nhất trong 18 ngành, chỉnh máy chấm theo luật ngành đó, rồi tự chấm thử các bài mẫu của ngành.
   - Khoảng 10 phút, phần lâu nhất là bạn trả lời câu hỏi. Chưa có thông tin nào thì cứ nói chưa có, máy không bịa. Không cần số điện thoại, số tài khoản hay tên khách; máy từ chối ghi những thứ đó.
   - Máy ghi đã đổi chữ cấm nào, vì sao, ở `DONG-BO-MAY-CHAM.md`. Muốn tự điền tay: mở `HO-SO-DOANH-NGHIEP.md` bằng Notepad, thay từng chỗ `{{…}}` theo dòng `↳` (mẫu đã điền: `vi-du-ho-so/ho-so-tiem-banh.md`), rồi chạy `py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py <mã ngành> --ghi`.
4. **Gõ `/giao-viec viết một bài Facebook giới thiệu shop`.** AI Agent điều phối báo bài nằm ở đâu, dạng `dieu-phoi/giao-viec/<mã việc>/ra/bai-fb-1.md`, kèm kết quả chấm và chỗ bạn nên đọc lại.

Hôm sau mở lại `MO.bat` rồi gõ `/mo-phien`: AI Agent điều phối rà việc đang có và nhắc việc kế tiếp.

## Những việc Bản Miễn phí không làm

- Không tự đăng bài, không giữ mật khẩu Facebook hay TikTok của bạn.
- Không làm web, video, YouTube, SEO, chatbot, không tính trần quảng cáo, không chạy quy trình liên phòng. Những phần đó ở Bản Trọn bộ.
- Máy chấm so chữ. Nó không hiểu ý ngầm, không xem ảnh, nên bài vẫn cần bạn đọc.
- Ngành có luật quảng cáo riêng: bài nên qua người phụ trách pháp lý trước khi đăng.
- Chỉ chạy trên Windows: guardrail gọi Python bằng lệnh `py`, chỉ Windows có. Không chạy trên Codex.

## Khi bạn cần nhiều hơn bài đăng

Bản Miễn phí viết bài. Bản Trọn bộ chạy cả doanh nghiệp: thêm sáu phòng ban AI đã gắn sẵn công cụ (Web, Video đọc bằng giọng bạn, YouTube, SEO/GEO, Phễu với chatbot, Khách hàng), Onboarding Agent sửa luật cả bộ theo ngành bạn, và ba quy trình để các phòng chuyền việc cho nhau bằng một lệnh.

| | Miễn phí | Trọn bộ |
|---|---|---|
| Đội lõi: AI Agent điều phối, chuyên môn, kiểm định, guardrail, brief giao việc, bộ nhớ phòng ban, bảng điều khiển | ✓ | ✓ |
| Phòng Nội dung & Social, luật 18 ngành | ✓ | ✓, thêm bài cho bốn kênh |
| Phòng Văn phòng | ✓ | ✓ |
| Nạp hồ sơ | 8 câu | Onboarding Agent 11 câu, sửa luật từng phòng |
| Web, Video giọng bạn, YouTube, SEO/GEO, Phễu, Khách hàng | — | ✓ |
| Ba quy trình liên phòng (Dựng thương hiệu, Ra mắt sản phẩm, Khách mới hỏi), chạy một lệnh, có bước hỏi bạn trước, máy bàn giao | — | ✓ |
| Máy đối chiếu câu kể về shop | chạy khi bạn bảo | ✓, gắn sẵn trong quy trình |
| Máy tính trần quảng cáo, chatbot lên web một lệnh | — | ✓ |
| Sổ 35 lần hỏng | — | ✓ |
| Cài công cụ có hỏi trước, bảng 65 công cụ và giá | — | ✓ |
| Nâng cấp giữ dữ liệu, bản vá | — | ✓ |
| Giá | 0đ, MIT | **899.000đ một lần** |

Xem Bản Trọn bộ, nghe giọng đọc mẫu: https://sapso.vn/mot-nguoi-mot-doi/

## Hỏi đáp

**Miễn phí thật à, sau này có thu gì không?**
Thật. Giấy phép MIT, không cần tài khoản, không thu thêm. Bạn chỉ trả gói Claude Pro cho Anthropic.

**Dùng Claude bản Free (không trả tiền) được không?**
Phần chính cần Claude Code, tức gói Pro trở lên. Riêng phòng Văn phòng chạy bằng skill trên claude.ai, Claude cho dùng skill ở cả bản Free.

**Claude Pro đã có Claude Code, có cả Claude Duet, cần bộ này làm gì?**
Soát thư, nhắc lịch, làm việc trên điện thoại khi bạn vắng là việc của Claude Duet, không phải của bộ. Claude Code cho bạn đủ công cụ để tự dựng một đội AI; Bản Miễn phí là phần đội ấy dựng sẵn cho việc viết bài: luật quảng cáo theo ngành, máy chấm, AI Agent kiểm định riêng, guardrail không cho báo xong khi chưa chấm đạt. Bộ chạy trong Claude Code trên Windows, dùng chung hạn mức gói Pro với Claude, nên dùng song song được.

**Có tốn hạn mức Pro không?**
Tốn hơn một câu chat, vì AI đọc luật trước khi viết. So với tự giao việc rồi phải làm lại thì ít hơn 28% (một bài Facebook, model Sonnet, đo một lần). Phần nạp sẵn giảm 53% (trung vị 3 lần đo, model Haiku). Một gói Pro viết được bao nhiêu bài thì chưa đo. Trong Claude Code, gõ `/usage` để xem hạn mức còn lại, `/context` để xem cái gì đang chiếm chỗ.

**Hồ sơ shop có bị gửi đi đâu không?**
Hồ sơ và bài nằm trên máy bạn. Khi làm việc, Claude đọc chúng như đọc mọi thứ bạn đưa Claude. Bộ bật sẵn cài đặt của Claude Code chặn AI đọc tệp ngoài thư mục bộ; muốn AI đọc tệp nào thì chép vào thư mục bộ.

**Dùng trên Mac được không?**
Không. Bộ chỉ dành cho Windows: guardrail gọi Python bằng lệnh `py`, lệnh này chỉ có trên Windows. Trên Mac hay Linux, guardrail chặn báo xong không chạy, còn guardrail chặn đọc báo cáo tự khai thì chặn luôn mọi thao tác.

**Dùng xong có chắc bán được nhiều hơn?**
Không ai hứa được. Bộ giúp bài đúng luật và đúng giọng; bán được hay không là ở cách bạn dùng.

**Ai làm ra bộ này?**
Người làm bộ: Châu Minh Quốc (Sạp Số), ở TP.HCM. Số Zalo ghi ở trang Bản Trọn bộ: https://sapso.vn/mot-nguoi-mot-doi/

## Giấy phép

Bản Miễn phí Một Người Một Đội (Crew of One) theo giấy phép **MIT** (xem `LICENSE`): dùng, sửa, chia sẻ đều được, kể cả cho việc kinh doanh, miễn giữ dòng bản quyền và giấy phép. Bản Trọn bộ có giấy phép riêng.

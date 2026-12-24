# Một Người Một Đội — Crew of One · Bản Miễn phí

**Bài đăng đúng luật ngành của bạn, chấm xong mới tới tay bạn.**

Bạn gõ một câu trong Claude Code. Một AI Agent viết bài Facebook theo hồ sơ shop bạn. Một AI Agent khác soi từng chữ theo luật quảng cáo của ngành bạn; chỗ máy không tự phán được thì đánh dấu cho bạn đọc. Có sẵn 18 ngành bán lẻ và dịch vụ, thêm một trợ lý văn phòng chạy trên claude.ai.

**Bán trên Shopee, TikTok Shop?** Bản Miễn phí có thêm phòng Shop trên sàn. Bạn chụp sản phẩm bằng điện thoại, bỏ ảnh vào một thư mục. Máy trả về hồ sơ shop, hai bài đăng riêng cho hai sàn, bộ ảnh sản phẩm đúng cỡ từng sàn làm từ chính ảnh bạn chụp, và kịch bản video để bạn tự quay. Bạn tự đăng.

**0đ, giấy phép MIT.** Cần máy Windows, Claude Code (gói Claude Pro, 20 USD/tháng) và Python. Bài nằm trong máy bạn; bạn đọc rồi tự đăng. Người làm bộ: Châu Minh Quốc (Sạp Số).

<details>
<summary><b>In English</b></summary>

Crew of One is a set of AI agents in Claude Code that write social posts for Vietnamese small businesses and check each other's work. An orchestrator agent writes the brief, a specialist agent writes the post, and a QA agent checks the actual file with code: brand name, form of address, banned words, words banned in your industry's advertising law, leftover template text. What code can't judge is flagged for you to read.

The free edition ships advertising rules for 18 retail and service industries, each with a fictional sample shop, plus an Office department that runs on claude.ai, and a Marketplace Shop department: drop in phone photos of your products and get a shop profile, separate Shopee and TikTok Shop listings, an image set sized for each marketplace built from your own photos (no AI-drawn products), and a video script to shoot yourself. You post it yourself. The Full Edition runs the whole shop build in one command, cuts a vertical video from your clips, and adds the weekly work: profit per order from the marketplace's export file, replies to buyers and reviews, promotions checked against your margin, livestream scripts. It also adds Web, Video read in your own voice, YouTube, SEO/GEO, a website chatbot, customer care, and four workflows that pass work between departments in one command, asking you first before anything costs money or leaves your machine: https://sapso.vn/mot-nguoi-mot-doi/

Needs Claude Code on Claude Pro (USD 20/month) and Python; Windows only (the guardrails call `py`, which only Windows has); not for Codex. **Rules are written in Vietnamese.** MIT-licensed.

</details>

## Hợp với ai

| Bạn là | Đang cần | Bản Miễn phí làm gì |
|---|---|---|
| Chủ shop online tự viết bài mỗi tối | Bài đúng giọng shop, khỏi nghĩ lại từ đầu | Nạp hồ sơ shop một lần; bài nào cũng viết theo hồ sơ ấy, máy bắt sai tên shop, sai xưng hô |
| Người bán mỹ phẩm, thực phẩm chức năng, đồ mẹ & bé | Biết chữ nào cấm trước khi bấm đăng | Chặn chữ cấm theo luật ngành, đòi câu khuyến cáo khi luật bắt có, nhắc bài cần người phụ trách pháp lý đọc |
| Tiệm dịch vụ: spa, nail, tóc, học thêm, homestay, sửa xe | Bài kể đúng việc tiệm làm, không hứa quá tay | Luật riêng từng nghề, như giới hạn dịch vụ của spa hay việc công khai thông tin của lớp học thêm |
| Nhân viên văn phòng chưa dùng Claude Code | Báo cáo, Excel, công văn nhanh mà số thật không lên mạng | Phòng Văn phòng chạy trên claude.ai bằng một skill; AI chỉ thấy form, bạn dán số thật trên máy mình |
| Người sắp mở hoặc đang bán trên Shopee, TikTok Shop | Gian hàng đủ chữ, đủ ảnh mà không phải thuê thiết kế | Từ ảnh chụp điện thoại ra bộ ảnh đúng cỡ từng sàn, hai bài khác nhau cho hai sàn, mỗi khung chữ ghi dán vào ô nào |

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
  subgraph PHONG["Ba phòng dùng ngay"]
    ND["Phòng Nội dung & Social<br/>bài Facebook, carousel, khuôn tuần"]
    SS["Phòng Shop trên sàn<br/>hồ sơ shop, bài hai sàn, bộ ảnh, kịch bản video"]
    VP["Phòng Văn phòng<br/>báo cáo, Excel, công văn · trên claude.ai"]
  end
  BAN --> DP
  HS --> DP
  DP --> CM
  CM --> ND
  CM --> SS
  ND --> KD
  SS --> KD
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

## Dựng shop trên Shopee và TikTok Shop

Phần mất công nhất khi lên sàn là chữ và ảnh: tên sản phẩm đủ từ khoá mà không dính chữ sàn cấm, mô tả viết riêng cho từng sàn, cả bộ ảnh đúng cỡ, hồ sơ shop. Phòng Shop trên sàn làm phần đó từ ảnh bạn chụp và hồ sơ shop bạn đã nạp.

**Bạn đưa:** ảnh chụp từng sản phẩm bằng điện thoại (mặt trước, mặt sau, cận chất liệu, cầm trên tay), bỏ vào `phong/shop-san/anh-chup/<mã sản phẩm>/`. Cách chụp ghi sẵn trong thư mục đó.

**Bạn nhận về:**
- Hồ sơ shop cho từng sàn: giấy tờ cần chuẩn bị theo dạng người bán của bạn (cá nhân, hộ kinh doanh, công ty), tên shop, giới thiệu, danh mục, tin nhắn trả lời tự động, chính sách đổi trả. Mỗi khung chữ ghi dán vào ô nào trên trang người bán.
- Hai bài khác nhau cho Shopee và TikTok Shop: tên, mô tả, phân loại, thuộc tính, từ khoá. Ô máy không biết, như xuất xứ hay hạn dùng, ghi "chủ shop điền" để bạn điền, máy không đoán.
- Bộ ảnh PNG cho từng sàn: ảnh bìa, lợi ích, cận chất liệu, kích thước, phân loại, trong hộp có gì, cách dùng. Màu và phông lấy từ nhận diện của shop. Thêm ảnh đại diện và ảnh bìa shop.
- Kịch bản video ngắn theo ngành của bạn, kèm danh sách cảnh tự quay bằng điện thoại.
- Một tờ việc của bạn, xếp theo thứ tự: đăng ký người bán, điền ô còn trống, chụp lại tấm nào, dán gì vào đâu.

**Ảnh làm từ ảnh bạn chụp.** AI Agent mở từng ảnh ra xem sản phẩm nằm đâu, máy cắt khung theo đó, chỉnh sáng, cân trắng và vẽ chữ bên ngoài sản phẩm. Ảnh chụp trên nền trơn thì máy tách nền được; bìa TikTok Shop phải là nền một màu, nên tấm đó bạn chụp trên tờ giấy hoặc tấm vải trơn. AI không vẽ sản phẩm, không vẽ chữ lên ảnh. Ảnh tối quá, mờ, nghiêng nhiều thì máy xin bạn chụp lại thay vì làm nét bằng AI. Tấm nào làm từ ảnh chụp nào, máy ghi lại; thư mục so sánh đặt ảnh gốc cạnh ảnh đã sửa để bạn xem màu còn đúng hàng thật không.

**Chữ qua máy soát trước khi tới tay bạn:** chữ cấm của ngành và của shop, số điện thoại, Zalo hay link kéo khách ra ngoài sàn, "bán chạy", "top 1", số sao hay số đã bán tự viết, đổi quà lấy đánh giá. Con số của sàn như độ dài tên, số ảnh, dung lượng ảnh, máy đọc từ một bảng luật có nguồn và ngày tra; dòng nào quá 90 ngày, máy nhắc bạn tra lại.

Phòng này cần thêm hai thư viện Python cho phần ảnh, cài một lần: `py -m pip install pillow numpy`.

Bản Trọn bộ làm cả bộ bằng một lệnh, dựng video dọc từ clip bạn quay, và lo tiếp phần vận hành mỗi tuần sau khi shop chạy (xem mục "Khi bạn cần nhiều hơn bài đăng").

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

**Phòng Shop trên sàn** (Shopee, TikTok Shop)
- Một lệnh dựng shop: soát chữ, chấm ảnh chụp, ghép bộ ảnh từng sàn, viết hồ sơ shop, bài từng sàn, kịch bản video, tờ việc của bạn.
- Bộ ảnh có nhiều kiểu bố cục, chọn theo ngành; chữ trên ảnh do máy vẽ theo màu, phông của shop.
- Máy chấm ảnh chụp: tối, mờ, nhỏ, nghiêng, nền bừa thì xin chụp lại.
- Máy soát bài đăng sàn: chữ cấm, kéo khách ra ngoài sàn, hứa doanh số, bằng chứng tự bịa, đổi quà lấy đánh giá.
- Luật hai sàn trong một bảng có nguồn, ngày tra; máy nhắc dòng quá 90 ngày.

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

Muốn dựng shop trên sàn: cài `py -m pip install pillow numpy` một lần, bỏ ảnh chụp vào `phong/shop-san/anh-chup/<mã sản phẩm>/`, rồi gõ `/giao-viec dựng shop Shopee và TikTok Shop từ ảnh trong anh-chup`. Máy dựng xong thì báo bộ shop nằm ở đâu; mở tờ `DOC-TRUOC.md` trong đó trước.

Hôm sau mở lại `MO.bat` rồi gõ `/mo-phien`: AI Agent điều phối rà việc đang có và nhắc việc kế tiếp.

## Những việc Bản Miễn phí không làm

- Không tự đăng bài, không giữ mật khẩu Facebook hay TikTok của bạn. Không đăng nhập Kênh Người Bán hay Seller Center: đăng ký người bán, nộp giấy tờ, đăng sản phẩm, đặt giá là bạn làm.
- Không làm web, video thành phẩm, YouTube, SEO, chatbot, không tính trần quảng cáo, không chạy quy trình liên phòng. Phòng Shop trên sàn ở bản này ra kịch bản để bạn tự quay; video dựng từ clip của bạn và phần vận hành shop mỗi tuần ở Bản Trọn bộ.
- Máy chấm bài so chữ. Nó không hiểu ý ngầm, nên bài vẫn cần bạn đọc. Máy chấm ảnh đo sáng, mờ, nghiêng, nền; nó không biết màu trên ảnh có đúng hàng thật không, nên bạn vẫn so ảnh với hàng trước khi đăng.
- Ngành có luật quảng cáo riêng: bài nên qua người phụ trách pháp lý trước khi đăng.
- Chỉ chạy trên Windows: guardrail gọi Python bằng lệnh `py`, chỉ Windows có. Không chạy trên Codex.
- Guardrail là lưới, không phải ổ khoá: lệnh viết vòng vẫn có thể lọt qua. Cổng cuối là hộp Claude Code hỏi bạn có cho phép một lệnh lạ hay không. Chỉ bấm cho phép lệnh bạn hiểu nó làm gì.

## Khi bạn cần nhiều hơn bài đăng

Bản Miễn phí viết bài và dựng shop trên sàn. Bản Trọn bộ chạy cả doanh nghiệp: thêm sáu phòng ban AI đã gắn sẵn công cụ (Web, Video đọc bằng giọng bạn, YouTube, SEO/GEO, Phễu với chatbot, Khách hàng), Onboarding Agent sửa luật cả bộ theo ngành bạn, và bốn quy trình để các phòng chuyền việc cho nhau bằng một lệnh.

Với shop trên sàn, Bản Trọn bộ thêm phần vận hành sau khi shop chạy:
- Báo cáo tuần và lãi từng đơn từ file xuất của Shopee, TikTok Shop. File thiếu cột thì máy dừng và nói thiếu cột nào.
- Câu trả lời khách, trả lời đánh giá, xử lý trả hàng theo giọng của shop.
- Lịch khuyến mãi và quảng cáo: máy tính còn lãi không trước khi đề xuất giảm giá hay voucher, chặn giá gạch chưa từng bán thật.
- Kịch bản livestream, tiêu chí chọn người làm tiếp thị liên kết TikTok, thư mời soạn sẵn để bạn tự gửi.
- Đọc số qua API chỉ đọc của sàn, khi shop bạn đã tự đăng ký được tài khoản đối tác với sàn. Shop nhỏ thường chưa đủ điều kiện; dùng file xuất thì báo cáo ra y như vậy.

| | Miễn phí | Trọn bộ |
|---|---|---|
| Đội lõi: AI Agent điều phối, chuyên môn, kiểm định, guardrail, brief giao việc, bộ nhớ phòng ban, bảng điều khiển | ✓ | ✓ |
| Phòng Nội dung & Social, luật 18 ngành | ✓ | ✓, thêm bài cho bốn kênh |
| Phòng Văn phòng | ✓ | ✓ |
| Shop trên sàn: hồ sơ shop, bài hai sàn, bộ ảnh từ ảnh chụp thật, kịch bản video | ✓ | ✓, chạy một lệnh, có hỏi bạn trước |
| Shop trên sàn: video dọc từ clip bạn quay, trang tổng kết để chép chữ, tải ảnh | — | ✓ |
| Vận hành shop trên sàn: báo cáo tuần và lãi từng đơn, trả lời khách, khuyến mãi có tính lãi, livestream và tiếp thị liên kết TikTok | — | ✓ |
| Nạp hồ sơ | 8 câu | Onboarding Agent 11 câu, sửa luật từng phòng |
| Web, Video giọng bạn, YouTube, SEO/GEO, Phễu, Khách hàng | — | ✓ |
| Bốn quy trình liên phòng (Dựng thương hiệu, Ra mắt sản phẩm, Khách mới hỏi, Dựng shop trên sàn), chạy một lệnh, có bước hỏi bạn trước, máy bàn giao | — | ✓ |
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

**Có tự đăng sản phẩm lên Shopee, TikTok Shop không?**
Không. Máy soạn chữ và ghép ảnh; bạn đăng ký người bán, nộp giấy tờ, đăng sản phẩm, đặt giá trong trang người bán của sàn. Bộ không đăng nhập trang người bán thay bạn.

**Ảnh sản phẩm có phải AI vẽ không?**
Không. Mọi tấm làm từ ảnh bạn chụp; máy chỉ sửa nhẹ, cắt khung, tách nền nếu ảnh nền trơn, rồi vẽ chữ. Bộ không làm chứng nhận, số đã bán hay số sao giả lên ảnh.

**Dùng xong có chắc bán được nhiều hơn?**
Không ai hứa được. Bộ giúp bài đúng luật và đúng giọng; bán được hay không là ở cách bạn dùng.

**Ai làm ra bộ này?**
Người làm bộ: Châu Minh Quốc (Sạp Số), ở TP.HCM. Số Zalo ghi ở trang Bản Trọn bộ: https://sapso.vn/mot-nguoi-mot-doi/

## Giấy phép

Bản Miễn phí Một Người Một Đội (Crew of One) theo giấy phép **MIT** (xem `LICENSE`): dùng, sửa, chia sẻ đều được, kể cả cho việc kinh doanh, miễn giữ dòng bản quyền và giấy phép. Bản Trọn bộ có giấy phép riêng.

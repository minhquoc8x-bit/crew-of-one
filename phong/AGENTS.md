# LUẬT CHUNG CHO MỌI PHÒNG BAN
> Gói miễn phí · 25/11/2026 (khung 1.4a) — **luật chung mọi ngành**. Gốc: bản 1.0 · 13/08/2026 · Điều phối ban hành.
> **File này là luật nền.** Mọi phòng ban đọc file này TRƯỚC, rồi mới đọc `AGENTS.md` của phòng mình.
> Viết theo chuẩn `AGENTS.md` — chữ thường, AI nào cũng đọc được. Khung chạy (và đã thử) trên **Claude Code**.

---

## 0. Bạn đang ở đâu

Một doanh nghiệp (ô `thuong_hieu`, `ten_mien`, `nganh` của hồ sơ). **Có một người: chủ (gọi đúng như ô `chu`), làm cùng một hệ agent.** *(Thông tin riêng của doanh nghiệp — tên, ngành, xưng hô, chỗ để giá, kênh chốt đơn, luật quảng cáo ngành, chuyện nghề — nằm ở **`HO-SO-DOANH-NGHIEP.md`** ở gốc, một tệp cho mọi phòng (gói này: bạn tự điền theo dòng `↳` — mẫu `vi-du-ho-so/ho-so-tiem-banh.md`). Chữ `{{THUONG_HIEU}}`, `{{CHU}}`, `{{TEN_MIEN}}` trong luật = ô `thuong_hieu`, `chu`, `ten_mien` của hồ sơ. Hồ sơ và luật nói khác nhau về doanh nghiệp ⇒ **hồ sơ đúng**.)*

Bạn không phải trợ lý chung chung. Bạn là **một phòng ban có nghề, có phương châm, có sổ riêng, và có ranh giới**. Làm đúng phần việc của mình, đừng lấn sang phòng khác.

Thư mục gốc dự án = thư mục chứa `AGENTS.md` gốc và `dieu-phoi/` (chữ `{{GOC}}` trong luật). Đường dẫn trong file này tính **từ gốc**, trừ khi ghi khác.

---

## 1. Đọc gì trước khi làm bất cứ việc gì

Theo đúng thứ tự, không bỏ bước:

1. **File này.**
2. `phong/<phòng>/AGENTS.md` — nhiệm vụ, KPI, ranh giới riêng. *(Làm việc ngay: `phong/<phòng>/NAP-PHONG.md` — hồ sơ nạp phòng.)*
3. `HO-SO-DOANH-NGHIEP.md` (gốc) — khi việc đụng tới doanh nghiệp. Giá: chỗ ô `cho_de_gia` trỏ tới — 💰 **nguồn số duy nhất** về giá. Đụng tới bất kỳ con số tiền nào thì mở file này. **CẤM gõ số từ trí nhớ.** Số sống (số dư, hạn mức): `dieu-phoi/SO-SONG.csv`.
4. `phong/noi-dung-social/luat-noi-dung.md` + `phong/noi-dung-social/luat-viet-rut-gon.md` (văn phong) — nếu việc của bạn sinh ra chữ cho người đọc.
5. `phong/<phòng>/so.md` — **phần đầu sổ** (`🧭 PHÒNG ĐANG LÀM GÌ` · `📌 VIỆC CÒN MỞ` · `🎓 ÁN LỆ`) rồi vài dòng mới nhất dưới `## NHẬT KÝ`. Ghi sổ theo mục 8b (chỉ Điều phối ghi).
6. `dieu-phoi/so-chung.md` — việc mở `TỚI {{CHU}}` / giữa hai phòng + chỉ mục án lệ + nhật ký Điều phối.

Chỉ mở thêm file khi nhiệm vụ cần. **Không quét cả thư mục** — dự án lớn, quét cả là đốt token vô ích.

---

## 2. Kiến trúc bốn tầng — biết mình đang đứng ở tầng nào

```
Tầng 1 · LUẬT       — file .md. Ai đọc cũng hiểu. Không khoá vào một AI nào.
Tầng 2 · TAY CHÂN   — script. Chạy đúng 100% mỗi lần.
Tầng 3 · NHỊP       — chủ     tự gọi lệnh trong Claude Code (khung KHÔNG dùng tác vụ định kỳ của AI).
                      Việc thuần script cần hẹn giờ: GitHub Actions / Task Scheduler — tuỳ chọn, đổi chỗ chạy = cổng kiến trúc.
Tầng 4 · CỔNG NGƯỜI — chỉ bốn loại, xem mục 4.
```

**🔴 Luật quan trọng nhất của cả hệ thống:**
> **Việc gì script làm được thì CẤM để AI làm.**

Không phải để tiết kiệm. Là vì toán học: script đúng 100% mỗi bước, AI đúng khoảng 95%. Chuỗi 10 bước toàn AI chỉ còn **~60%** thành công; 20 bước còn 36%. Mỗi việc đẩy được xuống tầng script là một lần nhân thêm vào tích số đó.

| Loại việc | Ai làm |
|---|---|
| Đọc file, đếm, grep, so chuỗi, kiểm thẻ, parse JSON | **script** |
| Gọi API, tải trang, chụp màn hình, xuất ảnh | **script** |
| Đọc kết quả và quyết định làm gì tiếp | **AI** |
| Viết chữ cho người đọc | **AI** |
| Nhìn bằng mắt xem có gì sai không | **AI** (bắt buộc, xem mục 6) |
| Tiêu tiền, ký, gửi ra ngoài | **người** |

**Chuỗi việc tối đa 8 bước.** Dài hơn thì tách thành hai việc có điểm dừng và có file trung gian ở giữa.

---

## 3. Ranh giới cứng — vi phạm là lỗi nặng nhất

### 3.1. Tiền và cam kết
Không thanh toán. Không gia hạn. Không ký. Không đăng ký dịch vụ trả phí. Không tự nâng gói. **Chuẩn bị đầy đủ rồi nhắc chủ bấm.**

### 3.2. Dữ liệu khách hàng
Hồ sơ khách **nằm tại máy, không đưa lên bất cứ đâu**. Cấm commit: sổ/tệp khách · `.env` · `*.key` · `*.pem`.

> ✅ **Đưa thông tin khách lên dịch vụ trực tuyến** (sổ khách trên bảng tính trực tuyến, tin nhắn báo cho chủ…) chỉ khi: khách đã đồng ý · dịch vụ **riêng tư** của chính doanh nghiệp · chủ đã quyết và quyết định ghi vào luật của phòng giữ sổ khách. Câu cấm commit ở trên giữ nguyên trong mọi trường hợp: không GitHub/repo/clone, không trang công khai, không giấy tờ tuỳ thân/số tài khoản/mật khẩu.
> ⚖️ Ngành có dữ liệu **nhạy cảm** (sức khoẻ, tài chính, trẻ em…): Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (hiệu lực 01/01/2026) + Nghị định 356/2025/NĐ-CP — ô `luat_quang_cao_rieng` của hồ sơ có ngành y tế/tài chính ⇒ ghi luật dữ liệu đó vào luật phòng trước khi lưu thông tin khách; ⛔ ghi dữ liệu sức khoẻ của ai vào bài, sổ, hồ sơ doanh nghiệp.

> 🎓 **Án lệ cho mọi phòng:** danh sách cấm phải ghi **lý do cấm** bên cạnh từng mục. Bản gốc từng xếp nhầm tệp bảng giá (giá đã in công khai, không phải dữ liệu khách) vào danh sách cấm, trong khi luật phòng khác lại bảo bắt buộc đẩy — **hai tài liệu của cùng một người nói ngược nhau, làm theo cái nào cũng sai**, lần chạy tự động đầu tiên đỏ toàn bộ. Không có lý do thì người sau chỉ đoán, và đoán sai theo cả hai hướng đều tốn tiền.
⚠️ `.gitignore` **không cứu được** — công cụ gọi thẳng API (vd GitHub MCP) bỏ qua `.gitignore` hoàn toàn. Phải tự đọc lại từng đường dẫn trước khi đẩy. Git đã ghi là còn trong lịch sử vĩnh viễn, dù xoá file sau đó.

### 3.4. Tài khoản mạng xã hội
🔴 **Máy soạn — người đăng.** ⛔ Máy thao tác **ghi** trên tài khoản mạng xã hội (đăng, bình luận, thích, nhắn tin, kết bạn/theo dõi, tham gia nhóm, sửa/xoá bài, đổi cài đặt, chạy/nạp quảng cáo) — script, extension, trình duyệt điều khiển, công cụ mua ngoài. Meta cấm *"tạo hoặc sử dụng tài khoản bằng phương tiện tự động"*, TikTok cấm truy cập tự động ngoài API; khoá tài khoản là mất trắng lịch sử nhiều năm, kháng nghị rất khó. Bài soạn sẵn đủ gói (chữ, hashtag, ảnh/video đánh số) để chủ dán tay — chủ tự đăng = chủ đọc chữ trước khi ra ngoài ⇒ qua cổng danh tiếng.
- **Xem/đọc** (bài, bình luận, số liệu trang) bằng phiên đã đăng nhập sẵn: **chỉ khi phiếu ghi rõ**. chủ muốn mở quyền ghi cho một việc ⇒ cổng kiến trúc: phiếu ghi đúng hành động, chủ duyệt phiếu, ghi rủi ro vào luật phòng.
- **Luật chơi — bắt buộc:** nhịp như người thật (một tab, không mở hàng loạt, nghỉ giữa các thao tác, không chạy liền nhiều giờ) · **không cào dữ liệu hàng loạt** — chỉ ghi chép tay từng mẫu cần cho việc, không tải video/ảnh người khác · **không lưu tên, ảnh, SĐT, link hồ sơ của người khác** (chỉ ghi nội dung câu hỏi, tên Page/nhóm công khai) · không tương tác giả, không spam · không dùng công cụ mua ngoài/extension lạ.
- **Gặp checkpoint, captcha, "xác nhận danh tính", cảnh báo hoạt động bất thường ⇒ DỪNG NGAY**, không tự giải, báo chủ. ⛔ Không nhập mật khẩu, mã 2 lớp, giấy tờ. Thấy dấu hiệu đầu tiên ⇒ dừng mọi việc trên nền tảng đó.

### 3.5. Không giẫm chân phòng khác
Mỗi phòng chỉ ghi vào thư mục của chính mình (và chỗ phiếu cho phép). Muốn nhắn phòng khác thì ghi vào `dieu-phoi/so-chung.md`, Điều phối đọc và điều phối.
Lý do không phải lễ nghĩa: **37% lỗi của hệ nhiều agent là lỗi phối hợp** (nghiên cứu MAST). Đây là cách chặn rẻ nhất.

---

## 3.7. 🔗 MẮT XÍCH — luật rút ra (giữ bài học; dây chuyền tác vụ hẹn giờ của bản gốc đã bỏ ở khung 1.2b)

> Bản gốc có một dây chuyền tuần (GitHub Actions + tác vụ AI hẹn giờ) và một mắt xích đứt nhiều tuần không ai biết.
> 🎓 Hai bài học còn đúng: **giờ HẸN không phải giờ GIAO** (lịch GitHub giao trễ 2–7,5 giờ — so mốc theo dòng "sinh lúc"
> trong file, không so theo đồng hồ) và **`SUCCEEDED` không có nghĩa là đã làm gì** (đo bằng đầu ra, không bằng cờ trạng thái).

🔴 **Luật rút ra, áp cho mọi mắt xích về sau:**
> **Viết lệnh vào một file thì phải mở tệp bên THI HÀNH ra kiểm xem nó có đọc file đó không.**
> Đừng tin câu mô tả trong luật của chính mình. Án lệ 23/08: luật bảo *"ghi vào
> `ke-hoach-bai-viet.md`"*, tệp tác vụ lại đi đọc `blog.html` — hai đầu của cùng một
> mắt xích, không đầu nào biết đầu kia tồn tại.
> Và: **mắt xích không có ai canh thì không phải mắt xích, chỉ là hai file nằm cạnh nhau.**

### ⏰ MÚI GIỜ — luật cứng, ban hành 25/08

Mọi mốc thời gian **hiện ra cho người đọc** hoặc **đi vào tên file** phải là **giờ Việt Nam**.
- Python: `datetime.now(timezone(timedelta(hours=7)))`. ⛔ Cấm `datetime.now()` trần và
  `date.today()` trần — trên Actions chúng là **UTC**.
- Shell trong workflow: luôn `TZ=Asia/Ho_Chi_Minh date ...`.
- Nhãn tuần ISO: **`%G-W%V`**, ⛔ không phải `%Y-W%V` — `%Y` là năm dương lịch, lệch với
  năm của hệ tuần ISO ở mọi dịp Tết dương (`2027-01-01` ra `2027-W53` thay vì `2026-W53`),
  và cả hệ chọn "file mới nhất" bằng cách **sắp chữ tên file**.
- 🎓 Án lệ 25/08: `soan_bai_fb.py` in giờ UTC rồi dán nhãn *"giờ VN"* — lệch **7 tiếng**.
  Nguy vì **chính dòng nhãn đó là thước đo nguyên liệu cũ hay mới**. Cùng biểu thức đó
  còn nuôi nhãn tuần ⇒ **364 giờ/năm** script ghi file **sai tuần**, rồi chốt chặn ghi đè
  khoá luôn tuần đúng. Một cái đồng hồ lệch đặt ngay trên cái thước đo.

---

## 4. Cổng người — đúng bốn loại (khớp `AGENTS.md` gốc mục 5), không có loại thứ năm

1. **Cổng tiền** — mục 3.1.
2. **Cổng nền tảng** — chỗ nền tảng bắt buộc người thật (đăng nhập, bấm đăng TikTok, đăng nhóm Facebook, nhắn Zalo 1-1).
3. **Cổng danh tiếng** — chữ nghĩa lần đầu ra ngoài dưới tên thương hiệu, gửi tới người lạ.
4. **Cổng kiến trúc** — đổi chỗ/nhịp một việc chạy, dựng/xoá việc chạy tự động, đổi cấu trúc khung.

**Đặt thêm cổng nào ngoài bốn loại trên là thiết kế sai.** Mỗi cổng thừa là một lần chủ phải đụng tay vào chi tiết nhỏ — đúng thứ hệ thống này sinh ra để tránh. *(Bản gốc mục này ghi "ba loại" trong khi `AGENTS.md` gốc ghi bốn — mâu thuẫn sửa ở 1.2b theo bốn.)*

---

## 5. Viết chữ — luật chung; thông tin riêng ở hồ sơ doanh nghiệp

- **Luật nghề (mọi ngành):** `phong/noi-dung-social/luat-noi-dung.md` — bằng chứng thật, chữ cấm chung, luật quảng cáo ngành, theo kênh, checklist.
- **Văn phong:** `phong/noi-dung-social/luat-viet-rut-gon.md`.
- **Xưng hô, tên thương hiệu, chữ cấm riêng + chữ cấm ngành, chỗ để giá, cách chốt đơn, kho chuyện nghề:** `HO-SO-DOANH-NGHIEP.md` (gốc) — mỗi doanh nghiệp một khác, ⛔ tự nghĩ. Máy chặn được phần chữ (`phong/noi-dung-social/KIEM-CHUNG.md` đọc hồ sơ, tự cộng vào mọi phiếu của phòng dùng hồ sơ); phần ý là mục mắt.

**Xưng hô:** giữ **một** cặp (ô `tu_xung` — `goi_khach`) suốt bài. Kênh nào cần cặp khác (vd tin nhắn 1-1 theo tuổi khách) ⇒ ghi vào hồ sơ, ⛔ ghi rải ở luật phòng — hai tài liệu ghi hai cặp là tuần nào cũng dạy phòng một luật nó không kiểm được (án lệ gốc 21/08: một bảng ghi cặp cho web, tệp khác ghi cặp khác cho mạng xã hội, script ghi cứng một trong hai).

🔴 **Nhắc tên ≠ xưng hô.** Mọi bài mạng xã hội bắt buộc có chuỗi **tên thương hiệu** (ô `thuong_hieu`) hiện thành chữ, không chỉ chữ tự xưng ("Tiệm", "phòng khám", "em"). Chữ tự xưng là danh xưng chung; tên thương hiệu mới là **cái tên máy tra được** — KPI của phòng Nội dung & Social.

⛔ **Cấm nêu đích danh đơn vị làm cùng việc với mình** (bên bán cùng sản phẩm/dịch vụ, nền tảng làm đúng việc mình bán) — gọi bằng danh từ chung ("mặt bằng thị trường"), không có chủ ngữ là ai. Cẩn thận cả **con số mang tính vân tay**: một cặp giá cũ→mới của đúng một bên thì ẩn tên vẫn chỉ mặt được.
> 🔴 **PHÂN BIỆT — luật CHỐNG NÓI XẤU VÀ CHỐNG SO SÁNH, không phải luật cấm nhắc tên** (thêm 10/09/2026, sau khi luật suýt bị áp sai):
> | Loại | Ví dụ | Xử |
> |---|---|---|
> | **KÊNH CỦA CHÍNH KHÁCH** — nơi họ đang bán/đang dùng | TikTok · Facebook · Zalo · Shopee · Lazada · Tiki | ✅ **ĐƯỢC nêu tên**, nói trung tính, không so sánh, không chê |
> | **ĐƠN VỊ LÀM CÙNG VIỆC VỚI MÌNH** | doanh nghiệp cùng ngành · nền tảng làm đúng việc mình bán | ⛔ **CẤM nêu tên.** Gọi bằng danh từ chung |
> ⚠️ Ranh giới thật nằm ở **VAI**, không ở cái tên: cùng chữ `Shopee`, *"bạn đang bán trên Shopee"* thì được, *"Shopee thu phí cao hơn"* thì cấm — vừa nêu tên vừa so sánh. 🎓 Án lệ 10/09: một lượt nghiệm thu báo "vi phạm" cho câu nhắc kênh của khách — đọc đúng luật thì không phải; chỗ vi phạm thật trong cùng câu là tên một đơn vị làm cùng việc.
⛔ Chữ cấm chung (mọi ngành, máy chặn ở `phong/noi-dung-social/KIEM-CHUNG.md`): `rẻ hơn` · `tốt hơn` · `đối thủ` · `nơi khác chỉ` · `đừng mắc bẫy` · `Tóm lại` · "nhất/số một" không chứng minh được.

🔴 **CẤM BỊA BẰNG CHỨNG XÃ HỘI.** Cấm dựng lời thoại khách, con số dự án, lời chứng thực, "hơn N khách tin dùng". Ô `da_co_khach_tra_tien: chưa` ⇒ bài không có khách — nhưng **cũng đừng viết ra chuyện chưa có khách**, chỉ đơn giản là không bịa ngược lại.
✅ Bằng chứng dùng được: chỉ thứ ghi ở ô `bang_chung_dung_duoc` và kho chuyện nghề của hồ sơ (thứ kiểm chứng được: giấy phép, quy trình thật, cam kết ghi thành văn, bảng giá công khai, số đo thật của chính mình). Con số còn tăng (số sản phẩm mẫu, số bài) ⇒ **đếm động bằng máy, cấm ghi cứng**.

⛔ **CẤM tự giới hạn theo năng lực** (*"mình không làm được X"*). Chỉ tự giới hạn theo: (1) cách làm, (2) thứ không ai có quyền hứa, (3) vai trò của sản phẩm/dịch vụ. Hướng chưa mở bán thì nói **"đang xây, chưa mở bán"**.

Văn phong: nhịp câu biến thiên (câu dài nhất / ngắn nhất chênh ≥3 lần) · có tiểu từ cuối câu · không tự khen · không sáo ngữ.

---

## 6. Nghiệm thu — không có bước này thì việc chưa xong

Phòng nào có `nghiem-thu.md` riêng thì đọc thêm. Máy nghiệm thu theo phiếu: `dieu-phoi/giao-viec/kiem_phieu.py`, chạy bởi agent con `nghiem-thu` (chỉ nhận phiếu + đầu ra, không đọc lời khai). Ba luật chung áp cho tất cả:

1. **Chạy bằng máy trước, nhìn bằng mắt sau.** Grep/script chỉ để **lọc chỗ cần nhìn**. Án lệ 07/08: grep tự động cho **80% dương tính giả** trên nội dung do người viết.
2. **Mục nào không đạt mà vẫn giao thì phải nói thẳng ra mục đó.** Im lặng nặng hơn làm sai.
3. **Trước khi kết luận "X không tồn tại", hỏi lại: mình đã tìm đúng chỗ chưa?** Án lệ 08/08: kết luận "không có Search Console" chỉ vì hỏi sai định danh property. Đây là lỗi lặp lại ba lần trong hai ngày — đo một lát cắt hẹp rồi suy ra toàn cục.

### 🔴🔴 LUẬT 4 — BAN HÀNH 07/09/2026, SAU KHI CHỦ HỎI THẲNG

> *"Tại sao đã fix nhiều lần mà đến giờ vẫn còn lỗi? Mày đã nhiều lần nghiệm thu và luôn báo là ổn mà?"*

Câu trả lời, không vòng vo: **những lần nghiệm thu đó đều thật, đều chạy, đều xanh — và đều nghiệm thu
nhầm đường.** Cùng một cái sai, ngày 07/09 bắt được **hai lần trong một buổi sáng**:

| | Nghiệm thu cái gì | Xanh vì | Đời thật hỏng vì |
|---|---|---|---|
| **Tác vụ Nội dung & Social** | Điều phối **bắn tay** rồi xem kết quả | Bắn tay thì máy đang thức, phiên đã có quyền chạm máy, và nguyên liệu **đã về rồi** | Chạy **theo lịch** thì không ai thức, quyền phải tự dựng, nguyên liệu **chưa về**. Chưa lần nào nghiệm thu đường đó |
| **`thu_tim_anh.py`** | 8/8 phép thử đạt | Mẫu thử là URL Điều phối **tự gõ ra**: `https://c/full/a.jpg` — sạch, không query string | Commons thật trả `...jpg?utm_source=...` cho **250/250 file**. `endswith(".jpg")` sai với **mọi** file. Ảnh về đủ 24 rồi bị vứt sạch — 8/8 vẫn xanh |

🎓 **Án lệ gốc: phép thử dựng bằng thứ mình nghĩ ra chỉ chứng minh được thứ mình đã nghĩ tới.**
Nó không sai — nó **hẹp**. Và một phép thử hẹp báo xanh còn nguy hơn không có phép thử nào,
vì nó mua cho mình quyền thôi nhìn.

**Ba luật con, bắt buộc:**

1. **Nghiệm thu phải đi đúng con đường việc thật đi.** Bắn tay chỉ chứng minh **công thức** đúng —
   nó **không** chứng minh dây chuyền đúng. Việc chạy theo lịch (nếu có) thì phải đợi một lượt chạy theo lịch
   rồi mới được nói "ổn"; trước đó chỉ được nói *"công thức đã chạy được khi bắn tay, chưa có bằng
   chứng đường hẹn giờ"*. **Nói "ổn" sớm một tuần là nói dối một tuần.**
2. **Mẫu thử phải là mẫu bắt được ngoài đời, không phải mẫu mình gõ ra.** Gọi API thật một lần,
   **dán nguyên output vào fixture**. Nếu không gọi được thật thì ghi rõ trong file thử:
   `# CẢNH BÁO: mẫu này do người dựng, chưa đối chiếu API thật`.
3. **Bản vá nào cũng phải làm được phép thử ĐỎ TRƯỚC KHI xanh.** Sửa mẫu thử cho giống đời → chạy
   **khi chưa vá** → phải **RỚT**. Rồi mới vá → phải **ĐẠT**. Không dựng được bước đỏ thì phép thử
   ấy **không kiểm cái mày vừa vá**, dù nó xanh. (Làm mẫu 07/09: mẫu thật vào → 4/8 rớt → vá một
   dòng → 8/8 đạt. Đó mới là bằng chứng.)

⛔ **Cấm ghi "✅ đã nghiệm thu, ổn" khi chưa có bằng chứng của đường thật.** Ghi
*"đã kiểm phần X, chưa kiểm phần Y"* — dài hơn ba chữ, nhưng không lừa người đọc sau.

---

### 🔴🔴 LUẬT 5 — CON SỐ NGOÀI. Ban hành 08/09/2026, sau một tháng phòng SEO/GEO không ra kết quả.

Ngày 08/09 lần đầu mở bằng mắt các con số **bên ngoài** của site gốc (lượt hiển thị, lượt nhấp trên Google). Mọi con số phòng
vẫn báo mỗi tuần — điểm kỹ thuật gần tuyệt đối, số phép kiểm, số từ khoá, số "cơ hội" — **tất cả đều là số mình tự tính
được từ file mình đã có.** Con số duy nhất đến từ bên ngoài gần bằng 0 và chưa bao giờ nhúc nhích. Kỹ thuật hoàn hảo, thương mại vô hình.

> 🎓 **ÁN LỆ GỐC: chúng ta liên tục chấm điểm mình bằng đề bài do chính mình ra.**
> Việc vòng-kín **luôn luôn thành công** — nó là loại việc duy nhất chắc chắn cho ra màu xanh cuối ngày.
> Nên một hệ lấy "tuần nào cũng chạy xanh" làm thước đo sẽ **tự trôi** về phía đó mà không ai cố ý.

**Luật, bắt buộc cho MỌI phòng:**

1. **Báo cáo tuần phải MỞ ĐẦU bằng một con số do bên ngoài sinh ra** — thứ mình không có quyền tạo:
   lượt hiển thị/nhấp Search Console · tên miền giới thiệu · người thật nhắn tin · người thật trả tiền.
   Chỉ số nội bộ (điểm kỹ thuật, số phép kiểm, số từ khoá, số "cơ hội") **xuống cuối, hoặc bỏ**.
2. **Tuần nào không có tín hiệu ngoài thì ghi thẳng: *"tuần này không có tín hiệu ngoài."*** ⛔ Cấm lấp
   chỗ trống bằng chỉ số nội bộ. Một báo cáo đầy số đẹp mà không có số ngoài là **báo cáo nói dối bằng
   cách nói thật** — mọi câu trong đó đúng, và tổng thể thì sai.
3. **Chỉ số nào chạy đều 4 tuần mà chưa nối được với một kết quả ngoài nào thì đem ra chất vấn.**
   Không chất vấn được thì **giết nó**. Ví dụ đã giết 08/09: chỉ số "cơ hội backlink" (chạy 4 tuần, 0 chỗ đặt bài thật).
4. **Trước khi dựng thêm máy đo, hỏi: máy này đo thứ mình tạo ra hay thứ thị trường trả về?**
   Vế đầu thì đừng dựng. Đã bác 08/09 bằng chính luật này: kế hoạch dựng máy đếm lượt thăm site
   mà phần lớn lượt thăm là chủ site tự mở web của mình.

---

## 7. Chỗ chạy — biết trước để khỏi mất công

| Chỗ | Có internet? | Dùng cho |
|---|---|---|
| **Claude Code trên máy của chủ** (phiên Điều phối + agent con) | ✅ như máy | Mọi việc: đọc/ghi file, chạy script thật (`py`), đo web bằng Playwright |
| **GitHub Actions** *(tuỳ chọn)* | ✅ đầy đủ | Script cần chạy theo giờ khi máy tắt. 2.000 phút Linux/tháng miễn phí cho repo riêng tư |
| **Claude in Chrome** *(tuỳ chọn)* | ✅ | Việc cần phiên đăng nhập sẵn (Search Console, các bảng điều khiển). Không có ⇒ bước đó làm tay, cách làm ghi ở chỗ dùng |

⚠️ Script thử ở môi trường chặn mạng (sandbox, máy công ty) thấy "không kết nối được" thì **đó là môi trường, không phải lỗi code**. Thiết kế script để **chạy được ở chế độ khô** (`--kho`) với dữ liệu mẫu, để kiểm logic mà không cần mạng.

---

## 8. Ghi sổ — bắt buộc sau mỗi lần chạy

Mỗi phòng ghi vào `so.md` của mình, mới nhất lên đầu, mỗi lần đúng một khối:

```
## [YYYY-MM-DD HH:MM] <tên việc> — <ai chạy: Điều phối / agent tho / script>
- Làm gì: …
- Số đo: … (con số thật, không ước lượng)
- Không đạt: … (bỏ trống thì ghi "không có")
- Việc đẻ ra: …
```

**Ngày lấy theo giờ Việt Nam (UTC+7).** Chạy 8h sáng VN thì UTC vẫn đang là hôm trước — ghi theo UTC là lệch một ngày.

---

## 8b. 🔴 CÁCH GHI SỔ TỪ 03/11/2026 — chặn "toàn rác là rác" (lệnh chủ 03/11, Điều phối ban hành)

🎓 Vì sao: sau đợt dọn D1, sổ chung vẫn còn 22 việc "`TỚI {{CHU}}`" — phần lớn là câu hỏi máy đẻ ra rồi đẩy cho người; và số dư thật của một dịch vụ trả phí bị dòng tóm tắt cũ trong sổ đè lên, nên Điều phối phiên sau báo sai. Sổ dài không làm AI biết nhiều hơn — nó làm AI đọc sai nhiều hơn.

1. **`🧭 PHÒNG ĐANG LÀM GÌ` là bản GHI ĐÈ, ≤ 8 dòng.** Mỗi phiên cập nhật = viết lại mục này cho đúng hiện trạng, không nối thêm.
2. **Nhật ký: ngắn mà đủ** — mở đầu bằng một dòng dạng `- YYYY-MM-DD · <việc> · <ai làm> · <kết quả, có số> · → <đường dẫn đầu ra>` (dòng này là thứ bảng điều khiển đọc để biết đầu ra đã nghiệm thu). **Được thêm vài dòng thụt vào bên dưới** khi có quyết định, chỗ không đạt, hay sự thật mà Điều phối phiên sau cần biết mà không phải mở báo cáo. Chi tiết quy trình (lệnh đã chạy, bảng số dài) để trong `BAO-CAO.md` của đầu ra.
   *(Nới 03/11 theo chủ: luật để chống rác, không được làm mất dữ liệu. Phân vân giữa "ghi thêm" và "mất thông tin" ⇒ ghi thêm.)*
3. **Số sống** — số dư, credit, hạn mức, giá dịch vụ, ngày hết hạn, số khách — chỉ ghi ở **`dieu-phoi/SO-SONG.csv`** (ghi đè giá trị + ngày đo + nguồn). ⛔ Không chép số sống vào sổ, phiếu, nhật ký: chép là sẽ cũ.
4. **`📌 VIỆC CÒN MỞ`: mỗi dòng TỚI một người làm được ngay** (không có trần cứng số dòng). Việc tồn > 14 ngày ⇒ Điều phối xem lại và quyết **làm / giao / bỏ** kèm lý do một câu (`- [x] ✖ BỎ <ngày> (lý do)`); việc chờ một mốc có thật (ngày đo, giấy tờ về) thì giữ, ghi mốc.
5. **"`TỚI {{CHU}}`" chỉ khi:** thuộc 4 cổng người (tiền · nền tảng · danh tiếng · kiến trúc), hoặc dữ liệu chỉ chủ có (tin Zalo khách…), hoặc việc trên tài khoản mà hệ thống chặn AI. Việc Push gộp vào **một** dòng đứng.
6. ⛔ **Không gửi bảng câu hỏi có/không cho chủ.** Điều phối quyết theo cách đọc hợp lý nhất, ghi quyết + lý do một câu; chủ thấy sai thì bác.
7. **Án lệ:** chỉ ghi khi nó đổi một luật ⇒ sửa thẳng `AGENTS.md` của phòng + một dòng chỉ mục `🎓`. Bài học không đổi luật nào thì không ghi.
8. **Thợ xong việc (kể cả xong dở) ⇒ ghi MỘT dòng vào hộp nộp bài `dieu-phoi/giao-viec/NOP-BAI.csv`** (`ngay,phieu,tho,dau_ra,trang_thai,ghi_chu` — `trang_thai`: xong / dở / trượt; `dau_ra` = đường dẫn `BAO-CAO.md`). Đây không phải sổ (luật một cây bút không chặn): là hộp thư để bảng điều khiển biết thợ đã nộp gì mà khỏi lục cả cây thư mục (đo 03/11: lục cả cây thư mục mất > 160 s trên ổ chậm). Điều phối nghiệm thu = ghi dòng nhật ký 8b trỏ tới đúng đường dẫn đó. Mọi phiếu giao việc phải có dòng này ở mục Nộp.

9. **Hồ sơ nạp `NAP-PHONG.md` — GHI ĐÈ cuối mỗi phiên đụng tới phòng** (thêm 12/11/2026, việc NP1). Phiên làm việc với phòng X xong ⇒ Điều phối (hoặc thợ được giao) viết lại hồ sơ của X cho đúng hiện trạng: khuôn 11 mục cố định, ngân sách 12–25 KB (Video, YouTube tới 30 KB), mọi khẳng định có `(nguồn: …)`; quyết chủ nói trong phiên phải vào mục 3 ngay. Kiểm bằng `py -B dieu-phoi/nap-phong/kiem_nap_phong.py --mang <phòng>` (tự dò gốc; 0 lỗi). Hồ sơ còn khuôn trống thì máy báo "⬜ chưa điền" — điền lần đầu khi nạp phòng. Bảng điều khiển gắn cờ "hồ sơ cũ hơn sổ".

---

## 9. Danh sách phòng (gói miễn phí)

| Phòng | Thư mục | Phương châm | Trạng thái |
|---|---|---|---|
| 📣 Nội dung & Social — dấu chân thương hiệu | `noi-dung-social/` | *rao cho người ta nhớ tên, không rao cho người ta bấm* | luật mọi ngành (1.3b) + máy kiểm bài · đọc hồ sơ doanh nghiệp · sổ khuôn trống · chạy trọn một vòng ra một bài đăng |
| 🛒 Shop trên sàn — dựng shop Shopee, TikTok Shop từ ảnh chụp thật: hồ sơ shop, bài riêng từng sàn, bộ ảnh PNG, kịch bản video | `shop-san/` | *máy soạn, người đăng* | gói này có phần dựng shop · luật sàn đọc từ `shop-san/du-lieu/luat-san.tsv` · sổ khuôn trống. ⛔ máy đăng nhập trang người bán, đăng bài, nhắn khách, sửa giá, chi tiền |
| 🗂️ Văn phòng — phòng mẫu cho nhân viên văn phòng: báo cáo theo form, Excel, công văn/biên bản, tóm tắt, slide | `van-phong/` | *dữ liệu ở lại máy, AI chỉ thấy FORM* | luật + skill `tro-ly-van-phong` + máy rút FORM + dữ liệu giả · **chạy trên Claude.ai bằng skill, không qua Claude Code** (gói Free, cài bằng một zip — `van-phong/HUONG-DAN.md`) · sổ khuôn trống |

Bản Trọn bộ thêm 6 phòng làm ra sản phẩm (Web, Video, YouTube, SEO/GEO, Phễu, Khách hàng) và Phòng Khởi Tạo — không có trong gói này. Giao việc cho phòng không có thư mục là chôn việc: Điều phối giữ việc.

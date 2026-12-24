# HỒ SƠ DOANH NGHIỆP — một tệp cho mọi phòng

> **Tệp này là chỗ DUY NHẤT ghi thông tin riêng của doanh nghiệp** (khung 1.4a · BH9). Luật các phòng (`phong/**`) chỉ có luật nghề, dùng cho mọi ngành. Chữ `{{THUONG_HIEU}}`, `{{CHU}}`, `{{TEN_MIEN}}` trong luật = ô `thuong_hieu`, `chu`, `ten_mien` dưới đây.
> **Ai điền:** Bản Trọn bộ — lệnh `/khoi-tao` (Onboarding Agent hỏi bạn một lượt rồi điền bằng máy). Bản Miễn phí — lệnh `/nap-du-lieu` (AI Agent điều phối hỏi một lượt rồi điền bằng máy nạp hồ sơ), hoặc chính bạn điền: thay từng `{{...}}` bằng thông tin thật, theo dòng `↳` ngay dưới. Cả hai bản: điền xong, **bước đồng bộ máy chấm** `phong/noi-dung-social/cong-cu/dong_bo_nganh.py <mã ngành> --ghi` chỉnh hai ô `chu_cam_nganh`, `cau_bat_buoc` theo luật ngành và ghi lại đã đổi gì ở `DONG-BO-MAY-CHAM.md`. Mẫu đã điền: `vi-du-ho-so/ho-so-tiem-banh.md` (chép mẫu thì phải sửa hết thành thật và xoá ô `la_ho_so_mau` — máy chặn hồ sơ còn là mẫu).
> **Máy đọc tệp này:** mỗi ô là một dòng `- khoá: giá trị` — giữ nguyên chữ `khoá` bên trái dấu `:`, chỉ sửa phần bên phải. Danh sách nhiều mục ngăn bằng ` · `. Kiểm: `py -B phong/noi-dung-social/cong-cu/ho_so.py`.
> **Ô chung** (mục 1–6, 8) — mọi phòng dùng hồ sơ đều đòi. **Ô riêng một phòng** nằm ở mục `## 7.x Riêng phòng `<phòng>`` — máy chỉ đòi khi giao việc cho đúng phòng đó.
> Còn ô `{{...}}` chưa điền ⇒ máy kiểm định (`dieu-phoi/giao-viec/kiem_phieu.py`) báo **TRƯỢT "hồ sơ chưa điền"** cho mọi việc của phòng dùng hồ sơ, và bài nào còn sót chữ `{{...}}` cũng TRƯỢT — kể cả `{{THUONG_HIEU}}` (bài mang chữ khuôn không đăng được).
> **Hồ sơ chạy thử** (doanh nghiệp hư cấu, dựng để thử/đo khung): thêm dòng `- chay_thu: có — <vì sao>`. Máy cho chạy nhưng đóng dấu "HỒ SƠ CHẠY THỬ"; bài ⛔ đăng. Khác **hồ sơ mẫu** (`la_ho_so_mau: có`, để xem cách điền) — máy chặn.
> ⛔ Không ghi vào đây: số điện thoại, email, số tài khoản, mật khẩu, tên khách thật, dữ liệu sức khoẻ của ai. Không bịa: ô nào chưa có thật thì ghi `chưa có`.

## 1. Doanh nghiệp
- thuong_hieu: {{THUONG_HIEU}}
  ↳ Tên khách gõ vào Google/Facebook để tìm bạn. Viết đúng như muốn hiện trong bài. Còn để `{{THUONG_HIEU}}` ⇒ máy coi là chưa điền (chạy thử thì đặt một tên hư cấu + ô `chay_thu`).
- chu: {{CHU}}
  ↳ Hệ thống gọi bạn (người chủ, người duyệt) là gì: "chị Lan", "anh Tâm", "chủ tiệm". Chỉ dùng trong luật và sổ, không ra bài đăng.
- nganh: {{NGANH}}
  ↳ Một dòng, nói như nói với khách: "tiệm bánh kem và bánh mì ngọt", "phòng khám nha khoa", "xưởng làm website".
- khu_vuc: {{KHU_VUC}}
  ↳ Bán ở đâu / giao tới đâu. Toàn quốc thì ghi "toàn quốc".
- ten_mien: {{TEN_MIEN}}
  ↳ Website/tên miền đang dùng (vd `tiembanh.vn`), hoặc `chưa có`.
- san_pham_dich_vu: {{SAN_PHAM_DICH_VU}}
  ↳ Ba–năm thứ chính, ngăn bằng ` · `. Chỉ thứ đang bán thật.
- khach_hang: {{KHACH_HANG}}
  ↳ Ai mua, họ đang khổ chuyện gì (bằng lời của họ, không phải lời marketing).
- khong_lam: {{KHONG_LAM}}
  ↳ Thứ bạn KHÔNG nhận / không bán. Dùng để bài dám nói "không" — một dấu hiệu người thật.
- nhan_dien: chưa có
  ↳ Nhận diện thương hiệu, một dòng: `màu #RRGGBB · chữ <tên phông> · logo <đường dẫn ảnh trong khung>` (vd `màu #C8553D · chữ Be Vietnam Pro · logo chưa có`). Mã màu lấy đúng mã trên logo/biển (hỏi người làm logo, hoặc dùng công cụ hút màu); có màu phụ thì `màu #C8553D, phụ #2B2D42`. Phòng Web và ảnh bìa/thumbnail dùng đúng mã này — máy `cong-cu/nhan_dien.py so` đo. Chưa biết mã ⇒ `chưa có` (⛔ ghi màu bằng chữ "đỏ cam": máy không so được).

## 2. Giọng nói với khách
- tu_xung: {{TU_XUNG}}
  ↳ Bài tự gọi mình là gì: "tiệm", "mình", "em", "tôi", "phòng khám", tên riêng… Chốt MỘT cách.
- goi_khach: {{GOI_KHACH}}
  ↳ Gọi người đọc là gì: "bạn", "anh chị", "mọi người"… Chốt MỘT cách.
- xung_ho_cam: {{XUNG_HO_CAM}}
  ↳ Cách xưng/gọi KHÔNG dùng (máy chặn), ngăn bằng ` · `, mỗi mục từ hai tiếng (`em` một mình khớp cả "thêm"). Ví dụ: `chúng tôi · quý khách · em gửi`. Không cấm gì thì ghi `không`.
- chu_cam_rieng: {{CHU_CAM_RIENG}}
  ↳ Chữ riêng của doanh nghiệp không được xuất hiện trong bài (máy chặn), ngăn bằng ` · `. Ví dụ: tên sản phẩm đã ngừng bán, lời hứa không giữ được ("giao trong 1 giờ"). Không có thì ghi `không`.
- vi_du_giong: chưa có
  ↳ Hai câu NÊN viết và hai câu KHÔNG NÊN viết, chép từ bài thật của bạn, ngăn bằng ` · `, ghi rõ `nên:` / `không nên:`. Người viết bài đọc ô này trước khi viết. Chưa có thì để `chưa có`. (ý lấy từ ai-business-skills, MIT — xem NGUON-BEN-THU-BA.md)

## 3. Bán
- cho_de_gia: {{CHO_DE_GIA}}
  ↳ Giá nằm ở đâu (đường dẫn tệp bảng giá trong khung, hoặc "không đăng giá trên bài"). Bài chỉ được ghi số tiền chép từ chỗ này. Gõ số từ trí nhớ là cấm.
- kenh_chot_don: {{KENH_CHOT_DON}}
  ↳ Khách đọc xong thì làm gì: "nhắn Zalo", "gọi hotline trên Page", "đặt trên web"… (chỉ ghi cách, không ghi số).
- kenh_dang: {{KENH_DANG}}
  ↳ Kênh đang đăng, ngăn bằng ` · `: Facebook Page · TikTok · Zalo OA · Instagram · YouTube…
- loi_tu_choi_hay_gap: chưa có
  ↳ Ba câu khách hay nói khi chưa mua ("để em hỏi chồng", "bên kia rẻ hơn"…) và tiệm trả lời thế nào, mỗi câu một cặp `khách: … → tiệm: …`, ngăn bằng ` · `. Bài viết dựa vào đây để trả lời trước nỗi lo của khách. Chưa có thì để `chưa có`. (ý lấy từ ai-business-skills, MIT — xem NGUON-BEN-THU-BA.md)
- gia_gach: không
  ↳ Bạn có từng bán thật ở giá cao hơn rồi mới giảm không? `không` ⇒ máy chặn chữ "giá gốc", "giá gạch" trong bài. Có thì ghi `có: <giá cũ> bán thật từ <ngày>`. (mục 6a `luat-noi-dung.md`)

## 4. Luật ngành
- luat_quang_cao_rieng: {{LUAT_QUANG_CAO_RIENG}}
  ↳ Ngành bạn có luật quảng cáo riêng không? Ghi `không`, hoặc `có: <ngành> — <điều phải làm> (nguồn: <văn bản>, tra <ngày>)`. Y tế/nha khoa/thẩm mỹ, thuốc, thực phẩm bảo vệ sức khoẻ, mỹ phẩm, đồ uống có cồn, sữa cho trẻ nhỏ, tài chính/ngân hàng/bảo hiểm, giáo dục, bất động sản ⇒ gần như chắc chắn **có** — đọc `phong/noi-dung-social/luat-noi-dung.md` mục 6 trước khi điền.
- chu_cam_nganh: {{CHU_CAM_NGANH}}
  ↳ Chữ ngành bạn KHÔNG được dùng theo luật quảng cáo ngành (máy chặn), ngăn bằng ` · ` — lấy ở cột "chữ cấm" của bảng `luat-noi-dung.md` mục 6. Ngành không có luật riêng ⇒ `không`.
- cau_bat_buoc: {{CAU_BAT_BUOC}}
  ↳ Câu luật ngành bắt mọi quảng cáo PHẢI CÓ (vd câu khuyến cáo của thực phẩm bảo vệ sức khoẻ), chép nguyên văn từ dòng `cau_bat_buoc` của tệp `phong/noi-dung-social/nganh/<mã>.md`, nhiều câu ngăn bằng ` · `. Ngành không có ⇒ `không`. Điền xong chạy bước đồng bộ máy chấm: `py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py <mã> --ghi` — máy điền hai ô dưới và ghi lại đã đổi gì vào `DONG-BO-MAY-CHAM.md`.
- khuyen_cao: không
  ↳ MÁY ĐIỀN (bước đồng bộ ở trên) — đừng sửa tay. Chữ của KHỐI KHUYẾN CÁO: mỗi bài cần câu luật thì dán nguyên dòng `> **Khuyến cáo:** <ô này>` (bài mạng xã hội) hoặc `<p class="khuyen-cao"><strong>Khuyến cáo:</strong> <ô này></p>` (trang web). Câu luật đứng trong khối thì chữ cấm ngành trong câu (vd "chữa bệnh") không bị chặn oan; viết chữ đó ở chỗ khác trong bài ⇒ máy chặn. In sẵn dòng: `py -B phong/noi-dung-social/cong-cu/soi_khuyen_cao.py --dong`.
- khuyen_cao_khi: không
  ↳ MÁY ĐIỀN — bài nào phải mang khối: `mọi bài`, hoặc danh sách chữ (bài có một chữ đó mới phải mang). `không` = ngành không có câu bắt buộc.

## 5. Bằng chứng thật
- da_co_khach_tra_tien: {{DA_CO_KHACH_TRA_TIEN}}
  ↳ `chưa` hoặc `có`. Ghi `chưa` ⇒ bài cấm mọi chuyện khách, lời khách, số khách.
- bang_chung_dung_duoc: {{BANG_CHUNG_DUNG_DUOC}}
  ↳ Thứ kiểm chứng được mà bài được nhắc, ngăn bằng ` · `: giấy phép, năm mở tiệm, quy trình thật, số đo thật của chính bạn…

## 6. Kho chuyện nghề thật
> Mỗi dòng một chuyện **đã xảy ra**: ngày · chuyện gì · cái sai hoặc bài học. Chuyện hỏng quý hơn chuyện thành công — không ai bịa được, không ai chép được. Bài chỉ được kể chuyện có ở đây (hoặc phiếu giao việc đưa thêm). Chưa có chuyện nào thì xoá hai dòng dưới, ghi `- chua_co_chuyen: chưa có` và viết bài loại A/B.
- chuyen_1: {{CHUYEN_NGHE_1}}
- chuyen_2: {{CHUYEN_NGHE_2}}

## 7.1 Riêng phòng `noi-dung-social`
- nhip_dang: {{NHIP_DANG}}
  ↳ Mấy bài một tuần bạn theo kịp lâu dài. Ít mà đều hơn nhiều mà đứt.
- mua_vu: chưa có
  ↳ Hàng theo mùa và tháng có hàng, ngăn ` · ` (vd `chôm chôm tháng 5–8 · vải tháng 5–6`), hoặc `chưa có`. Lịch đăng chỉ chào bán hàng theo mùa trong các tháng ghi ở đây; `chưa có` thì lịch phải ghi rõ bài đó cần chủ xem mùa.
- nhan_ai: Ảnh minh hoạ tạo bằng AI
  ↳ Câu nhãn ghi vào bài khi bài dùng ảnh/video do AI tạo (Luật Trí tuệ nhân tạo 134/2025, Điều 11). Đổi chữ được, nhưng phải rõ là do AI tạo.

## 7.2 Riêng phòng `web` (Bản Trọn bộ — Bản Miễn phí không có phòng này, để nguyên)
- vai_web: tự làm
  ↳ `tự làm` = phòng Web dựng web cho chính doanh nghiệp này (mặc định). `nhận làm cho khách` = bạn BÁN dịch vụ làm web — phòng dựng nhiều web cho khách của bạn, bật luật chống trùng giữa các web (`phong/web/AGENTS.md` mục 3b).
- thu_muc_web: chưa có
  ↳ Thư mục chứa web trong khung (vd `websites/`) — phòng SEO/GEO soi tệp ở đây. Chưa có web thì để `chưa có`.

## 7.3 Riêng phòng `seo-geo` (Bản Trọn bộ)
- cau_khach_hay_hoi: chưa có
  ↳ 3–5 câu khách hay hỏi hoặc gõ Google trước khi tìm tới bạn, ngăn bằng ` · ` — bằng lời của khách (vd `trám răng có đau không · niềng răng mất bao lâu`). Là hạt giống cho `phong/seo-geo/cong-cu/tim_tu_khoa.py`; `chưa có` thì máy lấy ô `san_pham_dich_vu`.

## 7.4 Riêng phòng `video` (Bản Trọn bộ)
- giong_doc: câm
  ↳ Video có giọng đọc không, giọng của ai: `câm` (chữ trên hình, nhạc chọn trong thư viện nền tảng lúc đăng — mặc định) · `giọng chạy máy: <người đọc mẫu> — đã đồng ý` (VoxCPM2, cần card đồ hoạ) · `dịch vụ: ElevenLabs Starter trở lên` (gói Free CẤM dùng thương mại) · `người thật thu`. Clone giọng ai thì người đó phải đồng ý bằng văn bản. Chi phí: `cong-cu/phu-thuoc/CHI-PHI.md`.
- nguoi_tren_hinh: không
  ↳ Ai được lên hình: `không` (mặc định — chỉ tay, sản phẩm, màn hình, nơi làm việc không thấy mặt) · hoặc danh sách người ĐÃ ĐỒNG Ý, ngăn ` · ` (vd `chủ — đã đồng ý`). Khách, bệnh nhân, trẻ em lên hình ⇒ cần văn bản đồng ý từng người; ngành y: ⛔ dữ liệu sức khoẻ nhận ra được người.

## 7.5 Riêng phòng `youtube` (Bản Trọn bộ)
- ten_kenh: chưa có
  ↳ Tên kênh YouTube đúng như hiện trên YouTube, hoặc `chưa có` (phòng lập kế hoạch kênh mới).
- chu_de_kenh: chưa có
  ↳ Kênh nói về gì: 2–4 chủ đề ngăn ` · `, bằng lời người xem (vd `chăm răng tại nhà · hỏi đáp niềng răng`). Là hạt giống cho `phong/youtube/cong-cu/goi_y_youtube.py`; `chưa có` thì máy lấy câu khách hỏi + sản phẩm.
- nhip_dang_youtube: chưa có
  ↳ Mấy video một tháng bạn theo kịp lâu dài (vd `2 video dài + 4 Shorts một tháng`). Ít mà đều hơn nhiều mà đứt.

## 7.6 Riêng phòng `pheu` (Bản Trọn bộ)
- san_pham_mien_phi: chưa có
  ↳ Thứ miễn phí đang có THẬT để khách tự tìm tới (công cụ trên web, bài hướng dẫn, buổi tư vấn/kiểm tra đầu miễn phí…), ngăn ` · `, hoặc `chưa có`. Chatbot chỉ được nói "miễn phí" về đúng những thứ ghi ở đây.

## 7.7 Riêng phòng `khach-hang` (Bản Trọn bộ)
- bang_gia: không báo giá qua chatbot
  ↳ Danh mục gói/giá chatbot và tin trả lời ĐƯỢC nói, ngăn ` · `, mỗi mục `tên — giá — gồm gì` (vd `Lấy cao răng — 300.000đ — hai hàm, một lần`). Không muốn báo giá qua tin nhắn tự động ⇒ `không báo giá qua chatbot` (bot chỉ đường sang kênh chốt đơn). Chỉ giá đã chốt thật: số ở đây là số DUY NHẤT máy cho bot nói.
- khuyen_mai: không
  ↳ Khuyến mãi đang chạy THẬT kèm ngày hết (vd `giảm 10% lấy cao răng tới 31/12/2026`), hoặc `không`. `không` ⇒ máy chặn mọi câu bot hứa giảm giá, tặng, ưu đãi, "miễn phí" ngoài ô `san_pham_mien_phi`.
- gio_tra_loi: chưa có
  ↳ Khung giờ người thật trả lời tin (vd `8h–20h, thứ 2 tới thứ 7`). `chưa có` ⇒ bot không hứa giờ trả lời.
- bot_xin_so: không
  ↳ Chatbot có nút "Để lại số" không: `không` (mặc định — khách tự nhắn kênh chốt đơn) · `có` (bot hiện câu đồng ý trước, máy chủ chuyển một tin riêng cho chủ, không lưu). Ngành sức khoẻ: đọc luật phòng Khách hàng mục 5 trước khi bật.
- mau_giay_to: chưa có
  ↳ Giấy tờ đưa khách xem trước khi nhận tiền/làm việc (vd `phiếu báo giá + phiếu đồng ý điều trị`, `biên bản thoả thuận`), ngăn ` · `, hoặc `chưa có`. Khung chỉ dựng MẪU THAM KHẢO — giấy có giá trị pháp lý phải người có chuyên môn pháp lý duyệt.

## 7.8 Riêng phòng `shop-san` (Shopee, TikTok Shop)
- san_ban: chưa có
  ↳ Sàn đang / sẽ bán, ngăn ` · `: `shopee` · `tiktok-shop`, hoặc `không` (không bán trên sàn). Phòng Shop trên sàn soạn bài riêng cho từng sàn ghi ở đây.
- loai_nguoi_ban: chưa có
  ↳ Đăng ký người bán dạng `cá nhân` · `hộ kinh doanh` · `công ty`. Máy liệt kê đúng giấy tờ sàn đòi theo dạng này; `chưa có` ⇒ liệt kê cả ba.

## 8. Khởi Tạo ghi — chỉ sau khi người mua gật
> Ô dưới đây đổi cách các phòng chạy. Onboarding Agent chỉ ghi khi bạn đã gật đề xuất (máy `phong/khoi-tao/cong-cu/khoi_tao.py ap`); Bản Miễn phí: tự sửa tay nếu muốn.
- phong_tat: không
  ↳ Phòng bạn KHÔNG dùng, ngăn bằng ` · ` (vd `youtube · pheu`). Máy chặn giao việc cho phòng tắt. Không tắt phòng nào ⇒ `không`.

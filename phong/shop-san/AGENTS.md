# 🛒 PHÒNG SHOP TRÊN SÀN — luật phòng (Shopee, TikTok Shop)

> Phương châm: *máy soạn, người đăng*. Phòng dựng shop trên sàn từ ảnh chụp thật và hồ sơ doanh nghiệp: hồ sơ shop, bài đăng
> riêng từng sàn, bộ ảnh PNG, kịch bản video (bản Miễn phí). Bản Trọn bộ thêm: một lệnh làm hết + video dọc 9:16 + trang tổng
> kết, và vận hành hằng tuần (báo cáo lãi từng đơn, trả lời khách, khuyến mãi, livestream). Luật chung: `../AGENTS.md`.

## 0. Phòng này làm gì — và không làm gì
- **Làm:** soạn chữ dán lên sàn (tên shop, giới thiệu, danh mục, tin nhắn tự động, chính sách, tên / mô tả / phân loại /
  thuộc tính / từ khoá sản phẩm), ghép bộ ảnh PNG từ ảnh chụp thật, kịch bản video + danh sách cảnh quay bằng điện thoại.
- **⛔ Không làm (việc của chủ shop, máy dừng và ghi rõ):** đăng ký tài khoản người bán, nộp giấy tờ, quét CCCD, đăng nhập
  Kênh Người Bán / Seller Center, đăng bài, nhắn khách, sửa giá, bật khuyến mãi, nạp tiền quảng cáo, gửi thư mời nhà sáng tạo.
  ⛔ điều khiển trình duyệt vào trang người bán.

## 1. Đọc gì, theo thứ tự
1. `HO-SO-DOANH-NGHIEP.md` — thương hiệu, ngành, chữ cấm, ô `nhan_dien` (màu, phông, logo), mục `7.8 Riêng phòng shop-san`.
2. `du-lieu/luat-san.tsv` — luật hai sàn (con số, chữ cấm, giấy tờ, điều kiện ngành). Mọi con số sàn **đọc từ tệp này**,
   ⛔ gõ trong mã hay trong bài. Dòng quá 90 ngày ⇒ máy nhắc kiểm lại nguồn.
3. `mau/ban-thao-mau.json` — khuôn bản thảo (ví dụ đã điền: shop hư cấu Hạt Mơ Skincare).
4. `../noi-dung-social/PROMPTS-TAO-ANH.md` — chỉ khi chủ shop muốn ảnh bối cảnh thêm (xem mục 4).

## 2. Một lệnh dựng shop
1. Ảnh chụp từng sản phẩm để trong `anh-chup/<mã sản phẩm>/` (hướng dẫn chụp: `anh-chup/README.md`). Clip quay dọc tên
   `clip-1-….mp4`, `clip-2-….mp4` cùng thư mục (bản Trọn bộ dựng video từ đây).
2. AI Agent viết bản thảo `ban-thao/<tên shop>.json` theo khuôn: chữ **chỉ từ hồ sơ + lời chủ shop**, hai bài **khác nhau**
   cho Shopee và TikTok Shop (TikTok: tên không có tên shop, mô tả ≥ số từ tối thiểu, điểm bán ngắn; Shopee: tên đủ từ khoá,
   mô tả có hashtag). Ô chưa biết (xuất xứ, nhà sản xuất, hạn dùng…) ghi `chủ shop điền` — ⛔ đoán.
3. `py -B phong/shop-san/cong-cu/kiem_bai_san.py ban-thao/<tên>.json` — còn dòng CHẶN ⇒ sửa chữ, chạy lại.
4. `py -B phong/shop-san/cong-cu/dung_shop.py phong/shop-san/ban-thao/<tên>.json` ⇒ `phong/shop-san/ra/<tên shop>/` — chỉ dựng
   sàn có trong `shop.san`. Mã 0 = xong phần đăng được; mã 1 = lỗi máy ✗ (chữ dài, đè sản phẩm, thiếu tệp…) ⇒ sửa rồi dựng lại.
5. `py -B phong/shop-san/cong-cu/kiem_shop.py phong/shop-san/ra/<tên shop>` — máy nghiệm cả bộ. Soát mắt bằng các tờ
   `xem/*.jpg` máy ghi (4 tấm một tờ, ô 760 px) — ⛔ mở lần lượt từng PNG; chỉ mở riêng tấm nghi ngờ.
6. Báo chủ shop đúng nội dung `DOC-TRUOC.md` (việc của chủ shop, theo thứ tự). **Thiếu ảnh không phải máy hỏng:** dòng
   ⏳ CHƯA ĐĂNG ĐƯỢC (vd bìa TikTok Shop cần nền một màu) là việc của chủ — phần đăng được vẫn giao, sàn còn nợ của món đó
   không có thư mục ảnh. Chủ bỏ ảnh mới vào rồi nói "chạy tiếp" ⇒ mở ảnh mới, ghi vào bản thảo (ảnh nền trơn cho bìa TikTok Shop ⇒
   `anh.vai.bia_tiktok` + `vung_sp`; quên ghi thì máy tự thử ảnh chưa vai nào dùng), rồi chạy lại đúng lệnh 4: chỉ món có ảnh / chữ mới được dựng
   lại, món đã xong giữ nguyên từng byte. ⛔ hạ luật sàn, ⛔ làm bìa giả cho qua.
7. Ghi sổ phòng (Điều phối) bằng `py -B dieu-phoi/giao-viec/ghi_nhat_ky.py "<dòng>" --so phong/shop-san/so.md` — ⛔ mở so.md sửa tay.

## 3. Luật cứng
1. **Ảnh sản phẩm là ảnh chụp thật.** Máy chỉ sửa nhẹ (cân trắng theo nền, sáng, nắn nghiêng < 8°), tách nền (theo màu nền
   trơn; Bản Trọn bộ thêm bộ tách nền mã mở chạy trên máy nếu chủ shop đồng ý cài), đặt lên nền màu, vẽ chữ. ⛔ AI vẽ / sửa sản phẩm, ⛔ AI vẽ chữ trên ảnh, ⛔ làm nét ảnh mờ (xin chụp lại). Mỗi tấm có dòng
   `nguon-goc.json` (ảnh gốc nào, bước nào, `ai_tao: không`).
2. ⛔ chứng nhận, giấy tờ, số đã bán, số sao, đánh giá, ảnh trước / sau không có thật. Tấm "niềm tin" chỉ dựng khi có tệp giấy
   tờ thật trong thư mục ảnh.
3. ⛔ hứa doanh số, thứ hạng, "bán chạy", "top 1"; ⛔ giá gạch giả (giá gạch phải là giá bán niêm yết); ⛔ đổi quà / tiền lấy
   đánh giá; ⛔ đơn ảo; ⛔ kéo khách ra ngoài sàn (số điện thoại, Zalo, link, mã QR).
4. Chữ trên ảnh: màu, phông từ ô `nhan_dien` (chưa có ⇒ phông đóng kèm `phong-chu/`: Be Vietnam Pro, Lora — OFL); tối đa
   số chữ theo `du-lieu/khuon-anh.tsv`; không vừa ô ⇒ rút câu, ⛔ thu chữ nhỏ hơn cỡ tối thiểu. Bộ ảnh một sản phẩm ≥ 3
   khuôn khác nhau; ngành khác nhau ⇒ một trong năm phong cách bố cục (studio · biên tập · chia đôi · ô lưới · kính lúp,
   `du-lieu/bo-anh-nganh.tsv`, ô `anh.phong_cach` của bản thảo đổi được).
5. **Sản phẩm là nhân vật chính:** chữ, dải màu, thẻ ⛔ đè lên sản phẩm; sản phẩm ⛔ bị cắt (trừ tấm cận). Máy không biết
   chắc sản phẩm nằm đâu trong ảnh ⇒ chữ ra ngoài ảnh. `ghep_anh.py` tự soát từng tấm (ghi `hop_sp`, `hop_the` vào
   `nguon-goc.json`), `kiem_shop.py` soát lại. Sản phẩm phủ kín khung (vải, thảm) ⇒ ghi tên ảnh vào `anh.phu_kin` để máy
   không lấy đồ đặt trên vải làm sản phẩm.
   **Trước khi dựng, AI Agent MỞ TỪNG ẢNH CHỤP ra nhìn** rồi ghi vị trí sản phẩm vào `anh.vung_sp` của bản thảo:
   `{"01.jpg": [trái, trên, phải, dưới]}`, mỗi số là phần của ảnh từ 0 đến 1, ôm trọn sản phẩm. Máy cắt khung và đặt chữ theo
   vùng đó; ảnh tách nền lệch vùng đó thì máy bỏ, dùng nguyên ảnh chụp. **Vòng phóng** chỉ vẽ khi AI ghi đúng chỗ của chú
   thích đó vào `anh.phong_to`: `{"Miệng cốc màu trắng": [trái, trên, phải, dưới]}` (phần của ảnh, như `vung_sp`). Chú thích
   nói điều KHÔNG nhìn thấy trên ảnh ("còn chụp được", "bảo hành") ⇒ không ghi, không vòng. Dựng xong, **mở các tờ xem** ra
   nhìn: sản phẩm mất phần nào, bạc màu, chữ khó đọc, vòng chỉ sai chỗ ⇒ sửa `vung_sp` / `phong_to` hoặc đổi ảnh rồi dựng lại, ⛔ giao.
6. **Ít tấm mà khác nhau:** một ảnh gốc nuôi tối đa 2 tấm phụ (`tam_them_moi_anh` của `khuon-anh.tsv`) — TikTok Shop đòi mỗi
   ảnh một góc; máy bỏ tấm thừa và nhắc chủ chụp thêm góc nào (DOC-TRUOC.md).
7. Phí sàn: ⛔ gõ % trong mã hay bài. Báo cáo dùng số phí sàn ĐÃ trừ trong file xuất; khuyến mãi dùng % chủ shop chép kèm
   ngày kiểm, hoặc % tính từ báo cáo tuần.
8. Thông tin người mua (tên, số điện thoại, địa chỉ, email) bị bỏ khi đọc file / API, ⛔ ghi xuống đĩa, ⛔ chép vào chat.
9. Khoá API chỉ ở biến môi trường của máy chủ shop. ⛔ trong thư mục khung, nhật ký, màn hình.

## 4. Ảnh bối cảnh thêm (tuỳ chọn)
Chủ shop muốn ảnh "sản phẩm trong căn bếp, trên bàn trang điểm…" ⇒ dùng câu lệnh của `../noi-dung-social/PROMPTS-TAO-ANH.md`
để tạo **cảnh nền không có sản phẩm**; sản phẩm thật (đã tách nền) mới được đặt lên. Ảnh có phần AI ⇒ ghi nhãn AI khi đăng
(ô `nhan_ai` của hồ sơ). ⛔ dùng ảnh AI làm ảnh bìa.

## 5. Phần có trong gói này
Gói này có phần **dựng shop**: hồ sơ shop, bài riêng từng sàn, bộ ảnh PNG từ ảnh chụp thật, kịch bản video quay bằng
điện thoại. Gói này không có bộ tách nền: ảnh nền bừa vẫn dùng được cho Shopee, còn bìa TikTok Shop (sàn đòi nền một màu) là
việc chủ chụp lại trên nền trơn — chuyện thường ngày, máy ghi ⏳ CHƯA ĐĂNG ĐƯỢC, phần Shopee vẫn giao đủ. Dựng video, một lệnh làm hết có hỏi trước, trang tổng kết và vận hành hằng tuần có ở Bản Trọn bộ.

## 6. Bảng tệp
| Tệp | Là gì |
|---|---|
| `du-lieu/luat-san.tsv` | luật hai sàn, có nguồn + ngày tra + độ chắc |
| `du-lieu/khuon-anh.tsv` · `bo-anh-nganh.tsv` | cỡ ảnh, vùng an toàn, số chữ · thứ tự tấm và phong cách theo ngành |
| `du-lieu/noi-dan.tsv` | dán chữ vào ô nào trên sàn (tên mục chưa đối chiếu trên trang thật thì ghi rõ) |
| `du-lieu/khuon-video*.tsv` · `canh-quay-nganh.tsv` | nhịp video 20 giây, luật clip thật · cảnh quay riêng từng ngành |
| `phong-chu/` | phông đóng kèm (Be Vietnam Pro, Lora) + giấy phép OFL |
| `cong-cu/` | máy của phòng (mỗi máy có hướng dẫn ở đầu tệp) |
| `anh-chup/` · `ban-thao/` · `ra/` | ảnh của bạn · bản thảo · bộ shop máy dựng |

# HỒ SƠ NẠP — 🛒 Shop trên sàn (quản lý phòng Shop trên sàn)

> Cập nhật: 2026-12-23 18:00
> Luật: `phong/AGENTS.md` mục 8b.9 — GHI ĐÈ cuối mỗi phiên đụng tới phòng · ngân sách 12–25 KB · mọi khẳng định có `(nguồn: …)` · kiểm: `py -B dieu-phoi/nap-phong/kiem_nap_phong.py --mang shop-san`.
> **Điều phối cập nhật hồ sơ này sau mỗi phiên có việc thật** của phòng (mục 2, 6, 7, 9). Bản này điền sẵn **luật nghề** lúc đóng gói (vòng 16) — chưa có shop thật nào của doanh nghiệp đang dùng khung.
> **Thông tin doanh nghiệp KHÔNG nằm ở đây.** Thương hiệu, ngành, chữ cấm, nhận diện, sàn đang bán, dạng người bán ⇒ `HO-SO-DOANH-NGHIEP.md` ở gốc khung (mục 7.8). ⛔ chép dữ liệu doanh nghiệp vào tệp này.
> **Điều phối giao một việc Shop trên sàn: tệp này + `HO-SO-DOANH-NGHIEP.md` là đủ.** Mở `phong/shop-san/AGENTS.md` khi viết bản thảo shop.
> **Brief đưa cho AI Agent chuyên môn:** dựng shop ⇒ `phong/shop-san/AGENTS.md` mục 2 + `phong/shop-san/mau/ban-thao-mau.json`.
> **Tên đầu ra:** bản thảo `ban-thao.json` · bộ shop thư mục có `bao-cao-dung.json` — dòng Quy ước tên đầu `phong/shop-san/KIEM-CHUNG.md`.
> Nguồn đã đọc lần này: phong/shop-san/: AGENTS.md · KIEM-CHUNG.md · mau/ban-thao-mau.json · du-lieu/luat-san.tsv · du-lieu/khuon-anh.tsv · du-lieu/bo-anh-nganh.tsv · cong-cu/dung_shop.py · cong-cu/kiem_shop.py · so.md | phong/AGENTS.md · HO-SO-DOANH-NGHIEP.md · dieu-phoi/giao-viec/kiem_phieu.py

## 1. 🎯 Mảng này để làm gì
- Dựng shop trên Shopee và TikTok Shop cho chủ shop nhỏ từ **ảnh chụp thật** + hồ sơ doanh nghiệp: chữ dán lên sàn, bộ ảnh PNG từng sàn, kịch bản video quay bằng điện thoại (nguồn: phong/shop-san/AGENTS.md mục 0).
- Thứ tự ưu tiên: dựng shop → ảnh sản phẩm → video; số liệu chỉ ở dạng khuôn chuẩn (nguồn: phong/shop-san/AGENTS.md mục 2).
- Bản Miễn phí có phần dựng shop; Bản Trọn bộ thêm một lệnh làm hết có hỏi trước, video dọc 9:16 từ clip thật, trang tổng kết, và vận hành hằng tuần (nguồn: phong/shop-san/AGENTS.md mục 5).
- Phương châm *máy soạn, người đăng*: mọi bước đăng ký, đăng bài, nhắn khách, tiền là của chủ shop (nguồn: phong/shop-san/AGENTS.md mục 0).

## 2. 🧭 Đang ở đâu (tính tới 2026-12-23)
- Phòng mới ở vòng 16: luật, máy, dữ liệu sàn, ví dụ làm sẵn cho shop hư cấu (nguồn: phong/shop-san/AGENTS.md).
- Luật hai sàn tra ngày 2026-12-23, 133 dòng, có nguồn + độ chắc từng dòng; máy nhắc dòng quá 90 ngày (nguồn: phong/shop-san/du-lieu/luat-san.tsv).
- Chưa có shop thật nào dựng bằng phòng này; tên mục "dán vào đâu" trên trang người bán **chưa đối chiếu** với trang thật (nguồn: phong/shop-san/du-lieu/noi-dan.tsv).
- Máy đọc API chỉ đọc chưa chạy với tài khoản thật; đường chính là file xuất (nguồn: phong/shop-san/AGENTS.md mục 3).

## 3. ⚖️ Quyết định còn hiệu lực của chủ
- Bản Miễn phí có phòng này (phần dựng); phí sàn không viết cứng; API chỉ đọc, người mua tự đăng ký (nguồn: phong/shop-san/AGENTS.md mục 3).
- Ảnh sản phẩm do AI vẽ, chứng nhận / số bán / đánh giá bịa: cấm hẳn (nguồn: phong/shop-san/AGENTS.md mục 3).
- Máy không đăng nhập trang người bán, không điều khiển trình duyệt vào đó (nguồn: phong/shop-san/AGENTS.md mục 0).

## 4. 📜 Luật cứng của mảng
1. Con số sàn (độ dài tên, mô tả, số ảnh, dung lượng, video) chỉ đọc từ tệp luật sàn; thiếu dòng ⇒ máy dừng, không đoán (nguồn: phong/shop-san/cong-cu/luat_san.py).
2. Ảnh: chỉ sửa nhẹ (cân trắng theo nền, sáng, nắn < 8°), tách nền (theo màu nền trơn; Trọn bộ thêm bộ tách nền mã mở trên máy khi chủ shop đồng ý cài), đặt nền màu, vẽ chữ bằng máy; ảnh mờ / nhỏ / lệch nhiều ⇒ xin chụp lại, không làm nét bằng AI (nguồn: phong/shop-san/cong-cu/cham_anh.py).
3. Mỗi tấm ảnh có dòng nguồn gốc: ảnh chụp nào, bước nào, `ai_tao: không` (nguồn: phong/shop-san/cong-cu/kiem_shop.py).
4. Chữ dán lên sàn qua máy kiểm: chữ cấm hồ sơ + ngành (dùng chung máy soi bài phòng Nội dung), kéo khách ra ngoài sàn, hứa doanh số, bằng chứng bịa, đổi quà lấy đánh giá, chữ khuyến mãi trong tên (nguồn: phong/shop-san/cong-cu/kiem_bai_san.py).
5. Hai bài khác nhau cho hai sàn; TikTok Shop: tên không có tên người bán, mô tả đủ số từ tối thiểu, có xuất xứ + nhà sản xuất (nguồn: phong/shop-san/du-lieu/luat-san.tsv).
6. Ô máy không biết (xuất xứ, nhà sản xuất, hạn dùng) ghi `chủ shop điền`, máy báo cần xem — không đoán (nguồn: phong/shop-san/AGENTS.md mục 2).
7. Bộ ảnh một sản phẩm ≥ 3 khuôn khác nhau; ngành khác nhau ⇒ một trong năm phong cách bố cục (studio · biên tập · chia đôi · ô lưới · kính lúp), không phong cách nào quá 6/18 ngành; chữ, thẻ ⛔ đè sản phẩm, sản phẩm ⛔ bị cắt ngoài tấm cận, không rõ sản phẩm nằm đâu ⇒ chữ ra ngoài ảnh — máy soát từng tấm (nguồn: phong/shop-san/cong-cu/ghep_anh.py).
8. Bìa TikTok: nền một màu, không chữ — sản phẩm tách được, hoặc ảnh chụp trên nền thật sự trơn; không được ⇒ báo ✗ và ghi vào chup-lai.md, không đổi ảnh khác (nguồn: phong/shop-san/cong-cu/ghep_anh.py).
9. Video (Trọn bộ): hai tệp, mỗi sàn một tệp, tự soát luật sàn (TikTok dưới 5 MB, ≥ 50% clip thật; Shopee ≤ 1280 px, ảnh tĩnh ≤ 20%); ≥ 3 giây cảnh động liền, ảnh tĩnh ≤ 2 giây mỗi lần, mọi cảnh phủ kín khung dọc, không đốt nhạc; không có clip ⇒ không có video (nguồn: phong/shop-san/du-lieu/khuon-video-so.tsv).
10. Phí sàn: báo cáo dùng số sàn đã trừ trong file xuất; khuyến mãi dùng % chủ chép kèm ngày kiểm hoặc % tính từ báo cáo tuần (nguồn: phong/shop-san/AGENTS.md mục 3).
11. Thông tin người mua bị bỏ khi đọc file / API; khoá API chỉ ở biến môi trường (nguồn: phong/shop-san/AGENTS.md mục 3).
12. Chữ trên ảnh: màu, phông từ ô nhận diện của hồ sơ; vượt số chữ hoặc không vừa ô ở cỡ tối thiểu ⇒ rút câu, không thu chữ nhỏ hơn (nguồn: phong/shop-san/cong-cu/ghep_anh.py).
13. Giá gạch khuyến mãi phải bằng giá bán niêm yết chủ shop ghi; lãi một đơn sau giảm phải trên lãi tối thiểu chủ đặt (nguồn: phong/shop-san/AGENTS.md mục 3).
14. Câu trả lời khách, thư mời nhà sáng tạo: máy soạn, chủ shop tự gửi trong ứng dụng của sàn; máy soát cùng bộ luật chữ (nguồn: phong/shop-san/AGENTS.md mục 3).

## 5. 🔧 Cách làm việc + công cụ
- Một lệnh dựng: `py -B phong/shop-san/cong-cu/dung_shop.py <bản thảo>` — kiểm chữ → chấm ảnh → ghép ảnh → trang chữ → (Trọn bộ) trang tổng kết; dừng ở bước hỏng (nguồn: phong/shop-san/cong-cu/dung_shop.py).
- Máy nghiệm cả bộ: `py -B phong/shop-san/cong-cu/kiem_shop.py <thư mục>` (nguồn: phong/shop-san/cong-cu/kiem_shop.py).
- Phép thử phòng: `py -B phong/shop-san/cong-cu/thu_shop_san.py` — ảnh thử máy vẽ lúc chạy (nguồn: phong/shop-san/cong-cu/thu_shop_san.py).
- Cần Pillow + numpy (không cần trình duyệt); Trọn bộ làm video cần ffmpeg (nguồn: AGENTS.md mục 6).

Khuôn brief giao việc (Điều phối chép, thay chữ trong ngoặc nhọn):
```
## 1. ĐỌC TRƯỚC
- phong/shop-san/AGENTS.md · phong/shop-san/mau/ban-thao-mau.json · HO-SO-DOANH-NGHIEP.md
## 2. VIỆC
1. Viết ra/ban-thao.json cho <sản phẩm> từ hồ sơ + ảnh trong phong/shop-san/anh-chup/<mã>/.
2. py -B phong/shop-san/cong-cu/kiem_bai_san.py ra/ban-thao.json — 0 dòng CHẶN.
3. py -B phong/shop-san/cong-cu/dung_shop.py ra/ban-thao.json --ra ra/bo-shop
## KIỂM
- co_file: ban-thao.json
- lenh: py -B phong/shop-san/cong-cu/kiem_shop.py {ra}
```

## 6. 📌 Việc đang mở + đầu ra chưa nghiệm thu
- [ ] Chủ shop đầu tiên dùng thật: đối chiếu tên mục "dán vào đâu" trên Kênh Người Bán / Seller Center, sửa tệp chỗ dán (nguồn: phong/shop-san/du-lieu/noi-dan.tsv).
- [ ] Đo vùng huy hiệu sàn trên ảnh chụp màn hình lưới kết quả thật, sửa khuôn ảnh nếu lệch (nguồn: phong/shop-san/du-lieu/khuon-anh.tsv).
- [ ] Cỡ ảnh đại diện / ảnh bìa shop chưa tra được — sửa ba dòng tương ứng khi chủ shop thấy cỡ sàn ghi ở ô tải ảnh (nguồn: phong/shop-san/du-lieu/khuon-anh.tsv).
- [ ] File xuất TikTok Shop có đơn thật: kiểm cách ghi giá trị (dấu, âm dương) (nguồn: phong/shop-san/AGENTS.md mục 5).

## 7. 💰 Số liệu của mảng
- Chưa có số đo thật của shop nào. Thời gian máy dựng đo trên máy thử: 2 sản phẩm, 10 ảnh khoảng 1,5 phút; video dưới 10 giây (nguồn: phong/shop-san/cong-cu/dung_shop.py).

## 8. 🗂️ Bản đồ file
| Tệp | Là gì |
|---|---|
| `AGENTS.md` | luật phòng (nguồn: phong/shop-san/AGENTS.md) |
| `KIEM-CHUNG.md` | điều kiện máy tự cộng vào mọi brief của phòng (nguồn: phong/shop-san/KIEM-CHUNG.md) |
| `du-lieu/luat-san.tsv` | luật hai sàn, có nguồn + ngày tra (nguồn: phong/shop-san/du-lieu/luat-san.tsv) |
| `du-lieu/khuon-anh.tsv`, `du-lieu/bo-anh-nganh.tsv` | cỡ ảnh, vùng an toàn, số chữ, thứ tự tấm theo ngành (nguồn: phong/shop-san/du-lieu/bo-anh-nganh.tsv) |
| `mau/ban-thao-mau.json` | khuôn bản thảo, ví dụ shop hư cấu (nguồn: phong/shop-san/mau/ban-thao-mau.json) |
| `cong-cu/` | máy của phòng, hướng dẫn ở đầu mỗi tệp (nguồn: phong/shop-san/cong-cu/dung_shop.py) |
| `anh-chup/` | ảnh + clip của chủ shop, mỗi sản phẩm một thư mục (nguồn: phong/shop-san/anh-chup/README.md) |
| `so.md` | sổ phòng (nguồn: phong/shop-san/so.md) |

## 9. 🎓 Bài học đắt nhất
- Tách nền theo màu sai với sản phẩm nhạt trên nền trắng mà vẫn báo tin cậy cao ⇒ đổi sang mặt phẳng nền + đếm mảnh; tin cậy thấp thì không làm bìa (nguồn: phong/shop-san/cong-cu/cham_anh.py).
- Bóng đổ bị coi là sản phẩm, rồi sản phẩm xám nhạt bị coi là bóng ⇒ luật bóng chỉ áp nửa dưới sản phẩm; máy thà để sót bóng còn hơn gọt mất chi tiết sản phẩm (nguồn: phong/shop-san/cong-cu/cham_anh.py).
- Dải chữ đè lên sản phẩm ở bìa biên tập ⇒ sản phẩm đặt hẳn dưới dải chữ (nguồn: phong/shop-san/cong-cu/ghep_anh.py).
- Đo độ nét bằng phương sai Laplacian lệch theo cỡ ảnh và kết cấu nền ⇒ đổi sang độ mạnh cạnh ở phân vị 99,5 trên ảnh thu về cùng cỡ (nguồn: phong/shop-san/cong-cu/cham_anh.py).
- Ảnh trải phẳng nhiều món: đánh số món theo thứ tự trái sang phải, chủ shop kể món theo đúng thứ tự đó trong bản thảo (nguồn: phong/shop-san/cong-cu/ghep_anh.py).

## 10. 🔗 Liên quan mảng khác
- Nội dung & Social: dùng chung máy soi chữ cấm + luật ngành, và câu lệnh tạo cảnh nền (nguồn: phong/noi-dung-social/cong-cu/soi_bai_fb.py).
- Video (Trọn bộ): dùng chung bộ đọc ffprobe khi dựng video dọc (nguồn: phong/shop-san/AGENTS.md mục 5).
- Khách hàng (Trọn bộ): tình huống tư vấn chung dùng kịch bản của phòng Khách hàng, không chép lại (nguồn: phong/shop-san/AGENTS.md mục 5).
- Phễu (Trọn bộ): trần quảng cáo dùng chung máy tính trần (nguồn: phong/shop-san/AGENTS.md mục 5).

## 11. ⚠️ Mâu thuẫn & chỗ chưa rõ
- Vùng huy hiệu Shopee (22% × 12% hai góc trên, dải đáy 14%) là ước lượng, chưa đo trên trang thật (nguồn: phong/shop-san/du-lieu/khuon-anh.tsv).
- Shopee: giới hạn 18 hashtag chỉ có từ bài blog, độ chắc thấp (nguồn: phong/shop-san/du-lieu/luat-san.tsv).
- TikTok Shop: tỉ lệ ảnh chính 1:1 hay 3:4 ở Việt Nam chưa kiểm được trên trang chính thức (nguồn: phong/shop-san/du-lieu/luat-san.tsv).
- Phông Be Vietnam Pro / Lora không có trên máy thử ⇒ máy dùng phông lùi có đủ dấu và báo; máy chủ shop có phông thì dùng đúng phông (nguồn: phong/shop-san/cong-cu/shop_chung.py).

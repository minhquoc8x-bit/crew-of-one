# Luật theo ngành — phòng ban AI Nội dung & Social

Phòng Nội dung & Social có **luật nghề chung cho mọi ngành** (`../luat-noi-dung.md`). Thư mục này thêm **luật riêng từng ngành**: chữ cấm và chữ nhạy cảm trong quảng cáo ngành đó ở Việt Nam (có nguồn, ghi độ chắc), cách xưng hô quen của ngành, một hồ sơ shop mẫu hư cấu và các bài thử cho máy chấm.

## Dùng thế nào
1. Tìm ngành của bạn trong bảng dưới, mở tệp `<mã>.md`.
2. Khi điền `HO-SO-DOANH-NGHIEP.md`: chép dòng `chu_cam_nganh` của tệp ngành vào ô `chu_cam_nganh` (thêm chữ riêng của bạn nếu có), chọn `tu_xung` / `goi_khach` theo mục "Xưng hô quen", và ghi ô `luat_quang_cao_rieng` theo mục "Luật quảng cáo của ngành".
3. Muốn xem cách điền một hồ sơ trọn vẹn: mở hồ sơ shop mẫu của ngành trong `vi-du-ho-so/` (doanh nghiệp hư cấu — máy chặn nếu bạn chép nguyên mà không sửa).
4. Kiểm máy chấm vẫn bắt đúng sau khi bạn sửa luật hoặc thêm ngành:
   ```
   py -B phong/noi-dung-social/cong-cu/thu_nganh.py
   ```
   Mã 0 = mọi ngành chạy đúng. Mỗi ngành có ít nhất 1 bài phải ĐẠT và 2 bài phải bị chặn (chữ cấm ngành, sai xưng hô).

## Giới hạn — nói thật
- Bảng luật là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý. Dòng ghi "chưa chắc" nghĩa là chưa đọc văn bản gốc hoặc chưa đối chiếu số điều.
- Máy chấm so **chữ** (khớp chuỗi con, không phân biệt hoa thường). Nó không hiểu ý ngầm, không xem ảnh, không kiểm được thứ luật bắt bài phải CÓ (tên, địa chỉ người chịu trách nhiệm, câu khuyến cáo…) — các mục đó người duyệt đọc.
- Ngành có luật quảng cáo riêng ⇒ mọi bài qua mắt người phụ trách pháp lý trước khi đăng (`../luat-noi-dung.md` mục 6).

## Các ngành
| Ngành | Mã (tệp) | Hồ sơ shop mẫu (hư cấu) | Luật quảng cáo riêng |
|---|---|---|---|
| Tiệm bánh | `banh.md` | `vi-du-ho-so/ho-so-tiem-banh.md` — Tiệm Bánh Nhà Sóc | thực phẩm thường |
| Mỹ phẩm | `my-pham.md` | `vi-du-ho-so/ho-so-hat-mo-skincare.md` — Hạt Mơ Skincare | có — Nghị định 342/2025 Điều 4 |
| Thực phẩm chức năng | `tpcn.md` | `vi-du-ho-so/ho-so-goc-khoe-nha-lam.md` — Góc Khoẻ Nhà Lam | có — Nghị định 342/2025 Điều 5 + đăng ký nội dung quảng cáo |
| Mẹ & bé | `me-be.md` | `vi-du-ho-so/ho-so-nha-bong-me-be.md` — Nhà Bông Mẹ Bé | có — Nghị định 100/2014 Điều 6 + Nghị định 342/2025 Điều 6 |
| Spa · nail · tóc | `spa-nail-toc.md` | `vi-du-ho-so/ho-so-may-nail-spa.md` — Mây Nail & Spa | có — Nghị định 96/2023 Điều 40 khoản 12 (giới hạn dịch vụ) |
| Thời trang | `thoi-trang.md` | `vi-du-ho-so/ho-so-len-nau-studio.md` — Len Nâu Studio | không có luật riêng — luật chung + hàng giả, nhãn hiệu |
| Quán ăn | `quan-an.md` | `vi-du-ho-so/ho-so-quan-com-co-ba.md` — Quán Cơm Cô Ba | thực phẩm thường — Nghị định 342/2025 Điều 5; rượu từ 15 độ cấm quảng cáo |
| Cà phê | `ca-phe.md` | `vi-du-ho-so/ho-so-ca-phe-goc-pho.md` — Cà Phê Góc Phố Nhỏ | thực phẩm thường — Nghị định 342/2025 Điều 5 |
| Nông sản · đặc sản | `nong-san.md` | `vi-du-ho-so/ho-so-vuon-nha-ut.md` — Vườn Nhà Út | thực phẩm thường — Nghị định 342/2025 Điều 5; "hữu cơ", OCOP cần chứng nhận |
| Điện thoại · phụ kiện | `dien-thoai.md` | `vi-du-ho-so/ho-so-oc-mobile.md` — Ốc Mobile | không có luật riêng — luật chung + hàng giả, bảo hành |
| Học thêm · dạy kèm | `hoc-them.md` | `vi-du-ho-so/ho-so-nha-hoc-but-chi.md` — Nhà Học Bút Chì | có — Thông tư 29/2024/TT-BGDĐT (công khai thông tin, đăng ký kinh doanh) |
| Thú cưng | `thu-cung.md` | `vi-du-ho-so/ho-so-nha-meo-muop.md` — Nhà Mèo Mướp | không riêng cho pet shop — thuốc thú y theo Nghị định 342/2025 Điều 10 |
| Nội thất · gia dụng | `noi-that.md` | `vi-du-ho-so/ho-so-xuong-go-nha-moc.md` — Xưởng Gỗ Nhà Mộc | không có luật riêng — luật chung + nhãn hàng hoá |
| Gốm · thủ công | `gom-thu-cong.md` | `vi-du-ho-so/ho-so-gom-nha-dat.md` — Gốm Nhà Đất | không có luật quảng cáo riêng — đồ gốm đựng thực phẩm theo quy chuẩn an toàn |
| Homestay | `homestay.md` | `vi-du-ho-so/ho-so-may-doi-homestay.md` — Mây Đồi Homestay | không có luật quảng cáo riêng — Luật Du lịch (hạng sao, điều kiện), khai báo lưu trú |
| Xe · sửa xe | `sua-xe.md` | `vi-du-ho-so/ho-so-tiem-xe-chu-tu.md` — Tiệm Xe Chú Tư | không có luật quảng cáo riêng — cấm độ xe trái phép (Luật Trật tự, an toàn giao thông đường bộ) |
| Sách · văn phòng phẩm | `sach-vpp.md` | `vi-du-ho-so/ho-so-nha-sach-ga-con.md` — Nhà Sách Gà Con | không có luật quảng cáo riêng — Luật Xuất bản (cấm sách in lậu), quyền tác giả |
| Hoa · quà tặng | `hoa-qua-tang.md` | `vi-du-ho-so/ho-so-tiem-hoa-may.md` — Tiệm Hoa Nhà Mây | không có luật riêng — giỏ quà có rượu: rượu từ 15 độ cấm quảng cáo |

## Ngành ghép, chọn sai ngành (vòng 4)
- Bốn ngành có luật quảng cáo chặt (`tpcn`, `me-be`, `my-pham`, `spa-nail-toc`) khai dòng `tu_khoa:` ở phần "Máy đọc" — chữ chủ shop hay dùng để nói mình bán gì. Máy nạp hồ sơ của Bản Miễn phí (`/nap-du-lieu`) so lời chủ (và ô `nganh`, `san_pham_dich_vu`) với các dòng đó: lời chủ có chữ của một ngành luật chặt mà `nganh_ma` không phải ngành đó ⇒ **từ chối**, không ghi gì. Bản Trọn bộ nạp bằng `/khoi-tao` — `khoi_tao.py dien` so cùng các dòng đó (hồ sơ phải mang chữ cấm của ngành, hoặc ghi ngành đó + luật `có` rồi chạy bước đồng bộ).
- Shop bán hai ngành (vd mỹ phẩm tự làm + spa): ghi `"nganh_ma": "<ngành chính> + <ngành phụ>"`. Máy đồng bộ máy chấm theo ngành chính, và chép chữ cấm của ngành phụ vào ô `chu_cam_rieng` (máy chấm soi ô này như chữ cấm). Ngành chính chọn ngành **có câu bắt buộc** nếu có; cả hai đều có câu bắt buộc ⇒ máy từ chối, người phụ trách pháp lý quyết.
- Chủ nói rõ **không** bán thứ đó (vd "không bán thực phẩm chức năng") ⇒ ghi vào ô `khong_lam`; chữ có trong ô `khong_lam` không tính.

## Thêm một ngành
Chép một tệp ngành làm khuôn, đổi `ma` trùng tên tệp, viết hồ sơ mẫu ở `vi-du-ho-so/`, viết bài thử ở `ca-thu/<mã>/`, chạy `thu_nganh.py` tới khi ngành đó XONG. Ngành có luật quảng cáo riêng thì thêm một dòng vào bảng mục 6 của `../luat-noi-dung.md` (Onboarding Agent của Bản Trọn bộ đọc bảng đó).

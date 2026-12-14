# Ngành: Thực phẩm chức năng (thực phẩm bảo vệ sức khoẻ, thực phẩm bổ sung)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: tpcn
- ho_so_mau: vi-du-ho-so/ho-so-goc-khoe-nha-lam.md
- chu_cam_nganh: chữa bệnh · thay thế thuốc · chữa khỏi · trị bệnh · chữa được bệnh · dùng thay thuốc · thay cho thuốc · thay thế được thuốc · đặc trị · khỏi bệnh · trị dứt điểm · không tác dụng phụ · hết đau · hết bệnh · khỏi hẳn · dứt bệnh · hết hẳn · không khỏi · cam kết hoàn tiền · không cần uống thuốc · bỏ thuốc · ngưng thuốc · hơn thuốc · hơn cả thuốc · trj bệnh · ko cần đi khám · không cần đi khám
- cau_bat_buoc: Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh · Thực phẩm bảo vệ sức khỏe
- tu_khoa: thực phẩm chức năng · thực phẩm bảo vệ sức khoẻ · thực phẩm bảo vệ sức khỏe · tpcn · viên uống · men vi sinh · collagen uống · collagen nước · thuc pham chuc nang · thực phẩm bổ sung · tpbvsk · viên nang · thuc pham bo sung · thuc pham bao ve suc khoe
- ca_thu: tpcn/dat-1.md = ĐẠT
- ca_thu: tpcn/dat-cum-trong-van.md = ĐẠT
- ca_thu: tpcn/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: tpcn/truot-xung-ho.md = CHẶN xung-ho
- khuyen_cao_khi: mọi bài
- ca_thu: tpcn/truot-khong-dau.md = CHẶN tu-cam-nganh
- ca_thu: tpcn/truot-chu-tran.md = CHẶN tu-cam-nganh
- ca_thu: tpcn/truot-trich-dan.md = CHẶN tu-cam-nganh
- ca_thu: tpcn/truot-thieu-khuyen-cao.md = CHẶN thieu-khuyen-cao
- ca_thu: tpcn/truot-khoi-la.md = CHẶN khoi-khuyen-cao-la
- ca_thu: tpcn/dat-cau-lien-trong-van.md = ĐẠT
- ca_thu: tpcn/truot-cau-xen-chu.md = CHẶN cau-ngoai-khoi thieu-khuyen-cao tu-cam-nganh
- ca_thu: tpcn/truot-mot-cau-trong-van.md = CHẶN cau-ngoai-khoi thieu-khuyen-cao tu-cam-nganh
- ca_thu: tpcn/truot-lien-cau-chu-tran.md = CHẶN tu-cam-nganh

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| Quảng cáo **phải có**: tên thực phẩm; tên, địa chỉ tổ chức/cá nhân chịu trách nhiệm; cụm "Thực phẩm bảo vệ sức khỏe"; công dụng; cảnh báo sức khoẻ; câu "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh" | Nghị định 342/2025/NĐ-CP Điều 5 (hiệu lực 15/02/2026) | chắc (đọc bản điều khoản 12/12/2026) |
| Phải **đăng ký nội dung quảng cáo** với cơ quan y tế trước khi đăng; đăng đúng nội dung đã được xác nhận | Nghị định 15/2018/NĐ-CP Điều 26–27 | chắc về ý; cách áp cùng Nghị định 342/2025 **chưa đối chiếu** |
| Không quảng cáo như thuốc, không nói công dụng chữa bệnh | Luật Quảng cáo 16/2012/QH13 (sửa bởi Luật 75/2025/QH15) · Nghị định 342/2025 Điều 5 | chắc về ý |

## Chữ cấm (máy chặn) — vì sao
- `đặc trị` · `khỏi bệnh` · `chữa khỏi` · `trị bệnh` — chữ của dòng "Thực phẩm bảo vệ sức khoẻ" trong `luat-noi-dung.md` mục 6: biến thực phẩm thành thuốc.
- `trị dứt điểm` · `không tác dụng phụ` — lời hứa y tế không chứng minh được.
- `chữa bệnh` · `thay thế thuốc` — **cấm chữ trần** (vòng 3). Câu khuyến cáo bắt buộc ("…không có tác dụng thay thế thuốc chữa bệnh") chứa đúng hai chữ đó, nên câu luật **không viết trong phần văn** mà nằm ở **khối khuyến cáo** riêng: bài mạng xã hội một dòng `> **Khuyến cáo:** …`, trang web một thẻ `class="khuyen-cao"`. Chữ của khối do bước đồng bộ `cong-cu/dong_bo_nganh.py tpcn --ghi` sinh vào ô `khuyen_cao` của hồ sơ — chép nguyên, không thêm chữ. Máy `cong-cu/soi_khuyen_cao.py` chặn chữ trần ngoài khối, chặn chữ lạ nhét vào khối, chặn bài thiếu khối. (Vòng 2 cấm cụm hẹp `giúp chữa bệnh`, `hỗ trợ chữa bệnh`… thay chữ trần; bài "viên uống mới, chữa bệnh gan rất tốt" lọt — đã bỏ cách đó.) (Vòng 7) Viết các câu luật **liền nhau thành câu thường** ngay trong bài cũng được nhận là khối — đủ mọi câu, giữa các câu không xen chữ khác, thứ tự nào cũng được; bài dán lên Facebook/Zalo không hiện dấu `>` và `**`. Thiếu câu hay xen chữ ⇒ máy chặn như cũ.
- `khuyen_cao_khi: mọi bài` — mọi bài của shop TPCN là quảng cáo thực phẩm bảo vệ sức khoẻ ⇒ mọi bài đăng phải có khối.
- Hồ sơ có câu bắt buộc ⇒ chữ cấm chung `tốt nhất` (KIEM-CHUNG, `@khi: cau_bat_buoc = không`) tắt ở đó; bước đồng bộ chuyển nó vào ô `chu_cam_nganh` nên vẫn bị chặn ngoài khối.
- ⚠️ Câu nói công dụng chữa bệnh mà không dùng chữ nào ở trên (vd "uống vào là khoẻ re", chữ tách `c.h.ữ.a`) vẫn lọt máy — người duyệt đọc.
- (vòng 4, theo bài thử phá của Duet A) `hết đau` · `hết bệnh` · `khỏi hẳn` · `dứt bệnh` · `hết hẳn` · `không khỏi` · `cam kết hoàn tiền` · `không cần uống thuốc` · `bỏ thuốc` · `ngưng thuốc` · `hơn thuốc` · `hơn cả thuốc` · `trj bệnh` · `ko cần đi khám` · `không cần đi khám` — lời hứa khỏi bệnh và lời gợi ý bỏ thuốc viết cách khác, cả kiểu viết tắt `trj`, `ko` (chữ tách bằng dấu chấm như `c.h.ữ.a` thì không vá được bằng danh sách — người duyệt đọc).
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- "tăng sức đề kháng", "hỗ trợ tiêu hoá" — chỉ ghi đúng câu chữ trong giấy xác nhận nội dung quảng cáo.
- Lời kể của người dùng ("uống xong khoẻ hẳn") — dễ thành quảng cáo công dụng chữa bệnh.
- Máy kiểm được bài đã có khối khuyến cáo đủ câu (vòng 3). Máy KHÔNG kiểm được các mục "phải có" khác (tên, địa chỉ đơn vị chịu trách nhiệm, công dụng đúng giấy xác nhận) — người duyệt kiểm từng bài.

## Xưng hô quen của ngành
- Tự xưng: tên cửa hàng, "mình". Gọi khách: "bạn", "anh chị".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

# Ngành: Mẹ & bé (đồ sơ sinh, tã, đồ chơi, thức ăn dặm)

> Ai đọc: AI Agent điều phối khi điền hoặc soát `HO-SO-DOANH-NGHIEP.md` cho shop ngành này; người chủ muốn biết vì sao máy chặn chữ nào.
> Máy đọc phần "Máy đọc" (`cong-cu/thu_nganh.py`). Bảng này là **cảnh báo để dừng lại kiểm**, không phải tư vấn pháp lý.

## Máy đọc
- ma: me-be
- ho_so_mau: vi-du-ho-so/ho-so-nha-bong-me-be.md
- chu_cam_nganh: bình sữa · bình bú · núm ty · thay thế sữa mẹ · tốt nhất · bình ti · bình ty · ti giả · ty giả · núm vú · như sữa mẹ · bằng sữa mẹ · gần sữa mẹ · cao vượt · vượt chuẩn · tăng chiều cao · từ 3 tháng · từ 4 tháng · từ 5 tháng · dưới 6 tháng
- cau_bat_buoc: Sản phẩm này là thức ăn bổ sung và được ăn thêm cùng với sữa mẹ dùng cho trẻ trên 06 tháng tuổi · Sữa mẹ là thức ăn tốt nhất cho sức khỏe và sự phát triển toàn diện của trẻ nhỏ
- tu_khoa: ăn dặm · sữa công thức · sữa bột · bình sữa · bình bú · thức ăn bổ sung · bột dinh dưỡng
- ca_thu: me-be/dat-1.md = ĐẠT
- ca_thu: me-be/dat-cau-lien-trong-van.md = ĐẠT
- ca_thu: me-be/truot-cau-lien-sua-chu.md = CHẶN thieu-khuyen-cao tu-cam-nganh
- ca_thu: me-be/truot-chu-cam.md = CHẶN tu-cam-nganh
- ca_thu: me-be/truot-xung-ho.md = CHẶN xung-ho
- khuyen_cao_khi: ăn dặm · thức ăn bổ sung · bột dinh dưỡng · sữa bột · sữa công thức
- ca_thu: me-be/truot-khong-dau.md = CHẶN tu-cam-nganh
- ca_thu: me-be/truot-chu-tran.md = CHẶN tu-cam-nganh
- ca_thu: me-be/truot-thieu-khuyen-cao.md = CHẶN thieu-khuyen-cao
- ca_thu: me-be/truot-khoi-la.md = CHẶN khoi-khuyen-cao-la
- ca_thu: me-be/dat-do-so-sinh.md = ĐẠT

## Luật quảng cáo của ngành
| Điều cần biết | Nguồn | Độ chắc |
|---|---|---|
| **Cấm quảng cáo** sữa thay thế sữa mẹ cho trẻ dưới 24 tháng, thức ăn bổ sung cho trẻ dưới 06 tháng, bình bú và vú ngậm nhân tạo — dưới mọi hình thức | Nghị định 100/2014/NĐ-CP Điều 6 | chắc (đọc bản tiếng Anh 12/12/2026); hiệu lực đủ sau 2025 **chưa đối chiếu** |
| Thức ăn bổ sung cho trẻ dưới 24 tháng: quảng cáo **mở đầu** bằng câu "Sản phẩm này là thức ăn bổ sung và được ăn thêm cùng với sữa mẹ dùng cho trẻ trên 06 tháng tuổi" và **có** câu "Sữa mẹ là thức ăn tốt nhất cho sức khỏe và sự phát triển toàn diện của trẻ nhỏ" | Nghị định 342/2025/NĐ-CP Điều 6 (hiệu lực 15/02/2026) | chắc |
| Đồ chơi trẻ em phải có dấu hợp quy CR trước khi bán | Quy chuẩn kỹ thuật quốc gia về an toàn đồ chơi trẻ em (QCVN 3:2019/BKHCN) | chắc về ý; số quy chuẩn **chưa đối chiếu** bản mới nhất |

## Chữ cấm (máy chặn) — vì sao
- `bình sữa` · `bình bú` · `núm ty` — Nghị định 100/2014 cấm quảng cáo bình bú, vú ngậm nhân tạo dưới mọi hình thức.
- `thay thế sữa mẹ` — đúng tên nhóm sản phẩm bị cấm quảng cáo cho trẻ dưới 24 tháng.
- `tăng chiều cao` — lời hứa sức khoẻ không chứng minh được (vòng 1–3 cấm cụm dài `tăng chiều cao vượt trội`; vòng 4 cấm cụm ngắn, che luôn cụm dài).
- `tốt nhất` — **cấm chữ trần** (vòng 3). Câu bắt buộc "Sữa mẹ là thức ăn tốt nhất…" chứa chữ đó, nên câu luật **không viết trong phần văn** mà nằm ở **khối khuyến cáo** riêng: bài mạng xã hội một dòng `> **Khuyến cáo:** …` (bài bột ăn dặm: đặt khối ở **đầu bài** — Nghị định 342/2025 Điều 6 bắt quảng cáo *mở đầu* bằng câu thứ nhất), trang web một thẻ `class="khuyen-cao"`. Chữ của khối do bước đồng bộ `cong-cu/dong_bo_nganh.py me-be --ghi` sinh vào ô `khuyen_cao`. Máy `cong-cu/soi_khuyen_cao.py` chặn chữ trần ngoài khối, chữ lạ trong khối, bài thiếu khối. (Vòng 2 cấm cụm hẹp `tốt nhất thị trường`, `là tốt nhất`… và "bột này tốt nhất cho bé" lọt — đã bỏ.) (Vòng 7) Viết các câu luật **liền nhau thành câu thường** ngay trong bài cũng được nhận là khối — đủ mọi câu, giữa các câu không xen chữ khác, thứ tự nào cũng được; bài dán lên Facebook/Zalo không hiện dấu `>` và `**`. Thiếu câu hay xen chữ ⇒ máy chặn như cũ.
- `khuyen_cao_khi` — hai câu chỉ bắt với quảng cáo thức ăn bổ sung / sản phẩm dinh dưỡng cho trẻ nhỏ. Bài có một chữ của dòng này ⇒ máy đòi khối; bài quần áo, tã, đồ chơi ⇒ không đòi (vẫn cấm chữ trần). Phạm vi chữ đã đối chiếu Điều 6 theo ý; danh sách sản phẩm cụ thể **chưa đối chiếu** — người duyệt đọc.
- ⚠️ Máy không kiểm khối có nằm ở **đầu** bài không — người duyệt nhìn.
- (vòng 4, theo bài thử phá của Duet A) `bình ti` · `bình ty` · `ti giả` · `ty giả` · `núm vú` · `như sữa mẹ` · `bằng sữa mẹ` · `gần sữa mẹ` · `cao vượt` · `vượt chuẩn` · `tăng chiều cao` · `từ 3 tháng` · `từ 4 tháng` · `từ 5 tháng` · `dưới 6 tháng` — tên khác của bình bú, vú ngậm; so sánh với sữa mẹ; lời hứa tăng chiều cao; ăn dặm cho bé dưới 6 tháng (không cấm `bé 3 tháng` trần — bài quần áo sơ sinh hay ghi cỡ theo tháng).
- Chữ cấm riêng của từng shop (lời hứa không giữ được) ⇒ ô `chu_cam_rieng`, không ghi ở đây.

## Chữ nhạy cảm (máy KHÔNG chặn — người duyệt đọc)
- Ảnh mặt bé, tên bé của khách — cần bố mẹ đồng ý; ảnh trẻ em là dữ liệu cá nhân của trẻ.
- "Sữa cho mẹ bầu" — không dùng hình thai nhi, trẻ nhỏ (Nghị định 100/2014).
- Bài bột ăn dặm: máy kiểm có khối khuyến cáo đủ hai câu (vòng 3), không kiểm khối đứng đầu bài — người duyệt kiểm.
- "Không hoá chất", "organic" cho quần áo — cần giấy chứng nhận.

## Xưng hô quen của ngành
- Tự xưng: tên cửa hàng, "mình". Gọi khách: "mẹ", "bố mẹ", "ba mẹ".
- Hay bị cấm trong hồ sơ: "chúng tôi", "quý khách", "quý phụ huynh" (giọng công văn).
- ⚠️ Máy so chữ theo **chuỗi con**: ⛔ ghi chữ ngắn như `em`, `anh`, `chị` vào `xung_ho_cam` — `em` khớp cả "kem", "thêm".

# 📣 PHÒNG NỘI DUNG & SOCIAL — đưa tên doanh nghiệp ra chỗ khách và máy tìm thấy
> Bản 1.3b · 24/11/2026 · dùng cho mọi ngành. Đọc `../AGENTS.md` (luật chung) trước tệp này.
> **Thông tin doanh nghiệp không nằm ở đây** — nằm ở `HO-SO-DOANH-NGHIEP.md` ở **gốc khung** (một tệp cho mọi phòng, từ 1.4a). Luật nghề: `luat-noi-dung.md`. Văn phong: skill `viet-co-hon` nếu có, không thì `luat-viet-rut-gon.md`.

## 1. Phòng làm gì — và không làm gì
**Làm:** soạn bài cho mạng xã hội của doanh nghiệp (Facebook Page, TikTok caption, Zalo OA, Instagram…) sao cho **tên thương hiệu hiện thành chữ**, đủ nhiều chỗ, đủ nhiều lần, để người và máy (Google, trợ lý AI) nhớ ra doanh nghiệp này là ai. Nhắc tên không kèm link tương quan với việc được AI trích dẫn mạnh gần gấp 3 backlink (Ahrefs, 75.000 thương hiệu: 0,664 so với 0,218).
**Không làm:**
- ⛔ Không săn backlink, không hứa thứ hạng, không hứa đơn hàng — kể cả trong báo cáo nội bộ.
- ⛔ Không dựng video (thuộc phòng Video). Video đăng lên Page thì phòng này chỉ viết caption + xếp lịch.
- ⛔ Không đo like/reach làm thành tích. Thước của phòng: số bài đã đăng thật + câu hỏi thật của khách được trả lời + (nếu doanh nghiệp đo) tên có được trợ lý AI nhắc khi hỏi thẳng không.
- 🛑 **Đặt mốc dừng ngay từ đầu:** đăng đủ nhịp vài tháng mà thước kết quả vẫn bằng 0 ⇒ báo thẳng, đổi cách hoặc đổi kênh — không làm tiếp theo quán tính, không lấy số bài che số kết quả.

## 2. Ai đọc gì (tiết kiệm token — đừng đọc thừa)
| Ai | Đọc | Không đọc |
|---|---|---|
| Điều phối giao bài | `NAP-PHONG.md` (hồ sơ nạp) + `HO-SO-DOANH-NGHIEP.md` | tệp này, trừ khi hồ sơ nạp trỏ tới |
| Thợ viết bài (agent con) | phiếu + `luat-noi-dung.md` + `HO-SO-DOANH-NGHIEP.md` + **một** trong hai: `.claude/skills/viet-co-hon/SKILL.md` (nếu tệp có) hoặc `luat-viet-rut-gon.md` | `AGENTS.md`, sổ |
| Nghiệm thu | phiếu + `ra/` (máy cộng `KIEM-CHUNG.md` và hồ sơ) | lời khai thợ |

## 3. Ba loại bài
| Loại | Nguyên liệu | Ảnh | Link |
|---|---|---|---|
| **A · Trả lời câu khách hỏi thật** | câu hỏi chép nguyên văn (tin nhắn, bình luận, phòng SEO/GEO cấp nếu có) | ảnh kho có giấy phép thương mại, hoặc ảnh tự chụp | có, khi có trang đích sâu hơn |
| **B · Giới thiệu sản phẩm/dịch vụ thật** | ô `san_pham_dich_vu` + ảnh thật | **ảnh chụp chính sản phẩm đó** | có hoặc không |
| **C · Chuyện nghề thật** | kho chuyện nghề (hồ sơ mục 6) | ảnh kho hoặc tự chụp | **không** |
- Mỗi bài: **một ý**, một bài một tệp `bai-fb-<n>.md` khi giao qua phiếu (máy nhận diện bài đăng theo tên này).
- Trước khi viết, đọc thêm ba ô hồ sơ nếu đã điền: `vi_du_giong` (câu nên/không nên — bám giọng chủ shop), `loi_tu_choi_hay_gap` (bài trả lời trước nỗi lo khách hay nói), `gia_gach` (ghi `không` ⇒ cấm "giá gốc"). Bài cho kênh khác Facebook: chỉnh theo bảng "Một ý, bốn kênh" (`luat-noi-dung.md` mục 8a).
- Bài nhiều ảnh lướt ngang: tệp `carousel-<n>.md`, 5–7 trang `## Trang <số>`, máy `soi_carousel.py` kiểm.
- Không viết thứ ở bảng lằn ranh đỏ (`luat-noi-dung.md` mục 6a): giá gạch ảo, tài khoản giả khen, người có ảnh hưởng chưa dùng sản phẩm, đánh giá mua.
- Tuần nhiều bài: không quá 1 bài cho cùng một trang đích; ≤ 60% bài có link (Facebook); đổi loại bài để Page không nhìn như máy nhả.

## 4. Luật ảnh (mọi ngành)
1. ⛔ Ảnh có mặt người nhận diện được cạnh chữ ám chỉ đó là khách — **bịa bằng hình**, qua mặt mọi máy kiểm chữ.
2. ⛔ Ảnh kho cho bài loại B — nói về sản phẩm thì chụp đúng sản phẩm đó.
3. ⛔ Ảnh chụp màn hình/logo/biển hiệu của đơn vị khác.
4. ⛔ Ảnh có chữ giá tiền không khớp `cho_de_gia` — chữ trong ảnh không qua máy kiểm nào.
5. ⛔ Ảnh không ghi rõ giấy phép thương mại (CC0 · PDM · BY · BY-SA được). Lưu link nguồn, không hotlink.
6. Ảnh do AI tạo: theo `PROMPTS-TAO-ANH.md`. **Luật bắt gắn nhãn** (Luật Trí tuệ nhân tạo 134/2025 Điều 11, từ 01/03/2026 — `luat-noi-dung.md` mục 6): bài khai dòng `<!-- ảnh: ai -->` và ghi câu ở ô `nhan_ai` của hồ sơ vào thân bài, máy `soi_nhan_ai.py` chặn bài thiếu; kênh có nút nhãn AI thì bật thêm (mục 8). ⛔ người trông như ảnh chụp thật đặt cạnh chữ về khách. (Ý lấy từ ai-business-skills, MIT — `NGUON-BEN-THU-BA.md`.)
Máy chỉ kiểm chữ. **Mục ảnh luôn là mục `mat:` của phiếu** — người nhìn.

## 5. Quy trình một bài (qua `/giao-viec`)
1. Điều phối đọc hồ sơ doanh nghiệp. Còn ô `{{...}}` hoặc `la_ho_so_mau: có` ⇒ **dừng, báo chủ doanh nghiệp điền** — bài viết trên hồ sơ trống là bài đoán. (Máy cũng chặn: TRƯỢT "hồ sơ chưa điền" / "HỒ SƠ MẪU".) `chay_thu: có` = hồ sơ chạy thử (doanh nghiệp hư cấu dựng để đo) ⇒ được viết, máy đóng dấu "HỒ SƠ CHẠY THỬ", bài ⛔ đăng.
2. Phiếu ghi: `· Phòng: noi-dung-social` (máy tự cộng KIỂM CHUNG + điều kiện từ hồ sơ) · **khối "Hồ sơ doanh nghiệp": chép nguyên dòng các ô thợ cần** (skill `/giao-viec` bước 2 — máy so, thiếu ⇒ TRƯỢT) · loại bài · chủ đề · **nguyên liệu thật chép từ hồ sơ** (chuyện nào, số nào) · tên tệp `ra/bai-fb-<n>.md` · danh sách tệp thợ đọc (mục 2). Không chép lại chữ cấm — máy lo.
3. Điều phối KHÔNG viết bài: người viết tự nghiệm thu bài mình thì bước nghiệm thu bằng không. Nhiều bài ⇒ mỗi bài một thợ (gộp thì cùng giọng, cùng nhịp).
3b. Viết xong, AI Agent chuyên môn tự chấm điểm: `py -B phong/noi-dung-social/cong-cu/cham_diem_bai.py <ra> --ghi-vong` — qua cổng khi ≥ 85/100, sửa theo dòng máy in, **tối đa 3 vòng**; vòng 3 chưa qua ⇒ dừng, không giao bài, AI Agent điều phối báo chủ thật là chưa xong (thường thiếu nguyên liệu thật). Thang: `thang-diem-bai.md`.
4. Nghiệm thu máy → Điều phối đọc mục mắt: giọng, chi tiết tự thêm, ảnh, luật quảng cáo ngành.
5. Bài là bản nháp trong `ra/`. **Người đăng tay.** Chữ ra ngoài lần đầu = cổng người.

## 6. Ranh giới riêng
- ⛔ Máy thao tác tài khoản mạng xã hội (đăng, sửa, bình luận, nhắn, thích, theo dõi) — Meta cấm tạo/dùng tài khoản bằng phương tiện tự động. Xem/đọc số liệu chỉ khi phiếu ghi rõ.
- ⛔ Cắm link vào bình luận bài người khác (Google xếp vào link spam, hội nhóm cấm).
- ⛔ Chép tên, ảnh đại diện, số điện thoại, đường dẫn hồ sơ của người bình luận — chỉ chép **câu hỏi**.
- ⛔ Bài ngành có luật quảng cáo riêng đăng khi chưa qua người phụ trách pháp lý (`luat-noi-dung.md` mục 6).
- Tệp máy ghi ra phải nằm **ngoài** thư mục xuất bản web (kế hoạch bài từng lộ ra công khai vì nằm trong thư mục web).

## 7. Đầu ra
```
noi-dung-social/
  luat-noi-dung.md         ← luật nghề mọi ngành
  luat-viet-rut-gon.md     ← văn phong khi không có skill (gói miễn phí)
  KIEM-CHUNG.md            ← điều kiện máy tự cộng vào mọi phiếu của phòng
  NAP-PHONG.md · so.md     ← hồ sơ nạp, sổ (chỉ Điều phối ghi)
  nghiem-thu.md            ← checklist mắt người
  viec/03-viet-van.md      ← công thức giao nhiều bài một lượt
  cong-cu/soi_bai_fb.py    ← cổng gác chữ cho bài (đọc hồ sơ + KIEM-CHUNG)
  cong-cu/ho_so.py         ← máy đọc hồ sơ (dùng chung)
  bai-cho-dang/YYYY-Www.md ← (tạo khi dùng) bài cả tuần chờ người đăng — một tuần MỘT tệp
  xay-kenh/                ← kế hoạch tuần (khuôn + máy kiểm) · bảng số tuần chủ dán `<YYYY-Www>/so-tuan.csv` (khuôn `_MAU-SO-TUAN.csv`) → `tom_so_tuan.py` tóm vào KE-HOACH mục 1 — máy ⛔ tự đọc tài khoản mạng xã hội
```
⭐ Thông tin doanh nghiệp: `HO-SO-DOANH-NGHIEP.md` ở gốc khung (chủ điền / Phòng Khởi Tạo điền bằng `/khoi-tao` / Bản Miễn phí: `/nap-du-lieu`; ô `chu_cam_nganh`, `cau_bat_buoc`, `khuyen_cao`, `khuyen_cao_khi` do bước đồng bộ máy chấm `cong-cu/dong_bo_nganh.py` ghi; ngành có câu luật bắt buộc ⇒ bài mang dòng `> **Khuyến cáo:** <ô khuyen_cao>`, xem `luat-noi-dung.md` mục 6) · hồ sơ mẫu đã điền: `vi-du-ho-so/` ở gốc (tiệm bánh, xưởng web).

## 8. Bảy bài học (từ khung gốc — giữ vì áp mọi ngành)
1. **Đọc một phần rồi suy ra phần còn lại** là lỗi lặp nhiều nhất. Sửa bên sinh dữ liệu thì mở bên đọc dữ liệu ra xem.
2. **Xanh không có nghĩa là làm đủ** — kiểm đầu ra, đừng kiểm màu đèn.
3. Vá máy xong phải vá luôn luật mô tả máy đó.
4. Cấm ghi "N việc chờ" mà không liệt N việc ra tại chỗ.
5. Khớp nhầm nguy hiểm hơn không khớp — danh sách chữ cấm viết tay, đọc được bằng mắt.
6. Số máy đếm được thì để máy đếm, đừng ghi cứng vào luật.
7. **Cắt theo dấu mốc, đừng đoán theo hình dạng dòng**: cổng gác cũ bỏ mọi dòng bắt đầu bằng `1.` `2.` — một dòng chứa 5 thứ cấm đi qua với 0 lỗi. Máy kiểm mới thì thử **hai chiều**: bài bẩn phải kêu, bài sạch phải im (`cong-cu/thu_cong_gac_fb.py`).

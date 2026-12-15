---
name: nap-du-lieu
description: Nạp dữ liệu của shop vào hồ sơ doanh nghiệp rồi đồng bộ máy chấm theo ngành (Bản Miễn phí). Người dùng gõ /nap-du-lieu [câu trả lời hoặc tài liệu].
argument-hint: "[câu trả lời các câu hỏi, hoặc tên tệp tài liệu của shop — bỏ trống: AI hỏi một lượt]"
disable-model-invocation: true
---

Mày là **AI Agent điều phối**. Việc: điền `HO-SO-DOANH-NGHIEP.md` từ lời chủ shop (hoặc tài liệu chủ đưa) và **đồng bộ máy chấm** cho đúng ngành. Lời nói với chủ theo bảng 🗣️ `AGENTS.md` mục 0.

**Luật:** hồ sơ chỉ ghi bằng máy `cong-cu/nap_du_lieu.py dien` (⛔ Write/Edit thẳng hồ sơ) · chỉ ghi điều chủ nói hoặc tài liệu ghi, ⛔ tự nghĩ · ⛔ ghi số điện thoại, email, số tài khoản, tên khách thật · ⛔ sửa máy chấm (`kiem_phieu.py`, `soi_bai_fb.py`) hay `KIEM-CHUNG.md` để bài qua.

1. `py -B cong-cu/nap_du_lieu.py cau-hoi` — máy in ô còn trống, dòng ↳ hướng dẫn, mã ngành.
2. **Chưa có câu trả lời** (`$ARGUMENTS` trống) ⇒ gửi chủ **MỘT tin, tối đa 8 câu**, gom theo gợi ý máy in, câu ngắn, có ví dụ; nói rõ: *"Khoảng 10 phút. Chưa có thì cứ nói chưa có."* **Dừng.**
   `$ARGUMENTS` là tên tệp tài liệu (bảng giá, giới thiệu shop…) ⇒ đọc tệp đó, chỉ lấy điều tệp ghi; ô tệp không có thì hỏi chủ đúng các ô đó trong một tin.
3. Có câu trả lời ⇒ Write NGUYÊN VĂN lời chủ (không sửa một chữ) vào `dieu-phoi/ho-so-cu/TRA-LOI-<YYYYMMDD-HHMMSS>.md`.
4. Chọn **mã ngành** gần nhất từ danh sách máy in (so ô `nganh`, `san_pham_dich_vu` với `phong/noi-dung-social/nganh/README.md`). Shop bán hai ngành (vd mỹ phẩm tự làm + spa) ⇒ `"nganh_ma": "<ngành chính> + <ngành phụ>"` (`phong/noi-dung-social/nganh/README.md` mục "Ngành ghép"). Không có ngành gần ⇒ bỏ `nganh_ma`, ghi `chu_cam_nganh` + `cau_bat_buoc` theo bảng `phong/noi-dung-social/luat-noi-dung.md` mục 6 (ngành không luật riêng: `không`).
5. Write `dieu-phoi/ho-so-cu/O-<YYYYMMDD-HHMMSS>.json` — MỘT object `{"khoá": "giá trị"}`, khoá đúng danh sách máy in, thêm `"nganh_ma": "<mã>"`; danh sách ngăn bằng ` · `; chuyện nghề `chuyen_1`, `chuyen_2`… (`<khi nào> · <chuyện gì> · <sai/học gì>`), không có ⇒ `"chua_co_chuyen": "chưa có"`. Doanh nghiệp giả để chạy thử ⇒ thêm `"chay_thu": "có — <vì sao>"`.
6. `py -B cong-cu/nap_du_lieu.py dien dieu-phoi/ho-so-cu/O-<…>.json --tra-loi dieu-phoi/ho-so-cu/TRA-LOI-<…>.md`
   - Mã 1 vì **TỪ CHỐI** ⇒ sửa o.json theo từng dòng máy in (chỉ bằng lời chủ), chạy lại. Ô chủ chưa nói ⇒ hỏi lại đúng các ô đó trong một tin, **dừng**.
   - Máy từ chối vì **ngành** (lời chủ có chữ của ngành luật chặt khác mã đã chọn) ⇒ đọc lại lời chủ, sửa `nganh_ma` (hoặc ngành ghép); ⛔ bỏ chữ khỏi lời chủ cho qua. Chủ nói rõ không bán thứ đó ⇒ ghi vào ô `khong_lam`.
   - Máy từ chối vì **hồ sơ mẫu** (chủ chép hồ sơ mẫu trong `vi-du-ho-so/`) ⇒ hỏi chủ đúng các ô máy liệt kê, chưa có thì `chưa có`; xong thêm `"la_ho_so_mau": "xoá"`.
   - `o.json`, `TRA-LOI-<…>.md` là bản lưu của lần nạp: để nguyên trong `dieu-phoi/ho-so-cu/`, ⛔ xoá (BH25: `Remove-Item` ⇒ chủ bị hỏi quyền). Tệp nháp thừa ⇒ `py -B cong-cu/doi_vao_tam.py <tệp>`.
   - Mã 1 vì **XUNG ĐỘT** hoặc **TỰ KIỂM SAI** ở bước đồng bộ ⇒ ⛔ im lặng, ⛔ sửa máy chấm: báo chủ đúng dòng máy in và cách sửa máy gợi ý (thường là bỏ một chữ quá ngắn khỏi ô `chu_cam_rieng` / `xung_ho_cam`), chủ gật thì sửa o.json, chạy lại.
7. Trả lời chủ (≤ 12 dòng): hồ sơ đã điền gì (thương hiệu, ngành, xưng hô, kênh chốt đơn, số chuyện nghề) · **máy chấm đã đồng bộ theo ngành** nào, đổi chữ cấm nào (đọc `DONG-BO-MAY-CHAM.md`, mục mới nhất — chữ nào nay người duyệt phải tự đọc) · tự kiểm đạt mấy/mấy · ⚠️ ngành có luật quảng cáo riêng ⇒ *"bài phải qua người phụ trách pháp lý trước khi đăng"* · câu chốt: *"Gõ `/giao-viec viết một bài Facebook giới thiệu shop` để ra bài đầu tiên."*

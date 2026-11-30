# NGHIỆM THU — PHÒNG NỘI DUNG & SOCIAL
> Checklist trước khi đưa bài cho chủ doanh nghiệp đăng. Máy làm phần máy làm được; phần mắt người không bỏ.
> Luật chung: **mục nào không đạt mà vẫn giao thì nói thẳng ra mục đó. Im lặng nặng hơn làm sai.**

## 0. Chặn trước
- [ ] `py -B phong/noi-dung-social/cong-cu/ho_so.py` → **mã 0** (hồ sơ đủ ô). Không đủ ⇒ dừng.
- [ ] Đọc đúng bản mới nhất của bài (một tuần MỘT tệp `bai-cho-dang/YYYY-Www.md`; bài lẻ trong `ra/` của phiếu).

## 1. Máy
- [ ] Mỗi phiếu: `py -B dieu-phoi/giao-viec/kiem_phieu.py <PHIEU.md> <ra/>` → ĐẠT (máy đã cộng KIỂM CHUNG + hồ sơ: chữ cấm chung, xưng hô cấm, chữ cấm riêng, tên thương hiệu, chữ `{{...}}` sót, độ dài, tỉ lệ link).
- [ ] Tệp tuần: `py -B phong/noi-dung-social/cong-cu/soi_bai_fb.py` → 0 lỗi chặn.
- [ ] Sửa máy kiểm ⇒ `py -B phong/noi-dung-social/cong-cu/thu_cong_gac_fb.py` → đạt hết (bài bẩn phải kêu, bài sạch phải im).

## 2. 🔴 Mắt người — máy không làm được
**Cả đợt (đọc liền):**
- [ ] 🎭 Các bài cùng giọng? (cùng câu mở/kết, cùng cụm mào đầu) ⇒ phái lại đúng bài đó, không sửa tay.
- [ ] 🔁 Hai bài cùng ý?
**Từng bài:**
- [ ] 🕵️ **Chi tiết tự thêm** — mỗi con số, ngày, nơi chốn, nhân vật trong bài có trong hồ sơ/phiếu không? Không có ⇒ bịa, phái lại. (Đây là lỗi hay gặp nhất khi hồ sơ sơ sài.)
- [ ] 🗣️ Xưng hô đúng cặp `tu_xung` — `goi_khach` của hồ sơ, giữ suốt.
- [ ] 🏷️ Tên thương hiệu trong ~100 chữ đầu.
- [ ] ⚖️ Ngành có luật quảng cáo riêng (ô `luat_quang_cao_rieng` ≠ `không`) ⇒ bài ghi rõ "cần người phụ trách pháp lý duyệt"; không công dụng chữa bệnh, không "nhất" thiếu chứng minh (`luat-noi-dung.md` mục 6).
- [ ] 📖 Đọc to một lượt; câu dài/ngắn chênh ≥ 3 lần; có một chỗ thừa nhận giới hạn/sai lầm; phép thử "ChatGPT viết được không cần hồ sơ không?" → KHÔNG.
**Ảnh (`AGENTS.md` mục 4):**
- [ ] Mặt người cạnh chữ ám chỉ khách? · Bài loại B dùng ảnh thật của chính sản phẩm? · Logo/màn hình/biển hiệu đơn vị khác? · Chữ giá trong ảnh khớp `cho_de_gia`? · Giấy phép CC0/PDM/BY/BY-SA, có link nguồn?

## 3. Sau khi chủ đăng
- [ ] Câu hỏi thật nghe được ⇒ ghi nguyên văn (⛔ tên, ảnh, số điện thoại người hỏi) — nguyên liệu cho bài loại A.
- [ ] Chuyện nghề mới xảy ra ⇒ chủ thêm một dòng `chuyen_n` vào hồ sơ mục 6.
- [ ] Điều phối ghi sổ phòng một dòng (`ghi_nhat_ky.py --so phong/noi-dung-social/so.md`).

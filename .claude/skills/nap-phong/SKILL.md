---
name: nap-phong
description: Nạp bộ nhớ một phòng ban để làm việc ngay (đọc luật + bộ nhớ phòng ban NAP-PHONG.md, không lục sổ). Người dùng gõ /nap-phong <phòng>, ví dụ /nap-phong noi-dung-social.
argument-hint: "<phòng: noi-dung-social | van-phong>"
disable-model-invocation: true
---

Nạp phòng **$ARGUMENTS** (thư mục `phong/$ARGUMENTS/`). Làm đúng thứ tự:

1. Không có thư mục `phong/$ARGUMENTS/` ⇒ liệt kê các thư mục trong `phong/` (bỏ `_…`) và hỏi lại tên phòng. Dừng.
2. Đọc `phong/AGENTS.md` (luật chung) rồi `phong/$ARGUMENTS/AGENTS.md` (nếu có; phòng chỉ có README ⇒ đọc README).
3. Kiểm hồ sơ: `py -B dieu-phoi/nap-phong/kiem_nap_phong.py --mang $ARGUMENTS` (macOS/Linux: `python3 -B …`).
4. Đọc `phong/$ARGUMENTS/NAP-PHONG.md`:
   - **Đã điền** ⇒ đủ để làm việc; chỉ mở sổ/file khác khi hồ sơ trỏ tới, hoặc bảng điều khiển báo "hồ sơ cũ hơn sổ".
   - **Còn khuôn trống** ("⬜ chưa điền") ⇒ đọc phần đầu `phong/$ARGUMENTS/so.md` (🧭 · 📌 · 🎓) + luật phòng, rồi báo chủ: "Bộ nhớ phòng ban chưa điền — cuối phiên AI Agent điều phối điền lần đầu (khuôn 11 mục, 12–25 KB, mọi khẳng định có `(nguồn: …)`)."
5. Báo lại ≤ 10 dòng: phòng làm gì · đang ở đâu · việc mở · luật cứng đáng nhớ nhất · việc đề xuất kế tiếp.
6. Cuối phiên đụng tới phòng: **ghi đè** `NAP-PHONG.md` cho đúng hiện trạng (luật `phong/AGENTS.md` 8b.9) rồi chạy lại bước 3 — phải 0 lỗi.

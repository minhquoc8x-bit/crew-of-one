# 🗂️ Phòng Văn phòng — phòng mẫu cho nhân viên văn phòng Việt Nam

**Chạy trên Claude.ai bằng skill, không qua Claude Code** — dùng được với Claude gói miễn phí.
Sáu việc: (e) báo cáo theo form công ty/form riêng · (a) Excel gộp, làm sạch, đối chiếu, báo cáo tuần/tháng · (b) email, công văn, biên bản họp · (c) tóm tắt tài liệu · (d) slide · (f) lãi từng đơn bán trên sàn TMĐT.
Dữ liệu thật ở lại máy người dùng: AI chỉ thấy FORM (tên sheet, tiêu đề cột, dữ liệu bịa), viết công thức/file mẫu; người dùng tự dán số thật ở máy.

| Bạn là | Đọc |
|---|---|
| Người dùng cuối (chỉ có claude.ai) | `HUONG-DAN.md` — một trang: bật tính năng, tải zip skill, câu mở đầu |
| Người dựng / sửa phòng | `AGENTS.md` (luật + lý do) → `NAP-PHONG.md` (hiện trạng) → `skill/tro-ly-van-phong/` |
| Điều phối nghiệm thu | `KIEM-CHUNG.md` (tự cộng vào phiếu `· Phòng: van-phong`) + tính lại công thức Excel trên `vi-du/` |

Đóng gói: `py -B dong_goi.py` (mặc định ra `_tam/van-phong/`; `--ra` chỉ nhận thư mục trong `_tam/` hoặc thư mục tạm của Windows) ⇒ `tro-ly-van-phong.zip` (thư mục skill ở gốc zip) + bản dự phòng mô tả không dấu.
`vi-du/` là FORM GIẢ + dữ liệu GIẢ (không vào zip); file .xlsx giả sinh bằng `py -B vi-du/tao_vi_du.py` (ghi ra `_tam/`). `so.md` để trống cho người mua.

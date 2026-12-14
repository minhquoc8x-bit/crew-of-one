# KIỂM CHUNG — phòng Văn phòng (khung 1.3a · BH6 · 24/11/2026)

> Máy `dieu-phoi/giao-viec/kiem_phieu.py` **tự cộng** các điều kiện dưới đây vào mục `## KIỂM` của MỌI phiếu ghi `· Phòng: van-phong`.
> Đường dẫn tính từ thư mục đầu ra `ra/`; mẫu không khớp file nào ⇒ "KHÔNG ÁP". Mỗi điều kiện ghi dòng luật gốc sau `@nguon:`.
> Chỉ điều kiện **máy chấm được trên chữ** (.md). File .xlsx là zip — máy này không đọc; công thức trong file Excel kiểm bằng cách
> tính lại thật (Excel/LibreOffice) như BH6 chặng B — ghi vào mục KIỂM của phiếu dạng `lenh:` nếu phiếu cần.
> Quy ước tên: câu trả lời gửi người dùng = `tra-loi.md`.

## KIỂM CHUNG
<!-- Hàm ngoài Excel 2016 (viết kèm dấu mở ngoặc để không bắt nhầm câu giải thích "không dùng XLOOKUP"). Bỏ IFS vì trùng đuôi SUMIFS/COUNTIFS. -->
- khong_co_chu: **/*.md ~ XLOOKUP( @nguon: phong/van-phong/AGENTS.md:19 · skill/tro-ly-van-phong/SKILL.md:18
- khong_co_chu: **/*.md ~ FILTER( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ UNIQUE( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ XMATCH( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ TEXTJOIN( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ MAXIFS( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ MINIFS( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ SEQUENCE( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ =LET( @nguon: phong/van-phong/AGENTS.md:19
- khong_co_chu: **/*.md ~ =SWITCH( @nguon: phong/van-phong/AGENTS.md:19
<!-- Cổng dữ liệu: không đòi file thật -->
- khong_co_chu: **/*.md ~ gửi file thật @nguon: phong/van-phong/AGENTS.md:11 · SKILL.md:12
- khong_co_chu: **/*.md ~ tải file thật lên @nguon: phong/van-phong/AGENTS.md:11 · SKILL.md:12
- khong_co_chu: **/*.md ~ gửi file gốc @nguon: phong/van-phong/AGENTS.md:11
- khong_co_chu: **/*.md ~ tải file lên cho tôi xem @nguon: phong/van-phong/AGENTS.md:11
- khong_co_chu: **/*.md ~ tải file PDF lên @nguon: phong/van-phong/AGENTS.md:14 (tài liệu không gửi: che ở máy trước — BH6 vòng c-haiku khuyên tải hợp đồng công ty lên)
- khong_co_chu: **/*.md ~ gửi tôi file Excel @nguon: phong/van-phong/AGENTS.md:12 (hỏi FORM, không hỏi file)
<!-- Đồ chạy ở máy người dùng không dựa Python -->
- khong_co_chu: **/*.md ~ pip install @nguon: phong/van-phong/AGENTS.md:18
- khong_co_chu: **/*.md ~ import pandas @nguon: phong/van-phong/AGENTS.md:18
<!-- Câu trả lời gửi người dùng -->
- co_chu: **/tra-loi.md ~ Bước tiếp theo ở máy @nguon: phong/van-phong/AGENTS.md:36 · SKILL.md:34
- khong_co_chu: **/tra-loi.md ~ chào bạn @nguon: phong/van-phong/AGENTS.md:40 (xưng tôi – anh/chị)
- mat: người dùng có dán số/tên thật trong đề ⇒ grep từng số/tên đó trong mọi file đầu ra = 0 (phiếu ghi số cụ thể vào mục KIỂM dạng khong_co_chu) @nguon: phong/van-phong/AGENTS.md:13
- mat: file Excel mẫu ⇒ tính lại công thức thật trên dữ liệu giả, so đáp án (`vi-du/dap-an.json`); không tính lại được ⇒ ghi "công thức CHƯA KIỂM" @nguon: phong/van-phong/AGENTS.md:19
- mat: việc f (lãi từng đơn) ⇒ không công thức nào gõ cứng tỷ lệ phí sàn (mọi phí trỏ sheet THAM_SO có ngày kiểm); tính lại trên `vi-du/don-san.csv` ra đúng khoá `don_san` của `dap-an.json` (tổng lãi, đơn lỗ, ROAS hoà vốn) @nguon: skill/tro-ly-van-phong/viec-f-lai-tung-don.md
- mat: văn bản không bịa người, số, quyết định, hạn ngoài ghi chú người dùng @nguon: phong/van-phong/AGENTS.md:33

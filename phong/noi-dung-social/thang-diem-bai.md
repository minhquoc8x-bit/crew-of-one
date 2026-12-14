# THANG ĐIỂM BÀI + CỔNG 3 VÒNG (bản 1.0 · 12/12/2026)

> Máy chấm: `phong/noi-dung-social/cong-cu/cham_diem_bai.py` · phép thử: `cong-cu/thu_cham_diem_bai.py` (9 ca).
> Dùng cho bài mạng xã hội `bai-fb-*.md` (phòng này) và bài trên web `bai-web-*.md` (phòng SEO/GEO của Bản Trọn bộ, chữ theo luật phòng này).
> Nguồn ý: [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog), giấy phép MIT (xem 12/12/2026): thang 100 điểm chia 5 nhóm, máy chấm trước rồi người mới xét, vòng sửa có giới hạn 3 lần. Viết lại từ đầu cho tiếng Việt, không chép mã hay chữ của họ. Tiêu chí là luật của chính khung: `luat-viet-rut-gon.md` (và luật phòng SEO/GEO cho bài web). Ghi công đủ ở `NGUON-BEN-THU-BA.md` (gốc khung).

## 1. Ngưỡng
| Điểm | Mức | Làm gì |
|---|---|---|
| ≥ 85, không lỗi chặn | **Qua cổng** | giao bài cho chủ duyệt và đăng |
| 70–84 | Sửa rồi chấm lại | sửa nhóm điểm thấp nhất theo dòng "việc cần sửa" máy in ra |
| < 70, hoặc có lỗi chặn | Viết lại | viết lại từ nguyên liệu thật; lỗi chặn (còn `{{…}}`, tệp rỗng) luôn không qua dù điểm cao |

Điểm không thay máy kiểm chữ cấm (`soi_bai_fb.py`, KIỂM CHUNG): bài phải **qua cả hai**. Điểm đo chất lượng; KIỂM CHUNG đo luật.

## 2. Bài mạng xã hội `bai-fb-*.md` — 100 điểm
| Nhóm | Điểm | Máy đo gì | Luật gốc |
|---|---|---|---|
| Dữ liệu thật | 30 | có con số/ngày/giờ (10) · có tên doanh nghiệp hoặc cách tự xưng (5) · có một chi tiết lấy từ hồ sơ — sản phẩm, chuyện nghề, câu khách hỏi (10) · có chỗ thừa nhận giới hạn, sai lầm hoặc điều không làm (5) | `luat-viet-rut-gon.md` mục 1, 6 |
| Nhịp | 20 | câu đầu ≤ 20 tiếng (8) · câu dài nhất ≥ 3 lần câu ngắn nhất (8) · câu trung bình ≤ 25 tiếng (4) | mục 4 |
| Không sáo | 25 | trừ 5 điểm mỗi cụm của mục 3 ("trong thời đại ngày nay", "giải pháp tối ưu", "vô cùng"…) | mục 3 |
| Giọng | 10 | không VIẾT HOA cả chữ (5) · tối đa 1 dấu chấm than (5) | mục 7 |
| Lời mời | 15 | hai đoạn cuối có lời mời + cách liên hệ (ô `kenh_chot_don`) | mục 7 |

## 3. Bài trên web `bai-web-*.md` — 100 điểm
Đầu bài ghi một dòng `<!-- câu khách gõ: … -->`, lấy từ `tu-khoa.csv` hoặc ô `cau_khach_hay_hoi` (không tự nghĩ).
| Nhóm | Điểm | Máy đo gì |
|---|---|---|
| Nội dung | 30 | dữ liệu thật như bài FB (15) · không sáo (10) · ≥ 600 tiếng (5) |
| SEO | 25 | đúng một tiêu đề `#` (5) · ≥ 3 mục `##` (5) · câu khách gõ có trong tiêu đề `#`, đoạn mở, một mục `##` (5 + 5 + 5) |
| Tin cậy | 15 | người viết hoặc tên doanh nghiệp (5) · có nguồn: link hoặc dòng `Nguồn:` (5) · ngày cập nhật dd/mm/yyyy (5) |
| Kỹ thuật | 15 | tiêu đề không nhảy cấp (5) · ảnh có chữ mô tả `![…]` (5) · không đoạn nào quá 120 tiếng (5) |
| AI trích | 15 | đoạn mở trả lời thẳng trong ≤ 60 tiếng (5) · ≥ 3 tiêu đề là câu hỏi của khách (5) · có danh sách hoặc bảng (5) |

## 4. Cổng 3 vòng
1. AI Agent chuyên môn viết xong ⇒ chạy `py -B phong/noi-dung-social/cong-cu/cham_diem_bai.py <ra> --ghi-vong`. Máy ghi một dòng vào `cham-diem.tsv` (cạnh thư mục `ra/`, không nằm trong `ra/`) và in số vòng.
2. Chưa qua cổng ⇒ sửa đúng các dòng "việc cần sửa", chấm lại. Tối đa **3 vòng**.
3. Vòng 3 vẫn chưa qua ⇒ máy in **DỪNG** (mã 3). Không giao bài đó. AI Agent điều phối báo chủ thật: bài chưa đạt, điểm bao nhiêu, thiếu gì — thường là thiếu nguyên liệu thật trong hồ sơ, việc đó chỉ chủ bổ sung được. Lần chấm thứ 4 máy không chấm nữa.
4. Lúc kiểm định brief giao việc, KIỂM CHUNG chạy máy này **không ghi gì** (`lenh:`): mọi bài phải ≥ 85, không thì TRƯỢT.

## 5. Giới hạn (nói thật)
- Máy đếm chữ, không hiểu nghĩa: bài đủ điểm vẫn có thể nhạt hoặc sai sự thật. Dòng `mat:` của KIỂM CHUNG (giọng, chi tiết tự thêm, ảnh, luật ngành) vẫn do người đọc.
- "Một chi tiết từ hồ sơ" khớp theo cặp hai tiếng liền nhau; viết lại bằng chữ khác hẳn thì máy không nhận ra.
- Ngưỡng 85 đặt cho khung này; claude-blog dùng thang và ngưỡng khác, không so điểm hai bên với nhau.

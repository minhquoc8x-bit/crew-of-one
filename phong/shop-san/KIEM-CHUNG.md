# KIỂM CHUNG — phòng Shop trên sàn (vòng 16 · 23/12/2026)

> Máy `dieu-phoi/giao-viec/kiem_phieu.py` **tự cộng** các điều kiện dưới vào mục `## KIỂM` của MỌI phiếu ghi `· Phòng: shop-san`.
> Chữ cấm **riêng** của doanh nghiệp đọc từ `HO-SO-DOANH-NGHIEP.md` qua `{ho_so.<ô>}` (danh sách ` · ` ⇒ mỗi mục một điều kiện; ô `không` ⇒ KHÔNG ÁP). `{ra}` = thư mục đầu ra của phiếu.
> Máy nghiệm phòng: `phong/shop-san/cong-cu/kiem_shop.py` — tìm trong `{ra}`: `ban-thao.json` (chữ dán lên sàn qua kiem_bai_san: chữ cấm, kéo khách ra ngoài sàn, hứa doanh số, bằng chứng bịa, đổi quà lấy đánh giá, con số sàn từ luat-san.tsv) · `bao-cao-dung.json` (bộ shop: đủ tệp, bìa từng sàn, đúng cỡ, dưới trần dung lượng, nguồn gốc từng tấm `ai_tao: không`, ≥ 3 khuôn) · `bao-cao-video.json` (hai bản theo sàn, mọi dòng luật sàn đạt, clip thật, cảnh động liền, phủ kín khung) · `bao-cao-tuan.json` (lãi khớp tổng, không có cột người mua trên đĩa). Không có tệp nào ⇒ KHÔNG ÁP.
> Quy ước tên: bản thảo shop = `ban-thao.json` · bộ shop máy dựng = thư mục có `bao-cao-dung.json` (dung_shop.py sinh) · video = `bao-cao-video.json` (dung_video_san.py sinh) · trang tổng kết = `tong-ket.html` · báo cáo tuần = `bao-cao-tuan.json` (bao_cao_tuan.py sinh).

## KIỂM CHUNG
<!-- Phòng này DÙNG hồ sơ doanh nghiệp: phiếu phải chép nguyên dòng các ô dưới. -->
- ho_so: thuong_hieu · nganh · khach_hang · san_pham_dich_vu · khong_lam · tu_xung · goi_khach · xung_ho_cam · chu_cam_rieng · chu_cam_nganh · cau_bat_buoc · khuyen_cao · khuyen_cao_khi · cho_de_gia · da_co_khach_tra_tien · nhan_dien · san_ban · loai_nguoi_ban @nguon: phong/shop-san/AGENTS.md mục 1, 3 (chữ dán lên sàn chỉ từ hồ sơ + lời chủ shop)
- lenh: py -B phong/shop-san/cong-cu/kiem_shop.py {ra} --khong-co-thi-bo-qua @nguon: phong/shop-san/AGENTS.md mục 3 (ảnh thật, không bịa, luật sàn từ tệp dữ liệu)
- khong_co_chu: **/*.md ~ {ho_so.chu_cam_rieng} @nguon: AGENTS.md mục 3 luật 7
- khong_co_chu: **/*.md ~ {ho_so.xung_ho_cam} @nguon: AGENTS.md mục 3 luật 7
- khong_co_khuon: **/*.md @nguon: HO-SO-DOANH-NGHIEP.md đầu tệp (không nộp chữ {{...}} sót)
- khong_co_chu: **/*.md ~ SHOPEE_PARTNER_KEY= @nguon: phong/shop-san/AGENTS.md mục 3 luật 7 (khoá chỉ ở biến môi trường)
- khong_co_chu: **/*.md ~ TIKTOK_APP_SECRET= @nguon: phong/shop-san/AGENTS.md mục 3 luật 7
- mat: ảnh sản phẩm là ảnh chụp thật, màu sản phẩm trên ảnh ghép giống hàng thật (so thư mục so-sanh/); không chứng nhận, số bán, đánh giá bịa; chữ hai sàn khác nhau; việc của chủ shop (đăng ký, đăng bài, nhắn khách, tiền) ghi rõ trong DOC-TRUOC.md, máy không làm thay @nguon: phong/shop-san/AGENTS.md mục 0, 3

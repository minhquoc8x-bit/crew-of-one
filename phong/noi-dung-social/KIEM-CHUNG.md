# KIỂM CHUNG — phòng Nội dung & Social (bản 1.3b · BH7 · 24/11/2026)

> Máy `dieu-phoi/giao-viec/kiem_phieu.py` **tự cộng** các điều kiện dưới đây vào mục `## KIỂM` của MỌI phiếu ghi phòng này
> (dòng tiêu đề phiếu có `· Phòng: noi-dung-social`, hoặc một dòng `Phòng: noi-dung-social`). Điều phối khỏi chép lại.
> **Hai lớp:** chữ cấm **chung** (luật nghề, mọi ngành) ghi thẳng ở đây · chữ cấm **riêng** của doanh nghiệp đọc từ `HO-SO-DOANH-NGHIEP.md` (GỐC khung, một tệp mọi phòng — BH9) qua `{ho_so.<ô>}` — máy thay bằng giá trị ô, danh sách ` · ` thành mỗi mục một điều kiện. Ô ghi `không` ⇒ KHÔNG ÁP.
> Máy còn tự thêm hai dòng **hồ sơ**: (1) còn ô `{{...}}` chưa điền (kể cả `{{THUONG_HIEU}}`) hoặc `la_ho_so_mau: có` ⇒ TRƯỢT; `chay_thu: có` ⇒ ĐẠT kèm dấu "HỒ SƠ CHẠY THỬ" · (2) phiếu chưa chép nguyên dòng ô hồ sơ thợ cần ⇒ TRƯỢT.
> Đường dẫn tính từ `ra/`; `*`, `**` = mọi file khớp (không file nào khớp ⇒ KHÔNG ÁP). `@nguon:` = dòng luật gốc. Luật đổi ⇒ sửa ở đây cùng lúc.
> Chỉ điều kiện máy chấm được. Văn phong, chi tiết tự thêm, ảnh, luật quảng cáo ngành ⇒ dòng `mat:`.
> Quy ước tên: bài mạng xã hội = `bai-fb-*.md` (một bài một tệp, `*` là số thứ tự: bài 1 là bai-fb-1.md) — máy biết tệp nào là bài đăng; tên lệch ⇒ máy kiểm phiếu TRƯỢT dòng "quy ước tên".

## KIỂM CHUNG
<!-- (BH9) Phòng này DÙNG hồ sơ doanh nghiệp: máy đòi ô chung + ô "Riêng phòng noi-dung-social" điền đủ, và phiếu chép nguyên dòng các ô dưới. -->
- ho_so: thuong_hieu · tu_xung · goi_khach · xung_ho_cam · chu_cam_rieng · chu_cam_nganh · kenh_chot_don · cho_de_gia · da_co_khach_tra_tien · luat_quang_cao_rieng @nguon: luat-noi-dung.md đầu tệp (thông tin doanh nghiệp = HO-SO-DOANH-NGHIEP.md)
<!-- Chữ cấm CHUNG — so sánh/công kích, kết bài sáo, tự khen không chứng minh (mọi ngành) -->
- khong_co_chu: **/*.md ~ rẻ hơn @nguon: luat-noi-dung.md mục 7
- khong_co_chu: **/*.md ~ tốt hơn @nguon: luat-noi-dung.md mục 7
- khong_co_chu: **/*.md ~ đối thủ @nguon: luat-noi-dung.md mục 7
- khong_co_chu: **/*.md ~ nơi khác chỉ @nguon: luat-noi-dung.md mục 7
- khong_co_chu: **/*.md ~ đừng mắc bẫy @nguon: luat-noi-dung.md mục 7
- khong_co_chu: **/*.md ~ tóm lại @nguon: luat-noi-dung.md mục 7 · luat-viet-rut-gon.md mục 3
- khong_co_chu: **/*.md ~ tốt nhất @nguon: luat-noi-dung.md mục 6 (Luật Quảng cáo — "nhất" không chứng minh)
- khong_co_chu: **/*.md ~ rẻ nhất @nguon: luat-noi-dung.md mục 6
- khong_co_chu: **/*.md ~ số một @nguon: luat-noi-dung.md mục 6
- khong_co_chu: **/*.md ~ uy tín số 1 @nguon: luat-noi-dung.md mục 6 · luat-viet-rut-gon.md mục 3
<!-- Bịa bằng chứng xã hội (mọi ngành) -->
- khong_co_chu: **/*.md ~ tin dùng @nguon: luat-noi-dung.md mục 2 ("hơn N khách tin dùng")
- khong_co_chu: **/*.md ~ khách hàng tin tưởng @nguon: luat-noi-dung.md mục 2
<!-- Riêng của doanh nghiệp — đọc từ HO-SO-DOANH-NGHIEP.md -->
- khong_co_chu: **/*.md ~ {ho_so.xung_ho_cam} @nguon: luat-noi-dung.md mục 9 (xưng hô theo hồ sơ)
- khong_co_chu: **/*.md ~ {ho_so.chu_cam_rieng} @nguon: luat-noi-dung.md mục 7
- khong_co_chu: **/*.md ~ {ho_so.chu_cam_nganh} @nguon: luat-noi-dung.md mục 6 (luật quảng cáo ngành — BH9)
- khong_co_khuon: **/*.md @nguon: HO-SO-DOANH-NGHIEP.md đầu tệp (bài không nộp với chữ {{...}} sót)
<!-- (BH8) Chi tiết ám chỉ khách khi hồ sơ ghi CHƯA có khách trả tiền — máy chỉ bắt được cụm chữ, ý ngầm ("không phải lỗi của khách") vẫn là mục mắt.
     BH7b vòng 11 "Menu của một quán" · BH7 vòng 4 "làm menu PDF cho khách" (hồ sơ: chưa có khách). Câu hỏi chung tới người đọc ("menu của một tiệm bánh") KHÔNG bị chặn. -->
- khong_co_chu: **/bai-fb-*.md ~ một quán @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2 (chưa có khách ⇒ cấm mọi chuyện khách)
- khong_co_chu: **/bai-fb-*.md ~ cho khách @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2
- khong_co_chu: **/bai-fb-*.md ~ một khách @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2
- khong_co_chu: **/bai-fb-*.md ~ khách quen @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2
- khong_co_chu: **/bai-fb-*.md ~ vị khách @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2
- khong_co_chu: **/bai-fb-*.md ~ khách cũ @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2
- khong_co_chu: **/bai-fb-*.md ~ khách đầu tiên @khi: da_co_khach_tra_tien = chưa @nguon: luat-noi-dung.md mục 2
<!-- Riêng bài mạng xã hội (bai-fb-*.md) -->
- co_chu: **/bai-fb-*.md ~ {ho_so.thuong_hieu} @nguon: AGENTS.md mục 1 · luat-noi-dung.md mục 8 (tên hiện thành chữ)
- co_chu: **/bai-fb-*.md ~ {ho_so.tu_xung} @nguon: luat-noi-dung.md mục 9 (xưng hô đúng cặp hồ sơ — bắt bài tự xưng sai, vd "đội" khi hồ sơ ghi "Xưởng"; đo BH7 vòng 4)
- so_chu: **/bai-fb-*.md <= 200 @nguon: luat-noi-dung.md mục 8 (80–200 chữ)
- so_chu: **/bai-fb-*.md >= 40 @nguon: soi_bai_fb.py (dưới 40 chữ không có chỗ cho một ý thật)
- ty_le_co_link: **/bai-fb-*.md <= 60 khi_toi_thieu 2 @nguon: AGENTS.md mục 3 (≤ 60% bài có link trong một đợt; phiếu 1 bài ⇒ không áp)
- mat: bài mạng xã hội — tên thương hiệu trong ~100 chữ đầu; xưng hô đúng cặp hồ sơ; 0 chi tiết không có trong hồ sơ/phiếu (khách, số, ngày, nơi chốn) — soi TỪNG câu nói về khách/đơn/số: có nguyên văn trong kho chuyện nghề không (máy chỉ bắt cụm chữ, không bắt ý ngầm); số tiền khớp ô cho_de_gia; ngành có luật quảng cáo riêng ⇒ đã ghi cần người phụ trách pháp lý duyệt; ảnh theo AGENTS.md mục 4; checklist luat-noi-dung.md mục 9 @nguon: luat-noi-dung.md mục 2, 6, 9

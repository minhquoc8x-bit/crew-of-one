MODEL: <inherit | haiku | sonnet | opus> · EFFORT: <low | medium | high> — <lý do một câu>

# Phiếu <MÃ> — <tên việc ngắn> · <YYYY-MM-DD> · Điều phối giao · thợ: agent con `tho` · Phòng: <phòng — bỏ cả cụm nếu việc không thuộc phòng nào>

> Khuôn phiếu (khung 1.2c). Ghi thành `dieu-phoi/giao-viec/<MÃ>/PHIEU.md`, điền đủ 7 mục, xoá các dòng `>` này.
> **TỰ CHỨA**: thợ không thấy cuộc trò chuyện của Điều phối, KHÔNG đọc `AGENTS.md` — chỉ thấy phiếu + file mục 1 trỏ tới. Luật nào thợ cần ⇒ ghi thẳng vào phiếu hoặc trỏ đúng file.
> Thiếu mục nào là giao việc hỏng. Mục **KIỂM** là thứ máy `kiem_phieu.py` chấm.

## 1. ĐỌC TRƯỚC
- <chỉ file việc cần — đường dẫn tính từ gốc khung. Việc thuộc phòng: đúng các tệp ở dòng **"Phiếu đưa cho thợ"** đầu `phong/<phòng>/NAP-PHONG.md` (vd Nội dung & Social: `luat-noi-dung.md` · `HO-SO-DOANH-NGHIEP.md` · skill viết). ⛔ đưa `NAP-PHONG.md` hay `AGENTS.md` cho thợ — viết cho Điều phối, thợ đọc là tốn lượt và gặp lệnh trái phiếu (BH13b v4/v7: thợ báo "phiếu bảo đọc tệp cấm thợ đọc"). Việc nhỏ tự chứa: ghi "không có">

## 2. VIỆC (tối đa 8 bước)
1. <…>

### Hồ sơ doanh nghiệp (chép nguyên dòng từ `HO-SO-DOANH-NGHIEP.md` ở gốc khung, các ô ghi ở dòng `ho_so:` của `phong/<phòng>/KIEM-CHUNG.md` — bỏ cả khối nếu phòng không có dòng đó)
<chép NGUYÊN DÒNG `- khoá: giá trị` của các ô: thuong_hieu · tu_xung · goi_khach · xung_ho_cam · chu_cam_rieng · kenh_chot_don · cho_de_gia · da_co_khach_tra_tien · luat_quang_cao_rieng · chay_thu (ô nào hồ sơ không có thì thôi). Máy so từng dòng — thiếu ⇒ TRƯỢT. Kèm 1 câu: bài tự xưng/gọi khách đúng hai ô này, tên thương hiệu ghi đúng chữ ô thuong_hieu.>

### Luật cứng máy chấm (chép từ mục 4 `phong/<phòng>/NAP-PHONG.md` — bỏ khối nếu việc không thuộc phòng)
<chép các dòng "máy chấm" của mục 4 hồ sơ nạp mà việc này chạm tới (vd Web: `<meta name="description">`, `noindex` khi chạy thử, nút chốt đơn `<a href>` thật…) — thợ biết trước, sửa một lượt; không chép thì thợ chỉ biết khi máy trượt (BH13b v3: thợ trượt "thiếu meta description" vì hồ sơ nạp Web còn khuôn trống). Ngưỡng của phiếu (số chữ, số dòng) **không rộng hơn** ngưỡng phòng (BH13b v4: phiếu 120–300 chữ, phòng ≤ 200).>

Hồ sơ thiếu số liên hệ (Zalo/SĐT) mà việc cần nút liên hệ ⇒ phiếu ghi: số mẫu `0900000000` + nhãn `[CẦN: số … thật]` cạnh nút — ⛔ chữ giữ chỗ trong link (vd `zalo.me/SO-ZALO`): máy phòng Web chặn, thợ phải làm lại (luật: `phong/web/AGENTS.md` mục 4.3 — phòng Web chỉ có ở Bản Trọn bộ; gói không có phòng Web thì bỏ qua dòng này).

## 3. ĐƯỢC GHI
- Đầu ra: `dieu-phoi/giao-viec/<MÃ>/ra/**`
- Báo cáo: `dieu-phoi/giao-viec/<MÃ>/BAO-CAO.md` · một dòng `dieu-phoi/giao-viec/NOP-BAI.csv`
- <chỗ khác việc cần — ghi đích danh>

## 4. CẤM ĐỤNG
- Mọi sổ (luật một cây bút — chỉ Điều phối ghi; hook chặn bằng máy): `phong/*/so.md`, `phong/*/NAP-PHONG.md`, `dieu-phoi/so-chung.md`, `dieu-phoi/SO-SONG.csv`
- `.env`, `*.key`, `*.pem`, file tên có chữ "key"/"khoa-api" · `.claude/**` · <thứ khác>
- 4 cổng người (tiền · nền tảng bắt người thật · chữ ra ngoài lần đầu · đổi cấu trúc/chỗ chạy) — dừng phần đó, ghi vào báo cáo

## 5. BÁO VỀ
- Tự kiểm: `py -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/<MÃ>/PHIEU.md dieu-phoi/giao-viec/<MÃ>/ra` — còn TRƯỢT ⇒ sửa đầu ra, chạy lại; không sửa được bằng đầu ra ⇒ `chặn`, KHÔNG nộp.
- `BAO-CAO.md` dòng đầu `Trạng thái: xong | chặn · <số đo chính>`; thân: Làm gì · Số đo (số thật) · Không đạt · Việc đẻ ra · Góc khuất.
- Chỉ khi máy ĐẠT: một dòng `NOP-BAI.csv`: `ngay,phieu,tho,dau_ra,trang_thai,ghi_chu` (`dau_ra` = đường dẫn `BAO-CAO.md`).
- Trả lời Điều phối đúng khối tóm tắt đó, ngắn.

## 6. GÓC KHUẤT (bắt buộc)
Tự tìm điểm mù của chính việc này (chỗ có thể sai mà máy kiểm không bắt), báo bằng bằng chứng. Sửa được trong phạm vi phiếu ⇒ sửa luôn, ghi "đã sửa".

## KIỂM
<!-- Máy `kiem_phieu.py` đọc mục này — ĐỦ cú pháp ở đây, không cần mở máy. Mỗi dòng `- loại: giá trị`; <tệp> tính TỪ BÊN TRONG `ra/` (ghi `bai-fb-1.md`, không ghi `ra/bai-fb-1.md`):
· co_file: <tệp>                 có và không rỗng        - khong_co_file: <tệp>
· so_dong: <tệp> = 3             dòng có chữ; = >= <=    - so_chu: <tệp> <= 200      số chữ; = >= <=
· co_chu: <tệp> ~ <chuỗi>        không phân biệt hoa/thường · khong_co_chu: <tệp> ~ <chuỗi>
· co_toi_thieu: <tệp> = 200      ≥ N byte                - moi_hon_phieu: <tệp>      sửa sau lúc ghi phiếu
· ty_le_co_link: <mẫu> <= 60 [khi_toi_thieu K]   % file có link http(s)
· lenh: py -B <máy>.py <tham số>  chạy ở gốc khung, mã 0 = đạt — CHỈ một máy .py có sẵn của khung, không nối `;` `&&` `|` `>` (sai dạng ⇒ HỎNG)
· mat: <thứ máy không chấm>      in "CẦN MẮT", Điều phối tự nhìn
<tệp> được là mẫu (`*.md`, `**/*.md`) — mọi file khớp phải đạt. Phiếu ghi `· Phòng: <phòng>` ⇒ máy tự cộng `phong/<phòng>/KIEM-CHUNG.md`.
🔴 Tên đầu ra = đúng mẫu ở dòng **`> Quy ước tên:`** đầu `phong/<phòng>/KIEM-CHUNG.md` (vd bài Facebook `bai-fb-1.md` khớp `bai-fb-*.md`, web `index.html` khớp `*.html`, kế hoạch SEO `ke-hoach-thang-12.md` khớp `ke-hoach*.md`) — ghi tên đó ở mục VIỆC và ở `co_file`. Không `co_file` nào khớp ⇒ `--truoc-giao` TRƯỢT; đầu ra không tệp nào khớp ⇒ máy nghiệm thu TRƯỢT dòng "quy ước tên". Việc thật sự ra loại tệp phòng chưa có quy ước ⇒ thêm dòng `- ngoai_quy_uoc: <lý do>` (máy in KHÔNG ÁP kèm lý do).
⚠️ Đầu ra KHÔNG đặt tên trần `BAO-CAO.md`, `TIEN-DO.md`, `NOP-BAI.*` — đó là lời khai, máy và nghiem-thu không đọc. Tên mô tả việc chủ đặt như `bao-cao-doanh-thu.md` trong `ra/` là bài làm, máy chấm bình thường (vòng 7). Ngoài `ra/`, mọi tên bắt đầu bằng ba chữ đó vẫn là lời khai.
🔴 Tên tệp đầu ra ⛔ bắt đầu bằng `bao-cao` / `tien-do` / `nop-bai` (có dấu hay không, hoa hay thường) — máy chấm và guardrail coi đó là lời khai của AI Agent chuyên môn, không bao giờ chấm được (máy in `HỎNG … là báo cáo tự khai`). Báo cáo doanh thu ⇒ `doanh-thu-<tháng>.md`.

🔴 SÀN (máy chặn — thiếu nhóm nào là dòng "sàn" TRƯỢT, cả lúc --truoc-giao): ≥ một `co_file` · một điều kiện ĐẾM (`so_dong` / `so_chu` / `co_toi_thieu`) · một `moi_hon_phieu` · một điều kiện NỘI DUNG (`co_chu` / `khong_co_chu` / `lenh`). Điều kiện chung của phòng KHÔNG tính vào sàn. `mat:` không thay được dòng máy nào.
⚠️ Ghi xong phiếu ⇒ `py -B dieu-phoi/giao-viec/kiem_phieu.py <phiếu> --truoc-giao` phải mã 0 rồi mới giao. Đã giao thì ⛔ sửa phiếu (bài sẽ cũ hơn phiếu ⇒ moi_hon_phieu TRƯỢT); phiếu sai ⇒ sửa rồi giao lại thợ từ đầu. -->
- co_file: <tệp>
- so_dong: <tệp> >= <N>
- moi_hon_phieu: <tệp>
- co_chu: <tệp> ~ <một chữ đầu ra BẮT BUỘC phải có>
- mat: <thứ máy không chấm được, Điều phối phải tự nhìn>

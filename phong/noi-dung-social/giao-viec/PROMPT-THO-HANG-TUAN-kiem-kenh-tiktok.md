MODEL: tuỳ gói (haiku/sonnet đủ) · EFFORT: medium — mỗi đầu tuần, chủ doanh nghiệp mở khung (`MO.bat`) và dán: `Đọc và làm đúng phong\noi-dung-social\giao-viec\PROMPT-THO-HANG-TUAN-kiem-kenh-tiktok.md`

# VÒNG XÂY KÊNH HẰNG TUẦN · CHẶNG 1/4 — ĐO KÊNH (TikTok, Facebook Page, kênh khác trong hồ sơ)
Vòng tuần: **1 ĐO (phiếu này)** → 2 KẾ HOẠCH `PROMPT-THO-HANG-TUAN-2-ke-hoach-tuan.md` → Điều phối soát → 3 LÀM `PROMPT-THO-HANG-TUAN-3-lam-noi-dung.md` → chủ duyệt → 4 ĐĂNG TAY (`PROMPT-THO-HANG-TUAN-4-dat-lich-dang.md` — gác, chủ đăng tay).
Thước cuối của cả vòng: **khách có tìm tới doanh nghiệp không** — không phải lượt xem.

## 1. ĐỌC
- `HO-SO-DOANH-NGHIEP.md` (ô `thuong_hieu`, `kenh_dang`, `nhip_dang`).
- Số tuần trước: `phong/noi-dung-social/xay-kenh/<tuần trước>/SO-LIEU.md` (lượt đầu: chưa có — ghi "lượt đầu").
- Kế hoạch tuần trước: `xay-kenh/<tuần trước>/KE-HOACH.md`.

## 2. VIỆC
1. **Lấy số — chỉ đọc giao diện.** Nguồn số, theo thứ tự ưu tiên: (a) chủ tự mở TikTok Studio, Meta Business Suite, Zalo OA rồi dán số vào **bảng số tuần** `xay-kenh/<YYYY-Www>/so-tuan.csv` (chép `xay-kenh/_MAU-SO-TUAN.csv`; mỗi bài một dòng; ô không đọc được để trống, ⛔ ghi 0) — tệp xuất thô thì để ở `so-tho.txt`. Máy chỉ đọc tệp này, ⛔ máy tự đọc tài khoản; kiểm bảng: `py -B phong/noi-dung-social/xay-kenh/tom_so_tuan.py phong/noi-dung-social/xay-kenh/<YYYY-Www>/so-tuan.csv` (mã 1 ⇒ báo chủ ô sai, ⛔ tự sửa số); (b) nếu phiếu được mở kèm trình duyệt điều khiển và chủ đã đăng nhập: **chỉ xem** trang số liệu, ≤ 3 trang rồi nghỉ, thấy 403/captcha/"xác nhận danh tính" ⇒ dừng ngay. ⛔ gọi API nội bộ · ⛔ mở trang sửa bài · ⛔ bấm nút có ghi · ⛔ mở trang video công khai của chính kênh (cộng lượt xem).
2. Ghi `xay-kenh/<YYYY-Www>/SO-LIEU.md`: mỗi bài/video một dòng — kênh · mã bài (giữ tiền tố `tt-`/`fb-`) · ngày đăng · dạng · lượt xem · giữ chân (nếu có) · **có chạy quảng cáo không** (có ⇒ loại khỏi chấm) · ngày đo. ⛔ sửa dòng đo cũ — thêm dòng mới. Số không đọc được ⇒ "không có", ⛔ ước.
3. **Đo KHÁCH**, dòng đầu: lượt xem hồ sơ · người theo dõi mới · tin nhắn/bình luận hỏi giá hoặc hỏi mua (đếm + chép nguyên văn câu, ⛔ tên/ảnh người hỏi) · nhấp link. Không có ⇒ "không có".
4. **Chấm kế hoạch tuần trước:** cột `ket_qua_tuan_sau` của `KE-HOACH.md` tuần trước — ĐẠT / KHÔNG ĐẠT / CHƯA CHỐT (< 24 giờ) / CHƯA ĐỦ MẪU (dạng < 3 bài). Đây là chỗ duy nhất được sửa kế hoạch cũ.
5. Câu hỏi thật của khách ⇒ thêm vào `xay-kenh/<YYYY-Www>/CAU-HOI-THAT.md` (nguyên văn) — nguyên liệu bài loại A.

## 3. ĐƯỢC GHI
`phong/noi-dung-social/xay-kenh/<YYYY-Www>/**` · cột `ket_qua_tuan_sau` của kế hoạch tuần trước · `_tam/**` · một dòng `dieu-phoi/giao-viec/NOP-BAI.csv`. ⛔ sổ phòng, `AGENTS.md`, hồ sơ doanh nghiệp, `.env`, C:\.

## 4. NỘP — khối ngắn
```
## [YYYY-MM-DD] ĐO KÊNH TUẦN <YYYY-Www>
- Khách: xem hồ sơ x · theo dõi mới x · hỏi giá/hỏi mua x · nhấp link x
- Bài mới trong tuần · tổng lượt xem (không quảng cáo) so tuần trước:
- Kế hoạch tuần trước: x/y ĐẠT
- Không đo được / dừng ở đâu:
```
Xong ⇒ chạy luôn chặng 2 nếu còn token; hết thì ghi `xay-kenh/<YYYY-Www>/TIEN-DO.md`.

MODEL: tuỳ gói · EFFORT: high — chạy SAU KHI đầu `KE-HOACH.md` tuần này có dòng "Điều phối soát: ĐẠT". Dán: `Đọc và làm đúng phong\noi-dung-social\giao-viec\PROMPT-THO-HANG-TUAN-3-lam-noi-dung.md`

# VÒNG XÂY KÊNH HẰNG TUẦN · CHẶNG 3/4 — LÀM CHỮ THEO KẾ HOẠCH ĐÃ SOÁT + GÓI ĐĂNG TAY

## 0. Đầu vào
- `phong/noi-dung-social/xay-kenh/<YYYY-Www>/KE-HOACH.md` — chỉ làm bài trạng thái `kế hoạch` khi kế hoạch đã có "Điều phối soát: ĐẠT". Chưa có ⇒ dừng, báo.
- `HO-SO-DOANH-NGHIEP.md` · `luat-noi-dung.md` · văn phong (skill `viet-nhu-nguoi` nếu có tệp, không thì `luat-viet-rut-gon.md`) · `AGENTS.md` mục 4 (ảnh).
- Video trong kế hoạch: phòng Video dựng (phiếu riêng của phòng đó). Phiếu này chỉ viết caption/hashtag cho video và gom vào gói đăng.

## 1. VIỆC
1. **Mẫu trước:** làm 1–2 bài được kế hoạch chỉ là MẪU, ghi `xay-kenh/<YYYY-Www>/MAU.md` (mỗi mẫu: chữ nguyên văn · ảnh/video dùng · căn cứ một dòng), dòng cuối `Chủ duyệt: ____`. Nộp rồi **DỪNG**. Chỉ làm hết khi `MAU.md` có "DUYỆT"; chủ sửa gì ⇒ áp cho các bài cùng dạng.
2. **Làm hết:** mỗi bài chữ một tệp `xay-kenh/<YYYY-Www>/bai/bai-fb-<n>.md` (80–200 chữ, nguyên liệu đúng như kế hoạch). Đổi chữ khác kế hoạch ⇒ ghi lý do.
3. **Tự kiểm bằng máy:** `py -B phong/noi-dung-social/cong-cu/soi_bai_fb.py xay-kenh/<YYYY-Www>/bai/*.md` → 0 lỗi chặn. Rồi mắt: chi tiết nào không có trong hồ sơ/kế hoạch ⇒ bỏ.
4. **Gói đăng tay** `xay-kenh/<YYYY-Www>/DANG-TAY.md`, xếp theo giờ đăng; mỗi bài: số thứ tự · kênh · ngày giờ · tệp ảnh/video · **một khung chép-dán duy nhất** (caption + hashtag đúng thứ tự nền tảng nhận) · nhãn phải bật (vd "Nội dung do AI tạo") · ô `Đã đăng: __`. Đầu tệp: 3 dòng cách đăng (TikTok Studio: tải lên → dán khung → bật nhãn → đăng/hẹn giờ; Meta Business Suite: tạo bài/Reels → dán → lên lịch). Chủ tự hẹn giờ trên nền tảng — đó là thao tác của người.
5. Tự kiểm gói: mỗi khung chép-dán khớp từng ký tự với tệp bài; số khối = số bài trong kế hoạch.
6. Cập nhật trạng thái bài trong `KE-HOACH.md`: `kế hoạch` → `đã làm`.
7. **Góc khuất (bắt buộc, có bằng chứng):** bài lệch đề + vì sao · chỗ không chắc đúng luật trung thực/luật quảng cáo ngành.

## 2. ĐƯỢC GHI / CẤM
Ghi: `phong/noi-dung-social/xay-kenh/<YYYY-Www>/**` · `_tam/**` · một dòng `dieu-phoi/giao-viec/NOP-BAI.csv` (`dau_ra` = `DANG-TAY.md`).
⛔ Đăng / đặt lịch / thao tác tài khoản · ⛔ sổ, `AGENTS.md`, hồ sơ doanh nghiệp, `.env`, `*.key`, git, C:\ · ⛔ ảnh/nhạc không truy được nguồn · ⛔ bịa khách, kết quả, số liệu.

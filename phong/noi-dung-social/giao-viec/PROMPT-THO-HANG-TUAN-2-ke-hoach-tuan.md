MODEL: tuỳ gói · EFFORT: high — chạy ngay sau chặng 1 (đo). Dán: `Đọc và làm đúng phong\noi-dung-social\giao-viec\PROMPT-THO-HANG-TUAN-2-ke-hoach-tuan.md`

# VÒNG XÂY KÊNH HẰNG TUẦN · CHẶNG 2/4 — KẾ HOẠCH TUẦN
Nguyên tắc: **không đoán, không bịa** — mọi bài trong kế hoạch có căn cứ mở ra kiểm được. Người xem nhắm: ô `khach_hang` của hồ sơ.

## 1. ĐỌC
1. `HO-SO-DOANH-NGHIEP.md` — toàn bộ (kênh, nhịp, xưng hô, chỗ để giá, luật quảng cáo ngành, kho chuyện nghề).
2. `xay-kenh/<YYYY-Www>/SO-LIEU.md` + `CAU-HOI-THAT.md` (chặng 1 vừa ghi) · bảng số tuần `so-tuan.csv` nếu chủ đã dán · kế hoạch tuần trước đã chấm.
3. `phong/noi-dung-social/AGENTS.md` mục 3 (loại bài), 4 (ảnh) · `luat-noi-dung.md` mục 2, 6, 8.
4. Video: dựng video không thuộc phòng này (Bản Trọn bộ có phòng Video riêng); phiếu này chỉ đưa video vào kế hoạch, không dựng.

## 2. VIỆC
1. Chép `phong/noi-dung-social/xay-kenh/_MAU-KE-HOACH.md` sang `xay-kenh/<YYYY-Www>/KE-HOACH.md`, điền đủ mục. Có `so-tuan.csv` ⇒ mục 1 do máy tóm, ⛔ gõ tay số: `py -B phong/noi-dung-social/xay-kenh/tom_so_tuan.py phong/noi-dung-social/xay-kenh/<YYYY-Www>/so-tuan.csv --ghi-vao phong/noi-dung-social/xay-kenh/<YYYY-Www>/KE-HOACH.md` (lượt xem · tương tác · tin nhắn hỏi giá, so tuần trước nếu có bảng) — rồi thêm dòng `- Kế hoạch tuần trước: x/y bài ĐẠT`. Không có bảng ⇒ chép từ SO-LIEU.md như cũ.
2. Mục 2 — **≤ 3 câu hỏi** tuần này muốn trả lời (đổi một biến so với một bài đã có số, hoặc thử một dạng mới so với mốc kênh). Ngưỡng đặt TRƯỚC, bằng số. Ít lượt xem (~100) thì lệch vài điểm là nhiễu — ngưỡng nhỏ hơn mức đó là không đọc được.
3. Mục 3 — mọi bài cả các kênh trong `kenh_dang`, số bài ≤ `nhip_dang`. Bài chữ: tiêu đề/caption viết theo văn phong (skill `viet-co-hon` nếu có tệp `.claude/skills/viet-co-hon/SKILL.md`, không thì `luat-viet-rut-gon.md`), xưng hô theo hồ sơ. Hashtag có căn cứ T (số bài của tag + ai đang đăng). Giá chỉ từ ô `cho_de_gia` (căn cứ K). Ngành có luật quảng cáo riêng ⇒ cột Nhãn ghi "cần duyệt pháp lý".
4. Giờ đăng: giờ người xem hoạt động (đọc được từ số nền tảng) hoặc giờ của bài tốt nhất tuần trước — ghi cái nào.
5. Mục 4 — ý/dạng bỏ + vì sao.
6. **Máy kiểm:** `py -B phong/noi-dung-social/xay-kenh/kiem_ke_hoach.py phong/noi-dung-social/xay-kenh/<YYYY-Www>/KE-HOACH.md` → 0 dòng trượt, hoặc ghi rõ vì sao giữ. Có `so-tuan.csv` ⇒ thêm `py -B phong/noi-dung-social/xay-kenh/tom_so_tuan.py phong/noi-dung-social/xay-kenh/<YYYY-Www>/so-tuan.csv --kiem phong/noi-dung-social/xay-kenh/<YYYY-Www>/KE-HOACH.md` → ĐẠT (đủ 3 số, khớp bảng).
7. **Mục 5 — góc khuất (bắt buộc, có bằng chứng):** bài căn cứ yếu nhất · mẫu cũ > 45 ngày · câu hỏi không đọc được dù đăng đủ · chỗ phải đoán (ghi thẳng "đoán").

## 3. LUẬT
⛔ Dựng video, đăng, đặt lịch ở chặng này · ⛔ tải video người khác · không có số ⇒ "không có số", ⛔ ước · dạng < 3 bài ⇒ "chưa đủ mẫu" · ⛔ bịa khách, kết quả (`luat-noi-dung.md` mục 2).

## 4. ĐƯỢC GHI
`phong/noi-dung-social/xay-kenh/<YYYY-Www>/**` · `_tam/**` · một dòng `dieu-phoi/giao-viec/NOP-BAI.csv`. ⛔ sổ, `AGENTS.md`, hồ sơ doanh nghiệp, git, C:\.

## 5. NỘP
```
## [YYYY-MM-DD] KẾ HOẠCH TUẦN <YYYY-Www>
- Số bài theo kênh:
- ≤ 3 câu hỏi + ngưỡng:
- Máy kiểm: x dòng, 0 trượt
- Căn cứ yếu / chỗ đoán:
- Chờ: Điều phối soát → chặng 3
```

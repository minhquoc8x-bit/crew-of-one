# 📋 GIAO VIỆC — phiếu · thợ · nghiệm thu (khung 1.2b, 23/11/2026)

> Thay bản cũ (bản cũ là "nội dung thật của các tác vụ định kỳ" — khung **không dùng tác vụ định kỳ**: việc lặp lại thì chủ tự gọi lệnh trong phiên Claude Code).
> Toàn bộ vòng chạy trong **một phiên Claude Code, một tài khoản**: Điều phối = phiên chính · thợ = agent con `tho` · nghiệm thu = agent con `nghiem-thu`.

## Vòng một việc
```
chủ     ra yêu cầu ──► ĐIỀU PHỐI (phiên chính, lệnh /giao-viec)
                         1. soạn phiếu  dieu-phoi/giao-viec/<MÃ>/PHIEU.md   (khuôn MAU-PHIEU.md, có mục ## KIỂM)
                         2. phái agent con `tho`   ── prompt CHỈ có: đường dẫn phiếu
                              thợ làm → ghi <MÃ>/ra/** + <MÃ>/BAO-CAO.md + 1 dòng NOP-BAI.csv → báo về
                         3. phái agent con `nghiem-thu` ── prompt CHỈ có: đường dẫn phiếu + đường dẫn <MÃ>/ra/
                              chạy kiem_phieu.py → ĐẠT / KHÔNG ĐẠT + bằng chứng   (⛔ đọc BAO-CAO / NOP-BAI / lời thợ)
                         4. Điều phối nhìn các mục CẦN MẮT → ghi sổ: py -B dieu-phoi/giao-viec/ghi_nhat_ky.py "<một dòng>"
```
**Người làm ≠ người nghiệm thu** giữ được trong một tài khoản vì: (a) `nghiem-thu` là agent con riêng, chỉ thấy prompt Điều phối truyền (không thấy cuộc trò chuyện, không thấy câu trả lời của `tho`); (b) kết luận của nó là **kết quả máy** `kiem_phieu.py`, không phải nhận xét; (c) máy bỏ qua mọi file `BAO-CAO*`, `TIEN-DO*`, `NOP-BAI*` ngoài `ra/`; trong `ra/` chỉ bỏ tên trần (`BAO-CAO.md`…) — bài chủ đặt tên `bao-cao-doanh-thu.md` vẫn được chấm.
🔒 Máy chặn (hook `.claude/hooks/chan_loi_khai.py`, 1.2c): `nghiem-thu` mở/grep/glob lời khai ⇒ bị chặn; agent con Write/Edit sổ hoặc chạy `ghi_nhat_ky.py` ⇒ bị chặn.
⚠️ Chỗ hở còn lại (người canh): Điều phối **có thể** dán lời khai của thợ vào prompt `nghiem-thu` — luật cấm (lệnh `/giao-viec` chỉ truyền 2 đường dẫn), agent `nghiem-thu` được dặn bỏ qua mọi chữ khác trong prompt, nhưng máy không chặn được câu chữ trong prompt.

## File trong thư mục này
| File | Là gì | Ai ghi |
|---|---|---|
| `MAU-PHIEU.md` | Khuôn phiếu 7 mục (tự chứa + góc khuất + KIỂM) | Điều phối chép ra |
| `<MÃ>/PHIEU.md` | Phiếu một việc | Điều phối |
| `<MÃ>/ra/**` | Đầu ra | thợ |
| `<MÃ>/BAO-CAO.md` | Lời khai + số đo của thợ | thợ |
| `NOP-BAI.csv` | Hộp nộp bài — mỗi lần thợ xong (kể cả dở) một dòng `ngay,phieu,tho,dau_ra,trang_thai,ghi_chu` | thợ (không phải sổ) |
| `ghi_nhat_ky.py` | Máy ghi MỘT dòng nhật ký (đầu mục `## NHẬT KÝ ĐIỀU PHỐI` của `so-chung.md`, hoặc `--so phong/<phòng>/so.md`) — thay Read + Edit cả sổ, bớt lượt | Điều phối (hook chặn agent con) |
| `kiem_phieu.py` | Máy nghiệm thu: đọc mục KIỂM, kiểm đầu ra. Mã thoát 0 ĐẠT · 1 KHÔNG ĐẠT · 2 phiếu hỏng | agent `nghiem-thu` chạy |

## Luật
1. **Phiếu tự chứa** — đủ 7 mục của `MAU-PHIEU.md`. Thợ không thấy phiên Điều phối.
2. **Bắt thợ tìm góc khuất** — mục 6 của phiếu, báo bằng bằng chứng; sửa được trong phạm vi thì sửa luôn.
3. **Mục KIỂM viết TRƯỚC khi giao** — đo bằng đầu ra, không bằng lời khai. Thứ máy không chấm được ghi `mat:` để Điều phối tự nhìn.
4. **Thợ không ghi sổ** (luật một cây bút) — chỉ báo về + một dòng `NOP-BAI.csv`.
5. **Nghiệm thu xong** ⇒ Điều phối ghi một dòng `## NHẬT KÝ ĐIỀU PHỐI` trong `../so-chung.md` (hoặc nhật ký sổ phòng) trỏ đúng đường dẫn đầu ra — bảng điều khiển dùng dòng đó để biết việc đã nghiệm thu.
6. Mở phiên thợ riêng (thay vì agent con) vẫn được: mở **`MO.bat --tho`** (không phải `MO.bat` trơn — bản `--tho` chạy `claude --agent tho` và đặt biến `MNMD_VAI=tho`, nhờ vậy hook biết đây là thợ, luật một cây bút áp được), gõ *"Đọc và làm đúng dieu-phoi/giao-viec/<MÃ>/PHIEU.md"*. Nghiệm thu vẫn qua agent `nghiem-thu` ở phiên Điều phối. ⚠️ Mở `claude` trơn (hoặc `MO.bat` trơn) rồi dặn nó "làm thợ" thì phiên đó vẫn là **phiên Điều phối** với hook: không có `agent_type`, không có `MNMD_VAI`, nên được ghi sổ chung. Hook không có cách nào khác để phân biệt, và đây là thiết kế (vòng 5, K7) — thợ riêng chỉ mở bằng `MO.bat --tho`.
7. **Tên tệp đầu ra ⛔ bắt đầu bằng `bao-cao`, `tien-do`, `nop-bai`** (kể cả có dấu: `báo-cáo-…`) — máy chấm và hook coi mọi tệp tên đó là lời khai của thợ nên không bao giờ chấm được. Báo cáo doanh thu thì đặt `doanh-thu-thang-12.md`, `so-lieu-…`.
8. Đóng phiếu = **một dòng nhật ký có kết luận** `ĐẠT (máy: …)` hoặc `KHÔNG ĐẠT (máy: …)` trỏ `giao-viec/<MÃ>`. Hook `chan_bao_xong` chạy lại máy chấm với mọi dòng ĐẠT: dòng ĐẠT mà máy không ĐẠT ⇒ không tính, phiếu vẫn mở.

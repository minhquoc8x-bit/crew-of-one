# VIỆC 03 — VIẾT NHIỀU BÀI MỘT LƯỢT (giao cho thợ, Điều phối nghiệm thu)
> Dùng khi một đợt (vd. một tuần) có nhiều bài. Một bài lẻ thì `/giao-viec` là đủ — xem `../AGENTS.md` mục 5.
> Thông tin doanh nghiệp: `HO-SO-DOANH-NGHIEP.md` (gốc khung). Luật nghề: `../luat-noi-dung.md`.

## 0. Ai làm gì
| Ai | Làm |
|---|---|
| Điều phối | chọn chủ đề + nguyên liệu từ hồ sơ · giao việc · nghiệm thu · bắt góc khuất. **Không cầm bút** — người viết tự nghiệm thu bài mình thì bước nghiệm thu bằng không |
| Thợ (agent con) | viết văn — **mỗi bài một thợ** (gộp nhiều bài vào một thợ ⇒ cùng giọng, cùng nhịp, cùng độ dài) |
| Chủ doanh nghiệp | chọn ảnh, đăng tay, đặt lịch trên nền tảng |

## 1. Trước khi giao — kiểm ba thứ
1. Hồ sơ đủ ô: `py -B phong/noi-dung-social/cong-cu/ho_so.py` → mã 0. Còn ô trống ⇒ dừng, báo chủ điền.
2. Mỗi bài có **nguyên liệu thật riêng** (một chuyện trong kho, một câu hỏi thật, một sản phẩm thật). Hai bài cùng nguyên liệu ⇒ bỏ một.
3. Số bài ≤ ô `nhip_dang` của hồ sơ. Đăng nhiều hơn sức theo kịp là đứt nhịp sau hai tuần.

## 2. Phiếu mỗi bài phải có
```
· Phòng: noi-dung-social            ← máy tự cộng KIỂM CHUNG + hồ sơ
ĐỌC: luat-noi-dung.md · HO-SO-DOANH-NGHIEP.md · .claude/skills/viet-co-hon/SKILL.md
     (không có tệp skill ⇒ phong/noi-dung-social/luat-viet-rut-gon.md)
Loại bài (A/B/C) · kênh · chủ đề · NGUYÊN LIỆU chép nguyên văn từ hồ sơ (chuyện_n / câu hỏi / sản phẩm)
Đầu ra: ra/bai-fb-<n>.md (80–200 chữ) + một dòng "Ảnh nên tìm: …" (mô tả, không link nếu chưa có)
       + một dòng khai ảnh: <!-- ảnh: ai --> / <!-- ảnh: chụp thật --> / <!-- ảnh: không --> (ảnh AI ⇒ câu nhãn ô nhan_ai trong thân bài)
⛔ chi tiết không có trong nguyên liệu · ⛔ ghi file ngoài ra/
```

## 3. Nghiệm thu — Điều phối, không bỏ
Máy: `kiem_phieu.py` từng phiếu + `py -B phong/noi-dung-social/cong-cu/soi_bai_fb.py <các bài>`. Rồi **đọc liền cả đợt** một lượt — bốn góc khuất máy không thấy:
| Góc khuất | Cách bắt |
|---|---|
| Các bài cùng một giọng (cùng câu mở, cùng câu kết, cùng cụm "Nói thẳng…") | đọc liền; trùng ⇒ phái lại đúng bài đó kèm "đang trùng giọng với bài N" |
| Hai bài cùng ý | so nguyên liệu từng bài |
| Chi tiết tự thêm (tên quận, số phút, "một khách quen") | đối chiếu từng chi tiết với hồ sơ |
| Ảnh không khớp / có logo, mặt người ám chỉ khách | mở ảnh ra nhìn (`../AGENTS.md` mục 4) |
⛔ Sửa tay bài của thợ — sửa tay là quay lại làm sai vai. Phái lại.

## 4. Giao cho chủ
Tệp tuần `bai-cho-dang/YYYY-Www.md` — **một tuần một tệp**, mỗi bài một khối `### Bài N · <loại> · <chủ đề>` + `**Đăng:** ngày giờ đề xuất` + `**Văn:** [x]` + văn. Cổng gác soi tệp này (`soi_bai_fb.py` cắt văn theo dấu mốc `**Văn:**`).

**Khuôn bắt buộc** (vòng 4 · máy `cong-cu/soi_khuon_tuan.py` chặn, chạy trong KIEM-CHUNG):
- Văn bắt đầu ở **dòng dưới** `**Văn:** [x]`. Sau ô tick chỉ được ghi `Điều phối duyệt` / `chủ duyệt` / `chưa viết` (từ vòng 5 cổng gác vẫn soi chữ viết cùng dòng, nhưng máy khuôn chặn).
- Viết xong phải đổi `[ ]` thành `[x]`. Ô trống mà dưới có văn ⇒ cổng gác vẫn soi và chặn `chua-tick-co-van`.
- Trong văn **không** có dòng bắt đầu bằng `>`, `|` hay `<!--` (chúng vẫn lên Facebook nên cổng gác soi cả các dòng này; máy khuôn chặn). Ngoại lệ duy nhất: dòng `> **Khuyến cáo:** …` và dòng khai ảnh `<!-- ảnh: … -->`.
⛔ Đẻ tệp tên khác ("bản nháp", "báo cáo") cho cùng tuần: văn nằm chỗ không ai mở. Nhắn chủ ba dòng: tuần nào · mấy bài · bài nào chưa có ảnh.

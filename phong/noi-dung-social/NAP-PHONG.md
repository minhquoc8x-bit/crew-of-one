# HỒ SƠ NẠP — 📣 Nội dung & Social (quản lý phòng Nội dung & Social)

> Cập nhật: 2026-11-24 19:20
> Nguồn đã đọc lần này: phong/noi-dung-social/: AGENTS.md · luat-noi-dung.md · luat-viet-rut-gon.md · KIEM-CHUNG.md · nghiem-thu.md · viec/03-viet-van.md · cong-cu/soi_bai_fb.py · cong-cu/ho_so.py | dieu-phoi/giao-viec/kiem_phieu.py
> Luật: `phong/AGENTS.md` mục 8b.9 — GHI ĐÈ cuối mỗi phiên đụng tới phòng · ngân sách 12–25 KB · mọi khẳng định có `(nguồn: …)` · kiểm: `py -B dieu-phoi/nap-phong/kiem_nap_phong.py --mang noi-dung-social`.
> **Điều phối giao một bài: đọc tệp này + `HO-SO-DOANH-NGHIEP.md` (BẮT BUỘC — xưng hô, chuyện nghề, kênh chốt đơn lấy từ đó, không tự nghĩ) là đủ.** Chỉ mở `AGENTS.md` phòng khi cần luật ảnh chi tiết hoặc giao nhiều bài một đợt.
> **Phiếu đưa cho thợ đúng ba tệp:** `luat-noi-dung.md` · `HO-SO-DOANH-NGHIEP.md` · `luat-viet-rut-gon.md` (văn phong). ⛔ Đưa tệp này (`NAP-PHONG.md`) hay `AGENTS.md` cho thợ — viết cho Điều phối, thợ đọc là tốn ~100k token mỗi bài (đo BH7). Mẫu phiếu: mục 5.

## 1. 🎯 Mảng này để làm gì
- Soạn bài mạng xã hội (Facebook Page, caption TikTok, Zalo OA, Instagram) cho **bất kỳ ngành nào**, sao cho tên thương hiệu hiện thành chữ đủ nhiều chỗ để khách và trợ lý AI nhớ ra doanh nghiệp (nguồn: phong/noi-dung-social/AGENTS.md mục 1).
- Không làm: săn backlink, hứa thứ hạng/đơn hàng, dựng video, đo like làm thành tích (nguồn: phong/noi-dung-social/AGENTS.md mục 1).
- Gói này (miễn phí): phòng mẫu chạy trọn một vòng ra một bài đăng, văn phong bằng **bản rút gọn** `luat-viet-rut-gon.md` (nguồn: phong/noi-dung-social/luat-noi-dung.md đầu tệp).

## 2. 🧭 Đang ở đâu (tính tới 2026-11-24)
- Bản 1.3b: luật phòng **tách hai lớp** — luật nghề mọi ngành (`AGENTS.md`, `luat-noi-dung.md`, `luat-viet-rut-gon.md`, `KIEM-CHUNG.md`) và thông tin doanh nghiệp ở **một** tệp `HO-SO-DOANH-NGHIEP.md` — từ 1.4a nằm ở **gốc khung**, dùng chung mọi phòng; ô riêng phòng này ở mục `7.1 Riêng phòng noi-dung-social` (nguồn: HO-SO-DOANH-NGHIEP.md).
- **Trạng thái hồ sơ doanh nghiệp: KHÔNG tin dòng này — chạy `py -B phong/noi-dung-social/cong-cu/ho_so.py`** (máy là nguồn đúng; lúc viết hồ sơ nạp 24/11 nó là khuôn trống). Ô chưa điền (kể cả `{{THUONG_HIEU}}`) hoặc còn là hồ sơ mẫu (`la_ho_so_mau: có`) ⇒ máy chấm mọi phiếu của phòng TRƯỢT ở dòng "hồ sơ"; hồ sơ chạy thử (`chay_thu: có`) ⇒ cho chạy, máy đóng dấu "HỒ SƠ CHẠY THỬ" — bài viết trên hồ sơ trống/mẫu là bài đoán hoặc chuyện bịa (nguồn: phong/noi-dung-social/cong-cu/ho_so.py · dieu-phoi/giao-viec/kiem_phieu.py).
- Người điền: chủ doanh nghiệp tự điền theo dòng `↳` dưới mỗi ô. Mẫu đã điền: `vi-du-ho-so/ho-so-tiem-banh.md` (tiệm bánh) (nguồn: vi-du-ho-so/ho-so-tiem-banh.md).
- Sổ phòng `so.md`: sổ mới, chưa có nhật ký.

## 3. ⚖️ Quyết định còn hiệu lực của chủ
- Khung chung mọi ngành, không thí điểm theo ngành; người mua tự tinh chỉnh (Bản Trọn bộ: Phòng Khởi Tạo đề xuất chỉnh luật theo ngách, gật mới ghi) (nguồn: HO-SO-DOANH-NGHIEP.md đầu tệp — quyết định gốc nằm ngoài khung).
- Điều phối KHÔNG viết bài — giao việc, nghiệm thu, bắt góc khuất (nguồn: phong/noi-dung-social/AGENTS.md mục 5).
- Máy không thao tác tài khoản mạng xã hội; người đăng tay; chữ ra ngoài lần đầu là cổng người (nguồn: phong/noi-dung-social/AGENTS.md mục 6 · phong/noi-dung-social/giao-viec/PROMPT-THO-HANG-TUAN-4-dat-lich-dang.md).
- Không bịa khách, lời khách, số liệu — không co giãn, mọi ngành (nguồn: phong/noi-dung-social/luat-noi-dung.md mục 2).

## 4. 📜 Luật cứng của mảng
1. **Mọi chi tiết trong bài lấy từ hồ sơ hoặc phiếu.** Không có thì không viết — kể cả tên quận, số phút, "một khách quen" (nguồn: phong/noi-dung-social/luat-noi-dung.md mục 2). Chi tiết về khách/đơn/số phải có NGUYÊN VĂN trong kho chuyện nghề; chuyện không có khách ⇒ bài không có khách. Hồ sơ `da_co_khach_tra_tien: chưa` ⇒ máy chặn "một quán · cho khách · một khách · khách quen · vị khách · khách cũ · khách đầu tiên" (BH8; nguồn: phong/noi-dung-social/KIEM-CHUNG.md).
2. Xưng hô đúng cặp `tu_xung` — `goi_khach` của hồ sơ; chữ trong `xung_ho_cam` bị máy chặn (nguồn: phong/noi-dung-social/KIEM-CHUNG.md).
3. Tên `thuong_hieu` hiện thành chữ trong bài, mạng xã hội thì trong ~100 chữ đầu (nguồn: phong/noi-dung-social/luat-noi-dung.md mục 8).
4. Chữ cấm chung (máy chặn): rẻ hơn · tốt hơn · đối thủ · nơi khác chỉ · đừng mắc bẫy · tóm lại · tốt nhất · rẻ nhất · số một · uy tín số 1 · tin dùng · khách hàng tin tưởng. Chữ cấm riêng: ô `chu_cam_rieng` (nguồn: phong/noi-dung-social/KIEM-CHUNG.md).
5. Số tiền chỉ chép từ ô `cho_de_gia`; hồ sơ ghi "không đăng giá" ⇒ bài có số tiền là CHẶN (nguồn: phong/noi-dung-social/cong-cu/soi_bai_fb.py).
6. Ngành có luật quảng cáo riêng (y tế/nha khoa, thực phẩm bảo vệ sức khoẻ, mỹ phẩm, thuốc, đồ uống có cồn, sữa trẻ nhỏ, tài chính, giáo dục, bất động sản) ⇒ phiếu ghi điều ngành cấm + bài ghi "cần người phụ trách pháp lý duyệt" (nguồn: phong/noi-dung-social/luat-noi-dung.md mục 6).
7. Bài mạng xã hội 80–200 chữ, một bài một tệp `bai-fb-<n>.md`; ≤ 60% bài có link trong một đợt (Facebook) (nguồn: phong/noi-dung-social/KIEM-CHUNG.md).
8. Không còn chữ `{{...}}` nào sót trong đầu ra, kể cả `{{THUONG_HIEU}}` (BH7b) · phiếu chép nguyên dòng ô hồ sơ thợ cần (nguồn: dieu-phoi/giao-viec/kiem_phieu.py).
9. Ảnh: không mặt người cạnh chữ ám chỉ khách, không logo/màn hình đơn vị khác, bài giới thiệu sản phẩm dùng ảnh thật của chính sản phẩm (nguồn: phong/noi-dung-social/AGENTS.md mục 4).
10. Bài xong phải qua **thang điểm 100**: ≥ 85 và 0 lỗi chặn, tối đa 3 vòng sửa; vòng 3 chưa qua ⇒ không giao bài, báo chủ thật là chưa xong (máy `cong-cu/cham_diem_bai.py`, KIỂM CHUNG tự chạy) (nguồn: phong/noi-dung-social/thang-diem-bai.md).

## 5. 🔧 Cách làm việc + công cụ
**Giao một bài (`/giao-viec`)** — phiếu tự chứa, mẫu mục ĐỌC TRƯỚC và KIỂM (nguồn: phong/noi-dung-social/AGENTS.md mục 5):
```
# Phiếu <MÃ> — bài Facebook <chủ đề> · <ngày> · Phòng: noi-dung-social
## 1. ĐỌC TRƯỚC
- phong/noi-dung-social/luat-noi-dung.md (mục 1, 2, 6, 7, 8, 9)
- HO-SO-DOANH-NGHIEP.md (toàn bộ)
- phong/noi-dung-social/luat-viet-rut-gon.md (văn phong)
## 2. VIỆC: loại bài (A câu hỏi thật / B sản phẩm thật / C chuyện nghề) · chủ đề ·
   NGUYÊN LIỆU chép nguyên văn từ hồ sơ (vd ô chuyen_1) · kênh · lời mời cuối theo ô kenh_chot_don
   · ghi ra/bai-fb-1.md
## KIỂM
- co_file: bai-fb-1.md
- so_chu: bai-fb-1.md >= 80
- moi_hon_phieu: bai-fb-1.md
- co_chu: bai-fb-1.md ~ <một chữ của nguyên liệu, vd ngày trong chuyen_1>
- mat: chi tiết nào không có trong hồ sơ/phiếu
```
- Máy tự cộng (không chép vào phiếu): chữ cấm chung, xưng hô cấm, chữ cấm riêng, tên thương hiệu, cách tự xưng `tu_xung`, chữ khuôn sót, độ dài ≤ 200, tỉ lệ link, dòng "hồ sơ đủ ô" (nguồn: phong/noi-dung-social/KIEM-CHUNG.md · dieu-phoi/giao-viec/kiem_phieu.py).
- Kiểm hồ sơ: `py -B phong/noi-dung-social/cong-cu/ho_so.py` (0 đủ · 1 còn ô trống) (nguồn: phong/noi-dung-social/cong-cu/ho_so.py).
- Cổng gác tệp tuần/bài lẻ: `py -B phong/noi-dung-social/cong-cu/soi_bai_fb.py <tệp>`; phép thử hai chiều `cong-cu/thu_cong_gac_fb.py` (nguồn: phong/noi-dung-social/cong-cu/thu_cong_gac_fb.py).
- Nhiều bài một đợt: mỗi bài một thợ, đọc liền cả đợt để bắt trùng giọng (nguồn: phong/noi-dung-social/viec/03-viet-van.md).
- Vòng xây kênh hằng tuần 4 chặng (đo → kế hoạch → làm → đăng tay), máy kiểm kế hoạch `xay-kenh/kiem_ke_hoach.py` (nguồn: phong/noi-dung-social/giao-viec/PROMPT-THO-HANG-TUAN-2-ke-hoach-tuan.md · phong/noi-dung-social/xay-kenh/kiem_ke_hoach.py).

## 6. 📌 Việc đang mở + đầu ra chưa nghiệm thu
- [ ] Chủ doanh nghiệp điền `HO-SO-DOANH-NGHIEP.md` (gốc khung) — chặn mọi bài thật cho tới khi xong (nguồn: HO-SO-DOANH-NGHIEP.md).
- [ ] Bảng luật quảng cáo ngành còn ô "chưa chắc"/"chưa tra" (tài chính, giáo dục, bất động sản; chi tiết Nghị định 342/2025) — người phụ trách pháp lý tra văn bản gốc (nguồn: phong/noi-dung-social/luat-noi-dung.md mục 6).
- Đầu ra chưa nghiệm thu: không có.

## 7. 💰 Số liệu của mảng
- Token một bài Facebook (haiku, `/giao-viec` trọn vòng thợ + nghiệm thu, chế độ sạch): bản nền BH5 1.892.286; số đo trước/sau bản 1.3b ở báo cáo BH7 (nguồn: dieu-phoi/giao-viec/kiem_phieu.py — máy chấm các vòng đo).
- Cỡ luật thợ phải đọc: `luat-noi-dung.md` ~12 KB (bản cũ 18 KB) · `luat-viet-rut-gon.md` ~4 KB thay cho skill 23 KB ở gói miễn phí · `AGENTS.md` phòng ~8 KB (bản cũ 36 KB) (nguồn: phong/noi-dung-social/luat-noi-dung.md · phong/noi-dung-social/luat-viet-rut-gon.md · phong/noi-dung-social/AGENTS.md).
- Phép thử máy: `thu_cong_gac_fb.py` 22 ca hai chiều đạt hết (nguồn: phong/noi-dung-social/cong-cu/thu_cong_gac_fb.py).
- Số bài đã đăng, khách hỏi: chưa có (sổ mới).

## 8. 🗂️ Bản đồ file
| Tệp | Là gì |
|---|---|
| `HO-SO-DOANH-NGHIEP.md` (gốc khung) | ⭐ thông tin doanh nghiệp, ô chung + ô riêng phòng + kho chuyện nghề (nguồn: HO-SO-DOANH-NGHIEP.md) |
| `luat-noi-dung.md` | luật nghề mọi ngành: bằng chứng, luật quảng cáo ngành, chữ cấm, theo kênh, checklist |
| `luat-viet-rut-gon.md` | văn phong khi không có skill |
| `KIEM-CHUNG.md` | điều kiện máy tự cộng; chữ cấm chung + `{ho_so.…}` |
| `AGENTS.md` | luật phòng: loại bài, ảnh, quy trình, ranh giới, bài học |
| `nghiem-thu.md` · `viec/03-viet-van.md` | checklist mắt người · giao nhiều bài một đợt |
| `cong-cu/ho_so.py` · `soi_bai_fb.py` · `thu_cong_gac_fb.py` | đọc hồ sơ · cổng gác · phép thử hai chiều |
| `giao-viec/PROMPT-THO-HANG-TUAN-*.md` · `xay-kenh/` | vòng tuần 4 chặng · khuôn + máy kiểm kế hoạch |
| `PROMPTS-TAO-ANH.md` · `lenh-prompts-tao-anh-bang-chatgpt.txt` | prompt ảnh AI bản 2.1 · bản 1 gốc |
| `bien-tap-content.md` | vai biên tập (đọc ba tầng luật) |
| `vi-du-ho-so/` (gốc) | hồ sơ mẫu đã điền (tiệm bánh) |
| `so.md` · `NAP-PHONG.md` | sổ, hồ sơ nạp — chỉ Điều phối ghi |

## 9. 🎓 Bài học đắt nhất
- **Bịa bằng hình** qua sạch mọi máy kiểm chữ: ảnh mặt người cười cạnh câu về khách. Chỉ mắt người bắt được ⇒ ảnh luôn là mục `mat:` (nguồn: phong/noi-dung-social/AGENTS.md mục 4).
- **Cắt theo dấu mốc, đừng đoán theo hình dạng dòng**: cổng gác cũ bỏ mọi dòng `1.` `2.`, một dòng chứa 5 thứ cấm đi qua với 0 lỗi; máy kiểm mới thì thử hai chiều (nguồn: phong/noi-dung-social/AGENTS.md mục 8).
- Luật riêng một doanh nghiệp nằm lẫn trong luật nghề thì đổi ngành là luật sai mà máy vẫn chặn theo: "mình" bị cấm cho mọi shop, trong khi nhiều shop xưng "mình" là đúng giọng ⇒ tách hai lớp (nguồn: HO-SO-DOANH-NGHIEP.md).
- Ví dụ trong skill văn phong có cảnh "chị X là khách thứ 47" — thợ dễ hiểu thành được bịa khách. Luật bằng chứng đứng trên skill (nguồn: phong/noi-dung-social/luat-noi-dung.md đầu tệp).
- Hai bộ đọc cùng một danh sách là hai bộ sẽ lệch: cổng gác và máy kiểm phiếu đọc chung hồ sơ qua một hàm (nguồn: phong/noi-dung-social/cong-cu/ho_so.py).

## 10. 🔗 Liên quan mảng khác
- Gói này chỉ có phòng Nội dung & Social và Văn phòng. Dựng video, SEO, web, chăm khách thuộc các phòng của Bản Trọn bộ — phòng này chỉ viết caption + xếp lịch (nguồn: phong/noi-dung-social/AGENTS.md mục 1).
- Máy kiểm phiếu chung đọc `HO-SO-DOANH-NGHIEP.md` ở gốc cho phòng nào khai dòng `ho_so:` trong `KIEM-CHUNG.md` — phòng này khai (nguồn: dieu-phoi/giao-viec/kiem_phieu.py · phong/noi-dung-social/KIEM-CHUNG.md).

## 11. ⚠️ Mâu thuẫn & chỗ chưa rõ
- Đã quyết (1.4a): một hồ sơ chung cả doanh nghiệp ở gốc khung; ô riêng một phòng là mục riêng trong cùng tệp (nguồn: HO-SO-DOANH-NGHIEP.md đầu tệp).
- Chữ cấm khớp theo chuỗi con, không phân biệt hoa thường: ô `xung_ho_cam` = "mình" cũng chặn "chính mình" trong câu khác nghĩa — chấp nhận (thừa còn hơn thiếu), thợ viết lại câu (nguồn: phong/noi-dung-social/KIEM-CHUNG.md).
- `cho_de_gia` trỏ tệp không có trong khung (vd `gia-chuan.json` ở hồ sơ ví dụ xưởng) ⇒ cổng gác chỉ cảnh báo "không có tệp giá để so", không chặn (nguồn: phong/noi-dung-social/cong-cu/ho_so.py).
- Luật quảng cáo ngành: nhiều ô "chưa chắc" — không phải tư vấn pháp lý (nguồn: phong/noi-dung-social/luat-noi-dung.md mục 6).

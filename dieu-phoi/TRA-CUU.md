# TRA CỨU — phần dài của `AGENTS.md` gốc (Điều phối mở KHI CẦN, không đọc mỗi phiên)

> Tách từ `AGENTS.md` ngày 24/11/2026 (BH8, việc mở BH5 3.3: `AGENTS.md` là khoản token lớn nhất còn lại — ~81k mỗi vòng thử THU-02, vì nó nằm trong ngữ cảnh mọi lượt sau).
> **Chữ dưới đây chép NGUYÊN VĂN từ `AGENTS.md` bản 1.2c** — không bỏ luật nào; `AGENTS.md` lõi giữ bản ngắn của từng mục + trỏ về đây. Số mục giữ như `AGENTS.md` (mục 1, 3, 4, 7, 8) để chỗ khác trỏ "AGENTS.md mục N" vẫn đúng.
> Lõi và tệp này nói khác nhau ⇒ tệp này đúng (chi tiết thắng tóm tắt), rồi sửa lõi.

| Mở khi | Mục |
|---|---|
| Hướng dẫn người dùng mở phiên, Chrome, phiên thợ riêng | 1 |
| Soạn phiếu, chọn model/effort, cần án lệ của 4 luật cứng | 3 |
| Cài gói, chạy script, dọn file tạm/rác | 4 |
| Nghiệm thu bằng mắt một việc khó | 7 |
| Ghi khối chi tiết vào báo cáo/sổ | 8 |
| Nguyên văn mục 0, 2, 3 (đầu), 6, 9 bản cũ | Phụ lục |

---

## 1. Mở phiên — một chỗ, một tài khoản

| | Cách |
|---|---|
| Mở | **Windows:** bấm đúp `MO.bat` (đặt file tạm vào `_tam\`, mở Claude Code ở gốc). **Máy khác:** mở terminal ở gốc, gõ `claude`. |
| Điều phối | gõ `/mo-phien <việc hôm nay>` — vai + cách điều hành: `dieu-phoi/mo-phien-dieu-phoi.md` |
| Làm với một phòng | `/nap-phong <phòng>` |
| Giao việc + nghiệm thu | `/giao-viec <việc>` — phiếu → agent con `tho` → agent con `nghiem-thu` |
| Việc lớn nhiều phòng (chỉ Bản Trọn bộ có lệnh này) | `/quy-trinh <nguyên văn lời chủ>` — máy chọn đúng quy trình liên phòng, khớp hai việc thì hỏi lại chủ |
| Claude in Chrome | **tuỳ chọn** (`MO.bat --chrome`). Không có thì bước đó làm tay — cách làm ghi ở chỗ dùng |

Lệnh và agent con nằm ở `.claude/skills/`, `.claude/agents/`, quyền ở `.claude/settings.json`. Không cần Claude app, Project, Cowork, máy ảo, tác vụ định kỳ.

---

## 3. (chi tiết) Phiếu · luồng · bốn luật cứng · model

### Phiếu giao thợ phải TỰ CHỨA — 7 mục (`dieu-phoi/giao-viec/MAU-PHIEU.md`)
Agent con **không thấy cuộc trò chuyện của Điều phối**, chỉ thấy phiếu. Phiếu bắt buộc có:
1. Đọc file nào · 2. Làm gì (≤ 8 bước) · 3. Được ghi đâu · 4. Cấm đụng gì · 5. Báo về theo mẫu khối ghi sổ · 6. **Một mục bắt tự tìm góc khuất & điểm mù**, báo bằng bằng chứng · **KIỂM** — điều kiện máy chấm được trên đầu ra, viết TRƯỚC khi giao.

### Luồng chuẩn
```
chủ     ra lệnh ─► ĐIỀU PHỐI (cửa DUY NHẤT nhận lệnh)
                     ├─ việc nhẹ, đọc luật, quyết hướng, viết chữ ─► tự làm
                     └─ việc nặng tay ─► phiếu ─► agent `tho` làm ─► agent `nghiem-thu` kiểm bằng máy
                                                               │
                     ĐIỀU PHỐI nhìn mục CẦN MẮT ─► GHI SỔ ◄────┘
```

### ⛔ Bốn luật cứng của luồng — vi phạm là hỏng hệ
1. **Điều phối là cửa DUY NHẤT nhận lệnh.** Mọi việc vào qua Điều phối, ra qua Điều phối.
2. **MỘT CÂY BÚT** — chỉ Điều phối ghi sổ.
3. **🔴 NGHIỆM THU BẰNG MÁY, KHÔNG BẰNG LỜI KHAI.** Câu thợ báo "xong" là **lời khai**, không phải bằng chứng. Nghiệm thu = agent `nghiem-thu` chạy `kiem_phieu.py` trên **file thật**; Điều phối tự mở file, so byte, đếm, chạy đúng script sẽ đọc nó.
   🎓 Án lệ gốc: một lượt báo `SUCCEEDED` sau 84 giây mà **0 file đổi** · một thợ khai *"máy chưa cài Python"* trong khi máy **đã có** — nó đo sai lệnh rồi kết luận về Python. ⇒ **Số đo của thợ đáng tin. Kết luận của thợ phải kiểm lại.**
4. **MỘT PHIÊN GHI TẠI MỘT THỜI ĐIỂM.** Đừng mở hai phiên cùng ghi một file — bản sau đè bản trước, **không một dòng cảnh báo**.

### Model + effort — Điều phối ghi DÒNG ĐẦU mỗi phiếu
Mẫu: `MODEL: inherit · EFFORT: medium — <lý do một câu>`. Agent con mặc định dùng model của phiên (`inherit`).
- Việc máy móc, đầu ra kiểm được bằng máy (chép file, đếm, chạy script có sẵn): model rẻ (`haiku`) là đủ.
- Việc chuyên môn (viết/sửa script, dựng web, gỡ lỗi): model mạnh của gói.
- Effort: bắt đầu `medium`; lượt trượt nghiệm thu thì leo một bậc; ghi lý do khi lên `max` (ăn hạn mức nhanh nhất).

---

## 4. Máy và file tạm

- **Python:** Windows dùng **`py`** (không dùng `python` — có thể là bản khác, cài gói vào bản này chạy bản kia là `ModuleNotFoundError`). ⛔ `python3`: trên Windows là lối tắt Microsoft Store, báo "Python was not found".
- **Không rải file tạm ra ngoài khung:** mọi file làm việc, bản thử, `node_modules`, bản render ghi trong gốc khung. File tạm: **`_tam\`**; đồ thử: **`_tam\thu-nghiem\<việc>\`**. `MO.bat` đặt `TEMP`, `TMP`, `npm_config_cache`, `PIP_CACHE_DIR` vào `_tam\` cho cả phiên; mở `claude` trần thì `%TEMP%` nằm ở ổ hệ thống ⇒ ghi thẳng `_tam\`.
- Cái **không tránh được** ngoài khung: dữ liệu của chính Claude Code (`%USERPROFILE%\.claude`), trình duyệt Playwright, hồ sơ Chrome — để nguyên.
- **Dọn rác trong lúc làm:** `__pycache__` (chạy `py -B`) · một kết quả một file · công cụ **dùng một lần**, tệp nháp, tệp thừa ⇒ `py -B cong-cu/doi_vao_tam.py <tệp>` (dời vào `_tam\_to_delete\<ngày>\` cho chủ xoá; máy từ chối hồ sơ, sổ, brief, báo cáo, máy `.py`) — ⛔ AI xoá tệp (`Remove-Item`, `del`, `rm`, `os.remove`…: lệnh xoá không có quyền cho sẵn ⇒ chủ bị hỏi giữa chừng; hook `chan_loi_khai.py` chặn); tệp đã ở `_tam\` ⇒ để nguyên; công cụ **có thể giúp lần sau** ⇒ GIỮ trong `cong-cu/` của việc, có `README.md`, thêm một dòng vào sổ chỉ mục công cụ của phòng. Phân vân ⇒ giữ. Khối báo về có dòng **"Rác: đã dọn … / còn để lại … vì …"**.

---

## 7. Nghiệm thu — không có bước này thì việc chưa xong

**Đo bằng ĐẦU RA, không bằng trạng thái khai báo.**
- **`SUCCEEDED` không có nghĩa là đã làm gì.** Đo bằng file thật trên đúng thư mục nó phải ghi (ngày sửa, số dòng, so byte).
- **Cờ mô tả một khả năng không phải là khả năng đó.**
- **Một quan sát đúng một lần không phải một thước đo.**
- **Chạy bằng máy trước, nhìn bằng mắt sau.** Grep/script chỉ để lọc chỗ cần nhìn.
- **Mục nào không đạt mà vẫn giao thì phải nói thẳng ra mục đó.** Im lặng nặng hơn làm sai.
- Với file dữ liệu: **chạy đúng cái script sẽ đọc nó**, đừng mở ra nhìn rồi đoán.

---

## 8. Ghi sổ — mẫu bắt buộc (chỉ Điều phối ghi)

Luật đầy đủ: `phong/AGENTS.md` mục 8 + **8b**. Khối chi tiết (trong `BAO-CAO.md` của đầu ra), giờ Việt Nam (UTC+7):
```
## [YYYY-MM-DD HH:MM] <tên việc> — <ai chạy: Điều phối / agent tho / script>
- Làm gì: …
- Số đo: … (con số thật, không ước lượng)
- Không đạt: … (bỏ trống thì ghi "không có")
- Việc đẻ ra: …
```

---

## Phụ lục — nguyên văn các mục còn lại của `AGENTS.md` 1.2c (lõi đã tóm; giữ để không mất án lệ)

### 0. Bạn đang ở đâu

Doanh nghiệp: ô `thuong_hieu` (`ten_mien`) — ngành ở ô `nganh` của `HO-SO-DOANH-NGHIEP.md`. *(Hồ sơ do Phòng Khởi Tạo điền. Luật chuyên môn riêng của bản gốc — bán web cho tiểu thương — còn nằm trong luật các phòng, viết lại ở bước sau.)*
Có **một người**: chủ, làm cùng một hệ AI nhiều phòng ban.
**Thư mục gốc = thư mục chứa file này.** Mọi đường dẫn trong luật tính từ đây; script tự dò gốc (đi ngược lên tới thư mục có `AGENTS.md` + `dieu-phoi/`). Chữ `{{GOC}}` trong luật = thư mục này.

### 2. Đọc gì — theo đúng thứ tự, KHÔNG quét cả thư mục

0. 🧭 **Chạy `py -B dieu-phoi/bang-dieu-khien/sinh_bang.py` rồi đọc `dieu-phoi/BANG-DIEU-KHIEN.md`** — số sống (`dieu-phoi/SO-SONG.csv`), việc chờ chủ, đầu ra chưa nghiệm thu, hiện trạng từng phòng. Script sinh, ⛔ không ai sửa tay. Dòng "⬜ chưa có" = khuôn trống/tuỳ chọn, không phải lỗi.
   ➕ **Làm việc với một phòng** ⇒ đọc thêm `phong/<phòng>/NAP-PHONG.md` (hồ sơ nạp, đủ để làm việc ngay không cần lục sổ). Chỉ mở sổ/AGENTS phòng khi hồ sơ trỏ tới, hồ sơ còn khuôn trống, hoặc bảng báo "hồ sơ cũ hơn sổ".
1. **File này.**
2. `phong/AGENTS.md` — luật nền mọi phòng (cổng người · nghiệm thu · ghi sổ 8b).
3. `phong/<phòng>/AGENTS.md` — nhiệm vụ và ranh giới riêng.
4. `phong/<phòng>/so.md` — phần đầu sổ: `🧭 PHÒNG ĐANG LÀM GÌ` · `📌 VIỆC CÒN MỞ` · `🎓 ÁN LỆ`, rồi vài dòng mới nhất dưới `## NHẬT KÝ`.
5. `dieu-phoi/so-chung.md` — việc mở **`TỚI {{CHU}}` / giữa hai phòng** + chỉ mục án lệ + nhật ký Điều phối.
6. `dieu-phoi/SO-SONG.csv` — mở **chỉ khi** đụng tới một con số sống (số dư, hạn mức, giá dịch vụ).

### 3. Phân vai trong MỘT tài khoản

| | **Điều phối** (phiên chính) | **Thợ** (agent con `tho`) | **Nghiệm thu** (agent con `nghiem-thu`) |
|---|---|---|---|
| Làm | Đọc luật · chia việc · soạn phiếu · viết chữ cho người đọc · soi góc khuất · quyết việc của máy · **ghi sổ** | Làm đúng **một phiếu**: script, file, nhiều file, chạy lệnh · tự kiểm bằng máy · báo về | Chỉ nhận **phiếu + thư mục đầu ra** · chạy `kiem_phieu.py` · trả ĐẠT / KHÔNG ĐẠT + bằng chứng |
| ⛔ Không | Tự làm việc chuyên môn dài của phòng thay thợ · nghiệm thu bằng lời khai | **Ghi sổ** · quyết hướng · viết chữ bán hàng ra ngoài | Đọc lời khai thợ (`BAO-CAO*`, `NOP-BAI.csv`) · ghi file |

Người dùng muốn mở **phiên thợ riêng** thay agent con: mở thêm `MO.bat --tho` (đúng chữ `--tho`), gõ *"Đọc và làm đúng dieu-phoi/giao-viec/<MÃ>/PHIEU.md"*. Luật thợ áp nguyên.

#### 🔴 LUẬT MỘT CÂY BÚT
> **Chỉ Điều phối ghi vào `phong/*/so.md`, `phong/*/NAP-PHONG.md`, `dieu-phoi/so-chung.md`, `dieu-phoi/SO-SONG.csv`.**

Thợ làm xong thì **báo lại bằng một khối tóm tắt** + một dòng hộp nộp bài `dieu-phoi/giao-viec/NOP-BAI.csv` (hộp thư, không phải sổ). Hai ngòi bút cùng ghi một quyển sổ là mua "bản luật thứ bảy".

### 6. ⛔ Điều cấm — vi phạm là hỏng việc của chủ

1. ⛔ **Không bịa bằng chứng khách hàng** (lời thoại khách, số dự án, lời chứng thực). Không có thứ hợp thì viết tình huống giả định tường minh.
2. ⛔ **Không gõ số tiền từ trí nhớ.** Số sống ở `dieu-phoi/SO-SONG.csv`; bảng giá của doanh nghiệp ở file giá do Phòng Khởi Tạo lập (bản gốc: `gia-chuan.json`).
3. ⛔ **Không viết lại luật cho gọn.** Mỗi đoạn trong `phong/` là một án lệ mua bằng một buổi tối hỏng việc. Vá thì vá thêm.
4. 🔴 **Đưa file ra ngoài (GitHub, gửi khách, đóng gói): chép TỪNG FILE theo danh sách, cấm quét cả thư mục rồi chép.** Lọc bí mật theo **ĐUÔI** (`.env`, `.key`, `.pem`) **và** theo tên (`khoa-api.env` có đuôi `.env` nhưng tên khác — án lệ gốc suýt đẩy khoá API lên GitHub), loại `__pycache__/`, `_tam/`. Chép xong **quét ngược** bằng `py -B cong-cu/quet_khoa.py <thư mục>` trước khi đẩy. Git giữ vĩnh viễn kể cả khi xoá file sau.
5. ⛔ **Không mở `.env`, file khoá, file tên có chữ "key"** — `.claude/settings.json` chặn đọc cho mọi agent.

### 9. (ghi chú dưới bảng phòng)
⚠️ **Giao việc cho một phòng chưa có luật là chôn việc, không phải giao việc.** Phòng "chưa viết" ⇒ Điều phối giữ việc.
⚠️ **Không mở hai phòng cùng lúc** — 37% lỗi của hệ nhiều agent là lỗi phối hợp (nghiên cứu MAST).

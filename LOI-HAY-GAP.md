# Lỗi hay gặp và cách sửa

> 14/12/2026 (vòng 8: thêm L21–L22). Gom từ các lần chạy thử trên máy Windows (26–28/11/2026), các vòng thử 1–6 và câu người mua hỏi thật.
> Bản Miễn phí không có `HUONG-DAN.md`: chỗ trỏ tới nó, xem `README.md`. Mỗi lỗi có **mã Lxx** — `KIEM-MAY.bat` in đúng mã này cạnh dòng ❌ / ⚠️.

**Kẹt mà không biết lỗi gì:** bấm đúp `KIEM-MAY.bat` ở thư mục này. Nó kiểm 13 thứ trong vài giây, không cài gì, không sửa gì,
mỗi chỗ hỏng in kèm cách sửa. Bản ghi để gửi người bán: `_tam\kiem-may.txt`.

Cột "Ai sửa": **bạn** = bạn tự làm theo dòng cách sửa · **người bán** = lỗi của gói, gửi `_tam\kiem-may.txt`.

| Mã | Bạn thấy gì | Vì sao | Cách sửa | Ai sửa |
|---|---|---|---|---|
| L01 | Không thấy `MO.bat`; hoặc mở ra thư mục `co-phi\co-phi\`; hoặc `KIEM-MAY.bat` báo "đang chạy từ BÊN TRONG tệp zip" / "nằm trong Program Files" | "Extract All" tạo thêm một tầng thư mục; bấm đúp vào zip thì Windows chỉ mở xem, chưa giải nén; Program Files không cho ghi | Mở thư mục `co-phi` bên trong. Chưa giải nén: chuột phải tệp zip → **Extract All** → chọn `D:\` hoặc `Documents`. | bạn |
| L02 | "Windows protected your PC" khi bấm `MO.bat` | Tệp tải từ mạng mang dấu "từ Internet" | Bấm **More info → Run anyway**. Gỡ dấu cho cả thư mục một lần: mở PowerShell, dán lệnh `KIEM-MAY.bat` in ra (`Get-ChildItem … -Recurse \| Unblock-File`). Lần sau: chuột phải zip → Properties → tick **Unblock** trước khi giải nén. | bạn |
| L03 | `[LOI] Chua cai Claude Code` | Máy chưa có Claude Code | Mở PowerShell, gõ `irm https://claude.ai/install.ps1 \| iex`. Xong **đóng hết cửa sổ**, bấm lại `MO.bat`. | bạn |
| L04 | `[LOI] Khong thay lenh "py"`; hoặc trong Claude Code mọi lệnh báo **hook error** / "Guardrail … chặn cho an toàn" | Hàng rào an toàn của khung chạy bằng lệnh `py`. Python bản Microsoft Store không có `py`. Thiếu `py` thì khung **đóng cửa** (chặn mọi công cụ) thay vì chạy không có rào. | Cài Python từ python.org, tick **"py launcher"** và **"Add python.exe to PATH"**; hoặc `winget install -e --id Python.Python.3.12`. Có bản Store: Settings → Apps → Advanced app settings → **App execution aliases** → tắt `python.exe`, `python3.exe`. macOS/Linux: khung chưa hỗ trợ chính thức (hook gọi `py`). | bạn |
| L05 | `KIEM-MAY.bat` báo chưa đăng nhập; Claude Code hỏi đăng nhập; báo **đang dùng khoá API** | Chưa đăng nhập, hoặc đăng nhập nhầm bằng khoá API (trả tiền theo token, không dùng gói Pro) | Bấm `MO.bat`, chọn đăng nhập bằng **tài khoản Claude** (gói Pro), làm theo trình duyệt. Đang dùng khoá API mà có gói Pro: trong Claude Code gõ `/logout` rồi `/login`. | bạn |
| L06 | `KIEM-MAY.bat` báo "Quyền dựng sẵn … chỗ lệch", "Hook chặn … chạy lệch", hoặc "Claude Code vẫn bị chặn quyền" | Tệp luật của gói bị sửa / hỏng, hoặc lỗi của gói | **Đừng tự sửa `.claude\settings.json`.** Giải nén lại gói từ zip gốc. Vẫn còn: gửi `_tam\kiem-may.txt` cho người bán. | người bán |
| L07 | **AI hỏi "Allow Claude to use PowerShell?" liên tục**, máy kiểm không chạy | Lần đầu mở bạn chọn **No** ở câu hỏi *trust* ⇒ Claude Code bỏ qua toàn bộ luật dựng sẵn của khung | Đóng cửa sổ, bấm lại `MO.bat`, chọn **Yes** ở "Do you trust the files in this folder?". Đã chọn Yes mà vẫn hỏi từng lệnh `py -B …` của khung ⇒ mã L06. | bạn |
| L08 | Dòng `[MAY] … thiếu`, "🧰 Máy thiếu", hoặc `KIEM-MAY.bat` báo ⚠️ "Đồ phòng cần" | Phòng đó cần thêm phần mềm (Node.js cho Phễu, ffmpeg cho Video…) — **không phải lỗi**, phòng khác vẫn chạy | Chỉ khi dùng phòng đó: cài theo lệnh in kèm. Bảng đủ: `cong-cu\phu-thuoc\YEU-CAU-MAY.md` (Bản Trọn bộ). | bạn |
| L09 | Lỗi lạ khi ghi tệp sâu bên trong; `KIEM-MAY.bat` báo đường dẫn dài | Windows giới hạn 260 ký tự cho cả đường dẫn tệp; thư mục gốc dài quá ~170 ký tự là chạm | Chuyển cả thư mục lên gần gốc ổ, vd `D:\mnmd\`. Tên có dấu, có dấu cách thì **không sao**. | bạn |
| L10 | Tệp "biến mất", "đang dùng bởi chương trình khác", đồng bộ chậm | Thư mục nằm trong OneDrive: tệp có thể chỉ nằm trên mây, hoặc bị khoá khi đang đồng bộ | Chuyển thư mục ra ngoài OneDrive (vd `D:\mnmd\`), hoặc chuột phải thư mục → **Always keep on this device**. | bạn |
| L11 | Ảnh / video / web hỏng giữa chừng; `KIEM-MAY.bat` báo ổ còn dưới 2 GB | Ổ đầy | Dọn ổ hoặc chuyển thư mục khung sang ổ khác. | bạn |
| L12 | `KIEM-MAY.bat` báo không đọc được `.claude\settings.json`, thiếu hook | Giải nén thiếu tệp (thư mục `.claude` bị ẩn khi chép tay), hoặc tệp bị sửa | Giải nén lại **toàn bộ** zip (đừng chép từng thư mục). | bạn |
| L13 | Thấy tốn lượt nhanh dù việc nhỏ; `KIEM-MAY.bat` báo ⚠️ "Đồ cài thêm" | Skill / plugin / agent cài trong **tài khoản** của bạn (không phải của khung) được nạp vào mỗi lượt. Đo 13/12: 30 món ≈ +7.000 token/lượt | Không bắt buộc. Tắt cái không dùng: `/plugin`, `/skills` (cách tắt: `HUONG-DAN.md` mục 5). | bạn |
| L14 | `KIEM-MAY.bat` / `quet_khoa.py` báo "N file có khoá" | Có khoá API ghi thẳng vào tệp — gửi tệp đó cho ai là lộ khoá | Xoá khoá khỏi tệp, đặt khoá trong biến môi trường (không ghi vào tệp). Khoá đã lộ: vào trang của dịch vụ đó tạo khoá mới, huỷ khoá cũ. | bạn |
| L15 | **Hết hạn mức giữa việc** (Claude Code báo hết hạn mức kèm giờ mở lại) | Gói Pro có hạn mức theo khung 5 giờ | Không mất gì: tệp đã ghi vẫn còn. Đến giờ Claude Code báo, `MO.bat` → `/mo-phien`: việc dở hiện ở "📦 Đầu ra chưa kiểm định" — bảo AI "việc <mã> dở vì hết hạn mức, làm tiếp". Quy trình nhiều chặng: xem mã L16. | bạn |
| L16 | Sợ quy trình nhiều chặng (vd Dựng thương hiệu 7 chặng) **nuốt hết hạn mức** | Mỗi chặng là một lượt AI Agent chuyên môn + kiểm định; phiên càng dài mỗi lượt càng đắt | **Chế độ tiết kiệm lượt:** xem ước trước `py -B cong-cu\cai-dat\uoc_luot.py <tên quy trình>`; mỗi phiên **một chặng**; xong chặng đóng cửa sổ; lần sau `MO.bat` → `/mo-phien` → "chạy tiếp quy trình". Đang dở ở đâu: `py -B cong-cu\cai-dat\uoc_luot.py tiep`. (Bản Trọn bộ) | bạn |
| L17 | `/cai-phu-thuoc` báo mạng chập | Mạng rớt giữa chừng | Máy không để lại tệp dở. Đợi mạng ổn, gõ lại đúng lệnh cũ; món đã cài thì nó bỏ qua. (Bản Trọn bộ) | bạn |
| L18 | `/khoi-tao` báo **"LUẬT ĐÃ BỊ SỬA khi chưa gật"** | Có tệp luật bị sửa tay sau lần chụp | Trả tệp luật về như cũ; điều dặn riêng viết vào `CLAUDE.local.md` (`HUONG-DAN.md` mục 9). Luật chỉ đổi qua `/khoi-tao gật`. (Bản Trọn bộ) | bạn |
| L19 | AI "không chịu dừng", báo còn thiếu sổ / báo cáo trước khi xong lượt | Hàng rào Stop của khung: việc chưa ghi sổ thì chưa được báo xong (tối đa 3 lần nhắc rồi cho dừng kèm cảnh báo) | Không phải lỗi. Để AI ghi nốt. Bị nhắc mãi một chỗ: dán nguyên văn dòng nhắc vào `/mo-phien`. | bạn |
| L20 | Chữ tiếng Việt trong cửa sổ đen thành dấu `?` hoặc ô vuông | Cửa sổ dòng lệnh cũ không dùng bảng mã UTF-8 | `MO.bat` và `KIEM-MAY.bat` đã tự bật UTF-8. Vẫn lỗi: mở bằng **Windows Terminal** (có sẵn trên Windows 11). | bạn |
| L21 | Chạy tự động (`claude -p …`, lịch chạy) trên thư mục vừa giải nén: **thoát ngay** hoặc hỏi quyền cả những máy khung đã cho sẵn | Claude Code chưa **tin (trust)** thư mục này: thư mục chưa tin thì bỏ qua quyền cho sẵn trong `.claude\settings.json`, mà chế độ tự động không hiện hộp hỏi | Mở thư mục một lần bằng `MO.bat` (hoặc `claude` thường), chọn **Yes, I trust this folder**. Xong mới chạy tự động. | bạn |
| L22 | Trong **Git Bash**, chạy `claude -p "/usage"` (hoặc đưa lệnh `/…` làm tham số cho `claude`) thì Claude nhận `C:/Program Files/Git/usage` | Git Bash tự đổi tham số bắt đầu bằng `/` thành đường dẫn Windows trước khi chuyển cho chương trình | Chạy từ cmd / PowerShell / Windows Terminal, hoặc mở `claude` trước rồi gõ `/usage` bên trong. Phải dùng Git Bash thì đặt trước lệnh: `MSYS_NO_PATHCONV=1 claude -p "/usage"`. | bạn |

Kẹt chỗ khác: gõ `/mo-phien` rồi dán **nguyên văn** dòng lỗi. Vì sao luật khắt khe ở từng chỗ: sổ bài học vận hành `AN-LE.md` (Bản Trọn bộ).

## Hỏi quyền: chỗ nào vẫn hỏi, vì sao

Khung cho sẵn quyền cho **đúng những máy kiểm của khung** (lệnh `py -B <máy>.py` mà tài liệu khung bảo AI gõ) — chạy thẳng, không
hỏi. Những thứ dưới đây **vẫn hỏi, cố ý**, vì mỗi cái là một cửa bạn nên thấy:

- **Sửa / tạo tệp ngoài thư mục giao việc.** Chọn "Yes, allow all edits during this session" để khỏi hỏi lại trong phiên đó.
  Trong `dieu-phoi\giao-viec\` (brief giao việc + đầu ra của AI Agent chuyên môn) khung cho sẵn sửa/tạo tệp, **trừ tệp Python** (`.py` `.pyw` `.pyc` `.pyd`
  vẫn hỏi). Được vậy vì máy kiểm brief chỉ chạy dòng `lenh` dạng `py -B <máy có sẵn của khung>.py …`: brief không gọi được lệnh lạ,
  cũng không gọi được tệp Python vừa viết trong thư mục giao việc.
- **Lệnh lạ** ngoài máy của khung (cài phần mềm, `npm`, `git`, lệnh nối `&&`, …).
- **Gọi mạng / dịch vụ tốn tiền / đăng bài** — 4 điểm phê duyệt của bạn (`HUONG-DAN.md` mục 3).

Bấm "Yes, and don't ask again" cho một lệnh: Claude Code ghi vào `.claude\settings.local.json` của bạn — khung không đụng tới tệp đó.

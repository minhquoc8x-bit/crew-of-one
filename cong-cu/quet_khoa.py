# -*- coding: utf-8 -*-
"""quet_khoa.py — quét file xem có lọt khoá API không (so với giá trị các biến môi trường khoá + mẫu khoá phổ biến).
Dùng: py -B cong-cu/quet_khoa.py [<thư mục> ...]   (macOS/Linux: python3)
      không truyền thư mục ⇒ quét cả gốc khung (tự dò: thư mục có AGENTS.md + dieu-phoi/).
Bỏ qua node_modules, .git, _tam, file > 50 MB. In "N file có khoá" (phải 0). Mã thoát: 0 = sạch · 1 = có khoá.
Thêm 10/11/2026 (Y6). Khung 1.2b (BH4 23/11/2026): in UTF-8 (console Windows cũ sập khi in tiếng Việt), mặc định quét
gốc khung, mã thoát, thêm mẫu khoá GitHub / AWS / Anthropic / khoá riêng PEM + biến GEMINI/ANTHROPIC/GITHUB.
⚠️ Không in giá trị khoá — chỉ in đường dẫn file."""
import os
import re
import sys

for _st in (sys.stdout, sys.stderr):
    try:
        _st.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

TEN_BIEN = ("OPENAI_API_KEY", "YOUTUBE_API_KEY", "XKIRO_API_KEY", "ELEVENLABS_API_KEY", "SERPAPI_KEY",
            "GEMINI_API_KEY", "ANTHROPIC_API_KEY", "GITHUB_TOKEN", "DATAFORSEO_PASSWORD")
vals = [os.environ[k] for k in TEN_BIEN if len(os.environ.get(k, "")) >= 12]
# (?<![A-Za-z0-9]) = khoá đứng đầu từ — 23/11: "space-grote|sk-vietnamese" (tên font) từng khớp sk- (dương tính giả)
mau = re.compile(rb"(?<![A-Za-z0-9])(sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|sk_[0-9a-f]{40,}|gh[pousr]_[A-Za-z0-9]{30,}"
                 rb"|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16})|-----BEGIN [A-Z ]*PRIVATE KEY-----")
BO = {"node_modules", ".git", "_tam", "__pycache__"}


def goc_khung():
    c = os.path.dirname(os.path.abspath(__file__))
    while True:
        if os.path.isfile(os.path.join(c, "AGENTS.md")) and os.path.isdir(os.path.join(c, "dieu-phoi")):
            return c
        cha = os.path.dirname(c)
        if cha == c:
            return os.getcwd()
        c = cha


n = hit = 0
for goc in (sys.argv[1:] or [goc_khung()]):
    for d, dn, fs in os.walk(goc):
        dn[:] = [x for x in dn if x not in BO]
        for f in fs:
            p = os.path.join(d, f)
            try:
                if os.path.getsize(p) > 50_000_000:
                    continue
                with open(p, "rb") as fh:
                    b = fh.read()
            except OSError:
                continue
            n += 1
            if any(v.encode() in b for v in vals) or mau.search(b):
                hit += 1
                print("CÓ KHOÁ:", p)
print(f"quét {n} file, {len(vals)} giá trị biến + mẫu khoá: {hit} file có khoá")
sys.exit(1 if hit else 0)

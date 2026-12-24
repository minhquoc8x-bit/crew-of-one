#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""shop_chung.py — phần dùng chung của phòng Shop trên sàn (Shopee, TikTok Shop). Không chạy riêng.

Một chỗ cho: đường dẫn phòng/gốc khung, đọc hồ sơ doanh nghiệp (dùng CHUNG bộ đọc của `kiem_phieu.py`), đọc ô
`nhan_dien` (dùng CHUNG `cong-cu/nhan_dien.py`), giờ Việt Nam, tìm phông có đủ dấu tiếng Việt, luật ghi tệp
(dùng CHUNG `cong-cu/vung_an_toan.py`), bộ lọc chữ cấm trên sàn (số điện thoại, link, @, mã QR…).
Chỉ thư viện chuẩn (Pillow chỉ nạp khi gọi hàm phông).
"""
import json
import os
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
sys.dont_write_bytecode = True

CONG_CU = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(CONG_CU)
GOC = os.path.dirname(os.path.dirname(PHONG))
DU_LIEU = os.path.join(PHONG, "du-lieu")
HO_SO = os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")
GIO_VN = timezone(timedelta(hours=7))

sys.path.insert(0, os.path.join(GOC, "cong-cu"))
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import vung_an_toan as VAT  # noqa: E402

try:
    import kiem_phieu as KP  # noqa: E402
except Exception:  # pragma: no cover — gói thiếu máy kiểm phiếu thì đọc hồ sơ bằng bộ đọc rút gọn dưới
    KP = None
try:
    import nhan_dien as ND  # noqa: E402
except Exception:  # pragma: no cover
    ND = None

MA_DAT, MA_TRUOT, MA_HONG = 0, 1, 2
SAN_TEN = {"shopee": "Shopee", "tiktok-shop": "TikTok Shop"}


def cach_cai_anh():
    """MỘT cách cài Pillow + numpy, giống hệt dòng KIEM-MAY / MO in: Trọn bộ qua máy cài (hỏi trước khi tải, đúng
    bản ghim), Miễn phí bằng đúng lệnh pip ghi trong README Bản Miễn phí."""
    if os.path.isfile(os.path.join(GOC, "cong-cu", "phu-thuoc", "cai_phu_thuoc.py")):
        return "py -B cong-cu/phu-thuoc/cai_phu_thuoc.py cai pip-pillow pip-numpy"
    return "py -m pip install pillow numpy"   # đúng một cách cài, giống hệt README + trang giới thiệu Bản Miễn phí
TRONG = {"", "không", "chưa có", "chưa", "-", "—", "khong", "chua co"}


def bay_gio():
    return datetime.now(GIO_VN)


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def bo_dau(s):
    s = unicodedata.normalize("NFD", nfc(s).lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d")


def doc_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


VUNG_RA = ("phong/shop-san/ra/**",)   # chỗ riêng của phòng: bộ shop dựng xong nằm ở phong/shop-san/ra/<shop>/
RA_MAC_DINH = os.path.join(PHONG, "ra")


def ghi_tep(p, chu, them=VUNG_RA, duoi=None):
    """Ghi chữ vào `p` sau khi qua luật vùng an toàn của khung. Trả None hoặc câu lý do (không ghi gì)."""
    ly_do = VAT.ly_do_cam_ghi(p, them=them, duoi=duoi)
    if ly_do:
        return ly_do
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:  # ghi: đường đã qua ly_do_cam_ghi ở dòng trên
        f.write(chu)
    return None


def tim_thu_muc_anh(tm, goc_ban_thao=None):
    """Thư mục ảnh chụp của một sản phẩm: đường tuyệt đối · tính từ phòng (`anh-chup/<mã>`) · từ gốc khung · từ chỗ bản thảo."""
    if not tm:
        return None
    if os.path.isabs(tm):
        return tm
    for goc in (PHONG, GOC, goc_ban_thao):
        if goc and os.path.isdir(os.path.join(goc, tm)):
            return os.path.join(goc, tm)
    return os.path.join(PHONG, tm)


def kiem_thu_muc_ra(ra):
    """Thư mục ra phải nằm trong vùng an toàn (`phong/shop-san/ra/…`, `_tam/…` hoặc `dieu-phoi/giao-viec/<MÃ>/ra/…`).
    Trả None hoặc lý do."""
    return VAT.ly_do_cam_ghi(ra, them=VUNG_RA, thu_muc=True)


# ---------------------------------------------------------------------------------------------------------------- hồ sơ
RE_O = re.compile(r"^-\s*([a-z0-9_]+)\s*:\s*(.*?)\s*$")


def doc_ho_so(p=None):
    """{ô: giá trị} của hồ sơ doanh nghiệp. Không có tệp ⇒ {}."""
    p = p or HO_SO
    if not os.path.isfile(p):
        return {}
    if KP is not None:
        try:
            return {k: nfc(v) for k, v in KP.doc_ho_so(p).items()}
        except Exception:
            pass
    o = {}
    with open(p, encoding="utf-8") as f:
        for ln in f.read().splitlines():
            m = RE_O.match(ln)
            if m and m.group(1) not in o:
                o[m.group(1)] = nfc(m.group(2).strip().strip("`"))
    return o


def ds_o(v):
    if v is None:
        return []
    v = nfc(v).strip()
    if v.lower() in TRONG or re.search(r"\{\{\s*[A-Za-z0-9_]+\s*\}\}", v):
        return []
    return [x.strip() for x in v.split(" · ") if x.strip()]


def co_gia_tri(v):
    return v is not None and nfc(v).strip().lower() not in TRONG and not re.search(r"\{\{", v or "")


def ho_so_chay_thu(ho_so_p=None):
    """Hồ sơ doanh nghiệp có ô `chay_thu: có …` (doanh nghiệp hư cấu) ⇒ bộ shop chỉ để xem."""
    try:
        with open(ho_so_p or HO_SO, encoding="utf-8") as f:
            return bool(re.search(r"(?mi)^-\s*chay_thu\s*:\s*có\b", nfc(f.read())))
    except OSError:
        return False


def nhan_dien(ho_so_p=None):
    """{mau, phu[], chu, logo} từ ô nhan_dien · None nếu `chưa có` / không có ô / thiếu máy đọc."""
    if ND is None:
        return None
    try:
        return ND.tach(ND.doc_o(ho_so_p or HO_SO))
    except Exception:
        return None


# --------------------------------------------------------------------------------------------------------- chữ cấm sàn
RE_SDT = re.compile(r"(?<![\d])(?:\+?84|0)(?:[\s.\-]?\d){8,10}(?![\d])")
RE_LINK = re.compile(r"(?i)\b(?:https?://|www\.)\S+|\b[\w\-]+\.(?:com|vn|net|org|io|me|link|shop|store)(?:/\S*)?\b")
RE_AT = re.compile(r"(?<![\w])@[\w.]{2,}")
RE_EMAIL = re.compile(r"[\w.+%\-]+@[\w\-]+(?:\.[\w\-]+)*\.[A-Za-z]{2,}")
CHU_RA_NGOAI = ("zalo", "facebook", "fb.com", "messenger", "inbox riêng", "nhắn ngoài", "mã qr", "qr code", "quét mã",
                "instagram", "website của shop", "gọi số", "hotline", "fanpage", "fan page")   # (vòng 17, V12) "fanpage" lọt bài sàn


def soi_ra_ngoai(chu):
    """Chữ dẫn khách ra khỏi sàn: số điện thoại, email, link, @tài khoản, chữ "zalo", "mã QR"… ⇒ [lý do]."""
    loi = []
    s = nfc(chu)
    for rx, ten in ((RE_SDT, "số điện thoại"), (RE_EMAIL, "email"), (RE_LINK, "đường link"), (RE_AT, "@tài khoản")):
        m = rx.search(s)
        if m:
            loi.append(f"có {ten} `{m.group(0).strip()[:40]}` — hai sàn cấm dẫn khách ra ngoài sàn")
    thap = bo_dau(s)
    for t in CHU_RA_NGOAI:
        if re.search(r"(?<!\w)" + re.escape(bo_dau(t)) + r"(?!\w)", thap):
            loi.append(f"có chữ `{t}` — hai sàn cấm dẫn khách sang kênh khác")
    return loi


# ------------------------------------------------------------------------------------------------------------- phông
THU_MUC_PHONG = [
    os.path.join(PHONG, "phong-chu"),
    os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
    os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts"),
    "/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts"),
    "/Library/Fonts", "/System/Library/Fonts", os.path.expanduser("~/Library/Fonts"),
]
PHONG_LUI = {
    "sans": ["Be Vietnam Pro", "Inter", "Segoe UI", "Arial", "Roboto", "Noto Sans", "DejaVu Sans", "Liberation Sans", "FreeSans"],
    "serif": ["Noto Serif", "Lora", "Cambria", "Times New Roman", "Georgia", "DejaVu Serif", "Liberation Serif", "FreeSerif"],
}
CHU_THU_DAU = "Ầẫỡựỹđươ"
_BANG_PHONG = None


def _quet_phong():
    global _BANG_PHONG
    if _BANG_PHONG is not None:
        return _BANG_PHONG
    from PIL import ImageFont
    bang = []
    da = set()
    for d in THU_MUC_PHONG:
        if not d or not os.path.isdir(d):
            continue
        for g, _, ts in os.walk(d):
            for t in sorted(ts):
                if not t.lower().endswith((".ttf", ".otf", ".ttc")):
                    continue
                p = os.path.join(g, t)
                if p in da:
                    continue
                da.add(p)
                try:
                    f = ImageFont.truetype(p, 20)
                    ho, kieu = f.getname()
                except Exception:
                    continue
                bang.append((ho or "", kieu or "", p))
    _BANG_PHONG = bang
    return bang


def _du_dau(p):
    from PIL import Image, ImageDraw, ImageFont
    try:
        f = ImageFont.truetype(p, 40)
    except Exception:
        return False

    def m(c):
        im = Image.new("L", (90, 90))
        ImageDraw.Draw(im).text((10, 10), c, font=f, fill=255)
        return im.tobytes()
    nd = m("\U0010FFFD")
    return all(m(c) != nd for c in CHU_THU_DAU)


def _diem_kieu(kieu, dam):
    k = kieu.lower().replace(" ", "")
    if "italic" in k or "oblique" in k:
        return 99
    ten = {300: ["light"], 400: ["regular", "book", "normal", ""], 500: ["medium"], 600: ["semibold", "demibold"],
           700: ["bold"], 800: ["extrabold", "heavy"], 900: ["black"]}
    for w, ds in ten.items():
        if k in ds:
            return abs(w - dam) // 100
    return 5


def tim_phong(ten=None, dam=400, loai="sans"):
    """(đường tệp phông, tên phông thật, ghi chú) — phông `ten` nếu máy có và đủ dấu tiếng Việt, không thì phông lùi.
    Không tìm thấy phông nào ⇒ (None, None, lý do)."""
    bang = _quet_phong()
    ung = ([ten] if ten else []) + PHONG_LUI.get(loai, PHONG_LUI["sans"]) + PHONG_LUI["sans"]
    for i, ho in enumerate(ung):
        hop = [(k, p) for h, k, p in bang if h.lower() == ho.lower()]
        hop.sort(key=lambda x: _diem_kieu(x[0], dam))
        for k, p in hop:
            if _diem_kieu(k, dam) >= 99:
                continue
            if _du_dau(p):
                ghi = "" if (i == 0 and ten) else (f"máy không có phông `{ten}` đủ dấu — dùng `{ho}`" if ten else "")
                return p, f"{ho} {k}".strip(), ghi
    return None, None, "không tìm thấy phông nào có đủ dấu tiếng Việt (thả tệp .ttf vào phong/shop-san/phong-chu/)"

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sinh_bang.py — sinh BANG-DIEU-KHIEN.md + BANG-DIEU-KHIEN.html cho {{THUONG_HIEU}} (D2 02/11, D3 + D4 + D4b 03/11, D5 05/11/2026).

CHỈ ĐỌC các nguồn (SO-SONG.csv, NOP-BAI.csv, sổ, xlsx, ngày sửa file, so byte xuong-web). Ghi đúng 2 file
bảng ở gốc --goc, nguyên tử (.tmp rồi os.replace), + bộ nhớ đệm trong _tam. Chỉ thư viện chuẩn.
Chạy: py dieu-phoi/bang-dieu-khien/sinh_bang.py  (Windows; máy khác: python3) — TỰ DÒ GỐC: đi ngược từ chỗ đặt
script (rồi thư mục đang đứng) lên tới thư mục có AGENTS.md + dieu-phoi/. --goc chỉ cần khi chạy script từ chỗ khác.
Khung 1.2b (BH4): nguồn THIẾU FILE (khuôn trống, tính năng tuỳ chọn: nhịp tác vụ, nhật ký thợ, xlsx, clone) ⇒ ghi
"chưa có", KHÔNG tính là lỗi, KHÔNG sập. Phòng: mọi thư mục `phong/<x>/` có `so.md` (thứ tự quen trước).
"""
# BH4 (khung 1.2b): placeholder dung trong f-string — Phong Khoi Tao thay chu trong chuoi duoi, f-string giu nguyen
_PH_CHU = "{{CHU}}"  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
_PH_THUONG_HIEU = "{{THUONG_HIEU}}"  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
import argparse
import csv
import filecmp
import html as html_mod
import json
import os
import re
import sys
import time
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, date, timedelta, timezone

# console Windows (bat, cp1252) không in được tiếng Việt/emoji — ép UTF-8 an toàn
for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

GIO_VN = timezone(timedelta(hours=7))
HOM_NAY = datetime.now(GIO_VN)
NGAN_SACH_MD = 32 * 1024  # byte UTF-8 (D4b: 🧭 không bao giờ cắt; bản 24 KB của D4 vẫn phải cắt)
TRAN_CHU = "32 KB"
NGAN_SACH_QUET_LINUX = 20  # giây cho lưới quét trên máy chậm/ổ mạng (D4b): hộp nộp bài mới là nguồn chính

# D4: đo thời gian từng phần, in cuối lệnh (đo được trên ổ mạng/máy chậm: lưới quét rất chậm)
THOI_GIAN = {}
_BO_DO = 0


def do(ten):
    """Bọc một đoạn đo thời gian: `with do('so sánh push'): ...`"""
    class _D:
        def __enter__(self):
            self.t = time.perf_counter()
            return self

        def __exit__(self, *a):
            THOI_GIAN[ten] = THOI_GIAN.get(ten, 0.0) + (time.perf_counter() - self.t)
            return False
    return _D()

MUC_THU = {"🔴": 0, "🟡": 1, "⚪": 2}

# Khung 1.2b: thứ tự + tên hiển thị các phòng quen; phòng mới (Phòng Khởi Tạo thêm) tự nhận nếu có `phong/<x>/so.md`.
TEN_PHONG = [
    ("web", "🏗️ Web"), ("seo-geo", "🧭 SEO/GEO"), ("video", "🎬 Video"), ("youtube", "📺 YouTube"),
    ("noi-dung-social", "📣 Nội dung & Social"), ("pheu", "🍬 Phễu"), ("khach-hang", "🧑‍💼 Khách hàng"),
    ("khoi-tao", "🧰 Khởi Tạo"), ("van-phong", "🗂️ Văn phòng"),
]


def ds_phong(goc):
    """[(key, tên, 'phong/<key>/so.md')] — phòng quen (đủ, kể cả chưa có sổ ⇒ báo 'chưa có') + phòng lạ có so.md."""
    ten = dict(TEN_PHONG)
    out = [(k, t, f"phong/{k}/so.md") for k, t in TEN_PHONG if os.path.isdir(os.path.join(goc, "phong", k))]
    try:
        them = sorted(x for x in os.listdir(os.path.join(goc, "phong"))
                      if x not in ten and not x.startswith(("_", ".")) and os.path.isfile(os.path.join(goc, "phong", x, "so.md")))
    except OSError:
        them = []
    return out + [(k, k, f"phong/{k}/so.md") for k in them]

NS_XLSX = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

NGAY_SO_CU = 14      # số đo cũ hơn ⇒ cờ "Điều phối đo lại" (D4: chỉ mục số dư/credit/số khách, xem doc_so_song)
NGAY_VIEC_TON = 14   # việc mở tồn lâu hơn ⇒ nhãn (8b.4 nới 03/11: chỉ việc TỚI Điều phối mới dán nhãn)
NGAY_DAU_RA = 21     # cửa sổ quét đầu ra chưa nghiệm thu (D4: bỏ mốc "sau nhật ký mới nhất" — góc khuất 3 của D3)
NHAN_TON = "AI Agent điều phối xem lại: làm / giao / bỏ"
NHAN_TON_HTML = "AI Agent điều phối xem lại: làm / giao / bỏ"
TRAN_LA_BAN = 8      # số dòng tối đa của mục 🧭 mỗi phòng (luật 8b.1)
# thư mục không phải đầu ra: tên bắt đầu "_" hoặc "." (rác, lưu, to_delete…) + các tên dưới
# D4: bỏ luôn nhánh media/dữ liệu thô khỏi đường quét (đo 03/11: nguon-ngoai 5.616 file,
# video/cong-cu 843 file với 221 png, pheu/tu-khoa 1.077 json — chúng là nguyên nhân quét chậm)
BO_THU_MUC = {"__pycache__", "node_modules", "du-lieu", "input", "fablecut", "fablecut-data"}
DUOI_DU_LIEU = {".json", ".mp4", ".png", ".jpg", ".jpeg", ".webp", ".webm", ".svg",
                ".woff", ".woff2", ".wav", ".mp3", ".pyc", ".zip", ".csv", ".xlsx"}
# D4: đầu ra Web nộp ngoài thư mục phòng (góc khuất 5 của D3) — chỉ xét báo cáo
DAU_RA_NGOAI = {"web": ["xem-thu/demos/_xuong", "xuong-web/rieng"]}
RE_BAO_CAO = re.compile(r"(?i)^(?:BAO-CAO|NGHIEM-THU)[^/\\]*\.md$")
RE_HO_SO = re.compile(r"^\d{4}-\d{2}-")  # hồ sơ khách: phong/khach-hang/<nam-thang>-<loai>-<ten-shop>/
GIO_THEO_BUOI = (("sáng", 5), ("trưa", 11), ("chiều", 13), ("tối", 18), ("đêm", 20), ("khuya", 22))

# ⛔ thông tin cá nhân khách: che ở lối ra, bất kể nguồn nào (sổ, báo cáo, csv) lỡ chứa
RE_SDT = re.compile(r"(?<![\w.,/-])(?:\+?84[ .-]?|0)[35789](?:[ .-]?\d){8}(?![\w-])")
RE_CCCD = re.compile(r"(?<![\w.,/-])0\d{11}(?![\w-])")
RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
EMAIL_NOI_BO = ("{{EMAIL}}", "{{EMAIL}}")  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua


RE_TEN_HO_SO = [None]  # nạp ở thu_thap(): tên quán suy từ tên thư mục hồ sơ, không mở file nào


def bo_dau(s):
    """Bỏ dấu, chữ thường, GIỮ NGUYÊN độ dài để map vị trí về chuỗi gốc."""
    ra = []
    for ch in s:
        c = "d" if ch in "đĐ" else unicodedata.normalize("NFD", ch)[0]
        ra.append(c.lower() if len(c.lower()) == 1 else c)
    return "".join(ra)


def nap_ten_ho_so(goc):
    """`2026-10-quan-an-{{MA_KHACH}}` ⇒ các cụm đuôi ≥ 3 từ. Dưới 3 từ dễ khớp nhầm địa danh ('an khe')."""
    cum = set()
    try:
        ten_dir = os.listdir(os.path.join(goc, "phong", "khach-hang"))
    except OSError:
        ten_dir = []
    for d in ten_dir:
        if RE_HO_SO.match(d):
            tu = d.split("-")[2:]
            for i in range(len(tu) - 2):
                cum.add(tuple(tu[i:]))
    if not cum:
        RE_TEN_HO_SO[0] = None
        return
    mau = "|".join(r"[\s_-]+".join(re.escape(bo_dau(t)) for t in c)
                   for c in sorted(cum, key=len, reverse=True))
    RE_TEN_HO_SO[0] = re.compile(rf"(?<![\w])(?:{mau})(?![\w])")


def che_ca_nhan(s):
    if RE_TEN_HO_SO[0]:
        khop = list(RE_TEN_HO_SO[0].finditer(bo_dau(s)))
        for m in reversed(khop):
            s = s[:m.start()] + "[tên quán đã che]" + s[m.end():]
    s = RE_SDT.sub("[đã che SĐT]", s)
    s = RE_CCCD.sub("[đã che số giấy tờ]", s)
    return RE_EMAIL.sub(lambda m: m.group(0) if m.group(0).lower() in EMAIL_NOI_BO
                        else "[đã che email]", s)


def cat_ngan(s, n=None):
    """n=None: giữ nguyên độ dài, chỉ gom khoảng trắng."""
    s = re.sub(r"\s+", " ", (s or "")).strip()
    if n is None:
        return s
    if n <= 0:
        return ""
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def doc_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def ten_that(goc):
    """BH16 (4d): bảng ĐP đọc không được mang chữ khuôn trần — {{CHU}}/{{THUONG_HIEU}} (thẻ máy trong sổ) in thành giá trị
    ô `chu`/`thuong_hieu` của HO-SO-DOANH-NGHIEP.md; ô còn khuôn/trống ⇒ "chủ"/"doanh nghiệp"."""
    ra = {_PH_CHU: "chủ", _PH_THUONG_HIEU: "doanh nghiệp"}
    try:
        hs = doc_text(os.path.join(goc, "HO-SO-DOANH-NGHIEP.md"))
    except OSError:
        return ra
    for ph, khoa in ((_PH_CHU, "chu"), (_PH_THUONG_HIEU, "thuong_hieu")):
        m = re.search(rf"^- {khoa}:[ 	]*(.+?)[ 	]*$", hs, re.M)
        v = m.group(1).strip() if m else ""
        if v and "{{" not in v and v.lower() not in ("chưa có", "không"):
            ra[ph] = v
    return ra


def trang_thai_ho_so(goc):
    """BH17 (BH16 v5: Điều phối đề xuất /khoi-tao dù hồ sơ đã đủ — nó lấy sổ trống làm cớ). Một dòng sự thật cho Điều phối:
    hồ sơ đủ ô (chung + riêng phòng đang bật) chưa, và cách điền nếu chưa. Đọc bằng CHUNG hàm của kiem_phieu.py."""
    p = os.path.join(goc, "HO-SO-DOANH-NGHIEP.md")
    if not os.path.isfile(p):
        return "⚠️ không có HO-SO-DOANH-NGHIEP.md ở gốc"
    co_kt = os.path.isfile(os.path.join(goc, "phong", "khoi-tao", "cong-cu", "khoi_tao.py"))
    co_nd = os.path.isfile(os.path.join(goc, "cong-cu", "nap_du_lieu.py"))
    cach = ("chạy `/khoi-tao`" if co_kt else "chạy `/nap-du-lieu` (hoặc điền tay theo dòng ↳)" if co_nd
            else "điền tay `HO-SO-DOANH-NGHIEP.md` theo dòng ↳")
    try:
        sys.path.insert(0, os.path.join(goc, "dieu-phoi", "giao-viec"))
        import kiem_phieu as KP
        o, phan = KP.doc_ho_so(p), KP.phan_ho_so(p)
        tat = set(KP.ds_o(o.get("phong_tat")))
        can = {k: v for k, v in o.items() if phan.get(k) is None or phan.get(k) not in tat}
        thieu = KP.o_chua_dien(can)
    except Exception as e:  # noqa: BLE001
        return f"⚠️ không đọc được ({e})"
    if thieu:
        return f"còn {len(thieu)} ô chưa điền ({', '.join(k for k, _ in thieu[:6])}{'…' if len(thieu) > 6 else ''}) ⇒ {cach} trước mọi việc khác"
    if "cau_bat_buoc" not in o:   # Vòng 2: hồ sơ bản cũ — máy chấm chưa đồng bộ theo ngành
        return ("ĐỦ ô nhưng hồ sơ bản cũ thiếu ô `cau_bat_buoc` ⇒ chạy bước đồng bộ máy chấm "
                "`py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py <mã ngành> --ghi` (chữ cấm chung có điều kiện đang không được kiểm)")
    if not co_kt:
        return "ĐỦ ô (chung + riêng phòng đang bật)"
    return ("ĐỦ ô (chung + riêng phòng đang bật) ⇒ ⛔ đề xuất `/khoi-tao` lại (sổ trống, số sống trống là bình thường với khung mới dùng); "
            "chỉ chạy lại khi chủ đổi ngành / đổi cách bán")


def dien_ten(s, ten, html=False):
    for ph, v in ten.items():
        s = s.replace(ph, esc(v) if html else v)
    return s


def ghi_nguyen_tu(path, noi_dung, ma="utf-8"):
    tmp = path + ".tmp"
    # ghi: chỉ hai tên tệp cố định của bảng điều khiển trong gốc khung (--goc phải là một gốc khung — la_goc ở main)
    with open(tmp, "w", encoding=ma, newline="\n") as f:
        f.write(noi_dung)
    os.replace(tmp, path)  # ghi: như trên


# ---------- đọc xlsx bằng zipfile + xml (thư viện chuẩn) ----------

def doc_xlsx(path):
    """Trả về {ten_sheet: [[ô,...],...]}; ô là chuỗi. Bỏ dòng toàn trống."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        t = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in t.iter(NS_XLSX + "si"):
            shared.append("".join(x.text or "" for x in si.iter(NS_XLSX + "t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid = {r.get("Id"): r.get("Target") for r in rels}
    out = {}
    for s in wb.iter(NS_XLSX + "sheet"):
        ten = s.get("name")
        target = rid[s.get(NS_REL + "id")].lstrip("/")
        if not target.startswith("xl/"):
            target = "xl/" + target
        sh = ET.fromstring(z.read(target))
        rows = []
        for row in sh.iter(NS_XLSX + "row"):
            vals = []
            for c in row.iter(NS_XLSX + "c"):
                t = c.get("t")
                if t == "inlineStr":
                    isn = c.find(NS_XLSX + "is")
                    vals.append("".join(x.text or "" for x in isn.iter(NS_XLSX + "t")) if isn is not None else "")
                    continue
                v = c.find(NS_XLSX + "v")
                if v is None:
                    vals.append("")
                elif t == "s":
                    vals.append(shared[int(v.text)])
                else:
                    vals.append(v.text or "")
            rows.append(vals)
        out[ten] = [r for r in rows if any((x or "").strip() for x in r)]
    return out


# ---------- nguồn: dòng việc mở (khuôn chung sau D1) ----------

RE_VIEC = re.compile(r"^- \[ \] (🔴|🟡|⚪) (\d{4}-\d{2}-\d{2}) · (?:TỪ .+? → )?TỚI (.+?) · (.*)$")


def tach_dong_viec(dong):
    m = RE_VIEC.match(dong.strip())
    if not m:
        return None
    muc, ngay, toi, viec = m.groups()
    nguon = ""
    if "· (nguồn:" in viec:
        viec, nguon = viec.rsplit("· (nguồn:", 1)
        nguon = nguon.rstrip(") ").strip()
    try:
        d = date(*[int(x) for x in ngay.split("-")])
        ton = (HOM_NAY.date() - d).days
    except ValueError:
        ton = None
    return {"muc": muc, "ngay": ngay, "toi": toi.replace("*", "").strip(),
            "viec": viec.strip(), "nguon": nguon, "ton": ton}


def doc_viec_mo(text):
    """Tất cả dòng '- [ ]' trong phần văn bản cho trước."""
    out = []
    for ln in text.splitlines():
        if ln.startswith("- [ ]"):
            it = tach_dong_viec(ln)
            if it:
                out.append(it)
            else:
                # dòng lệch khuôn vẫn phải đếm đúng người nhận, nhất là TỚI {{CHU}}
                m_toi = re.search(r"TỚI\s+\**([^·:*]+)", ln)
                out.append({"muc": "⚪", "ngay": "", "toi": m_toi.group(1).strip() if m_toi else "?",
                            "viec": ln[5:].strip(), "nguon": "", "ton": None})
    return out


def doc_so_chung(goc, loi):
    p = os.path.join(goc, "dieu-phoi", "so-chung.md")
    try:
        text = doc_text(p)
        # chỉ đọc trong mục 📌 VIỆC CÒN MỞ (đầu file có dòng MẪU trong khối code)
        viec = doc_viec_mo(doc_muc(text, "📌 VIỆC CÒN MỞ"))
        return {"viec": viec, "nk_dieu_phoi": doc_nhat_ky_dieu_phoi(text)}
    except Exception as e:
        loi.append(f"so-chung.md: {e}")
        return None


def doc_nhat_ky_dieu_phoi(text):
    """D4 (mục 7): mục `## NHẬT KÝ ĐIỀU PHỐI` cuối so-chung.md — dòng 8b + dòng thụt bên dưới
    (luật 8b.2 nới 03/11). Dùng làm mốc nghiệm thu cho đầu ra '🔧 Công cụ chung'."""
    muc = doc_muc(text, "NHẬT KÝ ĐIỀU PHỐI")
    if not muc.strip():
        return None  # chưa có mục ⇒ None (KHÔNG ĐO ĐƯỢC), khác rỗng
    out = []
    for ln in muc.splitlines():
        m = RE_1DONG.match(ln.strip())
        if m:
            out.append(tach_dong_nhat_ky(m.group(1), m.group(2)))
    return out


def doc_muc(text, ten_bat_dau):
    """Cắt từ dòng '## <ten_bat_dau>...' tới dòng '## ' kế tiếp."""
    m = re.search(rf"^## {re.escape(ten_bat_dau)}[^\n]*\n(.*?)(?=^## |\Z)",
                  text, re.M | re.S)
    return m.group(1) if m else ""


RE_KHOI = re.compile(r"^## \[(\d{4}-\d{2}-\d{2})([^\]]*)\] (.+)$", re.M)
RE_1DONG = re.compile(r"^- (\d{4}-\d{2}-\d{2}) · (.+)$")
RE_NK = re.compile(r"^## NHẬT KÝ[^\n]*\n(.*)\Z", re.M | re.S)


def gio_trong_nhan(nhan):
    """'12:30' → (12, 30) · 'khuya' → đầu buổi · không có gì → (0, 0).
    Lấy mốc SỚM nhất có thể: thà liệt kê thừa một đầu ra còn hơn nuốt mất."""
    m = re.search(r"(\d{1,2}):(\d{2})", nhan or "")
    if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
        return int(m.group(1)), int(m.group(2))
    thap = (nhan or "").lower()
    for buoi, gio in GIO_THEO_BUOI:
        if buoi in thap:
            return gio, 0
    return 0, 0


def moc_thoi_gian(ngay, nhan=""):
    try:
        y, mo, dd = [int(x) for x in ngay.split("-")]
        h, mi = gio_trong_nhan(nhan)
        return datetime(y, mo, dd, h, mi, tzinfo=GIO_VN)
    except ValueError:
        return None


def tach_dong_nhat_ky(ngay, than):
    """`việc · ai · kết quả · → đầu ra` (mục 8b). Thiếu trường vẫn giữ nguyên chữ, không vứt dòng."""
    dau_ra = ""
    if "→" in than:
        than, dau_ra = than.rsplit("→", 1)
        dau_ra = dau_ra.strip()
    than = than.strip().rstrip("·").strip()
    return {"ngay": ngay, "nhan": "", "moc": moc_thoi_gian(ngay), "kieu": "dong",
            "tieu_de": than, "khong_dat": "", "viec_de_ra": "", "dau_ra": dau_ra}


def doc_nhat_ky(text):
    """Gộp hai kiểu: khối cũ `## [YYYY-MM-DD …]` ở bất cứ đâu trong sổ, và dòng mới mục 8b
    CHỈ trong `## NHẬT KÝ` (mục 🎓 ÁN LỆ cũng dùng đúng dạng `- YYYY-MM-DD · …`, đọc nhầm là
    sai mốc nghiệm thu)."""
    text = re.sub(r"^```.*?^```[^\n]*$", "", text, flags=re.M | re.S)  # bỏ dòng MẪU trong khối code
    marks = list(RE_KHOI.finditer(text))
    out = []
    for i, m in enumerate(marks):
        than = text[m.end():marks[i + 1].start() if i + 1 < len(marks) else len(text)]
        kd = re.search(r"^- Không đạt:(.*)$", than, re.M)
        vdr = re.search(r"^- Việc đẻ ra:(.*)$", than, re.M)
        out.append({"ngay": m.group(1), "nhan": m.group(2).strip(" ,"),
                    "moc": moc_thoi_gian(m.group(1), m.group(2)), "kieu": "khoi",
                    "tieu_de": m.group(3).strip(), "dau_ra": "",
                    "khong_dat": (kd.group(1).strip() if kd else ""),
                    "viec_de_ra": (vdr.group(1).strip() if vdr else "")})
    m_nk = RE_NK.search(text)
    if m_nk:
        for ln in m_nk.group(1).splitlines():
            m = RE_1DONG.match(ln.strip())
            if m:
                out.append(tach_dong_nhat_ky(m.group(1), m.group(2)))
    # cùng ngày: dòng mới không có giờ, xếp trước khối cũ của ngày đó (quy ước: mới nhất lên đầu)
    out.sort(key=lambda k: (k["ngay"], k["kieu"] == "dong",
                            k["moc"].timestamp() if k["moc"] else 0), reverse=True)
    return out


def doc_la_ban(text):
    """Mục 🧭 PHÒNG ĐANG LÀM GÌ: None nếu sổ không có; trả (MỌI dòng, số dòng vượt luật 8 dòng).
    D4b: 🧭 không bao giờ cắt, kể cả khi dài hơn luật 8b.1 — chỉ gắn cờ để Điều phối viết gọn."""
    if "## 🧭" not in text:
        return None, 0
    dong = [ln.strip() for ln in doc_muc(text, "🧭").splitlines() if ln.strip()]
    return dong, max(0, len(dong) - TRAN_LA_BAN)


def doc_so_phong(goc, so_rel, loi):
    p = os.path.join(goc, so_rel.replace("/", os.sep))
    try:
        text = doc_text(p)
    except Exception as e:
        loi.append(f"{so_rel}: {e}")
        return None
    viec_mo_raw = doc_muc(text, "📌 VIỆC CÒN MỞ")
    if not viec_mo_raw.strip() and "## 📌" not in text:
        loi.append(f"{so_rel}: không thấy mục 📌 VIỆC CÒN MỞ — sổ lệch khuôn?")
        viec_mo = None
    else:
        viec_mo = doc_viec_mo(viec_mo_raw)
    la_ban, la_ban_bo = doc_la_ban(text)
    if la_ban is None:
        loi.append(f"{so_rel}: không thấy mục 🧭 PHÒNG ĐANG LÀM GÌ — sổ lệch khuôn?")
    return {"viec_mo": viec_mo, "nhat_ky": doc_nhat_ky(text), "duong_dan": p,
            "la_ban": la_ban, "la_ban_bo": la_ban_bo}


# ---------- nguồn: sổ kênh YouTube (D5) — khuôn riêng, không phải so.md ----------

SO_KENH_YT = "phong/youtube/03-SO-QUYET-DINH.md"
DONG_SO_KENH = f"Sổ kênh riêng (tuỳ chọn): `{SO_KENH_YT}` · luật `phong/youtube/AGENTS.md`"

# ---------- NP1 (11/11/2026): hồ sơ nạp phòng NAP-PHONG.md — một dòng mỗi phòng (1.2b: YouTube là phòng riêng) ----------
# phòng → [(nhãn, hồ sơ, sổ để so độ tươi)]. Sổ sửa SAU giờ "Cập nhật" của hồ sơ ⇒ cờ ⚠️.
HO_SO_NAP = {
    "web": [("", "phong/web/NAP-PHONG.md", "phong/web/so.md")],
    "seo-geo": [("", "phong/seo-geo/NAP-PHONG.md", "phong/seo-geo/so.md")],
    "video": [("", "phong/video/NAP-PHONG.md", "phong/video/so.md")],
    "youtube": [("", "phong/youtube/NAP-PHONG.md", "phong/youtube/so.md")],
    "noi-dung-social": [("", "phong/noi-dung-social/NAP-PHONG.md", "phong/noi-dung-social/so.md")],
    "pheu": [("", "phong/pheu/NAP-PHONG.md", "phong/pheu/so.md")],
    "khach-hang": [("", "phong/khach-hang/NAP-PHONG.md", "phong/khach-hang/so.md")],
}
RE_CAP_NHAT_NAP = re.compile(r"^>\s*Cập nhật:\s*(\d{4}-\d{2}-\d{2})(?:[ T](\d{1,2}):(\d{2}))?", re.M)


def doc_ho_so_nap(goc, key):
    """Dòng 'Hồ sơ nạp: <đường dẫn> · cập nhật <ngày> · ⚠️ cũ hơn sổ <n> ngày' cho một phòng. Không bao giờ ném lỗi."""
    ra = []
    for nhan, rel, so_rel in HO_SO_NAP.get(key, [("", f"phong/{key}/NAP-PHONG.md", f"phong/{key}/so.md")]):
        p = os.path.join(goc, rel.replace("/", os.sep))
        if not os.path.isfile(p):
            ra.append(f"Hồ sơ nạp{nhan}: chưa có `{rel}`")
            continue
        try:
            with open(p, "r", encoding="utf-8", errors="replace") as f:
                dau = f.read(1500)
        except OSError as e:
            ra.append(f"Hồ sơ nạp{nhan}: `{rel}` · KHÔNG ĐỌC ĐƯỢC ({e.__class__.__name__})")
            continue
        m = RE_CAP_NHAT_NAP.search(dau)
        if not m:
            ra.append(f"Hồ sơ nạp{nhan}: `{rel}` · ⚠️ thiếu dòng '> Cập nhật:'")
            continue
        h, mi = (int(m.group(2)), int(m.group(3))) if m.group(2) else (23, 59)
        try:
            cap = datetime.strptime(m.group(1), "%Y-%m-%d").replace(hour=h, minute=mi, tzinfo=GIO_VN)
        except ValueError:
            ra.append(f"Hồ sơ nạp{nhan}: `{rel}` · ⚠️ ngày cập nhật sai khuôn '{m.group(1)}'")
            continue
        dong = f"Hồ sơ nạp{nhan}: `{rel}` · cập nhật {m.group(1)}"
        try:
            sua = datetime.fromtimestamp(os.path.getmtime(os.path.join(goc, so_rel.replace("/", os.sep))), GIO_VN)
            # BH8: sổ còn trùng byte bản đóng gói (co-san.tsv) => ngày sửa là ngày giải nén, không phải "sổ mới hơn hồ sơ"
            if sua > cap + timedelta(seconds=59) and not la_co_san(so_rel, os.path.join(goc, so_rel.replace("/", os.sep))):
                dong += f" · ⚠️ cũ hơn sổ {(sua.date() - cap.date()).days} ngày (sổ sửa {sua:%d/%m %H:%M})"
        except OSError:
            dong += " · sổ: KHÔNG ĐO ĐƯỢC"
        ra.append(dong)
    return ra
# khoá · chữ in ra · mẫu dò tiêu đề cột (đã bỏ dấu, chữ thường). Đọc theo TÊN cột, không theo vị trí:
# tác vụ hẹn giờ có thêm/đổi chỗ cột thì vẫn đúng ô.
COT_KENH = (("video", "Video", r"^video"), ("ma", "Mã", r"^ma\b"),
            ("cong_khai", "Công khai", r"cong khai"), ("do_28", "Đo ngày 28", r"\b28\b"))
TRAN_O_KENH = 60  # ký tự mỗi ô bảng: một ô lỡ dài không được ăn trần 32 KB


def cau_dau(s):
    """Câu đầu tiên. Dấu chấm trong `code`, trong ngoặc, trong số/đường dẫn (không có dấu cách sau) không phải hết câu."""
    s = re.sub(r"\s+", " ", s or "").strip()

    def tim(xet_ngoac):
        sau, code = 0, False
        for i, ch in enumerate(s):
            if ch == "`":
                code = not code
            elif code:
                continue
            elif ch in "([":
                sau += 1
            elif ch in ")]":
                sau = max(0, sau - 1)
            elif ch in ".!?…" and (sau == 0 or not xet_ngoac):
                j = i + 1
                while j < len(s) and s[j] in "*\"”'":
                    j += 1
                if j < len(s) and s[j] == " " and not re.search(r"(?:\bv\.v|\bTP|\bTp|\btp|\bvd|\bVD)$", s[:i]):
                    return j
        return None if sau == 0 else -1  # -1: hết chuỗi mà ngoặc còn mở ⇒ ngoặc lệch, tìm lại bỏ qua ngoặc

    vt = tim(True)
    if vt == -1:
        vt = tim(False)
    return s if vt in (None, -1) else s[:vt].strip()


def cat_giu_dau(s, n):
    """cat_ngan nhưng đóng lại `code` và **đậm** nếu nhát cắt rơi giữa chúng (lộ dấu sao ở .md, hỏng cả dòng ở .html)."""
    ra = cat_ngan(s, n)
    if not ra.endswith("…") or ra == cat_ngan(s):
        return ra
    t = ra[:-1].rstrip("*").rstrip()
    if t.count("`") % 2:
        vt = t.rfind("`")
        # mảnh `code` quá ngắn thì vô nghĩa (nửa tên file, hoặc `` rỗng): bỏ hẳn; đủ dài thì đóng lại
        t = t[:vt].rstrip(" *") if len(t) - vt - 1 < 8 else t + "`"
    if t.count("**") % 2:
        t += "**"
    return t + "…"


def tach_o_bang(ln, theo_code=True):
    """Tách một dòng bảng markdown. `\\|` luôn là chữ; `|` trong `code` là chữ (theo_code=True)."""
    s = ln.strip()
    s = s[1:] if s.startswith("|") else s
    o, cur, code, i, het_bang_ke = [], "", False, 0, False
    while i < len(s):
        ch = s[i]
        het_bang_ke = False
        if ch == "\\" and s[i + 1:i + 2] == "|":
            cur += "|"
            i += 2
            continue
        if ch == "`" and theo_code:
            code = not code
        if ch == "|" and not code:
            o.append(cur.strip())
            cur, het_bang_ke = "", True
        else:
            cur += ch
        i += 1
    if not het_bang_ke:
        o.append(cur.strip())
    return o


def doc_bang_video(muc, canh_bao):
    """Bảng video đầu tiên trong mục A có đủ 4 cột. Trả [{khoá: ô}]; hàng lệch số cột thì bỏ và báo, không đoán ô."""
    khoi, hien = [], []
    for ln in muc.splitlines() + [""]:
        if ln.strip().startswith("|"):
            hien.append(ln)
        elif hien:
            khoi.append(hien)
            hien = []
    thieu_it_nhat = None
    for b in khoi:
        tieu_de = [bo_dau(c).replace("*", "").strip() for c in tach_o_bang(b[0])]
        vt = {}
        for khoa, _, mau in COT_KENH:
            for i, c in enumerate(tieu_de):
                if re.search(mau, c):
                    vt[khoa] = i
                    break
        thieu = [chu for khoa, chu, _ in COT_KENH if khoa not in vt]
        if thieu:
            thieu_it_nhat = thieu if thieu_it_nhat is None or len(thieu) < len(thieu_it_nhat) else thieu_it_nhat
            continue
        hang, lech = [], 0
        for ln in b[1:]:
            if re.match(r"^[\s|:-]+$", ln):
                continue
            o = tach_o_bang(ln)
            if len(o) != len(tieu_de):
                o = tach_o_bang(ln, theo_code=False)  # dấu ` lẻ làm nuốt mất dấu | ⇒ thử đọc thường
            if len(o) != len(tieu_de):
                lech += 1
                continue
            hang.append({k: o[i] for k, i in vt.items()})
        if lech:
            canh_bao.append(f"{lech} hàng bảng video lệch số cột, đã bỏ (dấu | chưa viết thành \\|?)")
        if not hang:
            canh_bao.append("bảng video không có hàng nào")
        return hang
    canh_bao.append("mục A không có bảng video" if thieu_it_nhat is None
                    else "bảng video mục A thiếu cột " + ", ".join(thieu_it_nhat))
    return []


def doc_gach_dau_dong(muc):
    """Gạch cấp 1 của một mục, mỗi gạch rút còn một câu. Gạch chỉ có nhãn mà có gạch con (`Việc hẹn:`) thì nhãn + câu đầu
    các con nối bằng `;`. Trả (các dòng, các nhãn trơ — gạch kết bằng `:` không có con, vd tiêu đề bảng)."""
    gach = []
    for ln in muc.splitlines():
        m = re.match(r"^(\s*)[-*] (.+)$", ln)
        if m and not m.group(1):
            gach.append([m.group(2), []])
        elif m and gach:
            gach[-1][1].append(m.group(2))
        elif ln.strip() and not ln.strip().startswith("|") and gach:
            if gach[-1][1]:  # dòng nối tiếp của gạch trước
                gach[-1][1][-1] += " " + ln.strip()
            else:
                gach[-1][0] += " " + ln.strip()
    dong, nhan = [], []
    for than, con in gach:
        chi_nhan = than.replace("*", "").strip().endswith(":")
        if chi_nhan and not con:
            nhan.append(than.strip())
        elif con:
            dau = cau_dau(than)
            noi = "; ".join(cau_dau(x).rstrip(".;") for x in con)
            dong.append(f"{dau} {noi}" if dau.replace("*", "").endswith(":") else f"{dau.rstrip('.')}: {noi}")
        else:
            dong.append(cau_dau(than))
    return dong, nhan


def muc_kenh(text, chu):
    """`## A. …` tới `## ` kế tiếp; None nếu không có. Chữ cái phải có dấu ngăn: `## A/B thử` không phải mục A."""
    m = re.search(rf"^##[ \t]+{chu}[ \t]*[.:)—–-][^\n]*\n(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def doc_kenh_yt(goc, loi):
    """Sổ kênh thiếu hoặc đổi khuôn ⇒ `canh_bao` (một dòng trên bảng), phần đọc được vẫn in. ⛔ Không bao giờ ném lỗi ra ngoài."""
    kq = {"bang": [], "chu_bang": "", "dang_chay": [], "tay_nguoi": [], "canh_bao": []}
    cb = kq["canh_bao"]
    try:
        text = doc_text(os.path.join(goc, SO_KENH_YT.replace("/", os.sep)))
        muc_a, muc_e = muc_kenh(text, "A"), muc_kenh(text, "E")
        if muc_a is None:
            cb.append("không thấy mục `## A.` (đang chạy)")
        else:
            kq["bang"] = doc_bang_video(muc_a, cb)
            kq["dang_chay"], nhan = doc_gach_dau_dong(muc_a)
            kq["chu_bang"] = nhan[0] if nhan else ""
            if not kq["dang_chay"]:
                cb.append("mục A không có gạch đầu dòng nào")
        if muc_e is None:
            cb.append("không thấy mục `## E.` (tay người)")
        else:
            kq["tay_nguoi"], _ = doc_gach_dau_dong(muc_e)
    except FileNotFoundError:
        cb.append("không có file sổ kênh")
    except Exception as e:  # file đang bị ghi, sai mã hoá… bảng vẫn phải ra
        cb.append(f"đọc lỗi: {e}")
    for x in cb:
        loi.append(f"sổ kênh YouTube: {x}")
    return kq


# ---------- nguồn: số sống ----------

COT_SO_SONG = ("muc", "gia_tri", "don_vi", "ngay_do", "nguon", "ghi_chu")


RE_NGAY_GACH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def thu_tu_ngay_gach(cac_o):
    """Excel lưu CSV theo locale máy: `11/03/2026` là tháng trước hay ngày trước phải suy từ cả file.
    Trả 'md', 'dm' hoặc None (không có ô nào chứng minh được ⇒ không đoán)."""
    md = dm = False
    for o in cac_o:
        m = RE_NGAY_GACH.match(o)
        if m:
            md = md or int(m.group(2)) > 12
            dm = dm or int(m.group(1)) > 12
    return "md" if md and not dm else ("dm" if dm and not md else None)


def doc_ngay_so_song(o, thu_tu):
    """Trả date hoặc None. Nhận `YYYY-MM-DD` và `M/D/YYYY` | `D/M/YYYY` theo thứ tự đã suy."""
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})$", o)
    m2 = RE_NGAY_GACH.match(o)
    try:
        if m:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if m2 and thu_tu == "md":
            return date(int(m2.group(3)), int(m2.group(1)), int(m2.group(2)))
        if m2 and thu_tu == "dm":
            return date(int(m2.group(3)), int(m2.group(2)), int(m2.group(1)))
    except ValueError:
        pass
    return None


def doc_so_song(goc, loi):
    """dieu-phoi/SO-SONG.csv — in đủ mọi dòng, kèm tuổi số đo. Thiếu file ⇒ None (KHÔNG ĐO ĐƯỢC).
    Đọc theo VỊ TRÍ cột: ghi chú có dấu phẩy không bọc ngoặc kép, hoặc Excel thêm cột trống vào tiêu đề,
    thì phần dư ghép lại vào ghi_chu, không mất chữ.
    D4 (mục 6): {{CHU}} sửa bằng Excel — đọc utf-8-sig (BOM), ngày M/D/YYYY · D/M/YYYY · ISO đều nhận,
    bỏ cột rỗng thừa; cờ đo lại CHỈ khi có chữ CHƯA ĐO hoặc mục là số dư/credit/số khách mà > 14 ngày
    (giá gói cố định không cờ — góc khuất 7 của D3). File đang mở trong Excel (bị khoá) ⇒ báo, không sập."""
    p = os.path.join(goc, "dieu-phoi", "SO-SONG.csv")
    try:
        with open(p, "r", encoding="utf-8-sig", newline="") as f:
            hang = list(csv.reader(f))
    except PermissionError:
        loi.append("SO-SONG.csv: đang mở trong Excel (file bị khoá) — đóng Excel rồi chạy lại")
        return None
    except Exception as e:
        loi.append(f"SO-SONG.csv: {e}")
        return None
    try:
        tieu_de = [c.strip() for c in hang[0]] if hang else []
        thieu = [c for c in COT_SO_SONG if c not in tieu_de]
        if thieu:
            raise ValueError("thiếu cột " + ", ".join(thieu))
        vt = {c: tieu_de.index(c) for c in COT_SO_SONG}
        if vt["ghi_chu"] != max(vt.values()):
            raise ValueError("cột ghi_chu không nằm cuối")
    except Exception as e:
        loi.append(f"SO-SONG.csv: {e}")
        return None
    dong = [r for r in hang[1:] if any(o.strip() for o in r)]

    def o(r, cot):
        return r[vt[cot]].strip() if vt[cot] < len(r) else ""

    thu_tu = thu_tu_ngay_gach([o(r, "ngay_do") for r in dong] + [o(r, "gia_tri") for r in dong])
    out = []
    for r in dong:
        ghi_chu = ",".join(x for x in r[vt["ghi_chu"]:]).strip(" ,")  # phần dư sau cột cuối nhập vào ghi chú
        ngay_goc, gia_tri = o(r, "ngay_do"), o(r, "gia_tri")
        ngay = doc_ngay_so_song(ngay_goc, thu_tu)
        gia_ngay = doc_ngay_so_song(gia_tri, thu_tu) if RE_NGAY_GACH.match(gia_tri) else None
        tuoi = (HOM_NAY.date() - ngay).days if ngay else None
        muc_dong = o(r, "muc")
        # cờ đo lại: CHƯA ĐO (giá trị hoặc ghi chú) — hoặc số dư/credit/số khách cũ > NGAY_SO_CU.
        # Giá gói cố định (20 USD/tháng, giá tên miền/năm) không cờ: không tự trôi.
        la_so_troi = re.search(r"(?i)số dư|credit|hạn mức|khách", muc_dong) is not None
        ly_do = []
        if "CHƯA ĐO" in gia_tri.upper():
            ly_do.append("giá trị CHƯA ĐO")
        elif "CHƯA ĐO" in ghi_chu.upper():
            ly_do.append("ghi chú có phần CHƯA ĐO")
        if tuoi is None:
            ly_do.append("ngày đo không đọc được")  # số không rõ ngày đo: không tin được, cờ mọi dòng
        elif tuoi < 0:
            ly_do.append("ngày đo ở tương lai")
        elif la_so_troi and tuoi > NGAY_SO_CU:
            ly_do.append(f"số trôi, đo đã {tuoi} ngày")
        out.append({"muc": muc_dong, "gia_tri": gia_ngay.isoformat() if gia_ngay else gia_tri,
                    "don_vi": o(r, "don_vi"), "ngay_do": ngay.isoformat() if ngay else ngay_goc,
                    "tuoi": tuoi, "nguon": o(r, "nguon"), "ghi_chu": ghi_chu,
                    "ly_do": [x for x in ly_do if x]})
    if not out:
        loi.append("SO-SONG.csv: file không có dòng số nào")
        return None
    return out


# ---------- nguồn: đầu ra chưa nghiệm thu (ngày sửa file, không tin lời khai) ----------

def chuan_duong_dan(s):
    """Về dạng tương đối gốc, dấu '/', để so với đường dẫn trong dòng nhật ký."""
    s = s.strip().strip("`'\"").replace("\\", "/")
    s = re.sub(r"^.*?{{GOC}}/", "", s, flags=re.I)  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
    return s.lstrip("./").rstrip("/")


def dong_dau_file(p, n=130):
    """Dòng có chữ đầu tiên của file .md, bỏ dấu tiêu đề."""
    try:
        with open(p, "r", encoding="utf-8", errors="replace") as f:
            for ln in f:
                t = ln.lstrip("﻿").strip().lstrip("#>").strip()
                if t and t != "---":
                    return cat_ngan(t, n)
    except OSError:
        pass
    return "(không đọc được)"


def thu_muc_bo(ten):
    return ten.startswith(("_", ".")) or ten in BO_THU_MUC


class HanGio:
    """Ngân sách giờ dùng chung cho cả lưới quét. giay=None: không giới hạn."""

    def __init__(self, giay):
        self.giay = giay
        self.han = None if giay is None else time.monotonic() + giay
        self.da_het = False

    def het(self):
        if self.han is not None and time.monotonic() >= self.han:
            self.da_het = True
        return self.da_het


def ngan_sach_quet(quet_day_du=False, ep_giay=None, ten_os=None):
    """Số giây cho lưới quét. None = quét hết (Windows, hoặc ép --quet-day-du)."""
    if quet_day_du:
        return None
    if ep_giay is not None:
        return ep_giay
    return None if (ten_os or os.name) == "nt" else NGAN_SACH_QUET_LINUX


# 1.2b: file CÓ SẴN của khung (co-san.tsv: đường dẫn, cỡ, sha256 — lập bằng lap_co_san.py khi đóng gói).
# File còn trùng byte với danh sách ⇒ không phải đầu ra mới, dù ngày sửa mới (giải nén/chép làm đổi ngày).
CO_SAN = {}
CO_PHONG = set()   # BH8: phòng có thư mục thật — gói miễn phí chỉ có vài phòng, mục của phòng vắng mặt không in


def co_phong(phong):
    return phong in CO_PHONG


def bo_phan_vang(dong):
    """BH8: bỏ phần ' · ' của một dòng trỏ tới `phong/<x>/` mà phòng x không có trong khung này."""
    return " · ".join(x for x in dong.split(" · ") if all(co_phong(k) for k in re.findall(r"phong/([\w-]+)/", x)))


def tao_co_san_lan_dau(goc, loi):
    """BH8: gói tải về KHÔNG kèm co-san.tsv (tệp sinh ra). Lần chạy đầu (khung còn nguyên) lập danh sách tại máy,
    để lưới quét không coi tệp của gói là 'đầu ra chưa nghiệm thu'. Đã có tệp thì không đụng."""
    p = os.path.join(goc, "dieu-phoi", "bang-dieu-khien", "co-san.tsv")
    if os.path.isfile(p):
        return
    try:
        import contextlib
        import importlib.util
        import io
        sp = importlib.util.spec_from_file_location(
            "lap_co_san", os.path.join(os.path.dirname(os.path.abspath(__file__)), "lap_co_san.py"))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        with contextlib.redirect_stdout(io.StringIO()):
            m.main()
        nap_co_san(goc)
        loi.append(f"co-san.tsv: lập lần đầu ({len(CO_SAN)} tệp)")
    except Exception as e:  # noqa: BLE001
        loi.append(f"co-san.tsv: không lập được ({e})")


def nap_co_san(goc):
    CO_SAN.clear()
    p = os.path.join(goc, "dieu-phoi", "bang-dieu-khien", "co-san.tsv")
    try:
        with open(p, encoding="utf-8") as f:
            for ln in f:
                o = ln.rstrip("\r\n").split("\t")
                if len(o) == 3 and o[1].isdigit():
                    CO_SAN[o[0]] = (int(o[1]), o[2])
    except OSError:
        pass


def la_co_san(rel, full):
    """True nếu file trùng byte với bản đóng gói kèm khung (so cỡ trước, rồi sha256)."""
    k = CO_SAN.get(rel)
    if not k:
        return False
    try:
        if os.path.getsize(full) != k[0]:
            return False
        import hashlib
        h = hashlib.sha256()
        with open(full, "rb") as fh:
            for khoi in iter(lambda: fh.read(1 << 20), b""):
                h.update(khoi)
        return h.hexdigest() == k[1]
    except OSError:
        return False


def quet_phong(goc, thu_muc_rel, nguong, da_ke, chi_bao_cao=False, an_ho_so=False, han=None):
    """Trả (mục cần liệt kê, số hồ sơ khách có file đổi). `nguong`: chỉ tính file sửa SAU mốc này.
    D4: nhánh media/dữ liệu thô bị bỏ khỏi đường quét ngay từ os.walk (không stat từng file):
    tên trong BO_THU_MUC, thư mục toàn file DUOI_DU_LIEU, thư mục có subdir nhưng 0 file văn bản
    (xem-thu/demos/_xuong/* là thế: assets js/woff2, báo cáo nếu có sẽ nằm ở gốc _xuong).
    D4b: `han` hết giờ thì dừng đi tiếp nhưng vẫn trả phần đã thấy, không sập."""
    han = han or HanGio(None)
    goc_phong = os.path.join(goc, thu_muc_rel.replace("/", os.sep))
    if not os.path.isdir(goc_phong):
        raise FileNotFoundError(thu_muc_rel)
    moc = nguong.timestamp()
    bao_cao, tep_khac, ho_so = [], [], set()
    for dp, dn, fn in os.walk(goc_phong):
        if han.het():
            dn[:] = []
            break
        tuong_doi = os.path.relpath(dp, goc_phong).replace(os.sep, "/")
        o_goc = tuong_doi == "."
        if an_ho_so and o_goc:
            for ten in [d for d in dn if RE_HO_SO.match(d)]:
                # ⛔ hồ sơ khách: chỉ đo ngày sửa, không in tên thư mục, không mở file
                dn.remove(ten)
                for dp2, _, fn2 in os.walk(os.path.join(dp, ten)):
                    if han.het():
                        break
                    if any(os.path.getmtime(os.path.join(dp2, x)) > moc for x in fn2):
                        ho_so.add(ten)
                        break
        giu = []
        for d in dn:
            if han.het():
                break
            if thu_muc_bo(d):
                continue
            duong_con = os.path.join(dp, d)
            # D4: thư mục tên ngày (kỳ đo/đợt) đã quá cửa sổ và không động vào từ đó ⇒ bỏ cả nhánh,
            # khỏi walk hàng nghìn file json thô (đo 03/11: nguon-ngoai 5.616 file ~10 s trên ổ chậm).
            # mtime thư mục đổi khi có file thêm/xoá trực tiếp ⇒ sửa muộn vẫn không bị nuốt.
            m_ngay = re.match(r"^(\d{4})-(\d{2})-(\d{2})", d)
            if m_ngay:
                try:
                    ngay_tm = date(int(m_ngay.group(1)), int(m_ngay.group(2)), int(m_ngay.group(3)))
                    if (HOM_NAY.date() - ngay_tm).days > NGAY_DAU_RA and os.path.getmtime(duong_con) < moc:
                        continue
                except (ValueError, OSError):
                    pass
            # chỉ lấy tên file, không stat: thư mục toàn dữ liệu thô (và không có nhánh con) thì chặt luôn.
            # D4b: scandir thay listdir + isfile/isdir từng tên — bản D4 stat mọi file thêm 1–2 lần.
            try:
                with os.scandir(duong_con) as it:
                    ds_file = [(e.name, e.is_dir()) for e in it]
            except OSError:
                continue
            ten_file = [x for x, la_dir in ds_file if not la_dir]
            sub = [x for x, la_dir in ds_file if la_dir]
            if ten_file and not sub and all(os.path.splitext(x)[1].lower() in DUOI_DU_LIEU for x in ten_file):
                continue
            if not ten_file and not sub:
                continue
            co_van_ban = any(os.path.splitext(x)[1].lower() not in DUOI_DU_LIEU for x in ten_file)
            if chi_bao_cao and not sub and not any(RE_BAO_CAO.match(x) for x in ten_file):
                continue
            if chi_bao_cao and not sub and not co_van_ban:
                continue
            giu.append(d)
        dn[:] = sorted(giu)
        if o_goc:
            continue  # so.md, AGENTS.md… ở gốc phòng không phải đầu ra
        for f in fn:
            if han.het():
                break
            full = os.path.join(dp, f)
            try:
                m = os.path.getmtime(full)
            except OSError:
                continue
            if m <= moc:
                continue
            rel = f"{thu_muc_rel}/{tuong_doi}/{f}"
            if CO_SAN and la_co_san(rel, full):
                continue
            if RE_BAO_CAO.match(f):
                bao_cao.append((rel, m, full))
            elif not chi_bao_cao:
                tep_khac.append((rel, m, full))
    # thư mục đã có báo cáo mới ⇒ báo cáo đại diện, không liệt kê từng file của nó
    phu = {os.path.dirname(r[0]) for r in bao_cao}
    muc = []
    for rel, m, full in bao_cao:
        if not da_ke(rel):
            muc.append({"loai": "bao_cao", "duong_dan": rel, "m": m, "so_file": 1,
                        "dong_dau": dong_dau_file(full)})
    if not chi_bao_cao:
        nhom = {}
        for rel, m, full in tep_khac:
            if da_ke(rel) or any(rel.startswith(d + "/") for d in phu):
                continue
            cap1 = rel[len(thu_muc_rel) + 1:].split("/")[0]
            nhom.setdefault(cap1, []).append((rel, m, full))
        for ds in nhom.values():
            chung = os.path.commonpath([os.path.dirname(x[0]) for x in ds]).replace(os.sep, "/")
            moi = max(ds, key=lambda x: x[1])
            md = [x for x in ds if x[0].lower().endswith(".md")]
            # phòng khách: chỉ đường dẫn + ngày, không mở file ngoài báo cáo
            dd = ""
            if md and not an_ho_so:
                dd = dong_dau_file(max(md, key=lambda x: x[1])[2])
            muc.append({"loai": "thu_muc", "duong_dan": chung + "/", "m": moi[1],
                        "so_file": len(ds), "dong_dau": dd})
    muc.sort(key=lambda x: (-x["m"], x["duong_dan"]))
    return muc, len(ho_so)


def gom_tham_chieu(phong, nk_dieu_phoi):
    """[(đường dẫn, ngày)] của mọi dòng nhật ký có mũi tên → trỏ tới đầu ra (8b.8). Chỉ tính mũi tên:
    đường dẫn nhắc giữa câu không phải là nghiệm thu."""
    goc_cac_phong = {"phong", "dieu-phoi", "khach-hang"} | {
        os.path.dirname(p["so_rel"]) for p in phong}
    out = []
    for nhat_ky in [p["nhat_ky"] for p in phong] + [nk_dieu_phoi or []]:
        for k in nhat_ky:
            for tu in re.split(r"[\s,;()]+", k.get("dau_ra") or ""):
                r = chuan_duong_dan(tu)
                if "/" in r and r not in goc_cac_phong:
                    out.append((r, k["ngay"]))
    return out


COT_NOP_BAI = ("ngay", "phieu", "tho", "dau_ra", "trang_thai", "ghi_chu")


def doc_nop_bai(goc, loi):
    """D4b: hộp nộp bài `dieu-phoi/giao-viec/NOP-BAI.csv` — nguồn CHÍNH của mục 📦. Thiếu file ⇒ None.
    Đọc theo vị trí cột như SO-SONG.csv: ghi chú có dấu phẩy không bọc ngoặc kép vẫn đủ chữ."""
    p = os.path.join(goc, "dieu-phoi", "giao-viec", "NOP-BAI.csv")
    try:
        with open(p, "r", encoding="utf-8-sig", newline="") as f:
            hang = list(csv.reader(f))
        tieu_de = [c.strip() for c in hang[0]] if hang else []
        thieu = [c for c in COT_NOP_BAI if c not in tieu_de]
        if thieu:
            raise ValueError("thiếu cột " + ", ".join(thieu))
    except PermissionError:
        loi.append("NOP-BAI.csv: đang mở trong Excel (file bị khoá) — đóng Excel rồi chạy lại")
        return None
    except Exception as e:
        loi.append(f"NOP-BAI.csv: {e}")
        return None
    vt = {c: tieu_de.index(c) for c in COT_NOP_BAI}

    def o(r, cot):
        return r[vt[cot]].strip() if vt[cot] < len(r) else ""

    dong = [r for r in hang[1:] if any(x.strip() for x in r)]
    thu_tu = thu_tu_ngay_gach([o(r, "ngay") for r in dong])
    out = []
    for r in dong:
        ngay = doc_ngay_so_song(o(r, "ngay"), thu_tu)
        ghi_chu = ",".join(r[vt["ghi_chu"]:]).strip(" ,") if vt["ghi_chu"] == max(vt.values()) else o(r, "ghi_chu")
        dau_ra = chuan_duong_dan(o(r, "dau_ra"))
        out.append({"ngay": ngay.isoformat() if ngay else o(r, "ngay"), "phieu": o(r, "phieu"),
                    "tho": o(r, "tho"), "dau_ra": dau_ra, "trang_thai": o(r, "trang_thai"), "ghi_chu": ghi_chu,
                    "co_that": bool(dau_ra) and os.path.exists(os.path.join(goc, dau_ra.replace("/", os.sep)))})
    return out


def loc_chua_nghiem_thu(cac_dong, tham_chieu):
    """Dòng nộp nào chưa có dòng nhật ký 8b trỏ tới.
    Không so tên trần được: báo cáo của một công cụ dùng lại đường dẫn qua nhiều phiếu (bảng này: D3 đã
    nghiệm thu, D4b nộp cùng `BAO-CAO.md`), so tên trần thì bài mới biến mất ngay lúc nộp. Nên:
    nhật ký ngày SAU dòng nộp ⇒ xoá mọi dòng cũ hơn của đường dẫn đó; CÙNG ngày (nhật ký không có giờ)
    ⇒ mỗi dòng nhật ký xoá một dòng nộp, cũ trước. Thà liệt kê thừa còn hơn nuốt bài chưa ai xem."""
    con_mo = list(cac_dong)
    for r, ngay in sorted(tham_chieu, key=lambda x: x[1]):
        trung = [x for x in con_mo if x["dau_ra"] == r or x["dau_ra"].startswith(r + "/")]
        cu = [x for x in trung if x["ngay"] < ngay]
        cung_ngay = [x for x in trung if x["ngay"] == ngay]
        for x in cu or cung_ngay[:1]:
            con_mo.remove(x)
    return con_mo


def doc_dau_ra(goc, phong, loi, nk_dieu_phoi=None, cac_nop=None, han=None):
    """Lưới phụ (D4b): quét thư mục tìm đầu ra chưa nộp hộp, trong ngân sách `han`.
    D4 (mục 3 + 4): liệt kê MỌI BAO-CAO*/NGHIEM-THU*.md trong 21 ngày chưa có dòng nhật ký nào
    trỏ tới (bỏ mốc "sau dòng nhật ký mới nhất" — nó nuốt B10/B12/B15 của Video, góc khuất 3).
    Thư mục có file sửa trong 21 ngày cũng liệt kê (đầu ra chưa có báo cáo).
    Đầu ra Web nộp ngoài thư mục phòng: thêm DAU_RA_NGOAI (chỉ báo cáo, góc khuất 5).
    Đầu ra công cụ chung so với ## NHẬT KÝ ĐIỀU PHỐI của so-chung.md (mục 7).
    Hết giờ: phòng đang quét giữ phần đã thấy, phòng chưa tới có `do_dang` — không in là "không có"."""
    han = han or HanGio(None)
    tham_chieu = {r for r, _ in gom_tham_chieu(phong, nk_dieu_phoi)}
    # đã có trong hộp nộp bài thì lưới khỏi nhắc lại
    tham_chieu |= {x["dau_ra"] for x in (cac_nop or []) if "/" in x["dau_ra"]}

    def da_ke(rel):
        return any(rel == r or rel.startswith(r + "/") for r in tham_chieu)

    san = HOM_NAY - timedelta(days=NGAY_DAU_RA)
    out = []
    for p in phong:
        thu_muc = os.path.dirname(p["so_rel"])
        rec = {"ten": p["ten"], "moc": f"{NGAY_DAU_RA} ngày gần nhất", "muc": None, "ho_so": 0}
        try:
            rec["muc"], rec["ho_so"] = quet_phong(goc, thu_muc, san, da_ke,
                                                  an_ho_so=p["key"] == "khach-hang", han=han)
        except Exception as e:
            loi.append(f"đầu ra {p['ten']}: {e}")
        if p["key"] == "khoi-tao" and rec["muc"]:
            # BH17 (vòng D1: ĐP mời "duyệt đề xuất" dù chủ đã gật): lịch sử + câu trả lời Khởi Tạo là hồ sơ lưu, không phải
            # đầu ra chờ nghiệm thu (máy `khoi_tao.py kiem` đã chấm). Chỉ giữ thư mục đề xuất khi còn đề xuất CHƯA áp.
            dx = os.path.join(goc, thu_muc, "de-xuat")
            ds = sorted(f for f in (os.listdir(dx) if os.path.isdir(dx) else []) if f.startswith("DE-XUAT-") and f.endswith(".md"))
            cho = ds[-1:] and "\n## ĐÃ ÁP" not in doc_text(os.path.join(dx, ds[-1]))   # chỉ đề xuất MỚI NHẤT mới chờ gật
            rec["muc"] = [x for x in rec["muc"] if cho and "/de-xuat" in x.get("duong_dan", "")]
        for thu_muc_ngoai in DAU_RA_NGOAI.get(p["key"], []):
            if not os.path.isdir(os.path.join(goc, thu_muc_ngoai)):
                continue  # DS5 04/11: xuong-web/rieng có lúc không tồn tại, không phải lỗi nguồn
            try:
                muc_ngoai, _ = quet_phong(goc, thu_muc_ngoai, san, da_ke, chi_bao_cao=True, han=han)
                if rec["muc"] is not None:
                    rec["muc"].extend(muc_ngoai)
                    rec["muc"].sort(key=lambda x: (-x["m"], x["duong_dan"]))
            except Exception as e:
                loi.append(f"đầu ra ngoài {p['ten']} ({thu_muc_ngoai}): {e}")
        rec["do_dang"] = han.da_het
        out.append(rec)
    # công cụ chung không thuộc sổ phòng nào: chỉ xét báo cáo; đã nghiệm thu = NHẬT KÝ ĐIỀU PHỐI trỏ tới
    rec = {"ten": "🔧 Công cụ chung",
           "moc": f"{NGAY_DAU_RA} ngày gần nhất" + (" · nhật ký Điều phối" if nk_dieu_phoi is not None
                                                    else " · ⚠️ không thấy mục NHẬT KÝ ĐIỀU PHỐI"),
           "muc": None, "ho_so": 0}
    if nk_dieu_phoi is None:
        loi.append("so-chung.md: không thấy mục ## NHẬT KÝ ĐIỀU PHỐI — đầu ra công cụ chung không biết cái nào đã kiểm định")
    try:
        rec["muc"], _ = quet_phong(goc, "dieu-phoi", san, da_ke, chi_bao_cao=True, han=han)
    except Exception as e:
        loi.append(f"đầu ra công cụ chung: {e}")
    rec["do_dang"] = han.da_het
    out.append(rec)
    return out


def doc_quan_ly(goc, loi):
    """Bảng phòng/phương châm/trạng thái từ phong/AGENTS.md mục 9 (1.2b: cột 3 là phương châm, không còn "quản lý")."""
    p = os.path.join(goc, "phong", "AGENTS.md")
    try:
        text = doc_text(p)
        muc = re.search(r"^## 9\..*?\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not muc:
            raise ValueError("không thấy mục 9")
        out = {}
        for ln in muc.group(1).splitlines():
            o = [c.strip() for c in ln.split("|")]
            if len(o) < 5:
                continue
            m_tm = re.search(r"`(?:\.\./)?([\w-]+)/`", o[2])
            if not m_tm:
                continue
            out[m_tm.group(1)] = {"quan_ly": o[3].replace("*", "").strip(),
                                  "trang_thai": o[4].strip()}
        return out
    except Exception as e:
        loi.append(f"phong/AGENTS.md mục 9: {e}")
        return {}


def doc_nhip(goc, loi):
    p = os.path.join(goc, "dieu-phoi", "_nhip-tim.md")
    try:
        text = doc_text(p)
    except Exception as e:
        loi.append(f"_nhip-tim.md: {e}")
        return None
    cuoi = {}
    for ln in text.splitlines():
        m = re.match(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}) VN · (.+?) · (.+)$", ln)
        if m:
            cuoi[m.group(2)] = (m.group(1), cat_ngan(m.group(3), 160))
    return cuoi


def doc_tho(goc, loi):
    p = os.path.join(goc, "dieu-phoi", "tho-claude-code", "nhat-ky.tsv")
    try:
        text = doc_text(p)
    except Exception as e:
        loi.append(f"nhat-ky.tsv AI Agent chuyên môn: {e}")
        return None
    theo_thang = {}
    tong = dat1 = 0
    for ln in text.splitlines()[1:]:
        cot = ln.split("\t")
        if len(cot) < 6 or not re.match(r"\d{4}-\d{2}", cot[0]):
            continue
        thang = cot[0][:7]
        tong += 1
        dat_lan_dau = cot[4].strip() == "dat" and cot[5].strip() in ("0", "")
        dat1 += 1 if dat_lan_dau else 0
        t = theo_thang.setdefault(thang, [0, 0])
        t[0] += 1
        t[1] += 1 if dat_lan_dau else 0
    return {"theo_thang": theo_thang, "tong": tong, "dat_lan_dau": dat1}


def doc_khach(goc, loi):
    """Chỉ lấy: mã · giai đoạn · ngày liên hệ cuối · việc kế. ⛔ tên, SĐT, địa chỉ."""
    p = os.path.join(goc, "phong", "khach-hang", "theo-doi", "THEO-DOI-KHACH.xlsx")
    try:
        wb = doc_xlsx(p)
    except Exception as e:
        loi.append(f"THEO-DOI-KHACH.xlsx: {e}")
        return None
    rows = wb.get("KHACH", [])
    if not rows:
        return {"khach": [], "luot_hoi": 0, "file": p}
    hd = rows[0]
    def idx(ten):
        for i, h in enumerate(hd):
            if (h or "").strip().lower().startswith(ten):
                return i
        return None
    i_ma, i_gd = idx("mã"), idx("giai đoạn")
    i_hen, i_ghi, i_dau = idx("ngày hẹn"), idx("ghi chú"), idx("ngày đầu")
    kh = []
    for r in rows[1:]:
        g = lambda i: (r[i] if i is not None and i < len(r) else "")
        ma = g(i_ma).strip()
        if not ma:
            continue
        kh.append({"ma": ma, "giai_doan": g(i_gd), "ngay_dau": g(i_dau),
                   "hen_tiep": g(i_hen), "viec_ke": cat_ngan(g(i_ghi), 120)})
    lh = len([r for r in wb.get("LUOT_HOI", [])[1:] if any((x or "").strip() for x in r)])
    return {"khach": kh, "luot_hoi": lh, "file": p}


def doc_social(goc, loi):
    """Chọn bản LICH-DANG-SOCIAL.xlsx đang sống; tóm tắt tuần gần nhất + bài chạy QC."""
    bt = os.path.join(goc, "phong", "video", "video-public", "LICH-DANG-SOCIAL.xlsx")
    tv = os.path.join(goc, "phong", "noi-dung-social", "LICH-DANG-SOCIAL.xlsx")
    song, ly_do = None, ""
    try:
        co = {p: os.path.exists(p) for p in (bt, tv)}
        if co[bt] and co[tv]:
            m_bt, m_tv = os.path.getmtime(bt), os.path.getmtime(tv)
            if m_bt >= m_tv:
                song, ly_do = bt, (f"bản video sửa {datetime.fromtimestamp(m_bt):%d/%m/%Y}, "
                                   f"bản noi-dung-social sửa {datetime.fromtimestamp(m_tv):%d/%m/%Y} (cũ hơn); "
                                   "sheet bản video (THEO_DOI_TIKTOK, DANH_GIA_TUAN…) khớp luồng đang chạy, "
                                   "bản noi-dung-social (KHO_VIDEO, LICH_DANG…) là khuôn cũ")
            else:
                song, ly_do = tv, "bản noi-dung-social sửa gần hơn"
        elif co[bt]:
            song, ly_do = bt, "chỉ còn bản video"
        elif co[tv]:
            song, ly_do = tv, "chỉ còn bản noi-dung-social"
        else:
            raise FileNotFoundError("không thấy bản nào")
        wb = doc_xlsx(song)
    except Exception as e:
        loi.append(f"LICH-DANG-SOCIAL.xlsx: {e}")
        return None
    # tuần gần nhất từ DANH_GIA_TUAN (khối mới chèn lên trên)
    tuan, tom_tat = "?", []
    dg = wb.get("DANH_GIA_TUAN", [])
    for i, r in enumerate(dg):
        if (r[0] or "").strip() == "TUẦN":
            tuan = (r[1] if len(r) > 1 else "").strip()
            for rr in dg[i + 1:]:
                if (rr[0] or "").strip() == "TUẦN":
                    break
                if len(rr) > 1 and (rr[1] or "").strip():
                    tom_tat.append(f"{rr[0]}: {cat_ngan(rr[1], 200)}")
            break
    # bài chạy QC (Ads) theo dạng, từ THEO_DOI_TIKTOK nếu có — gộp theo mã bài (một bài đo nhiều lần)
    qc = {"co": [], "co_bai": 0, "khong": 0, "chua_ro": 0}
    tk = wb.get("THEO_DOI_TIKTOK", [])
    if tk:
        hd = tk[0]
        def idx(ten):
            for i, h in enumerate(hd):
                if (h or "").strip() == ten:
                    return i
            return None
        i_qc, i_dang, i_ma = idx("co_qc"), idx("dang"), idx("ma_bai")
        da_thay = {}
        for r in tk[1:]:
            g = lambda i: (r[i] if i is not None and i < len(r) else "").strip()
            ma = g(i_ma) or g(i_dang) + "|" + g(idx("file_nguon"))
            if not ma.strip("|"):
                continue
            if ma in da_thay:
                continue  # dòng đo mới nhất của bài đã ghi (sheet xếp mới trước)
            da_thay[ma] = True
            v = g(i_qc).lower()
            if v in ("", "chưa rõ"):
                qc["chua_ro"] += 1
            elif v == "không":
                qc["khong"] += 1
            else:
                qc["co_bai"] += 1
                qc["co"].append(g(i_dang))
    qc["co"] = sorted(set(qc["co"]))
    return {"file": song, "ly_do": ly_do, "tuan": tuan, "tom_tat": tom_tat[:6], "qc": qc}


def so_sanh_push(goc, clone, loi):
    """So byte xuong-web gốc vs clone. Clone thiếu xuong-web ⇒ báo, không đoán.
    D4 (mục 1): cache `<goc>/_tam/bang-dieu-khien/cache.json` — (đường dẫn, cỡ+mtime hai bên) ⇒ kết quả.
    Cỡ/mtime không đổi ⇒ dùng kết quả cũ, khỏi đọc byte (trên ổ chậm/ổ mạng, mỗi lần đọc rất chậm:
    D3 đo 32 s cho 448 file). Cache hỏng/thiếu ⇒ tự dựng lại, không sập.
    D4b: dùng chung hai máy — khoá đường dẫn dạng '/', mtime cắt về giây; không đổi gì thì không ghi lại."""
    if not clone:
        loi.append("site chờ Push: không tìm thấy clone (truyền --clone)")
        return None
    g = os.path.join(goc, "xuong-web")
    c = os.path.join(clone, "xuong-web")
    if not os.path.isdir(g):
        loi.append("site chờ Push: thiếu xuong-web ở gốc")
        return None
    if not os.path.isdir(c):
        loi.append(f"site chờ Push: clone {clone} thiếu xuong-web — không đoán")
        return None

    def tap_file(root):
        s = {}
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in ("__pycache__", ".git", "node_modules")]
            for f in fn:
                full = os.path.join(dp, f)
                s[os.path.relpath(full, root).replace(os.sep, "/")] = full
        return s
    try:
        with do("quét file xuong-web (2 bên)"):
            tg, tc = tap_file(g), tap_file(c)
    except Exception as e:
        loi.append(f"site chờ Push: {e}")
        return None
    chi_goc = sorted(set(tg) - set(tc))
    chi_clone = sorted(set(tc) - set(tg))

    def dau(rel_full):
        st = os.stat(rel_full)
        return [st.st_size, int(st.st_mtime)]  # cắt về giây: hai máy không cùng độ phân giải mtime

    # --- cache ---
    f_cache = os.path.join(goc, "_tam", "bang-dieu-khien", "cache.json")
    cache = {}
    try:
        with open(f_cache, "r", encoding="utf-8") as f:
            cache = json.load(f)
        if not isinstance(cache, dict):
            cache = {}
    except (OSError, ValueError):
        cache = {}  # hỏng/thiếu ⇒ dựng lại
    cache_moi, trung, so_lai = {}, 0, 0
    khac = []
    with do("so byte xuong-web (có cache)"):
        for rel in sorted(set(tg) & set(tc)):
            try:
                khoa = [dau(tg[rel]), dau(tc[rel])]
            except OSError:
                khac.append(rel + " (lỗi đọc)")
                continue
            cu = cache.get(rel)
            # JSON hợp lệ nhưng sai dạng cũng là cache hỏng: coi như trượt, không tin, không sập
            if isinstance(cu, dict) and cu.get("k") == khoa and isinstance(cu.get("v"), bool):
                trung += 1
                bang_nhau = cu["v"]
            else:
                so_lai += 1
                try:
                    bang_nhau = filecmp.cmp(tg[rel], tc[rel], shallow=False)
                except OSError:
                    khac.append(rel + " (lỗi đọc)")
                    continue
            cache_moi[rel] = {"k": khoa, "v": bang_nhau}
            if not bang_nhau:
                khac.append(rel)
    if cache_moi != cache:
        try:
            os.makedirs(os.path.dirname(f_cache), exist_ok=True)
            ghi_nguyen_tu(f_cache, json.dumps(cache_moi, ensure_ascii=False))
        except OSError as e:
            loi.append(f"cache so byte ({f_cache}): không ghi được — {e}")
    return {"chi_goc": chi_goc, "chi_clone": chi_clone, "khac": khac,
            "cache_trung": trung, "cache_so_lai": so_lai}


def doc_moc_han(viec_mo):
    """Ngày tương lai dạng dd/mm(/yyyy) trong các dòng việc mở."""
    moc = {}
    for it in viec_mo:
        for m in re.finditer(r"(?<![\d/-])(\d{1,2})/(\d{1,2})(?:/(\d{4}))?(?![\d/-])", it["viec"]):
            dd, mm, yy = int(m.group(1)), int(m.group(2)), m.group(3)
            nam = int(yy) if yy else HOM_NAY.year
            try:
                d = date(nam, mm, dd)
            except ValueError:
                continue
            if not yy and d < HOM_NAY.date() - timedelta(days=1):
                d = date(nam + 1, mm, dd)
            if HOM_NAY.date() - timedelta(days=1) <= d <= HOM_NAY.date() + timedelta(days=150):
                moc.setdefault(d, []).append(cat_ngan(it["viec"], 90))
    return sorted(moc.items())


# ---------- render ----------

def fmt_ton(ton):
    if ton is None:
        return ""
    return f" · tồn {ton}n" if ton >= 0 else f" · còn {-ton}n tới ngày ghi"


def qua_han(it):
    return it["ton"] is not None and it["ton"] > NGAY_VIEC_TON


def nhan_ton_md(it):
    """D4 (mục 5): TỚI {{CHU}} ⇒ '{{CHU}}: tồn n ngày' (không dán nhãn Điều phối — việc cổng người
    Điều phối không tự làm được, góc khuất 10); TỚI Điều phối ⇒ 8b.4 nới: 'xem lại: làm / giao / bỏ'."""
    if not qua_han(it):
        return ""
    if _PH_CHU in it["toi"]:
        return f" · 🏷️ {_PH_CHU}: tồn {it['ton']} ngày"
    if "Điều phối" in it["toi"]:
        return f" · 🏷️ {NHAN_TON}"
    return f" · 🏷️ tồn {it['ton']} ngày"


def fmt_dong_viec(it, rong=200):
    return f"- {it['muc']} {it['ngay']}{fmt_ton(it['ton'])}{nhan_ton_md(it)} · TỚI {it['toi']}: {cat_ngan(it['viec'], rong)}"


def fmt_so_song(s):
    gia = f"{s['gia_tri']} {s['don_vi']}".strip()
    tuoi = f"{s['tuoi']} ngày" if s["tuoi"] is not None else "?"
    co = f" · ⚠️ AI Agent điều phối đo lại ({'; '.join(s['ly_do'])})" if s["ly_do"] else ""
    ghi = f" · {cat_ngan(s['ghi_chu'])}" if s["ghi_chu"] else ""
    return f"**{s['muc']}:** {gia} · đo {s['ngay_do']} ({tuoi}){co} · nguồn: {s['nguon']}{ghi}"


def ngay_gio(m):
    return datetime.fromtimestamp(m, GIO_VN).strftime("%Y-%m-%d %H:%M")


def fmt_dau_ra(x):
    so = f" · {x['so_file']} file" if x["loai"] == "thu_muc" else ""
    dau = f" · {x['dong_dau']}" if x["dong_dau"] else ""
    return f"{ngay_gio(x['m'])} · `{x['duong_dan']}`{so}{dau}"


def canh_bao_nop(x):
    if not x["dau_ra"]:
        return "⚠️ dòng nộp thiếu dau_ra"
    return "" if x["co_that"] else "⚠️ không thấy đường dẫn này trên đĩa"


def fmt_nop_bai(x):
    phan = [x["ngay"], f"**{x['trang_thai'] or '(thiếu trạng thái)'}**", f"`{x['dau_ra'] or '?'}`", x["tho"], x["phieu"],
            cat_ngan(x["ghi_chu"]), canh_bao_nop(x)]
    return " · ".join(p for p in phan if p)


def thong_bao_luoi_do(d):
    """Dòng báo lưới quét dở, hoặc '' nếu quét trọn."""
    lu = d["luoi"]
    if not lu["do_dang"]:
        return ""
    return f"lưới quét dở sau {lu['giay']:g} s (máy chậm) — tin hộp nộp bài"


def dem_dau_ra(d):
    return len(d["nop_mo"] or []) + sum(len(r["muc"] or []) for r in (d["dau_ra"] or []))


def dem_viec_ton(ds):
    return sum(1 for it in (ds or []) if qua_han(it))


def tom_tat_toi_chu(d):
    chung = len(d["chu"]) if d["chu"] is not None else "?"
    phong = len(d["chu_phong"])
    ton = dem_viec_ton(d["chu"]) + dem_viec_ton(d["chu_phong"])
    return f"Đếm dòng \"TỚI {_PH_CHU}\": sổ chung {chung} · sổ phòng {phong} · tồn > {NGAY_VIEC_TON} ngày: {ton}"


# Mức cắt: cắt nhật ký TRƯỚC, rồi việc phòng, rồi tới mục phụ.
# ⛔ KHÔNG mức nào được đụng tới Số sống, {{CHU}} cần bấm, Đầu ra chưa nghiệm thu, 🧭 mỗi phòng.
# nk = số dòng nhật ký/phòng · ct = chi tiết (0 Không đạt + Việc đẻ ra, 1 Không đạt, 2 tiêu đề)
# vr/vt = độ rộng/trần dòng việc phòng (vt 0 = chỉ đếm) · giua = in chi tiết việc giữa phòng
# mt/mr = số mốc hạn/độ rộng · phu = độ rộng mục phụ · gon = thu mục phụ về tối thiểu
# yr/yd = độ rộng/số gạch tối đa mỗi list của mục 📺 (D5) · pl = số file in ở mục Push (mặc định 15; số đếm luôn còn)
# Hết bảng này vẫn vượt trần ⇒ đầu bảng báo VƯỢT TRẦN, không cắt thêm.
MUC_CAT = [
    dict(nk=2, ct=0, vr=140, vt=6, giua=True,  mt=14, mr=160, phu=200, gon=False, yr=220, yd=12),
    dict(nk=1, ct=0, vr=120, vt=5, giua=True,  mt=14, mr=160, phu=200, gon=False, yr=200, yd=12),
    dict(nk=1, ct=2, vr=110, vt=4, giua=False, mt=14, mr=130, phu=160, gon=False, yr=180, yd=12),
    dict(nk=0, ct=2, vr=100, vt=3, giua=False, mt=10, mr=130, phu=130, gon=False, yr=160, yd=10),
    dict(nk=0, ct=2, vr=80,  vt=2, giua=False, mt=8,  mr=100, phu=110, gon=False, yr=150, yd=10),
    dict(nk=0, ct=2, vr=0,   vt=0, giua=False, mt=6,  mr=90,  phu=100, gon=False, yr=130, yd=10),
    dict(nk=0, ct=2, vr=0,   vt=0, giua=False, mt=6,  mr=80,  phu=70,  gon=True,  yr=110, yd=8),
    # sieu: mục phụ còn đúng một dòng + con trỏ, nhường chỗ cho 🧭 (bản đủ vẫn ở .html)
    dict(nk=0, ct=2, vr=0,   vt=0, giua=False, mt=4,  mr=60,  phu=60,  gon=True, sieu=True, yr=100, yd=8),
    # D5: bảng đã chạm mức 7 từ trước khi có mục 📺 — chỗ còn lấy được là danh sách file Push (.html vẫn in)
    dict(nk=0, ct=2, vr=0,   vt=0, giua=False, mt=3,  mr=60,  phu=60,  gon=True, sieu=True, yr=90, yd=8, pl=5),
    # toi: chữ khung của mục phụ + dòng khung mỗi phòng về tối thiểu (dòng 🧭 và mọi số đếm vẫn nguyên)
    dict(nk=0, ct=2, vr=0,   vt=0, giua=False, mt=2,  mr=60,  phu=60,  gon=True, sieu=True, yr=90, yd=8, pl=0, toi=True),
    dict(nk=0, ct=2, vr=0,   vt=0, giua=False, mt=2,  mr=60,  phu=60,  gon=True, sieu=True, yr=70, yd=8, pl=0, toi=True),
]


def rut_dong_kenh(x, rong):
    """Dòng quá rộng ⇒ bỏ phần trong ngoặc trước (nhãn in đậm hay dài vì ngoặc), rồi mới cắt: giữ phần có nghĩa."""
    if len(x) > rong:
        x = re.sub(r" ?\([^()]*\)", "", x)
    return cat_giu_dau(x, rong)


def dong_kenh_md(kenh, rong, tran):
    """Các dòng mục 📺 cho .md. Luôn có tiêu đề + dòng Sổ; khuôn hỏng thì một dòng cảnh báo, phần đọc được vẫn in."""
    L = ["## 📺 Kênh YouTube"]
    if kenh["canh_bao"]:
        L.append("⚠️ Sổ kênh thiếu hoặc lệch khuôn: " + " · ".join(kenh["canh_bao"]))
    if kenh["bang"]:
        if kenh["chu_bang"]:
            L.append(kenh["chu_bang"])
        L.append("")
        L.append("| " + " | ".join(chu for _, chu, _ in COT_KENH) + " |")
        L.append("|" + "---|" * len(COT_KENH))
        for h in kenh["bang"]:
            L.append("| " + " | ".join(cat_giu_dau(h[k], TRAN_O_KENH).replace("|", "\\|") for k, _, _ in COT_KENH) + " |")
        L.append("")
    for tieu_de, ds in (("Đang chạy (mục A)", kenh["dang_chay"]), ("Tay người còn mở (mục E)", kenh["tay_nguoi"])):
        if not ds:
            continue
        L.append(f"**{tieu_de}:**")
        L.extend("- " + rut_dong_kenh(x, rong) for x in ds[:tran])
        if len(ds) > tran:
            L.append(f"- … và {len(ds) - tran} dòng nữa (xem sổ)")
    L.append(DONG_SO_KENH)
    return L


def ban_va_moi(goc, bay_gio=None, ngay=7):
    """(vòng 14 · BH27 G-H) lần nâng cấp gần nhất trong `ngay` ngày qua: báo cáo giu-lai-khi-nang-cap/NANG-CAP-<giờ>.md
    -> chuỗi tóm tắt cho dòng 🔄 (rỗng = không có). Chỉ đọc, không ghi."""
    d = os.path.join(goc, "giu-lai-khi-nang-cap")
    try:
        ds = sorted(f for f in os.listdir(d) if re.fullmatch(r"NANG-CAP-\d{8}-\d{6}\.md", f))
    except OSError:
        return ""
    if not ds:
        return ""
    ten = ds[-1]
    try:
        t = time.mktime(time.strptime(ten[9:24], "%Y%m%d-%H%M%S"))
    except ValueError:
        return ""
    if (bay_gio or time.time()) - t > ngay * 86400:
        return ""
    try:
        s = open(os.path.join(d, ten), encoding="utf-8").read()
    except OSError:
        return ""
    def dem(dau):
        m = re.search(r"(?m)^" + re.escape(dau) + r"[^\n]*?: (\d+)$", s)
        return int(m.group(1)) if m else 0
    can = [(dem("⚠️ GIỮ CẢ HAI"), "tệp GIỮ CẢ HAI (chỉ cần đọc nếu chủ từng sửa tay tệp khung đó)"),
           (dem("Việc cũ đã ĐẠT — sổ GIỮ"), "việc cũ luật mới chấm khác (sổ giữ kết quả cũ; muốn làm lại thì giao lại)"),
           (dem("⚠️ Sổ có dòng nhật ký còn chữ khuôn"), "chỗ sổ còn chữ khuôn — chủ tự sửa bằng Notepad"),
           (dem("⚠️ Hồ sơ THIẾU Ô"), "ô hồ sơ mới chưa điền — gõ /khoi-tao"),
           (dem("Lỗi"), "lỗi lúc nâng cấp")]
    ds_can = [f"{n} {t}" for n, t in can if n]
    bot = "bot dựng lại từ dữ liệu của chủ" if "dựng lại từ dữ liệu của bạn" in s else ""
    ngay_s = time.strftime("%d/%m %H:%M", time.localtime(t))
    return (f"`giu-lai-khi-nang-cap/{ten}` ({ngay_s})" + (f" · {bot}" if bot else "") + " · "
            + (" · ".join(ds_can) if ds_can else "không có việc gì cần chủ làm"))


def render_md(d, muc_cat=0):
    """Tự cắt theo MUC_CAT. Số sống / {{CHU}} / Đầu ra chưa nghiệm thu / 🧭 luôn in đủ, nguyên văn."""
    c = MUC_CAT[min(muc_cat, len(MUC_CAT) - 1)]
    so_nk, ct_nk, rong_viec_phong, tran_viec_phong = c["nk"], c["ct"], c["vr"], c["vt"]
    chi_tiet_giua, rong_phu = c["giua"], c["phu"]
    L = []
    a = L.append
    a("# 🎛️ BẢNG ĐIỀU KHIỂN " + _PH_THUONG_HIEU)
    a(f"> Sinh tự động lúc **{d['gio']}** bởi `dieu-phoi/bang-dieu-khien/sinh_bang.py` — ⛔ KHÔNG SỬA TAY.")
    if d["loi"]:
        a(f"> ⚠️ **Nguồn đọc lỗi ({len(d['loi'])}):** " + " · ".join(d["loi"]))
    else:
        a("> Nguồn đọc lỗi: không có.")
    if d.get("chua_co"):
        a(f"> ⬜ **Chưa có ({len(d['chua_co'])}) — khuôn trống hoặc tính năng tuỳ chọn, không phải lỗi:** " + " · ".join(d["chua_co"]))
    if d.get("ho_so"):
        a(f"> 📇 **Hồ sơ doanh nghiệp:** {d['ho_so']}")
    if d.get("may_thieu"):
        a(f"> 🧰 **Máy thiếu (MO.bat dò lúc mở):** {d['may_thieu'].replace(',', ', ')} — việc của phòng cần món đó: báo chủ MỘT lần kèm lệnh cài "
          "(`py -B cong-cu/phu-thuoc/yeu_cau_may.py --may --phong <phòng>`), ⛔ tự cài; phòng không cần món đó cứ làm.")
    if d.get("ban_va"):
        a(f"> 🔄 **Vừa lên bản vá:** {d['ban_va']} — báo chủ MỘT lần, ngắn, đúng các mục này (đọc báo cáo đó khi chủ hỏi chi tiết); "
          "⛔ tự sửa sổ, ⛔ ghép tay tệp giữ cả hai thay chủ.")
    a("")
    # Số sống
    a("## 💰 Số sống (`dieu-phoi/SO-SONG.csv` — số trong sổ hay brief mà khác đây thì đây đúng)")
    if d["so_song"] is None:
        a(cc("so_song", "KHÔNG ĐO ĐƯỢC: SO-SONG.csv thiếu hoặc đọc lỗi"))
    else:
        for s in d["so_song"]:
            a("- " + fmt_so_song(s))
    a("")
    # {{CHU}}
    so_ah = len(d["chu"]) + len(d["chu_phong"]) if d["chu"] is not None else "?"
    a(f"## 🔴 {_PH_CHU} cần bấm ({so_ah})")
    a(tom_tat_toi_chu(d))
    if d["chu"] is None:
        a(cc("so_chung", "KHÔNG ĐO ĐƯỢC: so-chung.md đọc lỗi"))
    elif not d["chu"] and not d["chu_phong"]:
        a("Không còn việc nào chờ " + _PH_CHU + ".")
    for it in d["chu"] or []:
        a(fmt_dong_viec(it, None))
    for it in d["chu_phong"]:
        a(fmt_dong_viec(it, None) + f" (sổ {it['phong']})")
    a("")
    # Đầu ra chưa nghiệm thu
    a(f"## 📦 Đầu ra chưa kiểm định ({dem_dau_ra(d)})")
    if d["nop_mo"] is None:
        a("**Hộp nộp bài:** " + cc("nop_bai", "KHÔNG ĐO ĐƯỢC: `dieu-phoi/giao-viec/NOP-BAI.csv` thiếu hoặc đọc lỗi"))
    else:
        a(f"**Hộp nộp bài** (`dieu-phoi/giao-viec/NOP-BAI.csv`, nguồn chính): {len(d['nop_mo'])} dòng chưa có nhật ký 8b trỏ tới. Đã kiểm định = có dòng nhật ký `→` đúng đường dẫn.")
        for x in reversed(d["nop_mo"]):
            a("- " + fmt_nop_bai(x))
    a("")
    a(f"**Lưới quét phụ** (chưa nộp hộp, file sửa trong {NGAY_DAU_RA} ngày, đo bằng ngày sửa file):")
    if thong_bao_luoi_do(d):
        a(f"- ⚠️ {thong_bao_luoi_do(d)}")
    khong = []
    for r in d["dau_ra"]:
        if r["muc"] is None:
            a(f"- {r['ten']}: KHÔNG ĐO ĐƯỢC (xem nguồn lỗi đầu bảng)")
        elif r.get("do_dang") and not r["muc"]:
            a(f"- {r['ten']}: chưa quét tới hoặc quét dở, không kết luận")
        elif not r["muc"] and not r["ho_so"]:
            khong.append(r["ten"])
        else:
            a(f"- **{r['ten']}** (cửa sổ: {r['moc']})" + (" · quét dở:" if r.get("do_dang") else ":"))
            for x in r["muc"]:
                a("  - " + fmt_dau_ra(x))
            if r["ho_so"]:
                a(f"  - 🔒 {r['ho_so']} hồ sơ khách có file đổi sau mốc (không in tên, không mở)")
    if khong:
        a("- Không có: " + " · ".join(khong))
    a("")
    # Mốc hạn
    a("## ⏰ Mốc hạn sắp tới (ngày trong dòng việc mở)")
    if d["moc_han"]:
        so_ngu_canh = 2 if muc_cat < 3 else 1
        gioi_han = c["mt"]
        rong_moc = c["mr"]
        for ng, ds in d["moc_han"][:gioi_han]:
            con = (ng - HOM_NAY.date()).days
            a(f"- **{ng:%d/%m/%Y}** (còn {con}n): {cat_ngan(' ‖ '.join(list(dict.fromkeys(ds))[:so_ngu_canh]), rong_moc)}")
        if len(d["moc_han"]) > gioi_han:
            a(f"- … và {len(d['moc_han']) - gioi_han} mốc nữa (xem `dieu-phoi/so-chung.md`)")
    else:
        a("KHÔNG ĐO ĐƯỢC: không tách được mốc nào" if d["chu"] is None else "Không có mốc tương lai trong việc mở.")
    a("")
    # Việc giữa phòng / tới Điều phối
    a(f"## 🔁 Việc mở khác — giữa phòng ban / tới AI Agent điều phối ({len(d['giua_phong']) if d['giua_phong'] is not None else '?'})")
    if d["giua_phong"] is None:
        a(cc("so_chung", "KHÔNG ĐO ĐƯỢC: so-chung.md đọc lỗi"))
    elif chi_tiet_giua:
        for it in d["giua_phong"]:
            a(fmt_dong_viec(it, 150))
    else:
        dem = {}
        for it in d["giua_phong"]:
            dem[it["toi"]] = dem.get(it["toi"], 0) + 1
        ton = dem_viec_ton(d["giua_phong"])
        if ton:
            a(f"- 🏷️ {ton} việc tồn > {NGAY_VIEC_TON} ngày: {NHAN_TON}")
        xep = sorted(dem.items(), key=lambda x: (-x[1], x[0]))
        if c.get("sieu"):
            a("- Chi tiết: `dieu-phoi/so-chung.md` hoặc `.html`")
        elif c["gon"]:
            a("- " + " · ".join(f"{toi}: {n}" for toi, n in xep) + " (chi tiết: `dieu-phoi/so-chung.md`)")
        else:
            for toi, n in xep:
                a(f"- TỚI {toi}: {n} việc (chi tiết: `dieu-phoi/so-chung.md`)")
    a("")
    # Phòng
    a(f"## 🏢 Phòng ({len(d['phong'])})")
    for p in d["phong"]:
        a(f"### {p['ten']}" + (f" — {p['quan_ly']}" if p["quan_ly"] not in ("", "—", "?") else ""))
        a(f"🧭 {'Cuối' if c.get('toi') else 'Hoạt động cuối'}: {p['hoat_dong_cuoi']}" + ("" if c["gon"] else f" · sổ: `{p['so_rel']}`"))
        for ln in p.get("ho_so_nap", []):
            a(f"- 📂 {ln}")
        if p["so_loi"]:
            a(f"- Sổ: {p['so_loi']}" if p["so_loi"].startswith("chưa có") else f"- Sổ: KHÔNG ĐO ĐƯỢC: {p['so_loi']}")
        else:
            if p["la_ban"] is None:
                a("- KHÔNG ĐO ĐƯỢC: không thấy mục 🧭 PHÒNG ĐANG LÀM GÌ (sổ lệch khuôn?)")
            else:
                for ln in p["la_ban"]:
                    a("- " + cat_ngan(re.sub(r"^- ", "", ln)))
                if p["la_ban_bo"]:
                    a(f"- ⚠️ 🧭 dài hơn luật {TRAN_LA_BAN} dòng (8b.1) {p['la_ban_bo']} dòng: AI Agent điều phối viết gọn lại")
            if p["viec_mo"] is None:
                a("- Việc mở: KHÔNG ĐO ĐƯỢC: không thấy mục 📌 VIỆC CÒN MỞ (sổ lệch khuôn?)")
            else:
                ton = dem_viec_ton(p["viec_mo"])
                nhan = f" · 🏷️ {'tồn' if c.get('toi') else NHAN_TON}: {ton}" if ton else ""
                a(f"- 📌 Việc mở: {len(p['viec_mo'])}{nhan}")
                for it in p["viec_mo"][:tran_viec_phong]:
                    a("  " + fmt_dong_viec(it, rong_viec_phong))
            nk = p["nhat_ky"][:so_nk]
            for k in nk:
                a(f"- Nhật ký [{k['ngay']}] {cat_ngan(k['tieu_de'], 110)}"
                  + (f" → {cat_ngan(k['dau_ra'], 80)}" if k["dau_ra"] else ""))
                if ct_nk <= 0 and k["viec_de_ra"]:
                    a(f"  - Việc đẻ ra: {cat_ngan(k['viec_de_ra'], 130)}")
                if ct_nk <= 1 and k["khong_dat"]:
                    a(f"  - Không đạt: {cat_ngan(k['khong_dat'], 130)}")
    a("")
    # Kênh YouTube (D5) — BH8: chỉ khi có phòng youtube
    if d["kenh_yt"] is not None:
        L.extend(dong_kenh_md(d["kenh_yt"], c["yr"], c["yd"]))
        a("")
    # Nhịp tác vụ
    a("## 💓 Nhịp tác vụ (dòng cuối mỗi phòng, `_nhip-tim.md`)")
    if d["nhip"] is None:
        a(cc("nhip", "KHÔNG ĐO ĐƯỢC: _nhip-tim.md đọc lỗi"))
    elif not d["nhip"]:
        a("Chưa có dòng nhịp nào.")
    elif c.get("sieu"):
        a("- Mới nhất mỗi phòng: " + " · ".join(f"{phong} {gio[:10]}" for phong, (gio, _) in sorted(d["nhip"].items())))
    else:
        for phong, (gio, nd) in sorted(d["nhip"].items()):
            a(f"- {phong}: {gio} — {cat_ngan(nd, rong_phu)}")
    a("")
    # Thợ
    a("## 🧑‍🔧 Nhật ký AI Agent chuyên môn (`tho-claude-code/nhat-ky.tsv`)")
    if d["tho"] is None:
        a(cc("tho", "KHÔNG ĐO ĐƯỢC: nhat-ky.tsv đọc lỗi"))
    else:
        t = d["tho"]
        tl = f"{t['dat_lan_dau']}/{t['tong']} ({t['dat_lan_dau']*100//t['tong']}%)" if t["tong"] else "0/0"
        a(f"- Tổng: {t['tong']} việc · đạt ngay lần đầu (đạt, 0 lần sửa): {tl}")
        if not c.get("sieu"):
            for thang, (n, n1) in sorted(t["theo_thang"].items()):
                a(f"- {thang}: {n} việc · đạt lần đầu {n1}/{n}")
    a("")
    # Khách — BH8: chỉ khi có phòng khach-hang
    if co_phong("khach-hang"):
        a("## 🧑‍💼 Khách (`THEO-DOI-KHACH.xlsx` — chỉ mã, không thông tin cá nhân)")
    if not co_phong("khach-hang"):
        pass
    elif d["khach"] is None:
        a(cc("khach", "KHÔNG ĐO ĐƯỢC: file xlsx đọc lỗi"))
    else:
        k = d["khach"]
        if not k["khach"]:
            a(f"- Sổ KHACH: 0 khách · sheet LUOT_HOI: {k['luot_hoi']} dòng")
        for r in k["khach"]:
            a(f"- {r['ma']} · {r['giai_doan']} · liên hệ đầu {r['ngay_dau']} · hẹn {r['hen_tiep']} · kế: {r['viec_ke']}")
    a("")
    # Social
    a("## 📱 Kênh social (`LICH-DANG-SOCIAL.xlsx`)")
    if d["social"] is None:
        a(cc("social", "KHÔNG ĐO ĐƯỢC: file xlsx đọc lỗi"))
    else:
        s = d["social"]
        rong_tt = rong_phu
        if not c.get("toi"):
            a(f"- Bản đang dùng: `{os.path.relpath(s['file'], d['goc']).replace(os.sep, '/')}`"
              + ("" if c.get("sieu") else f" — {cat_ngan(s['ly_do'], rong_tt)}"))
        a(f"- Tuần gần nhất: {cat_ngan(s['tuan'], rong_tt) if c.get('sieu') else s['tuan']}")
        for t in s["tom_tat"][:(6 if muc_cat < 3 else 4) if muc_cat < 5 else (2 if not c["gon"] else 0)]:
            a(f"  - {cat_ngan(t, rong_tt)}")
        qc = s["qc"]
        a(f"- TikTok theo dõi: chạy QC {qc['co_bai']} bài · không QC {qc['khong']} · chưa rõ {qc['chua_ro']}")
        if qc["co"]:
            a(f"  - Loại video chạy Ads: {', '.join(qc['co'])}")
        else:
            a("  - Loại video chạy Ads: chưa ghi nhận bài nào chạy QC.")
    a("")
    # Push — BH8: chỉ khi có phòng web
    if co_phong("web"):
        a("## 🚀 Site chờ Push (so byte `xuong-web/` gốc vs clone, có cache)")
    if not co_phong("web"):
        pass
    elif d["push"] is None:
        a(cc("push", "KHÔNG ĐO ĐƯỢC: xem nguồn lỗi ở đầu bảng"))
    else:
        pu = d["push"]
        a(f"- Khác nội dung: {len(pu['khac'])} · chỉ có ở gốc: {len(pu['chi_goc'])} · chỉ có ở clone: {len(pu['chi_clone'])}"
          f" · cache: {pu['cache_trung']} trùng, so lại {pu['cache_so_lai']}")
        ds_push = pu["khac"] + pu["chi_goc"] + pu["chi_clone"]
        tran_push = c.get("pl", 15)
        for rel in ds_push[:tran_push]:
            nhan = "khác" if rel in pu["khac"] else ("chỉ gốc" if rel in pu["chi_goc"] else "chỉ clone")
            a(f"  - [{nhan}] {rel}")
        if len(ds_push) > tran_push and tran_push < 15:
            a(f"  - Đã cắt {len(ds_push) - tran_push} dòng để giữ trần · 15 file đầu ở `.html`")
    a("")
    # Bản đồ file
    a("## 🗺️ Bản đồ file (con trỏ cố định)")
    if c.get("toi"):
        a("- Luật `AGENTS.md` · sổ `dieu-phoi/so-chung.md` · brief giao việc `dieu-phoi/giao-viec/` · lệnh `.claude/` · đủ: `.html`")
        # chú thích trong ngoặc ở tiêu đề mục phụ (số đếm ở 🔴 📦 🔁 không đụng)
        L = [re.sub(r" \([^)]*\)$", "", x) if x.startswith(("## ⏰", "## 💓", "## 🧑", "## 📱", "## 🚀", "## 🗺")) else x
             for x in L]
        return che_ca_nhan("\n".join(L) + "\n")
    if c["gon"]:
        a("- Luật: `AGENTS.md`, `phong/AGENTS.md` · sổ chung: `dieu-phoi/so-chung.md` · số sống: `dieu-phoi/SO-SONG.csv`")
        a("- Sổ phòng: `phong/<phòng>/so.md` · hồ sơ nạp: `phong/<phòng>/NAP-PHONG.md` · brief giao việc: `dieu-phoi/giao-viec/` · lệnh + agent con: `.claude/`")
        return che_ca_nhan("\n".join(L) + "\n")
    for dong in [
        "Luật gốc: `AGENTS.md` · luật phòng: `phong/AGENTS.md` · luật khách: `phong/khach-hang/AGENTS.md`",
        "Số sống (số dư, hạn mức, giá dịch vụ): `dieu-phoi/SO-SONG.csv` — mở file lấy số, cấm gõ từ trí nhớ",
        "Giao việc: `dieu-phoi/giao-viec/` (khuôn `MAU-PHIEU.md`, hộp `NOP-BAI.csv`) · sổ chung: `dieu-phoi/so-chung.md`",
        "Lệnh + agent con (`tho`, `nghiem-thu`): `.claude/` · theo dõi khách (tuỳ chọn): `phong/khach-hang/theo-doi/THEO-DOI-KHACH.xlsx`",
        "Sổ phòng: `phong/<phòng>/so.md` · hồ sơ nạp phòng: `phong/<phòng>/NAP-PHONG.md` (máy kiểm: `dieu-phoi/nap-phong/kiem_nap_phong.py`)",
        "Chatbot: `phong/khach-hang/chatbot/` · nguồn ngoài (GSC/DataForSEO…): `phong/seo-geo/nguon-ngoai/`",
    ]:
        dong = bo_phan_vang(dong)   # BH8: bỏ con trỏ tới phòng không có
        if dong:
            a(f"- {dong}")
    return che_ca_nhan("\n".join(L) + "\n")


CSS = """
body{font-family:'Segoe UI',Arial,sans-serif;margin:0;background:#f4f5f7;color:#1f2430;font-size:15px}
header{background:#1f2937;color:#fff;padding:14px 22px;position:sticky;top:0;z-index:9}
header h1{margin:0;font-size:19px} header p{margin:3px 0 0;font-size:12.5px;color:#c7cede}
main{max-width:1180px;margin:18px auto;padding:0 16px}
section{background:#fff;border-radius:10px;padding:14px 18px;margin:0 0 16px;box-shadow:0 1px 3px rgba(0,0,0,.08)}
h2{margin:2px 0 10px;font-size:17px;border-bottom:2px solid #e5e7eb;padding-bottom:6px}
h3{margin:12px 0 4px;font-size:15.5px}
ul{margin:6px 0;padding-left:20px} li{margin:3px 0}
.do{border-left:4px solid #dc2626;padding-left:8px}
.vang{border-left:4px solid #d97706;padding-left:8px}
.trang{border-left:4px solid #9ca3af;padding-left:8px}
.loi{background:#fef2f2;border:1px solid #fca5a5;border-radius:8px;padding:8px 12px;margin:10px 0}
.nho{color:#6b7280;font-size:12.5px}
code{background:#eef2f7;border-radius:4px;padding:1px 5px;font-size:13px;overflow-wrap:anywhere}
section{overflow-x:auto} li,td,p{overflow-wrap:anywhere}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 22px}
@media(max-width:900px){.grid{grid-template-columns:1fr}}
details{margin:4px 0} summary{cursor:pointer;color:#1d4ed8}
.ton{color:#b91c1c;font-weight:600}
table{border-collapse:collapse} td,th{border:1px solid #e5e7eb;padding:3px 9px;font-size:13.5px}
"""


def esc(s):
    return html_mod.escape(str(s), quote=False)


def md_inline(s):
    """escape + đổi **đậm** và `code` trong văn nguồn markdown sang HTML."""
    t = esc(s)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def li_viec(it, rong=None):
    cls = {"🔴": "do", "🟡": "vang", "⚪": "trang"}.get(it["muc"], "trang")
    viec = cat_ngan(it["viec"], rong) if rong else it["viec"]
    ton = (f' · <span class="ton">tồn {it["ton"]}n</span>' if it["ton"] >= 0
           else f' · còn {-it["ton"]}n tới ngày ghi') if it["ton"] is not None else ""
    if qua_han(it):  # D4 mục 5: nhãn theo người nhận
        if _PH_CHU in it["toi"]:
            ton += f' · <span class="ton">🏷️ {_PH_CHU}: tồn {it["ton"]} ngày</span>'
        elif "Điều phối" in it["toi"]:
            ton += f' · <span class="ton">🏷️ {esc(NHAN_TON_HTML)}</span>'
        else:
            ton += f' · <span class="ton">🏷️ tồn {it["ton"]} ngày</span>'
    return (f'<li class="{cls}">{esc(it["muc"])} {esc(it["ngay"])}{ton} · '
            f'TỚI <b>{esc(it["toi"])}</b>: {md_inline(viec)}'
            + (f' <span class="nho">(nguồn: {esc(cat_ngan(it["nguon"], 90))})</span>' if it["nguon"] else "")
            + "</li>")


def render_html(d):
    h = []
    a = h.append
    a("<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'>"
      "<meta name='viewport' content='width=device-width,initial-scale=1'>"
      f"<title>Bảng điều khiển {_PH_THUONG_HIEU} — {esc(d['gio'])}</title><style>{CSS}</style></head><body>")
    a(f"<header><h1>🎛️ Bảng điều khiển {_PH_THUONG_HIEU}</h1><p>Sinh tự động lúc {esc(d['gio'])} · "
      "nguồn: sổ các phòng + file dữ liệu · ⛔ không sửa tay — chạy lại XEM-BANG-DIEU-KHIEN.bat để cập nhật</p></header><main>")
    if d["loi"]:
        a("<div class='loi'><b>⚠️ Nguồn đọc lỗi:</b><ul>" +
          "".join(f"<li>{esc(x)}</li>" for x in d["loi"]) + "</ul></div>")
    if d.get("chua_co"):
        a("<div class='nho'><b>⬜ Chưa có (khuôn trống / tuỳ chọn — không phải lỗi):</b> " + esc(" · ".join(d["chua_co"])) + "</div>")
    # Số sống
    a("<section><h2>💰 Số sống</h2>")
    if d["so_song"] is None:
        a(f"<p>{esc(cc('so_song', 'KHÔNG ĐO ĐƯỢC: SO-SONG.csv thiếu hoặc đọc lỗi'))}</p>")
    else:
        a("<table><tr><th>Mục</th><th>Giá trị</th><th>Ngày đo</th><th>Tuổi</th><th>Nguồn</th><th>Ghi chú</th></tr>")
        for s in d["so_song"]:
            co = (f"<br><span class='ton'>⚠️ AI Agent điều phối đo lại ({esc('; '.join(s['ly_do']))})</span>"
                  if s["ly_do"] else "")
            tuoi = f"{s['tuoi']} ngày" if s["tuoi"] is not None else "?"
            a(f"<tr><td><b>{esc(s['muc'])}</b>{co}</td><td>{esc((s['gia_tri'] + ' ' + s['don_vi']).strip())}</td>"
              f"<td>{esc(s['ngay_do'])}</td><td>{esc(tuoi)}</td><td>{esc(s['nguon'])}</td><td>{esc(s['ghi_chu'])}</td></tr>")
        a("</table>")
    a("</section>")
    # {{CHU}}
    so_ah = len(d["chu"]) + len(d["chu_phong"]) if d["chu"] is not None else "?"
    a(f"<section><h2>🔴 {_PH_CHU} cần bấm ({so_ah})</h2><p class='nho'>{esc(tom_tat_toi_chu(d))}</p>")
    if d["chu"] is None:
        a(f"<p>{esc(cc('so_chung', 'KHÔNG ĐO ĐƯỢC: so-chung.md đọc lỗi'))}</p>")
    elif not d["chu"] and not d["chu_phong"]:
        a("<p>Không còn việc nào chờ " + _PH_CHU + ". 🎉</p>")
    else:
        a("<ul>" + "".join(li_viec(it) for it in (d["chu"] + d["chu_phong"])) + "</ul>")
    a("</section>")
    # Đầu ra chưa nghiệm thu
    a(f"<section><h2>📦 Đầu ra chưa kiểm định ({dem_dau_ra(d)})</h2>")
    if d["nop_mo"] is None:
        a("<p><b>Hộp nộp bài: KHÔNG ĐO ĐƯỢC</b> — <code>phong/_giao-viec/NOP-BAI.csv</code> thiếu hoặc đọc lỗi</p>")
    else:
        a(f"<h3>Hộp nộp bài <span class='nho'>(nguồn chính, {len(d['nop_mo'])} dòng chưa có nhật ký 8b trỏ tới)</span></h3><ul>")
        for x in reversed(d["nop_mo"]):
            a(f"<li>{md_inline(fmt_nop_bai(x))}</li>")
        a("</ul>")
    a(f"<h3>Lưới quét phụ</h3><p class='nho'>Chưa nộp hộp, file sửa trong {NGAY_DAU_RA} ngày gần nhất. Đo bằng ngày sửa file.</p>")
    if thong_bao_luoi_do(d):
        a(f"<p class='ton'>⚠️ {esc(thong_bao_luoi_do(d))}</p>")
    for r in d["dau_ra"]:
        if r["muc"] is None:
            a(f"<p><b>{esc(r['ten'])}: KHÔNG ĐO ĐƯỢC</b></p>")
        elif r.get("do_dang") and not r["muc"]:
            a(f"<p class='nho'>{esc(r['ten'])}: chưa quét tới hoặc quét dở, không kết luận.</p>")
        elif not r["muc"] and not r["ho_so"]:
            a(f"<p class='nho'>{esc(r['ten'])}: không có.</p>")
        else:
            a(f"<h3>{esc(r['ten'])} <span class='nho'>(cửa sổ: {esc(r['moc'])})</span></h3><ul>")
            for x in r["muc"]:
                so = f" · {x['so_file']} file" if x["loai"] == "thu_muc" else ""
                dau = f"<br><span class='nho'>{md_inline(x['dong_dau'])}</span>" if x["dong_dau"] else ""
                a(f"<li>{esc(ngay_gio(x['m']))} · <code>{esc(x['duong_dan'])}</code>{so}{dau}</li>")
            if r["ho_so"]:
                a(f"<li>🔒 {r['ho_so']} hồ sơ khách có file đổi sau mốc (không in tên, không mở)</li>")
            a("</ul>")
    a("</section>")
    # Mốc hạn
    a("<section><h2>⏰ Mốc hạn sắp tới</h2><ul>")
    if d["moc_han"]:
        for ng, ds in d["moc_han"]:
            a(f"<li><b>{ng:%d/%m/%Y}</b> (còn {(ng - HOM_NAY.date()).days}n): {md_inline(cat_ngan(' ‖ '.join(dict.fromkeys(ds)), 260))}</li>")
    else:
        a("<li>Không có mốc tương lai trong việc mở.</li>")
    a("</ul></section>")
    # Giữa phòng
    a(f"<section><details><summary><b>🔁 Việc mở khác — giữa phòng ban / tới AI Agent điều phối ({len(d['giua_phong']) if d['giua_phong'] is not None else '?'})</b> — bấm để mở</summary><ul>")
    if d["giua_phong"]:
        for it in d["giua_phong"]:
            a(li_viec(it, 260))
    a("</ul></details></section>")
    # Phòng
    a(f"<section><h2>🏢 Phòng ({len(d['phong'])})</h2><div class='grid'>")
    for p in d["phong"]:
        a(f"<div><h3>{esc(p['ten'])}" + (f" — {esc(p['quan_ly'])}" if p["quan_ly"] not in ("", "—", "?") else "") + "</h3><ul>")
        a(f"<li>Hoạt động cuối: {esc(p['hoat_dong_cuoi'])}</li>")
        for ln in p.get("ho_so_nap", []):
            a(f"<li>📂 {md_inline(ln)}</li>")
        if p["so_loi"]:
            a(f"<li><b>KHÔNG ĐO ĐƯỢC:</b> {esc(p['so_loi'])}</li>")
        else:
            if p["la_ban"] is None:
                a("<li>🧭 <b>KHÔNG ĐO ĐƯỢC:</b> không thấy mục 🧭 PHÒNG ĐANG LÀM GÌ</li>")
            else:
                for ln in p["la_ban"]:
                    a(f"<li>🧭 {md_inline(re.sub(r'^- ', '', ln))}</li>")
                if p["la_ban_bo"]:
                    a(f"<li class='nho'>⚠️ 🧭 dài hơn luật {TRAN_LA_BAN} dòng (8b.1) {p['la_ban_bo']} dòng: AI Agent điều phối viết gọn lại</li>")
            if p["viec_mo"] is None:
                a("<li>Việc mở của phòng: <b>KHÔNG ĐO ĐƯỢC:</b> không thấy mục 📌 VIỆC CÒN MỞ (sổ lệch khuôn?)</li></ul>")
            else:
                a(f"<li>Việc mở của phòng: <b>{len(p['viec_mo'])}</b></li></ul>")
            if p["viec_mo"]:
                a(f"<details><summary>Việc mở ({len(p['viec_mo'])})</summary><ul>" +
                  "".join(li_viec(it, 300) for it in p["viec_mo"]) + "</ul></details>")
            nk = p["nhat_ky"][:3]
            if nk:
                a("<details><summary>Nhật ký mới nhất</summary><ul>")
                for k in nk:
                    a(f"<li>[{esc(k['ngay'])}] {md_inline(k['tieu_de'])}"
                      + (f" → <code>{esc(k['dau_ra'])}</code>" if k.get("dau_ra") else "")
                      + (f"<br><span class='nho'>Không đạt: {md_inline(cat_ngan(k['khong_dat'], 220))}</span>" if k["khong_dat"] else "")
                      + (f"<br><span class='nho'>Việc đẻ ra: {md_inline(cat_ngan(k['viec_de_ra'], 220))}</span>" if k["viec_de_ra"] else "")
                      + "</li>")
                a("</ul></details>")
            a("<ul>")
        a(f"<li class='nho'>Chi tiết: <code>{esc(p['so_rel'])}</code> · luật phòng: <code>{esc(os.path.dirname(p['so_rel']))}/AGENTS.md</code></li></ul></div>")
    a("</div></section>")
    # Kênh YouTube (D5) — BH8: phòng youtube vắng mặt => cắt cả mục (vết h[_yt:])
    _yt = len(h)
    kenh = d["kenh_yt"] or {"canh_bao": [], "bang": [], "chu_bang": "", "dang_chay": [], "tay_nguoi": []}
    a("<section><h2>📺 Kênh YouTube</h2>")
    if kenh["canh_bao"]:
        a(f"<p class='ton'>⚠️ Sổ kênh thiếu hoặc lệch khuôn: {md_inline(' · '.join(kenh['canh_bao']))}</p>")
    if kenh["bang"]:
        if kenh["chu_bang"]:
            a(f"<p>{md_inline(kenh['chu_bang'])}</p>")
        a("<table><tr>" + "".join(f"<th>{esc(chu)}</th>" for _, chu, _ in COT_KENH) + "</tr>")
        for hang in kenh["bang"]:
            a("<tr>" + "".join(f"<td>{md_inline(cat_giu_dau(hang[k], TRAN_O_KENH))}</td>" for k, _, _ in COT_KENH) + "</tr>")
        a("</table>")
    for tieu_de, ds in (("Đang chạy (mục A)", kenh["dang_chay"]), ("Tay người còn mở (mục E)", kenh["tay_nguoi"])):
        if ds:
            a(f"<h3>{esc(tieu_de)}</h3><ul>" + "".join(f"<li>{md_inline(cat_giu_dau(x, 300))}</li>" for x in ds) + "</ul>")
    a(f"<p class='nho'>{md_inline(DONG_SO_KENH)}</p></section>")
    if not co_phong("youtube"):
        del h[_yt:]
    # Nhịp
    a("<section><h2>💓 Nhịp tác vụ</h2><ul>")
    if d["nhip"]:
        for phong, (gio, nd) in sorted(d["nhip"].items()):
            a(f"<li><b>{esc(phong)}</b>: {esc(gio)} — {md_inline(nd)}</li>")
    else:
        a(f"<li>{esc(cc('nhip', 'KHÔNG ĐO ĐƯỢC hoặc chưa có dòng nhịp nào.'))}</li>")
    a("</ul></section>")
    # Thợ + khách + social
    a("<section><h2>🧑‍🔧 Nhật ký AI Agent chuyên môn</h2>")
    if d["tho"] is None:
        a(f"<p>{esc(cc('tho', 'KHÔNG ĐO ĐƯỢC: nhat-ky.tsv đọc lỗi'))}</p>")
    else:
        t = d["tho"]
        tl = f"{t['dat_lan_dau']}/{t['tong']} ({t['dat_lan_dau']*100//t['tong']}%)" if t["tong"] else "0/0"
        a(f"<p>Tổng <b>{t['tong']}</b> việc · đạt ngay lần đầu: <b>{tl}</b></p><table><tr><th>Tháng</th><th>Số việc</th><th>Đạt lần đầu</th></tr>")
        for thang, (n, n1) in sorted(t["theo_thang"].items()):
            a(f"<tr><td>{esc(thang)}</td><td>{n}</td><td>{n1}/{n}</td></tr>")
        a("</table>")
    a("</section>")
    _kh = len(h)   # BH8: phòng khach-hang vắng mặt => cắt mục
    a("<section><h2>🧑‍💼 Khách</h2>")
    if d["khach"] is None:
        a(f"<p>{esc(cc('khach', 'KHÔNG ĐO ĐƯỢC: THEO-DOI-KHACH.xlsx đọc lỗi'))}</p>")
    else:
        k = d["khach"]
        a(f"<p>Sổ KHACH: <b>{len(k['khach'])}</b> khách · LUOT_HOI: {k['luot_hoi']} dòng</p><ul>")
        for r in k["khach"]:
            a(f"<li>{esc(r['ma'])} · {esc(r['giai_doan'])} · liên hệ đầu {esc(r['ngay_dau'])} · hẹn {esc(r['hen_tiep'])} · kế: {esc(r['viec_ke'])}</li>")
        a("</ul>")
    a("</section>")
    if not co_phong("khach-hang"):
        del h[_kh:]
    a("<section><h2>📱 Kênh social</h2>")
    if d["social"] is None:
        a(f"<p>{esc(cc('social', 'KHÔNG ĐO ĐƯỢC: LICH-DANG-SOCIAL.xlsx đọc lỗi'))}</p>")
    else:
        s = d["social"]
        a(f"<p class='nho'>Bản đang dùng: <code>{esc(os.path.relpath(s['file'], d['goc']))}</code> — {esc(s['ly_do'])}</p>")
        a(f"<p>Tuần gần nhất: <b>{esc(s['tuan'])}</b></p><ul>")
        for t in s["tom_tat"]:
            a(f"<li>{md_inline(t)}</li>")
        qc = s["qc"]
        a(f"<li>TikTok: chạy QC <b>{qc['co_bai']}</b> bài · không QC {qc['khong']} · chưa rõ {qc['chua_ro']}"
          + (f" — loại chạy Ads: {esc(', '.join(qc['co']))}" if qc["co"] else " — chưa ghi nhận bài chạy Ads.") + "</li>")
        a("</ul>")
    a("</section>")
    # Push
    _pu = len(h)   # BH8: phòng web vắng mặt => cắt mục
    a("<section><h2>🚀 Site chờ Push</h2>")
    if d["push"] is None:
        a(f"<p>{esc(cc('push', 'KHÔNG ĐO ĐƯỢC: xem nguồn lỗi đầu trang'))}</p>")
    else:
        pu = d["push"]
        tong = len(pu["khac"]) + len(pu["chi_goc"]) + len(pu["chi_clone"])
        a(f"<p>Khác nội dung: <b>{len(pu['khac'])}</b> · chỉ ở gốc: <b>{len(pu['chi_goc'])}</b> · chỉ ở clone: <b>{len(pu['chi_clone'])}</b>"
          f" <span class='nho'>· cache: {pu['cache_trung']} trùng, so lại {pu['cache_so_lai']}</span></p><ul>")
        for rel in (pu["khac"] + pu["chi_goc"] + pu["chi_clone"])[:15]:
            nhan = "khác" if rel in pu["khac"] else ("chỉ gốc" if rel in pu["chi_goc"] else "chỉ clone")
            a(f"<li>[{nhan}] <code>{esc(rel)}</code></li>")
        if tong > 15:
            a(f"<li class='nho'>… và {tong - 15} file nữa</li>")
        a("</ul>")
    a("</section>")
    if not co_phong("web"):
        del h[_pu:]
    # Bản đồ
    a("<section><h2>🗺️ Bản đồ file</h2><ul>")
    for dong in [
        ("Luật gốc", "AGENTS.md"), ("Luật phòng", "phong/AGENTS.md"), ("Luật khách", "phong/khach-hang/AGENTS.md"),
        ("Số sống", "dieu-phoi/SO-SONG.csv"), ("Giao việc", "dieu-phoi/giao-viec/"),
        ("Sổ chung", "dieu-phoi/so-chung.md"), ("Lệnh + agent con", ".claude/"),
        ("Theo dõi khách (tuỳ chọn)", "phong/khach-hang/theo-doi/THEO-DOI-KHACH.xlsx"),
        ("Chatbot", "phong/khach-hang/chatbot/"), ("Nguồn ngoài", "phong/seo-geo/nguon-ngoai/"),
    ]:
        if bo_phan_vang(dong[1]):   # BH8: bỏ con trỏ tới phòng không có
            a(f"<li>{esc(dong[0])}: <code>{esc(dong[1])}</code></li>")
    a("</ul></section>")
    a(f"<p class='nho' style='text-align:center'>Bảng do script sinh từ nguồn · {esc(d['gio'])}</p></main></body></html>")
    return che_ca_nhan("".join(h))


# ---------- main ----------

def la_goc(c):
    return os.path.isfile(os.path.join(c, "AGENTS.md")) and os.path.isdir(os.path.join(c, "dieu-phoi"))


def do_goc_mac_dinh():
    """Khung 1.2b: đi ngược từ chỗ đặt script, rồi từ thư mục đang đứng, tới thư mục có AGENTS.md + dieu-phoi/.
    ⛔ Không cứng ổ đĩa / đường dẫn máy."""
    for bat_dau in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        c = os.path.abspath(bat_dau)
        while True:
            if la_goc(c):
                return c
            cha = os.path.dirname(c)
            if cha == c:
                break
            c = cha
    return None


def do_clone_mac_dinh():
    """Clone đẩy GitHub là tuỳ chọn (khung không bắt buộc git): chỉ dùng khi truyền --clone hoặc đặt biến KHUNG_CLONE."""
    c = os.environ.get("KHUNG_CLONE", "")
    return c if c and os.path.isdir(c) else None


def thu_thap(goc, clone, giay_quet=None):
    """Đọc mọi nguồn, trả về dict dữ liệu cho render. giay_quet: ngân sách lưới quét (None = quét hết)."""
    loi = []
    nap_ten_ho_so(goc)
    nap_co_san(goc)
    CO_PHONG.clear()
    CO_PHONG.update(x for x in os.listdir(os.path.join(goc, "phong")) if os.path.isdir(os.path.join(goc, "phong", x)))
    tao_co_san_lan_dau(goc, loi)
    if clone and not os.path.isdir(os.path.join(clone, "xuong-web")):
        loi.append(f"clone {clone} thiếu xuong-web — không đoán, mục Push sẽ báo KHÔNG ĐO ĐƯỢC")

    # --- đọc nguồn ---
    with do("sổ chung + việc mở"):
        sc = doc_so_chung(goc, loi)
    viec_chung = sc["viec"] if sc else None
    nk_dieu_phoi = sc["nk_dieu_phoi"] if sc else None
    if viec_chung is None:
        chu = giua_phong = None
        moc_han = []
    else:
        chu = [it for it in viec_chung if _PH_CHU in it["toi"]]
        giua_phong = [it for it in viec_chung if _PH_CHU not in it["toi"]]
        chu.sort(key=lambda it: (MUC_THU.get(it["muc"], 3), -(it["ton"] or 0)))
        giua_phong.sort(key=lambda it: (MUC_THU.get(it["muc"], 3), -(it["ton"] or 0)))
        moc_han = doc_moc_han(viec_chung)

    ql = doc_quan_ly(goc, loi)
    phong = []
    with do("sổ phòng"):
        for key, ten, so_rel in ds_phong(goc):
            so = doc_so_phong(goc, so_rel, loi)
            q = ql.get(key, {"quan_ly": "?"})
            la_ban, la_ban_bo = (so["la_ban"], so["la_ban_bo"]) if so else (None, 0)
            if so is None:
                hd_cuoi, so_loi = "KHÔNG ĐO ĐƯỢC", "đọc lỗi (xem đầu bảng)"
                viec_mo, nhat_ky = [], []
            else:
                so_loi = ""
                if so["viec_mo"] is None:
                    viec_mo = None
                else:
                    viec_mo = sorted(so["viec_mo"], key=lambda it: (MUC_THU.get(it["muc"], 3), it["ngay"]))
                nhat_ky = so["nhat_ky"]
                if nhat_ky:
                    try:
                        cuoi = date(*[int(x) for x in nhat_ky[0]["ngay"].split("-")])
                        im = (HOM_NAY.date() - cuoi).days
                        hd_cuoi = f"{nhat_ky[0]['ngay']} ({im} ngày trước)" + (" ⚠️ im > 14 ngày" if im > 14 else "")
                    except ValueError:
                        hd_cuoi = nhat_ky[0]["ngay"]
                else:
                    hd_cuoi = "chưa có nhật ký (sổ mới / khuôn trống)"
            moi = nhat_ky[0] if nhat_ky else None
            phong.append({"key": key, "ten": ten, "so_rel": so_rel,
                          "quan_ly": q["quan_ly"], "la_ban": la_ban, "la_ban_bo": la_ban_bo,
                          "hoat_dong_cuoi": hd_cuoi, "so_loi": so_loi,
                          "viec_mo": viec_mo, "nhat_ky": nhat_ky,
                          "ho_so_nap": doc_ho_so_nap(goc, key),
                          "nhat_ky_moi": f"{moi['ngay']} {moi['nhan']}".strip() if moi else ""})

    # dòng TỚI {{CHU}} nằm trong sổ phòng (không có ở sổ chung) cũng phải lên đầu bảng
    chu_phong = []
    for p in phong:
        for it in p["viec_mo"] or []:
            if _PH_CHU in it["toi"]:
                chu_phong.append(dict(it, phong=p["ten"]))

    with do("hộp nộp bài"):
        cac_nop = doc_nop_bai(goc, loi)
        nop_mo = None if cac_nop is None else loc_chua_nghiem_thu(cac_nop, gom_tham_chieu(phong, nk_dieu_phoi))
    han = HanGio(giay_quet)
    with do("lưới quét phụ"):
        dau_ra = doc_dau_ra(goc, phong, loi, nk_dieu_phoi, cac_nop, han)
    with do("nhịp tim"):
        nhip = doc_nhip(goc, loi)
    with do("nhật ký thợ"):
        tho = doc_tho(goc, loi)
    with do("xlsx khách"):
        khach = doc_khach(goc, loi) if co_phong("khach-hang") else None
    with do("xlsx social"):
        social = doc_social(goc, loi)
    with do("SO-SONG.csv"):
        so_song = doc_so_song(goc, loi)
    with do("sổ kênh YouTube"):
        kenh_yt = doc_kenh_yt(goc, loi) if co_phong("youtube") else None

    d = {
        "gio": HOM_NAY.strftime("%Y-%m-%d %H:%M") + " VN",
        "loi": loi, "goc": goc,
        "so_song": so_song,
        "chu": chu, "chu_phong": chu_phong,
        "giua_phong": giua_phong, "moc_han": moc_han,
        "nop_mo": nop_mo,
        "dau_ra": dau_ra,
        "luoi": {"do_dang": han.da_het, "giay": giay_quet or 0},
        "phong": phong,
        "kenh_yt": kenh_yt,
        "nhip": nhip,
        "tho": tho,
        "khach": khach,
        "social": social,
        "push": so_sanh_push(goc, clone, loi) if co_phong("web") else None,
    }
    d["loi"], d["chua_co"] = tach_chua_co(loi)  # 1.2b: thiếu file ≠ lỗi
    for p in d["phong"]:
        if p["so_loi"] and any(p["so_rel"] in x for x in d["chua_co"]):
            p["so_loi"], p["hoat_dong_cuoi"] = "chưa có `so.md` — chép khuôn sổ vào", "chưa có sổ"
    return d


# ---------- 1.2b: "chưa có" (khuôn trống / tính năng tuỳ chọn) tách khỏi lỗi thật ----------
MAU_CHUA_CO = [  # (mẫu trên dòng lỗi, khoá, mô tả cho người đọc)
    (r"^so-chung\.md: \[Errno 2\]", "so_chung", "sổ chung `dieu-phoi/so-chung.md`"),
    (r"^so-chung\.md: không thấy mục ## NHẬT KÝ ĐIỀU PHỐI", "nk_dieu_phoi", "mục NHẬT KÝ ĐIỀU PHỐI trong sổ chung"),
    (r"^(phong/[\w-]+/so\.md): \[Errno 2\]", "so_phong", None),
    (r"^_nhip-tim\.md: \[Errno 2\]", "nhip", "nhịp tác vụ định kỳ (khung không dùng tác vụ định kỳ)"),
    (r"^nhat-ky\.tsv AI Agent chuyên môn: \[Errno 2\]", "tho", "nhật ký chấm AI Agent chuyên môn `dieu-phoi/tho-claude-code/nhat-ky.tsv` (tuỳ chọn)"),
    (r"^THEO-DOI-KHACH\.xlsx: \[Errno 2\]", "khach", "sổ theo dõi khách `phong/khach-hang/theo-doi/THEO-DOI-KHACH.xlsx` (tuỳ chọn)"),
    (r"^LICH-DANG-SOCIAL\.xlsx: không thấy bản nào", "social", "lịch đăng social `LICH-DANG-SOCIAL.xlsx` (tuỳ chọn)"),
    (r"^SO-SONG\.csv: (?:\[Errno 2\]|file không có dòng số nào)", "so_song", "số sống — `dieu-phoi/SO-SONG.csv` mới có dòng tiêu đề"),
    (r"^NOP-BAI\.csv: \[Errno 2\]", "nop_bai", "hộp nộp bài `dieu-phoi/giao-viec/NOP-BAI.csv`"),
    (r"^sổ kênh YouTube: không có file sổ kênh", "kenh_yt", "sổ kênh YouTube riêng (tuỳ chọn — phòng YouTube dùng `so.md`)"),
    (r"^site chờ Push: không tìm thấy clone", "push", "so byte với clone GitHub (tuỳ chọn — truyền --clone)"),
    (r"^co-san\.tsv: lập lần đầu", "co_san", "danh sách tệp có sẵn `dieu-phoi/bang-dieu-khien/co-san.tsv` — vừa lập lần đầu tại máy"),
]
CHUA_CO = {}


def tach_chua_co(loi):
    that, chua = [], []
    CHUA_CO.clear()
    for x in loi:
        for mau, khoa, mo_ta in MAU_CHUA_CO:
            m = re.match(mau, x)
            if m:
                ten = mo_ta or f"`{m.group(1)}`"
                CHUA_CO[khoa] = ten
                chua.append(ten)
                break
        else:
            that.append(x)
    return that, chua


def cc(khoa, mac_dinh):
    """Câu hiển thị cho nguồn None: 'chưa có …' nếu thiếu file, ngược lại giữ câu KHÔNG ĐO ĐƯỢC cũ."""
    return f"⬜ chưa có — {CHUA_CO[khoa]}" if khoa in CHUA_CO else mac_dinh


def main():
    ap = argparse.ArgumentParser(description="Sinh BANG-DIEU-KHIEN.md + .html từ sổ của doanh nghiệp (chỉ đọc nguồn)")
    ap.add_argument("--goc", default=None, help="thư mục gốc khung (mặc định tự dò)")
    ap.add_argument("--clone", default=None, help="thư mục clone GitHub để so byte xuong-web (tuỳ chọn; hoặc biến KHUNG_CLONE)")
    ap.add_argument("--chi-md", action="store_true", help="chỉ sinh .md, bỏ .html")
    ap.add_argument("--quet-day-du", action="store_true",
                    help=f"ép quét hết lưới phụ (Linux mặc định dừng sau {NGAN_SACH_QUET_LINUX} s, Windows luôn quét hết)")
    ap.add_argument("--ngan-sach-quet", type=float, default=None, metavar="GIAY",
                    help="đặt ngân sách lưới quét, kể cả trên Windows (dùng để thử)")
    ap.add_argument("--so-do", action="store_true",
                    help="(vòng 3 · G3) chỉ in sơ đồ hệ thống Mermaid: phòng đang bật (ô phong_tat) + quy trình chạy được — so_do.py")
    args = ap.parse_args()
    if args.so_do:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import so_do
        return so_do.main(["--md"] + (["--goc", args.goc] if args.goc else []))

    goc = args.goc or do_goc_mac_dinh()
    if not goc or not la_goc(goc):
        print("LỖI: không tìm thấy gốc khung (thư mục có AGENTS.md + dieu-phoi/) — chạy từ trong khung hoặc truyền --goc", file=sys.stderr)
        return 2
    clone = args.clone if args.clone is not None else do_clone_mac_dinh()
    t0 = time.perf_counter()
    d = thu_thap(goc, clone, ngan_sach_quet(args.quet_day_du, args.ngan_sach_quet))
    try:   # BH15: MO.bat (cong-cu/phu-thuoc/yeu_cau_may.py --mo) ghi mã món máy còn thiếu — đọc lại, không dò lại
        d["may_thieu"] = open(os.path.join(goc, "_tam", "yeu-cau-may.txt"), encoding="utf-8").read().strip()
    except OSError:
        d["may_thieu"] = ""
    d["ho_so"] = trang_thai_ho_so(goc)
    d["ban_va"] = ban_va_moi(goc)
    THOI_GIAN["thu thập nguồn (tổng)"] = time.perf_counter() - t0
    loi = d["loi"]

    # --- sinh .md trong ngân sách (chừa 200 byte cho dòng báo cỡ chèn sau) ---
    tran = NGAN_SACH_MD - 200
    muc_cat = 0
    md = render_md(d, muc_cat)
    while len(md.encode("utf-8")) > tran and muc_cat < len(MUC_CAT) - 1:
        muc_cat += 1
        md = render_md(d, muc_cat)
    co_md = len(md.encode("utf-8"))
    vuot = co_md > tran
    md = md.replace("> Sinh tự động lúc",
                    f"> Cỡ bảng: {co_md/1024:.1f} KB / trần {TRAN_CHU}"
                    + (f" · đã tự cắt mức {muc_cat}" if muc_cat else "")
                    + (" · ⚠️ VƯỢT TRẦN: phần không được cắt đã quá lớn" if vuot else "")
                    + "\n> Sinh tự động lúc", 1)

    ten = ten_that(goc)
    md = dien_ten(md, ten)
    ra_md = os.path.join(goc, "dieu-phoi", "BANG-DIEU-KHIEN.md")
    ghi_nguyen_tu(ra_md, md)
    print(f"Đã ghi {ra_md} ({co_md/1024:.1f} KB/{TRAN_CHU}, cắt mức {muc_cat}, đầu ra chưa kiểm định = {dem_dau_ra(d)})")
    if vuot:
        print(f"⚠️ .md vượt trần {TRAN_CHU} dù đã cắt hết mức: phần Số sống/{_PH_CHU}/Đầu ra/🧭 quá lớn", file=sys.stderr)
    if thong_bao_luoi_do(d):
        print(f"⚠️ {thong_bao_luoi_do(d)}")

    if not args.chi_md:
        ra_html = os.path.join(goc, "dieu-phoi", "BANG-DIEU-KHIEN.html")
        ghi_nguyen_tu(ra_html, dien_ten(render_html(d), ten, html=True))
        print(f"Đã ghi {ra_html} ({os.path.getsize(ra_html)/1024:.1f} KB)")

    # D4 mục 1: in thời gian từng phần cuối lệnh — lần sau biết chỗ chậm
    tg = " · ".join(f"{k} {v*1000:.0f} ms" for k, v in
                    sorted(THOI_GIAN.items(), key=lambda x: -x[1]))
    print(f"⏱ Thời gian từng phần: {tg} · tổng {time.perf_counter() - t0:.2f} s")

    if loi:
        print(f"⚠️ {len(loi)} nguồn lỗi: " + " | ".join(loi))
    if d.get("chua_co"):
        print(f"⬜ {len(d['chua_co'])} nguồn chưa có (khuôn trống/tuỳ chọn, không phải lỗi): " + " | ".join(d["chua_co"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Máy kiểm hồ sơ nạp phòng (NAP-PHONG.md) — việc NP1, 11/11/2026.

Chạy:
    Windows:  py -B dieu-phoi/nap-phong/kiem_nap_phong.py
    macOS/Linux: python3 -B dieu-phoi/nap-phong/kiem_nap_phong.py
Khung 1.2b (BH4): tự dò gốc (đi ngược tới thư mục có AGENTS.md + dieu-phoi/); phòng = mọi `phong/<x>/` có NAP-PHONG.md
(thứ tự quen trước); hồ sơ còn là KHUÔN TRỐNG (dòng '> Trạng thái: KHUÔN TRỐNG') ⇒ báo "⬜ chưa điền", chỉ kiểm
khung 11 mục, KHÔNG tính lỗi. Thiếu hẳn file hồ sơ ⇒ lỗi "chưa có hồ sơ".
Tuỳ chọn:
    --goc <thư mục gốc dự án>   (mặc định: tự dò từ chỗ đặt script, rồi thư mục đang đứng)
    --mang noi-dung-social,youtube      (chỉ kiểm vài mảng)
    --ten-cam "tên 1;tên 2"     (thêm tên khách thật cần chặn — KHÔNG ghi tên vào file nào trong phong/)
                                 cũng đọc được từ biến môi trường NAP_PHONG_TEN_CAM
    --chi-tiet                  (in từng lỗi/cảnh báo của mọi mảng)

Chỉ dùng thư viện chuẩn. Không ghi file nào. Mã thoát 1 nếu có LỖI (cảnh báo không tính).
"""
import argparse
import glob
import os
import re
import sys
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

VN = timezone(timedelta(hours=7))

# slug · tên hiển thị · đường dẫn hồ sơ (tương đối gốc) · trần KB · thư mục mảng (để dò tên file trần)
MANG_QUEN = [  # (slug, tên, trần KB) — 1.2b: YouTube là phòng riêng; Khởi Tạo, Văn phòng là phòng mới
    ("noi-dung-social", "📣 Nội dung & Social", 25), ("khach-hang", "🧑‍💼 Khách hàng", 25), ("pheu", "🍬 Phễu", 25),
    ("web", "🏗️ Web", 25), ("seo-geo", "🧭 SEO/GEO", 25), ("video", "🎬 Video", 30), ("youtube", "📺 YouTube", 30),
    ("khoi-tao", "🧰 Khởi Tạo", 25), ("van-phong", "🗂️ Văn phòng", 25),
]
KHUON_TRONG = "> Trạng thái: KHUÔN TRỐNG"


def ds_mang(goc):
    """[(slug, tên, hồ sơ, trần KB, thư mục mảng)] — phòng quen có thư mục + phòng lạ có NAP-PHONG.md."""
    quen = {s for s, _, _ in MANG_QUEN}
    out = [(s, t, f"phong/{s}/NAP-PHONG.md", kb, f"phong/{s}") for s, t, kb in MANG_QUEN
           if os.path.isdir(os.path.join(goc, "phong", s))]
    try:
        la = sorted(x for x in os.listdir(os.path.join(goc, "phong"))
                    if x not in quen and not x.startswith(("_", ".")) and os.path.isfile(os.path.join(goc, "phong", x, "NAP-PHONG.md")))
    except OSError:
        la = []
    return out + [(s, s, f"phong/{s}/NAP-PHONG.md", 25, f"phong/{s}") for s in la]
SAN_KB = 12

# 11 tiêu đề bắt buộc: (số, tiền tố phải khớp đầu dòng)
TIEU_DE = [
    (1, "## 1. 🎯 Mảng này để làm gì"),
    (2, "## 2. 🧭 Đang ở đâu (tính tới"),
    (3, "## 3. ⚖️ Quyết định còn hiệu lực của chủ"),   # BH16: luật không mang chữ khuôn trần (kiem_khuon.py)
    (4, "## 4. 📜 Luật cứng của mảng"),
    (5, "## 5. 🔧 Cách làm việc + công cụ"),
    (6, "## 6. 📌 Việc đang mở + đầu ra chưa nghiệm thu"),
    (7, "## 7. 💰 Số liệu của mảng"),
    (8, "## 8. 🗂️ Bản đồ file"),
    (9, "## 9. 🎓 Bài học đắt nhất"),
    (10, "## 10. 🔗 Liên quan mảng khác"),
    (11, "## 11. ⚠️ Mâu thuẫn & chỗ chưa rõ"),
]

RE_CAP_NHAT = re.compile(r"^>\s*Cập nhật:\s*(\d{4}-\d{2}-\d{2})(?:[ T](\d{1,2}):(\d{2}))?", re.M)
RE_NGUON_DOC = re.compile(r"^>\s*Nguồn đã đọc lần này[^:\n]*:(.*)$", re.M)
RE_NGUON = re.compile(r"\(nguồn:\s*([^)]*)\)")
DUOI_FILE = (".md", ".csv", ".xlsx", ".json", ".py", ".bat", ".txt", ".tsv", ".html", ".yml",
             ".yaml", ".js", ".css", ".ps1", ".sh", ".pdf", ".png", ".jpg", ".mp4", ".env.example")

# ⛔ thông tin cá nhân — cùng mẫu với sinh_bang.py (bảng điều khiển)
RE_SDT = re.compile(r"(?<![\w.,/-])(?:\+?84[ .-]?|0)[35789](?:[ .-]?\d){8}(?![\w-])")
RE_SDT_RONG = re.compile(r"(?<![\w.,/:-])0\d{9,10}(?![\w-])")  # 10–11 số liền bắt đầu 0
RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
EMAIL_NOI_BO = ("{{EMAIL}}", "{{EMAIL}}")  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
RE_STK = re.compile(r"(?i)(?:\bstk\b|số tài khoản|so tai khoan|account number)\D{0,20}\d[\d .-]{5,}")
RE_SO_DAI = re.compile(r"(?<![\w.,/-])\d{12,19}(?![\w-])")
RE_TIEN = re.compile(r"\d{1,3}(?:[.,]\d{3})+ ?(?:đ|VNĐ|VND)(?!\w)|\d+(?:[.,]\d+)? ?USD\b")
RE_KHOA = re.compile(r"(?i)(?:sk-[A-Za-z0-9_-]{16,}|AIza[0-9A-Za-z_-]{20,}|ghp_[A-Za-z0-9]{20,}|"
                     r"(?:api[_-]?key|password|mật khẩu)\s*[:=]\s*\S{6,})")


def bo_dau(s):
    ra = []
    for ch in s:
        c = "d" if ch in "đĐ" else unicodedata.normalize("NFD", ch)[0]
        ra.append(c.lower())
    return "".join(ra)


def la_goc(g):
    return os.path.isfile(os.path.join(g, "AGENTS.md")) and os.path.isdir(os.path.join(g, "dieu-phoi"))


def do_goc(goc_tham_so):
    """1.2b: --goc nếu có; không thì đi ngược từ chỗ đặt script, rồi từ thư mục đang đứng. ⛔ cứng ổ đĩa."""
    if goc_tham_so:
        if la_goc(goc_tham_so):
            return os.path.abspath(goc_tham_so)
        sys.exit(f"--goc {goc_tham_so}: không phải gốc khung (cần AGENTS.md + dieu-phoi/)")
    for bat_dau in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        g = os.path.abspath(bat_dau)
        while True:
            if la_goc(g):
                return g
            cha = os.path.dirname(g)
            if cha == g:
                break
            g = cha
    sys.exit("Không dò được gốc khung — chạy từ trong khung hoặc truyền --goc <thư mục có AGENTS.md + dieu-phoi/>")


# ---------- tên khách thật: đọc cột "Tên shop" trong THEO-DOI-KHACH.xlsx (thư viện chuẩn) ----------

def doc_xlsx_sheet_dau(path):
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as z:
        chuoi = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
                chuoi.append("".join(t.text or "" for t in si.iter(
                    "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t")))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        sheet = wb.find("m:sheets/m:sheet", ns)
        rid = sheet.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
        dich = None
        for r in rels:
            if r.get("Id") == rid:
                dich = r.get("Target")
        dich = dich.lstrip("/")
        if not dich.startswith("xl/"):
            dich = "xl/" + dich
        root = ET.fromstring(z.read(dich))
        dong = []
        for row in root.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row"):
            o = {}
            for c in row.findall("m:c", ns):
                ref = re.match(r"([A-Z]+)", c.get("r", "A")).group(1)
                v = c.find("m:v", ns)
                t = c.get("t")
                if t == "s" and v is not None:
                    val = chuoi[int(v.text)]
                elif t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(
                        "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"))
                else:
                    val = v.text if v is not None else ""
                o[ref] = val or ""
            dong.append(o)
        return dong


def nap_ten_cam(goc, them):
    ten = set()
    canh_bao = []
    p = os.path.join(goc, "phong", "khach-hang", "theo-doi", "THEO-DOI-KHACH.xlsx")
    if not os.path.isfile(p):  # 1.2b: sổ khách là tuỳ chọn — thiếu thì báo "chưa có", không phải lỗi
        p = None
    try:
        dong = doc_xlsx_sheet_dau(p) if p else []
        if dong:
            dau = dong[0]
            cot = [k for k, v in dau.items() if bo_dau(v).strip().startswith("ten shop")]
            for d in dong[1:]:
                for k in cot:
                    v = (d.get(k) or "").strip()
                    if len(v) >= 3:
                        ten.add(v)
        tu_xlsx = len(ten)
    except Exception as e:  # noqa: BLE001
        canh_bao.append(f"THEO-DOI-KHACH.xlsx đọc lỗi: {e}")
        tu_xlsx = 0
    for t in (them or "").split(";"):
        t = t.strip()
        if len(t) >= 3:
            ten.add(t)
    if not ten and p is None and not os.path.isdir(os.path.join(goc, "phong", "khach-hang")):
        pass   # BH8: gói không có phòng Khách hàng ⇒ không nhắc sổ khách của phòng đó
    elif not ten and p is None:
        canh_bao.append("⬜ chưa có sổ khách `phong/khach-hang/theo-doi/THEO-DOI-KHACH.xlsx` (tuỳ chọn) ⇒ chưa có tên khách "
                        "để chặn trong hồ sơ — có khách thật thì truyền --ten-cam hoặc biến NAP_PHONG_TEN_CAM")
    elif not ten:
        canh_bao.append("THEO-DOI-KHACH.xlsx: cột 'Tên shop' trống ⇒ máy KHÔNG có tên khách để chặn "
                        "(truyền --ten-cam hoặc biến NAP_PHONG_TEN_CAM)")
    elif not tu_xlsx:
        canh_bao.append(f"cột 'Tên shop' trống — chặn {len(ten)} tên lấy từ --ten-cam/NAP_PHONG_TEN_CAM")
    return ten, canh_bao


# ---------- kiểm một hồ sơ ----------

def tach_duong_dan(cum):
    """Từ nội dung một (nguồn: …) lấy các token trông như đường dẫn."""
    ra = []
    for phan in re.split(r"\s+·\s+|;|,\s+(?=[\w`./-]+[/\\.])", cum):
        for tok in phan.split():
            t = tok.strip("`'\"*[]<>:,;")
            if not t or t.startswith("http"):
                continue
            t = t.replace("\\", "/")
            if t.lower().startswith("{{GOC}}/"):  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
                t = t[len("{{GOC}}/"):]  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
            if "<" in tok or ">" in tok or "{" in t:
                continue
            if "/" in t or t.lower().endswith(DUOI_FILE):
                if re.fullmatch(r"[\d/.-]+", t):  # ngày 05/11, 2026/11
                    continue
                ra.append(t)
    return ra


def tim_duong_dan(goc, thu_muc_mang, t, tien_to=""):
    """Trả về đường dẫn thật (hoặc None). Thử: tiền tố nhóm + t · t từ gốc · t từ thư mục mảng ·
    tên viết tắt (`viec/01` ⇒ `viec/01*`)."""
    ung = []
    if tien_to and not t.startswith(tien_to):
        ung.append(os.path.join(goc, tien_to, t))
    ung += [os.path.join(goc, t), os.path.join(goc, thu_muc_mang, t)]
    for p in ung:
        if any(ch in t for ch in "*?"):
            g = glob.glob(p)
            if g:
                return g[0]
        elif os.path.exists(p):
            return p
    for p in ung:
        if not any(ch in t for ch in "*?") and not t.endswith("/"):
            g = sorted(glob.glob(glob.escape(p) + "*"))
            if g:
                return g[0]
    return None


def ton_tai(goc, thu_muc_mang, t):
    return tim_duong_dan(goc, thu_muc_mang, t) is not None


def bo_khoi_code(s):
    """Thay nội dung khối ``` bằng dòng trống (giữ số dòng) — dòng chép nguyên từ sổ mang đuôi nguồn của sổ."""
    ra, trong = [], False
    for d in s.split("\n"):
        if d.lstrip().startswith("```"):
            trong = not trong
            ra.append("")
            continue
        ra.append("" if trong else d)
    return "\n".join(ra)


def doc_ds_nguon(chuoi):
    """`a/b/: x.md 11-05 · y/01 · | c.md` ⇒ [(tiền_tố, token)]. Nhóm cách nhau '|'; nhóm mở bằng `thư-mục/:`."""
    ra = []
    for nhom in chuoi.split("|"):
        tien_to = ""
        m = re.match(r"\s*`?([\w./-]+/)`?\s*:", nhom)
        if m:
            tien_to = m.group(1)
            nhom = nhom[m.end():]
        for t in tach_duong_dan(nhom):
            ra.append((tien_to, t))
        if tien_to and not tach_duong_dan(nhom):
            ra.append(("", tien_to))
    return ra


CO_SAN = {}   # BH8: rel -> (cỡ, sha256) từ dieu-phoi/bang-dieu-khien/co-san.tsv (tệp còn nguyên bản đóng gói)
GOC_CO_SAN = [None]


def nap_co_san(goc):
    """BH8: giải nén/chép gói làm MỌI tệp có ngày sửa mới ⇒ mọi hồ sơ nạp 'cũ hơn nguồn' giả. Tệp còn trùng byte bản đóng gói
    (co-san.tsv) thì không tính là nguồn mới. Chưa có co-san.tsv (gói vừa tải) ⇒ lập lần đầu bằng lap_co_san.py như bảng điều khiển."""
    GOC_CO_SAN[0] = goc
    p = os.path.join(goc, "dieu-phoi", "bang-dieu-khien", "co-san.tsv")
    if not os.path.isfile(p):
        lap = os.path.join(goc, "dieu-phoi", "bang-dieu-khien", "lap_co_san.py")
        if os.path.isfile(lap):
            try:
                import contextlib
                import importlib.util
                import io
                sp = importlib.util.spec_from_file_location("lap_co_san", lap)
                m = importlib.util.module_from_spec(sp)
                sp.loader.exec_module(m)
                with contextlib.redirect_stdout(io.StringIO()):
                    m.main()
            except Exception:  # noqa: BLE001
                return
    try:
        for ln in open(p, encoding="utf-8"):
            o = ln.rstrip("\r\n").split("\t")
            if len(o) == 3 and o[1].isdigit():
                CO_SAN[o[0]] = (int(o[1]), o[2])
    except OSError:
        pass


def la_co_san(full):
    goc = GOC_CO_SAN[0]
    if not goc or not CO_SAN:
        return False
    k = CO_SAN.get(os.path.relpath(full, goc).replace(os.sep, "/"))
    if not k:
        return False
    try:
        if os.path.getsize(full) != k[0]:
            return False
        import hashlib
        return hashlib.sha256(open(full, "rb").read()).hexdigest() == k[1]
    except OSError:
        return False


def moi_nhat(p, sau=2):
    """mtime mới nhất (bỏ NAP-PHONG.md, __pycache__, _to_delete, tệp còn nguyên bản đóng gói) — thư mục thì xét tới độ sâu `sau`."""
    if os.path.isfile(p):
        return (0, None) if la_co_san(p) else (os.path.getmtime(p), p)
    tot = (0, None)
    goc_sau = p.rstrip(os.sep).count(os.sep)
    for r, ds, fs in os.walk(p):
        ds[:] = [d for d in ds if d not in ("__pycache__", "_to_delete", "node_modules", ".git")]
        if r.count(os.sep) - goc_sau >= sau:
            ds[:] = []
        for f in fs:
            if f == "NAP-PHONG.md" or f.startswith("~$"):
                continue
            if la_co_san(os.path.join(r, f)):
                continue
            try:  # 12/11 Điều phối: junction node_modules có thể hiện là "file" qua ổ mạng, stat lỗi I/O ⇒ bỏ qua
                m = os.path.getmtime(os.path.join(r, f))
            except OSError:
                continue
            if m > tot[0]:
                tot = (m, os.path.join(r, f))
    return tot


def doc_diem(goc, slug):
    thu = os.path.join(goc, "_tam", "nap-phong", "thi")
    p = os.path.join(thu, f"{slug}-cham.md")
    if not os.path.isfile(p):
        return "—"
    diem = re.findall(r"(?mi)^\**ĐIỂM(?: VÒNG (\d))?\**:\s*\**(\d+)\s*/\s*12", open(p, encoding="utf-8").read())
    if not diem:
        return "?"
    return " → ".join(f"{d}/12" for _, d in diem)


def kiem(goc, slug, ten_hien, rel, tran_kb, thu_muc_mang, ten_cam):
    loi, canh = [], []
    p = os.path.join(goc, rel)
    if not os.path.isfile(p):
        return {"kb": None, "nguon": 0, "loi": ["chưa có hồ sơ"], "canh": []}
    raw = open(p, "rb").read()
    kb = len(raw) / 1024
    s = raw.decode("utf-8", errors="replace")
    dong = s.splitlines()

    # 1.2b: khuôn trống ⇒ chỉ kiểm khung (dòng đầu + 11 tiêu đề đúng thứ tự), báo "chưa điền", không tính lỗi nội dung
    if KHUON_TRONG in s:
        if not re.match(r"^# HỒ SƠ NẠP — ", s):
            loi.append("khuôn trống: dòng đầu phải là '# HỒ SƠ NẠP — <tên phòng>'")
        vt = []
        for so, tien_to in TIEU_DE:
            hit = [i for i, d in enumerate(dong) if d.startswith(tien_to)]
            if not hit:
                loi.append(f"khuôn trống: thiếu tiêu đề mục {so}")
            else:
                vt.append(hit[0])
        if vt != sorted(vt):
            loi.append("khuôn trống: 11 mục không đúng thứ tự")
        return {"kb": kb, "nguon": 0, "loi": loi, "canh": [], "chua_dien": True}

    # cỡ
    if kb < SAN_KB or kb > tran_kb:
        loi.append(f"cỡ {kb:.1f} KB ngoài ngân sách {SAN_KB}–{tran_kb} KB")

    # tiêu đề
    if not re.match(r"^# HỒ SƠ NẠP — ", s):
        loi.append("dòng đầu phải là '# HỒ SƠ NẠP — <tên mảng> (<quản lý>)'")
    vi_tri = []
    for so, tien_to in TIEU_DE:
        hit = [i for i, d in enumerate(dong) if d.startswith(tien_to)]
        if not hit:
            loi.append(f"thiếu tiêu đề mục {so}: '{tien_to}…'")
        else:
            vi_tri.append(hit[0])
    if vi_tri != sorted(vi_tri):
        loi.append("11 mục không đúng thứ tự")

    # cập nhật
    m = RE_CAP_NHAT.search(s)
    cap = None
    if not m:
        loi.append("thiếu dòng '> Cập nhật: YYYY-MM-DD HH:MM'")
    else:
        h, mi = (int(m.group(2)), int(m.group(3))) if m.group(2) else (23, 59)
        cap = datetime.strptime(m.group(1), "%Y-%m-%d").replace(hour=h, minute=mi, tzinfo=VN)

    # nguồn trong bài
    so_nguon = 0
    hong = set()
    for mm in RE_NGUON.finditer(bo_khoi_code(s)):
        for t in tach_duong_dan(mm.group(1)):
            so_nguon += 1
            if not ton_tai(goc, thu_muc_mang, t):
                hong.add(t)
    for t in sorted(hong):
        loi.append(f"(nguồn: …) trỏ đường dẫn không có thật: {t}")
    if so_nguon == 0:
        loi.append("không có cụm (nguồn: …) nào")

    # danh sách nguồn đã đọc + độ tươi
    nd = RE_NGUON_DOC.search(s)
    ds_doc = []
    if not nd:
        loi.append("thiếu dòng '> Nguồn đã đọc lần này:'")
    else:
        # dòng có thể nối dài nhiều dòng '>' liền sau
        khoi = [nd.group(1)]
        i0 = s[:nd.start()].count("\n") + 1
        for d in dong[i0:]:
            if d.startswith(">") and not d.startswith("> Cập nhật"):
                khoi.append(d[1:])
            else:
                break
        for tt in doc_ds_nguon(" ".join(khoi)):
            if tt not in ds_doc:
                ds_doc.append(tt)
        cu = []
        for tien_to, t in ds_doc:
            pp = tim_duong_dan(goc, thu_muc_mang, t, tien_to)
            if pp is None:
                loi.append(f"nguồn đã đọc không có thật: {tien_to}{t}")
                continue
            mt, f = moi_nhat(pp)
            if cap and mt and datetime.fromtimestamp(mt, VN) > cap + timedelta(seconds=59):
                cu.append(f"{tien_to}{t} (sửa {datetime.fromtimestamp(mt, VN):%Y-%m-%d %H:%M})")
        for c in cu:
            canh.append(f"hồ sơ cũ hơn nguồn: {c}")

    # thông tin cá nhân / bí mật
    trong_phong_ban = rel.startswith("phong/")
    for so, d in enumerate(dong, 1):
        for mm in RE_SDT.finditer(d):
            loi.append(f"dòng {so}: nghi SĐT '{mm.group(0)}'")
        for mm in RE_SDT_RONG.finditer(d):
            if not RE_SDT.search(mm.group(0)):
                loi.append(f"dòng {so}: dãy 10–11 số '{mm.group(0)}' (nghi SĐT)")
        for mm in RE_EMAIL.finditer(d):
            if mm.group(0).lower() not in EMAIL_NOI_BO:
                loi.append(f"dòng {so}: email lạ '{mm.group(0)}'")
        if RE_STK.search(d):
            loi.append(f"dòng {so}: nghi số tài khoản")
        for mm in RE_SO_DAI.finditer(d):
            canh.append(f"dòng {so}: dãy số dài '{mm.group(0)}' — kiểm có phải số tài khoản/giấy tờ")
        if RE_KHOA.search(d):
            loi.append(f"dòng {so}: nghi khoá API / mật khẩu")
        if trong_phong_ban:
            bd = bo_dau(d)
            for t in ten_cam:
                if re.search(r"(?<!\w)" + re.escape(bo_dau(t)) + r"(?!\w)", bd):
                    loi.append(f"dòng {so}: tên khách thật trong hồ sơ thuộc phong/ (dùng mã khách)")
        for mm in RE_TIEN.finditer(d):
            if "gia-chuan" not in d and "SO-SONG" not in d:
                canh.append(f"dòng {so}: số tiền gõ tay '{mm.group(0)}' không kèm gia-chuan/SO-SONG")

    return {"kb": kb, "nguon": len(ds_doc), "loi": loi, "canh": canh, "cap": cap}


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="Kiểm hồ sơ nạp phòng NAP-PHONG.md của mọi phòng")
    ap.add_argument("--goc")
    ap.add_argument("--mang", help="slug, cách nhau dấu phẩy")
    ap.add_argument("--ten-cam", default=os.environ.get("NAP_PHONG_TEN_CAM", ""))
    ap.add_argument("--chi-tiet", action="store_true")
    a = ap.parse_args()

    goc = do_goc(a.goc)
    nap_co_san(goc)
    ten_cam, cb_ten = nap_ten_cam(goc, a.ten_cam)
    chon = set(a.mang.split(",")) if a.mang else None

    print(f"Gốc: {goc}")
    for c in cb_ten:
        print(f"⚠️ {c}")
    print()
    print("| Mảng | Cỡ KB | Nguồn đã đọc | Cập nhật | Điểm thi | Lỗi | Cảnh báo |")
    print("|---|---|---|---|---|---|---|")
    tong_loi = 0
    kq_all = []
    tong_chua_dien = 0
    for slug, ten, rel, tran, tm in ds_mang(goc):
        if chon and slug not in chon:
            continue
        kq = kiem(goc, slug, ten, rel, tran, tm, ten_cam)
        kq_all.append((ten, rel, kq))
        tong_loi += len(kq["loi"])
        tong_chua_dien += 1 if kq.get("chua_dien") else 0
        kb = "⬜ chưa điền" if kq.get("chua_dien") else ("—" if kq["kb"] is None else f"{kq['kb']:.1f}/{tran}")
        cap = f"{kq['cap']:%Y-%m-%d %H:%M}" if kq.get("cap") else "—"
        print(f"| {ten} | {kb} | {kq['nguon']} | {cap} | {doc_diem(goc, slug)} | {len(kq['loi'])} | "
              f"{len(kq['canh'])} |")
    print()
    for ten, rel, kq in kq_all:
        if not kq["loi"] and not (a.chi_tiet and kq["canh"]):
            continue
        print(f"### {ten} — `{rel}`")
        for l in kq["loi"]:
            print(f"- ❌ {l}")
        if a.chi_tiet:
            for c in kq["canh"]:
                print(f"- ⚠️ {c}")
        print()
    print(f"Tổng lỗi: {tong_loi}" + (f" · ⬜ chưa điền: {tong_chua_dien} hồ sơ (khuôn trống — điền khi nạp phòng lần đầu)" if tong_chua_dien else "")
          + ("" if a.chi_tiet else " · thêm --chi-tiet để xem cảnh báo"))
    sys.exit(1 if tong_loi else 0)


if __name__ == "__main__":
    main()

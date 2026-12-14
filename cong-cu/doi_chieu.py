#!/usr/bin/env python3
"""doi_chieu.py — ĐỐI CHIẾU SỰ THẬT: mỗi câu kể về shop phải chỉ ra nguồn trong hồ sơ (Duet B vòng 6 · 14/12/2026).

Vì sao có máy này. Chạy 18 ngành (vòng 5 kênh 2, lỗi lặp #4): agent tự thêm chi tiết không có trong hồ sơ ở 10/18 ngành
("Mây nhận khách vãng lai và khách hẹn cùng lúc", "Bạn muốn xem sổ ghi giờ hấp thì cứ hỏi Mây"…) và KHÔNG máy chấm nào bắt
được câu nào — máy chỉ so chữ cấm, không so sự thật. Đo trên 7.189 câu đã đạt của 18 ngành: so từ đơn thuần với hồ sơ thì
40% câu thật cũng có chữ hồ sơ không có (văn viết lại ý) ⇒ không chặn thẳng bằng so chữ được.
Cách ở đây: BẢNG SỰ THẬT + ĐỌC CHÉO TỪNG CÂU.
  1. `bang <ra>`  máy đánh số sự thật của hồ sơ (F1, F2…, mỗi mục ngăn ` · ` một dòng) và tách mọi CÂU KỂ VỀ SHOP trong đầu ra
                  (câu có tên/tự xưng của shop hay chữ tiệm/shop/quán…, câu có con số, dòng `::: Hình:`), ghi `ra/doi-chieu.txt`.
                  Cột "chữ hồ sơ không có" là gợi ý cho người đọc chéo — chữ lạ thường là chỗ bịa.
  2. Agent (hoặc AI Agent kiểm định) điền cột `nguồn` TỪNG câu: `F3` / `F3 F7` (sự thật nào nói điều đó) · `vào: <tệp đầu vào>`
     (câu chép/viết lại từ đầu ra chặng trước) · `chung` (lời khuyên chung, không kể gì về shop, không có tên shop) ·
     `BỊA` (hồ sơ không có ⇒ phải xoá câu rồi chạy lại `bang`).
  3. `kiem <ra>`  máy kiểm, TRƯỢT khi: thiếu bảng · câu kể chưa có dòng · ô nguồn trống · còn câu BỊA · số F không có ·
                  nguồn F không chung chữ nào với câu · câu có SỐ mà sự thật được dẫn không có số đó · `chung` mà câu có tên shop
                  hay con số · `vào:` mà câu không có ≥ 60% chữ riêng trong tệp đó · `vào:` một đầu vào mà chính nó chưa qua `kiem`
                  (vòng 8 · BH24 A4: bịa ở chặng 1 không được hợp thức hoá ở chặng sau) · hồ sơ đổi sau khi lập bảng.
Máy KHÔNG đọc nghĩa: câu dẫn đúng F mà nói ngược F ("chỉ nhận khách đặt trước" → "nhận cả khách vãng lai") thì người đọc
chéo phải bắt — máy chỉ bảo đảm KHÔNG câu nào lọt qua mà không ai đối chiếu, và cái gì đối chiếu được bằng máy (số, chữ) thì máy làm.
Không có luật ngành nào ở đây: mọi chữ so đều lấy từ hồ sơ của shop (DA-CHOT 24–25); `tu-chung.txt` là chữ thường gặp chung.

Dùng:  py -B cong-cu/doi_chieu.py bang <thư mục ra> [--ho-so HO-SO-DOANH-NGHIEP.md]
       py -B cong-cu/doi_chieu.py kiem <thư mục ra> [--ho-so …]          mã 0 ĐẠT · 1 TRƯỢT · 2 lỗi dùng
"""
import argparse
import hashlib
import os
import re
import sys
import unicodedata
import sys as _sys_utf8  # (vòng 8 · BH24 B2) mở Claude Code không qua MO.bat ⇒ cửa sổ cp1252 ⇒ in tiếng Việt chết
for _s in (_sys_utf8.stdout, _sys_utf8.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402

TEN_BANG = "doi-chieu.txt"   # .txt, không .md: bảng sự thật chép cả ô luật ngành (có chữ cấm) — máy quét **/*.md của phòng không được đọc nó
DUOI = (".md", ".html", ".htm", ".txt")
BO_TEP = {TEN_BANG, "BAO-CAO.md"}
# ô hồ sơ KHÔNG phải sự thật về shop (chữ cấm, cờ chạy thử, hướng dẫn máy)
BO_O = {"chu_cam_nganh", "chu_cam_rieng", "xung_ho_cam", "la_ho_so_mau", "chay_thu", "cau_bat_buoc", "khuyen_cao",
        "khuyen_cao_khi", "nhan_ai", "vai_web", "thu_muc_web"}
CHUA = {"chưa có", "chua co", ""}
# chữ chỉ "shop" chung — câu có chữ này là câu kể về shop
CHU_SHOP = ["tiệm", "shop", "quán", "cửa hàng", "xưởng", "nhà vườn", "vườn nhà", "lớp", "trung tâm", "studio", "homestay",
            "chủ tiệm", "chủ shop", "chủ quán", "thợ", "nhà mình", "bên mình", "bên em"]
SO_CHU = {"một": 1, "hai": 2, "ba": 3, "bốn": 4, "tư": 4, "năm": 5, "lăm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9,
          "mười": 10, "mươi": 10, "trăm": 100, "nghìn": 1000, "ngàn": 1000}
DON_VI = {"phút", "giờ", "tiếng", "ngày", "tuần", "lần", "buổi", "khách", "người", "bước", "loại", "món", "mẫu", "năm"}
RE_AM = re.compile(r"[^\W\d_]+")
RE_SO = re.compile(r"\d+(?:[.,]\d+)?")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def am(s):
    return RE_AM.findall(nfc(s).lower())


def khoa(c):
    """khoá so câu: chữ thường, gọn khoảng trắng, bỏ dấu câu cuối"""
    return re.sub(r"[\s.!?…:;,]+$", "", re.sub(r"\s+", " ", nfc(c).strip().lower()))


def doc_chung():
    p = os.path.join(HERE, "tu-chung.txt")
    if not os.path.exists(p):
        return set()
    return {l.strip() for l in open(p, encoding="utf-8") if l.strip() and not l.startswith("#")}


CHUNG = doc_chung()


def doc_ho_so(p):
    o = {}
    with open(p, encoding="utf-8") as f:
        for dong in f:
            m = re.match(r"^- (\w+):\s*(.*?)\s*$", dong)
            if m and m.group(1) not in o:
                o[m.group(1)] = m.group(2)
    return o


def su_that(o):
    """-> [(id, ô, mục)] — mỗi mục ngăn ` · ` một sự thật"""
    ds = []
    for k, v in o.items():
        if k in BO_O or v.strip().lower() in CHUA:
            continue
        for muc in [x.strip() for x in v.split(" · ") if x.strip()]:
            ds.append(("F%d" % (len(ds) + 1), k, muc))
    return ds


def dau_van(ds):
    return hashlib.sha1("\n".join("%s|%s|%s" % x for x in ds).encode("utf-8")).hexdigest()[:12]


def chu_rieng_shop(o):
    """cụm chữ (chuỗi âm tiết) gọi tên shop: tự xưng, thương hiệu, từng phần của thương hiệu ≥ 2 âm tiết"""
    cum = set()
    for k in ("tu_xung", "thuong_hieu"):
        v = (o.get(k) or "").strip()
        if v and v.lower() not in CHUA:
            cum.add(" ".join(am(v)))
    th = am(o.get("thuong_hieu") or "")
    for i in range(len(th)):
        for j in range(i + 2, min(len(th), i + 3) + 1):
            cum.add(" ".join(th[i:j]))
    return {c for c in cum if c}


def ten_rieng_shop(o):
    """cụm chắc chắn là TÊN shop (không phải chữ chung 'tiệm', 'tiệm bánh'): cả thương hiệu, cụm 3 âm tiết của nó,
    cụm 2 âm tiết không mở đầu bằng chữ chỉ shop chung. Dùng để xét `chung`."""
    th = am(o.get("thuong_hieu") or "")
    if not th or " ".join(th) in CHUA:
        return set()
    dau = {am(x)[0] for x in CHU_SHOP if len(am(x)) == 1}
    cum = {" ".join(th)}
    for i in range(len(th)):
        if i + 3 <= len(th):
            cum.add(" ".join(th[i:i + 3]))
        if i + 2 <= len(th) and th[i] not in dau:
            cum.add(" ".join(th[i:i + 2]))
    return cum


def co_cum(chuoi_am, cum):
    s = " " + " ".join(chuoi_am) + " "
    return any((" " + c + " ") in s for c in cum)


# ---------- tách câu đầu ra ----------
def dong_cong_bo(p, van):
    """-> [(dòng, là_hình)] phần sẽ tới tay khách (kịch bản: chỉ khối [KỊCH BẢN] + tiêu đề/mô tả; html: chữ trang)"""
    if p.lower().endswith((".html", ".htm")):
        return [(d, False) for d in KP.chu_html(van).splitlines()]
    van = re.sub(r"```.*?```", "", van, flags=re.S)
    van = re.sub(r"<!--.*?-->", "", van, flags=re.S)
    dong = van.splitlines()
    co_kb = any(d.strip().startswith("[KỊCH BẢN]") for d in dong)
    ra, trong = [], not co_kb
    for d in dong:
        t = d.strip()
        if co_kb:
            if re.match(r"^\[[^\]]+\]$", t):
                trong = t == "[KỊCH BẢN]"
                continue
            if t.startswith("## "):
                trong = bool(re.match(r"^##\s*(Tiêu đề|Mô tả|Thumbnail|Ảnh bìa)", t, re.I))
                continue
        if not trong or not t:
            continue
        if t.startswith("#") or re.match(r"^>\s*\*\*\s*Khuyến cáo", t) or t.startswith("|"):
            continue
        la_hinh = bool(re.match(r"^:::\s*Hình\s*:", t, re.I))
        t = re.sub(r"^:::\s*[^:]{1,20}:\s*", "", t)
        t = re.sub(r"^(?:[-*•]\s+|\d+[.)]\s+)", "", t)
        t = re.sub(r"^(?:HOOK|THÂN|CHUYỂN|CTA|KẾT)\s*[:—-]?\s*", "", t)
        t = t.replace("**", "").replace("__", "")
        ra.append((t, la_hinh))
    return ra


def tach_cau(dong):
    ra = []
    for d, la_hinh in dong:
        if la_hinh:
            if len(am(d)) >= 2:
                ra.append((d.strip(), True))
            continue
        for c in re.split(r"(?<=[.!?…])\s+", d):
            c = c.strip()
            if len(am(c)) >= 2:
                ra.append((c, False))
    return ra


SO_DON = {"một": 1, "mốt": 1, "hai": 2, "ba": 3, "bốn": 4, "tư": 4, "năm": 5, "lăm": 5, "sáu": 6, "bảy": 7, "tám": 8,
          "chín": 9}
SO_LON = {"mười", "mươi", "trăm", "nghìn", "ngàn", "triệu", "linh", "lẻ"}
RE_GIO_PHUT = re.compile(r"\b\d{1,2}:\d{2}\b")          # mốc thời gian video 0:30, 4:15 — không phải sự thật
RE_MOC_DAU = re.compile(r"^\s*\d{1,3}(?:\s*[—–-]\s|\s{2,})")   # "30 — Dụng cụ…" (giây của đoạn) · "2   Bước…" (số thứ tự ô trên web)
RE_MA_MAU = re.compile(r"#[0-9A-Fa-f]{3,8}\b")             # mã màu #C8553D — đối chiếu như chữ, không như số
# số thứ tự/số bước của chính bài ("3 bước", "Ba bước", "bước 2") — cấu trúc bài, không phải sự thật về shop
RE_BUOC = re.compile(r"(?:\b(?:\d+|một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\s+bước\b|\bbước\s+(?:\d+|một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\b)",
                     re.I)
RE_DEM = re.compile(r"\(\s*\d+\s+(?:chữ|âm tiết|giây|câu|dòng)\s*\)", re.I)   # "(4 chữ)" — đếm của chính bài


def doc_so_chu(w):
    """đọc một dãy chữ số tiếng Việt -> int ('hai nghìn hai mươi tư' = 2024, 'mười lăm' = 15)"""
    tong = cur = 0
    for t in w:
        if t in SO_DON:
            cur += SO_DON[t]
        elif t == "mười":
            cur += 10
        elif t == "mươi":
            cur = (cur or 1) * 10
        elif t == "trăm":
            cur = (cur or 1) * 100
        elif t in ("nghìn", "ngàn"):
            tong += (cur or 1) * 1000
            cur = 0
        elif t == "triệu":
            tong += (cur or 1) * 1000000
            cur = 0
    return tong + cur


def so_trong(c):
    """-> tập GIÁ TRỊ số trong câu (chuỗi): chữ số ('9h', '7/2021' ⇒ 9 · 7 · 2021) + dãy chữ số tiếng Việt.
    Bỏ: mốc thời gian video (0:30), 'một' đứng lẻ (mạo từ: 'một khách'), chữ số đơn không kèm đơn vị ('tháng năm'),
    'năm' chỉ năm ('năm hai nghìn…'). 'chín giờ tối' ⇒ 21."""
    c = RE_DEM.sub(" ", RE_BUOC.sub(" ", RE_MA_MAU.sub(" ", RE_MOC_DAU.sub(" ", RE_GIO_PHUT.sub(" ", nfc(c))))))
    s = set()
    for m in RE_SO.finditer(c):
        v = m.group(0).replace(",", ".")
        s.add(str(float(v)).rstrip("0").rstrip(".") if "." in v else str(int(v)))
    for doan in re.split(r"[,;.:!?()\[\]—–]|\s-\s", c):
        _so_chu_doan(am(doan), s)
    return s


def _so_chu_doan(w, s):
    i = 0
    while i < len(w):
        if w[i] in SO_DON or w[i] in ("mười",):
            if w[i] == "năm" and (i + 1 < len(w)) and (w[i + 1] in SO_DON or w[i + 1] == "mười"):
                i += 1                                  # "năm hai nghìn…" — chữ 'năm' là năm
                continue
            if i and w[i - 1] == "tháng":            # "tháng bảy" — tên tháng, bỏ một chữ
                i += 1
                continue
            j = i
            while j < len(w) and (w[j] in SO_DON or w[j] in SO_LON):
                if j > i and w[j] == "năm" and w[j - 1] in SO_DON:
                    break                               # "một năm …" không phải số 15
                j += 1
            run = w[i:j]
            sau = w[j] if j < len(w) else ""
            truoc = w[i - 1] if i else ""
            mao_tu = run == ["một"] and sau not in ("phút", "giờ", "tiếng", "ngày", "tuần", "buổi")
            if len(run) >= 2 or (sau in DON_VI and not mao_tu and truoc != "tháng"):
                v = doc_so_chu(run)
                if sau == "giờ" and j + 1 < len(w) and w[j + 1] in ("chiều", "tối") and v < 12:
                    v += 12
                s.add(str(v))
            i = j
        else:
            i += 1


def so_trong_su_that(muc):
    return so_trong(muc)


def chung_chu(c, muc, cum_shop):
    """số âm tiết chung giữa câu và sự thật (bỏ tên shop)"""
    bo = set()
    for x in cum_shop:
        bo.update(x.split())
    return len((set(am(c)) - bo) & set(am(muc)))


def la_cau_ke(c, la_hinh, o, cum_shop, cta):
    if la_hinh:
        return True
    if c.rstrip().endswith("?"):
        return False
    w = am(c)
    if not w:
        return False
    if cta:                                  # câu chốt đơn: mọi chữ đều thuộc ô kenh_chot_don / ô goi_khach / chữ chung
        cho = set(am(cta)) | set(am(o.get("goi_khach") or "")) | CHUNG
        if len(set(am(cta)) & set(w)) >= 3 and all(t in cho for t in w):
            return False
    if co_cum(w, cum_shop) or co_cum(w, {" ".join(am(x)) for x in CHU_SHOP}):
        return True
    if co_cum(w, cum_dich_vu(o)):
        return True                          # câu tả dịch vụ/sản phẩm/bằng chứng của shop, dù không gọi tên shop
    return bool(so_trong(c))


def cum_dich_vu(o):
    """cặp âm tiết riêng (không phải chữ chung) lấy từ ô sản phẩm/dịch vụ, bằng chứng, chuyện nghề, giấy tờ"""
    cum = set()
    for k, v in o.items():
        if not (k in ("san_pham_dich_vu", "bang_chung_dung_duoc", "mau_giay_to", "san_pham_mien_phi") or k.startswith("chuyen_")):
            continue
        if v.strip().lower() in CHUA:
            continue
        for muc in v.split(" · "):
            a = am(muc)
            for i in range(len(a) - 1):
                if not (a[i] in CHUNG and a[i + 1] in CHUNG):
                    cum.add(a[i] + " " + a[i + 1])
    return cum


def chu_la(c, tap_hs, cum_shop):
    bo = set()
    for x in cum_shop:
        bo.update(x.split())
    return [t for t in dict.fromkeys(am(c)) if t not in tap_hs and t not in CHUNG and t not in bo]


def tep_ra(ra):
    ds = []
    for g, _, fs in os.walk(ra):
        for f in sorted(fs):
            if f in BO_TEP or f.startswith("doi-chieu") or not f.lower().endswith(DUOI):
                continue
            ds.append(os.path.join(g, f))
    return sorted(ds)


def cau_ke(ra, o):
    cum = chu_rieng_shop(o)
    cta = khoa(o.get("kenh_chot_don") or "")
    ds = []
    for p in tep_ra(ra):
        van = open(p, encoding="utf-8", errors="replace").read()
        for c, la_hinh in tach_cau(dong_cong_bo(p, van)):
            if la_cau_ke(c, la_hinh, o, cum, cta):
                ds.append((os.path.relpath(p, ra).replace(os.sep, "/"), c, la_hinh))
    seen, out = set(), []
    for t, c, h in ds:
        k = (t, khoa(c))
        if k not in seen:
            seen.add(k)
            out.append((t, c, h))
    return out


# ---------- bảng ----------
def o_bang(s):
    return s.replace("|", "¦").replace("\n", " ")


def lap_bang(ra, hs):
    o = doc_ho_so(hs)
    ds = su_that(o)
    tap_hs = set()
    for _, _, m in ds:
        tap_hs.update(am(m))
    cum = chu_rieng_shop(o)
    cu = {}
    p_bang = os.path.join(ra, TEN_BANG)
    if os.path.exists(p_bang):              # giữ nguồn đã điền cho câu còn nguyên
        doi = doi_so_f(p_bang, ds)           # hồ sơ đổi ⇒ số F đổi: dịch số cũ sang số mới theo đúng mục; mục mất ⇒ bỏ nguồn
        for t, c, ng in doc_bang(p_bang)[1]:
            cu[(t, khoa(c))] = dich_f(ng, doi)
    ck = cau_ke(ra, o)
    L = ["# Đối chiếu sự thật — `%s`" % os.path.basename(os.path.dirname(os.path.abspath(ra))),
         "",
         "dau-van-ho-so: %s" % dau_van(ds),
         "",
         "Máy sinh bằng `py -B cong-cu/doi_chieu.py bang <ra>`. Điền cột **nguồn** cho TỪNG câu: `F<số>` (một hay nhiều sự thật",
         "bên dưới nói đúng điều câu nói) · `vào: <tệp đầu vào>` (câu lấy từ đầu ra chặng trước) · `chung` (lời khuyên chung, không",
         "kể gì về shop) · `nhãn` (dòng nhãn/ghi chú: minh hoạ, quảng cáo, chỗ trống [CẦN: …]) · `BỊA` (hồ sơ không có ⇒ xoá câu khỏi bài rồi chạy lại `bang`). ⛔ dẫn F cho có: câu nói KHÁC F (thêm",
         "chi tiết, đổi số, nói ngược) là BỊA. Cột 'chữ hồ sơ không có' là gợi ý chỗ hay bịa. Kiểm: `py -B cong-cu/doi_chieu.py kiem <ra>`.",
         "",
         "## Câu kể về shop",
         "",
         "| # | tệp | câu | chữ hồ sơ không có | nguồn |",
         "|---|---|---|---|---|"]
    for i, (t, c, h) in enumerate(ck, 1):
        la = chu_la(c, tap_hs, cum)
        L.append("| C%d | %s | %s%s | %s | %s |" % (i, t, "[hình] " if h else "", o_bang(c), ", ".join(la) or "—",
                                                  cu.get((t, khoa(c)), "")))
    L += ["", "## Bảng sự thật (máy sinh từ hồ sơ — ⛔ sửa tay)", ""]
    for fid, k, m in ds:
        L.append("- %s · %s: %s" % (fid, k, m))
    with open(p_bang, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    trong = sum(1 for t, c, _ in ck if not cu.get((t, khoa(c))))
    print("ghi %s · %d câu kể về shop (%d câu chưa có nguồn) · %d sự thật" % (p_bang, len(ck), trong, len(ds)))
    return 0


def doi_so_f(p_bang, ds):
    """{F cũ: F mới | None} — đọc bảng sự thật cũ ở cuối tệp, so theo (ô, mục)"""
    moi = {(k, m): fid for fid, k, m in ds}
    doi = {}
    for d in open(p_bang, encoding="utf-8"):
        m = re.match(r"^- (F\d+) · (\w+): (.*?)\s*$", d)
        if m:
            doi[m.group(1)] = moi.get((m.group(2), m.group(3)))
    return doi


def dich_f(ng, doi):
    ids = re.findall(r"\bF\d+\b", ng or "")
    if not ids or not doi:
        return ng
    if any(doi.get(x, x) is None for x in ids):
        return ""                            # sự thật đã dẫn không còn trong hồ sơ ⇒ đọc lại câu này
    return re.sub(r"\bF\d+\b", lambda m: doi.get(m.group(0), m.group(0)), ng)


def doc_bang(p):
    dv, rows = None, []
    for d in open(p, encoding="utf-8"):
        m = re.match(r"^dau-van-ho-so:\s*(\w+)", d)
        if m:
            dv = m.group(1)
        m = re.match(r"^\|\s*C\d+\s*\|(.*)\|\s*$", d.rstrip("\n"))
        if m:
            cot = [x.strip() for x in m.group(1).split("|")]
            if len(cot) >= 4:
                c = re.sub(r"^\[hình\]\s*", "", cot[1]).replace("¦", "|")
                rows.append((cot[0], c, cot[-1]))
    return dv, rows


def bo_dau(s):
    s = unicodedata.normalize("NFD", nfc(s).lower()).replace("đ", "d")
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


_KQ_VAO = {}   # (vòng 8 · BH24 A4) kết quả kiem() của từng thư mục đầu vào — một lần mỗi thư mục, chặn vòng lặp


def ra_cua(p_vao):
    """Thư mục đầu ra (chặng trước) chứa tệp đầu vào: thư mục gần nhất có doi-chieu.txt, hoặc tên `ra`. Không có ⇒ None."""
    d = os.path.dirname(os.path.abspath(p_vao))
    for _ in range(4):                       # tệp nằm sâu tối đa 3 cấp trong ra/ (vd ra/anh/x.png)
        if os.path.isfile(os.path.join(d, TEN_BANG)) or os.path.basename(d) == "ra":
            return d
        if os.path.dirname(d) == d:
            break
        d = os.path.dirname(d)
    return None


def kiem_vao(up, hs):
    """0 = đầu vào đã qua đối chiếu (hoặc không có câu kể) · 1 = chưa. Im lặng."""
    k = os.path.normcase(os.path.abspath(up))
    if k not in _KQ_VAO:
        _KQ_VAO[k] = 1                       # đang kiểm (vòng lặp vào: ⇒ coi là chưa đạt)
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            _KQ_VAO[k] = kiem(up, hs)
    return _KQ_VAO[k]


def kiem(ra, hs):
    o = doc_ho_so(hs)
    ds = su_that(o)
    fmap = {fid: m for fid, _, m in ds}
    p_bang = os.path.join(ra, TEN_BANG)
    loi, xem = [], []
    ck = cau_ke(ra, o)
    if not os.path.exists(p_bang):
        if not ck:
            print("ĐẠT — không có câu kể về shop trong %s" % ra)
            return 0
        print("TRƯỢT — chưa có %s (%d câu kể về shop chưa đối chiếu). Chạy `py -B cong-cu/doi_chieu.py bang %s` rồi điền cột nguồn."
              % (TEN_BANG, len(ck), ra))
        return 1
    dv, rows = doc_bang(p_bang)
    if dv != dau_van(ds):
        loi.append("hồ sơ đã đổi sau khi lập bảng (số F lệch) — chạy lại `bang` rồi xem lại cột nguồn")
    bang = {}
    for t, c, ng in rows:
        bang[(t, khoa(c))] = ng
    cum = chu_rieng_shop(o)
    cum_shop = cum | {" ".join(am(x)) for x in CHU_SHOP}
    ten_shop = ten_rieng_shop(o)
    dau_vao = doc_dau_vao(ra)
    for t, c, h in ck:
        ng = bang.get((t, khoa(c)))
        ten = "%s: «%s»" % (t, c if len(c) <= 90 else c[:87] + "…")
        if ng is None:
            loi.append("%s — câu kể về shop chưa có dòng trong bảng (chạy lại `bang`)" % ten)
            continue
        n = bo_dau(ng)
        if not n.strip():
            loi.append("%s — ô nguồn trống" % ten)
            continue
        if re.search(r"\bbia\b", n):
            loi.append("%s — đánh dấu BỊA mà câu còn trong tệp: xoá câu rồi chạy lại `bang`" % ten)
            continue
        so = so_trong(c)
        if re.match(r"^\s*chung\b", n):
            if h or co_cum(am(c), ten_shop) or so:
                loi.append("%s — `chung` chỉ dành cho câu không kể về shop; câu này có %s ⇒ phải dẫn F hoặc là BỊA"
                           % (ten, "dòng hình quay tại shop" if h else ("tên shop" if co_cum(am(c), ten_shop) else "con số")))
            elif co_cum(am(c), cum_shop):
                xem.append("%s — `chung` mà câu có chữ chỉ shop (tự xưng / 'tiệm'…): người đọc chéo xem câu có kể gì riêng về shop không" % ten)
            continue
        if re.match(r"^\s*nhan\b", n):
            if not re.search(r"\[\s*cần|minh ho[ạa]|quảng cáo|chạy thử|thực hiện|tạo bằng ai|©", nfc(c).lower()):
                loi.append("%s — `nhãn` chỉ dành cho dòng nhãn/ghi chú (minh hoạ, quảng cáo, chỗ trống [CẦN: …], ©)" % ten)
            else:
                xem.append("%s — dòng nhãn/ghi chú: người duyệt đọc lại" % ten)
            continue
        m = re.match(r"^\s*vao\s*:\s*(.+)$", n)
        if m:
            p_vao = tim_vao(ng.split(":", 1)[1].strip(), ra, dau_vao)
            if not p_vao:
                loi.append("%s — `vào:` trỏ tệp không có trong đầu vào của chặng" % ten)
                continue
            vv = set(am(KP.chu_html(open(p_vao, encoding="utf-8", errors="replace").read())))
            rieng = [x for x in chu_la(c, set(), cum)]
            thieu = [x for x in rieng if x not in vv]
            if rieng and len(thieu) > 0.4 * len(rieng):
                loi.append("%s — dẫn `vào: %s` nhưng %d/%d chữ riêng của câu không có trong tệp đó (%s)"
                           % (ten, os.path.basename(p_vao), len(thieu), len(rieng), ", ".join(thieu[:6])))
            vso = so_trong(open(p_vao, encoding="utf-8", errors="replace").read())
            for x in so - vso:
                loi.append("%s — số «%s» không có trong %s" % (ten, x, os.path.basename(p_vao)))
            # (vòng 8 · BH24 A4) bịa chuyền qua chặng: `vào:` chỉ hợp lệ khi chính đầu vào đó đã qua đối chiếu với hồ sơ
            up = ra_cua(p_vao)
            if up and os.path.abspath(up) != os.path.abspath(ra) and kiem_vao(up, hs) != 0:
                loi.append("%s — dẫn `vào: %s` nhưng đầu vào đó CHƯA qua đối chiếu sự thật (`py -B cong-cu/doi_chieu.py kiem %s`"
                           " TRƯỢT) ⇒ câu chưa có gốc trong hồ sơ: dẫn F của hồ sơ, hoặc xoá câu"
                           % (ten, os.path.basename(p_vao), os.path.relpath(up, GOC).replace(os.sep, "/")))
            continue
        ids = re.findall(r"\bf\s*(\d+)\b", n)
        if not ids:
            loi.append("%s — nguồn «%s» không đúng dạng (F<số> · vào: <tệp> · chung · nhãn · BỊA)" % (ten, ng))
            continue
        sai = ["F" + i for i in ids if "F" + i not in fmap]
        if sai:
            loi.append("%s — %s không có trong bảng sự thật" % (ten, ", ".join(sai)))
            continue
        muc = " ".join(fmap["F" + i] for i in ids)
        bo_shop = set(" ".join(cum).split())
        rieng = {x for x in set(am(c)) - CHUNG - bo_shop if len(x) > 1}
        so_khop = bool(so) and so <= so_trong(muc)
        if rieng and not (rieng & set(am(muc))) and chung_chu(c, muc, cum) < 2 and not so_khop:
            loi.append("%s — nguồn %s gần như không chung chữ nào với câu ⇒ dẫn sai nguồn hoặc câu bịa" % (ten, ng))
            continue
        sso = set()
        for i in ids:
            sso |= so_trong_su_that(fmap["F" + i])
        for x in sorted(so - sso):
            loi.append("%s — số «%s» không có trong %s ⇒ dẫn sự thật có số đó, hoặc câu bịa" % (ten, x, ng))
        la = [x for x in chu_la(c, set().union(*[set(am(fmap['F' + i])) for i in ids]), cum)]
        if la:
            xem.append("%s — nguồn %s; chữ sự thật không có: %s — người đọc chéo xem câu có thêm chi tiết không" % (ten, ng, ", ".join(la[:6])))
    for x in xem[:40]:
        print("  · XEM " + x)
    for x in loi:
        print("  ✗ " + x)
    if loi:
        print("KẾT LUẬN: TRƯỢT — %d câu kể về shop · %d lỗi đối chiếu" % (len(ck), len(loi)))
        return 1
    print("KẾT LUẬN: ĐẠT — %d câu kể về shop đều có nguồn · %d câu cần mắt đọc chéo" % (len(ck), len(xem)))
    return 0


def doc_dau_vao(ra):
    import json
    p = os.path.join(ra, "ban-giao.json")
    try:
        return [x for x in json.load(open(p, encoding="utf-8")).get("dau_vao", []) if isinstance(x, str)]
    except Exception:
        return []


def tim_vao(ten, ra, dau_vao):
    ten = ten.strip().strip("`").strip()
    goc_khung = GOC
    for x in dau_vao:
        if x == ten or os.path.basename(x) == os.path.basename(ten):
            for g in (goc_khung, os.getcwd()):
                p = os.path.join(g, x)
                if os.path.isfile(p):
                    return p
    if dau_vao:
        return None
    # chưa ghi ban-giao.json: nhận đầu ra của các chặng TRƯỚC cùng phiếu (<MÃ>-<số>-<phòng>/ra/<tệp>)
    viec = os.path.basename(os.path.dirname(os.path.abspath(ra)))
    m = re.match(r"^(.*)-(\d+)-[^/]+$", viec)
    if not m:
        return None
    cha = os.path.dirname(os.path.dirname(os.path.abspath(ra)))
    for d in sorted(os.listdir(cha)):
        m2 = re.match(r"^(.*)-(\d+)-[^/]+$", d)
        if m2 and m2.group(1) == m.group(1) and int(m2.group(2)) < int(m.group(2)):
            p = os.path.join(cha, d, "ra", os.path.basename(ten))
            if os.path.isfile(p):
                return p
    return None


def main():
    ap = argparse.ArgumentParser(description="Đối chiếu câu kể về shop với bảng sự thật của hồ sơ")
    ap.add_argument("viec", choices=["bang", "kiem"])
    ap.add_argument("ra")
    ap.add_argument("--ho-so", default=None)
    a = ap.parse_args()
    hs = a.ho_so or os.path.join(GOC, KP.HO_SO)
    if not os.path.isdir(a.ra) or not os.path.isfile(hs):
        print("lỗi dùng: không thấy thư mục ra hoặc hồ sơ (%s)" % hs)
        return 2
    return lap_bang(a.ra, hs) if a.viec == "bang" else kiem(a.ra, hs)


if __name__ == "__main__":
    sys.exit(main())

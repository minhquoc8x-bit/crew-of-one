#!/usr/bin/env python3
"""doi_chieu.py — ĐỐI CHIẾU SỰ THẬT: mỗi câu kể về shop phải chỉ ra nguồn trong hồ sơ (vòng 6 · 14/12/2026).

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
     `thiết kế` (vòng 10 · K7: lựa chọn màu phụ / cỡ, độ đậm chữ / bố cục mà phiếu bảo thợ tự chọn — không tên shop, không số
     nào ngoài mã màu, độ đậm 100–900, cỡ px/pt/rem; câu gốc `thiết kế` không làm gốc cho `vào:` của câu kể về shop) ·
     `hỏi` (vòng 11: câu khách hỏi dưới `## R` của hỏi đáp chatbot; bot đáp "Dạ có / Được / Đúng" thì câu hỏi phải dẫn F) ·
     `BỊA` (hồ sơ không có ⇒ phải xoá câu rồi chạy lại `bang`).
     (vòng 11) `vào:` so chữ của câu với CÂU GỐC (và F câu gốc dẫn), không với cả tệp: thêm chữ mới ("và giao miễn phí",
     "không") ⇒ TRƯỢT · chữ HIỆN trên hình/nút ("Tiêu đề chữ trắng: <khẩu hiệu>", «…») là câu kể, `thiết kế` không nhận ·
     dưới `## R` (--ngoai) mọi câu là bot nói thay shop: câu hỏi cũng vào bảng, `chung` không nhận.
  3. `kiem <ra>`  máy kiểm, TRƯỢT khi: thiếu bảng · câu kể chưa có dòng · ô nguồn trống · còn câu BỊA · số F không có ·
                  nguồn F không chung chữ nào với câu · câu có SỐ mà sự thật được dẫn không có số đó · `chung` mà câu có tên shop
                  hay con số · `vào:` mà câu không có ≥ 60% chữ riêng trong tệp đó · `vào:` một đầu vào mà chính nó chưa qua `kiem`
                  (vòng 8 · BH24 A4: bịa ở chặng 1 không được hợp thức hoá ở chặng sau) · hồ sơ đổi sau khi lập bảng mà sự thật được dẫn
                  đổi chữ / mất (vòng 12 · G3: chỉ thêm ô / số F dịch đi ⇒ máy tự dịch số, không TRƯỢT) ·
                  (vòng 10) `vào:` tệp không phải .md/.html/.txt, tệp ngoài ra/ của chặng trước, tệp của chính chặng này,
                  hay câu gốc ở chặng trước không dẫn F (câu hỏi, câu không nói về shop, nhãn, `chung`).
Máy KHÔNG đọc nghĩa: câu dẫn đúng F mà nói ngược F ("chỉ nhận khách đặt trước" → "nhận cả khách vãng lai") thì người đọc
chéo phải bắt — máy chỉ bảo đảm KHÔNG câu nào lọt qua mà không ai đối chiếu, và cái gì đối chiếu được bằng máy (số, chữ) thì máy làm.
Không có luật ngành nào ở đây: mọi chữ so đều lấy từ hồ sơ của shop (DA-CHOT 24–25); `tu-chung.txt` là chữ thường gặp chung.

Dùng:  py -B cong-cu/doi_chieu.py bang <thư mục ra> [--ho-so HO-SO-DOANH-NGHIEP.md]
       py -B cong-cu/doi_chieu.py kiem <thư mục ra> [--ho-so …]          mã 0 ĐẠT · 1 TRƯỢT · 2 lỗi dùng
       (vòng 10) phần MỚI của tệp ngoài ra/ (câu riêng chatbot thêm dưới `## R` của HOI-DAP.md, chặng 6):
       py -B cong-cu/doi_chieu.py chup <ra> --ngoai <tệp hỏi đáp của chatbot> --tu R     (máy chạy TRƯỚC khi giao phiếu)
       py -B cong-cu/doi_chieu.py bang|kiem <ra> --ngoai <tệp hỏi đáp của chatbot> --tu R   (đường dẫn thật: quy trình dung-thuong-hieu.json chặng 6)
       — chỉ đối chiếu dòng có bây giờ mà ảnh chụp không có; tệp máy sinh trong ra/ (tri-thuc-xem.txt…) không đọc.
       `--tep <tệp>`: chỉ đối chiếu tệp đó trong ra/.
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
        for m in RE_DAM.finditer(t):           # (vòng 13 · V71) nhớ chữ in đậm trước khi bỏ dấu: chữ trên hình in đậm
            DAM.add(nfc(m.group(1) or m.group(2)).strip())
        t = t.replace("**", "").replace("__", "")
        ra.append((t, la_hinh))
    return ra


RE_DAM = re.compile(r"\*\*([^*\n]{3,})\*\*|__([^_\n]{3,})__")
DAM = set()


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


RE_TRICH = re.compile(r"[«“\"]([^«»“”\"\n]{3,})[»”\"]")
RE_BOC = re.compile(r"`([^`\n]{3,})`|\*\*([^*\n]{3,})\*\*|__([^_\n]{3,})__|<([a-z][a-z0-9]*)\b[^>]*>([^<\n]{3,})</\4\s*>"
                    r"|\[([^\]\n]{3,})\]", re.I)
RE_SAU_DAU = re.compile(r"(?:\balt\s*=\s*[\"']?|=|→|->|⇒|=>)\s*([^=→\n]{3,})")


def co_chu_tk(s):
    t = nfc(s).lower()
    return bool(RE_MA_MAU.search(s) or RE_CO_CHU.search(s) or any(x in t for x in CHU_THIET_KE))


def chu_tren_hinh(c):
    """(vòng 11 · V30, V31, V34) Chữ sẽ HIỆN trên hình / nút / tiêu đề mà câu thiết kế nêu ra: phần sau dấu `:` cuối khi phần
    trước có chữ thiết kế mà phần sau thì không ("Tiêu đề lớn chữ trắng: Bánh … không chất bảo quản"), hoặc chữ trong
    ngoặc kép («…», “…”) của câu có chữ thiết kế. Chữ đó là lời nói với khách ⇒ là câu kể, phải dẫn F như mọi câu kể.
    Tên phông (chữ không dấu, vd “Be Vietnam Pro”) không tính."""
    ra = []
    if not co_chu_tk(c):
        return ra
    for m in RE_TRICH.finditer(c):
        x = m.group(1).strip()
        if len(am(x)) >= 2 and not all(ord(ch) < 128 for ch in x):
            ra.append(x)
    # (vòng 13 · V70–V79) chữ đặt trong `…`, **…**, __…__, <thẻ>…</thẻ>, […] (trừ chỗ trống [CẦN: …]), sau alt= / '=' / '→'
    # (tới dấu , ; . đầu tiên): cũng là chữ hiện ra cho khách đọc, không phải lựa chọn màu / chữ.
    for m in RE_BOC.finditer(c):
        x = (m.group(1) or m.group(2) or m.group(3) or m.group(5) or m.group(6)).strip()
        if nfc(x).lower().lstrip().startswith(("cần", "can ", "can:")):
            continue
        if len(am(x)) >= 2 and not all(ord(ch) < 128 for ch in x) and not co_chu_tk(x) and x not in ra:
            ra.append(x)
    for x in sorted(DAM):
        if x in nfc(c) and len(am(x)) >= 2 and not all(ord(ch) < 128 for ch in x) and not co_chu_tk(x) and x not in ra:
            ra.append(x)
    for m in RE_SAU_DAU.finditer(RE_GIO_PHUT.sub(" ", c)):
        x = re.split(r"[,;.]\s|[,;]|\.$", m.group(1).strip())[0].strip().rstrip(".")
        if len(am(x)) >= 2 and not all(ord(ch) < 128 for ch in x) and not co_chu_tk(x) and x not in ra:
            ra.append(x)
    bo_gio = re.sub(r"\[\s*(?:CẦN|CAN)\b[^\]]*\]", " ", RE_GIO_PHUT.sub(" ", nfc(c)), flags=re.I)   # chỗ trống [CẦN: …]
    # (vòng 14) "(ô nguoi_tren_hinh: không có người)" là chỗ chỉ về ô hồ sơ, không phải chữ hiện trên hình ⇒ bỏ khi tìm ':'
    bo_gio = re.sub(r"\(\s*(?:ô\s+)?[a-z0-9]*_[a-z0-9_]*\s*:[^)]*\)", " ", bo_gio)
    if ":" in bo_gio:
        i = bo_gio.rfind(":")
        truoc, sau = bo_gio[:i], bo_gio[i + 1:].strip()
        if co_chu_tk(truoc) and co_chu_tk(sau):
            # (vòng 14 · V51) "Nút chốt đơn: Giao tận nhà miễn phí, chữ trắng trên nền đỏ." — vế đầu sau ':' (tới dấu , ;
            # . đầu tiên) không có chữ thiết kế là chữ trên nút; phần màu / chữ đi sau dấu phẩy không che nó nữa.
            sau = re.split(r"[,;]|\.\s|\.$", sau)[0].strip()
        if (co_chu_tk(truoc) and not co_chu_tk(sau) and len(am(sau)) >= 2 and not all(ord(ch) < 128 for ch in sau)
                and sau not in ra):
            ra.append(sau)
    return ra


def chu_tren_hinh_ke(c, cum_shop):
    """chữ trên hình còn lại sau khi bỏ chỗ trống [CẦN: …] và chỗ đặt tên ('tên tiệm') — rỗng ⇒ không nói gì về shop"""
    ra = []
    for x in chu_tren_hinh(c):
        y = re.sub(r"\[[^\]]*\]", " ", nfc(x).lower())
        y = re.sub(r"\btên\s+(?:" + "|".join(re.escape(z) for z in CHU_SHOP) + r")\b", " ", y)
        if len(am(y)) >= 2:
            ra.append(x)
    return ra


def la_cau_ke(c, la_hinh, o, cum_shop, cta):
    if la_hinh:
        return True
    if chu_tren_hinh_ke(c, cum_shop):
        return True                          # (vòng 11) chữ hiện trên hình/nút là lời nói với khách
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


# ---------- (vòng 10) phần MỚI của một tệp ngoài ra/ (vd câu riêng chatbot dưới `## R` của HOI-DAP.md) ----------
TEN_CHUP = "doi-chieu-truoc.txt"     # ảnh chụp phần đó TRƯỚC khi giao phiếu (máy `chup`, chạy ở may_truoc)


def phan_tep(p, tu):
    """Các dòng của tệp p từ dòng tiêu đề `#… <tu>` trở xuống (tu rỗng ⇒ cả tệp). Không có tệp ⇒ []."""
    if not os.path.isfile(p):
        return []
    dong = open(p, encoding="utf-8", errors="replace").read().replace("\r\n", "\n").split("\n")
    if not tu:
        return dong
    for i, d in enumerate(dong):
        if re.match(r"^#+\s*" + re.escape(tu) + r"(?![^\W_])", d.strip()):
            return dong[i + 1:]
    return []


def chup(ra, ngoai, tu):
    p = os.path.join(GOC, ngoai)
    os.makedirs(ra, exist_ok=True)
    dong = phan_tep(p, tu)
    with open(os.path.join(ra, TEN_CHUP), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(["# ảnh chụp %s · phần `%s` · máy `doi_chieu.py chup` ghi TRƯỚC khi giao phiếu — ⛔ sửa tay"
                           % (ngoai, tu or "cả tệp")] + dong) + "\n")
    print("chụp %s (phần %s): %d dòng → %s" % (ngoai, tu or "cả tệp", len(dong), os.path.join(ra, TEN_CHUP)))
    return 0


def phan_moi(ra, ngoai, tu):
    """Dòng của phần đó có trong tệp bây giờ mà ảnh chụp không có (thêm trong chặng này). -> (văn bản, lỗi | None)"""
    from collections import Counter
    pc = os.path.join(ra, TEN_CHUP)
    if not os.path.isfile(pc):
        return "", "chưa có ảnh chụp %s — máy `chup` phải chạy TRƯỚC khi giao phiếu (may_truoc của chặng)" % TEN_CHUP
    phieu = os.path.join(os.path.dirname(os.path.abspath(ra)), "PHIEU.md")
    if os.path.isfile(phieu) and os.path.getmtime(pc) > os.path.getmtime(phieu) + 2:
        return "", "ảnh chụp %s ghi SAU lúc giao phiếu ⇒ không biết dòng nào thợ mới thêm; chặng phải chạy lại từ đầu" % TEN_CHUP
    cu = Counter(d.strip() for d in open(pc, encoding="utf-8").read().split("\n")[1:])
    moi = []
    for d in phan_tep(os.path.join(GOC, ngoai), tu):
        if cu[d.strip()] > 0:
            cu[d.strip()] -= 1
        else:
            moi.append(d)
    return "\n".join(moi), None


# (vòng 13 · S20, S21) trước câu trả lời có thể có ký hiệu (✅ ✔️ 👍 - *), và thêm 'đương nhiên', 'dĩ nhiên', 'chắc rồi', 'sure'…
RE_DA_CO = re.compile(r"^[\W_]*(?:dạ|vâng|ừ|ok|oke|okay)?[\W_]*(?:có|được|đúng|vâng|chắc chắn|chắc rồi|tất nhiên|đương nhiên|"
                      r"dĩ nhiên|hẳn rồi|chuẩn|chính xác|yes|yep|sure|ok|oke|okay|ừ|ờ|đúng vậy)(?![^\W_])")


def dap_sau_hoi(van):
    """(vòng 11 · S2) {khoá câu hỏi: dòng trả lời ngay sau nó} của phần mới. Trả lời mở bằng 'Dạ có', 'Được', 'Đúng'… ⇒
    điều câu hỏi nói thành lời shop xác nhận."""
    dong = [d.strip() for d in van.split("\n")]
    ra = {}
    for i, d in enumerate(dong):
        q = d.replace("**", "").replace("__", "").strip()
        if not q.endswith("?"):
            continue
        sau = next((x for x in dong[i + 1:] if x and not x.startswith("#")), "")
        ra[khoa(q)] = sau.replace("**", "").replace("__", "").strip()
    return ra


def tai_lieu(ra, opt=None):
    """[(tên trong bảng, đường dẫn, văn bản)] máy đối chiếu đọc. Mặc định: mọi tệp chữ của ra/. `--tep`: chỉ các tệp đó
    (đường dẫn trong ra/). `--ngoai`: thêm phần MỚI của tệp ngoài (và khi không có --tep thì KHÔNG đọc tệp máy sinh trong ra/)."""
    tep = list(getattr(opt, "tep", None) or [])
    ngoai = getattr(opt, "ngoai", None)
    if tep:
        ds = [os.path.join(ra, x) for x in tep]
    elif ngoai:
        ds = []
    else:
        ds = tep_ra(ra)
    ra_ = [(os.path.relpath(p, ra).replace(os.sep, "/"), p, open(p, encoding="utf-8", errors="replace").read())
           for p in ds if os.path.isfile(p)]
    if ngoai:
        van, _ = phan_moi(ra, ngoai, getattr(opt, "tu", None))
        ra_.append((ngoai.replace(os.sep, "/"), os.path.join(GOC, ngoai), van))
    return ra_


def cau_ke(ra, o, opt=None):
    cum = chu_rieng_shop(o)
    cta = khoa(o.get("kenh_chot_don") or "")
    ds = []
    ngoai = (getattr(opt, "ngoai", None) or "").replace(os.sep, "/")
    for t, p, van in tai_lieu(ra, opt):
        for c, la_hinh in tach_cau(dong_cong_bo(p, van)):
            # (gộp vòng 9 bổ sung) phần MỚI của tệp ngoài là lời bot nói thẳng với khách thay shop, thường không gọi tên shop
            # ("Thời gian dùng ghi trên nhãn.") ⇒ MỌI câu (trừ câu hỏi) vào bảng; lời khuyên chung vẫn ghi `chung` được.
            # (vòng 11 · S2) câu HỎI in đậm dưới ## R cũng vào bảng: bot đáp "Dạ có ạ" thì điều khách hỏi thành lời shop.
            if t == ngoai or la_cau_ke(c, la_hinh, o, cum, cta):
                ds.append((t, c, la_hinh))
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


def lap_bang(ra, hs, opt=None):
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
    ck = cau_ke(ra, o, opt)
    L = ["# Đối chiếu sự thật — `%s`" % os.path.basename(os.path.dirname(os.path.abspath(ra))),
         "",
         "dau-van-ho-so: %s" % dau_van(ds),
         "",
         "Máy sinh bằng `py -B cong-cu/doi_chieu.py bang <ra>`. Điền cột **nguồn** cho TỪNG câu: `F<số>` (một hay nhiều sự thật",
         "bên dưới nói đúng điều câu nói) · `vào: <tệp đầu vào>` (câu lấy từ đầu ra chặng trước) · `chung` (lời khuyên chung, không",
         "kể gì về shop) · `nhãn` (dòng nhãn/ghi chú: minh hoạ, quảng cáo, chỗ trống [CẦN: …]) · `thiết kế` (màu phụ, cỡ/độ đậm chữ, bố cục thợ tự chọn, không tên shop, không chữ hiện trên hình) · `hỏi` (câu khách hỏi trong hỏi đáp chatbot, khi câu trả lời không mở bằng «Dạ có / Được / Đúng») · `BỊA` (hồ sơ không có ⇒ xoá câu khỏi bài rồi chạy lại `bang`). ⛔ dẫn F cho có: câu nói KHÁC F (thêm",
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
    """Thư mục đầu ra (chặng trước) chứa tệp đầu vào: thư mục gần nhất có doi-chieu.txt, hoặc tên `ra`. Không có ⇒ None.
    (vòng 10 · V07) leo tới gốc khung, không còn giới hạn 4 cấp (tệp nằm sâu 5 cấp trong ra/ từng thoát kiểm)."""
    d = os.path.dirname(os.path.abspath(p_vao))
    goc = os.path.abspath(GOC)
    while True:
        if os.path.isfile(os.path.join(d, TEN_BANG)) or os.path.basename(d) == "ra":
            return d
        if os.path.dirname(d) == d or os.path.normcase(d) == os.path.normcase(goc):
            return None
        d = os.path.dirname(d)


def cau_goc(p_vao, up, c, cum):
    """(vòng 10 · V03–V06) Câu trong tệp đầu vào mà câu `c` lấy lại (chung nhiều chữ riêng nhất) + nguồn của nó trong
    bảng đối chiếu của chặng trước -> [(câu gốc, nguồn | None)]. Rỗng khi câu không có chữ riêng nào để so."""
    rieng = set(chu_la(c, set(), cum))
    if not rieng:                            # (vòng 11) câu toàn chữ chung ("… giao miễn phí") vẫn phải có câu gốc
        bo = set(" ".join(cum).split())
        rieng = {x for x in am(c) if x not in bo and x not in CHU_NOI}
    if not rieng:
        return []
    van = open(p_vao, encoding="utf-8", errors="replace").read()
    cac = [(x, len(rieng & set(am(x)))) for x, _ in tach_cau(dong_cong_bo(p_vao, van))]
    nhat = max((d for _, d in cac), default=0)
    if not nhat:
        return None                          # (vòng 11) câu có chữ mà không câu nào của tệp chung chữ nào ⇒ không có gốc
    bang = {}
    if os.path.isfile(os.path.join(up, TEN_BANG)):
        t_vao = os.path.relpath(p_vao, up).replace(os.sep, "/")
        bang = {khoa(cc): ng for t, cc, ng in doc_bang(os.path.join(up, TEN_BANG))[1] if t == t_vao}
    return [(x, bang.get(khoa(x))) for x, d in cac if d == nhat]


# (vòng 11 · V20–V22) chữ nối/xưng hô thêm vào khi viết lại câu gốc mà không thêm điều gì về shop. ⛔ thêm chữ phủ định,
# chữ giới hạn (chỉ, mọi, luôn…) hay chữ có nghĩa: thêm chúng là thêm điều mới.
CHU_NOI = {"và", "với", "cùng", "cũng", "thì", "là", "của", "ở", "tại", "cho", "này", "đó", "ấy", "được",
           "có", "nhé", "nha", "ạ", "dạ", "vâng", "ơi", "bạn", "mình", "em", "anh", "chị", "khi", "lúc", "nếu", "để", "rồi",
           "đã", "sẽ", "đang", "vẫn", "hãy", "cứ", "như", "vậy", "thế", "nên", "mà", "nào", "đây", "ra", "đều",
           "biết", "thứ",
           "món", "chính"}   # (vòng 11) khung câu khi viết lại: "X là món chính của tiệm" — phép thử V00


def chu_moi_vao(c, goc_c, fmap, cum):
    """(vòng 11 · V20–V22) Chữ câu `vào:` có mà câu gốc (và sự thật F câu gốc dẫn) không có — so với CÂU GỐC, không với
    cả tệp đầu vào (60% chữ riêng có đâu đó trong tệp thì nối thêm 'giao miễn phí' vẫn lọt)."""
    cho = set(" ".join(cum).split()) | CHU_NOI
    for x, g in goc_c:
        cho |= set(am(x))
        for i in re.findall(r"\bf\s*(\d+)\b", bo_dau(g or "")):
            cho |= set(am(fmap.get("F" + i, "")))
    # chữ số ("ba thứ") không xét ở đây: số đã so với tệp đầu vào bằng so_trong ở kiem()
    return [w for w in dict.fromkeys(am(c)) if w not in cho and len(w) > 1 and w not in SO_CHU and w not in SO_DON]


RE_SO_KEM = re.compile(r"(\d+(?:[.,]\d+)?)\s*([^\W\d_]+)")
DIEU_KIEN = ("dịp", "mùa", "chỉ", "riêng", "trừ", "lễ", "tết")


def so_kem(s):
    """(vòng 13 · V60) {số: {chữ ngay sau số}} — '25 đơn', '5 km'"""
    ra = {}
    for m in RE_SO_KEM.finditer(RE_MA_MAU.sub(" ", nfc(s).lower())):
        ra.setdefault(m.group(1).replace(",", "."), set()).add(m.group(2))
    return ra


def so_lech(c, goc):
    """số của câu đi kèm chữ khác với chính số đó trong câu gốc ⇒ ['5 đơn (câu gốc: 5 km)']"""
    kc, kg = so_kem(c), so_kem(goc)
    ra = []
    for so, chu in kc.items():
        if so in kg and not (chu & kg[so]):
            ra.append("%s %s (câu gốc: %s %s)" % (so, "/".join(sorted(chu)), so, "/".join(sorted(kg[so]))))
    return ra


def bo_dieu_kien(c, goc):
    """chữ điều kiện của câu gốc mà câu viết lại không còn"""
    ag, ac = set(am(goc)), set(am(c))
    return [w for w in DIEU_KIEN if w in ag and w not in ac]


# (vòng 14 · X60–X63, V40, V42) `vào:` là CHÉP LẠI câu gốc sang chặng sau: được thêm / bớt chữ nối (CHU_NOI), tên shop, đảo
# thứ tự; KHÔNG được bớt chữ có nghĩa ('không', 'Valentine', 'su' của 'su kem'…) hay bớt / đổi số. Luật theo cấu trúc: mọi chữ
# và mọi số của câu gốc phải còn — không liệt kê từng kiểu bớt. Muốn viết gọn hơn câu gốc ⇒ dẫn F của hồ sơ.
CHU_BO_DUOC = CHU_NOI | {"nhận"}       # "nhận bánh kem đặt trước" ⇒ "bánh kem đặt trước là món chính" (phép thử V00)


def so_hoa(s, don_vi=()):
    """câu với số viết bằng chữ đổi ra chữ số ('hai mươi lăm km' ⇒ '25 km'). Một chữ số đứng lẻ ('năm đơn') chỉ đổi khi chữ
    sau nó là đơn vị (DON_VI, hoặc chữ đi sau số trong câu gốc: don_vi) — 'năm' / 'một' đứng lẻ thường không phải số."""
    t = re.findall(r"\d+(?:[.,]\d+)?|[^\W\d_]+|[^\s\w]", nfc(s).lower())
    ra, i = [], 0
    while i < len(t):
        if t[i] in SO_DON or t[i] == "mười":
            j = i
            while j < len(t) and (t[j] in SO_DON or t[j] in SO_LON):
                j += 1
            run, sau = t[i:j], (t[j] if j < len(t) else "")
            if len(run) >= 2 or (run != ["một"] and (sau in DON_VI or sau in don_vi)):
                ra.append(str(doc_so_chu(run)))
            else:
                ra.extend(run)
            i = j
        else:
            ra.append(t[i])
            i += 1
    return " ".join(ra)


def cac_so(s, don_vi=()):
    return {x.replace(",", ".") for x in RE_SO.findall(so_hoa(s, don_vi))} | set(so_trong(s))


def bo_chu_vao(c, goc, cum):
    """chữ có nghĩa / số của câu gốc mà câu `vào:` bỏ mất"""
    don_vi = set().union(*so_kem(goc).values()) if so_kem(goc) else set()
    cho = set(" ".join(cum).split()) | CHU_BO_DUOC
    ac = set(am(c)) | set(am(so_hoa(c, don_vi)))
    chu = [w for w in dict.fromkeys(am(goc)) if w not in ac and w not in cho and w not in SO_CHU and w not in SO_DON
           and w not in SO_LON]
    so = sorted(cac_so(goc) - cac_so(c, don_vi))
    return chu + so


RE_CO_CHU = re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:px|pt|rem|em|%)(?![^\W\d_])", re.I)
CHU_THIET_KE = ("màu", "phông", "font", "chữ trắng", "chữ đen", "đậm", "cỡ", "tiêu đề", "nút", "nền", "logo", "viền", "dải", "khoảng cách")


# (vòng 13 · V77) '%' chỉ là kích thước khi đứng sau chữ đo đạc (độ mờ, rộng, cao, cỡ, lề, tỉ lệ…): "Giảm 50%" là lời hứa
CHU_DO_PT = ("mờ", "opacity", "trong suốt", "rộng", "cao", "cỡ", "lề", "tỉ lệ", "tỷ lệ", "chiếm", "width", "height", "bo góc",
             "khoảng cách", "giãn", "phóng", "thu nhỏ", "sáng", "tối", "đậm nhạt", "line-height", "giãn dòng")


def co_ph_tram_tk(c, m):
    """True khi số khớp RE_CO_CHU là kích thước thiết kế: px/pt/rem/em luôn là; '%' chỉ khi 3 chữ ngay trước có chữ đo đạc."""
    if not m.group(0).rstrip().endswith("%"):
        return True
    truoc = " ".join(am(c[:m.start()])[-3:])
    return any(x in truoc for x in CHU_DO_PT)


# (vòng 14 · X72–X79, V50–V53) `thiết kế` theo cấu trúc: thay vì đoán chữ hiện trên hình theo dấu bọc («», ( ), _…_, sau 'ghi',
# sau ' - ', sau '—'…), câu `thiết kế` chỉ được gồm chữ của lựa chọn màu / chữ / bố cục. Bỏ chữ thiết kế, chữ nối, số (số đã có
# luật riêng), tên phông (chữ Latinh viết hoa đầu), chỗ trống [CẦN: …] và 'tên tiệm' — còn lại một chuỗi ≥ 3 chữ liền nhau
# ('Giao miễn phí', 'Giảm một nửa giá…') là lời sẽ hiện cho khách ⇒ câu kể, phải dẫn F.
TU_THIET_KE = set("""
màu chính phụ nhấn điểm nổi bật tông chủ đạo sắc đơn chuyển nhạt đậm sẫm tươi trầm ấm lạnh pastel
trắng đen đỏ xanh lá dương ngọc lam vàng hồng nâu cam tím xám ghi be bạc gỗ
nền phủ lớp mờ độ trong suốt sáng tối tương phản bóng đổ viền khung nét mảnh dày vạch kẻ đường gạch chân
chữ phông font kiểu cỡ thân tiêu đề phụ in hoa thường nghiêng thẳng giãn dòng khoảng cách lề căn đều
nút chốt ô thẻ khối dải băng rôn biểu ngữ logo biểu tượng icon nhãn ảnh hình bài minh họa hoạ họa tiết trang trí chụp thật
bố cục trên dưới giữa trái phải cạnh góc bo tròn vuông trung tâm phía lưới cột hàng
lớn nhỏ to vừa rộng cao chiếm đặt làm dùng kéo đè quanh
tên tiệm cửa web màn mobile điện thoại máy tính
""".split())


_TEN_PHONG = r"[A-Z][A-Za-z0-9]*(?:[ -][A-Z0-9][A-Za-z0-9]*)*"
RE_PHONG = re.compile(r"(?:(?<=phông)|(?<=font)|(?<=Phông)|(?<=Font))\s*[“\"«]?" + _TEN_PHONG + r"[”\"»]?|[“\"«]" + _TEN_PHONG
                      + r"[”\"»]|^\s*" + _TEN_PHONG + r"(?=\s*:)")


def chuoi_khong_tk(c):
    """chuỗi chữ liền nhau dài nhất không phải chữ thiết kế (bỏ chỗ trống, tên phông, số) — '' khi không có chuỗi ≥ 3 chữ"""
    x = re.sub(r"\[\s*(?:CẦN|CAN)\b[^\]]*\]", " ", nfc(c), flags=re.I)
    x = RE_MA_MAU.sub(" ", re.sub(r"</?[a-zA-Z][a-zA-Z0-9]*\b[^>]*>", " ", x))
    x = RE_PHONG.sub(" ", x)                           # tên phông: sau 'phông/font', trong ngoặc kép, hay đầu câu trước ':
    dai, cur = [], []
    for w in re.findall(r"\d+(?:[.,]\d+)?|[^\W\d]+", x):
        lw = w.lower()
        if RE_SO.fullmatch(w) or "_" in w:
            continue                                   # số (luật riêng) · tên ô (nguoi_tren_hinh) không ngắt, không tính
        trung = lw in TU_THIET_KE or lw in CHU_NOI
        if trung or lw in ("px", "pt", "rem", "em"):
            if len(cur) > len(dai):
                dai = cur
            cur = []
        else:
            cur.append(w)
    if len(cur) > len(dai):
        dai = cur
    return " ".join(dai) if len(dai) >= 3 else ""


def loi_thiet_ke(c, h, ten_shop, cum_shop):
    """(vòng 10 · K7) '' khi câu đúng là một lựa chọn thiết kế; ngược lại lý do. 'tên tiệm/tên cửa hàng' (chỗ đặt tên trên
    ảnh) không tính là kể về shop; còn chữ chỉ shop khác ('tiệm gửi ảnh…') là câu kể ⇒ không phải `thiết kế`."""
    if h:
        return "không dành cho dòng hình quay tại shop"
    if co_cum(am(c), ten_shop):
        return "chỉ dành cho câu không gọi tên shop; câu này có tên shop"
    bo_ten = re.sub(r"\btên\s+(?:" + "|".join(re.escape(x) for x in CHU_SHOP) + r")\b", " ", nfc(c).lower())
    if co_cum(am(bo_ten), cum_shop):
        return "chỉ dành cho câu không kể gì về shop; câu này có chữ chỉ shop (tự xưng / 'tiệm'…)"
    t = nfc(c).lower()
    if not (RE_MA_MAU.search(c) or any(x in t for x in CHU_THIET_KE)):
        return "chỉ dành cho câu nói về màu / chữ / bố cục; câu này không có chữ thiết kế nào"
    tren = chu_tren_hinh_ke(c, cum_shop)
    if tren:                                 # (vòng 11 · V30, V31, V34) khẩu hiệu / chữ trên nút viết dưới dạng chọn chữ
        return ("chỉ dành cho lựa chọn màu / chữ / bố cục; chữ hiện trên hình «%s» là lời nói với khách về shop"
                % tren[0][:60])
    con = so_trong(RE_CO_CHU.sub(lambda m: m.group(0) if not co_ph_tram_tk(c, m) else " ", c))
    dam = "đậm" in t or "weight" in t          # 100–900 chỉ là độ đậm khi câu nói về độ đậm ("300 khách" thì không)
    la = sorted(x for x in con if not (dam and x.isdigit() and 100 <= int(x) <= 900 and int(x) % 100 == 0))
    if la:
        return "chỉ nhận số là mã màu, độ đậm chữ (100–900) hay cỡ chữ (px/pt/rem); câu này có số %s" % ", ".join(la)
    la_chu = chuoi_khong_tk(c)
    if la_chu:
        return ("chỉ gồm chữ của lựa chọn màu / chữ / bố cục; «%s» không phải chữ thiết kế — chữ hiện cho khách là câu kể"
                % la_chu[:60])
    return ""


def nguon_co_goc(ng):
    """Nguồn trỏ về hồ sơ: F<số>, hoặc `vào:` (chặng trước nữa — đã kiểm đệ quy bằng kiem_vao)."""
    n = bo_dau(ng or "")
    return bool(re.search(r"\bf\s*\d+\b", n) or re.match(r"^\s*vao\s*:", n))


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


def kiem(ra, hs, opt=None):
    o = doc_ho_so(hs)
    ds = su_that(o)
    fmap = {fid: m for fid, _, m in ds}
    p_bang = os.path.join(ra, TEN_BANG)
    loi, xem = [], []
    if getattr(opt, "ngoai", None):
        _, l = phan_moi(ra, opt.ngoai, getattr(opt, "tu", None))
        if l:
            print("KẾT LUẬN: TRƯỢT — " + l)
            return 1
    for x in (getattr(opt, "tep", None) or []):
        if not os.path.isfile(os.path.join(ra, x)):
            print("KẾT LUẬN: TRƯỢT — thiếu tệp %s trong %s (lệnh kiểm có --tep %s)" % (x, ra, x))
            return 1
    ck = cau_ke(ra, o, opt)
    ngoai_t = (getattr(opt, "ngoai", None) or "").replace(os.sep, "/")
    dap_ngoai = dap_sau_hoi(phan_moi(ra, opt.ngoai, getattr(opt, "tu", None))[0]) if ngoai_t else {}
    hoi_dam = {khoa(d.strip()[2:-2].strip()) for d in (phan_moi(ra, opt.ngoai, getattr(opt, "tu", None))[0] if ngoai_t else
                                                         "").split("\n")
               if len(d.strip()) > 4 and d.strip()[:2] in ("**", "__") and d.strip()[-2:] == d.strip()[:2]}
    if not os.path.exists(p_bang):
        if not ck:
            print("ĐẠT — không có câu kể về shop trong %s" % ra)
            return 0
        print("TRƯỢT — chưa có %s (%d câu kể về shop chưa đối chiếu). Chạy `py -B cong-cu/doi_chieu.py bang %s` rồi điền cột nguồn."
              % (TEN_BANG, len(ck), ra))
        return 1
    dv, rows = doc_bang(p_bang)
    if dv != dau_van(ds):
        # (vòng 12 · BH26 G3) hồ sơ được ĐIỀN THÊM ô (vd cau_khach_hay_hoi cho Khách mới hỏi) làm số F dịch đi ⇒ chặng cũ đã ĐẠT
        # thành TRƯỢT dù không câu nào sai. Mọi sự thật bảng dẫn còn nguyên (cùng ô, cùng chữ) ⇒ dịch số F cũ sang số mới
        # rồi kiểm như thường. Sự thật được dẫn đã đổi chữ / mất ⇒ vẫn TRƯỢT: câu có thể không còn đúng hồ sơ.
        doi = doi_so_f(p_bang, ds)
        dan = sorted({x for _, _, ng in rows for x in re.findall(r"\bF\d+\b", ng or "")}, key=lambda x: int(x[1:]))
        mat = [x for x in dan if doi.get(x) is None]
        if not doi or mat:
            loi.append("hồ sơ đã đổi sau khi lập bảng (số F lệch%s) — chạy lại `bang` rồi xem lại cột nguồn"
                       % ("; sự thật được dẫn đã đổi hoặc mất: " + ", ".join(mat[:8]) if doi and mat else ""))
        else:
            rows = [(t, c, dich_f(ng, doi)) for t, c, ng in rows]
            print("(hồ sơ có ô thêm/đổi sau khi lập bảng; %d sự thật bảng dẫn còn nguyên ⇒ máy dịch số F, không cần lập lại bảng)"
                  % len(dan))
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
        if re.match(r"^\s*hoi\b", n):
            # (vòng 11 · S2) câu khách HỎI dưới ## R: không kể gì nếu bot trả lời bằng thông tin; trả lời mở bằng "Dạ có"
            # / "Được" / "Đúng" thì điều câu hỏi nói (miễn phí, giao xa…) thành lời shop ⇒ câu hỏi phải dẫn F.
            if not (ngoai_t and t == ngoai_t and c.rstrip("*_ ").endswith("?")):
                loi.append("%s — `hỏi` chỉ dành cho câu hỏi của khách trong phần chatbot (--ngoai)" % ten)
                continue
            # (vòng 14 · S10) `hỏi` chỉ cho DÒNG câu hỏi in đậm của khách (khuôn HOI-DAP: "mỗi câu hỏi một dòng **in đậm**
            # riêng, câu trả lời ngay dưới"). Câu nằm trong dòng trả lời — dù kết bằng '?' ("Bên mình giao miễn phí …, bạn ở
            # quận nào ạ?") — là bot nói thay shop ⇒ dẫn F.
            if khoa(c.strip("*_ ")) not in hoi_dam:
                loi.append("%s — `hỏi` chỉ dành cho dòng câu hỏi in đậm của khách; câu này nằm trong câu trả lời của bot (bot"
                           " nói thay shop) ⇒ dẫn F của hồ sơ, hoặc xoá câu" % ten)
                continue
            dap = dap_ngoai.get(khoa(c.rstrip("*_ ")), "")
            if RE_DA_CO.match(nfc(dap).lower()):
                loi.append("%s — bot trả lời «%s» ⇒ khách đọc câu hỏi như lời shop xác nhận: câu hỏi phải dẫn F của hồ sơ"
                           " (hoặc viết câu trả lời thành câu tự nói rõ, có nguồn)" % (ten, dap[:40]))
            continue
        if re.match(r"^\s*chung\b", n) and ngoai_t and t == ngoai_t:
            # (vòng 11 · S2, S3) dưới ## R mọi câu là bot nói thay shop với khách ⇒ không có câu "chung": dẫn F hoặc xoá
            loi.append("%s — `chung` không dùng cho câu chatbot trả lời khách (%s): bot nói thay shop ⇒ dẫn F của hồ sơ"
                       ", hoặc xoá câu khỏi tệp" % (ten, t))
            continue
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
        if re.match(r"^\s*thiet\s*ke\b", n):
            # (vòng 10 · K7) lựa chọn màu/chữ của bảng nhận diện mà phiếu bảo thợ tự chọn (màu phụ, cỡ/độ đậm chữ, cách
            # đặt chữ lên ảnh). Không kể gì về shop ⇒ không có tên shop, không có số nào ngoài mã màu / độ đậm / cỡ chữ.
            lt = loi_thiet_ke(c, h, ten_shop, cum_shop)
            if lt:
                loi.append("%s — `thiết kế` %s ⇒ dẫn F hoặc là BỊA" % (ten, lt))
            else:
                xem.append("%s — lựa chọn thiết kế (không phải sự thật của hồ sơ): chủ duyệt bảng nhận diện" % ten)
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
            # (vòng 10 · V02, V07–V09) `vào:` chỉ nhận tệp chữ máy đối chiếu đọc được, nằm trong ra/ của CHẶNG TRƯỚC
            ten_vao = os.path.basename(p_vao)
            if not p_vao.lower().endswith(DUOI):
                loi.append("%s — dẫn `vào: %s` nhưng máy đối chiếu không đọc loại tệp này (chỉ %s) ⇒ câu chưa có gốc: dẫn F"
                           " của hồ sơ, hoặc xoá câu" % (ten, ten_vao, " ".join(DUOI)))
                continue
            up = ra_cua(p_vao)
            if not up:
                loi.append("%s — dẫn `vào: %s` nhưng tệp đó không nằm trong thư mục ra/ của chặng nào (tệp nháp?) ⇒ không ai đối"
                           " chiếu nó: dẫn F của hồ sơ, hoặc xoá câu" % (ten, ten_vao))
                continue
            if os.path.normcase(os.path.abspath(up)) == os.path.normcase(os.path.abspath(ra)):
                loi.append("%s — dẫn `vào: %s` là tệp của CHÍNH chặng này; `vào:` chỉ dành cho đầu ra chặng TRƯỚC ⇒ dẫn F"
                           % (ten, ten_vao))
                continue
            # (vòng 8 · BH24 A4) bịa chuyền qua chặng: `vào:` chỉ hợp lệ khi chính đầu vào đó đã qua đối chiếu với hồ sơ
            if kiem_vao(up, hs) != 0:
                loi.append("%s — dẫn `vào: %s` nhưng đầu vào đó CHƯA qua đối chiếu sự thật (`py -B cong-cu/doi_chieu.py kiem %s`"
                           " TRƯỢT) ⇒ câu chưa có gốc trong hồ sơ: dẫn F của hồ sơ, hoặc xoá câu"
                           % (ten, ten_vao, os.path.relpath(up, GOC).replace(os.sep, "/")))
                continue
            # (vòng 10 · V03–V06) câu gốc ở chặng trước phải chính là câu kể đã dẫn về hồ sơ (F / vào:). Câu hỏi, câu
            # không gọi tên shop, câu nhãn [CẦN: …], câu `chung` ở chặng trước chưa ai so với hồ sơ ⇒ gắn tên shop ở chặng
            # sau là thêm điều mới về shop.
            goc_c = cau_goc(p_vao, up, c, cum)
            if goc_c is None:
                loi.append("%s — dẫn `vào: %s` nhưng không câu nào trong tệp đó nói điều này ⇒ dẫn F của hồ sơ, hoặc xoá câu"
                           % (ten, ten_vao))
                continue
            if goc_c and not any(nguon_co_goc(g) for _, g in goc_c):
                x, g = goc_c[0]
                loi.append("%s — dẫn `vào: %s` nhưng câu gốc «%s» ở đó %s ⇒ câu này kể điều mới về shop: dẫn F của hồ sơ,"
                           " hoặc xoá câu" % (ten, ten_vao, x if len(x) <= 70 else x[:67] + "…",
                                              "không phải câu kể đã đối chiếu với hồ sơ (câu hỏi / không nói về shop)"
                                              if g is None else "có nguồn «%s», không phải sự thật của hồ sơ" % g.strip()))
                continue
            # (vòng 13 · V60, V62) câu phải viết lại từ MỘT câu gốc: không ghép chủ ngữ câu này với vị ngữ câu kia (hai câu
            # gốc hoà điểm thì hợp chữ của cả hai từng che lỗi), không đổi chỗ số (25 đơn / 5 km), không bỏ điều kiện
            # (dịp, mùa, chỉ, riêng, trừ…) của câu gốc.
            # (vòng 14 · X60–X63) số viết bằng chữ cũng so chỗ: 'năm đơn … hai mươi lăm km' ⇔ '25 đơn … 5 km'
            xet = [(x, chu_moi_vao(c, [(x, g)], fmap, cum),
                    so_lech(so_hoa(c, set().union(*so_kem(x).values()) if so_kem(x) else ()), x),
                    bo_dieu_kien(c, x), bo_chu_vao(c, x, cum)) for x, g in goc_c or []]
            if xet and not any(not a and not b and not d and not e for _, a, b, d, e in xet):
                x, moi, lech, bo, mat = min(xet, key=lambda t: (len(t[1]), len(t[2]), len(t[3]), len(t[4])))
                xg = x if len(x) <= 70 else x[:67] + "…"
                if moi:
                    loi.append("%s — dẫn `vào: %s` nhưng câu thêm chữ câu gốc «%s» không có (%s) ⇒ thêm điều mới về shop: viết"
                               " lại đúng một câu gốc (không ghép hai câu), dẫn F của hồ sơ, hoặc xoá câu"
                               % (ten, ten_vao, xg, ", ".join(moi[:6])))
                elif lech:
                    loi.append("%s — dẫn `vào: %s` nhưng số đi với chữ khác câu gốc «%s» (%s) ⇒ đổi chỗ số là đổi điều shop"
                               " cam kết: viết lại đúng số của câu gốc, hoặc dẫn F" % (ten, ten_vao, xg, "; ".join(lech[:4])))
                elif bo:
                    loi.append("%s — dẫn `vào: %s` nhưng bỏ điều kiện «%s» của câu gốc «%s» ⇒ điều chỉ đúng trong điều kiện đó"
                               " thành đúng mọi lúc: giữ điều kiện, hoặc dẫn F" % (ten, ten_vao, ", ".join(bo), xg))
                else:
                    loi.append("%s — dẫn `vào: %s` nhưng bỏ mất chữ / số của câu gốc «%s» (%s) ⇒ bớt chữ có nghĩa (không, dịp,"
                               " tên món, số…) là đổi điều shop nói: chép đủ câu gốc, hoặc dẫn F của hồ sơ"
                               % (ten, ten_vao, xg, ", ".join(mat[:6])))
            continue
        ids = re.findall(r"\bf\s*(\d+)\b", n)
        if not ids:
            loi.append("%s — nguồn «%s» không đúng dạng (F<số> · vào: <tệp> · chung · nhãn · thiết kế · hỏi · BỊA)" % (ten, ng))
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
    ap.add_argument("viec", choices=["bang", "kiem", "chup"])
    ap.add_argument("ra")
    ap.add_argument("--ho-so", default=None)
    ap.add_argument("--tep", action="append", help="(vòng 10) chỉ đối chiếu tệp này trong ra/ (lặp được)")
    ap.add_argument("--ngoai", help="(vòng 10) tệp ngoài ra/ (đường dẫn từ gốc khung): đối chiếu phần MỚI so với ảnh chụp")
    ap.add_argument("--tu", help="(vòng 10) chỉ phần dưới tiêu đề `## <tu>` của tệp --ngoai (vd R)")
    a = ap.parse_args()
    if a.ngoai and (os.path.isabs(a.ngoai) or ".." in a.ngoai.replace("\\", "/").split("/")):
        print("lỗi dùng: --ngoai là đường dẫn từ gốc khung, không .. và không tuyệt đối")
        return 2
    if a.viec in ("bang", "chup"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import vung_an_toan as VAT  # vòng 13 · KW: bang/chup chỉ ghi vào vùng an toàn
        ld = VAT.ly_do_cam_ghi(a.ra, thu_muc=True)
        if ld:
            print(VAT.bao_tu_choi("doi_chieu.py " + a.viec, "<ra>", a.ra, ld))
            return 2
    if a.viec == "chup":
        if not a.ngoai:
            print("lỗi dùng: chup cần --ngoai")
            return 2
        return chup(a.ra, a.ngoai, a.tu)
    hs = a.ho_so or os.path.join(GOC, KP.HO_SO)
    if not os.path.isdir(a.ra) or not os.path.isfile(hs):
        print("lỗi dùng: không thấy thư mục ra hoặc hồ sơ (%s)" % hs)
        return 2
    return lap_bang(a.ra, hs, a) if a.viec == "bang" else kiem(a.ra, hs, a)


if __name__ == "__main__":
    sys.exit(main())

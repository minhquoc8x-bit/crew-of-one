#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""soi_khuyen_cao.py — KHỐI KHUYẾN CÁO tách khỏi phần văn (Duet B vòng 3 · 13/12/2026).

Vì sao có máy này. Ngành có câu luật BẮT quảng cáo phải có (ô hồ sơ `cau_bat_buoc`, vd thực phẩm bảo vệ sức khoẻ:
"Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh") thì câu đó chứa đúng chữ mà phần văn
bị cấm ("chữa bệnh", "thay thế thuốc", "tốt nhất"…). Máy chấm so chuỗi con, nên vòng 2 phải cấm cụm hẹp thay chữ trần —
và bài "viên uống mới, chữa bệnh gan rất tốt" lọt (nghiệm thu vòng 2, 13/12).
Vòng 3 tách hai thứ ra bằng ĐỊNH DẠNG, không sửa máy chấm:
  - câu luật nằm trong một KHỐI KHUYẾN CÁO riêng, bước đồng bộ (`dong_bo_nganh.py --ghi`) sinh sẵn ở ô `khuyen_cao`;
  - mọi chỗ còn lại của tệp (phần văn) bị cấm lại CHỮ TRẦN của ô `chu_cam_nganh`.

Khối khuyến cáo:
  bài mạng xã hội (.md) — MỘT dòng mở đầu bằng dấu trích `>`:   > **Khuyến cáo:** <ô khuyen_cao>
      (`soi_bai_fb.py` bỏ đúng dòng khối này khỏi phần văn; dòng `>` khác trong văn vẫn bị soi — vòng 5)
      HOẶC (vòng 7) các câu luật viết liền nhau ngay trong văn, đủ mọi câu, giữa các câu không xen chữ nào khác
      (thứ tự nào cũng được) — bài dán lên Facebook không hiện markdown, câu thường là cách chủ shop hay viết.
      Thiếu câu / xen chữ ⇒ vẫn là câu luật nằm trong văn (cau-ngoai-khoi), chữ cấm trong câu vẫn bị tính.
  trang web (.html)     — một thẻ có lớp `khuyen-cao`:  <p class="khuyen-cao"><strong>Khuyến cáo:</strong> <ô khuyen_cao></p>

Máy chặn (mã lỗi, dùng chung với `thu_nganh.py`, `dong_bo_nganh.py`):
  tu-cam-nganh         chữ của ô chu_cam_nganh nằm NGOÀI khối khuyến cáo (cả dòng `>` khác, cả chú thích <!-- -->)
  cau-ngoai-khoi       câu luật viết ngay trong phần văn (phải chuyển vào khối — ở phần văn nó chứa chữ cấm)
  khoi-khuyen-cao-la   trong khối có chữ khác ngoài các câu luật (chặn lách: nhét lời quảng cáo vào khối)
  thieu-khuyen-cao     bài đăng (bai-fb-*.md, carousel-*.md, *.html) thiếu khối, hoặc khối thiếu câu luật nào
Ô `khuyen_cao_khi` (đồng bộ từ tệp ngành): `mọi bài` (hoặc trống) ⇒ mọi bài đăng phải có khối; danh sách chữ
(vd mẹ & bé: `ăn dặm · thức ăn bổ sung · …`) ⇒ chỉ bài có một chữ đó mới phải có khối. Chữ cấm trần thì luôn chặn.
Hồ sơ không có câu bắt buộc (`cau_bat_buoc: không`) ⇒ máy chỉ chặn chữ cấm ngành trong CẢ tệp
(đúng như dòng khong_co_chu của KIEM-CHUNG cho hồ sơ đó) — không đòi khối.
Hồ sơ cũ THIẾU ô cau_bat_buoc ⇒ CHẶN, bảo chạy bước đồng bộ (thiếu ô thì mọi dòng `@khi: cau_bat_buoc = không` không áp).

Chạy (từ gốc khung):
  py -B phong/noi-dung-social/cong-cu/soi_khuyen_cao.py <tệp | thư mục ra> … [--ho-so P] [--khong-co-thi-bo-qua] [--chi-html] [--dong]
    --chi-html  chỉ soi .html/.htm (phòng Web)
    --dong   in đúng dòng khối khuyến cáo (bài mạng xã hội + web) theo hồ sơ rồi thoát
Mã thoát: 0 = đạt · 1 = có lỗi chặn · 2 = không có tệp (trừ khi --khong-co-thi-bo-qua ⇒ KHÔNG ÁP, 0) / sai tham số.
Chỉ thư viện chuẩn, không ghi tệp nào.
"""
import fnmatch
import glob
import html
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402

MAU_BAI = ("bai-fb-*.md", "carousel-*.md")          # bài đăng: phải có khối
DUOI = (".md", ".html", ".htm")
RE_KHOI_MD = re.compile(r"^\s*>\s*\*\*\s*Khuyến cáo\s*:?\s*\*\*\s*:?(.*)$", re.M)
RE_KHOI_HTML = re.compile(r"<(\w+)\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bkhuyen-cao\b[^\"']*[\"'][^>]*>(.*?)</\1\s*>", re.S | re.I)
RE_THE = re.compile(r"<[^>]+>")
RE_BO_HTML = re.compile(r"<(script|style)\b.*?</\1\s*>", re.S | re.I)
RE_DAU = re.compile(r"[\s.,;:!?…\"'“”‘’()\[\]*_`\-–—]+")
RE_BAI_TUAN = re.compile(r"^### Bài \d+ ·", re.M)


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def gon(s):
    """So khớp: NFC, chữ thường, khoảng trắng gộp một."""
    return re.sub(r"\s+", " ", nfc(s).lower()).strip()


def ds(v):
    v = (v or "").strip()
    if not v or KP.RE_KHUON.search(v) or v.lower() in KP.TRONG:
        return []
    return [x.strip() for x in v.split(" · ") if x.strip()]


def van_khuyen_cao(cau):
    """Các câu luật -> chữ của khối (một dòng). Câu đã có dấu chấm thì giữ."""
    return " ".join(c if c.rstrip()[-1:] in ".!?" else c.rstrip() + "." for c in cau)


def dong_khoi(cau):
    v = van_khuyen_cao(cau)
    return "> **Khuyến cáo:** " + v, '<p class="khuyen-cao"><strong>Khuyến cáo:</strong> %s</p>' % html.escape(v, quote=False)


def mau_cau(c):
    """Câu luật -> regex khớp không phân biệt hoa thường, khoảng trắng mềm, dấu chấm cuối tuỳ."""
    tu = [re.escape(x) for x in gon(c).rstrip(".").split(" ")]
    return re.compile(r"\s+".join(tu) + r"\.?")


def doan_cau_luat(van, cau):
    """(vòng 7) Đoạn trong văn chứa ĐỦ mọi câu luật, mỗi câu đúng một lần, LIỀN NHAU (thứ tự nào cũng được, giữa hai câu chỉ
    có dấu câu / khoảng trắng) -> list (đầu, cuối). Luật đòi câu phải CÓ trong quảng cáo, không đòi định dạng; bài đăng
    Facebook/Zalo không hiện markdown, nên chủ chép câu luật thành một câu thường trong bài là đúng luật.
    Thiếu một câu, hay xen chữ khác giữa các câu ⇒ không phải khối (máy báo như cũ: cau-ngoai-khoi / thieu-khuyen-cao)."""
    if not cau:
        return []
    hop = re.compile("|".join("(%s)" % mau_cau(c).pattern for c in cau), re.I)
    khop = [(m.start(), m.end(), next(i for i, g in enumerate(m.groups()) if g is not None)) for m in hop.finditer(van)]
    chuoi, cur = [], []
    for s, e, i in khop:
        khe = van[cur[-1][1]:s] if cur else None
        if cur and (khe == "" or RE_DAU.fullmatch(khe)):
            cur.append((s, e, i))
        else:
            if cur:
                chuoi.append(cur)
            cur = [(s, e, i)]
    if cur:
        chuoi.append(cur)
    return [(r[0][0], r[-1][1]) for r in chuoi if len(r) == len(cau) and {i for _, _, i in r} == set(range(len(cau)))]


def bo_cau_luat(van, cau):
    """(vòng 7) -> (các đoạn câu luật viết liền trong văn, văn đã bỏ các đoạn đó). Dùng chung cho soi_bai_fb."""
    doan = doan_cau_luat(van, cau)
    lay = [van[a:b] for a, b in doan]
    for a, b in reversed(doan):
        van = van[:a] + "\n" + van[b:]
    return lay, van


def tach(van, la_html):
    """-> (danh sách chữ trong khối, phần còn lại người đọc thấy + chú thích). Chữ đã gon()."""
    if la_html:
        s = RE_BO_HTML.sub(" ", van)
        khoi = [m.group(2) for m in RE_KHOI_HTML.finditer(s)]
        con = RE_KHOI_HTML.sub("\n", s)
        sach = lambda x: gon(html.unescape(RE_THE.sub(" ", x)))  # noqa: E731
        nhan = re.compile(r"^\s*khuyến cáo\s*:?\s*")   # nhãn <strong>Khuyến cáo:</strong> không phải chữ lạ
        return [nhan.sub("", sach(k), count=1) for k in khoi], gon_dong(KP.chu_html(con))
    khoi = [m.group(1) for m in RE_KHOI_MD.finditer(van)]
    con = RE_KHOI_MD.sub("\n", van)
    return [gon(k) for k in khoi], gon_dong(con)


def gon_dong(s):
    """gon() từng dòng, giữ xuống dòng (vòng 6: ranh giới vế câu cho máy nhận câu phủ định)."""
    return "\n".join(x for x in (gon(d) for d in nfc(s).splitlines()) if x)


def can_khoi(van, o):
    """Bài này có phải mang khối không — theo ô khuyen_cao_khi."""
    khi = ds(o.get("khuyen_cao_khi"))
    if not khi or any(gon(x) == "mọi bài" for x in khi):
        return True
    g = KP.ban_so_cap(van)
    return any(KP.co_chu_cam(g, x, da_so=True) for x in khi)


def soi_van(van, o, la_bai=True, la_html=False, xem=None):
    """Một bài (chữ) -> list (mã, lời). Rỗng = đạt. o = ô hồ sơ (dict).
    xem (list, tuỳ chọn): nhận lời nhắc người duyệt — chữ cấm chỉ nằm trong câu phủ định / từ chối / khuyên hỏi bác sĩ
    (vòng 6 kênh 1, KP.phan_loai_chu_cam) thì không chặn mà ghi vào đây."""
    cau = ds(o.get("cau_bat_buoc"))
    cam = ds(o.get("chu_cam_nganh"))
    kl = KP.khong_lam_ho_so(o)
    loi = []

    def cam_trong(chu_doc, x, ten):
        lop = KP.phan_loai_chu_cam(chu_doc, x, kl)
        if lop == "xem" and xem is not None:
            xem.append(("tu-cam-nganh", "Chữ cấm ngành '%s'%s chỉ nằm trong câu phủ định / từ chối / khuyên hỏi bác sĩ — "
                        "người duyệt đọc lại câu đó" % (x, ten)))
        return lop == "cam"
    if not cau:   # không có câu bắt buộc: chữ cấm ngành áp cả tệp, như dòng khong_co_chu của KIEM-CHUNG
        toan = KP.chu_html(van) if la_html else van
        for x in cam:
            if cam_trong(toan, x, ""):   # vòng 5 kênh 1: bản so chung · vòng 6: câu phủ định ⇒ người duyệt
                loi.append(("tu-cam-nganh", "Chữ cấm ngành '%s'" % x))
        return loi
    khoi, con = tach(van, la_html)
    if not la_html:   # vòng 7: câu luật viết liền thành câu thường trong bài (không dấu `>`) cũng là khối khuyến cáo
        lien, con = bo_cau_luat(con, cau)
        khoi += [gon(x) for x in lien]
    mau = [(c, mau_cau(c)) for c in cau]
    # 1. khối chỉ chứa câu luật
    for k in khoi:
        du = k
        for _, m in mau:
            du = m.sub(" ", du)
        du = RE_DAU.sub(" ", du).strip()
        if du:
            loi.append(("khoi-khuyen-cao-la", "Khối khuyến cáo có chữ ngoài câu luật: '%s' — khối chỉ chép đúng ô khuyen_cao" % du[:80]))
    # 2. câu luật nằm trong phần văn — chỉ câu CHỨA chữ cấm ngành (câu ngắn như "Thực phẩm bảo vệ sức khỏe" viết
    #    trong văn là chuyện thường, không chặn oan)
    for c, m in mau:
        if any(gon(x) in gon(c) for x in cam) and m.search(con):
            loi.append(("cau-ngoai-khoi", "Câu luật \"%s…\" viết trong phần văn — chuyển vào khối khuyến cáo (%s)"
                        % (c[:50], "thẻ class=\"khuyen-cao\"" if la_html else "dòng `> **Khuyến cáo:** …`")))
            con = m.sub(" ", con)   # đã báo — không báo trùng thành chữ cấm
    # 3. chữ trần bị cấm lại ở mọi chỗ ngoài khối (so trên bản chuẩn dùng chung — vòng 5 kênh 1)
    for x in cam:
        if cam_trong(con, x, " ngoài khối khuyến cáo"):
            loi.append(("tu-cam-nganh", "Chữ cấm ngành '%s' ngoài khối khuyến cáo" % x))
    # 4. bài đăng phải có khối đủ câu
    if la_bai and (khoi or can_khoi(van, o)):
        gop = " ".join(khoi)
        thieu = [c for c, m in mau if not m.search(gop)]
        if not khoi:
            md, ht = dong_khoi(cau)
            loi.append(("thieu-khuyen-cao", "Bài thiếu khối khuyến cáo — thêm dòng: %s" % (ht if la_html else md)))
        elif thieu:
            loi.append(("thieu-khuyen-cao", "Khối khuyến cáo thiếu câu: %s" % " · ".join(t[:50] for t in thieu)))
    return loi


def tach_bai_tuan(van):
    """Tệp tuần `bai-cho-dang/YYYY-Www.md` (nhiều `### Bài N ·`) -> các khối; tệp một bài -> [cả tệp]."""
    vt = [m.start() for m in RE_BAI_TUAN.finditer(van)]
    if not vt:
        return [van]
    return [van[v:(vt[i + 1] if i + 1 < len(vt) else len(van))] for i, v in enumerate(vt)]


def la_bai_dang(p):
    ten = os.path.basename(p).lower()
    return ten.endswith((".html", ".htm")) or any(fnmatch.fnmatchcase(ten, m) for m in MAU_BAI)


def soi_tep(p, o, xem=None):
    with open(p, encoding="utf-8", errors="replace") as f:
        van = nfc(f.read())
    la_html = p.lower().endswith((".html", ".htm"))
    if la_html:
        return soi_van(van, o, True, True, xem)
    khoi = tach_bai_tuan(van)
    if not RE_BAI_TUAN.search(van):   # tệp không có khối `### Bài N ·` ⇒ cả tệp là một bài (đòi khối nếu tên là bài đăng)
        return soi_van(van, o, la_bai_dang(p), xem=xem)
    # vòng 5: tệp tuần chỉ MỘT khối `### Bài 1 ·` trước đây rơi vào nhánh trên ⇒ tên không phải bai-fb-* ⇒ không đòi khối
    loi = []
    for i, k in enumerate(khoi, 1):   # bài chưa viết (dòng **Văn:** [ ] chưa viết) không đòi khối
        chua = re.search(r"^\*\*Văn:\*\*.*\[ \] chưa viết", k, re.M)
        loi += [(m, "Bài %d · %s" % (i, l)) for m, l in soi_van(k, o, not chua, xem=xem)]
    return loi


def tim_tep(dich, duoi=DUOI):
    if os.path.isfile(dich):
        return [dich] if dich.lower().endswith(duoi) else []
    ra = []
    for d in duoi:
        ra += glob.glob(os.path.join(dich, "**", "*" + d), recursive=True)
    return sorted(p for p in set(ra) if not KP.LOI_KHAI.match(os.path.basename(p)))


def main(a):
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    bo_qua = "--khong-co-thi-bo-qua" in a
    p_hs = os.path.abspath(a[a.index("--ho-so") + 1]) if "--ho-so" in a else os.path.join(GOC, KP.HO_SO)
    o = KP.doc_ho_so(p_hs) if os.path.isfile(p_hs) else {}
    cau = ds(o.get("cau_bat_buoc"))
    if "--dong" in a:
        if not cau:
            print("Hồ sơ không có câu bắt buộc (ô cau_bat_buoc) — bài không cần khối khuyến cáo.")
            return 0
        md, ht = dong_khoi(cau)
        print("Bài mạng xã hội:\n" + md + "\nTrang web:\n" + ht)
        return 0
    vt = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1] == "--ho-so")]
    if not vt:
        print(__doc__)
        return 2
    duoi = (".html", ".htm") if "--chi-html" in a else DUOI
    tep = [t for d in vt for t in tim_tep(d, duoi)]
    if not tep:
        print("KHÔNG ÁP — không có tệp .md/.html." if bo_qua else "Không có tệp để soi.")
        return 0 if bo_qua else 2
    if o and "cau_bat_buoc" not in o:
        # hồ sơ cũ thiếu ô: mọi dòng `@khi: cau_bat_buoc = không` (chữ cấm ngành, `tốt nhất`) KHÔNG ÁP ⇒ lọt hết. Chặn.
        print("✗ hồ sơ thiếu ô cau_bat_buoc (hồ sơ bản cũ) — các dòng chữ cấm có `@khi: cau_bat_buoc = không` đang không "
              "được kiểm. Chạy `py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py <mã ngành> --ghi` rồi kiểm lại.")
        return 1
    if cau and "khuyen_cao" in o and gon(o["khuyen_cao"]) != gon(van_khuyen_cao(cau)):
        print("⚠️ ô khuyen_cao lệch ô cau_bat_buoc — chạy lại dong_bo_nganh.py --ghi; máy chấm theo cau_bat_buoc.")
    tong = 0
    for p in tep:
        xem = []
        loi = soi_tep(p, o, xem)
        tong += len(loi)
        for ma, l in loi:
            print("✗ %s · %s · %s" % (os.path.basename(p), ma, l))
        for ma, l in xem:
            print("· XEM %s · %s · %s" % (os.path.basename(p), ma, l))
        if not loi:
            print("✓ %s" % os.path.basename(p))
    print("\n%d tệp · %d lỗi chặn · câu bắt buộc: %s" % (len(tep), tong, "%d câu" % len(cau) if cau else "không"))
    return 1 if tong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

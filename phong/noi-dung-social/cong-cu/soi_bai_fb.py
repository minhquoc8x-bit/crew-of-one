#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
soi_bai_fb.py — CỔNG GÁC chữ cho bài mạng xã hội (bản 1.3b, mọi ngành).

Soi:  bài tuần `bai-cho-dang/YYYY-Www.md` (nhiều khối `### Bài N ·`, văn nằm dưới dấu mốc `**Văn:**`)
      hoặc tệp một bài `bai-fb-<n>.md` (cả tệp là văn).
Luật lấy từ HAI chỗ, không ghi cứng ở đây:
  - chữ cấm CHUNG (mọi ngành): `KIEM-CHUNG.md` (dòng khong_co_chu không mang {ho_so.…})
  - thông tin RIÊNG doanh nghiệp: `HO-SO-DOANH-NGHIEP.md` ở GỐC khung (BH9) — thương hiệu, xưng hô cấm, chữ cấm riêng + ngành, chỗ để giá.
⚠️ Cổng này kiểm CHỮ. Nó KHÔNG kiểm được ảnh — bịa bằng hình qua sạch mọi phép grep (AGENTS.md mục 4).

Chạy:  py -B phong/noi-dung-social/cong-cu/soi_bai_fb.py [tệp …]      (không tham số: mọi .md trong bai-cho-dang/)
Thoát 0 = ĐẠT · 1 = có lỗi chặn.
"""
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ho_so  # noqa: E402
import soi_khuyen_cao as SK  # noqa: E402
KP = SK.KP   # kiem_phieu — bản so chữ cấm dùng chung (ban_so, co_chu_cam)

NGUONG_TEN = 100   # chữ — Facebook cắt bằng nút "Xem thêm"
RE_KHUON = re.compile(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}")
# Ứng viên ảnh dính tên đơn vị khác. Bộ cố định, viết tay (bài học: khớp nhầm nguy hiểm hơn không khớp).
TEN_DON_VI_KHAC = ["facebook", "twitter", "instagram", "tiktok", "shopee", "lazada", "tiki", "zalo", "grab",
                   "shopify", "wordpress", "wix", "amazon", "ebay", "google", "youtube", "apple", "iphone"]


def cau_hinh_mac_dinh():
    """Hồ sơ + chữ cấm chung. Không có hồ sơ ⇒ chỉ chữ cấm chung, tên = {{THUONG_HIEU}} (khung chưa cấu hình — bài nào để chữ khuôn đều bị chặn)."""
    c = ho_so.nap() or {"o": {}, "chua_dien": [], "thuong_hieu": "{{THUONG_HIEU}}", "tu_xung": "", "goi_khach": "",  # khuon-ok: hồ sơ chưa có ⇒ giữ chữ khuôn để máy chặn bài
                        "xung_ho_cam": [], "chu_cam_rieng": [], "chu_cam_nganh": [], "cho_de_gia": "", "khuon_cho_phep": set()}
    c = dict(c)
    c["chu_cam"] = ho_so.chu_cam_chung(o=c.get("o"))
    return c


def tach_bai(noi_dung):
    """Tệp tuần: cắt theo heading '### Bài N ·'. Tệp một bài (không heading): cả tệp là một bài."""
    vi_tri = [m.start() for m in re.finditer(r"^### Bài \d+ ·", noi_dung, re.M)]
    if not vi_tri:
        return []
    return [noi_dung[v:(vi_tri[i + 1] if i + 1 < len(vi_tri) else len(noi_dung))] for i, v in enumerate(vi_tri)]


# Dấu mốc chia khung máy sinh với văn người viết: dòng `**Văn:** …` ở cuối mỗi khối bài.
RE_MOC_VAN = re.compile(r"^\*\*Văn:\*\*(.*)$", re.M)
# Ô tick ở đầu dòng mốc (`[x]`, `[ ]`) + lời duyệt được phép theo khuôn (viec/03-viet-van.md mục 4).
RE_O_TICK = re.compile(r"^\s*\[[ xX]\]\s*")
RE_LOI_DUYET = re.compile(r"^(?:điều phối duyệt|chủ duyệt|chưa viết)\b[\s.:;,·—-]*", re.I)
# Rác TRƯỚC dấu mốc / khối không có mốc (khung máy sinh): `>` chú thích · `|` bảng ảnh · `---` · `<!--` · `###`.
RE_RAC_TRONG_VAN = re.compile(r"^\s*(?:>|\||-{3,}|<!--|###)")
# SAU dấu mốc (và tệp một bài): đó là VĂN — lên Facebook nguyên dòng, kể cả dòng `>` và `|` (vòng 5: chữ cấm nấp trong
# dòng trích/dòng bảng từng lọt). Chỉ bỏ đúng những dòng khuôn cho phép: khối khuyến cáo, khai ảnh, bảng ảnh ứng viên.
# ⛔ KHÔNG lọc theo `1.` `2.` — bài học "cắt theo dấu mốc, đừng đoán theo hình dạng dòng" (AGENTS.md mục 8.7).
RE_KHOI_KC = re.compile(r"^\s*>\s*\*\*\s*Khuyến cáo\s*:?\s*\*\*")
RE_KHAI_ANH = re.compile(r"^\s*<!--\s*ảnh\s*:.*-->\s*$")
RE_DONG_BANG_ANH = re.compile(r"^\s*\|.*\[mở\]\(")
RE_KE_BANG = re.compile(r"^\s*\|[\s|:-]*\|\s*$|^\s*-{3,}\s*$|^\s*<!--\s*ANH-UNG-VIEN\s*-->\s*$")


def _bo_rac_sau_moc(dong):
    return bool(RE_KHOI_KC.match(dong) or RE_KHAI_ANH.match(dong) or RE_DONG_BANG_ANH.match(dong) or RE_KE_BANG.match(dong))


def tach_moc(than, ca_tep=False):
    """-> (m, chữ cùng dòng mốc sau ô tick, phần sau mốc nguyên văn). Không mốc ⇒ m = None."""
    m = None if ca_tep else RE_MOC_VAN.search(than)
    if not m:
        return None, "", than
    cung = RE_LOI_DUYET.sub("", RE_O_TICK.sub("", m.group(1).strip()), count=1).strip()
    return m, cung, than[m.end():]


def phan_van(than, ca_tep=False):
    """Chỉ lấy phần VĂN. Có dấu mốc ⇒ chữ cùng dòng mốc + mọi dòng sau mốc (trừ dòng khuôn cho phép);
    tệp một bài ⇒ cả tệp (trừ dòng khuôn cho phép); khối không mốc ⇒ cả khối bỏ rác khung (thừa còn hơn thiếu)."""
    m, cung, vung = tach_moc(than, ca_tep)
    if m is None and not ca_tep:
        return "\n".join(s.strip() for s in vung.splitlines() if s.strip() and not RE_RAC_TRONG_VAN.match(s.strip()))
    dong = ([cung] if cung else []) + [s.strip() for s in vung.splitlines() if s.strip() and not _bo_rac_sau_moc(s)]
    return "\n".join(dong)


# Chuẩn hoá chữ trước khi so chữ cấm (vòng 5, DA-CHOT mục 25 — sửa CHUNG, không ghi luật ngành vào máy):
# NFC · dấu cách không ngắt/hẹp → dấu cách · bỏ ký tự vô hình · gộp mọi khoảng trắng (kể cả xuống dòng) thành một.
KHOANG_LA = {ord(x): " " for x in "\u00a0\u2007\u202f\u2002\u2003\u2009\u200a\u3000"}
KHOANG_LA.update({ord(x): None for x in "\u200b\u200c\u200d\u2060\ufeff\u00ad"})
# Chữ bị tách từng chữ cái bằng dấu chấm/gạch ("c.h.ữ.a k.h.ỏ.i") ⇒ bản nối lại, CHỈ dùng để so chữ cấm.
RE_TACH_CHU = re.compile(r"(?<![^\W_])[^\W\d_](?:[.\-_*·•'][^\W\d_])+(?![^\W_])")


def nfc_sach(s):
    return unicodedata.normalize("NFC", s or "").translate(KHOANG_LA)


def chuan_chu(s):
    return re.sub(r"\s+", " ", nfc_sach(s)).lower().strip()


def ban_noi(thap):
    return RE_TACH_CHU.sub(lambda x: re.sub(r"[.\-_*·•']", "", x.group(0)), thap)


# (vòng 7) "cam kết/đảm bảo/hứa … hoàn tiền" hoặc "không/chưa <điều kiện> [,] (thì/là/sẽ/<chủ ngữ>) hoàn tiền" trong MỘT câu.
RE_HUA_HOAN = re.compile(
    r"(?:(?:cam kết|đảm bảo|bảo đảm|hứa|chắc chắn)[^.!?\n]{0,40}?"
    r"|(?:không|chưa|chẳng|ko)\s+[^.!?\n]{1,40}?)"
    r"(?P<hoan>hoàn (?:lại )?(?:tiền|phí|học phí))")
RE_PHU_TRUOC_HOAN = re.compile(r"(?:không|chưa|chẳng|ko|chả)\s*$")   # "không hoàn tiền" = từ chối, không phải hứa
RE_DONG_ANH = re.compile(
    r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*\[mở\]\([^)]*\)\s*\|\s*(?:.*?)\s*\|\s*(.*?)\s*\|\s*$", re.M)


def soi_mot(ten, than, cau_hinh=None, ca_tep=False):
    c = cau_hinh or cau_hinh_mac_dinh()
    chan, xem = [], []
    than = nfc_sach(than)
    van = phan_van(than, ca_tep)
    m, cung, sau_moc = tach_moc(than, ca_tep)
    trang_thai = (m.group(1) if m else "").strip()
    chua_tick = "[ ] chưa viết" in trang_thai or bool(m and re.match(r"\[ \]", trang_thai))
    if not van.strip():
        return [], [("chua-viet", "Bài chưa có phần văn — cổng gác bỏ qua, viết xong soi lại.")]
    if chua_tick:   # vòng 5: ô trống mà có văn ⇒ vẫn soi, và chặn vì khuôn (văn có thể đã được chép đi đăng)
        chan.append(("chua-tick-co-van", "Ô `**Văn:** [ ]` chưa tick mà dưới có văn — đổi thành `[x]` (văn vẫn được soi)."))
    if cung:
        xem.append(("van-cung-dong", "Có chữ viết cùng dòng `**Văn:**` — đã soi chung với văn; khuôn đúng là văn ở dòng dưới."))
    if not ca_tep and not m:
        xem.append(("thieu-moc-van", "Khối bài KHÔNG có dòng `**Văn:**` — đang soi cả khối (thừa còn hơn thiếu)."))
    thap = chuan_chu(van)
    noi = ban_noi(thap)
    so = KP.ban_so_cap(van)
    # vòng 7: câu luật viết liền nhau ngay trong văn (soi_khuyen_cao.bo_cau_luat) là khối khuyến cáo viết thường — không
    # tính chữ cấm trong đó, như dòng `> **Khuyến cáo:**` đã bỏ ở phan_van. Câu luật thiếu/xen chữ thì không bỏ.
    cau_luat = SK.ds((c.get("o") or {}).get("cau_bat_buoc"))
    van_cam = SK.bo_cau_luat(van, cau_luat)[1] if cau_luat else van
    thap_c, so_c = chuan_chu(van_cam), KP.ban_so_cap(van_cam)
    noi_c = ban_noi(thap_c)

    # 0. Hồ sơ chưa điền — bài viết trên hồ sơ trống là bài đoán
    if c.get("chua_dien"):
        chan.append(("ho-so-chua-dien", "HO-SO-DOANH-NGHIEP.md còn %d ô chưa điền (%s). Điền trước khi giao bài."
                     % (len(c["chua_dien"]), ", ".join(k for k, _ in c["chua_dien"][:6]))))
    # 1. Chữ khuôn sót ({{NGANH}}, {{THUONG_HIEU}}…) — không ngoại lệ (BH7b).
    sot = sorted({"{{%s}}" % t for t in RE_KHUON.findall(van) if t not in c.get("khuon_cho_phep", set())})
    if sot:
        chan.append(("khuon-sot", "Còn chữ khuôn chưa điền: %s" % " ".join(sot)))
    # 2. Bắt buộc nhắc tên thương hiệu thành chữ
    th = c["thuong_hieu"]
    if chuan_chu(th) not in thap:
        chan.append(("thieu-ten", "Không có tên thương hiệu `%s` trong phần văn." % th))
    else:
        n = len(thap[:thap.index(chuan_chu(th))].split())
        if n > NGUONG_TEN:
            xem.append(("ten-qua-sau", "Tên `%s` xuất hiện lần đầu ở chữ thứ %d — Facebook cắt quanh chữ ~%d."
                        % (th, n, NGUONG_TEN)))
    # 3. Chữ cấm chung · xưng hô cấm · chữ cấm riêng
    for nhom, ma, ds in (("chung", "tu-cam", c.get("chu_cam", [])),
                         ("xưng hô cấm (hồ sơ)", "xung-ho", c.get("xung_ho_cam", [])),
                         ("riêng (hồ sơ)", "tu-cam-rieng", c.get("chu_cam_rieng", [])),
                         ("ngành — luật quảng cáo (hồ sơ)", "tu-cam-nganh", c.get("chu_cam_nganh", []))):
        for t in ds:
            tc = chuan_chu(t)
            if not tc:
                continue
            # vòng 5 kênh 1: so trên bản chuẩn dùng chung (KP.ban_so: font đẹp, chữ đồng dạng, in đậm giữa cụm,
            # gạch dưới, emoji chen, dấu kiểu cũ/mới, hashtag liền) + bản nối chữ tách từng chữ cái như trước.
            # vòng 7: chữ cấm tận cùng bằng số ('top 1') không khớp số dài hơn trong bản nối chữ ('top 10')
            o_noi = tc in noi_c and (not tc[-1:].isdigit() or re.search(re.escape(tc) + r"(?!\d)", noi_c))
            if KP.co_chu_cam(so_c, t, da_so=True) or o_noi:
                # vòng 6 kênh 1: chữ cấm chỉ nằm trong câu phủ định / từ chối / khuyên hỏi bác sĩ ⇒ [XEM] cho người duyệt,
                # không chặn ("không bán bình sữa", "ai đang bị tiểu đường thì hỏi bác sĩ"). Xưng hô cấm không có ngoại lệ này.
                if ma != "xung-ho" and noi_c.count(tc) <= thap_c.count(tc) and \
                        KP.phan_loai_chu_cam(van_cam, t, KP.khong_lam_ho_so(c.get("o"))) == "xem":
                    xem.append((ma, "Chữ cấm %s '%s' chỉ nằm trong câu phủ định / từ chối / khuyên hỏi bác sĩ — đọc lại câu đó"
                                % (nhom, t)))
                    continue
                chan.append((ma, "Chữ cấm %s: '%s'%s" % (nhom, t, "" if tc in thap_c else
                                                         " (viết tách từng chữ cái)" if tc in noi_c else " (viết biến dạng)")))
    # 3b. (vòng 7) Lời hứa hoàn tiền theo kết quả có chữ chen giữa — KIEM-CHUNG chỉ so cụm liền ("hiệu quả hoàn tiền"),
    #     bài thử phá lách bằng "cam kết không hiệu quả hoàn tiền" / "không hài lòng, tiệm hoàn tiền". Chuyện thật kể lại
    #     ("Gà Con hoàn tiền, xin lỗi") không có chữ hứa / chữ phủ định đặt điều kiện trong cùng câu ⇒ không chặn.
    for m in RE_HUA_HOAN.finditer(thap_c):
        if not RE_PHU_TRUOC_HOAN.search(thap_c[:m.end("hoan") - len(m.group("hoan"))]):
            chan.append(("hua-hoan-tien", "Lời hứa hoàn tiền theo kết quả: '%s' — hồ sơ không có chính sách này; "
                                          "hứa kết quả là cấm (luat-noi-dung.md mục 6)" % m.group(0).strip()[:80]))
            break
    gk = (c.get("goi_khach") or "").strip()
    if gk and not RE_KHUON.search(gk) and chuan_chu(gk) not in thap:
        xem.append(("xung-ho", "Không thấy cách gọi khách `%s` (hồ sơ) — kiểm bài đang gọi người đọc bằng gì." % gk))
    # 4. Số tiền phải khớp chỗ để giá trong hồ sơ
    tien = [x.group(0).strip() for x in re.finditer(r"\d[\d.,]*\s*(?:đ|đồng|k|nghìn|ngàn|triệu|tr)\b", van, re.I)]
    if tien:
        so, ghi = ho_so.so_gia(c.get("cho_de_gia"))
        if ghi == "khong-dang":
            chan.append(("tien", "Hồ sơ ghi không đăng giá trên bài, nhưng bài có số tiền: %s" % ", ".join(tien)))
        elif so is None:
            xem.append(("tien", "Bài có số tiền %s nhưng không có tệp giá để so (ô cho_de_gia: %s) — người soát."
                        % (", ".join(tien), c.get("cho_de_gia") or "trống")))
        else:
            for t in tien:
                tho = re.sub(r"[^\d]", "", t)
                if len(tho) >= 3 and tho not in so:
                    xem.append(("tien", "Số tiền '%s' không có trong %s — cấm gõ số từ trí nhớ." % (t, os.path.basename(ghi))))
    # 5. Tên ảnh ứng viên dính đơn vị khác (bịt một phần "bịa/nêu tên bằng hình")
    for so_tt, ten_anh, tac_gia in RE_DONG_ANH.findall(than):
        moc = ("%s %s" % (ten_anh, tac_gia)).lower()
        dinh = next((x for x in TEN_DON_VI_KHAC if x in moc), None)
        if dinh:
            chan.append(("anh-ten-don-vi-khac", "Ảnh ứng viên #%s \"%s\" dính tên đơn vị khác: '%s'. Gỡ ứng viên này."
                         % (so_tt, ten_anh[:45], dinh)))
    # 6. Khối khuyến cáo (vòng 5): hồ sơ có câu luật bắt buộc ⇒ cổng gác chữ cũng đòi khối, như đòi tên thương hiệu
    #    (trước đây chỉ máy soi_khuyen_cao.py trong chuỗi KIEM-CHUNG bắt — chạy riêng cổng này thì bài thiếu khối qua).
    o = c.get("o") or {}
    if SK.ds(o.get("cau_bat_buoc")):
        vung_kc = sau_moc if m else than
        la_bai = not chua_tick   # cổng này chỉ soi bài đăng (tệp tuần / tệp một bài) ⇒ bài nào cũng là bài đăng
        da_co = {x for x, _ in chan}
        for ma, loi in SK.soi_van(vung_kc if not cung else cung + "\n" + vung_kc, o, la_bai=la_bai):
            if ma != "tu-cam-nganh" and ma not in da_co:
                chan.append((ma, loi))
    # 7. Độ dài
    n_chu = len(re.findall(r"\S+", van))
    if n_chu > 200:
        xem.append(("qua-dai", "Bài %d chữ (nên 80–200)." % n_chu))
    elif n_chu < 40:
        xem.append(("qua-ngan", "Bài chỉ %d chữ — khó có chỗ cho một ý thật." % n_chu))
    return chan, xem


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    thu_muc = os.path.join(PHONG, "bai-cho-dang")
    tep = [a for a in sys.argv[1:] if not a.startswith("-")]
    if not tep:
        try:
            tep = [os.path.join(thu_muc, f) for f in sorted(os.listdir(thu_muc)) if f.endswith(".md")]
        except OSError:
            tep = []
    if not tep:
        print("[XEM]  Không có tệp nào để soi (bai-cho-dang/ trống hoặc chưa có).")
        return 0
    c = cau_hinh_mac_dinh()
    tong_chan = tong_xem = tong_bai = tong_chua = 0
    for t in tep:
        noi_dung = open(t, encoding="utf-8").read()
        bai = tach_bai(noi_dung)
        ds = [(re.match(r"^### (Bài \d+)", b).group(1), b, False) for b in bai] or [(os.path.basename(t), noi_dung, True)]
        for ten, b, ca in ds:
            tong_bai += 1
            chan, xem = soi_mot(ten, b, c, ca)
            tong_chua += any(m == "chua-viet" for m, _ in xem)
            for ma, loi in chan:
                print("  [CHAN] %s · %s · %s · %s" % (os.path.basename(t), ten, ma, loi))
            for ma, loi in xem:
                if ma != "chua-viet":
                    print("  [XEM]  %s · %s · %s · %s" % (os.path.basename(t), ten, ma, loi))
                    tong_xem += 1
            tong_chan += len(chan)
    print("\n  Soi %d bài · %d chưa viết · %d lỗi chặn · %d chỗ cần nhìn · thương hiệu: %s"
          % (tong_bai, tong_chua, tong_chan, tong_xem, c["thuong_hieu"]))
    print("  🔴 Cổng này KHÔNG kiểm được ẢNH và chi tiết tự thêm — người nhìn (AGENTS.md mục 4, luat-noi-dung.md mục 2).")
    if tong_chan:
        print("  [KHONG DAT]  %d lỗi chặn." % tong_chan)
        return 1
    print("  [DAT]  0 lỗi chặn.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

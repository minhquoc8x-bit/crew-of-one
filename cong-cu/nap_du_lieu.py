#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nap_du_lieu.py — NẠP DỮ LIỆU CỦA BẠN vào HO-SO-DOANH-NGHIEP.md rồi ĐỒNG BỘ MÁY CHẤM (Bản Miễn phí · vòng 2).

Lệnh `/nap-du-lieu` dùng máy này. AI Agent điều phối hỏi bạn MỘT lượt (hoặc đọc tài liệu bạn đưa), ghi lời bạn vào
một tệp, chuyển thành `o.json`, rồi máy ghi hồ sơ. AI không sửa tay hồ sơ — máy ghi thì máy kiểm được:

  py -B cong-cu/nap_du_lieu.py cau-hoi
      In các ô còn trống (kèm dòng ↳ hướng dẫn) + danh sách mã ngành. Ô riêng phòng mà Bản Miễn phí không có: bỏ qua.
  py -B cong-cu/nap_du_lieu.py dien <o.json> --tra-loi <tệp lời bạn>
      o.json = MỘT object {"khoá": "giá trị"}; khoá phải có sẵn trong hồ sơ (ô lạ ⇒ từ chối). Thêm khoá đặc biệt
      "nganh_ma": "<mã>" (tệp phong/noi-dung-social/nganh/<mã>.md) ⇒ máy chép dòng chu_cam_nganh, cau_bat_buoc
      của ngành (nếu o.json chưa ghi), ghi hồ sơ, rồi chạy bước ĐỒNG BỘ MÁY CHẤM `dong_bo_nganh.py <mã> --ghi`
      (điền ô khuyen_cao = khối khuyến cáo, tự kiểm bằng bài thử của ngành, ghi lại vào DONG-BO-MAY-CHAM.md).
      Từ chối (không ghi gì) khi: ô lạ · ô nhiều dòng · còn chữ {{...}} · có email/số điện thoại/dãy số dài ·
      thương hiệu không có NGUYÊN VĂN trong lời bạn.
      Vòng 4 (bài thử phá) — từ chối thêm khi:
      · lời bạn có chữ của một ngành luật chặt (dòng `tu_khoa:` của tệp ngành) mà nganh_ma không phải ngành đó;
        vòng 12: cả ngành luật chặt CHƯA có tệp ngành (y tế, nha khoa, thuốc — bảng mục 6 luat-noi-dung.md).
        Shop hai ngành ⇒ "nganh_ma": "<chính> + <phụ>": đồng bộ theo ngành chính, chữ cấm ngành phụ chép vào chu_cam_rieng;
      · luat_quang_cao_rieng 'có' mà không có nganh_ma và chu_cam_nganh 'không';
      · xung_ho_cam / chu_cam_rieng có mục MỘT tiếng ngắn (vd `em` — máy so chuỗi con nên khớp cả "thêm", "kem");
      · hồ sơ còn là HỒ SƠ MẪU (la_ho_so_mau: có) — ghi "la_ho_so_mau": "xoá" khi đã thay mọi ô của shop mẫu;
      · ô của shop (chuyện nghề, bằng chứng, khách hàng…) còn giống hệt một hồ sơ mẫu trong vi-du-ho-so/.
Bản cũ của hồ sơ lưu ở `dieu-phoi/ho-so-cu/` trước mỗi lần ghi.

Mã thoát: 0 = ghi xong, đồng bộ + tự kiểm đạt · 1 = từ chối / còn ô trống / đồng bộ báo sai (đọc dòng máy in) · 2 = hỏng.
Chỉ thư viện chuẩn, không cần mạng.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(HERE)
HO_SO = os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")
NGANH = os.path.join(GOC, "phong", "noi-dung-social", "nganh")
DONG_BO = os.path.join(GOC, "phong", "noi-dung-social", "cong-cu", "dong_bo_nganh.py")
HO_SO_CU = os.path.join(GOC, "dieu-phoi", "ho-so-cu")
VI_DU = os.path.join(GOC, "vi-du-ho-so")
# vòng 4: ô "của riêng shop" — giống hệt hồ sơ mẫu ⇒ chép mẫu chưa sửa (chuyện bịa của shop mẫu thành chuyện thật)
O_RIENG_SHOP = ("thuong_hieu", "chu", "nganh", "khu_vuc", "san_pham_dich_vu", "khach_hang", "khong_lam", "nhan_dien",
                "chu_cam_rieng", "vi_du_giong", "kenh_chot_don", "loi_tu_choi_hay_gap", "bang_chung_dung_duoc",
                "cau_khach_hay_hoi", "chu_de_kenh", "san_pham_mien_phi", "mau_giay_to")
KHONG = ("", "không", "chưa có", "khong", "chua co")
PHONG_CO = {None, "noi-dung-social", "shop-san"}   # Bản Miễn phí: ô chung + ô riêng phòng Nội dung & Social, Shop trên sàn
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402
try:                                          # vòng 3 · G4: ô nhan_dien (màu #RRGGBB · chữ · logo)
    sys.path.insert(0, HERE)
    import nhan_dien as ND  # noqa: E402
except ImportError:
    ND = None

RE_SDT = re.compile(r"(?<![\d])(?:\+?84|0)(?:[\s.\-]?\d){8,10}(?![\d])")
RE_EMAIL = re.compile(r"[\w.+%\-]+@[\w\-]+(?:\.[\w\-]+)*\.[A-Za-z]{2,}")
RE_STK = re.compile(r"(?<![\d])\d{10,16}(?![\d])")
RE_CHUYEN = re.compile(r"^chuyen_\d+$")


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ma_nganh():
    return sorted(f[:-3] for f in os.listdir(NGANH) if f.endswith(".md") and f != "README.md") if os.path.isdir(NGANH) else []


def may_doc_nganh(ma):
    s = doc(os.path.join(NGANH, ma + ".md")).replace("\r\n", "\n")
    m = re.search(r"^## Máy đọc\s*$(.*?)(?=^## |\Z)", s, re.M | re.S)
    o = {}
    for ln in (m.group(1) if m else "").splitlines():
        k = KP.RE_O.match(ln)
        if k and k.group(1) not in o:
            o[k.group(1)] = k.group(2).strip()
    return o


def cau_hoi(_a):
    o, phan = KP.doc_ho_so(HO_SO), KP.phan_ho_so(HO_SO)
    dong = doc(HO_SO).replace("\r\n", "\n").split("\n")
    trong = []
    for i, ln in enumerate(dong):
        m = KP.RE_O.match(ln)
        if not m or phan.get(m.group(1)) not in PHONG_CO or not KP.RE_KHUON.search(m.group(2)):
            continue
        huong = []
        for x in dong[i + 1:]:
            if not x.strip().startswith("↳"):
                break
            huong.append(x.strip()[1:].strip())
        trong.append((m.group(1), " ".join(huong)))
    print("HỒ SƠ: %s · %d ô còn trống%s" % (os.path.relpath(HO_SO, GOC), len(trong), "" if trong else " — đủ"))
    if (o.get("la_ho_so_mau") or "").strip().lower().startswith("có"):
        print("⚠️ Hồ sơ đang là HỒ SƠ MẪU (la_ho_so_mau: có) — hỏi chủ đủ các ô của shop; o.json thêm \"la_ho_so_mau\": \"xoá\".")
    for k, h in trong:
        print("  - %s: %s" % (k, h[:260]))
    print("\nMÃ NGÀNH (chọn một, ghi vào o.json khoá \"nganh_ma\"): " + " · ".join(ma_nganh()))
    print("Không thấy ngành gần ⇒ \"nganh_ma\" bỏ trống, tự điền chu_cam_nganh + cau_bat_buoc (ngành không luật riêng: `không`).")
    print("\nGợi ý gom câu hỏi (MỘT tin, ≤ 8 câu): tên + ngành + bán gì, cho ai · xưng hô · kênh đăng, chốt đơn, giá · "
          "đã có khách trả tiền chưa · lời hứa không giữ được · 1–3 chuyện nghề có ngày · thứ không làm.")
    print("Hỏi thêm khi chủ shop rảnh (ô đã có sẵn giá trị, không bắt buộc): 3 câu khách hay từ chối và tiệm trả lời sao "
          "(loi_tu_choi_hay_gap) · 2 câu nên + 2 câu không nên viết (vi_du_giong) · từng bán thật giá cao hơn chưa (gia_gach) · "
          "mã màu chính (#…), phông chữ, có logo không (nhan_dien — web/ảnh bìa dùng đúng mã này).")
    return 0


def tach(v):
    return [x.strip() for x in (v or "").split("·") if x.strip()]


# Vòng 5 kênh 1 (ca K1, K2, K4): chủ shop trả lời "Không có." / "Không." / "chưa có gì" cho ô danh sách. Trước đây
# máy ghi NGUYÊN chữ đó ⇒ "không có" thành CHỮ CẤM (mọi bài có "không có" bị chặn oan), cau_bat_buoc "không có" thành
# câu luật (bài nào cũng bị đòi khối khuyến cáo). Ô danh sách nhận các câu này = trống, máy ghi chuẩn `không`.
O_DANH_SACH = ("chu_cam_rieng", "xung_ho_cam", "chu_cam_nganh", "cau_bat_buoc", "khuyen_cao_khi")
TRONG_TUONG_DUONG = {"không", "không có", "không có gì", "không cấm", "không cấm gì", "không có chữ nào", "không ạ",
                     "ko", "ko có", "k", "khong", "khong co", "chưa", "chưa có", "chưa có gì", "chua co", "none", "-", "—"}


def la_trong(v):
    return re.sub(r"[\s.!…,;:]+$", "", nfc(v or "").strip().lower()) in TRONG_TUONG_DUONG or not (v or "").strip()


def tu_khoa_nganh():
    """{mã: [chữ]} — dòng `tu_khoa:` của tệp ngành (chỉ ngành luật chặt có dòng này)."""
    ra = {}
    for ma in ma_nganh():
        tk = tach(may_doc_nganh(ma).get("tu_khoa"))
        if tk:
            ra[ma] = tk
    return ra


def nganh_chat_chua_tep():
    """(vòng 12 G4) [(ngành, [từ khoá], [chữ cấm])] — dòng bảng mục 6 `luat-noi-dung.md` của ngành LUẬT CHẶT (có chữ cấm,
    hoặc cột 'Điều cần biết' ghi «cấm quảng cáo») mà CHƯA có tệp ngành mang luật đó (y tế, nha khoa, thuốc…). Bỏ: dòng có
    tệp ngành chứa đủ chữ cấm; từ khoá thuộc `tu_khoa:`/chứa từ khoá của một tệp ngành; từ khoá là chữ cấm của một tệp ngành
    (vd `chữa bệnh` — ngành bánh được dặn chặn chữ này); từ khoá MỘT tiếng (`răng`, `bia` khớp nhầm; giữ chữ Latinh ≥ 5 ký tự như `implant`)."""
    p = os.path.join(os.path.dirname(NGANH), "luat-noi-dung.md")
    m = re.search(r"^## 6\..*?(?=^## 7\.|\Z)", doc(p).replace("\r\n", "\n"), re.M | re.S) if os.path.isfile(p) else None
    tep = [may_doc_nganh(x) for x in ma_nganh()]
    tk_tep = {nfc(w).lower() for md in tep for w in tach(md.get("tu_khoa"))}
    cam_tep = [{nfc(w).lower() for w in tach(md.get("chu_cam_nganh"))} for md in tep]
    bo = tk_tep.union(*cam_tep)
    ra = []
    for ln in (m.group(0) if m else "").splitlines():
        cot = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cot) != 5 or cot[0] in ("Ngành", "") or set(cot[0]) <= set("-: ") or cot[1].startswith("—"):
            continue
        cc = [] if cot[3].startswith("—") else [x.strip() for x in cot[3].split(" · ") if x.strip()]
        ccl = {nfc(c).lower() for c in cc}
        if (not cc and "cấm quảng cáo" not in cot[2].lower()) or (cc and any(ccl <= c for c in cam_tep)):
            continue
        tk = [w for w in (nfc(x.strip()).lower() for x in cot[1].split(" · ")) if w and w not in bo
              and (" " in w or (w.isascii() and len(w) >= 5))   # `bia`, `răng` một tiếng ⇒ khớp nhầm
              and not any(re.search(r"(?<!\w)" + re.escape(t) + r"(?!\w)", w) for t in tk_tep)]
        if tk:
            ra.append((cot[0], tk, cc))
    return ra


def co_chu(chu, van):
    return re.search(r"(?<!\w)%s(?!\w)" % re.escape(chu.lower()), van) is not None


def kiem_mot_tieng(k, v):
    """xung_ho_cam / chu_cam_rieng: mục một tiếng ngắn (≤ 4 chữ cái) khớp chuỗi con nhầm ('em' ⊂ 'thêm', 'kem').
    Vòng 5 kênh 1 (ca X1, X2): tách cả `,` `;` `/` và bỏ dấu câu đầu/cuối mục trước khi xét — `em, anh`, `em.`
    trước đây qua luật này. Vòng 10 (BH25 K4): luật chuyển vào `kiem_phieu.loi_mot_tieng` — một chỗ cho cả `/khoi-tao`."""
    if la_trong(v):
        return []
    return KP.loi_mot_tieng(k, v)


def o_mau():
    """{(ô, giá trị): [tệp mẫu]} của các ô riêng shop trong vi-du-ho-so/."""
    ra = {}
    if not os.path.isdir(VI_DU):
        return ra
    for t in sorted(os.listdir(VI_DU)):
        if not t.endswith(".md"):
            continue
        try:
            o = KP.doc_ho_so(os.path.join(VI_DU, t))
        except Exception:  # noqa: BLE001
            continue
        for k, v in o.items():
            if k in O_RIENG_SHOP or RE_CHUYEN.match(k):
                ra.setdefault((k, nfc(v).strip()), []).append(t)
    return ra


def kiem_gia_tri(k, v):
    loi = []
    if KP.RE_KHUON.search(v):
        loi.append("ô %s: còn chữ khuôn {{...}}" % k)
    if "\n" in v:
        loi.append("ô %s: một ô MỘT dòng; danh sách ngăn bằng ' · '" % k)
    if not v.strip():
        loi.append("ô %s: rỗng — chưa có thì ghi 'chưa có' hoặc 'không'" % k)
    if RE_EMAIL.search(v):
        loi.append("ô %s: có email — ⛔ ghi email vào hồ sơ" % k)
    if RE_SDT.search(v):
        loi.append("ô %s: có số điện thoại — chỉ ghi CÁCH liên hệ ('nhắn Zalo'), không ghi số" % k)
    elif RE_STK.search(re.sub(r"[\s.\-]", "", v)):
        loi.append("ô %s: có dãy số dài (số tài khoản, giấy tờ?) — ⛔ ghi vào hồ sơ" % k)
    return loi


def kiem_nhan_dien(v, tl):
    """Ô nhan_dien: đúng dạng (nhan_dien.py) + mã màu có NGUYÊN VĂN trong lời chủ (⛔ AI tự chọn màu thay chủ)."""
    if v is None or ND is None:
        return []
    loi = ND.kiem_gia_tri(v)
    if not loi:
        for ma in ND.RE_HEX.findall(v):
            if ("#" + ma).lower() not in tl.lower():
                loi.append("ô nhan_dien: mã #%s không có NGUYÊN VĂN trong lời chủ — chép đúng mã chủ đưa, chưa có mã thì ghi `chưa có`" % ma)
    return loi


def ghi(o_moi, xoa_mau=False):
    s = doc(HO_SO)
    crlf = "\r\n" in s
    dong = s.replace("\r\n", "\n").split("\n")
    chuyen = [o_moi[k] for k in sorted((k for k in o_moi if RE_CHUYEN.match(k)), key=lambda x: int(x.split("_")[1]))]
    co_chuyen = bool(chuyen) or "chua_co_chuyen" in o_moi
    ra, bo_huong_dan, da_chen = [], False, False
    for ln in dong:
        m = KP.RE_O.match(ln)
        if bo_huong_dan and ln.strip().startswith("↳"):
            continue
        bo_huong_dan = False
        if xoa_mau and ((m and m.group(1) == "la_ho_so_mau") or ln.startswith("> **VÍ DỤ ĐÃ ĐIỀN")):
            bo_huong_dan = True       # bỏ cả dòng ↳ hướng dẫn của ô mẫu
            continue
        if m and co_chuyen and (RE_CHUYEN.match(m.group(1)) or m.group(1) == "chua_co_chuyen"):
            if not da_chen:
                ra += ["- chuyen_%d: %s" % (i, c) for i, c in enumerate(chuyen, 1)] or ["- chua_co_chuyen: chưa có"]
                da_chen = True
            bo_huong_dan = True
            continue
        if m and m.group(1) in o_moi and not RE_CHUYEN.match(m.group(1)):
            ra.append("- %s: %s" % (m.group(1), o_moi[m.group(1)]))
            continue
        ra.append(ln)
    if "chay_thu" in o_moi and not any(KP.RE_O.match(x) and KP.RE_O.match(x).group(1) == "chay_thu" for x in ra):
        i = next((n for n, x in enumerate(ra) if x.startswith("## ")), len(ra))
        ra[i:i] = ["- chay_thu: %s" % o_moi["chay_thu"], ""]
    out = "\n".join(ra)
    with open(HO_SO, "w", encoding="utf-8", newline="") as f:
        f.write(out.replace("\n", "\r\n") if crlf else out)


def kiem_nganh(o_moi, o_cu, tl, ma, phu, cac_ma, sai_ma):
    """Vòng 4: chọn sai ngành / ngành ghép / luật có mà không có chữ cấm (ca thử: nap-sai-nganh, nap-nganh-ghep,
    nap-luat-co-ma-khong-chu). Chỉ là so chữ — ngành không có dòng tu_khoa thì máy không biết."""
    loi = []
    lay = lambda k: nfc(str(o_moi.get(k, o_cu.get(k, "")) or "")).strip()  # noqa: E731
    van = " ".join([tl, lay("nganh").lower(), lay("san_pham_dich_vu").lower()])
    # vòng 5 kênh 1 (ca T3): chữ viết tắt có dấu chấm `T.P.C.N` ⇒ thêm bản bỏ chấm để so tu_khoa
    van += " " + re.sub(r"(?<!\w)(?:\w\.){2,}\w?\.?", lambda m: m.group(0).replace(".", "") + " ", van)
    khong_lam = lay("khong_lam").lower()
    for x, tk in tu_khoa_nganh().items():
        if x in cac_ma:
            continue
        trung = [w for w in tk if co_chu(w, van) and w.lower() not in khong_lam]
        if trung:
            loi.append("lời chủ có chữ của ngành `%s` (%s) mà nganh_ma = '%s' — ngành này có luật quảng cáo riêng. "
                       "Đúng ngành đó ⇒ \"nganh_ma\": \"%s\"; bán cả hai ⇒ \"nganh_ma\": \"<ngành có câu bắt buộc> + <ngành kia>\" "
                       "(nganh/README.md); chủ nói rõ KHÔNG bán ⇒ ghi vào ô khong_lam"
                       % (x, " · ".join(trung), " + ".join(cac_ma) or "trống", x))
    # vòng 12 G4: ngành luật chặt CHƯA có tệp ngành (y tế, nha khoa, thuốc…) — không có nganh_ma để chọn
    co_luat = lay("luat_quang_cao_rieng").lower().startswith("có")
    da_cam = {nfc(x).lower() for x in tach(lay("chu_cam_nganh")) + tach(lay("chu_cam_rieng"))}
    for ten, tk, cc in nganh_chat_chua_tep():
        trung = [w for w in tk if co_chu(w, van) and w not in khong_lam]
        thieu = [c for c in cc if nfc(c).lower() not in da_cam]
        if trung and not (co_luat and not thieu):
            loi.append("SAI NGÀNH? lời chủ có chữ của ngành luật chặt «%s» (%s) — khung CHƯA có tệp luật cho ngành này "
                       "(không có nganh_ma để chọn) nên máy chấm không biết chữ cấm riêng. Đúng ngành đó ⇒ ghi "
                       "luat_quang_cao_rieng 'có: … (nguồn: …)'%s, mọi bài qua người phụ trách pháp lý (luat-noi-dung.md "
                       "mục 6); chủ nói rõ KHÔNG bán ⇒ ghi vào ô khong_lam"
                       % (ten, " · ".join(trung), (" + chu_cam_rieng chứa: " + " · ".join(thieu)) if thieu else ""))
    if phu and not sai_ma:
        co_cau = [x for x in cac_ma if (may_doc_nganh(x).get("cau_bat_buoc") or "không").lower() not in KHONG]
        if len(co_cau) > 1:
            loi.append("ngành ghép %s: cả hai ngành có câu bắt buộc — máy chưa gộp được hai khối khuyến cáo; "
                       "người phụ trách pháp lý quyết, ⛔ nạp" % " + ".join(cac_ma))
        elif co_cau and co_cau[0] != ma:
            loi.append("ngành ghép: đặt `%s` (ngành có câu bắt buộc) làm ngành CHÍNH — \"nganh_ma\": \"%s\""
                       % (co_cau[0], " + ".join([co_cau[0]] + [x for x in cac_ma if x != co_cau[0]])))
    if lay("luat_quang_cao_rieng").lower().startswith("có") and not ma and lay("chu_cam_nganh").lower() in KHONG:
        loi.append("luat_quang_cao_rieng 'có' mà không có nganh_ma và chu_cam_nganh 'không' — máy chấm sẽ không chặn "
                   "chữ nào của luật đó. Chọn nganh_ma gần nhất, hoặc ghi chu_cam_nganh + cau_bat_buoc theo bảng "
                   "luat-noi-dung.md mục 6")
    return loi


def kiem_mau(o_moi, o_cu, xoa_mau, phan):
    """Vòng 4: hồ sơ chép từ hồ sơ mẫu (ca thử: nap-im-la-mau, nap-con-o-mau)."""
    loi = []
    if (o_cu.get("la_ho_so_mau") or "").strip().lower().startswith("có") and not xoa_mau:
        loi.append("hồ sơ này còn là HỒ SƠ MẪU (dòng la_ho_so_mau: có) — shop hư cấu, máy chặn mọi bài. Hỏi chủ đủ các ô "
                   "của shop (chuyện nghề, bằng chứng, khách hàng, sản phẩm…), ghi vào o.json, thêm \"la_ho_so_mau\": \"xoá\" "
                   "rồi chạy lại; máy từ chối nếu còn ô giống hệt hồ sơ mẫu")
    mau = o_mau()
    giong = []
    for k, v in o_cu.items():
        if k in o_moi or not (k in O_RIENG_SHOP or RE_CHUYEN.match(k)) or phan.get(k) not in PHONG_CO:
            continue
        if RE_CHUYEN.match(k) and ("chua_co_chuyen" in o_moi or any(RE_CHUYEN.match(x) for x in o_moi)):
            continue
        v = nfc(v).strip()
        if len(v) >= 15 and v.lower() not in KHONG and len(mau.get((k, v), [])) == 1:
            giong.append((k, mau[(k, v)][0]))
    if giong:
        loi.append("ô của shop còn giống hệt hồ sơ mẫu (%s) — đó là chuyện/bằng chứng của shop hư cấu, đăng ra là kể bịa. "
                   "Hỏi chủ đúng các ô này; chưa có thì ghi `chưa có` (chuyện nghề: \"chua_co_chuyen\": \"chưa có\")"
                   % ", ".join("%s ← vi-du-ho-so/%s" % x for x in giong))
    return loi


def dien(a):
    if not os.path.isfile(HO_SO):
        print("HỎNG: không có %s" % os.path.relpath(HO_SO, GOC))
        return 2
    try:
        o_moi = json.loads(doc(a.o_json))
    except (OSError, ValueError) as e:
        print("HỎNG: không đọc được %s (%s) — o.json là MỘT object {\"khoá\": \"giá trị\"}" % (a.o_json, e))
        return 2
    if not isinstance(o_moi, dict):
        print("HỎNG: o.json phải là một object {\"khoá\": \"giá trị\"}")
        return 2
    if not os.path.isfile(a.tra_loi):
        print("HỎNG: không có tệp lời bạn %s — ghi NGUYÊN VĂN lời bạn vào đó trước" % a.tra_loi)
        return 2
    tl = nfc(doc(a.tra_loi)).lower()
    o_cu, phan = KP.doc_ho_so(HO_SO), KP.phan_ho_so(HO_SO)
    loi = []
    ma_goc = str(o_moi.pop("nganh_ma", "") or "").strip()
    cac_ma = [x.strip() for x in re.split(r"\s*\+\s*", ma_goc) if x.strip()]
    ma, phu = (cac_ma[0] if cac_ma else ""), cac_ma[1:]
    sai_ma = [x for x in cac_ma if x not in ma_nganh()]
    if sai_ma:
        loi.append("nganh_ma '%s' không có — mã có: %s" % ("', '".join(sai_ma), " · ".join(ma_nganh())))
    elif ma:
        ng = may_doc_nganh(ma)
        for k in ("chu_cam_nganh", "cau_bat_buoc"):
            if k not in o_moi and k in o_cu:
                o_moi[k] = ng.get(k) or "không"
    xoa_mau = str(o_moi.pop("la_ho_so_mau", "") or "").strip().lower() in ("xoá", "xóa")
    for k in list(o_moi):
        v = nfc(str(o_moi[k])).strip()
        o_moi[k] = v
        if not (k in o_cu or RE_CHUYEN.match(k) or k in ("chua_co_chuyen", "chay_thu")):
            loi.append("ô lạ '%s' — chỉ dùng khoá có trong hồ sơ (cau-hoi in danh sách)" % k)
            continue
        if phan.get(k) not in PHONG_CO:
            loi.append("ô %s thuộc phòng Bản Miễn phí không có — để nguyên" % k)
            continue
        if k == "chay_thu" and not v.lower().startswith(("có", "không")):
            loi.append("ô chay_thu phải bắt đầu bằng 'có — <vì sao>' hoặc 'không'")
            continue
        if k == "la_ho_so_mau":
            loi.append("ô la_ho_so_mau: ⛔ ghi — hồ sơ thật không có ô này")
            continue
        if k in O_DANH_SACH and v and la_trong(v) and v != "không":
            print("Ô %s: '%s' hiểu là KHÔNG (trống) — máy ghi `không`." % (k, v))
            o_moi[k] = v = "không"
        if k in O_DANH_SACH and not la_trong(v) and "·" not in v and re.search(r"[,;/]", v):
            loi.append("ô %s: danh sách ngăn bằng ' · ' (chấm giữa), không phải dấu phẩy/chấm phẩy — máy so CẢ CỤM "
                       "'%s' nên từng chữ trong đó lọt" % (k, v))
        loi += kiem_gia_tri(k, v)
        loi += kiem_mot_tieng(k, v)
    loi += kiem_nhan_dien(o_moi.get("nhan_dien"), tl)
    loi += kiem_nganh(o_moi, o_cu, tl, ma, phu, cac_ma, sai_ma)
    loi += kiem_mau(o_moi, o_cu, xoa_mau, phan)
    th = o_moi.get("thuong_hieu", "")
    if th and nfc(th).lower() not in tl:
        loi.append("ô thuong_hieu '%s' không có NGUYÊN VĂN trong lời bạn — tên chép đúng chữ của bạn" % th)
    dk = o_moi.get("da_co_khach_tra_tien", "").lower()
    if dk and not dk.startswith(("có", "chưa")):
        loi.append("ô da_co_khach_tra_tien phải bắt đầu bằng 'có' hoặc 'chưa'")
    lq = o_moi.get("luat_quang_cao_rieng", "").lower()
    if lq and not lq.startswith(("có", "không")):
        loi.append("ô luat_quang_cao_rieng phải bắt đầu bằng 'có: …' hoặc 'không'")
    if not loi and phu:
        cu = o_moi.get("chu_cam_rieng", o_cu.get("chu_cam_rieng", ""))
        ds = [] if (cu.lower() in KHONG or KP.RE_KHUON.search(cu)) else tach(cu)
        for p in phu:
            ds += [x for x in tach(may_doc_nganh(p).get("chu_cam_nganh")) if x.lower() not in KHONG and x not in ds]
        o_moi["chu_cam_rieng"] = " · ".join(ds) or "không"
        print("Ngành ghép: chữ cấm của %s chép vào ô chu_cam_rieng (máy chấm soi ô này như chữ cấm)." % " + ".join(phu))
    if loi:
        print("TỪ CHỐI — chưa ghi gì vào hồ sơ (%d lỗi):" % len(loi))
        for x in dict.fromkeys(loi):
            print("  - " + x)
        return 1
    os.makedirs(HO_SO_CU, exist_ok=True)
    sao = os.path.join(HO_SO_CU, "HO-SO-%s.md" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    with open(HO_SO, "rb") as f, open(sao, "wb") as g:
        g.write(f.read())
    ghi(o_moi, xoa_mau)
    print("ĐÃ GHI %d ô vào %s · bản cũ → %s" % (len(o_moi), os.path.relpath(HO_SO, GOC), os.path.relpath(sao, GOC)))
    ma_thoat = 0
    if ma:
        print("\n— BƯỚC ĐỒNG BỘ MÁY CHẤM (ngành %s) —" % ma)
        r = subprocess.run([sys.executable, "-B", DONG_BO, ma, "--ghi"], capture_output=True, text=True, encoding="utf-8")
        print((r.stdout or "") + (r.stderr or ""))
        if r.returncode:
            print("⚠️ Đồng bộ máy chấm CHƯA xong (mã %d) — đọc dòng XUNG ĐỘT/TỰ KIỂM ở trên, báo chủ shop, ⛔ im lặng." % r.returncode)
            ma_thoat = 1
    o = KP.o_cua_phong(KP.doc_ho_so(HO_SO), KP.phan_ho_so(HO_SO), "noi-dung-social")
    con = [k for k, v in o.items() if KP.RE_KHUON.search(v)]
    if con:
        print("CÒN %d ô trống: %s — hỏi chủ shop đúng các ô này trong một tin" % (len(con), ", ".join(con)))
        ma_thoat = 1
    elif not ma:
        print("Chưa chọn ngành (nganh_ma) ⇒ chưa chạy đồng bộ máy chấm. Có ngành gần: py -B %s <mã> --ghi"
              % os.path.relpath(DONG_BO, GOC).replace(os.sep, "/"))
    return ma_thoat


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="Nạp dữ liệu vào hồ sơ doanh nghiệp + đồng bộ máy chấm")
    sp = ap.add_subparsers(dest="lenh", required=True)
    sp.add_parser("cau-hoi").set_defaults(f=cau_hoi)
    d = sp.add_parser("dien")
    d.add_argument("o_json")
    d.add_argument("--tra-loi", required=True)
    d.set_defaults(f=dien)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())

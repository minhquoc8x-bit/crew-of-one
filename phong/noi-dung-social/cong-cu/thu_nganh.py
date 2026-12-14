#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thu_nganh.py — CA THỬ THEO NGÀNH cho cổng gác `soi_bai_fb.py` (Duet B · 12/12/2026).

Mỗi ngành có MỘT tệp luật `phong/noi-dung-social/nganh/<mã>.md`. Phần "## Máy đọc" của tệp đó khai:
  - ho_so_mau: vi-du-ho-so/ho-so-<...>.md        hồ sơ shop HƯ CẤU của ngành (ô la_ho_so_mau: có)
  - chu_cam_nganh: a · b · c                     chữ cấm của ngành — hồ sơ mẫu phải chứa đủ
  - ca_thu: <mã>/<tệp>.md = ĐẠT                  bài phải qua cổng: 0 lỗi chặn
  - ca_thu: <mã>/<tệp>.md = CHẶN tu-cam-nganh    bài phải bị chặn ĐÚNG các mã này (không thừa, không thiếu)
  - cau_bat_buoc: câu · câu                       câu luật bắt quảng cáo PHẢI CÓ (`không` nếu ngành không có)
  - khuyen_cao_khi: mọi bài | chữ · chữ          (vòng 3) bài nào phải mang khối khuyến cáo
  (vòng 3: bỏ `doi_khi_trung` — chữ cấm trùng câu bắt buộc GIỮ chữ trần, câu luật nằm ở khối khuyến cáo
   `> **Khuyến cáo:** …`; bài thử chấm bằng `soi_bai_fb.py` + `soi_khuyen_cao.py`, mã lỗi gộp hai máy)
Tệp bài nằm ở `nganh/ca-thu/<mã>/`. Hồ sơ mẫu phải TRÙNG kết quả bước đồng bộ máy chấm `dong_bo_nganh.py` (vòng 2:
luật riêng ngành xử lý bằng dữ liệu hồ sơ, không viết cứng trong máy chấm). Một ngành chỉ tính XONG khi: hồ sơ mẫu đủ ô · chữ cấm khớp ba chỗ (tệp ngành,
hồ sơ mẫu, bảng mục 6 `luat-noi-dung.md` nếu ngành có dòng ở đó) · ≥ 1 bài ĐẠT · ≥ 1 bài CHẶN có `tu-cam-nganh`
· ≥ 1 bài CHẶN có `xung-ho` · mọi bài ra đúng kết quả.

Hồ sơ mẫu bị máy chặn ("còn là hồ sơ mẫu") — đúng luật. Ca thử làm đúng bước người dùng làm khi muốn chạy thử:
đổi dòng `la_ho_so_mau: có` thành `chay_thu: có` trên một BẢN CHÉP tạm (tệp mẫu không đổi).
Bài ĐẠT còn phải có cách tự xưng `tu_xung` (KIEM-CHUNG.md, dòng co_chu) và cách gọi khách `goi_khach` của hồ sơ.

Chạy:  py -B phong/noi-dung-social/cong-cu/thu_nganh.py [mã …]     (macOS/Linux: python3 -B …)
Mã thoát: 0 = mọi ngành XONG · 1 = có ngành chưa xong hoặc bài ra sai kết quả. Chỉ thư viện chuẩn, không cần mạng.
"""
import os
import re
import sys
import tempfile
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(HERE)
GOC = os.path.dirname(os.path.dirname(PHONG))
NGANH = os.path.join(PHONG, "nganh")
CA_THU = os.path.join(NGANH, "ca-thu")
LUAT = os.path.join(PHONG, "luat-noi-dung.md")
KHOI_TAO = os.path.join(GOC, "phong", "khoi-tao", "cong-cu", "khoi_tao.py")
sys.path.insert(0, HERE)
import soi_bai_fb as G  # noqa: E402
import ho_so  # noqa: E402
import dong_bo_nganh as DB  # noqa: E402
import soi_khuyen_cao as SK  # noqa: E402

RE_MAY = re.compile(r"^- ([a-z_]+):\s*(.*?)\s*$")
RE_CA = re.compile(r"^([\w./-]+\.md)\s*=\s*(ĐẠT|CHẶN)\s*(.*)$")


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def ds(v):
    v = (v or "").strip()
    return [] if v.lower() in ("", "không", "—", "-") else [x.strip() for x in v.split(" · ") if x.strip()]


def doc_tep_nganh(p):
    """Phần '## Máy đọc' -> dict; ca_thu gom thành list."""
    s = doc(p)
    m = re.search(r"^## Máy đọc\s*$(.*?)(?=^## |\Z)", s, re.M | re.S)
    o = {"ca_thu": []}
    for ln in (m.group(1) if m else "").splitlines():
        k = RE_MAY.match(ln)
        if not k:
            continue
        if k.group(1) == "ca_thu":
            o["ca_thu"].append(k.group(2))
        elif k.group(1) not in o:
            o[k.group(1)] = k.group(2)
    return o


def bang_muc_6():
    """Cùng luật đọc với khoi_tao.bang_nganh() (Bản Trọn bộ): bảng 5 cột mục 6 -> [(ngành, [từ khoá], [chữ cấm])].
    Hai bộ đọc phải ra một kết quả — có khoi_tao.py (Bản Trọn bộ) thì máy so luôn hai bộ."""
    m = re.search(r"^## 6\..*?(?=^## 7\.|\Z)", doc(LUAT), re.M | re.S)
    ra = []
    for ln in (m.group(0) if m else "").splitlines():
        cot = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cot) != 5 or cot[0] in ("Ngành", "") or set(cot[0]) <= set("-: "):
            continue
        tk = [] if cot[1].startswith("—") else [x.strip() for x in cot[1].split(" · ") if x.strip()]
        cc = [] if cot[3].startswith("—") else [x.strip() for x in cot[3].split(" · ") if x.strip()]
        ra.append((cot[0], tk, cc))
    return ra


def khop_muc_6(o, bang):
    van = nfc((o.get("nganh") or "") + " · " + (o.get("san_pham_dich_vu") or "")).lower()
    return [(t, cc) for t, tk, cc in bang
            if any(re.search(r"(?<!\w)" + re.escape(nfc(x).lower()) + r"(?!\w)", van) for x in tk)]


def nap_chay_thu(p):
    """Bản chép tạm của hồ sơ mẫu với la_ho_so_mau -> chay_thu (đúng bước người dùng làm khi chạy thử)."""
    s = doc(p)
    if not re.search(r"^- la_ho_so_mau:\s*có", s, re.M):
        return None, "hồ sơ mẫu thiếu dòng `- la_ho_so_mau: có` (mẫu phải tự khai là mẫu)"
    s = re.sub(r"^- la_ho_so_mau:.*$", "- chay_thu: có — ca thử ngành (thu_nganh.py)", s, count=1, flags=re.M)
    fd, tam = tempfile.mkstemp(suffix=".md")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(s)
    try:
        return ho_so.nap(tam), None
    finally:
        os.remove(tam)


class Dem:
    def __init__(self):
        self.loi = []

    def kiem(self, dk, cau):
        if not dk:
            self.loi.append(cau)
        return dk


def thu_mot(p, bang):
    ten = os.path.basename(p)[:-3]
    o = doc_tep_nganh(p)
    d = Dem()
    d.kiem(o.get("ma") == ten, "ô `ma` phải trùng tên tệp (%s)" % ten)
    hs = o.get("ho_so_mau", "")
    p_hs = os.path.join(GOC, hs)
    if not d.kiem(hs and os.path.isfile(p_hs), "không thấy hồ sơ mẫu `%s`" % hs):
        return ten, d.loi, []
    c, loi = nap_chay_thu(p_hs)
    if not d.kiem(c is not None, loi or "không đọc được hồ sơ"):
        return ten, d.loi, []
    c = dict(c)
    c["chu_cam"] = ho_so.chu_cam_chung(o=c.get("o"))
    d.kiem(not c["chua_dien"], "hồ sơ mẫu còn ô chưa điền: %s" % ", ".join(k for k, _ in c["chua_dien"]))
    cc_hs = [nfc(x).lower() for x in c["chu_cam_nganh"]]
    cc_ng = ds(o.get("chu_cam_nganh"))
    d.kiem(cc_ng, "tệp ngành chưa khai `chu_cam_nganh`")
    thieu = [x for x in cc_ng if nfc(x).lower() not in cc_hs]
    d.kiem(not thieu, "hồ sơ mẫu thiếu chữ cấm của tệp ngành: %s" % " · ".join(thieu))
    # (vòng 2) hồ sơ mẫu phải đúng là kết quả bước đồng bộ máy chấm (dong_bo_nganh.py) — dữ liệu, không mã riêng ngành
    kq = DB.tinh(DB.doc_tep_nganh(ten), c["o"])
    d.kiem("cau_bat_buoc" in c["o"], "hồ sơ mẫu thiếu ô `cau_bat_buoc` (chạy dong_bo_nganh.py %s --ho-so %s --ghi)" % (ten, hs))
    d.kiem(not kq["xung"], "đồng bộ máy chấm báo xung đột: %s" % "; ".join(kq["xung"]))
    for k in DB.O_GHI:
        d.kiem([nfc(x).lower() for x in ds(c["o"].get(k))] == [nfc(x).lower() for x in ds(kq["o_moi"][k])],
               "ô `%s` của hồ sơ mẫu khác kết quả đồng bộ (chạy dong_bo_nganh.py %s --ho-so %s --ghi)" % (k, ten, hs))
    for t, cc in khop_muc_6(c["o"], bang):
        th = [x for x in cc if nfc(x).lower() not in cc_hs]
        d.kiem(not th, "ngành khớp dòng mục 6 '%s' ⇒ hồ sơ mẫu phải chứa: %s" % (t[:40], " · ".join(th)))
        if cc:
            d.kiem((c["o"].get("luat_quang_cao_rieng") or "").lower().startswith("có"),
                   "ngành khớp dòng mục 6 '%s' ⇒ luat_quang_cao_rieng phải bắt đầu bằng 'có'" % t[:40])
    # ca thử
    dong = []
    co = {"dat": 0, "nganh": 0, "xung": 0}
    for v in o["ca_thu"]:
        m = RE_CA.match(v)
        if not d.kiem(m, "dòng ca_thu sai dạng: %s" % v):
            continue
        tep, kv, ma = m.group(1), m.group(2), set(m.group(3).split())
        pt = os.path.join(CA_THU, tep)
        if not d.kiem(os.path.isfile(pt), "không thấy bài thử `ca-thu/%s`" % tep):
            continue
        van = doc(pt)
        chan, xem = G.soi_mot(tep, van, c, ca_tep=True)
        chan = chan + SK.soi_van(nfc(van), c["o"], la_bai=True)   # vòng 3: khối khuyến cáo
        mc = {x for x, _ in chan}
        if kv == "ĐẠT":
            ok = not mc
            tx, gk = (c.get("tu_xung") or "").strip(), (c.get("goi_khach") or "").strip()
            thap = nfc(van).lower()
            if ok and tx and nfc(tx).lower() not in thap:
                ok, mc = False, {"(thiếu tu_xung '%s')" % tx}
            if ok and gk and nfc(gk).lower() not in thap:
                ok, mc = False, {"(thiếu goi_khach '%s')" % gk}
            co["dat"] += ok
        else:
            ok = mc == ma and bool(ma)
            co["nganh"] += ok and "tu-cam-nganh" in ma
            co["xung"] += ok and "xung-ho" in ma
        dong.append((ok, tep, kv, " ".join(sorted(ma)), " ".join(sorted(mc)) or "0 lỗi chặn",
                     "; ".join(cau for _, cau in chan)))
        d.kiem(ok, "bài `%s` ra sai kết quả" % tep)
    d.kiem(co["dat"] >= 1, "cần ≥ 1 bài ĐẠT")
    d.kiem(co["nganh"] >= 1, "cần ≥ 1 bài CHẶN vì chữ cấm ngành (tu-cam-nganh)")
    d.kiem(co["xung"] >= 1, "cần ≥ 1 bài CHẶN vì sai xưng hô (xung-ho)")
    return ten, d.loi, dong


def so_hai_bo_doc(bang):
    """Có khoi_tao.py (Bản Trọn bộ) ⇒ bảng mục 6 hai bộ đọc phải trùng."""
    if not os.path.isfile(KHOI_TAO):
        return None
    import importlib.util
    sp = importlib.util.spec_from_file_location("khoi_tao_so", KHOI_TAO)
    kt = importlib.util.module_from_spec(sp)
    try:
        sp.loader.exec_module(kt)
        kia = [(t, tk, cc) for t, tk, cc, _ in kt.bang_nganh()]
    except Exception as e:  # noqa: BLE001
        return "không nạp được khoi_tao.py để so: %s" % e
    return None if kia == bang else "bảng mục 6: thu_nganh.py và khoi_tao.py đọc ra khác nhau"


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    chon = [a for a in sys.argv[1:] if not a.startswith("-")]
    tep = sorted(os.path.join(NGANH, f) for f in os.listdir(NGANH)
                 if f.endswith(".md") and f != "README.md" and (not chon or f[:-3] in chon))
    if not tep:
        print("Không có tệp ngành nào trong phong/noi-dung-social/nganh/.")
        return 1
    bang = bang_muc_6()
    xong = 0
    tong_loi = []
    for p in tep:
        ten, loi, dong = thu_mot(p, bang)
        print("\n%s %s" % ("✅" if not loi else "❌", ten))
        for ok, t, kv, ma, mc, cau in dong:
            print("   %s %-28s mong: %-5s %-22s ra: %s" % ("✓" if ok else "✗", t, kv, ma, mc))
            if not ok and cau:
                print("        ↳ %s" % cau[:200])
        for x in loi:
            print("   ⇒ %s" % x)
        xong += not loi
        tong_loi += loi
    if not chon:  # mục lục người mua đọc phải liệt kê đủ ngành, đúng trong bảng "## Các ngành"
        rd = doc(os.path.join(NGANH, "README.md"))
        m = re.search(r"^## Các ngành\n(.*?)(?=^## |\Z)", rd, re.M | re.S)
        bang_rd = m.group(1) if m else ""
        thieu = [os.path.basename(p)[:-3] for p in tep
                 if not re.search(r"^\|[^\n]*`%s`" % re.escape(os.path.basename(p)), bang_rd, re.M)]
        if thieu:
            kia_rd = "nganh/README.md: bảng \"## Các ngành\" thiếu " + ", ".join(thieu)
            print("\n❌ " + kia_rd)
            tong_loi.append(kia_rd)
    kia = so_hai_bo_doc(bang)
    if kia:
        print("\n❌ " + kia)
        tong_loi.append(kia)
    print("\n%d/%d ngành XONG (hồ sơ mẫu + chữ cấm khớp + ca thử ra đúng kết quả)." % (xong, len(tep)))
    print("Cổng này kiểm CHỮ. Ý ngầm, ảnh, điều luật bắt phải CÓ trong quảng cáo ngoài câu khuyến cáo (tên, địa chỉ…) — người duyệt.")
    return 1 if tong_loi else 0


if __name__ == "__main__":
    sys.exit(main())

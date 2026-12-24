#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dong_bo_nganh.py — ĐỒNG BỘ MÁY CHẤM THEO DỮ LIỆU CỦA KHÁCH (vòng 2 · 12/12/2026).

Máy chấm (`soi_bai_fb.py`, `dieu-phoi/giao-viec/kiem_phieu.py`) KHÔNG biết ngành nào. Nó chỉ đọc hai chỗ:
chữ cấm chung ở `KIEM-CHUNG.md` và ô của `HO-SO-DOANH-NGHIEP.md`. Máy này sinh phần ô ngành của hồ sơ từ
tệp ngành `phong/noi-dung-social/nganh/<mã>.md` + hồ sơ đang có, để máy chấm chấm đúng ngành của bạn:

  1. Ô `cau_bat_buoc` = câu/cụm luật bắt quảng cáo PHẢI CÓ (tệp ngành + câu bạn tự thêm). Ngành không có ⇒ `không`.
  2. Ô `chu_cam_nganh` = chữ cấm của tệp ngành + chữ bạn tự thêm. Có câu bắt buộc thì chữ cấm chung có điều kiện
     `@khi: cau_bat_buoc = không` (vd `tốt nhất`) tắt ở KIEM-CHUNG ⇒ máy chuyển nó vào ô ngành để vẫn chặn.
  3. (vòng 3) Chữ cấm nằm TRONG câu bắt buộc (`chữa bệnh` trong "…thay thế thuốc chữa bệnh", `tốt nhất` trong
     "Sữa mẹ là thức ăn tốt nhất…") nay GIỮ NGUYÊN CHỮ TRẦN. Câu luật không nằm trong phần văn nữa mà ở KHỐI KHUYẾN CÁO
     riêng (dòng `> **Khuyến cáo:** …` trong bài, thẻ class="khuyen-cao" trên web); máy sinh chữ của khối vào ô
     `khuyen_cao`. Máy chấm `soi_bai_fb.py` bỏ đúng dòng khối khuyến cáo khỏi phần văn; `soi_khuyen_cao.py` (dòng `lenh:` của KIEM-CHUNG)
     chặn chữ trần ngoài khối, chặn chữ lạ trong khối, đòi khối ở bài đăng. Vòng 2 thay chữ trần bằng cụm hẹp
     (`doi_khi_trung`) và bài "chữa bệnh gan rất tốt" lọt — cách đó bỏ. Cụm dài chứa sẵn một chữ cấm ngắn hơn
     (`giúp chữa bệnh` ⊃ `chữa bệnh`) bị gộp cho gọn ô.
  4. Chữ cấm chung còn bật, `xung_ho_cam`, `chu_cam_rieng` trùng câu bắt buộc ⇒ XUNG ĐỘT, báo bạn.
  5. Tự kiểm: (a) một bài giả gồm thương hiệu + cách gọi khách + khối khuyến cáo, chấm bằng cấu hình mới (cả
     `soi_bai_fb.py` lẫn `soi_khuyen_cao.py`), phải không dính chữ cấm/xưng hô; (b) các bài thử của ngành
     (`nganh/ca-thu/<mã>/`) phải ra đúng như tệp ngành khai; (c) vòng 3: mỗi chữ trần nằm trong câu bắt buộc, viết
     vào phần văn của một bài có khối khuyến cáo, phải bị CHẶN ở cả hai máy. Sai ⇒ báo, KHÔNG ghi.
  5b. (vòng 2, Việc 3) Khách gõ không dấu: mỗi chữ cấm ngành có dấu, từ hai tiếng trở lên, thêm bản KHÔNG DẤU
     (`chữa bệnh` ⇒ `chua benh`) — máy chấm so chuỗi, bài viết không dấu lọt hết chữ cấm. Một tiếng thì không thêm
     (bản không dấu của một tiếng trùng chữ thường quá nhiều). Ý từ coreyhaines31/marketingskills (MIT), danh sách LẤY
     của nghiên cứu đối thủ, món 9 — ghi công ở NGUON-BEN-THU-BA.md.
  6. `--ghi`: sửa đúng bốn dòng `chu_cam_nganh`, `cau_bat_buoc`, `khuyen_cao`, `khuyen_cao_khi` của hồ sơ và ghi lại đã đổi gì vào
     `DONG-BO-MAY-CHAM.md` ở gốc khung (cho chủ shop đọc). Không `--ghi` ⇒ chỉ in, không đổi tệp nào.

Chạy:  py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py <mã ngành> [--ho-so <tệp>] [--ghi]   (macOS/Linux: python3 -B …)
       py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py --ds      (in danh sách mã ngành)
Mã thoát: 0 = đồng bộ xong, tự kiểm đạt · 1 = xung đột hoặc tự kiểm sai (không ghi gì) · 2 = hỏng (thiếu tệp, sai mã).
Chỉ thư viện chuẩn, không cần mạng. Máy KHÔNG sửa logic máy chấm — chỉ sửa dữ liệu hồ sơ.
"""
import argparse
import datetime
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
NHAT_KY = os.path.join(GOC, "DONG-BO-MAY-CHAM.md")
LUAT = os.path.join(PHONG, "luat-noi-dung.md")
sys.path.insert(0, HERE)
import ho_so  # noqa: E402
import soi_bai_fb as G  # noqa: E402
import soi_khuyen_cao as SK  # noqa: E402

MA_CHU = {"tu-cam", "tu-cam-rieng", "tu-cam-nganh", "xung-ho",   # lỗi chặn do chữ — thứ máy này đồng bộ
          "cau-ngoai-khoi", "khoi-khuyen-cao-la", "thieu-khuyen-cao"}  # vòng 3: khối khuyến cáo (soi_khuyen_cao.py)
O_GHI = ("chu_cam_nganh", "cau_bat_buoc", "khuyen_cao", "khuyen_cao_khi")
RE_MAY = re.compile(r"^- ([a-z_]+):\s*(.*?)\s*$")
RE_CA = re.compile(r"^([\w./-]+\.md)\s*=\s*(ĐẠT|CHẶN)\s*(.*)$")
RE_O = re.compile(r"^- (chu_cam_nganh|cau_bat_buoc):.*$", re.M)


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def thap(s):
    return nfc(s).lower()


def doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ds(v):
    v = (v or "").strip()
    if not v or ho_so.KP.RE_KHUON.search(v) or v.lower() in ("không", "—", "-", "chưa có"):
        return []
    return [x.strip() for x in v.split(" · ") if x.strip()]


def khong_dau(s):
    """`chữa bệnh` -> `chua benh` (bỏ dấu tiếng Việt, đ -> d)."""
    s = unicodedata.normalize("NFD", nfc(s).replace("đ", "d").replace("Đ", "D"))
    return unicodedata.normalize("NFC", "".join(c for c in s if not unicodedata.combining(c)))


def ban_khong_dau(ls):
    """Bản không dấu của chữ cấm có dấu, ≥ 2 tiếng (bước 5b)."""
    return [k for k in (khong_dau(x) for x in ls) if thap(k) not in {thap(x) for x in ls} and len(k.split()) >= 2]


def gop(*ls):
    ra, da = [], set()
    for l in ls:
        for x in l:
            if thap(x) not in da:
                da.add(thap(x))
                ra.append(x)
    return ra


def doc_tep_nganh(ma):
    """Phần '## Máy đọc' của nganh/<mã>.md -> dict (ca_thu: list · doi_khi_trung: {chữ: [cụm thay]})."""
    p = os.path.join(NGANH, ma + ".md")
    if not os.path.isfile(p):
        return None
    s = doc(p).replace("\r\n", "\n")
    m = re.search(r"^## Máy đọc\s*$(.*?)(?=^## |\Z)", s, re.M | re.S)
    o = {"ca_thu": [], "doi_khi_trung": {}}
    for ln in (m.group(1) if m else "").splitlines():
        k = RE_MAY.match(ln)
        if not k:
            continue
        khoa, gt = k.group(1), k.group(2)
        if khoa == "ca_thu":
            o["ca_thu"].append(gt)
        elif khoa == "doi_khi_trung" and "=>" in gt:
            chu, thay = gt.split("=>", 1)
            o["doi_khi_trung"][thap(chu.strip())] = [x.strip() for x in thay.split(" + ") if x.strip()]
        elif khoa not in o:
            o[khoa] = gt
    return o


def bang_muc_6():
    """Bảng 5 cột mục 6 của luat-noi-dung.md -> [(ngành, [từ khoá], [chữ cấm])].
    Cùng luật đọc với khoi_tao.bang_nganh() (Bản Trọn bộ); thu_nganh.py dùng lại hàm này."""
    if not os.path.isfile(LUAT):
        return []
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


def khop_muc_6(o, bang=None):
    """Các dòng mục 6 mà ô `nganh` + `san_pham_dich_vu` của hồ sơ khớp từ khoá (ngành có luật quảng cáo riêng)."""
    bang = bang_muc_6() if bang is None else bang
    van = nfc((o.get("nganh") or "") + " · " + (o.get("san_pham_dich_vu") or "")).lower()
    return [(t, cc) for t, tk, cc in bang
            if any(re.search(r"(?<!\w)" + re.escape(nfc(x).lower()) + r"(?!\w)", van) for x in tk)]


def chung_co_dieu_kien(o):
    """Chữ cấm chung chỉ bật khi cau_bat_buoc = không (dòng `@khi: cau_bat_buoc = không` của KIEM-CHUNG)."""
    bat = ho_so.chu_cam_chung(o=dict(o, cau_bat_buoc="không"))
    tat = ho_so.chu_cam_chung(o=dict(o, cau_bat_buoc="(có câu bắt buộc)"))
    return [x for x in bat if thap(x) not in {thap(y) for y in tat}]


def gop_cum(ls):
    """Bỏ cụm chứa sẵn một chữ cấm ngắn hơn cùng danh sách (`giúp chữa bệnh` ⊃ `chữa bệnh`): máy so chuỗi con, cụm dài thừa."""
    return [x for x in ls if not any(thap(y) != thap(x) and thap(y) in thap(x) for y in ls)]


def trong_cau(x, cau):
    return [c for c in cau if thap(x) in thap(c)]


def tinh(ng, o):
    """-> dict kết quả đồng bộ (không đọc/ghi tệp)."""
    cau = gop(ds(ng.get("cau_bat_buoc")), ds(o.get("cau_bat_buoc")))
    cc_ng = ds(ng.get("chu_cam_nganh"))
    cc_cu = ds(o.get("chu_cam_nganh"))
    tu_sinh = {thap(khong_dau(y)) for y in cc_ng + cc_cu}   # bản không dấu máy sinh ở lần trước — không tính là chữ bạn thêm
    them_cua_ban = [x for x in cc_cu if thap(x) not in {thap(y) for y in cc_ng} and not (thap(x) in tu_sinh and khong_dau(x) == x and len(x.split()) >= 2)]
    cond = chung_co_dieu_kien(o) if cau else []
    ung_vien = gop(cc_ng, them_cua_ban, cond)
    cc_moi = gop_cum(ung_vien)
    da_doi = [(x, trong_cau(x, cau)[0], "chữ cấm chung (KIEM-CHUNG.md)" if x in cond else "tệp ngành/hồ sơ")
              for x in cc_moi if trong_cau(x, cau)]   # vòng 3: GIỮ chữ trần — câu luật nằm ở khối khuyến cáo
    xung = []
    cc_moi = gop_cum(gop(cc_moi, ban_khong_dau(cc_moi)))   # bước 5b: khách gõ không dấu
    o_moi = dict(o, cau_bat_buoc=" · ".join(cau) or "không", chu_cam_nganh=" · ".join(cc_moi) or "không",
                 khuyen_cao=SK.van_khuyen_cao(cau) if cau else "không",
                 khuyen_cao_khi=((ng.get("khuyen_cao_khi") or "").strip() or "mọi bài") if cau else "không")
    for x in ho_so.chu_cam_chung(o=o_moi):
        for c in trong_cau(x, cau):
            xung.append("chữ cấm chung '%s' (KIEM-CHUNG.md, không có điều kiện) nằm trong câu bắt buộc \"%s\" — "
                        "máy đồng bộ không sửa được luật chung; báo người giữ khung" % (x, c[:70]))
    for ten in ("xung_ho_cam", "chu_cam_rieng"):
        for x in ds(o.get(ten)):
            for c in trong_cau(x, cau):
                xung.append("ô %s có '%s' nằm trong câu bắt buộc \"%s\" — sửa ô %s (chữ quá ngắn hoặc trùng luật)" % (ten, x, c[:70], ten))
    return {"cau": cau, "cc_moi": cc_moi, "cc_cu": cc_cu, "cond": cond, "da_doi": da_doi, "them_cua_ban": them_cua_ban,
            "xung": list(dict.fromkeys(xung)), "o_moi": o_moi}


def cau_hinh(o, c_goc):
    c = dict(c_goc)
    c["o"] = o
    c["chu_cam_nganh"] = ds(o.get("chu_cam_nganh"))
    c["xung_ho_cam"] = ds(o.get("xung_ho_cam"))
    c["chu_cam_rieng"] = ds(o.get("chu_cam_rieng"))
    c["chu_cam"] = ho_so.chu_cam_chung(o=o)
    return c


def nap_ban_chep(p):
    """Đọc hồ sơ qua bản chép tạm; hồ sơ mẫu ⇒ la_ho_so_mau -> chay_thu (đúng bước người dùng làm khi chạy thử)."""
    s = doc(p)
    s = re.sub(r"^- la_ho_so_mau:.*$", "- chay_thu: có — tự kiểm đồng bộ (dong_bo_nganh.py)", s, count=1, flags=re.M)
    fd, tam = tempfile.mkstemp(suffix=".md")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(s)
    try:
        return ho_so.nap(tam)
    finally:
        os.remove(tam)


def tu_kiem(ng, kq, c_khach):
    """-> list (đạt?, tên, ghi chú)."""
    ra = []
    c = cau_hinh(kq["o_moi"], c_khach)
    # (a) bài giả của chính shop: khối khuyến cáo đủ câu bắt buộc phải qua cả hai máy
    if kq["cau"]:
        than = "%s gửi %s một tin ngắn trong tuần.\n\n%s\n" % (c.get("thuong_hieu") or "", c.get("goi_khach") or "",
                                                         SK.dong_khoi(kq["cau"])[0])
        chan, _ = G.soi_mot("bai-fb-tu-kiem.md", than, c, ca_tep=True)
        loi = [(m, cau) for m, cau in chan if m in MA_CHU] + SK.soi_van(than, kq["o_moi"], la_bai=True)
        ra.append((not loi, "bài giả có khối khuyến cáo đủ câu bắt buộc, chấm bằng hồ sơ của bạn",
                   "; ".join(cau for _, cau in loi) or "không dính chữ cấm, xưng hô"))
        # (c) vòng 3: chữ trần trùng câu bắt buộc, viết ở phần văn ⇒ phải CHẶN (lỗ cụm hẹp vòng 2)
        for x, _cau, _ng in kq["da_doi"]:
            lach = "%s vừa về hàng mới, %s cho %s.\n\n%s\n" % (c.get("thuong_hieu") or "", x, c.get("goi_khach") or "",
                                                            SK.dong_khoi(kq["cau"])[0])
            m1 = {m for m, _ in G.soi_mot("bai-fb-lach.md", lach, c, ca_tep=True)[0]}
            m2 = {m for m, _ in SK.soi_van(lach, kq["o_moi"], la_bai=True)}
            ok = "tu-cam-nganh" in m1 and "tu-cam-nganh" in m2
            ra.append((ok, "bài lách bằng chữ trần '%s' ở phần văn (mong CHẶN)" % x,
                       "soi_bai_fb: %s · soi_khuyen_cao: %s" % (" ".join(sorted(m1)) or "không chặn",
                                                                 " ".join(sorted(m2)) or "không chặn")))
    # (b) bài thử của ngành, chấm bằng chữ cấm mới (giọng của shop mẫu ngành — bài thử viết cho shop đó)
    p_mau = os.path.join(GOC, ng.get("ho_so_mau", "")) if ng.get("ho_so_mau") else ""
    c_mau = nap_ban_chep(p_mau) if p_mau and os.path.isfile(p_mau) else None
    if c_mau is None:
        ra.append((False, "bài thử của ngành", "không thấy hồ sơ mẫu ngành `%s`" % ng.get("ho_so_mau", "")))
        return ra
    o_thu = dict(c_mau["o"], **{k: kq["o_moi"][k] for k in O_GHI})
    c2 = cau_hinh(o_thu, c_mau)
    for v in ng["ca_thu"]:
        m = RE_CA.match(v)
        if not m:
            ra.append((False, v, "dòng ca_thu sai dạng"))
            continue
        tep, kv, ma = m.group(1), m.group(2), set(m.group(3).split())
        pt = os.path.join(CA_THU, tep)
        if not os.path.isfile(pt):
            ra.append((False, tep, "không thấy bài thử"))
            continue
        chan, _ = G.soi_mot(tep, doc(pt), c2, ca_tep=True)
        chan = chan + SK.soi_van(nfc(doc(pt)), o_thu, la_bai=True)
        mc = {x for x, _ in chan} & MA_CHU
        if kv == "ĐẠT":
            ok, gc = not mc, "; ".join(cau for x, cau in chan if x in MA_CHU) or "qua"
        else:
            can = ma & MA_CHU
            ok, gc = can <= mc, "chặn đúng: %s" % (" ".join(sorted(mc)) or "không chặn gì")
        ra.append((ok, "%s (mong %s)" % (tep, kv), gc))
    return ra


def ghi_ho_so(p, o_moi):
    s = doc(p)
    crlf = "\r\n" in s
    s = s.replace("\r\n", "\n")
    truoc = "chu_cam_nganh"
    for k in O_GHI:
        dong = "- %s: %s" % (k, o_moi[k])
        if re.search(r"^- %s:.*$" % k, s, re.M):
            s = re.sub(r"^- %s:.*$" % k, lambda _m: dong, s, count=1, flags=re.M)
        else:   # hồ sơ cũ thiếu ô: chèn ngay sau ô đứng trước (và các dòng ↳ của nó)
            m = re.search(r"^- %s:.*\n(?:[ \t]+↳.*\n)*" % truoc, s, re.M)
            if not m:
                return False
            s = s[:m.end()] + dong + "\n" + s[m.end():]
        truoc = k
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace("\n", "\r\n") if crlf else s)
    return True


def ghi_nhat_ky(p_nk, ma, p_hs, kq, kiem):
    gio = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    l = ["", "## %s · ngành `%s` · hồ sơ `%s`" % (gio, ma, os.path.relpath(p_hs, GOC).replace(os.sep, "/")), ""]
    l.append("- Câu bắt buộc (ô `cau_bat_buoc`): %s" % (" · ".join(kq["cau"]) or "không"))
    l.append("- Chữ cấm ngành trước: %s" % (" · ".join(kq["cc_cu"]) or "không"))
    l.append("- Chữ cấm ngành sau: %s" % (" · ".join(kq["cc_moi"]) or "không"))
    giu = [x for x in kq["them_cua_ban"] if x not in {d[0] for d in kq["da_doi"]}]
    if giu:
        l.append("- Giữ chữ bạn tự thêm: %s" % " · ".join(giu))
    if kq["cau"]:
        l.append("- Khối khuyến cáo (ô `khuyen_cao`) — bài mạng xã hội dán nguyên dòng: `%s` · trang web: `%s`"
                 % SK.dong_khoi(kq["cau"]))
    for x, cau, nguon in kq["da_doi"]:
        l.append("- Chữ trần '%s' (%s) nằm trong câu bắt buộc \"%s…\" ⇒ vẫn CẤM ở phần văn; câu luật đặt trong khối "
                 "khuyến cáo nên không bị chặn oan." % (x, nguon, cau[:50]))
    for x in kq["cond"]:
        if x not in {d[0] for d in kq["da_doi"]}:
            l.append("- Chữ cấm chung '%s' tắt ở KIEM-CHUNG (vì hồ sơ có câu bắt buộc) ⇒ chuyển vào ô chu_cam_nganh, vẫn chặn." % x)
    l.append("- Tự kiểm: %d/%d đạt" % (sum(1 for ok, _, _ in kiem if ok), len(kiem)))
    moi = not os.path.isfile(p_nk)
    with open(p_nk, "a", encoding="utf-8") as f:
        if moi:
            f.write("# NHẬT KÝ ĐỒNG BỘ MÁY CHẤM\n\n> Máy `phong/noi-dung-social/cong-cu/dong_bo_nganh.py --ghi` viết tệp này mỗi lần đồng bộ: "
                    "đổi chữ cấm nào, vì sao, chữ nào nay người duyệt phải đọc. Đọc trước khi đăng bài đầu tiên.\n")
        f.write("\n".join(l) + "\n")


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="Đồng bộ máy chấm theo ngành + hồ sơ của bạn")
    ap.add_argument("ma", nargs="?")
    ap.add_argument("--ho-so", default=ho_so.HO_SO)
    ap.add_argument("--ghi", action="store_true")
    ap.add_argument("--ds", action="store_true")
    ap.add_argument("--nhat-ky", default=NHAT_KY)
    a = ap.parse_args()
    co = sorted(f[:-3] for f in os.listdir(NGANH) if f.endswith(".md") and f != "README.md")
    if a.ds or not a.ma:
        print("Mã ngành: " + " · ".join(co))
        print("Không thấy ngành của bạn ⇒ chọn ngành gần nhất, hoặc đọc phong/noi-dung-social/nganh/README.md.")
        return 0 if a.ds else 2
    ng = doc_tep_nganh(a.ma)
    if ng is None:
        print("HỎNG: không có ngành '%s'. Mã có: %s" % (a.ma, " · ".join(co)))
        return 2
    if not os.path.isfile(a.ho_so):
        print("HỎNG: không có hồ sơ %s" % a.ho_so)
        return 2
    if a.ghi:
        sys.path.insert(0, os.path.join(GOC, "cong-cu"))
        import vung_an_toan as VAT  # vòng 13 · KW: --ghi chỉ sửa hồ sơ (của shop / hồ sơ mẫu / bản chép trong _tam), không tệp khác
        for co, d, kw in (("--ho-so", a.ho_so, dict(them=("HO-SO-DOANH-NGHIEP.md", "vi-du-ho-so/ho-so-*.md", "_tam/**"), duoi=(".md",),
                                                     vung_chung=False, bo_qua_ten=True)),
                          ("--nhat-ky", a.nhat_ky, dict(them=("DONG-BO-MAY-CHAM.md",), ten="DONG-BO-MAY-CHAM.md"))):
            ld = VAT.ly_do_cam_ghi(d, **kw)
            if ld:
                print(VAT.bao_tu_choi("dong_bo_nganh.py --ghi", co, d, ld))
                return 2
    c_khach = nap_ban_chep(a.ho_so)
    kq = tinh(ng, c_khach["o"])
    print("ĐỒNG BỘ MÁY CHẤM · ngành %s · hồ sơ %s" % (a.ma, os.path.relpath(a.ho_so, GOC)))
    print("  câu bắt buộc: %s" % (" · ".join(kq["cau"]) or "không"))
    print("  chữ cấm ngành: %s" % (" · ".join(kq["cc_moi"]) or "không"))
    if "cau_bat_buoc" not in c_khach["o"]:
        print("  ⚠️ hồ sơ chưa có ô cau_bat_buoc ⇒ chữ cấm chung có điều kiện (%s) đang KHÔNG được kiểm. --ghi sẽ thêm ô."
              % (" · ".join(chung_co_dieu_kien(c_khach["o"])) or "—"))
    if kq["cau"]:
        print("  khối khuyến cáo (ô khuyen_cao): %s" % SK.dong_khoi(kq["cau"])[0])
    for x, cau, nguon in kq["da_doi"]:
        print("  giữ chữ trần '%s' (%s, trùng câu bắt buộc) — cấm ở phần văn, câu luật nằm trong khối" % (x, nguon))
    if ng.get("doi_khi_trung"):
        print("  ⚠️ tệp ngành còn dòng doi_khi_trung (cách vòng 2) — vòng 3 không dùng nữa, bỏ dòng đó")
    lq = (c_khach["o"].get("luat_quang_cao_rieng") or "").strip().lower()
    # vòng 14 · G-N: chữ cấm ngành KHÔNG có nghĩa là ngành có luật quảng cáo riêng (gốm có chữ cấm vì nói sai sự thật,
    # không có luật riêng). Luật riêng = có câu bắt buộc, hoặc ngành khớp từ khoá một dòng mục 6 của luat-noi-dung.md
    # có chữ cấm máy (cùng điều thu_nganh.py đòi `có`). Dòng mục 6 không có chữ máy (`—`) chỉ là "đọc thêm": từ khoá
    # rộng (`căn hộ` khớp "bàn ăn cho căn hộ") ⇒ không báo, để khỏi hỏi oan chủ.
    luat = [t for t, cc in khop_muc_6(c_khach["o"]) if cc]
    if (kq["cau"] or luat) and lq.startswith("không"):
        print("  ⚠️ ngành có luật quảng cáo riêng (%s) mà ô luat_quang_cao_rieng ghi 'không' — sửa ô đó (luat-noi-dung.md mục 6)"
              % (" · ".join(x[:40] for x in luat) or "có câu bắt buộc"))
    if kq["xung"]:
        print("\nXUNG ĐỘT — chưa ghi gì (%d):" % len(kq["xung"]))
        for x in kq["xung"]:
            print("  - " + x)
        return 1
    kiem = tu_kiem(ng, kq, c_khach)
    print("\nTỰ KIỂM sau đồng bộ:")
    for ok, ten, gc in kiem:
        print("  %s %s — %s" % ("✓" if ok else "✗", ten, gc[:200]))
    if not all(ok for ok, _, _ in kiem):
        print("\nTỰ KIỂM SAI — chưa ghi gì. Máy chấm sẽ chấm sai bài của ngành này với dữ liệu hiện tại: báo người giữ khung.")
        return 1
    doi = [k for k in O_GHI if (c_khach["o"].get(k) or "").strip() != kq["o_moi"][k]]
    if not a.ghi:
        print("\n%s Chạy lại với --ghi để ghi vào hồ sơ." % ("Hồ sơ đã khớp, không cần đổi." if not doi else "Cần đổi ô: %s." % ", ".join(doi)))
        return 0
    if doi:
        if not ghi_ho_so(a.ho_so, kq["o_moi"]):
            print("HỎNG: hồ sơ không có ô chu_cam_nganh để ghi")
            return 2
    ghi_nhat_ky(a.nhat_ky, a.ma, a.ho_so, kq, kiem)
    print("\nĐÃ GHI: %s · nhật ký: %s" % ("ô " + ", ".join(doi) if doi else "hồ sơ đã khớp, không đổi ô nào",
                                        os.path.relpath(a.nhat_ky, GOC) if a.nhat_ky.startswith(GOC) else a.nhat_ky))
    return 0


if __name__ == "__main__":
    sys.exit(main())

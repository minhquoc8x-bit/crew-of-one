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

HERE = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ho_so  # noqa: E402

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
# Rác trong vùng văn — chỉ bốn loại, đều do MÁY sinh: `>` chú thích · `|` bảng ảnh · `---` · `<!--`.
# ⛔ KHÔNG lọc theo `1.` `2.` — bài học "cắt theo dấu mốc, đừng đoán theo hình dạng dòng" (AGENTS.md mục 8.7):
#    bản cũ bỏ mọi dòng đánh số, một dòng chứa 5 thứ cấm đi qua cổng với 0 lỗi chặn.
RE_RAC_TRONG_VAN = re.compile(r"^\s*(?:>|\||-{3,}|<!--|###)")


def phan_van(than, ca_tep=False):
    """Chỉ lấy phần VĂN. Có dấu mốc ⇒ sau dấu mốc; không có ⇒ cả khối (thừa còn hơn thiếu)."""
    m = None if ca_tep else RE_MOC_VAN.search(than)
    vung = than[m.end():] if m else than
    return "\n".join(s.strip() for s in vung.splitlines() if s.strip() and not RE_RAC_TRONG_VAN.match(s.strip()))


RE_DONG_ANH = re.compile(
    r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*\[mở\]\([^)]*\)\s*\|\s*(?:.*?)\s*\|\s*(.*?)\s*\|\s*$", re.M)


def soi_mot(ten, than, cau_hinh=None, ca_tep=False):
    c = cau_hinh or cau_hinh_mac_dinh()
    chan, xem = [], []
    van = phan_van(than, ca_tep)
    m = None if ca_tep else RE_MOC_VAN.search(than)
    trang_thai = (m.group(1) if m else "").strip()
    if not van.strip() or "[ ] chưa viết" in trang_thai:
        return [], [("chua-viet", "Bài chưa có phần văn — cổng gác bỏ qua, viết xong soi lại.")]
    if not ca_tep and not m:
        xem.append(("thieu-moc-van", "Khối bài KHÔNG có dòng `**Văn:**` — đang soi cả khối (thừa còn hơn thiếu)."))
    thap = van.lower()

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
    if th.lower() not in thap:
        chan.append(("thieu-ten", "Không có tên thương hiệu `%s` trong phần văn." % th))
    else:
        n = len(re.findall(r"\S+", van[:thap.index(th.lower())]))
        if n > NGUONG_TEN:
            xem.append(("ten-qua-sau", "Tên `%s` xuất hiện lần đầu ở chữ thứ %d — Facebook cắt quanh chữ ~%d."
                        % (th, n, NGUONG_TEN)))
    # 3. Chữ cấm chung · xưng hô cấm · chữ cấm riêng
    for nhom, ma, ds in (("chung", "tu-cam", c.get("chu_cam", [])),
                         ("xưng hô cấm (hồ sơ)", "xung-ho", c.get("xung_ho_cam", [])),
                         ("riêng (hồ sơ)", "tu-cam-rieng", c.get("chu_cam_rieng", [])),
                         ("ngành — luật quảng cáo (hồ sơ)", "tu-cam-nganh", c.get("chu_cam_nganh", []))):
        for t in ds:
            if t.lower() in thap:
                chan.append((ma, "Chữ cấm %s: '%s'" % (nhom, t)))
    gk = (c.get("goi_khach") or "").strip()
    if gk and not RE_KHUON.search(gk) and gk.lower() not in thap:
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
    # 6. Độ dài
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ho_so.py — đọc HỒ SƠ DOANH NGHIỆP + chữ cấm chung của phòng (bản 1.3b, BH7 · BH9: hồ sơ ở GỐC khung, một tệp mọi phòng).

Một chỗ đọc, nhiều máy dùng: `soi_bai_fb.py` (cổng gác bài) và người dùng (xem hồ sơ còn thiếu gì).
Cách đọc ô dùng CHUNG hàm của `dieu-phoi/giao-viec/kiem_phieu.py` (doc_ho_so, o_chua_dien) — không chép lại,
hai bộ đọc là hai bộ sẽ lệch nhau.

Chạy:  py -B phong/noi-dung-social/cong-cu/ho_so.py          (macOS/Linux: python3 -B …)
       → in các ô còn chưa điền; mã thoát 0 = đủ · 1 = còn ô chưa điền · 2 = không có hồ sơ.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(HERE)
GOC = os.path.dirname(os.path.dirname(PHONG))
HO_SO = os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")   # BH9: cấp dự án (trước: phong/noi-dung-social/)
TEN_PHONG = os.path.basename(PHONG)                 # ô "Riêng phòng" của phòng khác không tính
KIEM_CHUNG = os.path.join(PHONG, "KIEM-CHUNG.md")
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402


def danh_sach(v):
    """Ô danh sách ` · ` -> list; `không`/`chưa có`/chưa điền -> []."""
    if v is None or KP.RE_KHUON.search(v):   # ô chưa điền: không có gì để cấm (dòng "chưa điền" đã chặn riêng)
        return []
    if v.strip().lower() in KP.TRONG:
        return []
    return [x.strip() for x in v.split(" · ") if x.strip()]


def chu_cam_chung(p=KIEM_CHUNG, o=None):
    """Chữ cấm CHUNG = các dòng `khong_co_chu: … ~ <chữ>` của KIEM-CHUNG.md không mang `{ho_so.…}`.
    (BH8) Dòng có đuôi `@khi: <ô> = <giá trị>` chỉ tính khi hồ sơ `o` có ô đó bắt đầu bằng giá trị (cùng luật kiem_phieu.py)."""
    ra = []
    try:
        dk = KP.doc_muc_kiem(KP.doc_tep(p)) or []
    except OSError:
        return ra
    for loai, gt, _ in dk:
        if loai == "khong_co_chu" and "~" in gt and "{ho_so." not in gt:
            k = KP.RE_KHI.search(gt)
            if k:
                v = ((o or {}).get(k.group(1)) or "").strip().lower()
                if KP.RE_KHUON.search(v) or not v.startswith(k.group(2).strip().lower()):
                    continue
                gt = gt[:k.start()]
            ra.append(gt.split("~", 1)[1].strip())
    return ra


def nap(p=HO_SO):
    """-> dict cấu hình cho cổng gác, hoặc None nếu không có hồ sơ."""
    if not os.path.isfile(p):
        return None
    o = KP.o_cua_phong(KP.doc_ho_so(p), KP.phan_ho_so(p), TEN_PHONG)
    th = (o.get("thuong_hieu") or "{{THUONG_HIEU}}").strip()  # khuon-ok: hồ sơ chưa điền ⇒ giữ chữ khuôn để máy chặn bài
    return {
        "o": o,
        "chua_dien": KP.o_chua_dien(o),
        "thuong_hieu": th,
        "tu_xung": o.get("tu_xung", ""),
        "goi_khach": o.get("goi_khach", ""),
        "xung_ho_cam": danh_sach(o.get("xung_ho_cam")),
        "chu_cam_rieng": danh_sach(o.get("chu_cam_rieng")),
        "chu_cam_nganh": danh_sach(o.get("chu_cam_nganh")),     # BH9: luật quảng cáo ngành (luat-noi-dung.md mục 6)
        "cho_de_gia": o.get("cho_de_gia", ""),
        "khuon_cho_phep": KP.khuon_cho_phep(o),
    }


def so_gia(cho_de_gia):
    """(tập số tiền hợp lệ | None, ghi chú). None = không có tệp giá để so; tập rỗng + 'khong-dang' = cấm ghi giá."""
    v = (cho_de_gia or "").strip()
    if not v or KP.RE_KHUON.search(v):
        return None, "chua-dien"
    if v.lower().startswith("không"):
        return set(), "khong-dang"
    for tok in re.findall(r"[\w./\\-]+\.(?:json|csv|md|txt)", v):
        for p in (os.path.join(GOC, tok), os.path.join(PHONG, tok)):
            if os.path.isfile(p):
                return set(re.findall(r"\b\d{3,}\b", open(p, encoding="utf-8", errors="replace").read())), p
    return None, "khong-thay-tep"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    c = nap()
    if c is None:
        print("KHÔNG CÓ hồ sơ: %s" % os.path.relpath(HO_SO, GOC))
        return 2
    print("Hồ sơ: %s · thương hiệu: %s" % (os.path.relpath(HO_SO, GOC), c["thuong_hieu"]))
    if KP.chay_thu(c["o"]):
        print("  ⚠️ HỒ SƠ CHẠY THỬ (ô chay_thu) — doanh nghiệp hư cấu, bài chỉ để đo, không đăng")
    print("  chữ cấm chung (KIEM-CHUNG.md): %d · xưng hô cấm: %s · chữ cấm riêng: %s · chữ cấm ngành: %s"
          % (len(chu_cam_chung()), " · ".join(c["xung_ho_cam"]) or "không", " · ".join(c["chu_cam_rieng"]) or "không",
             " · ".join(c["chu_cam_nganh"]) or "không"))
    if c["chua_dien"]:
        print("  CHƯA ĐIỀN %d ô: %s" % (len(c["chua_dien"]), ", ".join(k for k, _ in c["chua_dien"])))
        print("  ⇒ điền theo dòng ↳ dưới mỗi ô (Bản Trọn bộ: lệnh /khoi-tao · Bản Miễn phí: lệnh /nap-du-lieu, hoặc tự điền rồi chạy dong_bo_nganh.py <mã> --ghi); mẫu: vi-du-ho-so/ho-so-tiem-banh.md")
        return 1
    print("  ĐỦ ô.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

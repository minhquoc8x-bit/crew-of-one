#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""soi_carousel.py — bài nhiều ảnh lướt ngang (carousel) 5–7 trang, trang 1 mở bằng tên, trang cuối có lời mời (13/12/2026).

Ý lấy từ minhnv0807/ai-business-skills (giấy phép MIT, Copyright (c) 2025 Over Powers Agency), skill
`43-carousel-instagram-linkedin`: mạch Mở → Vấn đề → Điều mới → Cách làm → Bằng chứng → Lời mời, mỗi trang ít chữ,
tên ở trang đầu và trang cuối. Danh sách LẤY (nghiên cứu đối thủ), món 11. Viết lại từ đầu cho MNMD, không chép mã của họ.
Ghi công: NGUON-BEN-THU-BA.md. Luật: `phong/noi-dung-social/luat-noi-dung.md` mục 8a.

Quy ước tệp: `carousel-<n>.md`, mỗi trang một tiêu đề `## Trang <số>` (hoặc `## Slide <số>`), chữ trên ảnh nằm dưới.
Máy kiểm:
  - số trang 5–7 (ít hơn: không đủ mạch; nhiều hơn: người lướt bỏ dở)
  - trang 1 ≤ 15 chữ và có tên thương hiệu (ô `thuong_hieu`)
  - mỗi trang ≤ 35 chữ (chữ trên ảnh, đọc trên điện thoại)
  - trang cuối có lời mời: nhắn / gọi / đặt / ghé / zalo / inbox / liên hệ / hotline (cách chốt đơn ghi ở ô `kenh_chot_don`)
Chạy (từ gốc khung):
  py -B phong/noi-dung-social/cong-cu/soi_carousel.py <tệp hoặc thư mục ra> [--ho-so P] [--khong-co-thi-bo-qua]
Mã thoát: 0 = mọi carousel đạt · 1 = có carousel hỏng · 2 = không có carousel / sai tham số
          (--khong-co-thi-bo-qua: không có ⇒ KHÔNG ÁP, mã 0). Không ghi tệp nào. Chỉ thư viện chuẩn.
Máy không nhìn ảnh, không chấm mạch ý: thứ tự Mở → … → Lời mời là mục mắt.
"""
import glob
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402

SO_TRANG = (5, 7)
CHU_TRANG_1 = 15
CHU_MOT_TRANG = 35
LOI_MOI = ["nhắn", "gọi", "đặt", "ghé", "zalo", "inbox", "liên hệ", "tin nhắn", "hotline"]
RE_TRANG = re.compile(r"^##\s+(?:trang|slide)\s+\d+\b.*$", re.M | re.I)
RE_CHU_THICH = re.compile(r"<!--.*?-->", re.S)
RE_TU = re.compile(r"\w+", re.U)


def nfc(s):
    return unicodedata.normalize("NFC", s or "").lower()


def tach_trang(van):
    van = RE_CHU_THICH.sub(" ", van)
    moc = list(RE_TRANG.finditer(van))
    return [van[m.end():(moc[i + 1].start() if i + 1 < len(moc) else len(van))].strip() for i, m in enumerate(moc)]


def soi_mot(van, o):
    """-> danh sách lỗi (rỗng = đạt)."""
    loi = []
    trang = tach_trang(van)
    if not SO_TRANG[0] <= len(trang) <= SO_TRANG[1]:
        loi.append("có %d trang, cần %d–%d (mỗi trang một tiêu đề `## Trang <số>`)" % (len(trang), *SO_TRANG))
    if not trang:
        return loi
    ten = (o.get("thuong_hieu") or "").strip()
    if ten and not KP.RE_KHUON.search(ten) and nfc(ten) not in nfc(trang[0]):
        loi.append("trang 1 chưa có tên thương hiệu \"%s\"" % ten)
    n1 = len(RE_TU.findall(trang[0]))
    if n1 > CHU_TRANG_1:
        loi.append("trang 1 dài %d chữ, cần ≤ %d — trang mở chỉ một câu" % (n1, CHU_TRANG_1))
    for i, t in enumerate(trang, 1):
        n = len(RE_TU.findall(t))
        if n > CHU_MOT_TRANG:
            loi.append("trang %d dài %d chữ, cần ≤ %d" % (i, n, CHU_MOT_TRANG))
    kenh = o.get("kenh_chot_don") or ""
    if not any(re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", nfc(trang[-1])) for w in LOI_MOI):
        loi.append("trang cuối chưa có lời mời (theo ô kenh_chot_don: %s)" % (kenh or "chưa điền"))
    return loi


def main(a):
    bo_qua = "--khong-co-thi-bo-qua" in a
    ho_so = os.path.abspath(a[a.index("--ho-so") + 1]) if "--ho-so" in a else os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")
    vt = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1] == "--ho-so")]
    if not vt:
        print(__doc__)
        return 2
    o = KP.doc_ho_so(ho_so) if os.path.isfile(ho_so) else {}
    tep = []
    for d in vt:
        tep += [d] if os.path.isfile(d) else glob.glob(os.path.join(d, "**", "carousel-*.md"), recursive=True)
    tep = sorted(set(tep))
    if not tep:
        print("KHÔNG ÁP — không có tệp carousel-*.md." if bo_qua else "Không có carousel để soi.")
        return 0 if bo_qua else 2
    hong = 0
    for p in tep:
        with open(p, encoding="utf-8") as f:
            loi = soi_mot(f.read(), o)
        print(("✗ " if loi else "✓ ") + os.path.basename(p) + ("" if not loi else ": " + " · ".join(loi)))
        hong += bool(loi)
    print("\n%d carousel · %d hỏng." % (len(tep), hong))
    return 1 if hong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_phieu_cu.py — phép thử: thêm ô hồ sơ SAU khi việc đã xong không làm trượt bước cũ (vòng 12 · BH26 G3).

    py -B dieu-phoi/giao-viec/thu_phieu_cu.py          (macOS/Linux: python3 -B …)

Vì sao: /khoi-tao thêm ô (vd cau_khach_hay_hoi) sau khi bước đã ĐẠT ⇒ dòng "brief chép ô hồ sơ" của phiếu cũ
TRƯỢT vì phiếu viết lúc ô chưa có. Máy kiem_phieu miễn ô điền SAU khi mọi tệp đầu ra đã xong; giao mới hoặc
đầu ra mới hơn hồ sơ thì vẫn bắt chép đủ. Mã thoát: 0 mọi ca đúng · 1 có ca sai. Chỉ thư viện chuẩn.
"""
import os
import shutil
import sys
import tempfile
import time

DAY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DAY)
import kiem_phieu as kp  # noqa: E402

HS = "HO-SO-DOANH-NGHIEP.md"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    tmp = tempfile.mkdtemp(prefix="thu phieu cu ")
    kq = []
    try:
        goc = os.path.join(tmp, "khung")
        ra = os.path.join(goc, "ra")
        os.makedirs(ra)
        p_hs = os.path.join(goc, HS)
        kp.O_CHEP_PHIEU = ["ten_doanh_nghiep", "cau_khach_hay_hoi", "chay_thu"]
        phieu = "# Phiếu\n\n## HỒ SƠ\n- ten_doanh_nghiep: Quán Mây\n- cau_khach_hay_hoi: chưa có\n\n## KIỂM\n- co_file: a.md\n"

        def dat_gio(p, t):
            os.utime(p, (t, t))

        def ghi(p, s, t):
            open(p, "w", encoding="utf-8").write(s)
            dat_gio(p, t)

        def chay(phieu_text, dau_ra=ra):
            kp.PHIEU_TEXT = phieu_text
            return kp.kiem_dieu_kien("phieu_chep_ho_so", HS, dau_ra, goc, 0, False)

        bay_gio = time.time()
        hs_moi = "- ten_doanh_nghiep: Quán Mây\n- cau_khach_hay_hoi: có ship không?\n"
        ghi(os.path.join(ra, "a.md"), "bài\n", bay_gio - 3600)
        ghi(p_hs, hs_moi, bay_gio)
        r, b = chay(phieu)
        kq.append(("phiếu chép 'chưa có', đầu ra cũ hơn hồ sơ ⇒ ĐẠT có ghi chú", r == "ĐẠT" and "SAU khi việc đã xong" in b
                   and "cau_khach_hay_hoi" in b, f"{r} · {b}"))
        r, b = chay(phieu.replace("- cau_khach_hay_hoi: chưa có\n", ""))
        kq.append(("phiếu không có dòng ô mới, đầu ra cũ ⇒ ĐẠT", r == "ĐẠT", f"{r} · {b}"))
        dat_gio(os.path.join(ra, "a.md"), bay_gio + 60)
        r, b = chay(phieu)
        kq.append(("đầu ra MỚI hơn hồ sơ (làm sau khi điền) ⇒ vẫn TRƯỢT", r == "TRƯỢT" and "cau_khach_hay_hoi" in b, f"{r} · {b}"))
        dat_gio(os.path.join(ra, "a.md"), bay_gio - 3600)
        r, b = chay(phieu.replace("cau_khach_hay_hoi: chưa có", "cau_khach_hay_hoi: có giao tận nơi không?"))
        kq.append(("phiếu chép giá trị KHÁC (không trống) ⇒ vẫn TRƯỢT", r == "TRƯỢT", f"{r} · {b}"))
        ghi(p_hs, "- ten_doanh_nghiep: Quán Mây Mới\n- cau_khach_hay_hoi: có ship không?\n", bay_gio)
        r, b = chay(phieu)
        kq.append(("ô CŨ đổi giá trị (không phải ô mới điền) ⇒ vẫn TRƯỢT", r == "TRƯỢT" and "ten_doanh_nghiep" in b, f"{r} · {b}"))
        ghi(p_hs, hs_moi, bay_gio)
        rong = os.path.join(goc, "ra-rong")
        os.makedirs(rong)
        r, b = chay(phieu, rong)
        kq.append(("chưa có đầu ra (giao mới) ⇒ vẫn TRƯỢT", r == "TRƯỢT", f"{r} · {b}"))
        r, b = chay(phieu.replace("chưa có", "có ship không?"))
        kq.append(("phiếu chép đủ ⇒ ĐẠT như cũ", r == "ĐẠT" and "chép đủ" in b, f"{r} · {b}"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    dat = 0
    for ten, ok, ghi_ in kq:
        dat += ok
        print(f"{'ĐẠT ' if ok else 'TRƯỢT'} · {ten}" + ("" if ok else f" · {ghi_}"))
    print(f"\n{dat} đạt · {len(kq) - dat} trượt")
    return 0 if dat == len(kq) else 1


if __name__ == "__main__":
    sys.exit(main())

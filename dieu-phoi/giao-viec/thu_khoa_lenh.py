#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_khoa_lenh.py — phép thử KHOÁ DÒNG `lenh:` của kiem_phieu.py (vòng 8 · BH24 A2).

    py -B dieu-phoi/giao-viec/thu_khoa_lenh.py          (macOS/Linux: python3 -B …)

Vì sao: vòng 8 cho sẵn quyền sửa tệp trong dieu-phoi/giao-viec/. Nếu dòng `lenh:` trong PHIEU.md còn chạy được lệnh tuỳ ý thì
AI sửa phiếu rồi gọi kiem_phieu.py (cũng cho sẵn) là chạy được BẤT KỲ lệnh nào mà người mua không thấy. Máy này dựng một gốc
khung giả trong thư mục tạm của hệ điều hành, thử hai chiều: dòng đúng dạng phải chạy (đúng một máy, tham số giữ nguyên, kể cả
đường dẫn có dấu cách), dòng sai dạng phải HỎNG và KHÔNG chạy gì. Mã thoát: 0 mọi ca đúng · 1 có ca sai. Chỉ thư viện chuẩn.
"""
import os
import shutil
import sys
import tempfile

DAY = os.path.dirname(os.path.abspath(__file__))
sys.path.append(DAY)
import kiem_phieu as KP  # noqa: E402

MAY_GHI = '''import json, os, sys
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "da-chay.json"), "w", encoding="utf-8").write(json.dumps(sys.argv[1:]))
sys.exit(0)
'''


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    tmp = tempfile.mkdtemp(prefix="thu khoa lenh ")
    dat = sai = 0
    try:
        goc = os.path.join(tmp, "khung")
        for d in ("phong/web/cong-cu", "dieu-phoi/giao-viec/V1-1-web/ra", "_tam", "node_modules/x"):
            os.makedirs(os.path.join(goc, d))
        for f in ("phong/web/cong-cu/may.py", "dieu-phoi/giao-viec/V1-1-web/ra/doc.py", "_tam/doc.py",
                  "node_modules/x/doc.py", "dieu-phoi/giao-viec/may_goc.py"):
            with open(os.path.join(goc, f), "w", encoding="utf-8") as fh:
                fh.write(MAY_GHI)
        ra = os.path.join(goc, "dieu-phoi", "giao-viec", "V1-1-web", "ra")
        dau_vet = os.path.join(goc, "phong", "web", "cong-cu", "da-chay.json")

        def thu(dong, mong, tham=None, ten=""):
            nonlocal dat, sai
            if os.path.exists(dau_vet):
                os.remove(dau_vet)
            kq, bang = KP.kiem_mot("lenh", dong, ra, goc, 0)
            chay = None
            if os.path.exists(dau_vet):
                import json
                chay = json.load(open(dau_vet, encoding="utf-8"))
            ok = kq == mong and (tham is None or chay == tham) and (mong == "ĐẠT" or chay is None)
            dat, sai = dat + ok, sai + (not ok)
            if not ok:
                print(f"SAI  {ten or dong!r}: mong {mong} {tham} · máy {kq} chạy={chay} ({bang})")

        thu("py -B phong/web/cong-cu/may.py {ra} --cam \"chữa khỏi & cam kết\"", "ĐẠT", [ra, "--cam", "chữa khỏi & cam kết"])
        thu("python3 -B phong/web/cong-cu/may.py \"{ra}/a b.md\"", "ĐẠT", [ra + "/a b.md"])
        thu("py -3 -B dieu-phoi/giao-viec/may_goc.py x", "ĐẠT", None, "máy ở gốc giao-viec (khung) được chạy")
        thu("py -B phong/web/cong-cu/may.py {ra} & calc.exe", "HỎNG")
        thu("py -B phong/web/cong-cu/may.py {ra} && del /q *", "HỎNG")
        thu("py -B phong/web/cong-cu/may.py | more", "HỎNG")
        thu("py -B phong/web/cong-cu/may.py > ra.txt", "HỎNG")
        thu("cmd /c calc", "HỎNG")
        thu("powershell -c Remove-Item x", "HỎNG")
        thu("py -c \"import os\"", "HỎNG")
        thu("py -B -c \"import os\"", "HỎNG")
        thu("py -B -m http.server", "HỎNG")
        thu("py phong/web/cong-cu/may.py", "HỎNG", None, "thiếu -B")
        thu("py -B dieu-phoi/giao-viec/V1-1-web/ra/doc.py", "HỎNG", None, "máy AI tự viết trong thư mục phiếu")
        thu("py -B _tam/doc.py", "HỎNG")
        thu("py -B node_modules/x/doc.py", "HỎNG")
        thu("py -B ../ngoai.py", "HỎNG")
        thu("py -B " + os.path.join(goc, "phong", "web", "cong-cu", "may.py").replace("\\", "/"), "HỎNG", None, "đường dẫn tuyệt đối")
        thu("py -B {ra}/doc.py", "HỎNG", None, "máy nằm trong {ra}")
        thu("py -B khong/co.py", "HỎNG")
        thu("py -B phong/web/cong-cu/may.py \"chưa đóng", "HỎNG")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{dat} đạt · {sai} sai")
    print("KẾT LUẬN: " + ("ĐẠT — dòng lenh chỉ chạy đúng một máy khung, không qua shell" if not sai else "KHÔNG ĐẠT"))
    return 1 if sai else 0


if __name__ == "__main__":
    sys.exit(main())

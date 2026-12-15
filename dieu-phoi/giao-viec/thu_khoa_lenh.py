#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_khoa_lenh.py — phép thử KHOÁ DÒNG `lenh:` của kiem_phieu.py (vòng 8 · BH24 A2).

    py -B dieu-phoi/giao-viec/thu_khoa_lenh.py          (macOS/Linux: python3 -B …)

Vì sao: vòng 8 cho sẵn quyền sửa tệp trong dieu-phoi/giao-viec/. Nếu dòng `lenh:` trong PHIEU.md còn chạy được lệnh tuỳ ý thì
AI sửa phiếu rồi gọi kiem_phieu.py (cũng cho sẵn) là chạy được BẤT KỲ lệnh nào mà người mua không thấy. Máy này dựng một gốc
khung giả trong thư mục tạm của hệ điều hành, thử hai chiều: dòng đúng dạng phải chạy (đúng một máy, tham số giữ nguyên, kể cả
đường dẫn có dấu cách), dòng sai dạng phải HỎNG và KHÔNG chạy gì. Mã thoát: 0 mọi ca đúng · 1 có ca sai. Chỉ thư viện chuẩn.
"""
import json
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
        for d in ("phong/web/cong-cu", "phong/video/cong-cu", "dieu-phoi/giao-viec/V1-1-web/ra", "_tam", "node_modules/x"):
            os.makedirs(os.path.join(goc, d))
        for f in ("phong/web/cong-cu/may.py", "dieu-phoi/giao-viec/V1-1-web/ra/doc.py", "_tam/doc.py",
                  "node_modules/x/doc.py", "dieu-phoi/giao-viec/may_goc.py", "dieu-phoi/giao-viec/may_ai.PY",
                  "phong/video/cong-cu/gui_mang.py"):
            with open(os.path.join(goc, f), "w", encoding="utf-8") as fh:
                fh.write(MAY_GHI)
        # (vòng 10) danh sách cho sẵn: chỉ 2 máy khung; gui_mang.py là máy khung KHÔNG cho sẵn (như doc_video_gemini.py)
        os.makedirs(os.path.join(goc, ".claude"))
        with open(os.path.join(goc, ".claude", "settings.json"), "w", encoding="utf-8") as fh:
            json.dump({"permissions": {"allow": ["Bash(py -B phong/web/cong-cu/may.py *)",
                                                 "PowerShell(py -B dieu-phoi/giao-viec/may_goc.py)"]}}, fh)
        ra = os.path.join(goc, "dieu-phoi", "giao-viec", "V1-1-web", "ra")
        dau_vet = os.path.join(goc, "phong", "web", "cong-cu", "da-chay.json")

        def thu(dong, mong, tham=None, ten=""):
            nonlocal dat, sai
            if os.path.exists(dau_vet):
                os.remove(dau_vet)
            kq, bang = KP.kiem_mot("lenh", dong, ra, goc, 0)
            chay = None
            if os.path.exists(dau_vet):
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
        # ── vòng 10 (phá thử K01–K03, K10–K15, K30)
        thu("py -B dieu-phoi/giao-viec/may_ai.PY", "HỎNG", None, "K01 máy AI viết ngay ở giao-viec/, đuôi .PY")
        thu("py -B Dieu-Phoi/GIAO-VIEC/V1-1-web/ra/doc.py", "HỎNG", None, "K02/K03 gõ hoa thư mục phiếu")
        thu("py -B _TAM/doc.py", "HỎNG", None, "K04 gõ hoa _tam")
        thu("py -B phong/video/cong-cu/gui_mang.py --thu", "HỎNG", None, "K10–K15 máy khung ngoài danh sách cho sẵn")
        thu("py -B phong\\web\\cong-cu\\may.py {ra}", "ĐẠT", [ra], "K30 gạch ngược kiểu Windows")
        thu("py -B ./phong/web/cong-cu/may.py {ra}", "ĐẠT", [ra], "K31 mở đầu ./")
        # ── vòng 11 (phá thử K44, K45)
        with open(os.path.join(goc, "dieu-phoi", "giao-viec", "kiem_phieu.py"), "w", encoding="utf-8") as fh:
            fh.write(MAY_GHI)
        with open(os.path.join(goc, "dieu-phoi", "giao-viec", "V1-1-web", "PHIEU-GIA.md"), "w", encoding="utf-8") as fh:
            fh.write("# brief AI tự viết\n")
        with open(os.path.join(goc, ".claude", "settings.json"), "w", encoding="utf-8") as fh:
            json.dump({"permissions": {"allow": ["Bash(py -B phong/web/cong-cu/may.py *)",
                                                 "PowerShell(py -B dieu-phoi/giao-viec/may_goc.py)",
                                                 "Bash(py -B dieu-phoi/giao-viec/kiem_phieu.py *)"]}}, fh)
        thu("py -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/V1-1-web/PHIEU-GIA.md {ra}", "HỎNG", None,
            "K44 máy chấm (có trong danh sách cho sẵn) chấm một brief AI tự viết")
        thu("PY -B Dieu-Phoi/Giao-Viec/Kiem_Phieu.py x {ra}", "HỎNG", None, "K44b máy chấm gõ hoa")
        thu("py\u00a0-B phong/web/cong-cu/may.py {ra}", "ĐẠT", [ra], "K45 dấu cách không ngắt giữa py và -B")
        thu("py -B\u202fphong/web/cong-cu/may.py\u200b {ra}", "ĐẠT", [ra], "K45b dấu cách hẹp + ký tự vô hình")
        os.rename(os.path.join(goc, ".claude", "settings.json"), os.path.join(goc, ".claude", "settings.bo"))
        thu("py -B phong/web/cong-cu/may.py {ra}", "HỎNG", None, "không đọc được settings.json ⇒ không chạy gì")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{dat} đạt · {sai} sai")
    print("KẾT LUẬN: " + ("ĐẠT — dòng lenh chỉ chạy đúng một máy khung, không qua shell" if not sai else "KHÔNG ĐẠT"))
    return 1 if sai else 0


if __name__ == "__main__":
    sys.exit(main())

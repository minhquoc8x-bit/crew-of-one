#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thu_luat_rieng.py — máy thử lời báo "ngành có luật quảng cáo riêng" của dong_bo_nganh.py (vòng 14 · G-N).

Lỗi cũ: máy đồng bộ coi "tệp ngành có chữ cấm" là "ngành có luật quảng cáo riêng" ⇒ hồ sơ gốm, bánh, quán ăn…
ghi đúng `luat_quang_cao_rieng: không` vẫn bị báo ngược, chủ bị hỏi thêm một lượt về luật.
Luật riêng = có câu bắt buộc, hoặc ô `nganh` + `san_pham_dich_vu` khớp từ khoá một dòng mục 6 của luat-noi-dung.md
có chữ cấm máy (dòng `—` chỉ là đọc thêm: "bàn ăn cho căn hộ" khớp `căn hộ` của dòng bất động sản mà không phải luật).

Máy chạy dong_bo_nganh.py (không --ghi, chỉ in) trên hồ sơ mẫu của từng tệp ngành:
  1. Hồ sơ mẫu nguyên trạng ⇒ KHÔNG có lời báo.
  2. Bản chép trong thư mục tạm, ô `luat_quang_cao_rieng` đổi thành `không`:
     ngành mà hồ sơ mẫu ghi `có` ⇒ PHẢI có lời báo; ngành ghi `không` ⇒ không có.
Không sửa tệp nào ngoài thư mục tạm của máy.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(HERE)
GOC = os.path.dirname(os.path.dirname(PHONG))
NGANH = os.path.join(PHONG, "nganh")
MAY = os.path.join(HERE, "dong_bo_nganh.py")
BAO = "ngành có luật quảng cáo riêng"


def chay(ma, p):
    r = subprocess.run([sys.executable, MAY, ma, "--ho-so", p], capture_output=True,
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    return r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


def main():
    dat = truot = 0
    tam = tempfile.mkdtemp(prefix="thu-luat-rieng-")
    for ten in sorted(os.listdir(NGANH)):
        if not ten.endswith(".md") or ten == "README.md":
            continue
        ma = ten[:-3]
        s = open(os.path.join(NGANH, ten), encoding="utf-8").read()
        m = re.search(r"^- ho_so_mau:\s*(\S+)", s, re.M)
        if not m:
            continue
        p = os.path.join(GOC, m.group(1))
        hs = open(p, encoding="utf-8").read()
        mq = re.search(r"^- luat_quang_cao_rieng:\s*(.*)$", hs, re.M)
        co = bool(mq and mq.group(1).strip().lower().startswith("có"))
        ca = [("nguyên trạng", p, False)]
        p2 = os.path.join(tam, os.path.basename(p))
        with open(p2, "w", encoding="utf-8") as f:
            f.write(re.sub(r"^- luat_quang_cao_rieng:.*$", "- luat_quang_cao_rieng: không", hs, count=1, flags=re.M))
        ca.append(("ô đổi thành 'không'", p2, co))
        for nhan, pp, mong in ca:
            ra = BAO in chay(ma, pp)
            ok = ra == mong
            dat += ok
            truot += not ok
            print("%s %-14s %-20s mong %-8s ra %s" % ("✓" if ok else "✗", ma, nhan,
                                                       "BÁO" if mong else "im", "BÁO" if ra else "im"))
    for f in os.listdir(tam):
        os.remove(os.path.join(tam, f))
    os.rmdir(tam)
    print("\nthu_luat_rieng: %d đạt / %d trượt" % (dat, truot))
    return 1 if truot else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_luu_kq.py — phép thử `kiem_phieu.py --luu` (vòng 12 · BH26 G6).

    py -B dieu-phoi/giao-viec/thu_luu_kq.py          (macOS/Linux: python3 -B …)

Vì sao: AI chạy `kiem_phieu.py … > _tam/kq.txt` để giữ bản in; lệnh có `>` không khớp quyền cho sẵn
`py -B dieu-phoi/giao-viec/kiem_phieu.py *` ⇒ Claude Code hỏi chủ mỗi lần (BH26: 2/5 lần hỏi của Dựng thương hiệu).
`--luu _tam/<tệp>` làm cùng việc mà vẫn là một lệnh khớp quyền cho sẵn. Máy này dựng gốc khung giả trong thư mục tạm,
thử: ghi đúng bản in vào `_tam/`, mã thoát giữ nguyên, và mọi đích ngoài `_tam/` (`..`, `_tamx/`, thư mục phiếu,
tệp PHIEU.md, chính thư mục `_tam`) ⇒ HỎNG mã 2, không tạo tệp. Mã thoát: 0 mọi ca đúng · 1 có ca sai. Chỉ thư viện chuẩn.
"""
import os
import shutil
import subprocess
import sys
import tempfile

DAY = os.path.dirname(os.path.abspath(__file__))
KP = os.path.join(DAY, "kiem_phieu.py")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    tmp = tempfile.mkdtemp(prefix="thu luu kq ")
    kq = []
    try:
        goc = os.path.join(tmp, "khung")
        ra = os.path.join(goc, "dieu-phoi", "giao-viec", "T1", "ra")
        os.makedirs(ra)
        os.makedirs(os.path.join(goc, "_tam"))
        open(os.path.join(goc, "AGENTS.md"), "w", encoding="utf-8").write("# khung giả\n")
        phieu = os.path.join(goc, "dieu-phoi", "giao-viec", "T1", "PHIEU.md")
        open(phieu, "w", encoding="utf-8").write("# Phiếu T1\n\n## KIỂM\n- co_file: a.md\n")
        open(os.path.join(ra, "a.md"), "w", encoding="utf-8").write("xin chào\n")

        def chay(*them):
            r = subprocess.run([sys.executable, "-B", KP, "dieu-phoi/giao-viec/T1/PHIEU.md", "dieu-phoi/giao-viec/T1/ra"]
                               + list(them), cwd=goc, capture_output=True, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
            return r.returncode, r.stdout.decode("utf-8", "replace")

        ma0, in0 = chay()
        ma1, in1 = chay("--luu", "_tam/kq.txt")
        p = os.path.join(goc, "_tam", "kq.txt")
        luu = open(p, encoding="utf-8").read() if os.path.isfile(p) else ""
        kq.append(("--luu _tam/kq.txt: mã thoát như khi không lưu", ma1 == ma0, f"{ma0} → {ma1}"))
        # (vòng 18) Windows: bản in qua ống là CRLF (Python đổi \n ⇒ \r\n khi in), tệp lưu là LF ⇒ so cả hai sau khi đưa về LF.
        # Ca thứ hai GIẢ bản in CRLF ngay trên Linux để bắt lại lỗi thợ Windows gặp (so thẳng chuỗi ⇒ trượt oan).
        def lf(x):
            return x.replace("\r\n", "\n").replace("\r", "\n").strip()
        kq.append(("--luu: tệp lưu đúng bản in (cả dòng KẾT LUẬN MÁY)", bool(luu) and lf(luu) == lf(in0)
                   and "KẾT LUẬN MÁY" in luu, f"{len(luu)} ký tự"))
        kq.append(("--luu: bản in CRLF như Windows vẫn khớp tệp lưu LF", bool(luu) and lf(luu) == lf(lf(in0).replace("\n", "\r\n")),
                   "so chuỗi sau khi đưa về LF"))
        kq.append(("--luu: màn hình vẫn in đủ + báo chỗ lưu", "KẾT LUẬN MÁY" in in1 and "_tam/kq.txt" in in1, ""))
        ma2, _ = chay("--luu", "_tam/con/kq2.txt")
        kq.append(("--luu thư mục con của _tam/ (tự tạo) ⇒ ghi", ma2 == ma0 and os.path.isfile(os.path.join(goc, "_tam", "con", "kq2.txt")), str(ma2)))
        for dich in ("../ngoai.txt", "_tam/../ngoai.txt", "_tamx/a.txt", "dieu-phoi/giao-viec/T1/ra/kq.txt",
                     "_tam/PHIEU.md", "_tam", os.path.join(tmp, "tuyet-doi.txt")):
            truoc = sorted(os.listdir(tmp)) + sorted(os.listdir(goc)) + sorted(os.listdir(ra))
            ma, ra_in = chay("--luu", dich)
            sau = sorted(os.listdir(tmp)) + sorted(os.listdir(goc)) + sorted(os.listdir(ra))
            kq.append((f"--luu {dich} (ngoài _tam/) ⇒ HỎNG mã 2, không tạo tệp", ma == 2 and "HỎNG" in ra_in and truoc == sau,
                       f"mã {ma}"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    dat = 0
    for ten, ok, ghi in kq:
        dat += ok
        print(f"{'ĐẠT ' if ok else 'TRƯỢT'} · {ten}" + ("" if ok else f" · {ghi}"))
    print(f"\n{dat} đạt · {len(kq) - dat} trượt")
    return 0 if dat == len(kq) else 1


if __name__ == "__main__":
    sys.exit(main())

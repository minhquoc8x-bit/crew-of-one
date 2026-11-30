#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lap_co_san.py — lập danh sách FILE CÓ SẴN của khung (khung 1.2b, BH4 23/11/2026).

Vì sao: lưới quét của bảng điều khiển coi file "sửa trong 21 ngày" là đầu ra chưa nghiệm thu. Giải nén / chép khung
làm MỌI file có ngày sửa mới ⇒ bảng báo hàng chục "đầu ra" giả. Danh sách này ghi đường dẫn + cỡ + sha256 của mọi
file đóng gói kèm khung; `sinh_bang.py` bỏ qua file còn TRÙNG BYTE với danh sách (sửa rồi thì vẫn hiện).

Chạy khi đóng gói khung (người dùng không cần chạy). BH17: gói có `cong-cu/nang-cap/BANG-BAM-GOI.tsv` ⇒ chép từ bảng đó.
Lệnh:
    py -B dieu-phoi/bang-dieu-khien/lap_co_san.py        (macOS/Linux: python3)
Ghi: dieu-phoi/bang-dieu-khien/co-san.tsv  (đường dẫn<TAB>cỡ<TAB>sha256). Bỏ qua: _tam/, .git/, __pycache__/, chính file tsv.
"""
import hashlib
import os
import sys

BO = {"_tam", ".git", "__pycache__", "node_modules"}


def tim_goc():
    c = os.path.dirname(os.path.abspath(__file__))
    while True:
        if os.path.isfile(os.path.join(c, "AGENTS.md")) and os.path.isdir(os.path.join(c, "dieu-phoi")):
            return c
        cha = os.path.dirname(c)
        if cha == c:
            sys.exit("Không dò được gốc khung")
        c = cha


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    goc = tim_goc()
    ra = os.path.join(goc, "dieu-phoi", "bang-dieu-khien", "co-san.tsv")
    dong = []
    # BH17: gói phí kèm bảng băm của chính gói (máy dựng ghi lúc đóng gói) ⇒ lập từ đó, KHÔNG từ cây hiện tại
    # (cây có thể đã lẫn hồ sơ đã điền, luật đã sửa, dữ liệu chép sang khi nâng cấp — chúng không phải "có sẵn").
    bb = os.path.join(goc, "cong-cu", "nang-cap", "BANG-BAM-GOI.tsv")
    if os.path.isfile(bb):
        for ln in open(bb, encoding="utf-8"):
            o = ln.rstrip("\r\n").split("\t")
            if not ln.startswith("#") and len(o) == 3 and o[1].isdigit():
                dong.append("\t".join(o))
        with open(ra, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(dong) + "\n")
        print(f"Đã ghi {os.path.relpath(ra, goc)}: {len(dong)} file (từ bảng băm của gói)")
        return
    for dp, dn, fn in os.walk(goc):
        dn[:] = sorted(d for d in dn if d not in BO)
        for f in sorted(fn):
            p = os.path.join(dp, f)
            if os.path.abspath(p) == os.path.abspath(ra):
                continue
            rel = os.path.relpath(p, goc).replace(os.sep, "/")
            h = hashlib.sha256()
            with open(p, "rb") as fh:
                for khoi in iter(lambda: fh.read(1 << 20), b""):
                    h.update(khoi)
            dong.append(f"{rel}\t{os.path.getsize(p)}\t{h.hexdigest()}")
    with open(ra, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(dong) + "\n")
    print(f"Đã ghi {os.path.relpath(ra, goc)}: {len(dong)} file")


if __name__ == "__main__":
    main()

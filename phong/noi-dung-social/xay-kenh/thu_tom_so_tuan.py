#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_tom_so_tuan.py — bài thử hai chiều cho tom_so_tuan.py (vòng đo social, Duet B vòng 3 · G6).

    py -B phong/noi-dung-social/xay-kenh/thu_tom_so_tuan.py
Làm trong thư mục tạm. Mã thoát: 0 = mọi ca đạt · 1 = có ca trượt.
"""
import os
import re
import subprocess
import sys
import tempfile
import sys as _sys_utf8  # (vòng 8 · BH24 B2) mở Claude Code không qua MO.bat ⇒ cửa sổ cp1252 ⇒ in tiếng Việt chết
for _s in (_sys_utf8.stdout, _sys_utf8.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
MAY = os.path.join(HERE, "tom_so_tuan.py")
KQ = []
DAU = "kenh,ma_bai,ngay_dang,dang,quang_cao,luot_xem,tuong_tac,tin_nhan\n"
MAU = DAU + ("tiktok,tt-01,08/12/2026,hỏi-đáp,không,1.520,140,4\n"
             "tiktok,tt-02,09/12/2026,quy trình,không,610,52,2\n"
             "facebook,fb-01,10/12/2026,ảnh,không,180,9,\n"
             "facebook,fb-02,11/12/2026,video,có,9.000,300,6\n"
             "tiktok,tt-03,12/12/2026,hỏi-đáp,không,\"1,2K\",80,1\n"
             "zalo,za-01,13/12/2026,tin,không,450,,0\n")
# không quảng cáo: xem 1520+610+180+1200+450 = 3.960 · tương tác 140+52+9+80 = 281 (4/5 có số) · tin nhắn 4+2+1+0 = 7 (4/5)


def ca(ten, dat, ghi=""):
    dat = bool(dat)
    KQ.append(dat)
    print(("  ✓ " if dat else "  ✗ ") + ten + ("" if dat else f"  ⇐ {ghi[:500]}"))


def chay(*tham):
    r = subprocess.run([sys.executable, "-B", MAY, *tham], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def viet(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    return p


def main():
    with tempfile.TemporaryDirectory() as d:
        xk = os.path.join(d, "xay-kenh")
        csv = viet(os.path.join(xk, "2026-W50", "so-tuan.csv"), MAU)
        kh = os.path.join(xk, "2026-W50", "KE-HOACH.md")
        print("1. Tóm 5 dòng từ bảng chủ dán")
        rc, out = chay(csv)
        dong = [x for x in out.splitlines() if x.startswith("- ")]
        ca("in đúng 5 dòng, mã 0", rc == 0 and len(dong) == 5, out)
        ca("lượt xem 3.960 = chỉ bài KHÔNG quảng cáo (bỏ fb-02 9.000)", "Lượt xem: 3.960 (5/5 bài có số)" in out, out)
        ca("tương tác 281, ô trống không tính là 0 (4/5 bài có số)", "Tương tác: 281 (4/5 bài có số)" in out, out)
        ca("tin nhắn 7 + bài nhiều nhất tt-01", "Tin nhắn hỏi giá/hỏi mua: 7 (4/5 bài có số) · nhiều nhất tt-01 (4)" in out, out)
        ca("'1,2K' ⇒ 1.200, có ghi là số làm tròn", "làm tròn" in out and "Tốt nhất: tt-01" in out and "kém nhất: fb-01" in out, out)
        ca("dòng 1 nói nguồn chủ dán + căn cứ G + đo đầu tuần 2026-W50", "đầu tuần 2026-W50" in dong[0] and "căn cứ G" in dong[0], out)

        print("2. Ghi vào kế hoạch cùng tuần + kiểm")
        rc, out = chay(csv, "--ghi-vao", kh)
        t = open(kh, encoding="utf-8").read() if os.path.isfile(kh) else ""
        ca("kế hoạch tuần chưa có ⇒ chép khuôn rồi ghi mục 1", rc == 0 and "## 2. Câu hỏi tuần này" in t and "Lượt xem: 3.960" in t, out)
        rc, out = chay(csv, "--ghi-vao", kh)
        t = open(kh, encoding="utf-8").read()
        ca("ghi lại lần hai không nhân đôi mục 1", t.count("Lượt xem: 3.960") == 1 and t.count("<!-- so-tuan:") == 1, t[:800])
        rc, out = chay(csv, "--kiem", kh)
        ca("--kiem: đủ 3 số + băm khớp ⇒ ĐẠT 0", rc == 0 and "ĐẠT" in out, out)
        t = open(kh, encoding="utf-8").read()
        t = t.replace("<!-- so-tuan:", "- Kế hoạch tuần trước: 2/3 bài ĐẠT ngưỡng\n<!-- so-tuan:", 1)
        open(kh, "w", encoding="utf-8").write(t)
        rc, out = chay(csv, "--ghi-vao", kh)
        t = open(kh, encoding="utf-8").read()
        ca("ghi lại giữ dòng chấm kế hoạch tuần trước thợ đã điền", rc == 0 and t.count("- Kế hoạch tuần trước: 2/3 bài ĐẠT") == 1, t[:900])
        viet(kh, t.replace("Tương tác: 281", "Tương tác: 2.810"))
        rc, out = chay(csv, "--kiem", kh)
        ca("sửa tay số tương tác trong kế hoạch ⇒ TRƯỢT 1", rc == 1 and "Tương tác = 281" in out, out)
        viet(kh, re.sub(r"(?m)^- Tin nhắn.*\n", "", t))
        rc, out = chay(csv, "--kiem", kh)
        ca("kế hoạch thiếu dòng tin nhắn ⇒ TRƯỢT 1", rc == 1 and "Tin nhắn hỏi giá/hỏi mua = 7" in out, out)
        viet(kh, t)
        viet(csv, MAU.replace("tt-02,09/12/2026,quy trình,không,610", "tt-02,09/12/2026,quy trình,không,710"))
        rc, out = chay(csv, "--kiem", kh)
        ca("chủ sửa bảng SAU khi tóm ⇒ TRƯỢT (số + băm lệch)", rc == 1 and "dấu băm" in out, out)
        viet(csv, MAU)
        viet(kh, t.replace(re.search(r"<!-- so-tuan:.*-->", t).group(0), ""))
        rc, out = chay(csv, "--kiem", kh)
        ca("5 dòng gõ tay (không có dấu máy) ⇒ TRƯỢT", rc == 1 and "không có dấu nguồn" in out, out)

        print("3. So tuần trước (tự tìm xay-kenh/<tuần trước>/so-tuan.csv)")
        viet(os.path.join(xk, "2026-W49", "so-tuan.csv"), DAU + "tiktok,tt-00,01/12/2026,hỏi-đáp,không,3.000,200,5\n")
        rc, out = chay(csv)
        ca("có tuần trước ⇒ ghi % thay đổi (3.960 so 3.000 = +32%)", "tuần trước 3.000 (+32%)" in out and "tuần trước 5 (+40%)" in out, out)

        print("4. Bảng sai ⇒ từ chối (⛔ ước số)")
        for ten, noi, chu in (("thiếu cột tin_nhan", DAU.replace(",tin_nhan", "") + "tiktok,a,1/12,x,không,1,1\n", "thiếu cột"),
                              ("ô số 'khoảng 300'", DAU + "tiktok,a,1/12,x,không,khoảng 300,1,1\n", "không phải số"),
                              ("quang_cao '?'", DAU + "tiktok,a,1/12,x,?,300,1,1\n", "quang_cao"),
                              ("khuôn trống chưa dán dòng nào", DAU, "không có dòng")):
            p = viet(os.path.join(d, "sai", "so-tuan.csv"), noi)
            rc, out = chay(p, "--tuan", "2026-W50")
            ca(f"{ten} ⇒ BẢNG SAI 1", rc == 1 and chu in out, out)
        rc, out = chay(os.path.join(d, "khong-co.csv"))
        ca("không có tệp ⇒ HỎNG 2", rc == 2, out)

        print("5. Trường hợp mỏng")
        p = viet(os.path.join(xk, "2026-W48", "so-tuan.csv"),
                 DAU + "tiktok,a,1/12,x,không,300,10,\nfacebook,b,2/12,y,không,200,,không có\n")
        rc, out = chay(p)
        ca("< 3 bài ⇒ 'chưa đủ mẫu'", "chưa đủ mẫu" in out, out)
        ca("cả cột tin nhắn trống ⇒ 'không có số' (không ghi 0)", "Tin nhắn hỏi giá/hỏi mua: không có số" in out, out)
        kh2 = os.path.join(xk, "2026-W48", "KE-HOACH.md")
        chay(p, "--ghi-vao", kh2)
        rc, out = chay(p, "--kiem", kh2)
        ca("--kiem chấp nhận dòng 'không có số' khi bảng không có số", rc == 0, out)
        p = viet(os.path.join(d, "excel", "2026-W50", "so-tuan.csv"),
                 MAU.replace(",", ";").replace('"1;2K"', "1,2K"))
        rc, out = chay(p)
        ca("bảng Excel tiếng Việt (ngăn bằng ;) ⇒ đọc được, cùng số", rc == 0 and "Lượt xem: 3.960" in out, out)

    print("6. Máy không tự đọc tài khoản mạng xã hội")
    nguon = open(MAY, encoding="utf-8").read()
    cam = [m for m in ("urllib", "http.client", "requests", "socket", "selenium", "playwright", "webbrowser") if re.search(rf"^\s*(import|from)\s+{re.escape(m)}", nguon, re.M)]
    ca("không nhập thư viện mạng/trình duyệt nào", not cam, str(cam))
    dat = sum(KQ)
    print(f"\nKẾT QUẢ: {dat}/{len(KQ)} ca đạt")
    return 0 if dat == len(KQ) else 1


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""Phép thử máy đối chiếu sự thật (vòng 6, lỗi bịa chi tiết). Chạy: py -B cong-cu/thu_doi_chieu.py
Dựng hồ sơ nhỏ + thư mục ra tạm; kiểm: chưa điền ⇒ TRƯỢT; điền đúng ⇒ ĐẠT; câu BỊA còn trong bài ⇒ TRƯỢT;
dẫn F không dính câu (số khác) ⇒ TRƯỢT; sửa hồ sơ sau khi lập bảng ⇒ TRƯỢT; đọc số chữ đúng."""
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

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAY = os.path.join(GOC, "cong-cu", "doi_chieu.py")
sys.path.insert(0, os.path.join(GOC, "cong-cu"))
import doi_chieu as DC  # noqa: E402

HO_SO = """# HỒ SƠ
- thuong_hieu: Tiệm Thử
- tu_xung: Tiệm
- goi_khach: bạn
- san_pham_dich_vu: sơn gel · gội đầu dưỡng sinh
- khong_lam: không nặn mụn viêm
- kenh_chot_don: nhắn tin Page để đặt lịch
- gio_tra_loi: 9 giờ sáng đến 9 giờ tối
- chuyen_that: tháng 5/2024 một khách bị kích ứng với một loại sơn gel · Tiệm ngừng dùng loại sơn đó
"""
BAI = """Tháng 5/2024, một khách của Tiệm Thử bị kích ứng với một loại sơn gel.
Tiệm ngừng dùng loại sơn đó.
Tiệm làm móng cho hơn 300 khách mỗi tháng.
"""

ok = 0
loi = []


def thu(ten, dk):
    global ok
    if dk:
        ok += 1
    else:
        loi.append(ten)


def chay(*a):
    r = subprocess.run([sys.executable, "-B", MAY] + list(a), capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout


def dien(p, ham):
    s = open(p, encoding="utf-8").read()
    ra = []
    for ln in s.split("\n"):
        m = re.match(r"^\| (C\d+) \| ([^|]*) \| (.*) \| ([^|]*) \| ([^|]*) \|$", ln)
        if m:
            ln = "| %s | %s | %s | %s | %s |" % (m.group(1), m.group(2), m.group(3), m.group(4), ham(m.group(3)))
        ra.append(ln)
    open(p, "w", encoding="utf-8").write("\n".join(ra))


def nguon_dung(cau):
    if "300" in cau:
        return "BỊA"
    if "ngừng" in cau:
        return "F%d" % so_f("ngừng")
    return "F1 F%d" % so_f("kích ứng")


SF = {}


def so_f(chu):
    return SF[chu]


with tempfile.TemporaryDirectory() as t:
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    for i, (f, o, muc) in enumerate(DC.su_that(DC.doc_ho_so(hs)), 1):
        for k in ("ngừng", "kích ứng"):
            if k in muc and k not in SF:
                SF[k] = int(re.sub(r"\D", "", f)) if isinstance(f, str) else i
    ra = os.path.join(t, "X-2-web", "ra")
    os.makedirs(ra)
    open(os.path.join(ra, "bai.md"), "w", encoding="utf-8").write(BAI)
    m, _ = chay("kiem", ra, "--ho-so", hs)
    thu("chưa có bảng ⇒ TRƯỢT", m == 1)
    m, _ = chay("bang", ra, "--ho-so", hs)
    bang = os.path.join(ra, "doi-chieu.txt")
    thu("bang sinh tệp", m == 0 and os.path.isfile(bang))
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("cột nguồn trống ⇒ TRƯỢT", m == 1)
    dien(bang, nguon_dung)
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("câu BỊA còn trong bài ⇒ TRƯỢT", m == 1 and "BỊA" in out)
    open(os.path.join(ra, "bai.md"), "w", encoding="utf-8").write(BAI.rsplit("\n", 2)[0] + "\n")
    chay("bang", ra, "--ho-so", hs)
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("xoá câu bịa, bảng giữ nguồn đã điền ⇒ ĐẠT", m == 0)
    open(os.path.join(ra, "bai.md"), "w", encoding="utf-8").write(BAI.replace("5/2024", "8/2023").rsplit("\n", 2)[0] + "\n")
    chay("bang", ra, "--ho-so", hs)
    dien(bang, nguon_dung)
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("đổi số mà vẫn dẫn F ⇒ TRƯỢT", m == 1)
    open(os.path.join(ra, "bai.md"), "w", encoding="utf-8").write(BAI.rsplit("\n", 2)[0] + "\n")
    chay("bang", ra, "--ho-so", hs)
    dien(bang, nguon_dung)
    open(hs, "a", encoding="utf-8").write("- chuyen_khac: thêm sau\n")
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("hồ sơ đổi sau khi lập bảng ⇒ TRƯỢT", m == 1)

# (vòng 8 · BH24 A4) bịa chuyền qua chặng: chặng 1 có câu bịa (chưa đối chiếu), chặng 2 chép câu đó và dẫn `vào:` ⇒ TRƯỢT
with tempfile.TemporaryDirectory() as t:
    import json
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    for i, (f, o, muc) in enumerate(DC.su_that(DC.doc_ho_so(hs)), 1):
        for k in ("ngừng", "kích ứng"):
            if k in muc and k not in SF:
                SF[k] = int(re.sub(r"\D", "", f)) if isinstance(f, str) else i
    ra1 = os.path.join(t, "Y-1-noi-dung-social", "ra")
    ra2 = os.path.join(t, "Y-2-web", "ra")
    os.makedirs(ra1)
    os.makedirs(ra2)
    bia = "Tiệm làm móng cho hơn 300 khách mỗi tháng.\n"
    open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(bia)
    open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(bia)
    json.dump({"dau_vao": [os.path.join(ra1, "nhan-dien.md")]}, open(os.path.join(ra2, "ban-giao.json"), "w", encoding="utf-8"))
    chay("bang", ra2, "--ho-so", hs)
    dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: nhan-dien.md")
    m, out = chay("kiem", ra2, "--ho-so", hs)
    thu("A4: chặng 1 chưa đối chiếu, chặng 2 dẫn `vào:` câu bịa ⇒ TRƯỢT", m == 1 and "CHƯA qua đối chiếu" in out)
    chay("bang", ra1, "--ho-so", hs)
    dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: "F1")
    m, out = chay("kiem", ra2, "--ho-so", hs)
    thu("A4: chặng 1 dẫn F sai cho câu bịa (máy chặng 1 TRƯỢT) ⇒ chặng 2 vẫn TRƯỢT", m == 1 and "CHƯA qua đối chiếu" in out)
    that = "Tháng 5/2024, một khách của Tiệm Thử bị kích ứng với một loại sơn gel.\n"
    open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(that)
    open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(that)
    chay("bang", ra1, "--ho-so", hs)
    dien(os.path.join(ra1, "doi-chieu.txt"), nguon_dung)
    chay("bang", ra2, "--ho-so", hs)
    dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: nhan-dien.md")
    m1, _ = chay("kiem", ra1, "--ho-so", hs)
    m, out = chay("kiem", ra2, "--ho-so", hs)
    thu("A4: chặng 1 ĐẠT đối chiếu, chặng 2 dẫn `vào:` câu thật ⇒ ĐẠT", m1 == 0 and m == 0)

for c, mong in [("mười lăm phút", {"15"}), ("Tháng năm năm hai nghìn hai mươi tư, một khách", {"2024"}),
                ("chín giờ sáng đến chín giờ tối", {"9", "21"}), ("4:15 mở đầu", set()), ("mất một phút", {"1"})]:
    thu("đọc số: " + c, set(DC.so_trong(c)) == mong)

print("thu_doi_chieu: %d/%d" % (ok, ok + len(loi)))
for x in loi:
    print("  SAI:", x)
sys.exit(1 if loi else 0)

# -*- coding: utf-8 -*-
"""Phép thử máy đối chiếu sự thật (vòng 6, lỗi bịa chi tiết). Chạy: py -B cong-cu/thu_doi_chieu.py
Dựng hồ sơ nhỏ + thư mục ra tạm; kiểm: chưa điền ⇒ TRƯỢT; điền đúng ⇒ ĐẠT; câu BỊA còn trong bài ⇒ TRƯỢT;
dẫn F không dính câu (số khác) ⇒ TRƯỢT; sửa hồ sơ sau khi lập bảng ⇒ TRƯỢT; đọc số chữ đúng."""
import os
import re
import subprocess
import sys
import tempfile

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

for c, mong in [("mười lăm phút", {"15"}), ("Tháng năm năm hai nghìn hai mươi tư, một khách", {"2024"}),
                ("chín giờ sáng đến chín giờ tối", {"9", "21"}), ("4:15 mở đầu", set()), ("mất một phút", {"1"})]:
    thu("đọc số: " + c, set(DC.so_trong(c)) == mong)

print("thu_doi_chieu: %d/%d" % (ok, ok + len(loi)))
for x in loi:
    print("  SAI:", x)
sys.exit(1 if loi else 0)

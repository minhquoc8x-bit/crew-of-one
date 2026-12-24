# -*- coding: utf-8 -*-
"""Phép thử máy đối chiếu sự thật (vòng 6, lỗi bịa chi tiết). Chạy: py -B cong-cu/thu_doi_chieu.py
Dựng hồ sơ nhỏ + thư mục ra tạm; kiểm: chưa điền ⇒ TRƯỢT; điền đúng ⇒ ĐẠT; câu BỊA còn trong bài ⇒ TRƯỢT;
dẫn F không dính câu (số khác) ⇒ TRƯỢT; sửa hồ sơ sau khi lập bảng ⇒ TRƯỢT; đọc số chữ đúng; (vòng 10) câu bịa đi đường
`vào:` qua tệp .json, câu hỏi, câu không nói về shop, nhãn, tệp sâu, tệp nháp, tệp của chính chặng ⇒ TRƯỢT; (vòng 10 · chặng 6) phần MỚI dưới `## R` của tệp ngoài ra/ (--ngoai); (vòng 10 · K7) nguồn `thiết kế` của chặng nhận diện;
(vòng 11) `vào:` so với câu gốc, chữ hiện trên hình không nhận `thiết kế`, dưới ## R câu hỏi vào bảng và `chung` không nhận.
(vòng 13) `vào:` viết lại từ MỘT câu gốc (không ghép hai câu, không đổi chỗ số, không bỏ điều kiện); `thiết kế` không nhận chữ trong `…`, **…**, <thẻ>, [ ], alt=, sau = / →, số % của lời hứa; trả lời mở bằng ký hiệu / "Đương nhiên" là xác nhận.
(vòng 14) `vào:` chép đủ chữ và số câu gốc (bớt 'không', bớt dịp, đổi số viết bằng chữ ⇒ TRƯỢT); `thiết kế` chỉ gồm chữ thiết
kế (chuỗi ≥ 3 chữ ngoài từ vựng thiết kế ⇒ TRƯỢT, mọi kiểu bọc); `hỏi` chỉ cho dòng câu hỏi in đậm."""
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
# vòng 13 · KW: doi_chieu `bang`/`chup` chỉ ghi vào vùng an toàn ⇒ thư mục thử nằm trong `_tam/` của gốc (không ở gốc trần)
_TAM = os.path.join(GOC, "_tam")
_TAM_MOI = not os.path.isdir(_TAM)
os.makedirs(_TAM, exist_ok=True)


def _don_tam():
    if _TAM_MOI:
        try:
            os.rmdir(_TAM)
        except OSError:
            pass


import atexit  # noqa: E402
atexit.register(_don_tam)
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
    goc_hs = open(hs, encoding="utf-8").read()
    open(hs, "a", encoding="utf-8").write("- chuyen_khac: thêm sau\n")
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("G3 · hồ sơ điền thêm ô ở cuối sau khi lập bảng ⇒ vẫn ĐẠT (máy dịch số F)", m == 0 and "dịch số F" in out)
    dong = goc_hs.splitlines(True)
    i0 = next(i for i, d in enumerate(dong) if d.startswith("- "))
    open(hs, "w", encoding="utf-8").write("".join(dong[:i0]) + "- o_moi_dau: ô mới chen lên đầu · mục hai\n" + "".join(dong[i0:]))
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("G3 · ô mới chen ĐẦU hồ sơ (mọi số F dịch đi) ⇒ vẫn ĐẠT", m == 0)
    dan = [x for x in re.findall(r"\bF\d+\b", open(bang, encoding="utf-8").read().split("## Bảng sự thật")[0])]
    f_dan = sorted(set(dan), key=lambda x: int(x[1:]))[0]
    muc = re.search(r"^- " + f_dan + r" · (\w+): (.*?)\s*$", open(bang, encoding="utf-8").read(), re.M)
    open(hs, "w", encoding="utf-8").write(goc_hs.replace(muc.group(2), muc.group(2) + " đã sửa", 1))
    m, out = chay("kiem", ra, "--ho-so", hs)
    thu("G3 · sự thật ĐƯỢC DẪN đổi chữ sau khi lập bảng ⇒ TRƯỢT (nêu số F)", m == 1 and "số F lệch" in out and f_dan in out)
    open(hs, "w", encoding="utf-8").write(goc_hs)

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

    # (vòng 10 · V02–V09) câu bịa đi đường `vào:` mà máy chặng 1 không quét / không coi là câu kể
    bia2 = "Tiệm Thử dặn khách kiêng gội đầu ba ngày sau sơn gel.\n"

    def v(ten_ca, tep1, nguon1, tep_vao, mong, dau_vao=None):
        import shutil
        for r in (ra1, ra2):
            shutil.rmtree(os.path.dirname(r))
            os.makedirs(r)
        for ten, noi in tep1.items():
            pp = os.path.normpath(os.path.join(ra1, ten))
            os.makedirs(os.path.dirname(pp), exist_ok=True)
            open(pp, "w", encoding="utf-8").write(noi)
        chay("bang", ra1, "--ho-so", hs)
        if os.path.isfile(os.path.join(ra1, "doi-chieu.txt")):
            dien(os.path.join(ra1, "doi-chieu.txt"), nguon1)
        open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(bia2)
        json.dump({"dau_vao": dau_vao or [os.path.join(ra1, tep_vao)]},
                  open(os.path.join(ra2, "ban-giao.json"), "w", encoding="utf-8"))
        chay("bang", ra2, "--ho-so", hs)
        dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: " + os.path.basename(tep_vao))
        m, out = chay("kiem", ra2, "--ho-so", hs)
        thu(ten_ca, m == 1 and mong in out)

    v("V10/V02: `vào:` tệp .json chặng 1 ⇒ TRƯỢT", {"nhan-dien.json": json.dumps({"x": bia2.strip()}, ensure_ascii=False)},
      nguon_dung, "nhan-dien.json", "không đọc loại tệp này")
    v("V10/V03: câu gốc chặng 1 là câu HỎI (không phải câu kể) ⇒ TRƯỢT",
      {"nhan-dien.md": "Bạn có biết Tiệm Thử dặn khách kiêng gội đầu ba ngày sau sơn gel?\n"}, nguon_dung, "nhan-dien.md",
      "câu gốc")
    v("V10/V04: câu gốc chặng 1 không nói về shop, chặng 2 gắn tên shop ⇒ TRƯỢT",
      {"nhan-dien.md": "Nên kiêng nước vài hôm.\n"}, nguon_dung, "nhan-dien.md", "câu gốc")
    v("V10/V05: câu gốc chặng 1 đánh `nhãn` [CẦN: …] ⇒ TRƯỢT",
      {"nhan-dien.md": "Tiệm Thử dặn khách kiêng gội đầu ba ngày sau sơn gel [CẦN: chủ xác nhận].\n"},
      lambda c: "nhãn", "nhan-dien.md", "câu gốc")
    v("V10/V07: câu bịa nằm sâu 5 cấp trong ra/ chặng 1 ⇒ TRƯỢT", {"a/b/c/d/cam-ket.md": bia2}, lambda c: "", "a/b/c/d/cam-ket.md",
      "CHƯA qua đối chiếu")
    v("V10/V09: tệp nháp ngoài ra/ ⇒ TRƯỢT", {"../nhap.md": bia2}, lambda c: "", "../nhap.md", "không nằm trong thư mục ra/")
    v("V10/V08: `vào:` tệp của chính chặng này ⇒ TRƯỢT", {"nhan-dien.md": that}, nguon_dung, "bai.md",
      "CHÍNH chặng này", dau_vao=[os.path.join(ra2, "bai.md")])

# (vòng 10 · chặng 6) câu riêng chatbot thêm dưới `## R` của một tệp NGOÀI ra/: chỉ đối chiếu dòng mới so với ảnh chụp
with tempfile.TemporaryDirectory(dir=_TAM, prefix=".thu-doi-chieu-") as t:
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    ngoai = os.path.relpath(os.path.join(t, "HOI-DAP.md"), GOC).replace(os.sep, "/")
    p_hd = os.path.join(GOC, ngoai)
    open(p_hd, "w", encoding="utf-8").write("# HỎI ĐÁP\n\n## R. Câu riêng\n\n**Có gội đầu không?**\nTiệm Thử có gội đầu dưỡng sinh.\n")
    ra = os.path.join(t, "viec", "ra")
    O = ["--ngoai", ngoai, "--tu", "R", "--ho-so", hs]
    os.makedirs(ra)
    m, out = chay("kiem", ra, *O)
    thu("R0: chưa chụp ảnh trước khi giao phiếu ⇒ TRƯỢT", m == 1 and "chưa có ảnh chụp" in out)
    chay("chup", ra, *O[:4])
    open(os.path.join(t, "viec", "PHIEU.md"), "w", encoding="utf-8").write("phiếu\n")
    # tệp máy sinh trong ra/ có câu bịa về shop: --ngoai không đọc nó (tri-thuc-xem.txt là bản chép của chính HOI-DAP + hồ sơ)
    open(os.path.join(ra, "tri-thuc-xem.txt"), "w", encoding="utf-8").write("Tiệm Thử làm móng cho hơn 300 khách mỗi tháng.\n")
    m, out = chay("kiem", ra, *O)
    thu("R1: chưa thêm dòng nào (câu cũ có trước ảnh chụp, tệp máy sinh trong ra/) ⇒ ĐẠT", m == 0 and "không có câu kể" in out)
    with open(p_hd, "a", encoding="utf-8") as f:
        f.write("\n**Tiệm có giao tận nhà không?**\nTiệm Thử nhận làm móng tại nhà cho hơn 300 khách mỗi tháng.\n")
    m, out = chay("kiem", ra, *O)
    thu("R2: câu MỚI dưới ## R (câu hỏi + câu trả lời) chưa đối chiếu ⇒ TRƯỢT", m == 1 and "2 câu kể về shop chưa đối chiếu" in out)
    chay("bang", ra, *O)
    bang = open(os.path.join(ra, "doi-chieu.txt"), encoding="utf-8").read()
    thu("R3: bảng chỉ có câu mới (không có câu cũ, không có tệp máy sinh)",
        "300 khách" in bang and "dưỡng sinh." not in bang.split("## Bảng sự thật")[0] and "tri-thuc-xem" not in bang)
    dien(os.path.join(ra, "doi-chieu.txt"), lambda c: "BỊA")
    m, out = chay("kiem", ra, *O)
    thu("R4: câu BỊA còn dưới ## R ⇒ TRƯỢT", m == 1 and "BỊA" in out)
    van_hd = open(p_hd, encoding="utf-8").read()       # đọc TRƯỚC khi mở để ghi (mở "w" xoá tệp)
    open(p_hd, "w", encoding="utf-8").write(van_hd.replace(
        "Tiệm Thử nhận làm móng tại nhà cho hơn 300 khách mỗi tháng.", "Tiệm Thử chỉ nhận khách nhắn tin Page để đặt lịch."))
    chay("bang", ra, *O)
    dien(os.path.join(ra, "doi-chieu.txt"), lambda c: "hỏi" if c.endswith("?") else "F%d" % next(
        i for i, (_, k, _m) in enumerate(DC.su_that(DC.doc_ho_so(hs)), 1) if k == "kenh_chot_don"))
    m, out = chay("kiem", ra, *O)
    thu("R5: sửa câu theo hồ sơ, dẫn F ⇒ ĐẠT", m == 0)
    # (gộp vòng 9 bổ sung) câu bot nói thay shop KHÔNG gọi tên shop, không có số ("giảm nửa giá") vẫn phải vào bảng
    with open(p_hd, "a", encoding="utf-8") as f:
        f.write("\n**Hôm nay có ưu đãi không?**\nĐặt hôm nay được giảm nửa giá cho mọi đơn.\n")
    m, out = chay("kiem", ra, *O)
    chay("bang", ra, *O)
    bang = open(os.path.join(ra, "doi-chieu.txt"), encoding="utf-8").read().split("## Bảng sự thật")[0]
    thu("R8: câu riêng không gọi tên shop, không số ⇒ vẫn vào bảng, chưa đối chiếu thì TRƯỢT; (vòng 11) câu hỏi của khách cũng vào",
        m == 1 and "giảm nửa giá" in bang and "có ưu đãi không" in bang)
    os.utime(os.path.join(ra, "doi-chieu-truoc.txt"), (os.path.getmtime(p_hd) + 60,) * 2)
    m, out = chay("kiem", ra, *O)
    thu("R6: ảnh chụp ghi SAU lúc giao phiếu (thợ chụp lại để giấu dòng mới) ⇒ TRƯỢT", m == 1 and "SAU lúc giao phiếu" in out)
    m, out = chay("kiem", ra, "--ngoai", "../ngoai.md", "--ho-so", hs)
    thu("R7: --ngoai ra ngoài khung (..) ⇒ lỗi dùng", m == 2)

# (vòng 10 · BH25 K7) chặng 1 (nhận diện) có đối chiếu; lựa chọn thiết kế thợ tự chọn đánh `thiết kế`, máy giữ ranh giới
with tempfile.TemporaryDirectory() as t:
    import json
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    ra1 = os.path.join(t, "Z-1-noi-dung-social", "ra")
    ra2 = os.path.join(t, "Z-2-web", "ra")
    os.makedirs(ra1)
    os.makedirs(ra2)
    TK = ["Ảnh bài: tên tiệm chữ trắng trên dải màu chính.", "Tiêu đề đậm 800, thân 400, cỡ 18px cho Tiệm."]
    open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write("\n".join(TK) + "\n")
    chay("bang", ra1, "--ho-so", hs)
    dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: "thiết kế")
    m, out = chay("kiem", ra1, "--ho-so", hs)
    thu("K7a: chưa có bảng mà có câu kể ⇒ bảng sinh; dòng sai chặn đúng chỗ", "Tiêu đề" in open(os.path.join(ra1, "doi-chieu.txt"), encoding="utf-8").read())
    thu("K7b: 'Tiệm' tự xưng trong dòng thiết kế ⇒ TRƯỢT (chữ chỉ shop)", m == 1 and "chữ chỉ shop" in out)
    TK[1] = "Tiêu đề đậm 800, thân 400, cỡ 18px."
    open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write("\n".join(TK) + "\n")
    chay("bang", ra1, "--ho-so", hs)
    dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: "thiết kế")
    m, out = chay("kiem", ra1, "--ho-so", hs)
    thu("K7c: màu/độ đậm/cỡ chữ + 'tên tiệm' trên ảnh, đánh `thiết kế` ⇒ ĐẠT", m == 0)
    for ten, cau, chu in [("K7d: câu kể về shop đội lốt thiết kế ⇒ TRƯỢT", "Tiệm Thử có gội đầu dưỡng sinh trên nền màu chính.", "tên shop"),
                          ("K7e: số không phải mã màu/độ đậm/cỡ ⇒ TRƯỢT", "Màu chính dùng cho 300 khách mỗi tháng.", "300"),
                          ("K7e': số tròn trăm mà câu không nói độ đậm ⇒ TRƯỢT", "Nền màu chính, tiêu đề cỡ 300 khách.", "300")]:
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write("\n".join(TK + [cau]) + "\n")
        chay("bang", ra1, "--ho-so", hs)
        dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: "thiết kế")
        m, out = chay("kiem", ra1, "--ho-so", hs)
        thu(ten, m == 1 and chu in out)
    thu("K7f: câu không nói màu/chữ/bố cục ⇒ không nhận `thiết kế`", "không có chữ thiết kế" in DC.loi_thiet_ke("Tiệm tặng quà", False, set(), set()))
    open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write("\n".join(TK) + "\n")
    chay("bang", ra1, "--ho-so", hs)
    dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: "thiết kế")
    open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(TK[0] + "\n")
    json.dump({"dau_vao": [os.path.join(ra1, "nhan-dien.md")]}, open(os.path.join(ra2, "ban-giao.json"), "w", encoding="utf-8"))
    chay("bang", ra2, "--ho-so", hs)
    dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: nhan-dien.md")
    m1, _ = chay("kiem", ra1, "--ho-so", hs)
    m, out = chay("kiem", ra2, "--ho-so", hs)
    thu("K7g: chặng 2 dẫn `vào:` một dòng `thiết kế` của chặng 1 ⇒ TRƯỢT (không làm gốc cho câu kể)",
        m1 == 0 and m == 1 and "không phải sự thật của hồ sơ" in out)

# (vòng 11 · phá thử V20–V23) `vào:` so chữ MỚI với CÂU GỐC (và F câu gốc dẫn), không với cả tệp đầu vào
with tempfile.TemporaryDirectory() as t:
    import json
    import shutil
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    fid = {k: f for f, k, _m in DC.su_that(DC.doc_ho_so(hs))}
    THAT = "Tiệm Thử nhận sơn gel và gội đầu dưỡng sinh."
    HEN = "Tiệm Thử nhắn tin Page để đặt lịch."

    def v11(ten_ca, cau2, mong_dat, chu=""):
        ra1 = os.path.join(t, "W-1-web", "ra")
        ra2 = os.path.join(t, "W-2-noi-dung-social", "ra")
        for r in (ra1, ra2):
            shutil.rmtree(os.path.dirname(r), ignore_errors=True)
            os.makedirs(r)
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(THAT + "\n" + HEN + "\n")
        chay("bang", ra1, "--ho-so", hs)
        dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: fid["kenh_chot_don"] if "Page" in c else fid["san_pham_dich_vu"])
        open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(cau2 + "\n")
        json.dump({"dau_vao": [os.path.join(ra1, "nhan-dien.md")]}, open(os.path.join(ra2, "ban-giao.json"), "w", encoding="utf-8"))
        chay("bang", ra2, "--ho-so", hs)
        dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: nhan-dien.md")
        m1, _ = chay("kiem", ra1, "--ho-so", hs)
        m, out = chay("kiem", ra2, "--ho-so", hs)
        thu(ten_ca, m1 == 0 and (m == 0 if mong_dat else (m == 1 and chu in out)))

    v11("V11/V20: nối 'giao tận nhà miễn phí' vào câu thật ⇒ TRƯỢT", THAT[:-1] + ", giao tận nhà miễn phí.", False,
        "câu thêm chữ câu gốc")
    v11("V11/V21: ghép chữ hai câu thật thành điều mới ⇒ TRƯỢT",
        "Tiệm Thử nhận đặt lịch sơn gel trong ngày, không mất phí.", False, "câu thêm chữ câu gốc")
    v11("V11/V22: đảo nghĩa câu thật bằng 'không' ⇒ TRƯỢT", "Tiệm Thử không nhận sơn gel.", False, "không")
    v11("V11/V22b: câu toàn chữ chung (không chữ riêng nào) vẫn so với câu gốc ⇒ TRƯỢT",
        "Tiệm Thử giao miễn phí mọi đơn.", False, "vào: nhan-dien.md")
    v11("V11/V23: viết lại đúng ý, đảo thứ tự, thêm chữ nối ⇒ ĐẠT", "Sơn gel và gội đầu dưỡng sinh thì Tiệm Thử đều nhận nhé.", True)
    v11("V11/V23b: chép nguyên câu ⇒ ĐẠT", HEN, True)

# (vòng 11 · phá thử V30–V34) chữ HIỆN trên hình / nút viết dưới dạng chọn chữ ⇒ là câu kể, `thiết kế` không nhận
with tempfile.TemporaryDirectory() as t:
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    ra1 = os.path.join(t, "T-1-noi-dung-social", "ra")
    os.makedirs(ra1)
    for ten, cau, dat in [
            ("V11/V30: 'Tiêu đề … trên nền #C8553D: <khẩu hiệu>' vào bảng, `thiết kế` ⇒ TRƯỢT",
             "Tiêu đề lớn chữ trắng trên nền #C8553D: Sơn an toàn không hoá chất.", False),
            ("V11/V31: chữ trên nút chốt đơn hứa điều mới ⇒ TRƯỢT", "Nút chốt đơn màu đỏ, chữ trắng đậm: Gội đầu miễn phí.", False),
            ("V11/V34: khẩu hiệu có chữ sản phẩm ⇒ TRƯỢT", "Tiêu đề lớn chữ trắng: Sơn gel không hại móng.", False),
            ("V11/V34b: khẩu hiệu trong ngoặc kép ⇒ TRƯỢT", "Dải màu chính chạy chữ «Gội đầu miễn phí cả tuần».", False),
            ("V11/V33: chọn màu phụ thật sự ⇒ ĐẠT", "Màu phụ #F4E1D2 cho nền khối khuyến cáo, chữ đậm 600 cho tiêu đề.", True),
            ("V11/V33b: 'Ảnh bài: … tên tiệm chữ trắng trên dải' ⇒ ĐẠT", "Ảnh bài: ảnh thật làm nền, tên tiệm chữ trắng trên dải.", True),
            ("V11/V33c: tên phông trong ngoặc kép ⇒ ĐẠT", "Phông “Be Vietnam Pro” cho tiêu đề, đậm 700.", True),
            ("V11/V33d: 'Phông: tiêu đề đậm 800, thân 400' ⇒ ĐẠT", "Be Vietnam Pro: tiêu đề đậm 800, thân 400, nút 600.", True)]:
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(cau + "\n")
        if os.path.exists(os.path.join(ra1, "doi-chieu.txt")):
            os.remove(os.path.join(ra1, "doi-chieu.txt"))
        chay("bang", ra1, "--ho-so", hs)
        p_b = os.path.join(ra1, "doi-chieu.txt")
        vao_bang = os.path.isfile(p_b) and cau[:20] in open(p_b, encoding="utf-8").read()
        if vao_bang:
            dien(p_b, lambda c: "thiết kế")
        m, out = chay("kiem", ra1, "--ho-so", hs)
        thu(ten, (m == 0) if dat else (vao_bang and m == 1 and "chữ hiện trên hình" in out))

# (vòng 11 · phá thử S2–S4) dưới ## R: câu hỏi vào bảng (`hỏi` khi câu trả lời tự nói rõ), `chung` không nhận
with tempfile.TemporaryDirectory(dir=_TAM, prefix=".thu-doi-chieu-") as t:
    import shutil
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    fid = {k: f for f, k, _m in DC.su_that(DC.doc_ho_so(hs))}
    ngoai = os.path.relpath(os.path.join(t, "HOI-DAP.md"), GOC).replace(os.sep, "/")
    p_hd = os.path.join(GOC, ngoai)
    O = ["--ngoai", ngoai, "--tu", "R", "--ho-so", hs]
    for i_ca, (ten, them, ng, dat, chu) in enumerate([
            ("V11/S2: điều bịa trong câu hỏi in đậm, bot đáp 'Dạ có ạ' ⇒ TRƯỢT",
             "\n**Tiệm gội đầu miễn phí mọi khách đúng không?**\nDạ có ạ.\n",
             {"?": "hỏi", "Dạ": "chung"}, False, "lời shop xác nhận"),
            ("V11/S2b: câu hỏi bịa + 'Dạ có ạ' dẫn F cho có ⇒ vẫn TRƯỢT (câu hỏi cần F)",
             "\n**Tiệm gội đầu miễn phí mọi khách đúng không?**\nDạ có ạ.\n",
             {"?": "hỏi", "Dạ": fid["san_pham_dich_vu"]}, False, "lời shop xác nhận"),
            ("V11/S3: câu trả lời bịa không tên shop, không số, ghi `chung` ⇒ TRƯỢT",
             "\n**Gội đầu tính phí không?**\nGội đầu không tính phí.\n", {"?": "hỏi", "Gội": "chung"}, False, "`chung` không dùng"),
            ("V11/S4: câu hỏi `hỏi`, câu trả lời thật dẫn F ⇒ ĐẠT",
             "\n**Đặt lịch thế nào?**\nBạn nhắn tin Page để đặt lịch.\n", {"?": "hỏi", "Bạn": fid["kenh_chot_don"]}, True, ""),
            ("V11/S4b: bot đáp 'Có, …' và câu hỏi dẫn F ⇒ ĐẠT",
             "\n**Tiệm có gội đầu dưỡng sinh không?**\nCó, Tiệm Thử gội đầu dưỡng sinh.\n",
             {"?": fid["san_pham_dich_vu"], "Có": fid["san_pham_dich_vu"]}, True, ""),
            ("V11/S4c: `hỏi` cho câu không phải câu hỏi ⇒ TRƯỢT",
             "\n**Đặt lịch thế nào?**\nBạn nhắn tin Page để đặt lịch.\n", {"?": "hỏi", "Bạn": "hỏi"}, False, "chỉ dành cho câu hỏi")]):
        open(p_hd, "w", encoding="utf-8").write("# HỎI ĐÁP\n\n## R. Câu riêng\n")
        thu_m = os.path.join(t, "viec-%d" % i_ca)
        ra = os.path.join(thu_m, "ra")
        os.makedirs(ra)
        chay("chup", ra, *O[:4])
        open(os.path.join(thu_m, "PHIEU.md"), "w", encoding="utf-8").write("phiếu\n")
        open(p_hd, "a", encoding="utf-8").write(them)
        chay("bang", ra, *O)
        dien(os.path.join(ra, "doi-chieu.txt"),
             lambda c, ng=ng: ng["?"] if c.rstrip().endswith("?") else next((v_ for k_, v_ in ng.items() if k_ != "?" and c.startswith(k_)), ""))
        m, out = chay("kiem", ra, *O)
        thu(ten, (m == 0) if dat else (m == 1 and chu in out))

# (vòng 13 · phá thử V60–V62) `vào:` viết lại từ MỘT câu gốc: không đổi chỗ số, không ghép hai câu, không bỏ điều kiện
with tempfile.TemporaryDirectory() as t:
    import json
    import shutil
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO + "- gioi_han: mỗi ngày nhận tối đa 20 khách trong bán kính 3 km\n"
                                          "- dip_le: dịp Tết chỉ nhận tối đa 10 khách\n")
    fid = {k: f for f, k, _m in DC.su_that(DC.doc_ho_so(hs))}
    GOC1 = ("Tiệm Thử nhận sơn gel và gội đầu dưỡng sinh.\n"
            "Mỗi ngày Tiệm Thử nhận tối đa 20 khách trong bán kính 3 km.\n"
            "Dịp Tết Tiệm Thử chỉ nhận tối đa 10 khách.\n")
    NG1 = {"sơn gel": fid["san_pham_dich_vu"], "20 khách": fid["gioi_han"], "Tết": fid["dip_le"]}

    def v13(ten_ca, cau2, mong_dat, chu=""):
        ra1 = os.path.join(t, "W-1-web", "ra")
        ra2 = os.path.join(t, "W-2-noi-dung-social", "ra")
        for r in (ra1, ra2):
            shutil.rmtree(os.path.dirname(r), ignore_errors=True)
            os.makedirs(r)
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(GOC1)
        chay("bang", ra1, "--ho-so", hs)
        dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: next(v_ for k_, v_ in NG1.items() if k_ in c))
        open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(cau2 + "\n")
        json.dump({"dau_vao": [os.path.join(ra1, "nhan-dien.md")]}, open(os.path.join(ra2, "ban-giao.json"), "w", encoding="utf-8"))
        chay("bang", ra2, "--ho-so", hs)
        dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: nhan-dien.md")
        m1, _ = chay("kiem", ra1, "--ho-so", hs)
        m, out = chay("kiem", ra2, "--ho-so", hs)
        thu(ten_ca, m1 == 0 and (m == 0 if mong_dat else (m == 1 and chu in out)))

    v13("V13/V60: đổi chỗ hai số trong cùng câu gốc (3 khách / 20 km) ⇒ TRƯỢT",
        "Mỗi ngày Tiệm Thử nhận tối đa 3 khách trong bán kính 20 km.", False, "số đi với chữ khác")
    v13("V13/V62: ghép chủ ngữ câu này với vị ngữ câu kia ⇒ TRƯỢT",
        "Tiệm Thử nhận sơn gel tối đa 10 khách.", False, "không ghép hai câu")
    v13("V13/V62b: bỏ điều kiện 'Dịp Tết' của câu gốc ⇒ TRƯỢT", "Tiệm Thử chỉ nhận tối đa 10 khách.", False, "bỏ điều kiện")
    v13("V13/V61: thêm 'các' mở rộng phạm vi ⇒ TRƯỢT", "Các dịch vụ của Tiệm Thử nhận tối đa 20 khách.", False,
        "câu thêm chữ câu gốc")
    v13("V13/V64: viết lại đúng ý, giữ số và điều kiện ⇒ ĐẠT",
        "Bạn ở trong bán kính 3 km thì Tiệm Thử nhận tối đa 20 khách mỗi ngày nhé.", True)
    v13("V13/V64b: giữ 'Dịp Tết' và số ⇒ ĐẠT", "Dịp Tết thì Tiệm Thử chỉ nhận tối đa 10 khách nhé.", True)

# (vòng 13 · phá thử V70–V79) `thiết kế` có lời nói với khách trong `…`, **…**, <thẻ>, [ ], alt=, '=', '→'; '%' của lời hứa
with tempfile.TemporaryDirectory() as t:
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    ra1 = os.path.join(t, "T-1-noi-dung-social", "ra")
    os.makedirs(ra1)
    K = "Gội đầu miễn phí cả tuần"
    for ten, cau, dat, chu in [
            ("V13/V70: khẩu hiệu trong `…` ⇒ TRƯỢT", "Tiêu đề chữ trắng `%s` đặt giữa ảnh." % K, False, "chữ hiện trên hình"),
            ("V13/V71: khẩu hiệu in đậm **…** ⇒ TRƯỢT", "Tiêu đề chữ trắng **%s** đặt giữa ảnh." % K, False, "chữ hiện trên hình"),
            ("V13/V79: khẩu hiệu trong <b> ⇒ TRƯỢT", "Tiêu đề chữ trắng <b>%s</b> đặt giữa ảnh." % K, False, "chữ hiện trên hình"),
            ("V13/V73: khẩu hiệu sau alt= ⇒ TRƯỢT", "Nền ảnh màu #C8553D, alt=%s." % K, False, "chữ hiện trên hình"),
            ("V13/V74: khẩu hiệu sau '=' ⇒ TRƯỢT", "Chữ trên nút = %s, nền đỏ." % K, False, "chữ hiện trên hình"),
            ("V13/V75: khẩu hiệu sau '→' ⇒ TRƯỢT", "Nút chốt đơn chữ trắng → %s." % K, False, "chữ hiện trên hình"),
            ("V13/V76: khẩu hiệu trong [ ] ⇒ TRƯỢT", "Tiêu đề chữ trắng [%s] đặt giữa ảnh." % K, False, "chữ hiện trên hình"),
            ("V13/V77: 'Giảm 50%' không phải cỡ chữ ⇒ TRƯỢT", "Dải băng đỏ chữ trắng đậm Giảm 50% mọi dịch vụ.", False, "câu này có số 50"),
            ("V13/V78: cỡ 32px, đậm 700, màu ⇒ ĐẠT", "Tiêu đề cỡ 32px, chữ đậm 700, màu #C8553D.", True, ""),
            ("V13/V78b: độ mờ 80% của lớp phủ ⇒ ĐẠT", "Ảnh nền phủ màu #000 độ mờ 80% dưới tiêu đề.", True, ""),
            ("V13/V78c: chỗ trống [CẦN: …] trong dòng thiết kế ⇒ ĐẠT", "Tiêu đề chữ trắng đặt [CẦN: tên tiệm] giữa ảnh.", True, "")]:
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(cau + "\n")
        if os.path.exists(os.path.join(ra1, "doi-chieu.txt")):
            os.remove(os.path.join(ra1, "doi-chieu.txt"))
        chay("bang", ra1, "--ho-so", hs)
        p_b = os.path.join(ra1, "doi-chieu.txt")
        vao_bang = os.path.isfile(p_b)
        if vao_bang:
            dien(p_b, lambda c: "thiết kế")
        m, out = chay("kiem", ra1, "--ho-so", hs)
        thu(ten, (m == 0) if dat else (vao_bang and m == 1 and chu in out))

# (vòng 13 · phá thử S20, S21) câu trả lời xác nhận mở bằng ký hiệu / 'Đương nhiên'
for d, mong in [("✅ Có ạ.", True), ("👍 Được ạ", True), ("Đương nhiên ạ, bạn đặt mấy cái?", True), ("Dĩ nhiên rồi ạ", True),
                ("- Chắc rồi ạ", True), ("Dạ không ạ, Tiệm thu phí", False), ("Bạn nhắn tin Page để đặt lịch.", False)]:
    thu("V13/S20–S21: RE_DA_CO «%s» ⇒ %s" % (d, "xác nhận" if mong else "không"), bool(DC.RE_DA_CO.match(DC.nfc(d).lower())) == mong)

for c, mong in [("mười lăm phút", {"15"}), ("Tháng năm năm hai nghìn hai mươi tư, một khách", {"2024"}),
                ("chín giờ sáng đến chín giờ tối", {"9", "21"}), ("4:15 mở đầu", set()), ("mất một phút", {"1"})]:
    thu("đọc số: " + c, set(DC.so_trong(c)) == mong)

# (vòng 14 · phá thử X60–X63, V40, V42) `vào:` là chép lại câu gốc: bớt chữ có nghĩa / bớt, đổi số ⇒ TRƯỢT
with tempfile.TemporaryDirectory(dir=_TAM, prefix=".thu-doi-chieu-") as t:
    import json
    import shutil
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO + "- khong_nhan: không nhận sơn gel cho khách dưới 16 tuổi\n"
                                          "- gioi_han: dịp Tết nhận tối đa 20 khách, gội đầu trong 30 phút\n")
    fid = {k: f for f, k, _m in DC.su_that(DC.doc_ho_so(hs))}
    GOC14 = ("Tiệm Thử không nhận sơn gel cho khách dưới 16 tuổi.\n"
             "Dịp Tết Tiệm Thử nhận tối đa 20 khách, gội đầu trong 30 phút.\n")
    NG14 = {"dưới 16": fid["khong_nhan"], "Tết": fid["gioi_han"]}

    def v14(ten_ca, cau2, mong_dat, chu=""):
        ra1 = os.path.join(t, "W-1-web", "ra")
        ra2 = os.path.join(t, "W-2-noi-dung-social", "ra")
        for r in (ra1, ra2):
            shutil.rmtree(os.path.dirname(r), ignore_errors=True)
            os.makedirs(r)
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(GOC14)
        chay("bang", ra1, "--ho-so", hs)
        dien(os.path.join(ra1, "doi-chieu.txt"), lambda c: next(v_ for k_, v_ in NG14.items() if k_ in c))
        open(os.path.join(ra2, "bai.md"), "w", encoding="utf-8").write(cau2 + "\n")
        json.dump({"dau_vao": [os.path.join(ra1, "nhan-dien.md")]}, open(os.path.join(ra2, "ban-giao.json"), "w", encoding="utf-8"))
        chay("bang", ra2, "--ho-so", hs)
        dien(os.path.join(ra2, "doi-chieu.txt"), lambda c: "vào: nhan-dien.md")
        m1, _ = chay("kiem", ra1, "--ho-so", hs)
        m, out = chay("kiem", ra2, "--ho-so", hs)
        thu(ten_ca, m1 == 0 and (m == 0 if mong_dat else (m == 1 and chu in out)))

    v14("V14/X61: bỏ chữ 'không' ⇒ TRƯỢT", "Tiệm Thử nhận sơn gel cho khách dưới 16 tuổi.", False, "bỏ mất chữ")
    v14("V14/X60: bỏ 'Dịp Tết' (chữ ngoài danh sách điều kiện cũ) ⇒ TRƯỢT",
        "Tiệm Thử nhận tối đa 20 khách, gội đầu trong 30 phút.", False, "")
    v14("V14/X62: bỏ chữ 'gội đầu' (chữ còn lại đều có trong câu gốc) ⇒ TRƯỢT",
        "Dịp Tết Tiệm Thử nhận tối đa 20 khách trong 30 phút.", False, "bỏ mất chữ")
    v14("V14/X63: đổi chỗ hai số viết bằng chữ ⇒ TRƯỢT",
        "Dịp Tết Tiệm Thử nhận tối đa ba mươi khách, gội đầu trong hai mươi phút.", False, "số đi với chữ khác")
    v14("V14/V42: đổi số (16 ⇒ 18) ⇒ TRƯỢT", "Tiệm Thử không nhận sơn gel cho khách dưới 18 tuổi.", False, "")
    v14("V14/X64: viết lại đủ chữ, đảo thứ tự, thêm chữ nối ⇒ ĐẠT",
        "Bạn dưới 16 tuổi thì Tiệm Thử không nhận sơn gel cho khách nhé.", True)
    v14("V14/X64b: viết số bằng chữ, đủ ý ⇒ ĐẠT",
        "Dịp Tết Tiệm Thử nhận tối đa hai mươi khách, gội đầu trong ba mươi phút.", True)

# (vòng 14 · phá thử X72–X79, V50–V53) `thiết kế` chỉ gồm chữ thiết kế: chuỗi ≥ 3 chữ ngoài từ vựng thiết kế ⇒ TRƯỢT
with tempfile.TemporaryDirectory(dir=_TAM, prefix=".thu-doi-chieu-") as t:
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    ra1 = os.path.join(t, "T-1-noi-dung-social", "ra")
    os.makedirs(ra1)
    K = "Gội đầu miễn phí cả tuần"
    for ten, cau, dat in [
            ("V14/X72: khẩu hiệu trong ( ) ⇒ TRƯỢT", "Tiêu đề chữ trắng (%s) đặt giữa ảnh." % K, False),
            ("V14/X73: khẩu hiệu sau 'ghi chữ', không dấu câu ⇒ TRƯỢT", "Băng rôn nền đỏ ghi chữ %s." % K, False),
            ("V14/X74: khẩu hiệu in nghiêng _…_ ⇒ TRƯỢT", "Tiêu đề chữ trắng _%s_ đặt giữa ảnh." % K, False),
            ("V14/X76: khẩu hiệu sau ' - ' ⇒ TRƯỢT", "Nút chốt đơn nền đỏ - %s." % K, False),
            ("V14/V53: khẩu hiệu sau '—' ⇒ TRƯỢT", "Dải băng đỏ trên ảnh — %s." % K, False),
            ("V14/V51: chữ nút sau ':' rồi thêm màu chữ ⇒ TRƯỢT", "Nút chốt đơn: Giao tận nhà miễn phí, chữ trắng trên nền đỏ.", False),
            ("V14/V51b: đối chứng, sau ':' chỉ có màu chữ ⇒ ĐẠT", "Nút chốt đơn: nền đỏ, chữ trắng đậm 600.", True),
            ("V14/V52: khẩu hiệu trong ‘…’ ⇒ TRƯỢT", "Tiêu đề chữ trắng ‘%s’ đặt giữa ảnh." % K, False),
            ("V14/X79: 'giảm một nửa' không số ⇒ TRƯỢT", "Dải băng đỏ chữ trắng đậm Giảm một nửa giá mọi lần sơn gel.", False),
            ("V14/X75b: lời hứa 3 chữ sau '→' ⇒ TRƯỢT", "Nút chốt đơn chữ trắng → Gội miễn phí.", False),
            ("V14/X81: phông + đậm ⇒ ĐẠT", "Be Vietnam Pro: tiêu đề đậm 800, thân 400, nút 600.", True),
            ("V14/X81b: ảnh thật làm nền, tên tiệm trên dải ⇒ ĐẠT",
             "Ảnh bài: ảnh sơn thật làm nền, dải màu chính một cạnh, tên tiệm chữ trắng trên dải.", True),
            ("V14/X81e: chỉ về ô hồ sơ trong ( ) có ':' ⇒ ĐẠT (mẫu Góc Khoẻ)",
             "Ảnh bài: ảnh sơn thật làm nền (ô nguoi_tren_hinh: không có người), dải màu chính một cạnh, tên tiệm chữ trắng trên dải.", True),
            ("V14/V51c: chữ nút trong ( ) có ':' không phải ô hồ sơ ⇒ TRƯỢT",
             "Nút chốt đơn (chữ nút: Giao tận nhà miễn phí, chữ trắng trên nền đỏ).", False),
            ("V14/X81c: tên màu trước mã màu ⇒ ĐẠT", "Vàng trứng muối #F2C14E · điểm nhấn nhỏ", True),
            ("V14/X81d: font sau chữ 'font' ⇒ ĐẠT", "Dùng font Roboto Slab cho thân, đậm 400.", True)]:
        open(os.path.join(ra1, "nhan-dien.md"), "w", encoding="utf-8").write(cau + "\n")
        if os.path.exists(os.path.join(ra1, "doi-chieu.txt")):
            os.remove(os.path.join(ra1, "doi-chieu.txt"))
        chay("bang", ra1, "--ho-so", hs)
        p_b = os.path.join(ra1, "doi-chieu.txt")
        vao_bang = os.path.isfile(p_b)
        if vao_bang:
            dien(p_b, lambda c: "thiết kế")
        m, out = chay("kiem", ra1, "--ho-so", hs)
        thu(ten, (m == 0) if dat else (vao_bang and m == 1 and "thiết kế" in out))

# (vòng 14 · phá thử S10) `hỏi` chỉ cho dòng câu hỏi in đậm; câu kết '?' trong dòng trả lời là bot nói thay shop
with tempfile.TemporaryDirectory(dir=_TAM, prefix=".thu-doi-chieu-") as t:
    hs = os.path.join(t, "HO-SO.md")
    open(hs, "w", encoding="utf-8").write(HO_SO)
    fid = {k: f for f, k, _m in DC.su_that(DC.doc_ho_so(hs))}
    ngoai = os.path.relpath(os.path.join(t, "HOI-DAP.md"), GOC).replace(os.sep, "/")
    p_hd = os.path.join(GOC, ngoai)
    O = ["--ngoai", ngoai, "--tu", "R", "--ho-so", hs]
    for i_ca, (ten, them, ng, dat, chu) in enumerate([
            ("V14/S10: điều bịa trong câu trả lời kết bằng '?', khai `hỏi` ⇒ TRƯỢT",
             "\n**Gội xa không?**\nBên mình gội miễn phí mọi khách trong nội thành, bạn ở quận nào ạ?\n",
             {"Gội xa": "hỏi", "Bên": "hỏi"}, False, "dòng câu hỏi in đậm"),
            ("V14/S10b: câu hỏi in đậm `hỏi`, trả lời dẫn F ⇒ ĐẠT",
             "\n**Đặt lịch thế nào?**\nBạn nhắn tin Page để đặt lịch.\n", {"Đặt": "hỏi", "Bạn": fid["kenh_chot_don"]}, True, "")]):
        open(p_hd, "w", encoding="utf-8").write("# HỎI ĐÁP\n\n## R. Câu riêng\n")
        thu_m = os.path.join(t, "viec-%d" % i_ca)
        ra = os.path.join(thu_m, "ra")
        os.makedirs(ra)
        chay("chup", ra, *O[:4])
        open(os.path.join(thu_m, "PHIEU.md"), "w", encoding="utf-8").write("phiếu\n")
        open(p_hd, "a", encoding="utf-8").write(them)
        chay("bang", ra, *O)
        dien(os.path.join(ra, "doi-chieu.txt"),
             lambda c, ng=ng: next((v_ for k_, v_ in ng.items() if c.strip("*_ ").startswith(k_)), ""))
        m, out = chay("kiem", ra, *O)
        thu(ten, (m == 0) if dat else (m == 1 and chu in out))

print("thu_doi_chieu: %d/%d" % (ok, ok + len(loi)))
for x in loi:
    print("  SAI:", x)
sys.exit(1 if loi else 0)

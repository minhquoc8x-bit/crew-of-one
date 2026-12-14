#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_khuyen_cao.py — phép thử hai chiều cho `soi_khuyen_cao.py` (Duet B vòng 3 · 13/12/2026).

Bài thử của ngành (`nganh/ca-thu/`) chạy qua `thu_nganh.py`. Máy này thử phần còn lại: trang web (.html),
tệp bài tuần, hồ sơ cũ thiếu ô, hồ sơ không có câu bắt buộc, dòng in sẵn `--dong`. Mỗi ca chạy ĐÚNG lệnh mà
KIEM-CHUNG gọi (subprocess, đọc mã thoát) trên thư mục tạm — không ghi gì vào khung.

Chạy (từ gốc khung):  py -B phong/noi-dung-social/cong-cu/thu_khuyen_cao.py
Mã thoát: 0 = mọi ca ra đúng · 1 = có ca sai. Chỉ thư viện chuẩn.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
MAY = os.path.join(HERE, "soi_khuyen_cao.py")
HS_TPCN = os.path.join(GOC, "vi-du-ho-so", "ho-so-goc-khoe-nha-lam.md")
HS_MEBE = os.path.join(GOC, "vi-du-ho-so", "ho-so-nha-bong-me-be.md")
HS_BANH = os.path.join(GOC, "vi-du-ho-so", "ho-so-tiem-banh.md")

KC = ("Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh. "
      "Thực phẩm bảo vệ sức khỏe.")
THE = '<p class="khuyen-cao"><strong>Khuyến cáo:</strong> %s</p>' % KC


def trang(than):
    return ("<!doctype html><html lang=\"vi\"><head><meta charset=\"utf-8\"><title>Góc Khoẻ Nhà Lam</title></head>"
            "<body><h1>Góc Khoẻ Nhà Lam</h1>%s</body></html>" % than)


def chay(tep, ho_so, *them):
    """tep: {tên: chữ}. -> (mã thoát, chữ in)."""
    tam = tempfile.mkdtemp(prefix="thu-kc-")
    try:
        ra = os.path.join(tam, "ra")
        os.makedirs(ra)
        for ten, van in tep.items():
            with open(os.path.join(ra, ten), "w", encoding="utf-8") as f:
                f.write(van)
        r = subprocess.run([sys.executable, "-B", MAY, ra, "--ho-so", ho_so, "--khong-co-thi-bo-qua"] + list(them),
                           capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr
    finally:
        shutil.rmtree(tam, ignore_errors=True)


def ho_so_cu():
    """Hồ sơ TPCN mẫu bỏ ô cau_bat_buoc / khuyen_cao / khuyen_cao_khi (hồ sơ bản trước vòng 2)."""
    with open(HS_TPCN, encoding="utf-8") as f:
        s = "".join(l for l in f if not l.startswith(("- cau_bat_buoc:", "- khuyen_cao:", "- khuyen_cao_khi:")))
    fd, p = tempfile.mkstemp(prefix="ho-so-cu-", suffix=".md")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(s)
    return p


CA = [
    # (tên, tệp, hồ sơ, cờ thêm, mã mong, chữ phải có trong lời máy)
    ("web: thẻ khuyến cáo đúng ⇒ ĐẠT",
     {"index.html": trang("<p>Men vi sinh mới về, bạn uống sau bữa ăn.</p>" + THE)}, HS_TPCN, ["--chi-html"], 0, "0 lỗi"),
    ("web: 'chữa bệnh gan' ngoài thẻ ⇒ CHẶN",
     {"index.html": trang("<p>Viên uống mới, chữa bệnh gan rất tốt.</p>" + THE)}, HS_TPCN, ["--chi-html"], 1, "tu-cam-nganh"),
    ("web: chữ cấm giấu trong thuộc tính alt vẫn là chữ trên trang? (chỉ chữ hiện) ⇒ ĐẠT",
     {"index.html": trang('<img src="a.webp" alt="hộp viên uống"><p>Men vi sinh mới về.</p>' + THE)}, HS_TPCN, ["--chi-html"], 0, "0 lỗi"),
    ("web: thiếu thẻ khuyến cáo ⇒ CHẶN",
     {"index.html": trang("<p>Men vi sinh mới về, bạn uống sau bữa ăn.</p>")}, HS_TPCN, ["--chi-html"], 1, "thieu-khuyen-cao"),
    ("web: nhét lời quảng cáo vào thẻ ⇒ CHẶN",
     {"index.html": trang('<p class="khuyen-cao"><strong>Khuyến cáo:</strong> %s Uống là khỏe gan.</p>' % KC)},
     HS_TPCN, ["--chi-html"], 1, "khoi-khuyen-cao-la"),
    ("web: --chi-html bỏ qua tệp .md ghi chú của thợ ⇒ ĐẠT",
     {"index.html": trang("<p>Men vi sinh.</p>" + THE), "ghi-chu.md": "Trang không được ghi chữa bệnh.\n"},
     HS_TPCN, ["--chi-html"], 0, "1 tệp"),
    ("bài tuần: bài 2 lách bằng chữ trần ⇒ CHẶN, chỉ ra đúng bài 2",
     {"2026-W51.md": "### Bài 1 · thứ Hai\n**Văn:** Góc Khoẻ Nhà Lam gửi bạn lịch giao hàng.\n\n> **Khuyến cáo:** %s\n\n"
                     "### Bài 2 · thứ Tư\n**Văn:** Viên tỏi đen thay thế thuốc huyết áp.\n\n> **Khuyến cáo:** %s\n" % (KC, KC)},
     HS_TPCN, [], 1, "Bài 2 · Chữ cấm ngành 'thay thế thuốc'"),
    ("bài tuần: bài chưa viết không bị đòi khối ⇒ ĐẠT",
     {"2026-W51.md": "### Bài 1 · thứ Hai\n**Văn:** Góc Khoẻ Nhà Lam gửi bạn lịch giao hàng.\n\n> **Khuyến cáo:** %s\n\n"
                     "### Bài 2 · thứ Tư\n**Văn:** [ ] chưa viết\n" % KC},
     HS_TPCN, [], 0, "0 lỗi"),
    ("hồ sơ cũ thiếu ô cau_bat_buoc ⇒ CHẶN, bảo chạy đồng bộ",
     {"bai-fb-1.md": "Góc Khoẻ Nhà Lam vừa về viên uống tốt nhất cho gan.\n"}, "<HO_SO_CU>", [], 1, "dong_bo_nganh.py"),
    ("tiệm bánh (không câu bắt buộc): không đòi khối ⇒ ĐẠT",
     {"bai-fb-1.md": "Tiệm bánh vừa ra mẻ bánh mì hoa cúc, bạn ghé lấy trước 10 giờ.\n"}, HS_BANH, [], 0, "câu bắt buộc: không"),
    ("mẹ & bé: bài quần áo không cần khối nhưng 'tốt nhất' vẫn chặn ⇒ CHẶN",
     {"bai-fb-1.md": "Nhà Bông Mẹ Bé về áo cotton tốt nhất cho bé, mẹ nhắn Page nhé.\n"}, HS_MEBE, [], 1, "tu-cam-nganh"),
    ("không có tệp + --khong-co-thi-bo-qua ⇒ KHÔNG ÁP",
     {}, HS_TPCN, [], 0, "KHÔNG ÁP"),
]


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    p_cu = ho_so_cu()
    sai = 0
    try:
        for ten, tep, hs, them, ma_mong, chu in CA:
            ma, out = chay(tep, p_cu if hs == "<HO_SO_CU>" else hs, *them)
            ok = ma == ma_mong and chu in out
            sai += not ok
            print("%s %s — mã %d%s" % ("✓" if ok else "✗", ten, ma, "" if ok else "\n    " + out.strip().replace("\n", "\n    ")))
        # dòng in sẵn khớp ô khuyen_cao của hồ sơ mẫu
        r = subprocess.run([sys.executable, "-B", MAY, "--dong", "--ho-so", HS_TPCN], capture_output=True, text=True, encoding="utf-8")
        ok = r.returncode == 0 and ("> **Khuyến cáo:** " + KC) in r.stdout and THE in r.stdout
        sai += not ok
        print("%s --dong in đúng dòng bài + thẻ web" % ("✓" if ok else "✗"))
    finally:
        os.remove(p_cu)
    print("\n%d/%d ca đúng" % (len(CA) + 1 - sai, len(CA) + 1))
    return 1 if sai else 0


if __name__ == "__main__":
    sys.exit(main())

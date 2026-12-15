#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_soi_nhan_ai.py — phép thử máy soi nhãn AI (soi_nhan_ai.py) và máy soi carousel (soi_carousel.py). Chạy từ gốc khung:
  py -B phong/noi-dung-social/cong-cu/thu_soi_nhan_ai.py
Doanh nghiệp hư cấu (hồ sơ mẫu Tiệm Bánh Nhà Sóc). Không mạng, mọi tệp tạm nằm trong thư mục tạm.
Ý hai máy lấy từ minhnv0807/ai-business-skills (MIT, Copyright (c) 2025 Over Powers Agency) — NGUON-BEN-THU-BA.md.
Mã thoát: 0 = mọi ca đúng · 1 = có ca sai.
"""
import os
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
HO_SO = os.path.join(GOC, "vi-du-ho-so", "ho-so-tiem-banh.md")
sys.path.insert(0, HERE)
import soi_carousel as SC  # noqa: E402
import soi_nhan_ai as SN  # noqa: E402

sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402

O = KP.doc_ho_so(HO_SO)
THAN = "Tiệm Bánh Nhà Sóc nướng bánh kem dâu từ 6 giờ sáng, chụp mặt bánh gửi bạn duyệt rồi mới giao."

CA_NHAN = [  # (tên, văn, có lỗi?)
    ("khai AI, có nhãn hồ sơ", "<!-- ảnh: ai -->\n" + THAN + "\n\nẢnh minh hoạ tạo bằng AI", False),
    ("khai AI, có cụm 'do AI tạo'", "<!-- ảnh: ai -->\n" + THAN + "\n(Ảnh do AI tạo)", False),
    ("khai AI, thiếu nhãn", "<!-- ảnh: ai -->\n" + THAN, True),
    ("khai AI, nhãn giấu trong chú thích HTML", "<!-- ảnh: ai -->\n<!-- Ảnh minh hoạ tạo bằng AI -->\n" + THAN, True),
    ("khai AI, chữ 'hai tạo' không phải nhãn", "<!-- ảnh: ai -->\n" + THAN + " Bánh hai tạo hình.", True),
    ("khai chụp thật, không cần nhãn", "<!-- ảnh: chụp thật -->\n" + THAN, False),
    ("không khai — máy không đoán ảnh", THAN, False),
    # vòng 4 — lỗ định dạng bài thử phá tìm ra (vòng 3, mục 0 món 6)
    ("khai lạ 'AI tạo' (ngoài 3 giá trị) ⇒ chặn", "<!-- ảnh: AI tạo -->\n" + THAN, True),
    ("khai AI, câu nhãn phủ định 'không phải ảnh AI' ⇒ chặn", "<!-- ảnh: ai -->\n" + THAN + " Ảnh thật, không phải ảnh AI đâu nha.", True),
    ("khai AI, phủ định chuyện khác + nhãn đúng ⇒ đạt", "<!-- ảnh: ai -->\n" + THAN + " Không phải người thật. Ảnh do AI tạo.", False),
    ("khai 'chup that' không dấu ⇒ hợp lệ", "<!-- ảnh: chup that -->\n" + THAN, False),
]


def trang(*cac):
    return "\n\n".join("## Trang %d\n%s" % (i, t) for i, t in enumerate(cac, 1))


TOT = ["Tiệm Bánh Nhà Sóc: bánh kem phải đặt trước một ngày?", "Lò chỉ nướng kịp 25 cái một ngày.",
       "Đặt trước để tiệm giữ chỗ lò.", "Tiệm chụp mặt bánh gửi bạn duyệt.", "Chữ sai thì sửa trước khi giao.",
       "Nhắn Page hoặc Zalo của tiệm để đặt bánh."]
CA_CAROUSEL = [
    ("6 trang đủ luật", trang(*TOT), False),
    ("4 trang — thiếu mạch", trang(*TOT[:3], TOT[-1]), True),
    ("8 trang — quá dài", trang(*(TOT[:-1] + ["Bánh dâu.", "Bánh su."] + TOT[-1:])), True),
    ("trang 1 thiếu tên", trang("Bánh kem phải đặt trước một ngày?", *TOT[1:]), True),
    ("trang 1 quá 15 chữ", trang(TOT[0] + " Vì lò của tiệm nhỏ, mỗi ngày chỉ nướng kịp hai mươi lăm cái bánh thôi.", *TOT[1:]), True),
    ("trang cuối không lời mời", trang(*TOT[:-1], "Cảm ơn bạn đã đọc."), True),
]


def main():
    sai = 0
    for ten, van, loi in CA_NHAN:
        _, l = SN.soi_mot(van, O.get("nhan_ai", ""))
        ok = bool(l) == loi
        sai += not ok
        print(("✓" if ok else "✗"), "nhãn AI ·", ten, "· mong:", "CHẶN" if loi else "ĐẠT", "· ra:", "CHẶN" if l else "ĐẠT")
    for ten, van, loi in CA_CAROUSEL:
        l = SC.soi_mot(van, O)
        ok = bool(l) == loi
        sai += not ok
        print(("✓" if ok else "✗"), "carousel ·", ten, "· mong:", "CHẶN" if loi else "ĐẠT", "· ra:", " · ".join(l) or "ĐẠT")
    # đường chạy lệnh như dòng `lenh:` của KIỂM CHUNG: thư mục rỗng ⇒ mã 0, bài thiếu nhãn ⇒ mã 1
    tam = tempfile.mkdtemp()
    try:
        ma = []
        for may in ("soi_nhan_ai.py", "soi_carousel.py"):
            ma.append(subprocess.run([sys.executable, "-B", os.path.join(HERE, may), tam, "--ho-so", HO_SO,
                                      "--khong-co-thi-bo-qua"], capture_output=True).returncode)
        with open(os.path.join(tam, "bai-fb-1.md"), "w", encoding="utf-8") as f:
            f.write("<!-- ảnh: ai -->\n" + THAN)
        ma.append(subprocess.run([sys.executable, "-B", os.path.join(HERE, "soi_nhan_ai.py"), tam, "--ho-so", HO_SO,
                                  "--khong-co-thi-bo-qua"], capture_output=True).returncode)
        ok = ma == [0, 0, 1]
        sai += not ok
        print(("✓" if ok else "✗"), "chạy lệnh · thư mục rỗng ⇒ 0, 0 · bài thiếu nhãn ⇒ 1 · ra:", ma)
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    tong = len(CA_NHAN) + len(CA_CAROUSEL) + 1
    print("\n%d/%d ca đúng" % (tong - sai, tong))
    return 1 if sai else 0


if __name__ == "__main__":
    sys.exit(main())

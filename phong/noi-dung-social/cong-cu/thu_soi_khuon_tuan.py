#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_soi_khuon_tuan.py — thử máy khuôn tệp bài `soi_khuon_tuan.py` (Duet B vòng 4 · 13/12/2026).

    py -B phong/noi-dung-social/cong-cu/thu_soi_khuon_tuan.py
Ca lấy từ bài thử phá của Duet A (vòng 3, mục 0 món 4) + ca khuôn đúng phải ĐẠT. Mã thoát 0 = mọi ca đúng.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soi_khuon_tuan as K  # noqa: E402
import tempfile  # noqa: E402

DAU = "### Bài 1 · A · hàng mới\n**Đăng:** thứ Hai 19:00\n> Gợi ý máy sinh: câu đầu ngắn.\n| # | Tên ảnh | [mở](x) |\n"
CA = [  # (tên, tên tệp, nội dung, mã lỗi mong đợi hoặc None)
    ("khuôn đúng: văn dưới dòng Văn", "2026-W51.md", DAU + "**Văn:** [x]\nTiệm Nhà Sóc gửi bạn lịch giao bánh.\n", None),
    ("khuôn đúng: ghi chú duyệt sau ô tick", "2026-W51.md", DAU + "**Văn:** [x] Điều phối duyệt\nTiệm Nhà Sóc gửi bạn lịch.\n", None),
    ("khuôn đúng: bài chưa viết, dưới trống", "2026-W51.md", DAU + "**Văn:** [ ] chưa viết\n", None),
    ("khuôn đúng: khối khuyến cáo trong văn", "2026-W51.md",
     DAU + "**Văn:** [x]\nGóc Khoẻ gửi bạn lịch giao.\n> **Khuyến cáo:** Thực phẩm bảo vệ sức khỏe\n", None),
    ("văn cùng dòng **Văn:** [x]", "2026-W51.md", DAU + "**Văn:** [x] Tiệm Nhà Sóc chữa bệnh tiểu đường.\n", "van-cung-dong"),
    ("viết xong quên tick", "2026-W51.md", DAU + "**Văn:** [ ] chưa viết\nTiệm Nhà Sóc chữa bệnh.\n", "chua-tick-co-van"),
    ("dòng trích > trong văn", "2026-W51.md", DAU + "**Văn:** [x]\nTiệm Nhà Sóc gửi bạn.\n> chữa bệnh, hỏi là biết\n", "dong-an-trong-van"),
    ("dòng bảng | trong văn", "2026-W51.md", DAU + "**Văn:** [x]\nTiệm Nhà Sóc gửi bạn.\n| A | chữa bệnh |\n", "dong-an-trong-van"),
    ("bài một tệp: dòng trích >", "bai-fb-1.md", "<!-- ảnh: ai -->\nTiệm Nhà Sóc gửi bạn.\n> chữa bệnh\n", "dong-an-trong-van"),
    ("bài một tệp: chú thích giấu chữ", "bai-fb-1.md", "Tiệm Nhà Sóc gửi bạn.\n<!-- chữa bệnh -->\n", "dong-an-trong-van"),
    ("bài một tệp đúng: khai ảnh + khối khuyến cáo", "bai-fb-1.md",
     "<!-- ảnh: chụp thật -->\nGóc Khoẻ gửi bạn.\n> **Khuyến cáo:** Thực phẩm bảo vệ sức khỏe\n", None),
]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    dung = 0
    for ten, tep, noi_dung, mong in CA:
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, tep)
            with open(p, "w", encoding="utf-8") as f:
                f.write(noi_dung)
            ma = sorted({m for _, m, _ in K.soi_tep(p)})
        ok = (ma == [mong]) if mong else not ma
        dung += ok
        print(("✓" if ok else "✗"), ten, "· mong:", mong or "ĐẠT", "· ra:", " ".join(ma) or "ĐẠT")
    print("\n%d/%d ca đúng" % (dung, len(CA)))
    return 0 if dung == len(CA) else 1


if __name__ == "__main__":
    sys.exit(main())

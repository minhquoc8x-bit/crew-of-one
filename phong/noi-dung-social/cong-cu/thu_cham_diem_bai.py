#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_cham_diem_bai.py — phép thử thang điểm bài + cổng 3 vòng (cham_diem_bai.py). Chạy từ gốc khung:
  py -B phong/noi-dung-social/cong-cu/thu_cham_diem_bai.py
Ca thử dùng doanh nghiệp hư cấu (hồ sơ mẫu Tiệm Bánh Nhà Sóc) và bài ĐẠT mẫu của 18 ngành. Không mạng, không ghi vào khung
(mọi tệp tạm nằm trong thư mục tạm). Mã thoát: 0 = mọi ca đúng · 1 = có ca sai.
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
PHONG = os.path.dirname(HERE)
GOC = os.path.dirname(os.path.dirname(PHONG))
MAY = os.path.join(HERE, "cham_diem_bai.py")
HO_SO = os.path.join(GOC, "vi-du-ho-so", "ho-so-tiem-banh.md")

AI = """Trong thời đại ngày nay, Tiệm Bánh Nhà Sóc tự hào mang đến cho bạn giải pháp tối ưu cho mọi bữa tiệc.

Chúng tôi không chỉ làm bánh mà còn nâng tầm trải nghiệm của bạn với chất lượng hàng đầu, vô cùng tuyệt vời!!!

Tóm lại, hãy đến với chúng tôi ngay hôm nay để được phục vụ TỐT NHẤT."""

WEB_TOT = """<!-- câu khách gõ: bánh kem sinh nhật -->
# Đặt bánh kem sinh nhật ở Tiệm Bánh Nhà Sóc cần báo trước bao lâu?

Đặt bánh kem sinh nhật ở Tiệm Bánh Nhà Sóc cần nhắn trước ít nhất một ngày. Tiệm làm bánh trong ngày, chụp ảnh mặt bánh gửi bạn duyệt chữ trước khi giao.

Người viết: Tiệm Bánh Nhà Sóc · cập nhật 12/12/2026

## Vì sao bánh kem sinh nhật phải đặt trước một ngày?

{than}

## Chữ trên bánh kem sinh nhật được duyệt thế nào?

Tháng 8 năm ngoái tiệm viết nhầm một chữ trên bánh. Từ đó mọi bánh đều có ảnh mặt bánh gửi bạn duyệt. Mất vài phút. Đáng.

- Bạn gửi dòng chữ qua tin nhắn.
- Tiệm chụp mặt bánh trước khi giao.
- Bạn trả lời "được" thì tiệm mới giao.

## Bánh kem sinh nhật giao ở đâu?

Tiệm giao trong khu vực ghi ở trang liên hệ. Nguồn: trang giao hàng của tiệm.

Bạn đặt bánh thì nhắn Page hoặc Zalo của tiệm nhé.
"""
THAN = " ".join(["Bánh kem làm trong ngày, kem tươi cần để lạnh và cần thời gian lên chữ cho đúng."] * 40)


def chay(*a):
    r = subprocess.run([sys.executable, "-B", MAY, *a], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout


def ghi(d, ten, chu):
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, ten)
    open(p, "w", encoding="utf-8", newline="\n").write(chu)
    return p


def diem(out):
    m = re.search(r"— (\d+)/100", out)
    return int(m.group(1)) if m else -1


def main():
    ca = []
    tam = tempfile.mkdtemp(prefix="thu-cham-diem-")
    try:
        # 1. 18 bài ĐẠT mẫu của 18 ngành ⇒ qua cổng với hồ sơ mẫu của ngành
        ng = sorted(p for p in glob.glob(os.path.join(PHONG, "nganh", "*.md")) if not p.endswith("README.md"))
        rot = []
        for p in ng:
            ma = os.path.basename(p)[:-3]
            m = re.search(r"ho_so_mau:\s*`?([^`\s]+)", open(p, encoding="utf-8").read())
            dat = os.path.join(PHONG, "nganh", "ca-thu", ma, "dat-1.md")
            if not (m and os.path.isfile(dat)):
                rot.append(ma + " (thiếu hồ sơ/bài mẫu)")
                continue
            d = os.path.join(tam, "nganh", ma)
            ghi(d, "bai-fb-1.md", open(dat, encoding="utf-8").read())
            ma_thoat, out = chay(d, "--ho-so", os.path.join(GOC, m.group(1)))
            if ma_thoat != 0:
                rot.append(f"{ma} {diem(out)}/100")
        ca.append((f"{len(ng)} bài ĐẠT mẫu của ngành ⇒ qua cổng (mã 0)", not rot, "; ".join(rot)))

        # 2. bài giọng AI ⇒ viết lại, mã 1
        d = os.path.join(tam, "ai")
        ghi(d, "bai-fb-1.md", AI)
        m, out = chay(d, "--ho-so", HO_SO)
        ca.append(("bài giọng AI (cụm sáo, chấm than, VIẾT HOA) ⇒ < 70 · viết lại · mã 1", m == 1 and 0 <= diem(out) < 70 and "viết lại" in out, f"mã {m}, {diem(out)}/100"))

        # 3. còn chữ khuôn ⇒ lỗi chặn dù điểm cao
        d = os.path.join(tam, "khuon")
        ghi(d, "bai-fb-1.md", open(os.path.join(PHONG, "nganh", "ca-thu", "banh", "dat-1.md"), encoding="utf-8").read() + "\n{{KENH_CHOT_DON}}\n")  # khuon-ok: ca thử cố ý để sót chữ khuôn
        m, out = chay(d, "--ho-so", HO_SO)
        ca.append(("bài còn {{…}} ⇒ lỗi chặn, không qua cổng (mã 1)", m == 1 and "⛔" in out, f"mã {m}"))

        # 4. bài web đủ 5 nhóm ⇒ qua cổng
        d = os.path.join(tam, "web-tot")
        ghi(d, "bai-web-1.md", WEB_TOT.replace("{than}", THAN))
        m, out = chay(d, "--ho-so", HO_SO)
        ca.append(("bài web đủ 5 nhóm (nội dung · SEO · tin cậy · kỹ thuật · AI trích) ⇒ ≥ 85, mã 0", m == 0 and diem(out) >= 85, f"mã {m}, {diem(out)}/100"))

        # 5. bài web không tiêu đề, không câu khách gõ ⇒ không qua
        d = os.path.join(tam, "web-xau")
        ghi(d, "bai-web-1.md", THAN)
        m, out = chay(d, "--ho-so", HO_SO)
        ca.append(("bài web không tiêu đề, không câu khách gõ, không nguồn ⇒ < 70, mã 1", m == 1 and 0 <= diem(out) < 70, f"mã {m}, {diem(out)}/100"))

        # 6. không có bài ⇒ KHÔNG ÁP khi có cờ, mã 2 khi không
        d = os.path.join(tam, "rong")
        ghi(d, "ke-hoach.md", "# kế hoạch\n")
        m1, _ = chay(d, "--khong-co-thi-bo-qua")
        m2, _ = chay(d)
        ca.append(("thư mục không có bài: --khong-co-thi-bo-qua ⇒ mã 0 · không cờ ⇒ mã 2", m1 == 0 and m2 == 2, f"mã {m1} / {m2}"))

        # 7. chế độ chấm (không cờ ghi) KHÔNG ghi tệp nào
        d = os.path.join(tam, "phieu", "ra")
        ghi(d, "bai-fb-1.md", AI)
        chay(d, "--ho-so", HO_SO)
        ca.append(("chấm thường không ghi tệp (dùng được trong dòng lenh: của KIỂM CHUNG)", not os.path.exists(os.path.join(tam, "phieu", "cham-diem.tsv")), ""))

        # 8. cổng 3 vòng: bài vẫn xấu ⇒ vòng 1, 2 mã 1 · vòng 3 mã 3 + DỪNG · vòng 4 không chấm thêm, mã 3
        ma = [chay(d, "--ho-so", HO_SO, "--ghi-vong") for _ in range(4)]
        log = os.path.join(tam, "phieu", "cham-diem.tsv")
        dong = open(log, encoding="utf-8").read().splitlines() if os.path.isfile(log) else []
        ok = [x[0] for x in ma] == [1, 1, 3, 3] and "DỪNG" in ma[2][1] and "hết 3 vòng" in ma[3][1] and len(dong) == 3
        ca.append(("cổng 3 vòng: bài vẫn chưa đạt ⇒ mã 1, 1, 3 (DỪNG, báo chủ) · lần 4 không chấm thêm · log 3 dòng, nằm ngoài ra/", ok,
                   f"mã {[x[0] for x in ma]}, log {len(dong)} dòng"))

        # 9. sửa đạt ở vòng 2 ⇒ mã 0, log ghi vòng 2 qua cổng
        d = os.path.join(tam, "phieu2", "ra")
        ghi(d, "bai-fb-1.md", AI)
        m1, _ = chay(d, "--ho-so", HO_SO, "--ghi-vong")
        ghi(d, "bai-fb-1.md", open(os.path.join(PHONG, "nganh", "ca-thu", "banh", "dat-1.md"), encoding="utf-8").read())
        m2, out = chay(d, "--ho-so", HO_SO, "--ghi-vong")
        ca.append(("sửa xong ở vòng 2 ⇒ vòng 1 mã 1, vòng 2 mã 0 (qua cổng)", (m1, m2) == (1, 0) and "vòng 2/3" in out, f"mã {m1}, {m2}"))
    finally:
        shutil.rmtree(tam, ignore_errors=True)

    sai = 0
    for ten, ok, chi in ca:
        print(f"{'ĐẠT ' if ok else 'SAI '} · {ten}" + (f" — {chi}" if chi and not ok else ""))
        sai += not ok
    print(f"\n{len(ca) - sai} đạt · {sai} sai")
    return 1 if sai else 0


if __name__ == "__main__":
    sys.exit(main())

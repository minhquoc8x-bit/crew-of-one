#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ghi_nhat_ky.py — Điều phối ghi MỘT dòng nhật ký sau nghiệm thu (khung 1.2c, BH5 24/11/2026).

Thay cho "Read cả sổ + Edit" (2 lượt model, đọc lại cả sổ mỗi lượt sau đó). Luật một cây bút giữ nguyên:
chỉ phiên Điều phối gọi máy này (lệnh /giao-viec bước 5) — thợ và nghiệm thu bị cấm ghi sổ.

    py -B dieu-phoi/giao-viec/ghi_nhat_ky.py "- 2026-11-24 · <MÃ> <việc> · agent tho · ĐẠT (máy: đạt N/N; mắt: …) · → dieu-phoi/giao-viec/<MÃ>/BAO-CAO.md"
    py -B dieu-phoi/giao-viec/ghi_nhat_ky.py "<dòng>" --so phong/<phòng>/so.md      (nhật ký sổ phòng)
    (macOS/Linux: python3 -B …)

Mặc định ghi vào `dieu-phoi/so-chung.md`, mục `## NHẬT KÝ ĐIỀU PHỐI`; với --so: mục `## NHẬT KÝ` đầu tiên của sổ đó.
Dòng mới lên ĐẦU mục (sau khối chú thích <!-- … --> nếu có). Dòng phải dạng `- YYYY-MM-DD · … · → <đường dẫn>`.
Mã thoát: 0 đã ghi · 2 dòng sai mẫu / không thấy sổ / không thấy mục. Chỉ thư viện chuẩn.
"""
import os
import re
import sys

RE_DONG = re.compile(r"^- \d{4}-\d{2}-\d{2} · .+ · → \S+")


def tim_goc(tu):
    d = os.path.abspath(tu)
    while True:
        if os.path.isfile(os.path.join(d, "AGENTS.md")) and os.path.isdir(os.path.join(d, "dieu-phoi")):
            return d
        cha = os.path.dirname(d)
        if cha == d:
            return None
        d = cha


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    so = "dieu-phoi/so-chung.md"
    if "--so" in a:
        i = a.index("--so")
        so = a[i + 1] if i + 1 < len(a) else ""
        a = a[:i] + a[i + 2:]
    if len(a) != 1:
        print("HỎNG: cần đúng một dòng nhật ký (bọc ngoặc kép)")
        return 2
    dong = a[0].strip()
    if not RE_DONG.match(dong) or "\n" in dong:
        print("HỎNG: dòng sai mẫu — cần `- YYYY-MM-DD · <việc> · <ai làm> · <kết quả> · → <đường dẫn>`")
        return 2
    # vòng 13 · KW: đúng hai chỗ sổ (không chỉ so tên cuối — `vi-du/so.md`, `../x/so.md`, đường tuyệt đối đều bị từ chối)
    if not re.fullmatch(r"(?i)\./?dieu-phoi/so-chung\.md|dieu-phoi/so-chung\.md|(?:\./)?phong/[^/.][^/]*/so\.md", so.replace("\\", "/")):
        print(f"HỎNG: chỉ ghi vào so-chung.md hoặc phong/<phòng>/so.md, không ghi {so}")
        return 2
    goc = tim_goc(os.path.dirname(os.path.abspath(__file__)))
    p = os.path.join(goc, so) if goc else so
    if goc and not os.path.realpath(p).startswith(os.path.realpath(goc) + os.sep):
        print(f"HỎNG: sổ {so} nằm ngoài gốc khung")
        return 2
    if not os.path.isfile(p):
        print(f"HỎNG: không thấy sổ {so}")
        return 2
    with open(p, encoding="utf-8", newline="") as f:
        van = f.read()
    nl = "\r\n" if "\r\n" in van else "\n"
    tieu_de = r"^## NHẬT KÝ ĐIỀU PHỐI[^\n]*\n" if so.endswith("so-chung.md") else r"^## NHẬT KÝ[^\n]*\n"
    m = re.search(tieu_de, van, re.M)
    if not m:
        print(f"HỎNG: {so} không có mục {'## NHẬT KÝ ĐIỀU PHỐI' if so.endswith('so-chung.md') else '## NHẬT KÝ'}")
        return 2
    vt = m.end()
    cm = re.match(r"[ \t]*<!--.*?-->[ \t]*\r?\n", van[vt:], re.S)
    if cm:
        vt += cm.end()
    van = van[:vt] + dong + nl + van[vt:]
    with open(p, "w", encoding="utf-8", newline="") as f:  # ghi: chỉ đúng hai chỗ sổ (khớp mẫu + realpath trong gốc — kiểm ở trên)
        f.write(van)
    print(f"ĐÃ GHI {so}: {dong}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

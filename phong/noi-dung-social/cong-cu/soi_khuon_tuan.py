#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""soi_khuon_tuan.py — KHUÔN tệp bài: chữ nào lên Facebook thì phải nằm chỗ máy gác chữ đọc (Duet B vòng 4 · 13/12/2026).

Vì sao có máy này. Máy gác chữ `soi_bai_fb.py` chỉ đọc phần văn DƯỚI dòng `**Văn:**`, bỏ qua dòng mở đầu bằng `>` `|`
`<!--` (đó là khung máy sinh: chú thích, bảng ảnh ứng viên). Bài thử phá của Duet A (vòng 3, mục 0 món 4) cho thấy ba cách
viết làm chữ cấm lọt máy gác mà vẫn lên Facebook:
  - văn viết CÙNG DÒNG với `**Văn:** [x] …`;
  - viết xong nhưng quên tick: `**Văn:** [ ] chưa viết` mà dưới vẫn có văn (máy gác coi là chưa viết, bỏ cả bài);
  - trong phần văn có dòng mở đầu `>` hoặc `|` (trích dẫn, bảng) — máy gác bỏ qua, người đăng vẫn chép lên.
Máy này không sửa máy gác — nó bắt KHUÔN tệp sai để người viết sửa về khuôn đúng (viec/03-viet-van.md mục 4):
  ### Bài N · <loại> · <chủ đề>
  (khung máy sinh: gợi ý, dòng `>`, bảng ảnh `|` — mọi thứ này nằm TRÊN dòng **Văn:**)
  **Văn:** [x]                 ← dòng này chỉ có ô tick (được thêm `Điều phối duyệt` / `chủ duyệt`)
  <văn — mọi dòng sẽ lên Facebook>
  > **Khuyến cáo:** …          ← dòng `>` DUY NHẤT được đứng trong phần văn (ngành có câu luật bắt buộc)

Mã lỗi chặn:
  van-cung-dong       chữ đứng sau ô tick trên dòng `**Văn:**` (không phải ghi chú duyệt)
  chua-tick-co-van    `**Văn:** [ ] chưa viết` mà dưới có văn — tick [x] để máy gác soi, hoặc xoá văn
  dong-an-trong-van   dòng `>` (ngoài khối khuyến cáo), `|` hoặc `<!--` (ngoài dòng khai ảnh) trong phần văn
Tệp một bài `bai-fb-*.md`, `carousel-*.md`: cả tệp là văn ⇒ chỉ áp `dong-an-trong-van`.

Chạy (từ gốc khung):
  py -B phong/noi-dung-social/cong-cu/soi_khuon_tuan.py <tệp | thư mục ra> … [--khong-co-thi-bo-qua]
Mã thoát: 0 = đạt · 1 = có lỗi chặn · 2 = không có tệp (trừ khi --khong-co-thi-bo-qua ⇒ KHÔNG ÁP, 0).
Chỉ thư viện chuẩn, không ghi tệp nào. Máy không đọc nghĩa: chữ cấm vẫn do soi_bai_fb.py / soi_khuyen_cao.py chặn.
"""
import glob
import os
import re
import sys

RE_KHOI = re.compile(r"^### Bài \d+ ·", re.M)
RE_VAN = re.compile(r"^\*\*Văn:\*\*(.*)$")
RE_O_TICK = re.compile(r"^\s*\[(x|X| )\]\s*(.*)$")
GHI_CHU_DUYET = ("", "điều phối duyệt", "chủ duyệt", "chưa viết")
RE_KHOI_KC = re.compile(r"^\s*>\s*\*\*\s*Khuyến cáo\s*:?\s*\*\*")
RE_KHAI_ANH = re.compile(r"^\s*<!--\s*(?:ảnh|anh)\s*:[^>]*-->\s*$", re.I)
RE_DONG_AN = re.compile(r"^\s*(>|\||<!--)")
MAU_MOT_BAI = ("bai-fb-", "carousel-")


def dong_an(dong):
    s = dong.strip()
    if not RE_DONG_AN.match(s):
        return False
    return not (RE_KHOI_KC.match(s) or RE_KHAI_ANH.match(s))


def soi_van(dong_van, ten, loi):
    for i, d in enumerate(dong_van):
        if dong_an(d):
            loi.append((ten, "dong-an-trong-van",
                        "dòng `%s…` trong phần văn — máy gác chữ bỏ qua dòng này nhưng nó vẫn lên Facebook; "
                        "bỏ dấu đầu dòng, hoặc chuyển lên trên dòng **Văn:**" % d.strip()[:40]))


def soi_tep(p):
    ten = os.path.basename(p)
    with open(p, encoding="utf-8", errors="replace") as f:
        s = f.read()
    loi = []
    if ten.startswith(MAU_MOT_BAI):
        soi_van(s.splitlines(), ten, loi)
        return loi
    vt = [m.start() for m in RE_KHOI.finditer(s)]
    for j, v in enumerate(vt):
        khoi = s[v:(vt[j + 1] if j + 1 < len(vt) else len(s))].splitlines()
        ten_bai = "%s · %s" % (ten, khoi[0][4:].split(" ·")[0])
        idx = next((i for i, d in enumerate(khoi) if RE_VAN.match(d)), None)
        if idx is None:
            continue                     # thiếu dòng Văn: soi_bai_fb.py đã la và soi cả khối
        sau = RE_VAN.match(khoi[idx]).group(1).strip()
        m = RE_O_TICK.match(sau)
        tick, ghi_chu = (m.group(1).lower(), m.group(2).strip()) if m else ("", sau)
        if ghi_chu.lower() not in GHI_CHU_DUYET:
            loi.append((ten_bai, "van-cung-dong",
                        "chữ đứng cùng dòng **Văn:** (\"%s…\") — máy gác chữ không soi; xuống dòng cho văn" % ghi_chu[:40]))
        van = [d for d in khoi[idx + 1:] if d.strip()]
        if tick == " " and any(not dong_an(d) and not RE_KHOI_KC.match(d.strip()) for d in van):
            loi.append((ten_bai, "chua-tick-co-van",
                        "dòng **Văn:** còn [ ] chưa viết mà dưới có văn — máy gác chữ bỏ qua cả bài; tick [x] hoặc xoá văn"))
        soi_van(van, ten_bai, loi)
    return loi


def tim(dich):
    if os.path.isfile(dich):
        return [dich] if dich.endswith(".md") else []
    return sorted(glob.glob(os.path.join(dich, "**", "*.md"), recursive=True))


def main(a):
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    bo_qua = "--khong-co-thi-bo-qua" in a
    vt = [x for x in a if not x.startswith("--")]
    if not vt:
        print(__doc__)
        return 2
    tep = [t for d in vt for t in tim(d)]
    tep = [t for t in tep if os.path.basename(t).startswith(MAU_MOT_BAI) or RE_KHOI.search(open(t, encoding="utf-8", errors="replace").read())]
    if not tep:
        print("KHÔNG ÁP — không có tệp bài (bai-fb-*.md, carousel-*.md, tệp tuần có `### Bài N ·`)." if bo_qua else "Không có tệp bài để soi.")
        return 0 if bo_qua else 2
    tong = 0
    for t in tep:
        for ten, ma, ly_do in soi_tep(t):
            tong += 1
            print("  [CHAN] %s · %s · %s" % (ten, ma, ly_do))
    print("\nSoi khuôn %d tệp · %d lỗi chặn." % (len(tep), tong))
    return 1 if tong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

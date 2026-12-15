#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""nhan_dien.py — NHẬN DIỆN THƯƠNG HIỆU từ ô `nhan_dien` của HO-SO-DOANH-NGHIEP.md (vòng 3 · G4).

Ô hồ sơ (một dòng, ngăn bằng ` · `):
    - nhan_dien: màu #C8553D · chữ Be Vietnam Pro · logo du-lieu/logo.png
  `màu` bắt buộc khi ô đã điền (mã #RRGGBB; thêm màu phụ thì ghi sau: `màu #C8553D, phụ #2B2D42`).
  `chữ` (tên phông) và `logo` (đường dẫn trong khung) không bắt buộc — chưa có thì bỏ hoặc ghi `chưa có`.
  Chưa biết mã màu ⇒ cả ô ghi `chưa có` (máy so màu in KHÔNG ÁP). ⛔ ghi màu bằng chữ ("đỏ cam") — máy không so được.

Lệnh:
  py -B cong-cu/nhan_dien.py doc [--ho-so P]              in ô đã tách (màu, phụ, chữ, logo) · ô sai dạng ⇒ mã 1
  py -B cong-cu/nhan_dien.py khoi-prompt [--ho-so P]      in khối "NHẬN DIỆN THƯƠNG HIỆU" để dán vào prompt ảnh bìa/thumbnail
  py -B cong-cu/nhan_dien.py so <tệp|thư mục> … [--ho-so P] [--mau #hex] [--chi-html|--chi-anh] [--can-ca-hai]
                                 [--khong-co-thi-bo-qua] [--nguong 1.5]
      MÁY SO MÃ MÀU: mọi web (*.html) và ảnh (*.png/*.jpg/*.jpeg/*.webp) phải dùng ĐÚNG màu chính của hồ sơ.
        · web: mã màu phải có trong trang (hex hoặc rgb()); trang khai biến màu chính (--mau-chinh, --brand,
          --primary, --color-primary…) thì biến đó phải bằng màu hồ sơ; ô có `chữ` ⇒ tên phông phải có trong font-family.
        · ảnh: ≥ --nguong % điểm ảnh (mặc định 1,5) nằm sát màu hồ sơ (khoảng cách RGB ≤ 18 — đủ cho JPEG nén).
        · --can-ca-hai: phải có ít nhất MỘT web và MỘT ảnh trong các đường dẫn (bài kiểm "một hồ sơ ⇒ web + thumbnail
          cùng mã màu").
      Ô nhan_dien `chưa có` / hồ sơ không có ô ⇒ KHÔNG ÁP (mã 0). Ảnh cần Pillow (Bản Trọn bộ có máy cài; nơi khác: `py -m pip install pillow`).

Mã thoát: 0 = ĐẠT / KHÔNG ÁP · 1 = TRƯỢT · 2 = HỎNG (gọi sai, ô sai dạng khi so, thiếu Pillow).
"""
import argparse
import os
import re
import sys
import unicodedata
import sys as _sys_utf8  # (vòng 8 · BH24 B2) mở Claude Code không qua MO.bat ⇒ cửa sổ cp1252 ⇒ in tiếng Việt chết
for _s in (_sys_utf8.stdout, _sys_utf8.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(HERE)
HO_SO = os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")
O = "nhan_dien"
TRONG = {"", "không", "chưa có", "chưa", "-", "—"}
RE_HEX = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])")
RE_RGB = re.compile(r"rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})")
RE_O = re.compile(r"^-\s*([a-z0-9_]+)\s*:\s*(.*?)\s*$")
RE_BIEN = re.compile(r"--((?:mau|màu)[-_]?chinh|brand(?:[-_]color)?|primary(?:[-_]color)?|color[-_]primary|mau[-_]thuong[-_]hieu)"
                     r"\s*:\s*([^;}{]+)", re.I)
RE_FONT = re.compile(r"font-family\s*:\s*([^;}{]+)", re.I)
DUOI_WEB = (".html", ".htm")
DUOI_ANH = (".png", ".jpg", ".jpeg", ".webp")
XA_TOI_DA = 18.0


class SaiDang(Exception):
    pass


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def bo_dau(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn").replace("đ", "d")


def chuan_hex(h):
    h = h.lstrip("#").lower()
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return "#" + h


def hex_rgb(h):
    h = chuan_hex(h)[1:]
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(r, g, b):
    return "#%02x%02x%02x" % (int(r), int(g), int(b))


def doc_o(ho_so):
    """Giá trị ô nhan_dien (None = hồ sơ không có ô / không có hồ sơ)."""
    if not os.path.isfile(ho_so):
        return None
    with open(ho_so, encoding="utf-8") as f:
        for ln in f.read().splitlines():
            m = RE_O.match(ln)
            if m and m.group(1) == O:
                return nfc(m.group(2).strip().strip("`"))
    return None


def tach(v):
    """Giá trị ô -> dict {mau, phu[], chu, logo} · None nếu `chưa có` · SaiDang nếu điền mà sai dạng."""
    if v is None or v.strip().lower() in TRONG:
        return None
    if re.search(r"\{\{\s*[A-Za-z0-9_]+\s*\}\}", v):
        raise SaiDang("ô nhan_dien còn chữ khuôn {{...}}")
    kq = {"mau": None, "phu": [], "chu": None, "logo": None}
    for muc in [x.strip() for x in v.split(" · ") if x.strip()]:
        k = bo_dau(muc.split()[0]) if muc.split() else ""
        than = muc[len(muc.split()[0]):].strip(" :")
        if k in ("mau", "mau:"):
            ma = [chuan_hex(x) for x in RE_HEX.findall(than)]
            if not ma:
                raise SaiDang(f"ô nhan_dien: mục màu '{muc}' không có mã #RRGGBB — chưa biết mã thì ghi cả ô `chưa có`")
            kq["mau"], kq["phu"] = ma[0], ma[1:]
        elif k in ("chu", "chu:", "font", "phong"):
            kq["chu"] = None if than.lower() in TRONG else than
        elif k in ("logo", "logo:"):
            kq["logo"] = None if than.lower() in TRONG else than
        else:
            raise SaiDang(f"ô nhan_dien: mục lạ '{muc}' — chỉ có `màu #RRGGBB` · `chữ <tên phông>` · `logo <đường dẫn>`")
    if not kq["mau"]:
        raise SaiDang("ô nhan_dien đã điền nhưng thiếu mục `màu #RRGGBB` (màu chính là thứ máy so giữa web và ảnh)")
    return kq


def kiem_gia_tri(v):
    """Cho máy điền hồ sơ (khoi_tao.py dien / nap_du_lieu.py dien): list lỗi (rỗng = được)."""
    try:
        tach(v)
        return []
    except SaiDang as e:
        return [str(e)]


def khoi_prompt(ho_so=HO_SO):
    """Khối chữ dán vào prompt ảnh bìa/thumbnail ("" nếu chưa có nhận diện)."""
    try:
        nd = tach(doc_o(ho_so))
    except SaiDang:
        return ""
    if not nd:
        return ""
    L = ["NHẬN DIỆN THƯƠNG HIỆU (ô nhan_dien của hồ sơ — máy so màu sẽ đo ảnh)",
         f"- Màu chính: ĐÚNG mã {nd['mau'].upper()} — dùng cho mảng nền chữ / dải màu / khung, chiếm rõ một phần ảnh."
         " ⛔ đổi sang màu gần giống."]
    if nd["phu"]:
        L.append("- Màu phụ: " + ", ".join(x.upper() for x in nd["phu"]) + " (chỉ làm điểm nhấn).")
    if nd["chu"]:
        L.append(f"- Kiểu chữ: {nd['chu']} (đậm). Không có phông này thì chọn phông không chân, đủ dấu tiếng Việt, gần nhất.")
    if nd["logo"]:
        L.append(f"- Logo: tệp {nd['logo']} (đính kèm) — đặt góc, nhỏ, không méo, không đổi màu logo.")
    return "\n".join(L)


# ------------------------------------------------------------------ so màu
def mau_trong_css(chu):
    ra = [chuan_hex(x) for x in RE_HEX.findall(chu)]
    ra += [rgb_hex(*[min(255, int(x)) for x in m]) for m in RE_RGB.findall(chu)]
    return ra


def so_web(p, nd):
    with open(p, encoding="utf-8", errors="replace") as f:
        t = f.read()
    loi, ghi = [], []
    ds = mau_trong_css(t)
    n = ds.count(nd["mau"])
    if not n:
        khac = sorted({x for x in ds}, key=ds.count, reverse=True)[:4]
        loi.append(f"không có mã {nd['mau']} trong trang (màu trang dùng nhiều: {', '.join(khac) or 'không thấy mã màu'})")
    else:
        ghi.append(f"mã {nd['mau']} xuất hiện {n} lần")
    for ten, gt in RE_BIEN.findall(t):
        m = mau_trong_css(gt)
        if m and m[0] != nd["mau"]:
            loi.append(f"biến --{ten} = {m[0]} ≠ màu hồ sơ {nd['mau']}")
        elif m:
            ghi.append(f"--{ten} = {m[0]}")
    if nd["chu"]:
        fonts = " ".join(RE_FONT.findall(t))
        if bo_dau(nd["chu"]) not in bo_dau(fonts):
            loi.append(f"phông '{nd['chu']}' của hồ sơ không có trong font-family của trang")
        else:
            ghi.append(f"phông {nd['chu']}")
    return loi, ghi, (nd["mau"] if n else None)


def so_anh(p, nd, nguong):
    try:
        from PIL import Image
    except ImportError:
        raise SaiDang("thiếu Pillow — cài Pillow (Bản Trọn bộ: /cai-phu-thuoc; nơi khác: py -m pip install pillow), rồi chạy lại")
    im = Image.open(p).convert("RGB")
    im.thumbnail((480, 480))
    b = im.tobytes()
    px = list(zip(b[0::3], b[1::3], b[2::3]))
    r0, g0, b0 = hex_rgb(nd["mau"])
    gan = 0
    dem = {}
    for r, g, b in px:
        if ((r - r0) ** 2 + (g - g0) ** 2 + (b - b0) ** 2) ** 0.5 <= XA_TOI_DA:
            gan += 1
        mx, mn = max(r, g, b), min(r, g, b)
        if mx and (mx - mn) / mx > 0.25 and mx > 40:        # chỉ đếm điểm có màu (bỏ trắng/đen/xám) để in màu nổi
            q = (r // 16 * 16 + 8, g // 16 * 16 + 8, b // 16 * 16 + 8)
            dem[q] = dem.get(q, 0) + 1
    pt = 100.0 * gan / max(1, len(px))
    noi = rgb_hex(*max(dem, key=dem.get)) if dem else "không có màu nổi"
    if pt < nguong:
        return [f"chỉ {pt:.2f}% điểm ảnh sát {nd['mau']} (cần ≥ {nguong}%) — màu nổi nhất của ảnh ≈ {noi}"], [], None
    return [], [f"{pt:.1f}% điểm ảnh sát {nd['mau']} (màu nổi nhất ≈ {noi})"], nd["mau"]


def gom_tep(duong):
    ra = []
    for d in duong:
        if os.path.isdir(d):
            for g, ds, fs in os.walk(d):
                ds[:] = sorted(x for x in ds if not x.startswith((".", "__")))
                ra += [os.path.join(g, f) for f in sorted(fs)]
        elif os.path.isfile(d):
            ra.append(d)
    return [p for p in ra if p.lower().endswith(DUOI_WEB + DUOI_ANH)]


def lenh_so(a):
    if a.mau:
        if not RE_HEX.fullmatch(a.mau.strip()):
            print(f"HỎNG: --mau '{a.mau}' không phải mã #RRGGBB")
            return 2
        nd, nguon = {"mau": chuan_hex(a.mau.strip()), "phu": [], "chu": None, "logo": None}, "--mau"
    else:
        try:
            nd = tach(doc_o(a.ho_so))
        except SaiDang as e:
            print(f"HỎNG: {e} ({os.path.relpath(a.ho_so)})")
            return 2
        nguon = f"{os.path.relpath(a.ho_so)} ô {O}"
    if not nd:
        print(f"KHÔNG ÁP: hồ sơ chưa có nhận diện (ô {O} trống / `chưa có` / không có ô) — không có mã màu để so")
        return 0
    tep = gom_tep(a.duong)
    if a.chi_html:
        tep = [p for p in tep if p.lower().endswith(DUOI_WEB)]
    if a.chi_anh:
        tep = [p for p in tep if p.lower().endswith(DUOI_ANH)]
    web = [p for p in tep if p.lower().endswith(DUOI_WEB)]
    anh = [p for p in tep if p.lower().endswith(DUOI_ANH)]
    print(f"MÀU HỒ SƠ: {nd['mau']} (nguồn: {nguon})" + (f" · chữ: {nd['chu']}" if nd["chu"] else ""))
    if not tep:
        if a.khong_co_thi_bo_qua:
            print("KHÔNG ÁP: không có web/ảnh nào trong đường dẫn")
            return 0
        print("TRƯỢT: không có web (*.html) hay ảnh (*.png/*.jpg/*.webp) nào để so")
        return 1
    truot = 0
    thay = {}
    for p in tep:
        try:
            loi, ghi, m = so_web(p, nd) if p in web else so_anh(p, nd, a.nguong)
        except SaiDang as e:
            print(f"HỎNG: {e}")
            return 2
        except Exception as e:                       # ảnh hỏng / không mở được
            loi, ghi, m = [f"không đọc được tệp ({type(e).__name__}: {e})"], [], None
        loai = "web" if p in web else "ảnh"
        if loi:
            truot += 1
            print(f"  ✗ {loai} {os.path.relpath(p)}: " + " · ".join(loi))
        else:
            print(f"  ✓ {loai} {os.path.relpath(p)}: " + " · ".join(ghi))
            thay.setdefault(loai, []).append(m)
    if a.can_ca_hai and not (web and anh):
        truot += 1
        print(f"  ✗ --can-ca-hai: cần ít nhất một web VÀ một ảnh (có {len(web)} web, {len(anh)} ảnh)")
    if not truot:
        if web and anh:
            print(f"SO KHỚP: web và ảnh cùng mã {nd['mau']} ({len(web)} web · {len(anh)} ảnh)")
        print(f"ĐẠT: {len(tep)} tệp dùng đúng màu hồ sơ {nd['mau']}")
        return 0
    print(f"TRƯỢT: {truot}/{len(tep)} tệp lệch nhận diện hồ sơ (màu {nd['mau']}) — sửa theo dòng ✗ (sửa web/ảnh cho đúng hồ sơ, ⛔ sửa hồ sơ cho khớp bài)")
    return 1


def main():
    ap = argparse.ArgumentParser(description="Nhận diện thương hiệu (ô nhan_dien) + máy so mã màu web/ảnh")
    sub = ap.add_subparsers(dest="lenh", required=True)
    for ten in ("doc", "khoi-prompt", "so"):
        s = sub.add_parser(ten)
        s.add_argument("--ho-so", default=HO_SO)
        if ten == "so":
            s.add_argument("duong", nargs="+")
            s.add_argument("--mau", help="so với mã này thay vì hồ sơ (thử máy)")
            s.add_argument("--chi-html", action="store_true")
            s.add_argument("--chi-anh", action="store_true")
            s.add_argument("--can-ca-hai", action="store_true")
            s.add_argument("--khong-co-thi-bo-qua", action="store_true")
            s.add_argument("--nguong", type=float, default=1.5, help="%% điểm ảnh tối thiểu sát màu hồ sơ")
    a = ap.parse_args()
    if a.lenh == "so":
        return lenh_so(a)
    v = doc_o(a.ho_so)
    try:
        nd = tach(v)
    except SaiDang as e:
        print(f"SAI DẠNG: {e}")
        return 1
    if a.lenh == "khoi-prompt":
        print(khoi_prompt(a.ho_so) or f"(hồ sơ chưa có nhận diện — ô {O}: {v or 'không có'})")
        return 0
    if not nd:
        print(f"ô {O}: {v if v is not None else '(hồ sơ không có ô này)'} — chưa có nhận diện, máy so màu in KHÔNG ÁP")
        return 0
    print(f"màu chính: {nd['mau']}" + (f" · phụ: {', '.join(nd['phu'])}" if nd["phu"] else ""))
    print(f"chữ: {nd['chu'] or 'chưa có'} · logo: {nd['logo'] or 'chưa có'}")
    if nd["logo"] and not os.path.isfile(os.path.join(GOC, nd["logo"])):
        print(f"⚠️ logo '{nd['logo']}' không có trong khung (đường dẫn tính từ gốc khung)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cham_anh.py — CHẤM ẢNH CHỤP THẬT của chủ shop trước khi ghép bộ ảnh sàn (phòng Shop trên sàn).

Mỗi ảnh ra một trong ba mức: `dùng được` · `sửa nhẹ` (máy tự sửa: cân trắng, nâng sáng có giới hạn, nắn nghiêng < 8°,
xoay theo EXIF) · `chụp lại` (mờ, quá nhỏ, lóa trên sản phẩm, tối quá mức sửa). Nguyên tắc: **sửa được thì sửa, nhưng không
làm sản phẩm khác đi** — ⛔ làm nét bằng AI, ⛔ đổi màu sản phẩm, ⛔ vẽ lại chi tiết.
Máy còn thử TÁCH NỀN khi ảnh chụp trên nền trơn (tờ giấy, tấm vải trơn): ra mặt nạ sản phẩm + độ tin. Nền bừa ⇒ không tách,
ảnh chỉ dùng cho khuôn "ảnh thật + dải chữ" — bìa nền trơn (TikTok) phải chụp lại.

Cần Pillow + numpy (thiếu ⇒ máy in một cách cài — KIEM-MAY.bat in đúng dòng đó —, mã 2 — hai gói nhỏ, không cần trình duyệt hay GPU). Không gọi mạng, không AI.

Lệnh (gốc khung):
  py -B phong/shop-san/cong-cu/cham_anh.py <ảnh|thư mục> … [--ra <thư mục>]
      In bảng chấm. --ra ⇒ ghi `bang-cham-anh.json` + `chup-lai.md` (tờ chụp lại cho chủ shop) vào thư mục đó
      (thư mục phải nằm trong `_tam/` hoặc `dieu-phoi/giao-viec/<MÃ>/ra/`).
Mã thoát: 0 không ảnh nào phải chụp lại · 1 có ảnh phải chụp lại · 2 gọi sai / thiếu Pillow / không có ảnh.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402

try:
    import numpy as np
    from PIL import Image, ImageChops, ImageFilter, ImageOps, ImageStat
except ImportError:  # pragma: no cover
    Image = None

DUOI_ANH = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic", ".heif")
DUOI_HEIC = (".heic", ".heif")
CANH_PHAN_TICH = 1200          # px — ảnh thu về cỡ này để đo/tách nền (đủ chi tiết, chạy nhanh)
CANH_TOI_THIEU_DUNG = 1000     # dưới mức này: chỉ dùng ở ô nhỏ (lưới), không làm bìa
SANG_TOI = 0.35                # độ sáng trung bình < 35% ⇒ tối
NGUONG_NET = 12.0              # độ gắt cạnh (phân vị 99,5 ảnh dò cạnh, ảnh thu về CANH_PHAN_TICH) dưới mức này ⇒ mờ
NGUONG_LOA = 0.03              # > 3% điểm ảnh sản phẩm cháy sáng (≥ 253) ⇒ lóa
SP_TRANG = 215                 # (vòng 17) sản phẩm trắng (độ sáng giữa ≥ 215): điểm cháy là màu thật của hàng, không phải lóa
NGUONG_TRANG_CHAY = 0.35       # … chỉ báo khi > 35% sản phẩm cháy hẳn (mất vân vải / chi tiết)
NGHIENG_SUA = 8.0              # độ — lệch < 8° thì máy nắn; lớn hơn coi là chụp nghiêng chủ ý


def can_pillow():
    if Image is None:
        print(f"HỎNG: thiếu Pillow hoặc numpy — cài một lần: `{C.cach_cai_anh()}` rồi chạy lại.")
        sys.exit(C.MA_HONG)


class AnhKhongDoc(Exception):
    """Tệp ảnh máy không đọc được (HEIC chưa có bộ đọc, tệp hỏng) — câu lý do kèm cách đổi."""


CACH_DOI_HEIC = ("ảnh HEIC (mặc định của iPhone) — máy chưa đọc được. Đổi sang JPG một trong hai cách: trên iPhone vào Cài đặt › "
                 "Camera › Định dạng › chọn **Tương thích nhất** rồi chụp lại; hoặc trên Windows mở ảnh bằng Photos › ⋯ › "
                 "Lưu dưới dạng › JPG, thả tệp .jpg vào cùng thư mục (không cần chụp lại). Bản Trọn bộ: cài món `pip-pi-heif` là máy "
                 "đọc thẳng HEIC")


def mo_anh(p):
    if p.lower().endswith(DUOI_HEIC):
        try:
            import pi_heif   # gói tuỳ chọn (món pip-pi-heif, chỉ đọc HEIC); có thì đọc được ảnh iPhone thẳng
            pi_heif.register_heif_opener()
        except Exception:
            raise AnhKhongDoc(CACH_DOI_HEIC)
    try:
        im = Image.open(p)
    except Exception as e:
        raise AnhKhongDoc(f"không mở được ảnh ({type(e).__name__}) — tệp hỏng hoặc không phải ảnh; xuất lại ảnh dạng JPG")
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"):
        nen = Image.new("RGB", im.size, (255, 255, 255))
        im = im.convert("RGBA")
        nen.paste(im, (0, 0), im)
        return nen
    return im.convert("RGB")


def thu_nho(im, canh=CANH_PHAN_TICH):
    s = canh / max(im.size)
    if s >= 1:
        return im.copy(), 1.0
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS), s


def _vanh(im, ty_le=0.03):
    """Ảnh con: vành ngoài (4 dải mép)."""
    w, h = im.size
    d = max(2, int(min(w, h) * ty_le))
    return [im.crop((0, 0, w, d)), im.crop((0, h - d, w, h)), im.crop((0, 0, d, h)), im.crop((w - d, 0, w, h))]


def _nen_phang(a, ty_le=0.03):
    """Mặt nền màu (mỗi kênh là đa thức bậc hai theo x, y) khớp theo vành ảnh — ánh sáng cửa sổ làm nền sáng dần, đèn rọi giữa
    làm nền tối bốn góc (vòng 17: ảnh món trắng trên nền xám tối, mặt phẳng bậc một không khớp ⇒ "chạm mép"). Khớp ba lần,
    mỗi lần bỏ 20% điểm lệch nhất (sản phẩm chạm mép, góc bóng). Trả (ảnh nền đã khớp, độ lệch còn lại, màu nền giữa ảnh)."""
    h, w, _ = a.shape
    d = max(2, int(min(w, h) * ty_le))
    vanh = np.zeros((h, w), bool)
    vanh[:d, :] = vanh[-d:, :] = vanh[:, :d] = vanh[:, -d:] = True
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx /= w
    yy /= h

    def thiet(x, y):
        return np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], 1)
    A = thiet(xx[vanh], yy[vanh])
    du = thiet(xx.ravel(), yy.ravel())
    nen = np.zeros_like(a)
    lech = 0.0
    for k in range(3):
        v = a[..., k][vanh]
        he, *_ = np.linalg.lstsq(A, v, rcond=None)
        giu = np.ones(len(v), bool)
        for _ in range(2):
            con = np.abs(A @ he - v)
            giu = con <= max(float(np.percentile(con, 80)), 1.0)
            he, *_ = np.linalg.lstsq(A[giu], v[giu], rcond=None)
        nen[..., k] = (du @ he).reshape(h, w)
        lech = max(lech, float(np.std(v[giu] - A[giu] @ he)))
    giua = tuple(int(round(float(x))) for x in nen[h // 2, w // 2])
    return nen, lech, giua


def mau_nen(im):
    """(màu nền giữa ảnh, độ lệch còn lại sau khi khớp mặt nền) — độ lệch lớn = nền bừa."""
    a = np.asarray(thu_nho(im, 400)[0], dtype=np.float32)
    _, lech, giua = _nen_phang(a)
    return giua, lech


def _otsu(v):
    """Ngưỡng Otsu trên mảng 0–255 (tách hai đám: nền gần 0, sản phẩm xa nền)."""
    h, _ = np.histogram(np.clip(v, 0, 255), bins=256, range=(0, 256))
    p = h.astype(np.float64) / max(1, h.sum())
    w0 = np.cumsum(p)
    mu = np.cumsum(p * np.arange(256))
    mt = mu[-1]
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (mt * w0 - mu) ** 2 / (w0 * (1 - w0))
    s = np.nan_to_num(s)
    return float(np.argmax(s))


def _nhan(b):
    """Gán nhãn thành phần liên thông (4 hướng) trên mảng bool nhỏ. Trả (nhãn int32, [số điểm mỗi nhãn], [chạm mép?])."""
    h, w = b.shape
    nhan = np.zeros((h, w), np.int32)
    co, cham = [0], [False]
    so = 0
    for y in range(h):
        hang = b[y]
        for x in np.nonzero(hang & (nhan[y] == 0))[0]:
            if nhan[y, x]:
                continue
            so += 1
            dq = [(y, int(x))]
            nhan[y, x] = so
            n, mep = 0, False
            while dq:
                cy, cx = dq.pop()
                n += 1
                if cy in (0, h - 1) or cx in (0, w - 1):
                    mep = True
                for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                    if 0 <= ny < h and 0 <= nx < w and b[ny, nx] and not nhan[ny, nx]:
                        nhan[ny, nx] = so
                        dq.append((ny, nx))
            co.append(n)
            cham.append(mep)
    return nhan, co, cham


def _lap_lo(b):
    """Lấp lỗ: vùng nền không thông ra mép ảnh là lỗ bên trong sản phẩm. Gán nhãn trên ảnh thu ≤ 360 px rồi phóng lại."""
    h, w = b.shape
    k = max(1, int(np.ceil(max(h, w) / 360)))
    nen = ~b[::k, ::k]
    nhan, co, cham = _nhan(nen)
    lo = np.array([not c for c in cham]) & (np.arange(len(co)) > 0)
    lon = np.repeat(np.repeat(lo[nhan], k, axis=0), k, axis=1)[:h, :w]
    return b | (lon & ~b)


def _dem_manh(mask, nguong=0.04):
    """Số mảnh sản phẩm lớn (≥ nguong diện tích mặt nạ)."""
    s = 200 / max(mask.size)
    nho = np.asarray(mask.resize((max(1, int(mask.width * s)), max(1, int(mask.height * s))))) > 127
    tong = int(nho.sum())
    if not tong:
        return 0
    _, co, _ = _nhan(nho)
    return sum(1 for n in co[1:] if n >= nguong * tong)


def _ket_qua_rong(giua):
    return {"mask": None, "tin_cay": 0.0, "ly_do": "", "nen": "#%02x%02x%02x" % tuple(max(0, min(255, x)) for x in giua),
            "hop": None, "dien_tich": 0.0, "so_manh": 0, "cach": "", "nen_tron": False, "lech_nen": 0.0}


def _tach_theo_mau(im):
    """Tách nền theo màu nền trơn (không cần thư viện ngoài Pillow + numpy)."""
    nho, s = thu_nho(im)
    a = np.asarray(nho.filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float32)
    nen, lech, giua = _nen_phang(a)
    kq = _ket_qua_rong(giua)
    kq["cach"] = "màu nền"
    kq["lech_nen"] = round(lech, 1)
    if lech > 9:
        kq["ly_do"] = f"nền không trơn (độ lệch màu vành ảnh {lech:.0f} sau khi trừ ánh sáng) — không tách nền"
        return kq, s
    kq["nen_tron"] = True
    chen = np.abs(a - nen).max(axis=2)
    ti = a / np.maximum(nen, 1.0)
    # bóng đổ: tối hơn nền ở cả ba kênh, tỉ lệ gần nhau (bóng trên nền ấm hơi ngả màu ⇒ cho lệch tới 0,08), tối ≤ 32%
    bong = (ti.max(axis=2) < 0.985) & (ti.max(axis=2) - ti.min(axis=2) < 0.08) & (ti.mean(axis=2) > 0.68)
    goc = max(7.0, 3.5 * lech)
    ot = _otsu(chen)
    manh_ = chen > max(goc * 1.6, ot)                  # chắc chắn khác nền
    yeu = chen > max(goc, 0.45 * ot)                    # có thể là sản phẩm — chỉ giữ phần nối với điểm chắc chắn
    loi = manh_ & ~bong
    # (vòng 17) bóng chỉ bỏ khi nằm NGOÀI bề ngang sản phẩm của chính hàng đó: bóng tường cạnh váy, bóng đổ dưới đáy cốc ⇒ bỏ;
    # phần sáng cùng tông nền NẰM GIỮA hai mép sản phẩm (miệng cốc mộc, nắp trắng) ⇒ giữ — ⛔ gọt mất chi tiết sản phẩm.
    h, w = loi.shape
    trong = np.zeros_like(loi)
    for y in range(h):
        xs = np.nonzero(loi[y])[0]
        if len(xs) >= 2:
            trong[y, xs[0]:xs[-1] + 1] = True
    sp = yeu & (~bong | trong)
    # gán nhãn trên ảnh thu về ≤ 360 px (nhanh), rồi chọn lại ở cỡ phân tích: giữ thành phần có điểm chắc chắn, đủ lớn
    k_ = max(1, int(np.ceil(max(h, w) / 360)))
    nho_sp = sp[::k_, ::k_]
    nhan, co, _ = _nhan(nho_sp)
    nho_manh = (manh_ & sp)[::k_, ::k_]
    co_manh = np.bincount(nhan[nho_manh].ravel(), minlength=len(co)) if nho_manh.any() else np.zeros(len(co), int)
    giu = np.zeros(len(co), bool)
    for i in range(1, len(co)):
        if co_manh[i] > 0 and co[i] >= 0.004 * nho_sp.size:
            giu[i] = True
    lon = np.repeat(np.repeat(giu[nhan], k_, axis=0), k_, axis=1)[:h, :w]
    lon = np.asarray(Image.fromarray((lon * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * k_ + 1))) > 127
    sp = sp & lon
    m = Image.fromarray((sp * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))       # đóng khe
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))       # bỏ hạt nhiễu
    mask = Image.fromarray((_lap_lo(np.asarray(m) > 127) * 255).astype(np.uint8))   # lỗ bên trong (chữ, nhãn) thuộc sản phẩm
    return kq, s, mask


NEN_GAN_TRON = 5      # độ lệch màu vành ảnh (sau khi trừ ánh sáng) dưới mức này = nền thật sự một màu (giấy, phông đen)
VIEN_NHAM = 12        # chu vi² / (4π · diện tích): vật tròn ≈ 1, cốc / chai ≈ 2–5; mặt nạ rách trên nền vân ≥ 20


def _vien_nham(mask):
    import numpy as np
    m = mask.copy()
    m.thumbnail((360, 360))
    b = np.asarray(m) > 127
    a = int(b.sum())
    if not a:
        return 0.0
    chu_vi = int((b[1:, :] != b[:-1, :]).sum() + (b[:, 1:] != b[:, :-1]).sum())
    return chu_vi * chu_vi / (4 * 3.14159 * a)


def _toi_tren_toi(kq, mask, im):
    """Nền tối (độ sáng < 45) mà ¼ điểm ảnh sản phẩm đã tách cũng tối (< 60) ⇒ phần tối còn lại của sản phẩm lẫn vào nền."""
    import numpy as np
    try:
        h = (kq.get("nen") or "#ffffff").lstrip("#")
        nen = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except (ValueError, IndexError):
        return False
    if 0.299 * nen[0] + 0.587 * nen[1] + 0.114 * nen[2] >= 45:
        return False
    g = np.asarray(im.convert("L").resize(mask.size), dtype=np.float32)
    m = np.asarray(mask) > 127
    return bool(m.any()) and float(np.percentile(g[m], 25)) < 60


def _danh_gia(kq, mask, im, s):
    """Độ tin + hộp + số mảnh cho một mặt nạ (cỡ ảnh nhỏ), rồi phóng mặt nạ về cỡ ảnh gốc."""
    hop = mask.getbbox()
    if not hop:
        kq["ly_do"] = "không thấy sản phẩm khác nền"
        return kq
    dien = ImageStat.Stat(mask).mean[0] / 255.0
    o_vanh = sum(ImageStat.Stat(v).mean[0] for v in _vanh(mask, 0.01)) / 4 / 255.0
    so_manh = _dem_manh(mask)
    tin = 1.0
    ly = []
    if o_vanh > 0.02:
        tin -= 0.5
        ly.append("sản phẩm chạm mép ảnh hoặc nền loang tới mép")
    if dien < 0.02:
        tin -= 0.6
        ly.append("sản phẩm quá nhỏ trong khung")
    if dien > 0.85:
        tin -= 0.6
        ly.append("gần cả ảnh là sản phẩm — có thể nền không tách được")
    if so_manh > 1:
        tin -= 0.45
        ly.append(f"mặt nạ rời {so_manh} mảnh — nhiều món (trải phẳng) hoặc tách sót phần sản phẩm cùng màu nền")
    if kq.get("cach") != "mô hình" and _toi_tren_toi(kq, mask, im):
        # (vòng 17) đèn chùm / đồ da đen trên phông đen: phần tối của sản phẩm lẫn vào nền ⇒ mặt nạ theo màu mất nửa sản phẩm
        tin -= 0.6
        ly.append("sản phẩm có nhiều phần tối trên nền tối — tách theo màu sẽ mất phần tối, máy không cắt sản phẩm")
    if kq.get("cach") != "mô hình" and kq.get("lech_nen", 0) > NEN_GAN_TRON and _vien_nham(mask) > VIEN_NHAM:
        # (vòng 17) nền có vân (bản đồ, gỗ, vải) mà độ lệch màu vẫn dưới ngưỡng ⇒ mặt nạ theo màu ra viền rách: không tin
        tin -= 0.6
        ly.append("nền có vân — viền tách theo màu bị rách, không dùng ảnh tách")
    kq["tin_cay"] = round(max(0.0, tin), 2)
    kq["ly_do"] = "; ".join(ly) or "tách nền ổn"
    kq["so_manh"] = so_manh
    kq["cham_mep"] = o_vanh > 0.02
    lon = mask.resize(im.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(max(1, int(1.0 / s)) if s < 1 else 1))
    kq["mask"] = lon
    kq["hop"] = lon.point(lambda v: 255 if v > 127 else 0).getbbox()   # hộp theo ngưỡng 50% — viền mờ không kéo dài hộp
    kq["dien_tich"] = round(dien, 4)
    return kq


def tach_nen(im, dung_mo_hinh=True):
    """Mặt nạ sản phẩm. Trả dict: mask (L, cỡ ảnh gốc, 255 = sản phẩm) | None, tin_cay 0–1, ly_do, nen, hop, so_manh,
    cach (`mô hình` | `màu nền`), nen_tron (nền một màu?).
    Có bộ tách nền mô hình trên máy (`tach_nen_ai.py`, Bản Trọn bộ) ⇒ dùng nó trước — tách được cả nền bừa; không có ⇒ chỉ tách
    nền trơn theo màu. ⛔ máy tự tải mô hình ở đây."""
    kq_mau = _tach_theo_mau(im)
    kq, s = kq_mau[0], kq_mau[1]
    AI = _ai() if dung_mo_hinh else None
    m = None
    if AI is not None:
        try:
            m = AI.mat_na(im)
        except Exception as e:  # mô hình hỏng giữa chừng ⇒ lùi về tách theo màu, ghi lý do
            m = None
            kq["ly_do_mo_hinh"] = f"bộ tách nền mô hình lỗi: {e}"
    if len(kq_mau) == 3 and kq.get("lech_nen", 99) <= NEN_GAN_TRON:
        # nền THẬT SỰ một màu (phông đen, tờ giấy): mặt nạ theo màu giữ được cả phần trong suốt / mảnh (pha lê, dây)
        # mà mô hình hay làm nhoè ⇒ tin được thì dùng luôn
        k1 = _danh_gia(dict(kq), kq_mau[2], im, s)
        if m is not None and k1.get("mask") is not None:
            # có mô hình ⇒ đối chiếu: hai cách tách lệch nhau nhiều (sản phẩm tối trên phông tối…) ⇒ không cắt
            import numpy as np
            a1 = np.asarray(k1["mask"].resize((256, 256))) > 127
            a2 = np.asarray(m.resize((256, 256))) > 127
            iou = int((a1 & a2).sum()) / (int((a1 | a2).sum()) or 1)
            k1["khop_hai_cach"] = round(iou, 2)
            if iou < 0.6:
                k1["tin_cay"] = min(k1["tin_cay"], 0.4)
                k1["ly_do"] = (f"tách theo màu và tách bằng mô hình lệch nhau (trùng {iou:.0%}) — sản phẩm cùng tông "
                               "với nền, máy không cắt sản phẩm ra khỏi ảnh")
                return k1
        if k1["tin_cay"] >= 0.75:
            return k1
    if AI is not None:
        if m is not None:
            nho, s2 = thu_nho(im)
            mm = m.resize(nho.size, Image.LANCZOS).point(lambda v: 255 if v > 127 else 0)
            mm = mm.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
            k2 = _ket_qua_rong((0, 0, 0))
            k2.update({"nen": kq["nen"], "nen_tron": kq["nen_tron"], "lech_nen": kq["lech_nen"], "cach": "mô hình"})
            k2 = _danh_gia(k2, mm, im, s2)
            if k2["mask"] is not None:
                k2["mask"] = m.point(lambda v: v)          # mặt nạ mềm của mô hình (viền tóc, viền vải mịn hơn)
                return k2
    if len(kq_mau) == 2:
        return kq
    return _danh_gia(kq, kq_mau[2], im, s)


_AI = []


def _ai():
    """Module tach_nen_ai nếu gói có VÀ dùng được (thư viện + tệp mô hình đã tải), không thì None."""
    if not _AI:
        try:
            import tach_nen_ai as T
            _AI.append(T if T.co_san()[0] else None)
        except Exception:
            _AI.append(None)
    return _AI[0]


def goc_truc(mask):
    """Góc trục chính của mặt nạ (độ, 0 = đứng thẳng) + độ dài/rộng — dùng để nắn sản phẩm dạng thuôn hơi nghiêng."""
    nho = mask.resize((max(1, mask.width * 240 // max(mask.size)), max(1, mask.height * 240 // max(mask.size))))
    w, h = nho.size
    px = nho.load()
    n = sx = sy = 0.0
    pts = []
    for yy in range(h):
        for xx in range(w):
            if px[xx, yy] > 127:
                pts.append((xx, yy))
    if len(pts) < 30:
        return 0.0, 1.0
    n = len(pts)
    sx = sum(p[0] for p in pts) / n
    sy = sum(p[1] for p in pts) / n
    cxx = sum((p[0] - sx) ** 2 for p in pts) / n
    cyy = sum((p[1] - sy) ** 2 for p in pts) / n
    cxy = sum((p[0] - sx) * (p[1] - sy) for p in pts) / n
    import math
    goc = 0.5 * math.degrees(math.atan2(2 * cxy, cxx - cyy))        # trục so với phương ngang
    lech = goc - 90 if goc > 0 else goc + 90                        # so với phương đứng
    l1 = (cxx + cyy) / 2 + math.sqrt(((cxx - cyy) / 2) ** 2 + cxy ** 2)
    l2 = (cxx + cyy) / 2 - math.sqrt(((cxx - cyy) / 2) ** 2 + cxy ** 2)
    return lech, (math.sqrt(l1 / l2) if l2 > 0 else 99.0)


def do_net(im):
    """Độ gắt của cạnh: phân vị 99,5 của ảnh dò cạnh (ảnh thu về 1200 px). Ảnh mờ/rung không còn cạnh gắt nào."""
    nho, _ = thu_nho(im)
    h = nho.convert("L").filter(ImageFilter.FIND_EDGES).histogram()
    tong, cong = sum(h), 0
    for v, c in enumerate(h):
        cong += c
        if cong >= tong * 0.995:
            return float(v)
    return 255.0


def cham(p, tach=True, im=None, tn=None):
    """Chấm một ảnh. Trả dict (không giữ ảnh). im/tn: ảnh đã mở + kết quả tach_nen sẵn có (khỏi làm hai lần)."""
    if im is None:
        try:
            im = mo_anh(p)
        except AnhKhongDoc as e:
            return {"tep": p, "cao": 0, "rong": 0, "muc": "chụp lại", "loi": [str(e)], "sua": [], "tach": None,
                    "khong_lam_bia": "máy không đọc được tệp", "do_sang": 0, "do_net": 0, "khong_doc": True}
    w, h = im.size
    kq = {"tep": p, "cao": h, "rong": w, "muc": "dùng được", "loi": [], "sua": [], "tach": None, "khong_lam_bia": ""}
    sang = ImageStat.Stat(im.convert("L")).mean[0] / 255.0
    net = do_net(im)
    kq["do_sang"] = round(sang, 3)
    kq["do_net"] = round(net, 1)
    tn = tn if tn is not None else tach_nen(im) if tach else {"mask": None, "tin_cay": 0.0, "ly_do": "không thử", "nen": None, "hop": None, "dien_tich": 0,
                                    "so_manh": 0}
    kq["tach"] = {k: v for k, v in tn.items() if k != "mask"}
    if min(w, h) < CANH_TOI_THIEU_DUNG:
        kq["loi"].append(f"ảnh nhỏ ({w}×{h}) — chỉ dùng ô nhỏ, không làm bìa hay ảnh cận")
        kq["muc"] = "chụp lại"
    if net < NGUONG_NET:
        kq["loi"].append(f"ảnh mờ/rung (độ nét {net:.1f} < {NGUONG_NET}) — máy không làm nét (dễ bịa chi tiết)")
        kq["muc"] = "chụp lại"
    if sang < SANG_TOI:
        if sang < 0.18:
            kq["loi"].append(f"tối quá (độ sáng {sang:.0%}) — nâng sáng sẽ bệt nhiễu")
            kq["muc"] = "chụp lại"
        else:
            kq["sua"].append(f"nâng sáng (độ sáng {sang:.0%})")
    if tn["mask"] is not None:
        mk = tn["mask"]
        nen = tn["nen"]
        r, g, b = int(nen[1:3], 16), int(nen[3:5], 16), int(nen[5:7], 16)
        if tn.get("nen_tron") and abs(r - b) > 10 and max(r, g, b) > 150:
            kq["sua"].append(f"cân trắng theo nền (nền {nen} ám {'vàng' if r > b else 'xanh'})")
        if tn["so_manh"] == 1:   # một sản phẩm: đo lóa + trục (nhiều món thì giấy trắng, tờ hướng dẫn làm đo sai)
            a = np.asarray(thu_nho(im)[0], dtype=np.uint8)
            m2 = np.asarray(mk.resize((a.shape[1], a.shape[0]))) > 127
            chay = (a.min(axis=2) >= 253) & m2
            ti_chay = float(chay.sum()) / max(1, int(m2.sum()))
            kq["loa"] = round(ti_chay, 4)
            sang_sp = float(np.median(a.mean(axis=2)[m2])) if m2.any() else 0.0
            kq["sang_sp"] = round(sang_sp, 1)
            if sang_sp >= SP_TRANG:
                # (vòng 17, V6) áo trắng, cốc sứ trắng: điểm sáng gần 255 là màu thật của hàng ⇒ ⛔ đánh "lóa" oan
                if ti_chay > NGUONG_TRANG_CHAY:
                    kq["loi"].append(f"sản phẩm trắng bị cháy sáng {ti_chay:.0%} — mất vân, mất chi tiết; giảm sáng (chạm giữ "
                                     "màn hình, kéo mặt trời xuống) hoặc chụp chỗ ánh sáng tán")
                    kq["muc"] = "chụp lại"
            elif ti_chay > NGUONG_LOA:
                kq["loi"].append(f"lóa trên sản phẩm ({ti_chay:.0%} điểm cháy sáng) — đổi góc hoặc dùng ánh sáng tán")
                kq["muc"] = "chụp lại"
            lech, dai = goc_truc(mk)
            kq["goc_lech"] = round(lech, 1)
            if dai > 1.8 and 2.0 <= abs(lech) < NGHIENG_SUA and tn.get("nen_tron") and tn["tin_cay"] >= 0.75 \
                    and not tn.get("cham_mep") and tn.get("lech_nen", 99) <= NEN_GAN_TRON:
                # (vòng 17) chỉ nắn khi mặt nạ tin được và không chạm mép — bình hoa chạm mép đáy từng bị xoay oan, lộ góc nền
                kq["sua"].append(f"nắn nghiêng {lech:+.1f}°")
            elif dai > 1.8 and abs(lech) >= NGHIENG_SUA:
                kq["khong_lam_bia"] = (f"sản phẩm nghiêng {lech:+.0f}° — bìa cần mặt trước đứng thẳng "
                                       "(chụp nghiêng chủ ý thì dùng làm ảnh phụ)")
        elif tn["so_manh"] > 1:
            kq["khong_lam_bia"] = f"ảnh có {tn['so_manh']} món rời — dùng cho tấm trải phẳng / trong hộp, không làm bìa"
    elif kq["tach"] and kq["tach"]["ly_do"].startswith("nền không trơn"):
        kq["khong_lam_bia"] = "nền không trơn — dùng cho ảnh bối cảnh; bìa nền trơn (TikTok) cần ảnh chụp trên tờ giấy/vải trơn"
    if kq["muc"] == "dùng được" and kq["sua"]:
        kq["muc"] = "sửa nhẹ"
    return kq


def sua(im, kq, mask=None):
    """Sửa nhẹ theo bảng chấm (thứ tự cố định: cân trắng → sáng → nắn). Trả (ảnh, mask, [bước đã làm])."""
    da = []
    for s in kq.get("sua", []):
        if s.startswith("cân trắng") and kq["tach"] and kq["tach"].get("nen"):
            nen = kq["tach"]["nen"]
            r, g, b = int(nen[1:3], 16), int(nen[3:5], 16), int(nen[5:7], 16)
            m = max(r, g, b)
            kenh = [c.point(lambda v, k=m / max(1, x): min(255, int(v * k))) for c, x in zip(im.split(), (r, g, b))]
            im = Image.merge("RGB", kenh)
            da.append(f"cân trắng theo nền {nen}")
        elif s.startswith("nâng sáng"):
            sang = kq.get("do_sang", 0.5)
            gm = max(0.55, min(1.0, 0.45 / max(0.05, sang) * 0.6))
            im = im.point(lambda v, g_=gm: int(255 * ((v / 255.0) ** g_)))
            da.append(f"nâng sáng gamma {gm:.2f} (có giới hạn)")
        elif s.startswith("nắn nghiêng"):
            goc = kq.get("goc_lech", 0)
            nen = kq["tach"]["nen"] if kq.get("tach") else "#ffffff"
            fill = tuple(int(nen[i:i + 2], 16) for i in (1, 3, 5))
            im = im.rotate(goc, resample=Image.BICUBIC, fillcolor=fill)
            if mask is not None:
                mask = mask.rotate(goc, resample=Image.BICUBIC, fillcolor=0)
            da.append(f"nắn {goc:+.1f}°")
    return im, mask, da


def tim_anh(cac):
    ra = []
    for x in cac:
        if os.path.isdir(x):
            for t in sorted(os.listdir(x)):
                if t.lower().endswith(DUOI_ANH) and not t.startswith("."):
                    ra.append(os.path.join(x, t))
        elif x.lower().endswith(DUOI_ANH) and os.path.isfile(x):
            ra.append(x)
    return ra


def to_chup_lai(bang, them=None):
    """Tờ việc chụp lại cho chủ shop. them: [(tệp hoặc tấm, lý do)] — tấm máy KHÔNG dựng được vì ảnh (vd bìa TikTok cần nền
    trơn) ⇒ phải nằm ở đây; (vòng 17, V13) máy in ✗ về ảnh nào thì tờ này phải có dòng đó, ⛔ ghi "không có ảnh nào"."""
    dong = ["# Ảnh cần chụp lại", "", "Máy chấm ảnh chụp của bạn trước khi ghép bộ ảnh sàn. Ảnh dưới đây máy **không sửa được mà "
            "không làm sản phẩm khác đi** (hoặc không đọc được) — chụp lại / đổi định dạng giúp nhé.", ""]
    can = [k for k in bang if k["muc"] == "chụp lại"]
    them = list(them or [])
    if not can and not them:
        dong.append("Không có ảnh nào phải chụp lại.")
    for k in can:
        dong.append(f"- **{os.path.basename(k['tep'])}**: " + "; ".join(k["loi"]))
    if them:
        dong += ["", "## Tấm máy chưa dựng được vì ảnh", ""]
        dong += [f"- **{t}**: {l}" for t, l in them]
    dong += ["", "## Cách chụp (điện thoại là đủ)",
             "- Ánh sáng cửa sổ buổi sáng 8–10 giờ hoặc chiều 15–17 giờ; không chụp ngược sáng.",
             "- Nền trơn: một tờ giấy A3 trắng hoặc tấm vải trơn, đặt sản phẩm ở giữa, chừa khoảng trống quanh sản phẩm.",
             "- Bật lưới máy ảnh để giữ máy thẳng; chụp ngang tầm sản phẩm; chạm màn hình vào sản phẩm để lấy nét.",
             "- Mỗi sản phẩm 5 tấm: mặt trước · mặt sau · nghiêng 45° · cầm trên tay · cận chất liệu. Nhiều món thì thêm 1 tấm trải phẳng chụp từ trên xuống.",
             "- iPhone: Cài đặt › Camera › Định dạng › **Tương thích nhất** để ảnh ra JPG (máy chỉ đọc HEIC khi đã cài thêm gói `pi-heif`).",
             "- Video (nếu muốn có video bán hàng): 3–5 clip quay dọc, mỗi clip 5–10 giây, máy để yên: đang dùng, mở hộp, xoay chậm sản phẩm."]
    return "\n".join(dong) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Chấm ảnh chụp sản phẩm trước khi ghép bộ ảnh sàn")
    ap.add_argument("anh", nargs="+")
    ap.add_argument("--ra")
    a = ap.parse_args()
    can_pillow()
    ds = tim_anh(a.anh)
    if not ds:
        print("HỎNG: không có ảnh (.jpg .png .webp) trong đường dẫn đã cho")
        return C.MA_HONG
    if a.ra:
        ld = C.kiem_thu_muc_ra(a.ra)
        if ld:
            print("HỎNG: --ra", ld)
            return C.MA_HONG
    bang = [cham(p) for p in ds]
    for k in bang:
        print(f"{k['muc']:10} {os.path.basename(k['tep']):28} {k['rong']}×{k['cao']} sáng {k['do_sang']:.0%} nét {k['do_net']:.0f}"
              f" · tách nền: {k['tach']['tin_cay'] if k['tach'] else '-'} ({k['tach']['ly_do'] if k['tach'] else ''})"
              + ("".join(f"\n    ✗ {x}" for x in k["loi"])) + ("".join(f"\n    ~ {x}" for x in k["sua"]))
              + (f"\n    · {k['khong_lam_bia']}" if k.get("khong_lam_bia") else ""))
    if a.ra:
        for ten, chu in (("bang-cham-anh.json", json.dumps(bang, ensure_ascii=False, indent=1)), ("chup-lai.md", to_chup_lai(bang))):
            ld = C.ghi_tep(os.path.join(a.ra, ten), chu)
            if ld:
                print("HỎNG:", ld)
                return C.MA_HONG
        print(f"đã ghi bang-cham-anh.json + chup-lai.md vào {a.ra}")
    n = sum(1 for k in bang if k["muc"] == "chụp lại")
    print(("ĐẠT" if not n else "TRƯỢT") + f" — {len(bang)} ảnh · chụp lại {n} · sửa nhẹ {sum(1 for k in bang if k['muc'] == 'sửa nhẹ')}")
    return C.MA_TRUOT if n else C.MA_DAT


if __name__ == "__main__":
    sys.exit(main())

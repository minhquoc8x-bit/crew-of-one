#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ghep_anh.py — GHÉP BỘ ẢNH SÀN từ ảnh chụp thật của chủ shop (phòng Shop trên sàn). Ra ảnh PNG thành phẩm, không dừng ở prompt.

Mỗi sản phẩm ra hai bộ: `shopee/` và `tiktok/` (tấm 01 là bìa; bìa TikTok: nền một màu, 0 chữ, 0 logo; tấm phụ dùng chung).
Chữ Việt do MÁY vẽ bằng phông thật đóng kèm (`phong-chu/`, ⛔ để AI vẽ chữ). Màu + phông lấy từ ô `nhan_dien` của hồ sơ.

**Sản phẩm là nhân vật chính** (vòng 17): chữ, dải màu, thẻ, vòng phóng ⛔ đè lên sản phẩm; sản phẩm ⛔ bị cắt cụt (trừ tấm cận).
Máy biết sản phẩm nằm đâu khi tách được nền (theo màu nền trơn, hoặc mô hình tách nền trên máy ở Bản Trọn bộ). Không biết
chắc ⇒ cả tấm ảnh chụp coi là sản phẩm: ảnh đặt NGUYÊN KHUNG (không cắt), chữ nằm NGOÀI ảnh. Mỗi tấm ghi hộp sản phẩm, hộp
chữ/thẻ vào `nguon-goc.json`; máy tự soát ngay khi dựng (đè ⇒ ✗, không xuất tấm đó) và `kiem_shop.py` soát lại.

Năm phong cách khác hẳn nhau ở BỐ CỤC và NHỊP (không phải ở màu), mỗi ngành một phong cách (`du-lieu/bo-anh-nganh.tsv`):
  studio    A · phòng trưng bày trắng: sản phẩm tách nền giữa khung, đường chỉ nhãn, nhiều khoảng trắng
  bien-tap  B · ảnh thật tràn ngang + dải tiêu đề, chữ có chân, số lớn xếp hàng ngang
  chia-doi  C · khối màu 40% chứa hết chữ, ảnh 60%, khối đổi bên theo nhịp từng tấm
  o-luoi    D · lưới ô bo góc có khe, mỗi ý một ô đánh số
  kinh-lup  E · ảnh lớn + vòng phóng cận cảnh nằm ngoài sản phẩm, nhãn cạnh vòng
Chín loại tấm (bỏ hẳn tấm thiếu dữ liệu, ⛔ điền chữ chung chung): bia · loi_ich · boi_canh · kich_thuoc · trong_hop · can ·
phan_loai · cach_dung · niem_tin (chỉ khi có tệp giấy tờ THẬT).
⛔ vẽ lại / làm khác sản phẩm, ⛔ bịa giấy chứng nhận, lượt bán, sao đánh giá, ảnh trước–sau. AI không vẽ điểm ảnh nào ở đây:
ảnh nào cũng ghi `nguon-goc.json` (ảnh gốc, các bước sửa, ai_tao: không, chữ đã vẽ, hộp chữ, hộp sản phẩm).

Số liệu sàn (số ảnh tối đa, dung lượng) đọc từ `luat-san.tsv`; cỡ xuất, vùng chừa huy hiệu, cỡ chữ tối thiểu đọc từ
`du-lieu/khuon-anh.tsv` — ⛔ viết cứng trong mã.

Gọi từ `dung_shop.py` (một lệnh dựng cả shop). Chạy riêng:
  py -B phong/shop-san/cong-cu/ghep_anh.py <ban-thao.json> --ra <thư mục ra> [--chi <mã sản phẩm>]
Mã thoát: 0 xong · 1 có tấm không dựng được (chữ dài quá, ảnh thiếu, chữ đè sản phẩm — máy in lý do) · 2 gọi sai / thiếu Pillow.
"""
import argparse
import csv
import io
import json
import math
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402
import luat_san as L  # noqa: E402
import cham_anh as CA  # noqa: E402

try:
    import numpy as np  # noqa: F401
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
except ImportError:  # pragma: no cover
    Image = None

TAM = ["bia", "loi_ich", "boi_canh", "kich_thuoc", "trong_hop", "can", "phan_loai", "cach_dung", "niem_tin"]
TEN_TAM = {"bia": "bìa", "loi_ich": "lợi ích", "boi_canh": "đang dùng / bối cảnh", "kich_thuoc": "kích thước",
           "trong_hop": "trong hộp có gì", "can": "cận chất liệu", "phan_loai": "phân loại", "cach_dung": "cách dùng",
           "niem_tin": "giấy tờ thật"}
PHONG_CACH = ("studio", "bien-tap", "chia-doi", "o-luoi", "kinh-lup")
TEN_PHONG_CACH = {"studio": "A · phòng trưng bày trắng", "bien-tap": "B · ảnh thật + dải tiêu đề",
                  "chia-doi": "C · chia đôi khối màu", "o-luoi": "D · lưới ô đánh số", "kinh-lup": "E · kính lúp cận cảnh"}
CHU_CO_CHAN = {"bien-tap", "kinh-lup"}       # tiêu đề phông có chân (Lora); còn lại không chân (Be Vietnam Pro)
PALETTE = {"mau": "#3a4a52", "phu": "#eef0ee"}   # chỉ dùng khi ô nhan_dien `chưa có`
RE_CHU = re.compile(r"\S+")
DEM = 4                                       # px dung sai khi soát chữ đè / sản phẩm sát mép


class KhongVua(Exception):
    """Chữ không vừa ô ở cỡ tối thiểu / quá số chữ / đè sản phẩm ⇒ rút câu hoặc đổi ảnh, ⛔ thu chữ nhỏ hơn."""


# ------------------------------------------------------------------------------------------------------------ dữ liệu
def khuon():
    p = os.path.join(C.DU_LIEU, "khuon-anh.tsv")
    with open(p, encoding="utf-8", newline="") as f:
        return {r["khoa"]: float(r["gia_tri"]) for r in csv.DictReader(f, delimiter="\t")}


def bo_nganh(nganh):
    p = os.path.join(C.DU_LIEU, "bo-anh-nganh.tsv")
    with open(p, encoding="utf-8", newline="") as f:
        bang = {r["nganh"]: r for r in csv.DictReader(f, delimiter="\t")}
    r = bang.get(nganh) or bang["mac_dinh"]
    pc = r["phong_cach"] if r["phong_cach"] in PHONG_CACH else "studio"
    return pc, r["thu_tu_tam"].split(), r.get("ghi_chu", "")


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def sang(rgb):
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]


def tron(a, b, t):
    return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))


class NhanDien:
    def __init__(self, nd, phong_cach):
        self.co_ho_so = bool(nd)
        self.mau = hex_rgb(nd["mau"]) if nd else hex_rgb(PALETTE["mau"])
        phu = nd["phu"][0] if nd and nd.get("phu") else None
        self.phu = hex_rgb(phu) if phu else (tron(self.mau, (255, 255, 255), 0.88) if nd else hex_rgb(PALETTE["phu"]))
        self.ten_phong = nd.get("chu") if nd else None
        self.ghi = []
        co_chan = phong_cach in CHU_CO_CHAN
        self.f_dam, ten1, g1 = C.tim_phong(self.ten_phong if not co_chan else None, 700, "serif" if co_chan else "sans")
        self.f_vua, ten2, g2 = C.tim_phong(None, 500, "sans")
        self.f_so, _, g3 = C.tim_phong(None, 700, "sans")
        if not self.f_dam or not self.f_vua or not self.f_so:
            raise KhongVua(g1 or g2 or g3)
        self.phong_that = ten1
        for g in (g1, g2, g3):
            if g and g not in self.ghi:
                self.ghi.append(g)
        if not nd:
            self.ghi.append("ô nhan_dien `chưa có` — dùng màu trung tính; điền màu + phông thương hiệu để ảnh mang màu shop")
        self.muc = tron(self.mau, (0, 0, 0), 0.55) if sang(self.mau) > 150 else self.mau   # mực: màu chính đủ đậm để đọc
        self.tren_mau = (255, 255, 255) if sang(self.mau) < 160 else (25, 25, 25)
        self.toi = (28, 28, 30)

    def font(self, co, dam=True, so=False):
        return ImageFont.truetype(self.f_so if so else (self.f_dam if dam else self.f_vua), int(co))


# ----------------------------------------------------------------------------------------------------------- vẽ chữ
def dem_chu(s):
    return len(RE_CHU.findall(s or ""))


def ngat_dong(d, chu, font, rong):
    tu = chu.split()
    dong, hien = [], ""
    for t in tu:
        thu = (hien + " " + t).strip()
        if d.textlength(thu, font=font) <= rong or not hien:
            hien = thu
        else:
            dong.append(hien)
            hien = t
    if hien:
        dong.append(hien)
    return dong


def ve_chu(d, chu, hop, nd, co_max, co_min, mau, dam=True, can="trai", dong_max=3, ghi=None, doc="tren", so=False):
    """Vẽ chữ vào hộp (x0,y0,x1,y1): thử cỡ từ co_max xuống co_min. Không vừa ⇒ KhongVua. Trả (hộp chữ thật, cỡ).
    doc: tren | giua | duoi — canh dọc trong hộp (vòng 17, V11: thẻ size chữ dính mép trên ô)."""
    x0, y0, x1, y1 = [int(v) for v in hop]
    co = int(co_max)
    while co >= co_min:
        f = nd.font(co, dam, so)
        dong = ngat_dong(d, chu, f, x1 - x0)
        cao_dong = int(co * 1.22)
        if len(dong) <= dong_max and cao_dong * len(dong) <= (y1 - y0) and all(d.textlength(x, font=f) <= x1 - x0 for x in dong):
            tong = cao_dong * len(dong)
            y = y0 if doc == "tren" else (y0 + (y1 - y0 - tong) // 2 if doc == "giua" else y1 - tong)
            hop_that = [x1, y, x0, y]
            for x in dong:
                w = d.textlength(x, font=f)
                xx = x0 if can == "trai" else (x0 + (x1 - x0 - w) / 2 if can == "giua" else x1 - w)
                d.text((xx, y), x, font=f, fill=mau)
                bb = d.textbbox((xx, y), x, font=f)
                hop_that = [min(hop_that[0], bb[0]), min(hop_that[1], bb[1]), max(hop_that[2], bb[2]), max(hop_that[3], bb[3])]
                y += cao_dong
            if ghi is not None:
                ghi.append({"chu": chu, "co": co, "hop": [int(v) for v in hop_that]})
            return hop_that, co
        co -= 2
    raise KhongVua(f"chữ `{chu}` không vừa ô ở cỡ tối thiểu {int(co_min)}px ({dong_max} dòng) — rút câu ngắn lại, ⛔ thu chữ nhỏ hơn")


def giao(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


# ------------------------------------------------------------------------------------------------------------ ảnh
BAN_TRONG = 0.15     # quá mức này điểm "nửa trong suốt" trong mặt nạ ⇒ sản phẩm lộ nền, bạc màu ⇒ không dùng ảnh tách
LECH_VUNG = 0.10     # mép mặt nạ lệch mép vùng sản phẩm quá 10% bề rộng/cao ⇒ tách mất (hoặc thừa) một phần ⇒ không dùng


def ty_ban_trong(mask):
    """Tỷ lệ điểm nửa trong suốt trong mặt nạ. Viền mềm bình thường < 0,1; thân sản phẩm bị ăn mòn ⇒ cao hẳn."""
    import numpy as np
    a = np.asarray(mask.resize((512, max(1, int(512 * mask.height / mask.width)))))
    dac, ban = int((a > 215).sum()), int(((a > 30) & (a <= 215)).sum())
    return ban / max(1, ban + dac)


def doc_vung_sp(sp, ten):
    """`anh.vung_sp["01.jpg"]` = [trái, trên, phải, dưới] theo phần của ảnh (0–1) — AI mở ảnh nhìn rồi ghi. Không có ⇒ None."""
    b = ((sp.get("anh") or {}).get("vung_sp") or {}).get(ten)
    if b is None:
        return None
    if not (isinstance(b, (list, tuple)) and len(b) == 4 and all(isinstance(x, (int, float)) for x in b)
            and 0 <= b[0] < b[2] <= 1 and 0 <= b[1] < b[3] <= 1):
        raise KhongVua(f"`anh.vung_sp` của `{ten}` phải là [trái, trên, phải, dưới], mỗi số từ 0 đến 1 — đang là {b}")
    return b


class AnhGoc:
    """Ảnh chụp đã chấm + sửa nhẹ + (nếu được) mặt nạ sản phẩm. Giữ ở cỡ gốc."""

    def __init__(self, p, phu_kin=False, vung_sp=None):
        self.p = p
        self.co_vung = vung_sp is not None
        self.phu_kin = bool(phu_kin)   # sản phẩm phủ kín khung (vải, thảm, tường gạch…): cắt chỗ nào cũng vẫn là sản phẩm
        im = CA.mo_anh(p)
        tn = CA.tach_nen(im)
        self.cham = CA.cham(p, im=im, tn=tn)
        self.mask = tn["mask"]
        im, self.mask, self.da_sua = CA.sua(im, self.cham, self.mask)
        self.im = im
        self.cach = tn.get("cach") or ""
        self.ly_do_tach = tn.get("ly_do") or ""
        self.nen_tron = bool(tn.get("nen_tron"))
        self.lech_nen = float(tn.get("lech_nen") or 0)
        self.mau_nen = hex_rgb(tn["nen"]) if tn.get("nen") else (255, 255, 255)
        self.tach = (self.mask is not None and tn["tin_cay"] >= 0.75 and tn.get("so_manh", 0) == 1
                     and not tn.get("cham_mep"))
        self.hop = None
        if self.mask is not None and tn["tin_cay"] >= 0.5 and 0.01 <= tn.get("dien_tich", 0) <= 0.9:
            # mặt nạ không tin được (nền vân, tối trên tối) ⇒ hộp của nó cũng không tin: coi như không rõ sản phẩm nằm đâu
            self.hop = self.mask.point(lambda v: 255 if v > 127 else 0).getbbox()
        if self.tach:
            # (vòng 18) BH29: vệt mờ ở mép trên trái cái cốc = dải mặt nạ mờ 2–20% (mặt gỗ lẫn vào viền). Đặt lên nền trắng nó
            # thành vệt hồng. Mặt nạ dưới 20% ⇒ bỏ, 20–80% ⇒ kéo giãn: viền mềm 1–2 px còn, dải mờ dày mất. Sản phẩm giữ nguyên.
            self.mask = self.mask.point(lambda v: 0 if v < 51 else min(255, (v - 51) * 255 // 153))
            self.mask = bo_vun(self.mask)
            self.hop = self.mask.point(lambda v: 255 if v > 127 else 0).getbbox() or self.hop
        self.cham_mep = bool(tn.get("cham_mep"))
        if self.tach and ty_ban_trong(self.mask) > BAN_TRONG:
            self.tach = False
            self.ly_do_tach = "mặt nạ tách nền làm thân sản phẩm nửa trong suốt — dùng nguyên ảnh chụp"
        if vung_sp is not None and not self.phu_kin:
            # vùng do người/AI nhìn ảnh ghi ra thắng hộp máy đoán; mặt nạ phải khớp vùng đó mới được dùng
            W, H = self.im.size
            v = (int(vung_sp[0] * W), int(vung_sp[1] * H), int(vung_sp[2] * W), int(vung_sp[3] * H))
            vw, vh = v[2] - v[0], v[3] - v[1]
            if self.tach and self.hop and (max(abs(self.hop[0] - v[0]), abs(self.hop[2] - v[2])) > LECH_VUNG * vw
                                           or max(abs(self.hop[1] - v[1]), abs(self.hop[3] - v[3])) > LECH_VUNG * vh):
                self.tach = False
                self.ly_do_tach = "mặt nạ tách nền mất hoặc thừa một phần sản phẩm — dùng nguyên ảnh chụp"
            if self.tach and (vung_sp[0] <= 0.005 or vung_sp[1] <= 0.005 or vung_sp[2] >= 0.995 or vung_sp[3] >= 0.995):
                self.tach = False
                self.ly_do_tach = "sản phẩm chạm mép ảnh, tách ra sẽ thấy vết cắt — dùng nguyên ảnh chụp"
            if not self.tach:
                self.hop = v
        self.manh = cac_manh(self.mask) if self.mask is not None and tn["tin_cay"] >= 0.5 else []
        if self.phu_kin:
            # vật tách được trên tấm vải (quả bí, cái cốc) là đồ đi kèm, không phải sản phẩm ⇒ không tách, không đếm món
            self.tach, self.hop, self.manh = False, None, []

    def cat(self):
        """Sản phẩm đã tách nền (RGBA, cắt sát)."""
        rgba = self.im.convert("RGBA")
        rgba.putalpha(self.mask)
        return rgba.crop(self.hop)

    def buoc(self):
        b = list(self.da_sua)
        if self.mask is not None and self.cach == "mô hình":
            b.append("tách nền bằng mô hình mã mở chạy trên máy (chỉ ra mặt nạ — điểm ảnh sản phẩm giữ nguyên ảnh chụp)")
        elif self.mask is not None:
            b.append("tách nền theo màu nền trơn (máy) — điểm ảnh sản phẩm giữ nguyên")
        return b


def bo_vun(mask, nguong=0.12):
    """Bỏ các mẩu rời nhỏ (< 12% mảnh lớn nhất) khỏi mặt nạ: nét chữ viết tay, vụn bàn, hạt bụi mà bộ tách nền
    gộp vào sản phẩm — đặt lên nền trắng chúng thành vệt lơ lửng. Mảnh lớn giữ nguyên, viền mềm giữ nguyên."""
    import numpy as np
    s = 400 / max(mask.size)
    nho = np.asarray(mask.resize((max(1, int(mask.width * s)), max(1, int(mask.height * s))))) > 100
    nhan, co, _ = CA._nhan(nho)
    if len(co) <= 2:
        return mask
    lon = max(co[1:])
    giu = np.zeros(len(co), bool)
    for i in range(1, len(co)):
        giu[i] = co[i] >= nguong * lon
    m = Image.fromarray((giu[nhan] * 255).astype("uint8")).resize(mask.size, Image.NEAREST).filter(ImageFilter.MaxFilter(5))
    return ImageChops.multiply(mask, m)


def cac_manh(mask, nguong=0.03):
    """Hộp bao các món rời (≥ 3% diện tích mặt nạ), xếp trái → phải, ở cỡ ảnh gốc."""
    if mask is None:
        return []
    import numpy as np
    s = 300 / max(mask.size)
    nho = np.asarray(mask.resize((max(1, int(mask.width * s)), max(1, int(mask.height * s))))) > 127
    nhan, co, _ = CA._nhan(nho)
    tong = int(nho.sum()) or 1
    hop = []
    for i in range(1, len(co)):
        if co[i] >= nguong * tong:
            ys, xs = np.nonzero(nhan == i)
            hop.append((int(xs.min() / s), int(ys.min() / s), int((xs.max() + 1) / s), int((ys.max() + 1) / s)))
    hop.sort(key=lambda b: (b[0] + b[2]) / 2)     # trái → phải (ảnh trải phẳng một hàng; chủ shop kể món theo thứ tự đó)
    return hop


def bong_do(nen, hop_dan, dam=90):
    """Bóng tiếp đất mềm dưới hộp đã dán (máy vẽ, ghi ở bước)."""
    x0, y0, x1, y1 = hop_dan
    w = x1 - x0
    sh = Image.new("L", nen.size, 0)
    dk = Image.new("L", (max(2, w), max(2, (y1 - y0) // 10)), 0)
    ImageDraw.Draw(dk).ellipse([w * 0.08, 0, w * 0.92, dk.height - 1], fill=dam)
    sh.paste(dk, (x0, y1 - dk.height // 2))
    sh = sh.filter(ImageFilter.GaussianBlur(max(8, w // 14)))
    nen.paste(Image.new("RGB", nen.size, (60, 55, 50)), (0, 0), sh)


def mo_rong_mo(anh, rong, cao, mau=None, toi=0.42):
    """Nền mở rộng: chính ảnh chụp phủ kín vùng rồi làm mờ mạnh + pha màu — lấp khung mà không thêm vật gì giả."""
    s = max(rong / anh.width, cao / anh.height)
    nho = anh.resize((max(1, int(anh.width * s / 10)), max(1, int(anh.height * s / 10))), Image.BILINEAR)
    nho = nho.filter(ImageFilter.GaussianBlur(6))
    lon = nho.resize((int(anh.width * s) + 2, int(anh.height * s) + 2), Image.BILINEAR)
    x, y = (lon.width - rong) // 2, (lon.height - cao) // 2
    lon = lon.crop((x, y, x + rong, y + cao))
    pha = Image.new("RGB", lon.size, mau or (20, 20, 20))
    return Image.blend(lon, pha, toi)


class Dat:
    """Kết quả đặt một ảnh chụp lên khung: vùng ảnh thật, hộp sản phẩm (rỗng = không rõ), cách đặt."""

    def __init__(self, kieu, anh, sp, buoc):
        self.kieu, self.anh, self.sp, self.buoc = kieu, [int(v) for v in anh], [[int(v) for v in b] for b in sp], buoc

    @property
    def ro(self):
        return bool(self.sp)

    @property
    def cam(self):
        """Vùng chữ/thẻ ⛔ chạm: hộp sản phẩm nếu biết, không biết thì cả vùng ảnh chụp."""
        return self.sp if self.sp else [self.anh]


def _ra_khung(nen, anh, vung, bo_goc):
    x0, y0, x1, y1 = [int(v) for v in vung]
    if bo_goc:
        m = Image.new("L", anh.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, anh.width - 1, anh.height - 1], radius=bo_goc, fill=255)
        nen.paste(anh, (x0, y0), m)
    else:
        nen.paste(anh, (x0, y0))


def khung_gan_nhat(hop, W, H, tl, le=0.05):
    """Khung cắt (x0,y0,x1,y1) có tỷ lệ gần `tl` nhất mà giữ trọn hộp sản phẩm + lề. Không biết hộp ⇒ cả ảnh."""
    if not hop:
        return (0, 0, W, H)
    dx, dy = (hop[2] - hop[0]) * le, (hop[3] - hop[1]) * le
    x0, y0, x1, y1 = max(0, hop[0] - dx), max(0, hop[1] - dy), min(W, hop[2] + dx), min(H, hop[3] + dy)
    w, h = x1 - x0, y1 - y0
    if w / h < tl:
        w = min(W, h * tl)
    else:
        h = min(H, w / tl)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    x0, y0 = min(max(0, cx - w / 2), W - w), min(max(0, cy - h / 2), H - h)
    return (int(x0), int(y0), int(x0 + w), int(y0 + h))


def dat_anh(nen, g, vung, uu=("tach", "phu", "vua"), le=0.10, mo="mo", mau_nen=None, bo_goc=0, bong=True, ty_le_tach=0.86):
    """Đặt ảnh chụp g vào vùng (x0,y0,x1,y1) theo thứ tự ưu tiên:
      tach — sản phẩm đã tách nền, đặt giữa vùng (cần g.tach)
      phu  — cắt ảnh phủ kín vùng, hộp sản phẩm + lề `le` nằm TRỌN trong khung cắt (cần biết sản phẩm nằm đâu)
      vua  — cắt gần tỷ lệ vùng nhất mà trọn sản phẩm (không biết sản phẩm ⇒ nguyên ảnh), đặt giữa vùng, phần dư để màu nền tấm.
    Trả Dat. ⛔ cắt khi không biết sản phẩm nằm đâu."""
    x0, y0, x1, y1 = [int(v) for v in vung]
    vw, vh = x1 - x0, y1 - y0
    for k in uu:
        if k == "tach" and g.tach:
            sp = g.cat()
            s = min(vw * ty_le_tach / sp.width, vh * ty_le_tach / sp.height)
            sp = sp.resize((max(1, int(sp.width * s)), max(1, int(sp.height * s))), Image.LANCZOS)
            px, py = x0 + (vw - sp.width) // 2, y0 + (vh - sp.height) // 2
            h = (px, py, px + sp.width, py + sp.height)
            if bong:
                bong_do(nen, h)
            nen.paste(sp, (px, py), sp)
            return Dat("tach", h, [h], g.buoc() + ["đặt sản phẩm đã tách nền lên nền phẳng" + (", bóng đổ mềm do máy vẽ" if bong else "")])
        if k == "phu" and g.hop:
            W, H = g.im.size
            tl = vw / vh
            hx0, hy0, hx1, hy1 = g.hop
            hw, hh = hx1 - hx0, hy1 - hy0
            for le_ in (le, 0.03, 0.0):          # ảnh chật thì bớt lề, vẫn giữ trọn sản phẩm
                cw = max(hw / (1 - 2 * le_), hh * tl / (1 - 2 * le_), min(vw, W, H * tl))   # nhỏ nhất chứa sản phẩm + lề
                ch = cw / tl
                if cw <= W + 0.5 and ch <= H + 0.5:
                    break
            else:
                continue                     # ảnh không đủ rộng/cao để phủ vùng mà giữ trọn sản phẩm ⇒ thử cách sau
            cx, cy = (hx0 + hx1) / 2, (hy0 + hy1) / 2
            ox = min(max(0, cx - cw / 2), W - cw)
            oy = min(max(0, cy - ch / 2), H - ch)
            if hx0 < ox or hy0 < oy or hx1 > ox + cw or hy1 > oy + ch:
                continue
            anh = g.im.crop((int(ox), int(oy), int(ox + cw), int(oy + ch))).resize((vw, vh), Image.LANCZOS)
            _ra_khung(nen, anh, vung, bo_goc)
            k_ = vw / cw
            sp = (x0 + (hx0 - ox) * k_, y0 + (hy0 - oy) * k_, x0 + (hx1 - ox) * k_, y0 + (hy1 - oy) * k_)
            return Dat("phu", vung, [sp], g.buoc() + ["cắt khung quanh sản phẩm (sản phẩm nằm trọn trong khung)"])
        if k in ("phu", "vua") and getattr(g, "phu_kin", False):
            W, H = g.im.size
            tl = vw / vh
            cw = min(W, H * tl)
            ch = cw / tl
            ox, oy = (W - cw) / 2, (H - ch) / 2
            anh = g.im.crop((int(ox), int(oy), int(ox + cw), int(oy + ch))).resize((vw, vh), Image.LANCZOS)
            _ra_khung(nen, anh, vung, bo_goc)
            return Dat("phu-kin", vung, [], g.buoc() + ["sản phẩm phủ kín khung (chủ shop ghi `phu_kin`): cắt giữa ảnh, chữ đặt ngoài ảnh"])
        if k == "vua" and not (g.nen_tron and g.lech_nen <= CA.NEN_GAN_TRON):
            # Khung không khớp tỷ lệ ảnh: cắt ảnh gần tỷ lệ khung nhất mà vẫn trọn sản phẩm, đặt nguyên khối giữa vùng.
            # Phần dư để màu nền của tấm — ⛔ lấp bằng dải ảnh mờ (nhìn như ảnh dán).
            W, H = g.im.size
            c = khung_gan_nhat(g.hop, W, H, vw / vh)
            s = min(vw / (c[2] - c[0]), vh / (c[3] - c[1]))
            anh = g.im.crop(c).resize((max(1, int((c[2] - c[0]) * s)), max(1, int((c[3] - c[1]) * s))), Image.LANCZOS)
            ax0, ay0 = x0 + (vw - anh.width) // 2, y0 + (vh - anh.height) // 2
            a_ = (ax0, ay0, ax0 + anh.width, ay0 + anh.height)
            _ra_khung(nen, anh, a_, bo_goc)
            sp = []
            if g.hop:
                sp = [(ax0 + (g.hop[0] - c[0]) * s, ay0 + (g.hop[1] - c[1]) * s, ax0 + (g.hop[2] - c[0]) * s, ay0 + (g.hop[3] - c[1]) * s)]
            return Dat("vua", a_, sp, g.buoc() + ["cắt gần tỷ lệ khung, sản phẩm nằm trọn" if g.hop else "đặt nguyên ảnh, không cắt"])
        if k == "vua":
            W, H = g.im.size
            s = min(vw / W, vh / H)
            anh = g.im.resize((max(1, int(W * s)), max(1, int(H * s))), Image.LANCZOS)
            lop = Image.new("RGB", (vw, vh), g.mau_nen)
            buoc_mo = "phần khung thừa lấp bằng màu nền của ảnh"
            px, py = (vw - anh.width) // 2, (vh - anh.height) // 2
            lop.paste(anh, (px, py))
            _ra_khung(nen, lop, vung, bo_goc)
            ax0, ay0 = x0 + px, y0 + py
            a_ = (ax0, ay0, ax0 + anh.width, ay0 + anh.height)
            sp = []
            if g.hop:
                sp = [(ax0 + g.hop[0] * s, ay0 + g.hop[1] * s, ax0 + g.hop[2] * s, ay0 + g.hop[3] * s)]
            return Dat("vua", a_, sp, g.buoc() + ["đặt nguyên ảnh, không cắt", buoc_mo])
    raise KhongVua("không đặt được ảnh vào khung")


def vong_phong(nen, nguon, hop_nguon, cx, cy, r, vien=6, mau_vien=(255, 255, 255)):
    """Vòng tròn phóng cận: cắt vùng hop_nguon ở ảnh gốc độ phân giải cao. Trả hộp vòng."""
    vung = nguon.crop(tuple(int(v) for v in hop_nguon)).resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    d = ImageDraw.Draw(nen)
    d.ellipse([cx - r - vien, cy - r - vien, cx + r + vien, cy + r + vien], fill=mau_vien)
    nen.paste(vung, (int(cx - r), int(cy - r)), m)
    return [int(cx - r - vien), int(cy - r - vien), int(cx + r + vien), int(cy + r + vien)]


def vung_can(g, ty=0.34, i=0):
    """Vùng cận (vuông) trên ảnh gốc, cạnh = ty × cạnh ngắn hộp sản phẩm (không biết hộp ⇒ cả ảnh).
    (vòng 17) Chọn chỗ NHIỀU CHI TIẾT nhất (vân, chữ, dây tóc) trong sản phẩm thay vì giữa hộp — giữa hộp hay rơi vào
    khoảng tối / dây treo. i: vùng thứ mấy (vùng sau không chồng quá nửa vùng trước)."""
    import numpy as np
    W, H = g.im.size
    b = g.hop or (0, 0, W, H)
    bw, bh = b[2] - b[0], b[3] - b[1]
    c = max(32, int(min(bw, bh) * ty))
    k = 240 / max(W, H)
    xam = g.im.convert("L").resize((max(1, int(W * k)), max(1, int(H * k))))
    a = np.asarray(xam, dtype=np.float32)
    e = np.zeros_like(a)
    e[1:, :] += np.abs(a[1:, :] - a[:-1, :])
    e[:, 1:] += np.abs(a[:, 1:] - a[:, :-1])
    if g.mask is not None and (g.tach or g.hop):
        e *= (np.asarray(g.mask.resize(xam.size), dtype=np.float32) / 255.0)
    tich = np.pad(e.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    cn = max(2, int(c * k))
    hx0, hy0 = int(b[0] * k), int(b[1] * k)
    hx1, hy1 = max(hx0 + cn, int(b[2] * k)), max(hy0 + cn, int(b[3] * k))
    hx1, hy1 = min(hx1, a.shape[1]), min(hy1, a.shape[0])
    da_chon = []
    tot = None
    for _ in range(i + 1):
        tot, diem = None, -1.0
        for y in range(hy0, max(hy0 + 1, hy1 - cn + 1), max(1, cn // 6)):
            for x in range(hx0, max(hx0 + 1, hx1 - cn + 1), max(1, cn // 6)):
                if any(abs(x - px) < cn / 2 and abs(y - py) < cn / 2 for px, py in da_chon):
                    continue
                y1, x1 = min(y + cn, a.shape[0]), min(x + cn, a.shape[1])
                v = tich[y1, x1] - tich[y, x1] - tich[y1, x] + tich[y, x]
                if v > diem:
                    tot, diem = (x, y), v
        if tot is None:
            break
        da_chon.append(tot)
    if tot is None:
        vi = [(0.5, 0.42), (0.32, 0.62), (0.68, 0.66)][i % 3]
        cx, cy = b[0] + bw * vi[0], b[1] + bh * vi[1]
    else:
        cx, cy = (tot[0] + cn / 2) / k, (tot[1] + cn / 2) / k
    x0 = int(min(max(0, cx - c / 2), W - c))
    y0 = int(min(max(0, cy - c / 2), H - c))
    return (x0, y0, x0 + c, y0 + c)


# ------------------------------------------------------------------------------------------------------------ dựng
class Tam:
    """Một tấm đang vẽ: khung, bút, danh sách chữ đã vẽ, thẻ (dải/khối/vòng che), ảnh đã đặt."""

    def __init__(self, S, mau):
        self.mau = mau
        self.im = Image.new("RGB", (S, S), mau)
        self.d = ImageDraw.Draw(self.im, "RGBA")
        self.chu, self.the, self.dat = [], [], []
        self.can = False

    def anh(self, g, vung, **kw):
        kw.setdefault("mau_nen", self.mau)
        r = dat_anh(self.im, g, vung, **kw)
        self.d = ImageDraw.Draw(self.im, "RGBA")
        self.dat.append(r)
        return r

    def khoi(self, hop, mau, bo=0, ghi=True):
        hop = [int(v) for v in hop]
        if bo:
            self.d.rounded_rectangle(hop, radius=bo, fill=mau)
        else:
            self.d.rectangle(hop, fill=mau)
        if ghi:
            self.the.append(hop)
        return hop

    def viet(self, chu, hop, nd, co_max, co_min, mau, **kw):
        return ve_chu(self.d, chu, hop, nd, co_max, co_min, mau, ghi=self.chu, **kw)

    def soat(self, S, vung_cam):
        """(vòng 17) chữ / thẻ đè sản phẩm · chữ ở vùng huy hiệu sàn · sản phẩm bị cắt ⇒ danh sách lỗi."""
        loi = []
        cam = [b for r in self.dat for b in r.cam]
        for c in self.chu:
            for b in cam:
                if giao(c["hop"], [b[0] + DEM, b[1] + DEM, b[2] - DEM, b[3] - DEM]) > 0:
                    loi.append(f"chữ `{c['chu']}` đè lên sản phẩm")
                    break
            for v in vung_cam:
                if giao(c["hop"], v) > 0:
                    loi.append(f"chữ `{c['chu']}` nằm trong vùng sàn chừa cho huy hiệu / khung chương trình")
                    break
        for t in self.the:
            for b in cam:
                if giao(t, [b[0] + DEM, b[1] + DEM, b[2] - DEM, b[3] - DEM]) > 0:
                    loi.append(f"thẻ / dải màu {t} đè lên sản phẩm")
                    break
        if not self.can:
            for r in self.dat:
                for b in r.sp:
                    if b[0] < r.anh[0] - 1 or b[1] < r.anh[1] - 1 or b[2] > r.anh[2] + 1 or b[3] > r.anh[3] + 1 \
                            or b[0] < 0 or b[1] < 0 or b[2] > S or b[3] > S:
                        loi.append("sản phẩm bị cắt ra ngoài khung")
                if not r.ro and r.kieu not in ("vua", "phu-kin"):
                    loi.append("ảnh không rõ chỗ sản phẩm mà bị cắt")
        return loi

    def ghi_nguon(self):
        return {"hop_sp": [b for r in self.dat for b in r.sp], "vung_anh": [r.anh for r in self.dat],
                "vi_tri_sp": "rõ" if self.dat and all(r.ro for r in self.dat) else ("không rõ — chữ đặt ngoài ảnh" if self.dat else "-"),
                "cach_dat": [r.kieu for r in self.dat], "hop_the": self.the, "tam_can": self.can,
                "chu": [c["chu"] for c in self.chu], "hop_chu": [c["hop"] for c in self.chu]}


class BoAnh:
    def __init__(self, sp, shop, thu_muc_anh, phong_cach, nd, k):
        self.sp, self.shop, self.pc, self.nd, self.k = sp, shop, phong_cach, nd, k
        self.S = int(k["canh"])
        self.thu_muc = thu_muc_anh
        self.anh = {}
        self.bo_nho = {}
        self.loi, self.ghi = [], []
        self.chup_lai = []        # [(tấm, lý do)] — tấm không dựng được VÌ ẢNH ⇒ chup-lai.md
        self.no = []              # (vòng 18) việc CHỦ SHOP còn nợ (ảnh phải chụp lại…): KHÔNG phải lỗi máy — quy trình vẫn chạy tiếp
        self.dung = []
        self.dung_tam = []        # (vòng 18) ảnh gốc tấm đang dựng đã lấy — biết hai tấm có cùng một ảnh hay không
        self.bu = {}              # (vòng 18) {vai: px} chỗ trống đáy đo được ở lần dựng trước ⇒ vùng ảnh nới thêm chừng ấy

    # -- ảnh theo vai
    def lay(self, vai):
        ten = (self.sp.get("anh", {}).get("vai") or {}).get(vai)
        if not ten:
            return None
        if vai not in self.anh:
            p = os.path.join(self.thu_muc, ten)
            if not os.path.isfile(p):
                self.loi.append(f"ảnh vai `{vai}` = `{ten}` không có trong thư mục ảnh")
                self.anh[vai] = None
            else:
                if p not in self.bo_nho:
                    pk = self.sp.get("anh", {}).get("phu_kin") or []
                    try:
                        self.bo_nho[p] = AnhGoc(p, phu_kin=(pk is True or ten in pk), vung_sp=doc_vung_sp(self.sp, ten))
                        g_ = self.bo_nho[p]
                        if not g_.co_vung and not g_.phu_kin and not g_.tach:
                            self.ghi.append(f"ảnh `{ten}` chưa ghi `anh.vung_sp` — AI mở ảnh xem, ghi vị trí sản phẩm rồi dựng lại, "
                                            "máy mới cắt sát được")
                    except CA.AnhKhongDoc as e:
                        # ảnh hỏng / HEIC chưa đổi: chủ shop đổi hay chụp lại được — việc chủ còn nợ, không phải lỗi máy
                        self.no.append({"loai": "anh_khong_doc", "anh": ten, "ly_do": str(e),
                                        "cach": "đổi ảnh sang JPG (iPhone: Cài đặt › Camera › Định dạng › Tương thích nhất) hoặc chụp lại"})
                        self.chup_lai.append((ten, str(e)))
                        self.bo_nho[p] = None
                self.anh[vai] = self.bo_nho[p]
                if self.anh[vai] is not None:
                    self.dung.append(self.anh[vai])
        if self.anh[vai] is not None:
            self.dung_tam.append(self.anh[vai].p)
        return self.anh[vai]

    def lay_dau(self, *vai):
        for v in vai:
            g = self.lay(v)
            if g is not None:
                return g
        return None

    def phong(self, chu, g):
        """(vòng 18) Vùng phóng to cho MỘT chú thích: `anh.phong_to[chú thích]` = [trái, trên, phải, dưới] (phần của ảnh g, 0–1)
        do AI mở ảnh nhìn rồi ghi — đúng chỗ chú thích nói tới. Không ghi ⇒ None ⇒ KHÔNG vẽ vòng (BH29: vòng "Miệng cốc màu
        trắng" phóng vào cái thìa; vòng "Còn chụp được" phóng chữ Nikon). Điều không nhìn thấy trên ảnh thì AI không ghi vùng."""
        b = ((self.sp.get("anh") or {}).get("phong_to") or {}).get(chu)
        if isinstance(b, dict):
            if b.get("anh") and b["anh"] != os.path.basename(g.p):
                self.ghi.append(f"`anh.phong_to[{chu}]` trỏ ảnh `{b['anh']}`, tấm này dùng `{os.path.basename(g.p)}` — không vẽ vòng")
                return None
            b = b.get("vung")
        if b is None:
            return None
        if not (isinstance(b, (list, tuple)) and len(b) == 4 and all(isinstance(x, (int, float)) for x in b)
                and 0 <= b[0] < b[2] <= 1 and 0 <= b[1] < b[3] <= 1):
            raise KhongVua(f"`anh.phong_to[{chu}]` phải là [trái, trên, phải, dưới], mỗi số từ 0 đến 1 — đang là {b}")
        W, H = g.im.size
        x0, y0, x1, y1 = b[0] * W, b[1] * H, b[2] * W, b[3] * H
        c = max(x1 - x0, y1 - y0)               # vòng tròn ⇒ cắt vuông, ôm trọn vùng đã ghi
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c = min(c, W, H)
        x0, y0 = min(max(0, cx - c / 2), W - c), min(max(0, cy - c / 2), H - c)
        return (int(x0), int(y0), int(x0 + c), int(y0 + c))

    # -- khung chung
    @property
    def v(self):
        S, k = self.S, self.k
        return {"x0": int(0.05 * S), "x1": int(0.95 * S), "tren": int(k["goc_tren_cao"] * S) + 24,   # +24: dấu mũ chữ hoa (Ố, Ể) nhô lên trên ô chữ
                "day": int((1 - k["day_cao"]) * S) - 6, "goc_x": int(k["goc_tren_rong"] * S)}

    def vung_cam(self):
        S, k = self.S, self.k
        gx, gy = int(k["goc_tren_rong"] * S), int(k["goc_tren_cao"] * S)
        return [[0, 0, gx, gy], [S - gx, 0, S, gy], [0, int((1 - k["day_cao"]) * S), S, S]]

    def co(self, loai, them=0):
        return int(self.k[loai] * self.S) + them

    def nen_sang(self):
        return {"studio": (250, 250, 248), "bien-tap": self.nd.phu, "chia-doi": (247, 246, 243), "o-luoi": (236, 236, 232),
                "kinh-lup": tron(self.nd.phu, (255, 255, 255), 0.35)}[self.pc]

    def tam(self, mau=None):
        return Tam(self.S, mau or self.nen_sang())

    def dem(self, cac):
        n = sum(dem_chu(x) for x in cac if x)
        if n > self.k["so_chu_tam"] * 2:
            raise KhongVua(f"tấm có {n} chữ — quá nhiều để đọc ở ô ảnh thu nhỏ (nên ≤ {int(self.k['so_chu_tam'])}); rút bớt")
        if n > self.k["so_chu_tam"]:
            self.ghi.append(f"một tấm có {n} chữ (nên ≤ {int(self.k['so_chu_tam'])}) — cân nhắc rút bớt")

    def tieu(self, t, chu, hop, mau=None, can="trai", dong=2, co=None, doc="tren"):
        """Tiêu đề: cỡ ≥ chu_tieu_de (vòng 17: tiêu đề nào cũng đọc được ở ô thu nhỏ)."""
        return t.viet(chu, hop, self.nd, co or self.co("chu_tieu_de", 10), self.co("chu_tieu_de"),
                      mau or self.nd.muc, can=can, dong_max=dong, doc=doc)

    def nhan(self, t, chu, hop, mau=None, can="trai", dong=2, dam=True, them=10, doc="tren"):
        return t.viet(chu, hop, self.nd, self.co("chu_nhan", them), self.co("chu_toi_thieu"), mau or self.nd.toi,
                      can=can, dong_max=dong, dam=dam, doc=doc)

    def so_tron(self, t, cx, cy, r, chu, mau=None, mau_chu=None, ghi=True):
        t.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=mau or self.nd.mau)
        t.d.text((cx, cy), chu, font=self.nd.font(int(r * 1.05), so=True), fill=mau_chu or self.nd.tren_mau, anchor="mm")
        h = [int(cx - r), int(cy - r), int(cx + r), int(cy + r)]
        if ghi:
            t.the.append(h)
        return h

    # ======================================================================================================== bìa
    @staticmethod
    def bia_tiktok_duoc(g):
        """Ảnh này làm được bìa TikTok Shop (nền một màu) không: tách được, vải phủ kín, hay nền thật sự trơn."""
        return g is not None and (g.tach or g.phu_kin or (g.nen_tron and g.lech_nen <= CA.NEN_GAN_TRON))

    def bia_tiktok_moi(self):
        """Chủ chụp lại bìa trên nền trơn, bỏ ảnh vào thư mục món rồi nói "chạy tiếp" mà AI chưa kịp ghi `anh.vai.bia_tiktok`
        ⇒ máy tự thử các ảnh CHƯA vai nào dùng, lấy ảnh đầu tiên làm được bìa (ghi lại để AI ghi vai cho rõ)."""
        da = set(((self.sp.get("anh") or {}).get("vai") or {}).values())
        for ten in sorted(os.listdir(self.thu_muc)):
            if ten in da or ten.startswith(".") or not ten.lower().endswith(CA.DUOI_ANH):
                continue
            p = os.path.join(self.thu_muc, ten)
            try:
                g = self.bo_nho.get(p) or AnhGoc(p, vung_sp=doc_vung_sp(self.sp, ten))
            except CA.AnhKhongDoc:
                continue
            self.bo_nho[p] = g
            if self.bia_tiktok_duoc(g):
                self.ghi.append(f"bìa TikTok Shop: dùng ảnh mới `{ten}` (nền trơn) — AI ghi `anh.vai.bia_tiktok` = `{ten}` cho rõ")
                return g
        return None

    def bia(self, san):
        g = self.lay("bia")
        if san == "tiktok-shop":
            # (vòng 18) bìa TikTok có thể là ảnh riêng: chủ chụp lại một tấm nền trơn chỉ cho TikTok, Shopee giữ ảnh đẹp cũ
            g2 = self.lay("bia_tiktok")
            if g2 is not None:
                g = g2
            elif not self.bia_tiktok_duoc(g):
                g = self.bia_tiktok_moi() or g
            if g is not None:
                self.dung_tam.append(g.p)
        S, v, nd = self.S, self.v, self.nd
        if g is None:
            return None
        chu = (self.sp.get("anh", {}).get("bia_chu") or "") if san == "shopee" else ""
        if chu and dem_chu(chu) > self.k["so_chu_bia"]:
            raise KhongVua(f"chữ bìa `{chu}` {dem_chu(chu)} chữ > {int(self.k['so_chu_bia'])} — rút ngắn")
        if g.cham_mep and not g.tach:
            self.ghi.append(f"bìa: ảnh `{os.path.basename(g.p)}` có sản phẩm chạm mép ảnh — mở xem có bị cắt mất một phần không")
        if san == "tiktok-shop":
            # TikTok: nền một màu, 0 chữ, sản phẩm ≥ 60% khung, hiện đủ toàn bộ sản phẩm (luat-san.tsv tiktok-shop · anh_bia)
            t = self.tam((255, 255, 255))
            if g.tach:
                r = t.anh(g, (0, 0, S, S), uu=("tach",), ty_le_tach=self.k["bia_canh_sp"])
            elif g.phu_kin:
                # vải / thảm phủ kín khung: không có "nền" — cả khung là sản phẩm, 0 chữ
                r = t.anh(g, (0, 0, S, S), uu=("phu",))
            elif g.nen_tron and g.lech_nen <= CA.NEN_GAN_TRON:
                # bìa TikTok chỉ nhận nền THẬT SỰ một màu (giấy, phông) — nền gần trơn có vân (bản đồ, gỗ) không được
                t = self.tam(g.mau_nen)
                r = t.anh(g, (0, 0, S, S), uu=("phu", "vua"), le=0.08, mo="nen")
            else:
                ly = (f"bìa TikTok Shop cần nền một màu: ảnh `{os.path.basename(g.p)}` nền không trơn và máy chưa tách được "
                      f"sản phẩm ({g.ly_do_tach or 'không rõ'}) — chụp lại trên tờ giấy / tấm vải trơn, sản phẩm chiếm phần lớn "
                      "khung, không chạm mép ảnh" + ("" if g.cach == "mô hình" else " (hoặc cài bộ tách nền trên máy của Bản Trọn bộ)"))
                # (vòng 18) thiếu bìa TikTok vì ẢNH là việc chủ còn nợ, KHÔNG phải máy hỏng: Shopee vẫn đăng được, quy trình
                # chạy tiếp; bộ TikTok của món này KHÔNG xuất (chủ shop không lỡ tay kéo bộ thiếu bìa lên sàn)
                self.no.append({"loai": "chup_lai_bia", "san": "tiktok-shop", "anh": os.path.basename(g.p),
                                "ly_do": "TikTok Shop bắt ảnh chính nền một màu, thấy trọn sản phẩm, sản phẩm từ 60% khung; ảnh "
                                         f"`{os.path.basename(g.p)}` nền không trơn và máy chưa tách được sản phẩm",
                                "cach": "đặt sản phẩm trên tờ giấy A3 trắng hoặc tấm vải trơn, chụp thẳng mặt trước, thấy trọn sản phẩm, "
                                        "sản phẩm chiếm phần lớn khung, không chạm mép ảnh"
                                        + ("" if g.cach == "mô hình" else " (hoặc cài bộ tách nền trên máy — chỉ Bản Trọn bộ)")})
                self.chup_lai.append((f"{os.path.basename(g.p)} (bìa TikTok Shop)", ly))
                return None
            return t, r.buoc
        # Shopee
        if self.pc == "studio":
            t = self.tam((255, 255, 255))
            y0 = v["tren"] if not chu else v["tren"] + int(0.13 * S)
            if g.tach:
                r = t.anh(g, (int(0.1 * S), y0, int(0.9 * S), v["day"] + 60), uu=("tach",), ty_le_tach=0.92)
            else:
                r = t.anh(g, (v["x0"], y0, v["x1"], v["day"] + 40), uu=("phu", "vua"), le=0.08, mo="nen", mau_nen=(246, 246, 244), bo_goc=28)
            if chu:
                self.tieu(t, chu, (v["x0"], v["tren"], v["x1"], y0 - 8), can="giua", dong=1, co=self.co("chu_tieu_de", 4), doc="giua")
            return t, r.buoc
        if self.pc == "bien-tap":
            t = self.tam(nd.phu)
            if not chu:
                r = t.anh(g, (0, 0, S, S), uu=("phu", "vua"), le=0.10)
                return t, r.buoc
            dai = (0, v["tren"], S, v["tren"] + int(0.17 * S))
            r = t.anh(g, (0, dai[3], S, S), uu=("phu", "vua"), le=0.08)
            t.khoi(dai, nd.mau)
            self.tieu(t, chu, (v["x0"], dai[1] + 14, v["x1"], dai[3] - 14), mau=nd.tren_mau, can="giua", dong=1,
                      co=self.co("chu_tieu_de", 16), doc="giua")
            return t, r.buoc
        if self.pc == "chia-doi":
            t = self.tam(nd.phu)
            kx = int(0.36 * S)
            r = t.anh(g, (kx, 0, S, S), uu=("tach", "phu", "vua"), le=0.08, ty_le_tach=0.86)
            if chu:
                t.khoi((0, 0, kx, S), nd.mau)
                self.tieu(t, chu, (40, v["tren"] + 20, kx - 30, v["day"]), mau=nd.tren_mau, dong=6, co=self.co("chu_tieu_de", 12), doc="giua")
            return t, r.buoc
        if self.pc == "o-luoi":
            t = self.tam(self.nen_sang())
            khe = 24
            if not chu:
                r = t.anh(g, (khe, khe, S - khe, S - khe), uu=("tach", "phu", "vua"), le=0.08, bo_goc=34, mau_nen=(255, 255, 255))
                return t, r.buoc
            x_chia = int(0.70 * S)
            r = t.anh(g, (khe, khe, x_chia, S - khe), uu=("tach", "phu", "vua"), le=0.08, bo_goc=34, mau_nen=(255, 255, 255))
            o = t.khoi((x_chia + khe, v["tren"], S - khe, v["day"]), nd.mau, bo=34)
            self.tieu(t, chu, (o[0] + 26, o[1] + 30, o[2] - 22, o[3] - 30), mau=nd.tren_mau, dong=6, co=self.co("chu_tieu_de", 4), doc="giua")
            return t, r.buoc
        # kinh-lup: ảnh tràn khung, tên trên thẻ bo tròn đặt ở chỗ không có sản phẩm (trên hoặc dưới); không chỗ ⇒ ảnh lùi xuống
        t = self.tam(nd.phu)
        if not chu:
            r = t.anh(g, (0, 0, S, S), uu=("phu", "vua"), le=0.10)
            return t, r.buoc
        cao = int(0.15 * S)
        r = None
        if g.hop:
            try:
                r = t.anh(g, (0, 0, S, S), uu=("phu",), le=0.10)
            except KhongVua:
                r = None     # ảnh không đủ chỗ phủ vuông mà giữ trọn sản phẩm ⇒ đặt ảnh dưới thẻ tên
        cho = None
        if r is not None:
            for y in (v["tren"] + 4, v["day"] - cao):
                h = (v["x0"], y, v["x1"], y + cao)
                if all(giao(h, [b[0] - 10, b[1] - 10, b[2] + 10, b[3] + 10]) == 0 for b in r.cam):
                    cho = h
                    break
        if cho is None:
            t = self.tam(nd.phu)
            cho = (v["x0"], v["tren"] + 4, v["x1"], v["tren"] + 4 + cao)
            r = t.anh(g, (0, cho[3] + 16, S, S), uu=("phu", "vua"), le=0.08)
        o = t.khoi(cho, nd.phu + (236,), bo=cao // 2)
        self.tieu(t, chu, (o[0] + 50, o[1] + 10, o[2] - 50, o[3] - 10), can="giua", dong=1, co=self.co("chu_tieu_de", 8), doc="giua")
        return t, r.buoc

    # ==================================================================================================== lợi ích
    def loi_ich(self):
        a = self.sp.get("anh", {})
        ds = (a.get("loi_ich") or [])[:3]
        if not ds:
            return None
        g = self.lay_dau("loi_ich", "bia")
        if g is None:
            return None
        S, v, nd = self.S, self.v, self.nd
        tieu = a.get("loi_ich_tieu_de") or ""
        self.dem([tieu] + ds)
        pc = self.pc
        if pc == "studio":
            t = self.tam()
            y = v["tren"] + 6
            if tieu:
                hb, _ = self.tieu(t, tieu, (v["x0"], y, v["x1"], y + int(0.20 * S)))
                y = hb[3] + int(0.04 * S)
            r = t.anh(g, (v["x0"], y, int(0.52 * S), v["day"]), uu=("tach", "phu", "vua"), le=0.06, bo_goc=26, mau_nen=(255, 255, 255))
            n = len(ds)
            for i, x in enumerate(ds):
                ty = y + (v["day"] - y) * (i + 0.5) / n
                x_nhan = int(0.60 * S)
                hb, _ = self.nhan(t, x, (x_nhan, int(ty - 0.065 * S), v["x1"], int(ty + 0.075 * S)), doc="giua")
                yd = (hb[1] + hb[3]) / 2
                if r.ro:
                    sp = r.sp[0]
                    xd = sp[2] + 10
                    ys = sp[1] + (sp[3] - sp[1]) * (0.2 + 0.6 * i / max(1, n - 1))     # đầu chỉ luôn nằm ngang tầm sản phẩm
                    t.d.line([(x_nhan - 18, yd), (xd, ys)], fill=nd.mau, width=3)
                    t.d.ellipse([xd - 8, ys - 8, xd + 8, ys + 8], fill=nd.mau)
                else:
                    t.d.ellipse([x_nhan - 34, yd - 8, x_nhan - 18, yd + 8], fill=nd.mau)
            return t, r.buoc + ["đường chỉ + nhãn do máy vẽ"]
        if pc == "bien-tap":
            t = self.tam(nd.phu)
            y_cat = min(int(0.47 * S) + self.bu.get("loi_ich", 0), int(0.60 * S))
            r = t.anh(g, (0, 0, S, y_cat), uu=("phu", "vua"), le=0.08)
            y = y_cat + int(0.025 * S)
            if tieu:
                hb, _ = self.tieu(t, tieu, (v["x0"], y, v["x1"], y + int(0.20 * S)), dong=2)
                y = hb[3] + int(0.02 * S)
            n = len(ds)
            o = (v["x1"] - v["x0"]) // n
            for i, x in enumerate(ds):
                cx0 = v["x0"] + i * o
                t.d.text((cx0, y), f"0{i + 1}", font=nd.font(self.co("chu_tieu_de", 6)), fill=nd.mau)
                t.chu.append({"chu": f"0{i + 1}", "co": self.co("chu_tieu_de", 6),
                              "hop": [int(b) for b in t.d.textbbox((cx0, y), f"0{i + 1}", font=nd.font(self.co("chu_tieu_de", 6)))]})
                yy = y + int(self.co("chu_tieu_de", 6) * 1.15)
                t.d.line([(cx0, yy), (cx0 + o - 30, yy)], fill=nd.muc, width=2)
                self.nhan(t, x, (cx0, yy + 12, cx0 + o - 28, v["day"]), dam=False, dong=3, them=4)
            return t, r.buoc + ["dải giấy + số lớn do máy vẽ"]
        if pc == "chia-doi":
            t = self.tam(nd.phu)
            kx = int(0.60 * S)                    # khối màu bên PHẢI ở tấm này (bìa bên trái) — nhịp đổi bên
            r = t.anh(g, (0, 0, kx, S), uu=("tach", "phu", "vua"), le=0.08)
            t.khoi((kx, 0, S, S), nd.mau)
            y = v["tren"] + 20
            if tieu:
                hb, _ = self.tieu(t, tieu, (kx + 36, y, S - 30, y + int(0.42 * S)), mau=nd.tren_mau, dong=4)
                y = hb[3] + int(0.05 * S)
            con = (v["day"] - y) / len(ds)
            for i, x in enumerate(ds):
                t.d.line([(kx + 40, y), (S - 40, y)], fill=tron(nd.tren_mau, nd.mau, 0.5), width=2)
                self.nhan(t, x, (kx + 40, y + 14, S - 40, int(y + con - 6)), mau=nd.tren_mau, dong=2)
                y += con
            return t, r.buoc + ["khối màu + chữ do máy vẽ"]
        if pc == "o-luoi":
            t = self.tam()
            khe = 24
            x_chia = int(0.54 * S)
            r = t.anh(g, (khe, khe, x_chia, S - khe), uu=("tach", "phu", "vua"), le=0.07, bo_goc=34, mau_nen=(255, 255, 255))
            y0 = v["tren"]
            if tieu:
                o = t.khoi((x_chia + khe, y0, S - khe, y0 + int(0.32 * S)), nd.mau, bo=30)
                self.tieu(t, tieu, (o[0] + 24, o[1] + 16, o[2] - 20, o[3] - 14), mau=nd.tren_mau, dong=3, doc="giua")
                y0 = o[3] + khe
            con = (v["day"] - y0 - khe * (len(ds) - 1)) / len(ds)
            for i, x in enumerate(ds):
                o = t.khoi((x_chia + khe, y0, S - khe, y0 + con), (255, 255, 255), bo=30)
                self.so_tron(t, o[0] + 52, (o[1] + o[3]) // 2, 30, str(i + 1))
                self.nhan(t, x, (o[0] + 100, o[1] + 12, o[2] - 18, o[3] - 12), doc="giua")
                y0 += con + khe
            return t, r.buoc + ["ô + số + chữ do máy vẽ"]
        # kinh-lup: ảnh trái + 3 vòng phóng xếp dọc bên phải, nhãn dưới từng vòng
        t = self.tam()
        x_chia = int(0.60 * S)
        y0 = v["tren"]
        if tieu:
            hb, _ = self.tieu(t, tieu, (v["x0"], y0, v["x1"], y0 + int(0.22 * S)), dong=2)
            y0 = hb[3] + int(0.03 * S)
        r = t.anh(g, (0, y0, x_chia, S), uu=("phu", "vua"), le=0.08)
        gc = self.lay_dau("can", "loi_ich", "bia")
        n = len(ds)
        con = (v["day"] - y0) / n
        rr = int(min(con * 0.30, 0.075 * S))
        co_vong = False
        for i, x in enumerate(ds):
            cy = int(y0 + con * (i + 0.5))
            cx = x_chia + 40 + rr
            vp = self.phong(x, gc)
            if vp:     # (vòng 18) chỉ vẽ vòng khi AI đã ghi đúng chỗ của chú thích này trên ảnh
                t.the.append(vong_phong(t.im, gc.im, vp, cx, cy, rr, mau_vien=nd.mau))
                co_vong = True
                self.nhan(t, x, (cx + rr + 22, cy - rr, S - 30, int(y0 + con * (i + 1) - 8)), doc="giua", dong=3, them=0)
            else:
                t.d.ellipse([x_chia + 40, cy - 10, x_chia + 60, cy + 10], fill=nd.mau)
                self.nhan(t, x, (x_chia + 80, int(y0 + con * i + 6), S - 30, int(y0 + con * (i + 1) - 6)), doc="giua", dong=3, them=4)
        return t, r.buoc + (["vòng phóng cắt đúng vùng AI ghi cho từng chú thích (không phóng to nội suy)"] if co_vong else []) + ["nhãn do máy vẽ"]

    # =================================================================================================== bối cảnh
    def boi_canh(self):
        a = self.sp.get("anh", {})
        g = self.lay("boi_canh")
        if g is None:
            return None
        S, v, nd = self.S, self.v, self.nd
        tx = a.get("boi_canh_chu") or ""
        self.dem([tx])
        pc = self.pc
        if pc == "studio":
            t = self.tam()
            y1 = v["day"] - (int(0.16 * S) if tx else 0)
            r = t.anh(g, (int(0.08 * S), v["tren"], int(0.92 * S), y1), uu=("phu", "vua"), le=0.08, bo_goc=36, mau_nen=(240, 240, 238))
            if tx:
                self.tieu(t, tx, (v["x0"], y1 + 18, v["x1"], v["day"] + 8), can="giua", dong=1, doc="giua")
            return t, r.buoc
        if pc == "bien-tap":
            t = self.tam(nd.phu)
            y1 = min(int(0.68 * S) + self.bu.get("boi_canh", 0), int(0.80 * S)) if tx else S
            r = t.anh(g, (0, 0, S, y1), uu=("phu", "vua"), le=0.08)
            if tx:
                t.d.line([(v["x0"], y1 + 30), (v["x0"] + 120, y1 + 30)], fill=nd.mau, width=6)
                self.tieu(t, tx, (v["x0"], y1 + 50, v["x1"], v["day"] + 4), dong=2)
            return t, r.buoc
        if pc == "chia-doi":
            t = self.tam(nd.phu)
            kx = int(0.40 * S)
            r = t.anh(g, (kx, 0, S, S), uu=("phu", "vua"), le=0.08)
            t.khoi((0, 0, kx, S), nd.mau)
            if tx:
                self.tieu(t, tx, (40, v["tren"] + 20, kx - 30, v["day"]), mau=nd.tren_mau, dong=6, doc="giua")
            return t, r.buoc
        if pc == "o-luoi":
            t = self.tam()
            khe = 24
            y1 = min(int(0.62 * S) + self.bu.get("boi_canh", 0), int(0.78 * S))
            r = t.anh(g, (khe, khe, S - khe, y1), uu=("phu", "vua"), le=0.08, bo_goc=34)
            if tx:
                o = t.khoi((khe, y1 + khe, S - khe, v["day"]), (255, 255, 255), bo=30)
                t.khoi((o[0], o[1], o[0] + 16, o[3]), nd.mau, bo=8)        # vạch màu shop đầu ô chữ
                self.tieu(t, tx, (o[0] + 44, o[1] + 6, o[2] - 30, o[3] - 4), dong=2, doc="giua")
            return t, r.buoc
        # kinh-lup: ảnh tràn, một vòng cận ở góc trống (không chạm sản phẩm), chữ dưới
        t = self.tam(nd.phu)
        y1 = min(int(0.72 * S) + self.bu.get("boi_canh", 0), int(0.80 * S)) if tx else S
        r = t.anh(g, (0, 0, S, y1), uu=("phu", "vua"), le=0.10)
        rr = int(0.12 * S)
        cho = None
        vp = self.phong(tx, g) if tx else None     # (vòng 18) vòng chỉ khi AI ghi đúng chỗ chú thích nói tới
        for cx, cy in (((S - rr - 40, v["tren"] + rr + 10), (rr + 40, v["tren"] + rr + 10), (S - rr - 40, y1 - rr - 40),
                        (rr + 40, y1 - rr - 40)) if vp else ()):
            h = [cx - rr - 6, cy - rr - 6, cx + rr + 6, cy + rr + 6]
            if all(giao(h, b) == 0 for b in r.cam) and h[3] <= y1:
                cho = (cx, cy)
                break
        if cho:
            t.the.append(vong_phong(t.im, g.im, vp, cho[0], cho[1], rr, mau_vien=nd.mau))
        if tx:
            self.tieu(t, tx, (v["x0"], y1 + 26, v["x1"], v["day"] + 6), dong=2, doc="giua")
        return t, r.buoc + (["vòng cận cắt từ chính ảnh, đặt ở góc không có sản phẩm"] if cho else [])

    # ================================================================================================== kích thước
    def kich_thuoc(self):
        a = self.sp.get("anh", {})
        kt = a.get("kich_thuoc") or {}
        bang = kt.get("bang") or {}
        if not kt or not (kt.get("cao_cm") or kt.get("rong_cm") or kt.get("dong") or bang.get("dong")):
            return None
        g = self.lay_dau("kich_thuoc", "bia")
        if g is None:
            return None
        S, v, nd = self.S, self.v, self.nd
        tieu = kt.get("tieu_de") or ("Bảng số đo" if bang.get("dong") else "Kích thước thật")
        so = lambda x: (f"{x:g}".replace(".", ",") + " cm") if isinstance(x, (int, float)) else str(x)  # noqa: E731
        dong = kt.get("dong") or []
        self.dem([tieu, kt.get("ghi_chu", "")] + [so(kt[x]) for x in ("cao_cm", "rong_cm") if kt.get(x)] + dong)
        t = self.tam((250, 250, 249) if self.pc in ("studio", "o-luoi") else (self.nd.phu if self.pc != "chia-doi" else (247, 246, 243)))
        # (vòng 18) ảnh ngang thì khối tiêu đề + ảnh + đường đo thấp, đáy trống ⇒ lần dựng lại dời cả khối xuống nửa chỗ trống
        y0 = v["tren"] + 6 + int(self.bu.get("kich_thuoc", 0)) // 2
        hb, _ = self.tieu(t, tieu, (v["x0"], y0, v["x1"], y0 + int(0.12 * S)), dong=1,
                          can="giua" if self.pc in ("studio", "kinh-lup") else "trai")
        y0 = hb[3] + int(0.03 * S)
        if bang.get("dong"):
            # (vòng 17, V5) bảng size: vẽ thành bảng, mỗi ô một số — đọc như bảng, không tính vào trần chữ của tấm
            x_bang = v["x0"] if self.pc != "chia-doi" else int(0.42 * S)
            r = t.anh(g, (int(0.60 * S), y0, v["x1"], v["day"]), uu=("tach", "phu", "vua"), le=0.06, bo_goc=24,
                      mau_nen=(255, 255, 255)) if self.pc != "chia-doi" else t.anh(g, (0, y0, int(0.38 * S), v["day"]),
                                                                                   uu=("tach", "phu", "vua"), le=0.06)
            x1_bang = int(0.57 * S) if self.pc != "chia-doi" else v["x1"]
            self.ve_bang(t, bang, (x_bang, y0, x1_bang, v["day"]))
            return t, r.buoc + ["bảng số đo do máy vẽ theo số chủ shop nhập (⛔ máy tự đo)"]
        if kt.get("ghi_chu"):
            hb2, _ = self.nhan(t, kt["ghi_chu"], (v["x0"], y0, v["x1"], y0 + int(0.07 * S)), mau=(95, 95, 95), dam=False,
                               can="giua" if self.pc in ("studio", "kinh-lup") else "trai", dong=1, them=0)
            y0 = hb2[3] + int(0.02 * S)
        biet = g.tach or bool(g.hop)
        vung = (int(0.08 * S), y0 + 10, int(0.66 * S), v["day"] - int((0.08 if g.tach else 0.15) * S)) if biet else (v["x0"], y0 + 10, int(0.58 * S), v["day"])
        r = t.anh(g, vung, uu=("tach", "phu", "vua"), le=0.06, bo_goc=0 if g.tach else 24, mau_nen=(255, 255, 255))
        mau = nd.mau
        cot = []
        if not r.ro:
            # không biết sản phẩm nằm đâu trong ảnh ⇒ ⛔ kẻ đường đo quanh cả tấm ảnh (khách tưởng cả ảnh dài ngần ấy); ghi số ở cột
            cot = [f"{n} {so(kt[x])}" for n, x in (("Cao", "cao_cm"), ("Rộng", "rong_cm")) if kt.get(x)]
        sp = r.sp[0] if r.ro else None
        if sp and kt.get("cao_cm"):
            x = (sp[2] if r.kieu == "tach" else r.anh[2]) + int(0.05 * S)      # ảnh nguyên nền: đường đo + số nằm ngoài ảnh
            t.d.line([(x, sp[1]), (x, sp[3])], fill=mau, width=4)
            for yy in (sp[1], sp[3]):
                t.d.line([(x - 18, yy), (x + 18, yy)], fill=mau, width=4)
            self.nhan(t, so(kt["cao_cm"]), (x + 26, (sp[1] + sp[3]) // 2 - 60, v["x1"], (sp[1] + sp[3]) // 2 + 60), dong=1,
                      them=12, doc="giua")
        if sp and kt.get("rong_cm"):
            y = (sp[3] if r.kieu == "tach" else r.anh[3]) + int(0.035 * S)
            t.d.line([(sp[0], y), (sp[2], y)], fill=mau, width=4)
            for xx in (sp[0], sp[2]):
                t.d.line([(xx, y - 18), (xx, y + 18)], fill=mau, width=4)
            self.nhan(t, so(kt["rong_cm"]), (sp[0] - 120, y + 14, sp[2] + 120, v["day"] + 4), can="giua", dong=1, them=8)
        for x in dong:
            cot.append(x)
        if cot:
            yy = y0 + 20
            for x in cot:
                hb, _ = self.nhan(t, x, (int(0.62 * S), yy, v["x1"], yy + int(0.16 * S)), dong=2, them=12)
                yy = hb[3] + 30
        return t, r.buoc + ["đường đo + số do máy vẽ theo số chủ shop nhập (⛔ máy tự đo)"]

    def ve_bang(self, t, bang, hop):
        cot = bang.get("cot") or []
        dong = bang.get("dong") or []
        x0, y0, x1, y1 = [int(v) for v in hop]
        if not cot or not dong:
            raise KhongVua("bảng số đo thiếu `cot` hoặc `dong`")
        n_h = len(dong) + 1
        cao = min(int(0.085 * self.S), (y1 - y0) // n_h)
        co_max = int(cao * 0.52)
        if co_max < self.co("chu_toi_thieu"):
            raise KhongVua(f"bảng số đo {len(dong)} dòng không vừa ở cỡ chữ tối thiểu — tách bảng làm hai tấm hoặc bớt dòng")
        rong = (x1 - x0) / len(cot)
        for j, c in enumerate(cot):
            t.khoi((x0 + j * rong, y0, x0 + (j + 1) * rong - 4, y0 + cao - 4), self.nd.mau, ghi=True)
            t.viet(str(c), (x0 + j * rong + 8, y0, x0 + (j + 1) * rong - 12, y0 + cao - 4), self.nd, co_max,
                   self.co("chu_toi_thieu"), self.nd.tren_mau, can="giua", dong_max=1, doc="giua", so=True)
        for i, h in enumerate(dong):
            yy = y0 + (i + 1) * cao
            if i % 2 == 0:
                t.khoi((x0, yy, x1 - 4, yy + cao - 4), tron(self.nd.phu, (255, 255, 255), 0.4), ghi=True)
            for j, c in enumerate(h[:len(cot)]):
                t.viet(str(c), (x0 + j * rong + 8, yy, x0 + (j + 1) * rong - 12, yy + cao - 4), self.nd, co_max,
                       self.co("chu_toi_thieu"), self.nd.toi, can="giua", dong_max=1, doc="giua", dam=j == 0, so=j == 0)

    # =================================================================================================== trong hộp
    def trong_hop(self):
        a = self.sp.get("anh", {})
        mon = a.get("trong_hop") or []
        if len(mon) < 2:
            return None     # một món: không cần tấm này
        g = self.lay("trong_hop")
        if g is None:
            return None
        S, v, nd = self.S, self.v, self.nd
        tieu = a.get("trong_hop_tieu_de") or f"Trong hộp có {len(mon)} món"
        kk = a.get("khong_kem") or []
        self.dem([tieu])
        khop = bool(g.manh) and len(g.manh) == len(mon)
        if not khop:
            # (vòng 17, V10) ảnh có số món khác danh sách ⇒ ⛔ đánh số lên ảnh; danh sách thành gạch đầu dòng, không số
            self.ghi.append(f"tấm trong hộp: ảnh `{os.path.basename(g.p)}` thấy {len(g.manh) or 'không rõ'} món, danh sách ghi "
                            f"{len(mon)} món — máy không đánh số lên ảnh; chụp trải phẳng đủ {len(mon)} món để có số")
        t = self.tam()
        y0 = v["tren"] + 6
        hb, _ = self.tieu(t, tieu, (v["x0"], y0, v["x1"], y0 + int(0.12 * S)), dong=1,
                          can="giua" if self.pc == "studio" else "trai")
        y0 = hb[3] + int(0.03 * S)
        hang_chu = int(self.co("chu_nhan") * 1.3) * math.ceil(len(mon) / 2) + (int(self.co("chu_toi_thieu") * 1.4) if kk else 0)
        tren_so = int(0.06 * S) if khop else 0
        y_anh0, y_anh1 = y0 + tren_so, v["day"] - hang_chu - int(0.03 * S)
        # ít món mà không đánh số được ⇒ ảnh trải hết bề ngang, chữ nằm dưới (cột chữ bên phải sẽ bỏ trống quá nửa tấm)
        cot_ben = self.pc in ("chia-doi", "kinh-lup") and (khop or len(mon) > 3)
        if cot_ben:
            vung = (v["x0"], y_anh0, int(0.62 * S), v["day"])
        else:
            vung = (v["x0"], y_anh0, v["x1"], max(y_anh0 + int(0.30 * S), y_anh1))
        r = t.anh(g, vung, uu=("vua",) if khop or not g.hop else ("phu", "vua"), mo="nen", mau_nen=self.nen_sang(), bo_goc=24)
        if khop:
            s = (r.anh[2] - r.anh[0]) / g.im.width
            for i, b in enumerate(g.manh):
                cx = r.anh[0] + (b[0] + b[2]) / 2 * s
                cy = r.anh[1] + b[1] * s - 34
                if cy - 30 < y0:     # không có chỗ phía trên món ⇒ số đặt dưới món
                    cy = r.anh[1] + b[3] * s + 34
                self.so_tron(t, int(cx), int(cy), 26, str(i + 1))
            r.sp = [[int(r.anh[0] + b[0] * s), int(r.anh[1] + b[1] * s), int(r.anh[0] + b[2] * s), int(r.anh[1] + b[3] * s)]
                    for b in g.manh]
        if cot_ben:
            hop = (int(0.66 * S), y0, v["x1"], v["day"])
            mot_cot = True
        else:
            hop = (v["x0"], vung[3] + int(0.025 * S), v["x1"], v["day"])
            mot_cot = False
        self.chu_giai(t, mon, hop, so=khop, mot_cot=mot_cot)
        if kk:
            t.viet("Không kèm: " + ", ".join(kk), (hop[0], hop[3] - int(self.co("chu_toi_thieu") * 1.3), hop[2], hop[3] + 4),
                   nd, self.co("chu_toi_thieu"), self.co("chu_toi_thieu"), nd.muc, dong_max=1)
        return t, r.buoc + (["số + chú giải do máy vẽ theo danh sách chủ shop nhập"] if khop else ["danh sách món do máy vẽ (không đánh số lên ảnh)"])

    def chu_giai(self, t, mon, hop, so=True, mot_cot=False):
        x0, y0, x1, y1 = hop
        cot = 1 if mot_cot else 2
        rong = (x1 - x0) // cot
        cao = min(int(self.co("chu_nhan") * 1.45), (y1 - y0) // max(1, math.ceil(len(mon) / cot)))
        for i, m in enumerate(mon):
            x = x0 + (i % cot) * rong
            y = y0 + (i // cot) * cao
            r = int(self.co("chu_toi_thieu") * 0.55)
            if so:
                self.so_tron(t, x + r, y + cao // 2, r, str(i + 1), ghi=False)
            else:
                t.d.ellipse([x + r - 8, y + cao // 2 - 8, x + r + 8, y + cao // 2 + 8], fill=self.nd.mau)
            t.viet(m, (x + 2 * r + 14, y, x + rong - 12, y + cao), self.nd, self.co("chu_nhan"), self.co("chu_toi_thieu"),
                   self.nd.toi, dam=False, dong_max=1, doc="giua")

    # ====================================================================================================== cận
    def can(self):
        a = self.sp.get("anh", {})
        tx = a.get("can_chu")
        g = self.lay("can")
        if g is None or not tx:
            return None
        S, v, nd = self.S, self.v, self.nd
        tieu = a.get("can_tieu_de") or ""
        self.dem([tx, tieu])
        b = self.lay("bia")
        pc = self.pc
        t = self.tam()
        t.can = True       # tấm cận: được cắt sát (không phải tấm nào khác)
        vp = self.phong(tx, g) if pc in ("studio", "kinh-lup") and b is not None else None
        if vp:
            # (vòng 18) vòng phóng là nhân vật chính của tấm cận: vòng lớn bên trái đúng vùng AI ghi cho chú thích; ảnh nhỏ bên
            # phải có khung đánh dấu chỗ đó + đường nối; chữ dưới ảnh nhỏ. Lấp đủ khung (BH29: một phần ba dưới trống).
            y = v["tren"] + 6
            if tieu:
                hb, _ = self.tieu(t, tieu, (v["x0"], y, v["x1"], y + int(0.12 * S)), dong=1, can="giua" if pc == "studio" else "trai")
                y = hb[3] + int(0.03 * S)
            cao = v["day"] - y
            rr = max(int(0.16 * S), min(int(0.27 * S), (cao - 24) // 2))
            cx, cy = v["x0"] + rr + 8, y + cao // 2
            xr = cx + rr + int(0.05 * S)
            gn = g
            r = t.anh(gn, (xr, y + 6, v["x1"], y + int(cao * 0.52)), uu=("vua",), le=0.04, bo_goc=20, mau_nen=self.nen_sang())
            sx = (r.anh[2] - r.anh[0]) / gn.im.width
            m = (r.anh[0] + vp[0] * sx, r.anh[1] + vp[1] * sx, r.anh[0] + vp[2] * sx, r.anh[1] + vp[3] * sx)
            t.d.rectangle([int(m[0]), int(m[1]), int(m[2]), int(m[3])], outline=nd.mau, width=4)
            t.d.line([(int(m[0]), int((m[1] + m[3]) / 2)), (cx + int(rr * 0.92), cy - int(rr * 0.35))], fill=nd.mau, width=3)
            t.the.append(vong_phong(t.im, gn.im, vp, cx, cy, rr, mau_vien=nd.mau))
            self.nhan(t, tx, (xr, r.anh[3] + int(0.03 * S), v["x1"], v["day"]), dong=4, them=6)
            return t, r.buoc + ["vòng phóng cắt đúng vùng AI ghi cho chú thích (không phóng to nội suy)", "khung đánh dấu + đường nối do máy vẽ"]
        # bien-tap / chia-doi / o-luoi: ảnh cận tràn vùng ảnh (được cắt — tấm cận), chữ ở vùng riêng ngoài ảnh
        if pc == "chia-doi":
            kx = int(0.62 * S)
            r = t.anh(g, (0, 0, kx, S), uu=("vua",) if not g.hop else ("phu", "vua"), le=0.02)
            t.khoi((kx, 0, S, S), nd.mau)
            y = v["tren"] + 30
            if tieu:
                hb, _ = self.tieu(t, tieu, (kx + 36, y, S - 30, y + int(0.42 * S)), mau=nd.tren_mau, dong=4)
                y = hb[3] + 30
            self.nhan(t, tx, (kx + 36, y, S - 36, v["day"]), mau=nd.tren_mau, dong=4)
            return t, r.buoc + ["cắt cận"]
        y1 = min(int(0.62 * S) + self.bu.get("can", 0), int(0.80 * S))
        khe = 24 if pc == "o-luoi" else 0
        anh_c = g.im
        W, H = anh_c.size
        vung = (khe, khe, S - khe, y1)
        tl = (vung[2] - vung[0]) / (vung[3] - vung[1])
        cw = min(W, H * tl)
        ch = cw / tl
        cx, cy = W / 2, H / 2
        if g.hop:      # tấm cận: khung bám sản phẩm, không bám giữa ảnh
            h_ = g.hop
            cw = min(cw, max(0.92 * max(h_[2] - h_[0], (h_[3] - h_[1]) * tl), min(700, cw)))
            ch = cw / tl
            cx, cy = min(max((h_[0] + h_[2]) / 2, cw / 2), W - cw / 2), min(max((h_[1] + h_[3]) / 2, ch / 2), H - ch / 2)
        anh = anh_c.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize(
            (vung[2] - vung[0], vung[3] - vung[1]), Image.LANCZOS)
        _ra_khung(t.im, anh, vung, 34 if khe else 0)
        t.dat.append(Dat("phu", vung, [], g.buoc() + ["cắt cận quanh sản phẩm" if g.hop else "cắt cận giữa ảnh cận chủ shop chụp"]))
        t.dat[-1].sp = [list(vung)]
        y = y1 + int(0.025 * S)
        if pc == "o-luoi":
            o1 = t.khoi((khe, y1 + khe, int(0.62 * S), v["day"]), nd.mau, bo=30)
            if tieu:
                self.tieu(t, tieu, (o1[0] + 26, o1[1] + 10, o1[2] - 20, o1[3] - 10), mau=nd.tren_mau, dong=3, doc="giua")
            o2 = t.khoi((int(0.62 * S) + khe, y1 + khe, S - khe, v["day"]), (255, 255, 255), bo=30)
            self.nhan(t, tx, (o2[0] + 22, o2[1] + 10, o2[2] - 18, o2[3] - 10), dong=3, doc="giua", them=0)
            return t, t.dat[-1].buoc
        if tieu:
            hb, _ = self.tieu(t, tieu, (v["x0"], y, v["x1"], y + int(0.11 * S)), dong=1)
            y = hb[3] + 10
        self.nhan(t, tx, (v["x0"], y, v["x1"], v["day"] + 4), dam=False, dong=2, them=4)
        return t, t.dat[-1].buoc

    # ================================================================================================== phân loại
    def phan_loai(self, ten_loai):
        a = self.sp.get("anh", {})
        if len(ten_loai) < 2:
            return None
        S, v, nd = self.S, self.v, self.nd
        n = len(ten_loai)
        tieu = a.get("phan_loai_tieu_de") or f"{n} phân loại để chọn"
        self.dem([tieu])
        g = self.lay("phan_loai")
        t = self.tam()
        y0 = v["tren"] + 6
        hb, _ = self.tieu(t, tieu, (v["x0"], y0, v["x1"], y0 + int(0.21 * S)), dong=2, co=self.co("chu_tieu_de", 4))
        y0 = hb[3] + int(0.03 * S)
        if g is not None and g.manh and len(g.manh) == n and n <= 9:
            # mỗi món một ô, tên ĐÚNG như ô phân loại, theo thứ tự trái → phải trên ảnh chụp chung
            cot = 2 if n <= 4 else 3
            hang = math.ceil(n / cot)
            o_w = (v["x1"] - v["x0"]) // cot
            o_h = (v["day"] - y0) // hang
            anh = g.im.convert("RGBA")
            anh.putalpha(g.mask)
            for i, (b, ten) in enumerate(zip(g.manh, ten_loai)):
                x = v["x0"] + (i % cot) * o_w
                y = y0 + (i // cot) * o_h
                if self.pc in ("o-luoi", "chia-doi"):
                    t.khoi((x + 8, y + 8, x + o_w - 8, y + o_h - 8), (255, 255, 255), bo=26, ghi=False)
                manh = anh.crop(b)
                s = min((o_w - 40) / manh.width, (o_h - 110) / manh.height)
                manh = manh.resize((max(1, int(manh.width * s)), max(1, int(manh.height * s))), Image.LANCZOS)
                px, py = int(x + (o_w - manh.width) / 2), int(y + 16 + (o_h - 110 - manh.height) / 2)
                t.im.paste(manh, (px, py), manh)
                t.dat.append(Dat("tach", (px, py, px + manh.width, py + manh.height), [(px, py, px + manh.width, py + manh.height)], []))
                self.nhan(t, ten, (x + 10, y + o_h - 92, x + o_w - 10, y + o_h - 14), can="giua", dong=1, them=4, doc="giua")
            return t, g.buoc() + ["tách từng phân loại từ một ảnh chụp chung", "tên ĐÚNG như ô phân loại"]
        if g is not None and g.manh and len(g.manh) != n:
            # (vòng 17, NT2) ảnh có số món ≠ số phân loại ⇒ ⛔ viết "từ trái sang" dưới ảnh; chỉ ra thẻ tên, ghi rõ việc còn thiếu
            self.ghi.append(f"tấm phân loại: ảnh `{os.path.basename(g.p)}` thấy {len(g.manh)} món, có {n} phân loại — máy KHÔNG "
                            "đặt ảnh này cạnh danh sách màu (khách sẽ tưởng ảnh có đủ màu); chỉ ra thẻ tên. Chụp chung đủ các "
                            "phân loại xếp một hàng để có ảnh từng loại")
        elif g is not None and not g.manh:
            self.ghi.append(f"tấm phân loại: máy không tách được từng món trên ảnh `{os.path.basename(g.p)}` — chỉ ra thẻ tên "
                            "(⛔ ghi \"từ trái sang\" khi không đếm được món)")
        else:
            self.ghi.append("tấm phân loại: chưa có ảnh chụp chung các phân loại — chỉ ra thẻ tên; nên chụp một ảnh đủ các loại")
        # thẻ tên: lưới đều, chữ canh giữa ô (V11), ⛔ vẽ màu/mẫu giả
        hien = ten_loai if n <= 12 else ten_loai[:11] + [f"+{n - 11} phân loại khác"]
        cot = 2 if len(hien) <= 8 else 3
        hang = math.ceil(len(hien) / cot)
        o_w = (v["x1"] - v["x0"]) // cot
        o_h = min(int(0.20 * S), (v["day"] - y0) // hang)
        y_bat = y0 + max(0, ((v["day"] - y0) - o_h * hang) // 2)
        for i, ten in enumerate(hien):
            x = v["x0"] + (i % cot) * o_w
            y = y_bat + (i // cot) * o_h
            t.d.rounded_rectangle([x + 10, y + 10, x + o_w - 10, y + o_h - 10], radius=22, outline=nd.mau, width=4,
                                  fill=(255, 255, 255))
            self.nhan(t, ten, (x + 30, y + 16, x + o_w - 30, y + o_h - 16), can="giua", dong=1, them=18, doc="giua")
        return t, ["thẻ tên phân loại do máy vẽ (không ảnh)"]

    # ================================================================================================== cách dùng
    def cach_dung(self):
        a = self.sp.get("anh", {})
        buoc = (a.get("cach_dung") or [])[:3]
        if len(buoc) < 2:
            return None
        g = self.lay_dau("cach_dung", "boi_canh", "bia")
        if g is None:
            return None
        S, v, nd = self.S, self.v, self.nd
        tieu = a.get("cach_dung_tieu_de") or f"{len(buoc)} bước"
        self.dem([tieu] + buoc)
        pc = self.pc
        n = len(buoc)
        if pc in ("studio", "kinh-lup"):
            t = self.tam()
            y0 = v["tren"] + 6
            hb, _ = self.tieu(t, tieu, (v["x0"], y0, v["x1"], y0 + int(0.12 * S)), dong=1)
            y0 = hb[3] + int(0.05 * S)
            con = (v["day"] - y0) / n
            rr = int(0.05 * S)
            for i, x in enumerate(buoc):
                cy = int(y0 + con * i + rr)
                cx = v["x0"] + rr
                self.so_tron(t, cx, cy, rr, str(i + 1))
                self.nhan(t, x, (cx + rr + 26, cy - rr, int(0.58 * S), int(cy + con - rr - 10)), dong=2, them=6)
                if i < n - 1:
                    t.d.line([(cx, cy + rr + 10), (cx, int(cy + con - rr - 10))], fill=nd.mau, width=3)
            r = t.anh(g, (int(0.62 * S), y0, v["x1"], v["day"]), uu=("tach", "phu", "vua"), le=0.06, bo_goc=24, mau_nen=(255, 255, 255))
            return t, r.buoc + ["số bước + chữ do máy vẽ"]
        if pc == "bien-tap":
            t = self.tam(nd.phu)
            y_cat = min(int(0.52 * S) + self.bu.get("cach_dung", 0), int(0.62 * S))
            r = t.anh(g, (0, 0, S, y_cat), uu=("phu", "vua"), le=0.08)
            y = y_cat + 20
            hb, _ = self.tieu(t, tieu, (v["x0"], y, v["x1"], y + int(0.11 * S)), dong=1)
            y = hb[3] + 18
            o = (v["x1"] - v["x0"]) // n
            for i, x in enumerate(buoc):
                cx0 = v["x0"] + i * o
                f = nd.font(self.co("chu_tieu_de", 30))
                t.d.text((cx0, y - 10), str(i + 1), font=f, fill=tron(nd.mau, nd.phu, 0.35))
                t.chu.append({"chu": str(i + 1), "co": 0, "hop": [int(b) for b in t.d.textbbox((cx0, y - 10), str(i + 1), font=f)]})
                self.nhan(t, x, (cx0 + int(0.075 * S), y + 6, cx0 + o - 16, v["day"]), dam=False, dong=3, them=2)
            return t, r.buoc + ["số lớn + chữ do máy vẽ"]
        if pc == "chia-doi":
            t = self.tam(nd.phu)
            kx = int(0.40 * S)
            r = t.anh(g, (kx, 0, S, S), uu=("tach", "phu", "vua"), le=0.08)
            t.khoi((0, 0, kx, S), nd.mau)
            hb, _ = self.tieu(t, tieu, (40, v["tren"] + 20, kx - 30, v["tren"] + int(0.40 * S)), mau=nd.tren_mau, dong=4)
            y = hb[3] + int(0.05 * S)
            con = (v["day"] - y) / n
            for i, x in enumerate(buoc):
                f = nd.font(self.co("chu_tieu_de", 6), so=True)
                t.d.text((40, y), str(i + 1), font=f, fill=tron(nd.tren_mau, nd.mau, 0.35))
                t.chu.append({"chu": str(i + 1), "co": 0, "hop": [int(b) for b in t.d.textbbox((40, y), str(i + 1), font=f)]})
                self.nhan(t, x, (40 + int(0.08 * S), y + 6, kx - 26, int(y + con - 8)), mau=nd.tren_mau, dam=False, dong=3, them=0)
                y += con
            return t, r.buoc + ["khối màu + chữ do máy vẽ"]
        # o-luoi: ô ảnh trên, ba ô bước xếp ngang dưới
        t = self.tam()
        khe = 24
        o0 = t.khoi((khe, v["tren"], int(0.42 * S), int(0.58 * S)), nd.mau, bo=30)
        self.tieu(t, tieu, (o0[0] + 24, o0[1] + 14, o0[2] - 20, o0[3] - 14), mau=nd.tren_mau, dong=4, doc="giua")
        r = t.anh(g, (int(0.42 * S) + khe, khe, S - khe, int(0.58 * S)), uu=("tach", "phu", "vua"), le=0.06, bo_goc=34,
                  mau_nen=(255, 255, 255))
        y0 = int(0.58 * S) + khe
        o = (S - khe * (n + 1)) / n
        for i, x in enumerate(buoc):
            x0 = khe + i * (o + khe)
            ob = t.khoi((x0, y0, x0 + o, v["day"]), (255, 255, 255), bo=30)
            self.so_tron(t, ob[0] + 50, ob[1] + 52, 30, str(i + 1))
            self.nhan(t, x, (ob[0] + 22, ob[1] + 100, ob[2] - 18, ob[3] - 12), dong=3, them=0)
        return t, r.buoc + ["ô + số + chữ do máy vẽ"]

    # ================================================================================================ giấy tờ thật
    def niem_tin(self):
        a = self.sp.get("anh", {})
        gt = a.get("giay_to") or {}
        if not gt.get("tep"):
            return None    # ⛔ bịa: không có tệp giấy tờ thật thì không có tấm này
        p = os.path.join(self.thu_muc, gt["tep"])
        if not os.path.isfile(p):
            self.loi.append(f"giấy tờ `{gt['tep']}` không có — bỏ tấm giấy tờ (⛔ vẽ giấy giả)")
            return None
        S, v, nd = self.S, self.v, self.nd
        t = self.tam(nd.phu)
        hb, _ = self.tieu(t, gt.get("ten", "Giấy tờ"), (v["x0"], v["tren"] + 6, v["x1"], v["tren"] + int(0.13 * S)), can="giua", dong=1)
        giay = CA.mo_anh(p)
        giay.thumbnail((int(0.80 * S), int(0.58 * S)))
        x0, y0 = (S - giay.width) // 2, hb[3] + int(0.03 * S)
        t.im.paste(giay, (x0, y0))
        t.dat.append(Dat("vua", (x0, y0, x0 + giay.width, y0 + giay.height), [], []))
        if gt.get("so"):
            self.nhan(t, "Số: " + gt["so"], (v["x0"], y0 + giay.height + 20, v["x1"], v["day"]), can="giua", dong=1)
        return t, ["ảnh chụp giấy tờ thật chủ shop đưa", "số ghi đúng như chủ shop nhập"]


# ------------------------------------------------------------------------------------------------------------ ghi
def luu_anh(im, p, tran_mb, k):
    """PNG tối ưu; vượt trần dung lượng ⇒ JPG chất lượng giảm dần (đổi đuôi); vẫn vượt ⇒ lỗi. Trả (đường thật, MB, ghi chú)."""
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    if buf.tell() <= tran_mb * 1024 * 1024:
        with open(p, "wb") as f:  # ghi: p nằm trong thư mục ra đã qua ly_do_cam_ghi (dung_bo)
            f.write(buf.getvalue())
        return p, buf.tell() / 1048576, ""
    q = int(k["jpg_chat_tu"])
    while q >= int(k["jpg_chat_den"]):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True)
        if buf.tell() <= tran_mb * 1024 * 1024:
            p2 = os.path.splitext(p)[0] + ".jpg"
            with open(p2, "wb") as f:  # ghi: cùng thư mục ra đã kiểm
                f.write(buf.getvalue())
            return p2, buf.tell() / 1048576, f"PNG quá {tran_mb:g} MB ⇒ JPG chất lượng {q}"
        q -= 4
    raise KhongVua(f"ảnh {os.path.basename(p)} vượt {tran_mb:g} MB cả khi nén JPG {int(k['jpg_chat_den'])}")


def phong_cach_cua(sp, shop, nganh=None):
    pc, thu_tu, ghi_nganh = bo_nganh(nganh or shop.get("nganh_ma") or "mac_dinh")
    chon = (sp.get("anh") or {}).get("phong_cach")
    if chon in PHONG_CACH:
        pc = chon
    return pc, thu_tu, ghi_nganh


SAN_THU = {"shopee": "shopee", "tiktok-shop": "tiktok"}
# (vòng 18) gợi ý chụp thêm khi một tấm bị bỏ vì chỉ có một ảnh gốc (TikTok đòi mỗi ảnh một góc khác)
GOC_CHUP_THEM = {"boi_canh": "sản phẩm đang được dùng hoặc đặt trong nhà", "can": "cận chất liệu, đường men, mặt vải",
                 "kich_thuoc": "sản phẩm cạnh một vật quen (bàn tay, cuốn sổ) để khách thấy cỡ",
                 "trong_hop": "trải phẳng đủ các món có trong hộp, chụp từ trên xuống", "cach_dung": "từng bước đang dùng",
                 "loi_ich": "mặt sau hoặc nghiêng 45°", "phan_loai": "chụp chung đủ các phân loại xếp một hàng"}
UU_CUNG_ANH = ("can", "kich_thuoc", "loi_ich", "trong_hop", "cach_dung", "phan_loai", "niem_tin")   # cùng ảnh bìa: tấm nào khác bìa nhất đi trước


def cac_san(shop):
    """(vòng 18) Sàn chủ shop chọn (`shop.san`), theo thứ tự cố định. Bản thảo không ghi ⇒ cả hai (bản cũ)."""
    chon = [x for x in (shop.get("san") or []) if x in SAN_THU]
    return [x for x in SAN_THU if x in chon] or list(SAN_THU)


def cho_trong_day(t, S, k):
    """px trống từ nội dung thấp nhất (chữ, thẻ, ảnh) tới dải đáy chừa cho sàn."""
    day = int((1 - k["day_cao"]) * S) - 6
    y = max([c["hop"][3] for c in t.chu] + [h[3] for h in t.the] + [r.anh[3] for r in t.dat] + [0])
    return day - y


def dung_bo(sp, shop, thu_muc_anh, ra, nganh=None, ho_so_p=None):
    """Dựng bộ ảnh một sản phẩm vào ra/<mã>/{shopee,tiktok}/ — CHỈ sàn có trong `shop.san` (vòng 18). Thư mục sàn được DỌN
    trước khi ghi (vòng 17, NT1). Sàn thiếu bìa vì ẢNH (bìa TikTok cần nền trơn) ⇒ không xuất thư mục sàn đó, ghi vào `no`
    (việc chủ còn nợ) — không phải lỗi máy. Trả báo cáo dict."""
    k = khuon()
    pc, thu_tu, ghi_nganh = phong_cach_cua(sp, shop, nganh)
    nd = NhanDien(C.nhan_dien(ho_so_p), pc)
    bo = BoAnh(sp, shop, thu_muc_anh, pc, nd, k)
    ma = sp["ma"]
    goc = os.path.join(ra, ma)
    chon = cac_san(shop)
    bc = {"ma": ma, "phong_cach": pc, "phong_chu": nd.phong_that, "san": chon,
          "tam": {s: [] for s in chon}, "loi": bo.loi, "ghi": bo.ghi, "bo_qua": [], "chup_lai": bo.chup_lai, "no": bo.no,
          "chup_them": [], "dang_duoc": {}}
    for x in nd.ghi:
        bo.ghi.append(x)
    ten_loai = []
    for nhom in (sp.get("shopee", {}).get("phan_loai") or sp.get("tiktok-shop", {}).get("phan_loai") or [])[:1]:
        ten_loai = list(nhom.get("lua_chon") or [])
    tran = {s: min(L.so(s, "anh_dung_luong" if s == "shopee" else "anh_co", "mb"), 99) for s in SAN_THU}
    toi_da = {s: L.so(s, "anh_so_luong") for s in SAN_THU}
    for thu in list(SAN_THU.values()):
        d = os.path.join(goc, thu)
        if os.path.isdir(d):
            shutil.rmtree(d)   # ghi: xoá thư mục ảnh máy dựng của chính sản phẩm này trong thư mục ra đã kiểm — dựng lại được
    for s_ in chon:
        os.makedirs(os.path.join(goc, SAN_THU[s_]), exist_ok=True)
    for x in ("nguon-goc.json", "xem-truoc-luoi.png"):
        if os.path.isfile(os.path.join(goc, x)):
            os.remove(os.path.join(goc, x))   # ghi: xoá tệp máy dựng của sản phẩm này, dựng lại ngay dưới
    nguon_goc = {}
    so = {s: 0 for s in chon}
    tam_chung = {}
    nguon_tam = {}
    vc = bo.vung_cam()

    def xong(vai, kq):
        if kq is None:
            return None
        t, buoc = kq
        loi = t.soat(bo.S, vc)
        if loi:
            raise KhongVua("máy soát: " + "; ".join(sorted(set(loi))))
        return t, buoc

    for vai in thu_tu:
        if vai == "bia":
            continue
        try:
            fn = getattr(bo, vai)
            bo.dung_tam = []
            kq = xong(vai, fn(ten_loai) if vai == "phan_loai" else fn())
            # (vòng 18) một phần ba dưới để trống ⇒ dựng lại tấm với vùng ảnh nới xuống chừng ấy (tấm có ảnh trên, chữ dưới)
            if kq is not None and cho_trong_day(kq[0], bo.S, k) > 0.035 * bo.S:
                bo.bu[vai] = cho_trong_day(kq[0], bo.S, k)
                bo.dung_tam = []
                try:
                    kq2 = xong(vai, fn(ten_loai) if vai == "phan_loai" else fn())
                    if kq2 is not None and cho_trong_day(kq2[0], bo.S, k) < cho_trong_day(kq[0], bo.S, k):
                        kq = kq2
                except KhongVua:
                    pass
                bo.bu.pop(vai, None)
        except KhongVua as e:
            bo.loi.append(f"tấm {TEN_TAM[vai]}: {e}")
            continue
        if kq is None:
            bc["bo_qua"].append(TEN_TAM[vai])
            continue
        tam_chung[vai] = kq
        nguon_tam[vai] = sorted(set(bo.dung_tam))
    # (vòng 18) một ảnh gốc ⛔ nhân thành bảy tấm gần giống nhau: mỗi ảnh gốc nuôi tối đa `tam_them_moi_anh` tấm phụ; tấm bối
    # cảnh chỉ dùng lại đúng ảnh bìa thì bỏ (y như bìa). Bỏ tấm nào ⇒ nhắc chủ chụp thêm góc đó.
    g_bia = bo.lay("bia")
    p_bia = g_bia.p if g_bia is not None else None
    moi = int(k.get("tam_them_moi_anh", 2))
    dem = {}
    giu = set()
    ung_vien = [v for v in thu_tu if v in tam_chung]
    khac = [v for v in ung_vien if set(nguon_tam[v]) - {p_bia}]
    cung = sorted([v for v in ung_vien if v not in khac], key=lambda v: UU_CUNG_ANH.index(v) if v in UU_CUNG_ANH else 99)
    for v in khac + cung:
        chinh = sorted(set(nguon_tam[v]) - {p_bia}) or [p_bia]
        if v == "boi_canh" and chinh == [p_bia]:
            bc["bo_qua"].append(f"{TEN_TAM[v]} (chỉ dùng lại ảnh bìa)")
            bc["chup_them"].append((v, GOC_CHUP_THEM[v]))
            continue
        if dem.get(chinh[0], 0) >= moi:
            bc["bo_qua"].append(f"{TEN_TAM[v]} (ảnh `{os.path.basename(chinh[0])}` đã dùng cho {moi} tấm)")
            if v in GOC_CHUP_THEM:
                bc["chup_them"].append((v, GOC_CHUP_THEM[v]))
            continue
        dem[chinh[0]] = dem.get(chinh[0], 0) + 1
        giu.add(v)
    if bc["chup_them"]:
        bo.ghi.append("chỉ có " + str(len({p for v in giu for p in nguon_tam[v]} | ({p_bia} if p_bia else set())))
                      + " ảnh gốc ⇒ máy chỉ ra " + str(len(giu) + 1) + " tấm khác nhau (TikTok Shop đòi mỗi ảnh một góc). Chụp thêm: "
                      + "; ".join(g for _, g in bc["chup_them"]))
    for san in chon:
        thu = SAN_THU[san]
        try:
            kq = xong("bia", bo.bia(san))
        except KhongVua as e:
            bo.loi.append(f"bìa {C.SAN_TEN[san]}: {e}")
            kq = None
        if kq is None:
            bc["dang_duoc"][san] = False
            os.rmdir(os.path.join(goc, thu))   # ghi: thư mục rỗng máy vừa tạo; sàn không có bìa ⇒ không để thư mục ảnh thiếu bìa
            continue
        bc["dang_duoc"][san] = True
        ds = [("bia", *kq)] + [(v, *tam_chung[v]) for v in thu_tu if v in giu]
        for i, (vai, t, buoc) in enumerate(ds[:toi_da[san]]):
            p = os.path.join(goc, thu, f"{i + 1:02d}-{vai.replace('_', '-')}.png")
            p_that, mb, gc = luu_anh(t.im.convert("RGB"), p, tran[san], k)
            rel = os.path.relpath(p_that, ra).replace(os.sep, "/")
            so[san] += 1
            bc["tam"][san].append(rel)
            g_dung = sorted({os.path.basename(x) for x in nguon_tam[vai]}) if vai != "bia" else \
                ([os.path.basename(p_bia)] if p_bia else [])
            ng = {"tam": vai, "san": san, "phong_cach": pc, "anh_goc": g_dung, "buoc": buoc, "ai_tao": "không",
                  "chu": t.chu, "co": [t.im.width, t.im.height], "mb": round(mb, 3), "ghi_chu": gc}
            ng.update(t.ghi_nguon())
            nguon_goc[rel] = ng
        if len(ds) > toi_da[san]:
            bo.ghi.append(f"{C.SAN_TEN[san]}: dựng {len(ds)} tấm, sàn nhận tối đa {toi_da[san]} — bỏ tấm cuối")
    # nợ thiếu bìa ghi kèm mã + tên để màn hình, DOC-TRUOC, trang tổng kết nói đúng món nào, sàn nào
    for n in bo.no:
        n.setdefault("ma", ma)
        n.setdefault("ten", sp.get("ten_goi") or ma)
    # xem trước bìa trong lưới kết quả (thu về ~180 px)
    try:
        o = int(k["luoi_xem"])
        bias = [os.path.join(ra, bc["tam"][s_][0]) for s_ in chon if bc["tam"][s_]]
        if bias:
            luoi = Image.new("RGB", (o * len(bias) + 10 * (len(bias) + 1), o + 20), (245, 245, 245))
            for j, bp in enumerate(bias):
                luoi.paste(Image.open(bp).resize((o, o), Image.LANCZOS), (10 + j * (o + 10), 10))
            luoi.save(os.path.join(goc, "xem-truoc-luoi.png"))  # ghi: goc nằm trong ra đã kiểm
    except OSError:
        pass
    with open(os.path.join(goc, "nguon-goc.json"), "w", encoding="utf-8") as f:  # ghi: goc nằm trong ra đã kiểm
        json.dump(nguon_goc, f, ensure_ascii=False, indent=1)
    bc["cham"] = {vai: {"tep": os.path.basename(g.p), "muc": g.cham["muc"], "loi": g.cham["loi"], "sua": g.da_sua,
                        "tach_nen": g.tach, "cach_tach": g.cach, "biet_cho_sp": bool(g.hop),
                        "khong_lam_bia": g.cham.get("khong_lam_bia", "")}
                  for vai, g in bo.anh.items() if g}
    bc["so_tam"] = so
    if ghi_nganh:
        bc["ghi_nganh"] = ghi_nganh
    return bc


# ------------------------------------------------------------------------------------------------- ảnh của shop
def anh_shop(shop, cac_sp, thu_muc_anh_cua, ra, ho_so_p=None):
    """Ảnh đại diện (vuông) + ảnh bìa shop (ngang) vào ra/shop/. Logo thật (ô nhan_dien) thì đặt logo; không có ⇒ chữ tên
    shop trên màu thương hiệu, ⛔ máy tự vẽ logo. Bìa: tên shop + tối đa 3 sản phẩm thật đã tách nền. Trả báo cáo dict."""
    k = khuon()
    pc, _, _ = bo_nganh(shop.get("nganh_ma") or "mac_dinh")
    nd_o = C.nhan_dien(ho_so_p)
    nd = NhanDien(nd_o, pc)
    goc = os.path.join(ra, "shop")
    os.makedirs(goc, exist_ok=True)
    bc = {"tam": [], "ghi": list(nd.ghi), "loi": []}
    ten = (shop.get("ten_shop") or "").strip()
    logo = None
    lp = (nd_o or {}).get("logo") if nd_o else None
    if lp and not str(lp).lower().startswith("chưa"):
        for g in (C.GOC, C.PHONG):
            if os.path.isfile(os.path.join(g, lp)):
                logo = Image.open(os.path.join(g, lp)).convert("RGBA")
                break
        if logo is None:
            bc["ghi"].append(f"ô nhan_dien ghi logo `{lp}` nhưng không thấy tệp — dùng chữ tên shop")
    D = int(k["dai_dien_canh"])
    if logo is not None:
        im = Image.new("RGB", (D, D), (255, 255, 255))
        lg = logo.copy()
        lg.thumbnail((int(D * 0.62), int(D * 0.62)), Image.LANCZOS)
        im.paste(lg, ((D - lg.width) // 2, (D - lg.height) // 2), lg)
        buoc = ["logo thật của shop đặt giữa nền trắng"]
    else:
        im = Image.new("RGB", (D, D), nd.mau)
        d = ImageDraw.Draw(im)
        m = int(D * 0.17)   # sàn cắt tròn ⇒ chữ nằm trong hình vuông nội tiếp
        ve_chu(d, ten, (m, m, D - m, D - m), nd, int(D * 0.20), int(D * 0.07), nd.tren_mau, can="giua", dong_max=3, doc="giua")
        buoc = ["chữ tên shop trên màu thương hiệu (chưa có logo — máy không tự vẽ logo)"]
    p, mb, gc = luu_anh(im, os.path.join(goc, "anh-dai-dien.png"), L.so("shopee", "anh_dung_luong", "mb"), k)
    bc["tam"].append({"tep": os.path.relpath(p, ra).replace(os.sep, "/"), "co": [D, D], "buoc": buoc})
    W, H = int(k["bia_shop_rong"]), int(k["bia_shop_cao"])
    im = Image.new("RGB", (W, H), nd.phu)
    d = ImageDraw.Draw(im)
    x_chu0, x_chu1 = int(W * 0.20), int(W * 0.56)     # chữ trong 60% giữa: sàn cắt hai mép vẫn còn chữ
    ve_chu(d, ten, (x_chu0, int(H * 0.22), x_chu1, int(H * 0.56)), nd, int(H * 0.17), int(H * 0.08), nd.muc, dong_max=2)
    cau = shop.get("bia_shop_chu") or ""
    if cau:
        if dem_chu(cau) > k["so_chu_tam"]:
            bc["loi"].append(f"chữ bìa shop `{cau}` {dem_chu(cau)} chữ > {int(k['so_chu_tam'])} — rút ngắn")
        else:
            ve_chu(d, cau, (x_chu0, int(H * 0.60), x_chu1, int(H * 0.82)), nd, int(H * 0.075), int(H * 0.05),
                   (50, 50, 50), dam=False, dong_max=2)
    cat, nguyen = [], []
    for sp in cac_sp:
        if len(cat) >= 3:
            break
        tm = thu_muc_anh_cua(sp)
        vai = (sp.get("anh") or {}).get("vai") or {}
        p_bia = os.path.join(tm, vai["bia"]) if tm and vai.get("bia") else None
        if not p_bia or not os.path.isfile(p_bia):
            continue
        try:
            g = AnhGoc(p_bia, vung_sp=doc_vung_sp(sp, vai["bia"]))
        except CA.AnhKhongDoc:
            continue
        if g.tach:
            cat.append(g.cat())
        elif len(nguyen) < 2:
            nguyen.append(g)
    da = len(cat)
    if cat:   # xếp hàng ngang trong 0.60–0.96·W, cùng chiều cao, cách nhau 3%, không chồng lên nhau
        cao = H * 0.72
        rong = [c.width * cao / c.height for c in cat]
        cho = W * 0.36 - W * 0.03 * (len(cat) - 1)
        if sum(rong) > cho:
            cao *= cho / sum(rong)
            rong = [r * cho / sum(rong) for r in rong]
        x = W * 0.60 + (cho - sum(rong)) / 2
        for c, r in zip(cat, rong):
            c2 = c.resize((max(1, int(r)), max(1, int(cao))), Image.LANCZOS)
            px, py = int(x), int(H * 0.52 - cao / 2)
            bong_do(im, (px, py, px + c2.width, py + c2.height))
            im.paste(c2, (px, py), c2)
            x += r + W * 0.03
    kieu = "tách nền"
    if not da and nguyen:
        # (vòng 18) không tách được nền (Bản Miễn phí, ảnh nền bừa) ⇒ dùng ảnh nguyên nền, sản phẩm nằm trọn trong khung cắt —
        # BH29: bìa shop gần như trắng, chỉ có tên tiệm ở góc
        # một ảnh lớn sát mép phải, lấy món đầu của shop (chia hai ảnh thì mỗi ảnh chỉ còn bằng cái tem)
        for g in nguyen:
            try:
                dat_anh(im, g, (int(W * 0.58), 0, W, H), uu=("phu", "vua"), le=0.04, mau_nen=nd.phu)
                da = 1
                break
            except KhongVua:
                pass
        kieu = "ảnh nguyên nền"
    if not da:
        bc["ghi"].append("bìa shop: chưa có ảnh sản phẩm — bìa chỉ có chữ")
    p, mb, gc = luu_anh(im, os.path.join(goc, "anh-bia-shop.png"), L.so("shopee", "anh_dung_luong", "mb"), k)
    bc["tam"].append({"tep": os.path.relpath(p, ra).replace(os.sep, "/"), "co": [W, H],
                      "buoc": [f"tên shop + {da} sản phẩm thật ({kieu}) trên màu phụ thương hiệu"]})
    bc["ghi"].append("cỡ ảnh đại diện / ảnh bìa shop chưa đối chiếu với sàn — khi tải lên, xem cỡ sàn ghi ở ô tải ảnh; "
                     "lệch thì sửa dòng dai_dien_canh, bia_shop_rong, bia_shop_cao trong du-lieu/khuon-anh.tsv rồi dựng lại")
    return bc


def main():
    ap = argparse.ArgumentParser(description="Ghép bộ ảnh sàn từ ảnh chụp thật")
    ap.add_argument("ban_thao")
    ap.add_argument("--ra", required=True)
    ap.add_argument("--chi")
    a = ap.parse_args()
    if Image is None:
        print(f"HỎNG: thiếu Pillow hoặc numpy — `{C.cach_cai_anh()}`")
        return C.MA_HONG
    ld = C.kiem_thu_muc_ra(a.ra)
    if ld:
        print("HỎNG: --ra", ld)
        return C.MA_HONG
    bt = C.doc_json(a.ban_thao)
    goc_bt = os.path.dirname(os.path.abspath(a.ban_thao))
    loi = 0
    for sp in bt.get("san_pham", []):
        if a.chi and sp.get("ma") != a.chi:
            continue
        tm = C.tim_thu_muc_anh(sp.get("anh_chup") or "", goc_bt)
        bc = dung_bo(sp, bt.get("shop", {}), tm, a.ra)
        print(f"{sp['ma']}: " + " · ".join(f"{C.SAN_TEN[s]} {n} tấm" for s, n in bc["so_tam"].items()) + f" · {bc['phong_cach']}")
        for x in bc["loi"]:
            print("  ✗", x)
        for x in bc["no"]:
            print(f"  ⏳ {C.SAN_TEN.get(x.get('san'), '')} chưa đăng được — {x['ly_do']}. {x['cach']}")
        for x in bc["ghi"]:
            print("  ⚠", x)
        loi += len(bc["loi"])
    return C.MA_TRUOT if loi else C.MA_DAT


if __name__ == "__main__":
    sys.exit(main())

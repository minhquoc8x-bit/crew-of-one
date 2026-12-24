#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""to_xem.py — TỜ XEM CHUNG một bộ shop: mỗi tờ 4 tấm, ô 760 px, có nhãn (vòng 18).

    py -B phong/shop-san/cong-cu/to_xem.py <thư mục bộ shop>

Vì sao: thợ và Điều phối từng mở từng tấm PNG 1200 px (33 lần chỉ trong một lượt) — mỗi lần mở là một lượt đọc ảnh. Tờ này gom
4 tấm một lần mở; ô 760 px đủ to để thấy viền tách nền, chữ đè, sản phẩm cụt (ô 480 px từng giấu lỗi tách nền). Một tờ cho mỗi
món: bộ Shopee + ảnh bìa TikTok Shop (tấm phụ TikTok giống hệt tấm phụ Shopee nên không lặp), thêm tờ ảnh shop. Mở tờ trước,
chỉ mở riêng tấm nghi ngờ. `dung_shop.py` tự gọi máy này cuối lượt dựng.
Ghi vào `<bộ shop>/xem/`. Cần Pillow. Mã thoát: 0 có tờ · 1 bộ chưa có tấm nào · 2 hỏng.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402

O = 760          # cạnh ô
CUOT = 4         # số tấm mỗi tờ (2 × 2: tờ ≤ 1568 px, mở ra không bị thu nhỏ)


def _to(ra, ten, cac, tieu):
    from PIL import Image, ImageDraw
    import ghep_anh as G
    f = G.NhanDien(None, "studio").font(26, False)
    ds = []
    for i in range(0, len(cac), CUOT):
        nhom = cac[i:i + CUOT]
        cot = 2 if len(nhom) > 1 else 1
        hang = (len(nhom) + cot - 1) // cot
        to = Image.new("RGB", (cot * (O + 12) + 12, 44 + hang * (O + 46)), (255, 255, 255))
        d = ImageDraw.Draw(to)
        d.text((12, 8), tieu + (f" · tờ {i // CUOT + 1}" if len(cac) > CUOT else ""), font=f, fill=(20, 20, 20))
        for j, (nhan, p) in enumerate(nhom):
            x, y = 12 + (j % cot) * (O + 12), 44 + (j // cot) * (O + 46)
            im = Image.open(p).convert("RGB")
            im.thumbnail((O, O), Image.LANCZOS)
            to.paste(im, (x, y + 36))
            d.rectangle([x - 1, y + 35, x + im.width, y + 36 + im.height], outline=(200, 0, 200), width=2)
            d.text((x, y + 4), nhan, font=f, fill=(90, 90, 90))
        p_ra = os.path.join(ra, "xem", f"{ten}{'' if i == 0 else '-' + str(i // CUOT + 1)}.jpg")
        to.save(p_ra, quality=86)   # ghi: thư mục <bộ shop>/xem/ — bộ shop đã qua kiem_thu_muc_ra (lam)
        ds.append(os.path.relpath(p_ra, ra).replace(os.sep, "/"))
    return ds


def lam(ra, bc):
    """Ghi các tờ xem của bộ shop `ra` (bao-cao-dung `bc`). Trả [đường tương đối từ bộ shop]."""
    ld = C.kiem_thu_muc_ra(ra)
    if ld:
        raise SystemExit(f"HỎNG: {ld}")
    thu = os.path.join(ra, "xem")
    os.makedirs(thu, exist_ok=True)
    for x in os.listdir(thu):
        if x.endswith(".jpg"):
            os.remove(os.path.join(thu, x))   # ghi: xoá tờ xem cũ máy này ghi (thư mục ra đã kiểm), ghi lại ngay dưới
    ra_ds = []
    for r in bc.get("san_pham") or []:
        tam = r.get("tam") or {}
        cac = [(f"Shopee · {t.split('/')[-1]}", os.path.join(ra, t)) for t in tam.get("shopee") or []]
        tt = tam.get("tiktok-shop") or []
        if cac and tt:
            cac.append((f"TikTok Shop · {tt[0].split('/')[-1]} (tấm phụ giống Shopee)", os.path.join(ra, tt[0])))
        elif tt:
            cac = [(f"TikTok Shop · {t.split('/')[-1]}", os.path.join(ra, t)) for t in tt]
        if cac:
            ra_ds += _to(ra, r["ma"], cac, f"{r['ma']} · {len(cac)} tấm")
    shop = [(x["tep"].split("/")[-1], os.path.join(ra, x["tep"])) for x in (bc.get("anh_shop") or {}).get("tam") or []]
    if shop:
        ra_ds += _to(ra, "shop", shop, "Ảnh shop")
    return ra_ds


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return C.MA_HONG
    try:
        bc = C.doc_json(os.path.join(argv[0], "bao-cao-dung.json"))
        ds = lam(argv[0], bc)
    except (OSError, ValueError) as e:
        print(f"HỎNG — {e} (chạy dung_shop.py trước)")
        return C.MA_HONG
    for x in ds:
        print(os.path.join(argv[0], x))
    print(("XONG" if ds else "TRƯỢT") + f" — {len(ds)} tờ xem")
    return C.MA_DAT if ds else C.MA_TRUOT


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

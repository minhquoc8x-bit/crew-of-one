#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kiem_bai_san.py — máy chấm bài đăng sản phẩm và hồ sơ shop trên Shopee / TikTok Shop.

Đọc bản thảo `ban-thao/<shop>.json` (khuôn ở `phong/shop-san/mau/ban-thao-mau.json`), soi từng chữ sẽ dán lên sàn:
  - con số của sàn (độ dài tên, mô tả, số hashtag, số nhóm phân loại…) đọc từ `du-lieu/luat-san.tsv` — ⛔ gõ số trong mã;
  - chữ cấm chung / riêng / ngành, lời hứa hoàn tiền theo kết quả, khối khuyến cáo bắt buộc: dùng CHUNG máy soi bài
    của phòng Nội dung social (`soi_bai_fb.soi_mot`) — một bộ luật chữ cho cả Facebook lẫn sàn;
  - kéo khách ra ngoài sàn (số điện thoại, link, Zalo, @, mã QR…), lời hứa doanh số / thứ hạng, bằng chứng bịa
    ("đã bán 10k", "5 sao", "100% khách") và chữ khuyến mãi trong tên;
  - ô còn để "chủ shop điền" ⇒ báo việc của người, không chặn.

    py -B phong/shop-san/cong-cu/kiem_bai_san.py <ban-thao.json> [--json]

Mã thoát: 0 = ĐẠT (có thể còn dòng XEM) · 1 = có dòng CHẶN · 2 = không đọc được bản thảo / luật sàn.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402
import luat_san as L  # noqa: E402

sys.path.insert(0, os.path.join(C.GOC, "phong", "noi-dung-social", "cong-cu"))
try:
    import soi_bai_fb as SB  # noqa: E402
except Exception:  # pragma: no cover — gói thiếu phòng Nội dung social thì chỉ còn các luật riêng của sàn
    SB = None

# mã của máy soi bài Facebook không áp cho bài trên sàn (tên thương hiệu đầu bài, độ dài 80–200 chữ, cách gọi khách…)
BO_QUA_SB = {"thieu-ten", "ten-qua-sau", "xung-ho", "qua-dai", "qua-ngan", "anh-ten-don-vi-khac", "chua-viet",
             "thieu-moc-van", "van-cung-dong", "chua-tick-co-van"}
RE_HUA_BAN = re.compile(r"(?i)(bán chạy( nhất)?|top\s*\d+|số\s*1\b|hot nhất|cháy hàng|đắt như tôm|cam kết (doanh số|lên top|"
                        r"bán được|ra đơn)|lên top|đứng đầu|nhiều người mua nhất)")
RE_BANG_CHUNG = re.compile(r"(?i)(đã bán\s*[\d.,]+\s*(k|nghìn|ngàn)?|[\d.,]+\s*(k|nghìn|ngàn)?\s*(lượt bán|đơn đã bán)|"
                           r"\b5\s*sao\b|100\s*%\s*(khách|người)|[\d.,]+\s*(k|nghìn)?\s*đánh giá tốt|trước\s*(và|-|/)\s*sau)")
RE_KHUYEN_MAI = re.compile(r"(?i)(\d+\s*%\s*(off|giảm)|giảm giá|sale|freeship|miễn phí vận chuyển|xả kho|khuyến mãi|"
                           r"mua \d+ tặng \d+|flash ?sale|giá sốc|rẻ vô địch|hoàn xu)")
RE_DOI_DANH_GIA = re.compile(r"(?i)((tặng|hoàn|giảm|thưởng|đổi|quà|voucher|xu)[^.!?\n]{0,40}(đánh giá|review|feedback|5 sao|năm sao|"
                             r"sửa phản hồi)|(đánh giá|review|5 sao)[^.!?\n]{0,30}(nhận|được tặng|được hoàn|để được|tặng))")
RE_SO_SANH_NHAT = re.compile(r"(?i)\b(tốt|rẻ|đẹp|chạy|hay|xịn|chuẩn|hot|mạnh|an toàn|hiệu quả|cao cấp|lành|xịn)\s+nhất\b")
RE_CHO_NGUOI = re.compile(r"(?i)chủ shop điền|chưa điền|\{\{[A-Z_]+\}\}")
TEN_SAN_KHAC = {"shopee": ("lazada", "tiki", "tiktok", "sendo", "facebook"),
                "tiktok-shop": ("shopee", "lazada", "tiki", "sendo", "facebook", "tiktok")}


DUNG = set()   # các dòng luật đã dùng ⇒ cảnh báo dòng quá hạn kiểm lại


def _dong(san, muc):
    try:
        d = L.dong(san, muc)
    except L.ThieuLuat:
        return None
    DUNG.add((san, muc))
    return d


def _gt(san, muc):
    d = _dong(san, muc)
    return d["gia_tri"] if d and d["gia_tri"] != "-" else ""


def _so(san, muc, kieu="so"):
    if not _dong(san, muc):
        return None
    return L.so(san, muc, kieu)


def _ds(san, muc):
    return L.danh_sach(san, muc) if _dong(san, muc) else []


def _dem_tu(s):
    return len(re.findall(r"\S+", s or ""))


def _chu_ten(ten):
    return len(C.nfc(ten).strip())


def soi_chu(ten_o, chu, chan, xem, san):
    """Luật chữ áp cho mọi ô sẽ dán lên sàn."""
    if not chu:
        return
    for loi in C.soi_ra_ngoai(chu):
        chan.append((ten_o, loi))
    m = RE_HUA_BAN.search(chu)
    if m:
        chan.append((ten_o, f"lời hứa doanh số / thứ hạng `{m.group(0)}` — ⛔ hứa bán chạy, lên top"))
    m = RE_BANG_CHUNG.search(chu)
    if m:
        chan.append((ten_o, f"bằng chứng chưa có thật `{m.group(0)}` — số bán, số sao, ảnh trước/sau chỉ ghi khi có thật và "
                            "do sàn hiển thị, không tự viết vào bài"))
    m = RE_DOI_DANH_GIA.search(chu)
    if m:
        chan.append((ten_o, f"đổi quà / tiền lấy đánh giá `{m.group(0)[:60]}` — hai sàn cấm mọi phần thưởng để đổi đánh giá"))
    if RE_CHO_NGUOI.search(chu):
        xem.append((ten_o, "còn ô chờ chủ shop điền (`chủ shop điền` / `chưa điền`) — điền trước khi dán"))
    if SB is not None:
        try:
            c, x = SB.soi_mot(ten_o, chu, ca_tep=True)
        except Exception as e:  # pragma: no cover
            xem.append((ten_o, f"máy soi chữ cấm chung lỗi ({e}) — người đọc lại chữ cấm"))
            return
        for ma, loi in c:
            if ma not in BO_QUA_SB:
                chan.append((ten_o, f"[{ma}] {loi}"))
        for ma, loi in x:
            if ma not in BO_QUA_SB:
                xem.append((ten_o, f"[{ma}] {loi}"))


def kiem_shop(shop, ls, chan, xem):
    ten = (shop.get("ten_shop") or "").strip()
    if not ten:
        chan.append(("ten_shop", "chưa có tên shop"))
    else:
        toi_da = _so("tiktok-shop", "giay_to_ten_shop", "so")
        if toi_da and _chu_ten(ten) > toi_da:
            chan.append(("ten_shop", f"tên shop {_chu_ten(ten)} ký tự > {toi_da:g} ({L.nguon('tiktok-shop', 'giay_to_ten_shop')})"))
        thap = ten.lower()
        if re.search(r"https?|\.com|\.vn", thap) or any(s in thap for s in ("shopee", "lazada", "tiki", "tiktok")):
            chan.append(("ten_shop", "tên shop không được chứa tên sàn, http hay .com"))
    for san in shop.get("san") or []:
        if san not in C.SAN_TEN:
            chan.append(("san", f"sàn `{san}` chưa hỗ trợ — chỉ shopee, tiktok-shop"))
    for san, chu in (shop.get("gioi_thieu") or {}).items():
        soi_chu(f"giới thiệu shop {C.SAN_TEN.get(san, san)}", chu, chan, xem, san)
    for k, chu in (shop.get("tra_loi_tu_dong") or {}).items():
        soi_chu(f"tin trả lời tự động `{k}`", chu, chan, xem, "shopee")
    for k, chu in (shop.get("chinh_sach") or {}).items():
        soi_chu(f"chính sách `{k}`", chu, chan, xem, "shopee")


def kiem_shopee(sp, b, ls, chan, xem):
    ten = b.get("ten") or ""
    o = f"{sp['ma']} · Shopee"
    if not ten.strip():
        chan.append((o + " · tên", "chưa có tên"))
    toi_da = _so("shopee", "ten_sp_do_dai", "so")
    if toi_da and _chu_ten(ten) > toi_da:
        chan.append((o + " · tên", f"tên {_chu_ten(ten)} ký tự > {toi_da:g} (luat-san.tsv: ten_sp_do_dai)"))
    for t in _ds("shopee", "ten_sp_tu_cam") + _ds("shopee", "loi_khoa_tu_khoa"):
        if t.lower() == "nhất":   # "đồng nhất", "thống nhất" là chữ thường; cấm là so sánh nhất ("tốt nhất", "rẻ nhất")
            if RE_SO_SANH_NHAT.search(ten):
                chan.append((o + " · tên", f"tên dùng so sánh nhất `{RE_SO_SANH_NHAT.search(ten).group(0)}`"))
            continue
        if re.search(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", ten.lower()):
            chan.append((o + " · tên", f"tên chứa chữ sàn cấm `{t}`"))
    if RE_KHUYEN_MAI.search(ten):
        chan.append((o + " · tên", f"chữ khuyến mãi trong tên `{RE_KHUYEN_MAI.search(ten).group(0)}` — khuyến mãi bật trong "
                                   "Kênh Người Bán, không ghi vào tên"))
    if re.search(r"[!*#@$^~{}<>;%]{1}", ten):
        xem.append((o + " · tên", "tên có ký tự đặc biệt — sàn yêu cầu tên không dùng ký tự đặc biệt"))
    mo = b.get("mo_ta") or ""
    toi_da = _so("shopee", "mo_ta", "so")
    if toi_da and len(mo) > toi_da:
        chan.append((o + " · mô tả", f"mô tả {len(mo)} ký tự > {toi_da:g} (luat-san.tsv: mo_ta)"))
    tag = re.findall(r"(?<!\w)#\w+", mo)
    toi_da = _so("shopee", "mo_ta_hashtag", "so")
    if toi_da and len(tag) > toi_da:
        chan.append((o + " · mô tả", f"{len(tag)} hashtag > {toi_da:g}"))
    if not tag:
        xem.append((o + " · mô tả", "mô tả chưa có hashtag — sàn yêu cầu gắn hashtag liên quan"))
    pl = b.get("phan_loai") or []
    toi_da = _so("shopee", "phan_loai_so_nhom", "so")
    if toi_da and len(pl) > toi_da:
        chan.append((o + " · phân loại", f"{len(pl)} nhóm phân loại > {toi_da:g}"))
    soi_chu(o + " · tên", ten, chan, xem, "shopee")
    soi_chu(o + " · mô tả", mo, chan, xem, "shopee")
    for k, v in (b.get("thuoc_tinh") or {}).items():
        if RE_CHO_NGUOI.search(str(v)):
            xem.append((o + f" · thuộc tính `{k}`", "chủ shop điền (máy không đoán)"))


def kiem_tiktok(sp, b, ls, ten_shop, chan, xem):
    ten = b.get("ten") or ""
    o = f"{sp['ma']} · TikTok Shop"
    toi_thieu = _so("tiktok-shop", "ten_sp_toi_thieu", "so")
    if toi_thieu and _chu_ten(ten) < toi_thieu:
        chan.append((o + " · tên", f"tên {_chu_ten(ten)} ký tự < {toi_thieu:g} (luat-san.tsv: ten_sp_toi_thieu)"))
    kn = _so("tiktok-shop", "ten_sp_khuyen_nghi", "so")
    if kn and _chu_ten(ten) > kn:
        xem.append((o + " · tên", f"tên {_chu_ten(ten)} ký tự > {kn:g} khuyến nghị"))
    thap = ten.lower()
    if ten_shop and ten_shop.lower() in thap:
        chan.append((o + " · tên", "tên có tên người bán — TikTok Shop cấm tên người bán trong tên sản phẩm"))
    for s in TEN_SAN_KHAC["tiktok-shop"]:
        if re.search(r"(?<!\w)" + s + r"(?!\w)", thap):
            chan.append((o + " · tên", f"tên có tên sàn `{s}`"))
    if RE_KHUYEN_MAI.search(ten):
        chan.append((o + " · tên", f"chữ khuyến mãi trong tên `{RE_KHUYEN_MAI.search(ten).group(0)}`"))
    mo = b.get("mo_ta") or ""
    toi_thieu = _so("tiktok-shop", "mo_ta", "so")
    if toi_thieu and _dem_tu(mo) < toi_thieu:
        chan.append((o + " · mô tả", f"mô tả {_dem_tu(mo)} từ < {toi_thieu:g} từ"))
    toi_da = _so("tiktok-shop", "mo_ta_diem_ban", "so")
    for i, d in enumerate(b.get("diem_ban") or [], 1):
        if toi_da and len(d) > toi_da:
            chan.append((o + f" · điểm bán {i}", f"{len(d)} ký tự > {toi_da:g}"))
        soi_chu(o + f" · điểm bán {i}", d, chan, xem, "tiktok-shop")
    pl = b.get("phan_loai") or []
    toi_da = _so("tiktok-shop", "phan_loai", "so")
    if toi_da and len(pl) > toi_da:
        chan.append((o + " · phân loại", f"{len(pl)} tầng phân loại > {toi_da:g}"))
    tt = b.get("thuoc_tinh") or {}
    if _gt("tiktok-shop", "loi_khoa_xuat_xu"):
        for k in ("Xuất xứ", "Nhà sản xuất"):
            if not str(tt.get(k, "")).strip():
                chan.append((o + " · thuộc tính", f"thiếu `{k}` — {L.nguon('tiktok-shop', 'loi_khoa_xuat_xu') or 'bắt buộc'}"))
    for k, v in tt.items():
        if RE_CHO_NGUOI.search(str(v)):
            xem.append((o + f" · thuộc tính `{k}`", "chủ shop điền (máy không đoán)"))
    soi_chu(o + " · tên", ten, chan, xem, "tiktok-shop")
    soi_chu(o + " · mô tả", mo, chan, xem, "tiktok-shop")


def kiem_nganh(bt, ls, xem):
    """Giấy tờ / điều kiện ngành theo luat-san.tsv: chỉ nhắc (việc của người: nộp giấy trong Kênh Người Bán)."""
    nganh = (bt.get("shop") or {}).get("nganh_ma") or ""
    for san in (bt.get("shop") or {}).get("san") or []:
        d = _dong(san, f"nganh_{nganh}")
        if d and (d.get("gia_tri") or "-") != "-":
            xem.append((f"ngành {nganh} · {C.SAN_TEN.get(san, san)}", f"{d['gia_tri']} — {d['quy_dinh']}"))


def kiem(bt, ls=None):
    ls = ls or L.nap()
    DUNG.clear()
    chan, xem = [], []
    shop = bt.get("shop") or {}
    kiem_shop(shop, ls, chan, xem)
    kiem_nganh(bt, ls, xem)
    san = shop.get("san") or []
    for sp in bt.get("san_pham") or []:
        if "shopee" in san and sp.get("shopee"):
            kiem_shopee(sp, sp["shopee"], ls, chan, xem)
        if "tiktok-shop" in san and sp.get("tiktok-shop"):
            kiem_tiktok(sp, sp["tiktok-shop"], ls, shop.get("ten_shop"), chan, xem)
        if sp.get("shopee") and sp.get("tiktok-shop") and sp["shopee"].get("mo_ta") == sp["tiktok-shop"].get("mo_ta"):
            xem.append((sp["ma"], "mô tả Shopee và TikTok Shop giống hệt — hai sàn đọc khác nhau, nên viết riêng"))
    for c in L.canh_bao_cu(sorted(DUNG)):
        xem.append(("luat-san.tsv", c))
    # gộp dòng trùng, giữ thứ tự
    gon = lambda ds: list(dict.fromkeys(ds))  # noqa: E731
    return gon(chan), gon(xem)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return C.MA_DAT if argv else C.MA_HONG
    try:
        bt = C.doc_json(argv[0])
        ls = L.nap()
    except Exception as e:
        print(f"HỎNG — {e}")
        return C.MA_HONG
    chan, xem = kiem(bt, ls)
    if "--json" in argv:
        print(json.dumps({"chan": chan, "xem": xem}, ensure_ascii=False, indent=1))
    else:
        for o, l in chan:
            print(f"[CHẶN] {o}: {l}")
        for o, l in xem:
            print(f"[XEM]  {o}: {l}")
        print(("TRƯỢT" if chan else "ĐẠT") + f" — {len(chan)} chặn · {len(xem)} xem")
    return C.MA_TRUOT if chan else C.MA_DAT


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dung_shop.py — MỘT lệnh dựng bộ shop trên sàn từ bản thảo + ảnh chụp thật.

    py -B phong/shop-san/cong-cu/dung_shop.py <ban-thao.json> [--ra <thư mục>] [--chi <mã sản phẩm>]

Thứ tự (dừng ở bước hỏng, ⛔ bỏ qua):
  1. kiem_bai_san  — soi mọi chữ sẽ dán lên sàn; còn dòng CHẶN ⇒ ghi `kiem-chu.md`, dừng, không dựng ảnh;
  2. cham_anh      — chấm mọi ảnh trong thư mục ảnh từng sản phẩm ⇒ `chup-lai.md`, `bang-cham-anh.json`, ảnh so sánh
                     gốc / đã sửa cho tấm máy sửa nhẹ (chủ shop xem màu còn đúng không);
  3. ghep_anh      — bộ ảnh PNG từng sàn (`<mã>/shopee/`, `<mã>/tiktok/`), ảnh đại diện + ảnh bìa shop (`shop/`);
  4. trang_shop    — `ho-so-shop.md`, `<mã>/bai-shopee.md`, `<mã>/bai-tiktok.md`, `<mã>/kich-ban-video.md`, `DOC-TRUOC.md`;
  5. tong_ket      — `tong-ket.html` (chỉ khi gói có máy này).

Mặc định ghi vào `phong/shop-san/ra/<tên shop>/` (vùng ghi riêng của phòng; cũng nhận `_tam/…` hoặc
`dieu-phoi/giao-viec/<MÃ>/ra/…`). Cần Pillow + numpy (thiếu ⇒ máy in một cách cài, KIEM-MAY.bat báo trước), không cần trình duyệt.
Chỉ dựng, chấm, in ra những sàn có trong `shop.san` của bản thảo (vòng 18).
Hai loại việc còn lại (vòng 18) — máy TÁCH HẲN:
  ✗ lỗi máy  — chữ không vừa / đè sản phẩm, thiếu tệp, chữ bị chặn… ⇒ TRƯỢT (mã 1), sửa bản thảo rồi chạy lại;
  ⏳ việc chủ còn nợ — ảnh phải chụp lại (vd bìa TikTok Shop cần nền một màu), chưa có clip ⇒ KHÔNG phải lỗi máy: phần đăng
     được vẫn giao đủ, sàn còn nợ của món đó KHÔNG có thư mục ảnh (không lỡ tay đăng bộ thiếu bìa), màn hình + DOC-TRUOC.md +
     trang tổng kết nói thẳng món nào, sàn nào chưa đăng được, chụp lại tấm nào, chụp ra sao.
Chạy lại cùng lệnh sau khi bỏ ảnh mới vào (`chạy tiếp`): món nào ảnh + bản thảo không đổi thì GIỮ NGUYÊN từng byte, chỉ món có ảnh
mới / chữ mới được dựng lại (`--lam-lai` ⇒ dựng lại hết).
Mã thoát: 0 xong phần đăng được (có thể còn nợ của chủ — in rõ) · 1 còn lỗi máy / chặn chữ, hoặc chưa món nào đăng được lên sàn nào ·
2 hỏng (thiếu tệp, thiếu thư viện, đường cấm).
"""
import argparse
import hashlib
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402
import luat_san as L  # noqa: E402
import kiem_bai_san as K  # noqa: E402
import trang_shop as T  # noqa: E402


def slug(s):
    import re
    s = C.bo_dau(s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "shop"


def ghi(p, chu):
    ld = C.ghi_tep(p, chu)
    if ld:
        raise SystemExit(f"HỎNG: {ld}")


def so_sanh(CA, p, ra_p, k):
    """Ảnh gốc | đã sửa đặt cạnh nhau (cạnh 600) — chủ shop xem màu còn đúng hàng thật không."""
    from PIL import Image
    im = CA.mo_anh(p)
    tn = CA.tach_nen(im)
    kq = CA.cham(p, im=im, tn=tn)
    sua, _, buoc = CA.sua(im, kq, tn["mask"])
    if not buoc:
        return None
    a, b = im.copy(), sua.copy()
    a.thumbnail((600, 600))
    b.thumbnail((600, 600))
    nen = Image.new("RGB", (a.width + b.width + 30, max(a.height, b.height) + 20), (255, 255, 255))
    nen.paste(a, (10, 10))
    nen.paste(b, (a.width + 20, 10))
    nen.save(ra_p)  # ghi: ra_p nằm trong thư mục ra đã qua kiem_thu_muc_ra
    return buoc


def van_tay(sp, shop, tm, CA):
    """(vòng 18) Dấu của một món: bản thảo món + ô shop ảnh hưởng ảnh + từng ảnh / clip trong thư mục + máy dựng + có bộ tách nền
    hay không. Giống lần trước ⇒ giữ nguyên món đó (chủ "chạy tiếp" sau khi bỏ ảnh mới cho MỘT món)."""
    h = hashlib.sha256()
    h.update(json.dumps(sp, ensure_ascii=False, sort_keys=True).encode("utf-8"))
    h.update(json.dumps({x: shop.get(x) for x in ("ten_shop", "nganh_ma", "san")}, ensure_ascii=False, sort_keys=True).encode("utf-8"))
    h.update(json.dumps(C.nhan_dien(), ensure_ascii=False, sort_keys=True, default=str).encode("utf-8"))
    for t in ("ghep_anh.py", "cham_anh.py", "shop_chung.py"):
        with open(os.path.join(C.CONG_CU, t), "rb") as f:
            h.update(f.read())
    for t in ("khuon-anh.tsv", "bo-anh-nganh.tsv"):
        with open(os.path.join(C.DU_LIEU, t), "rb") as f:
            h.update(f.read())
    h.update(b"mo-hinh" if CA._ai() is not None else b"khong-mo-hinh")
    if tm and os.path.isdir(tm):
        for x in sorted(os.listdir(tm)):
            p = os.path.join(tm, x)
            if os.path.isfile(p):
                h.update(x.encode("utf-8"))
                with open(p, "rb") as f:
                    h.update(hashlib.sha256(f.read()).digest())
    return h.hexdigest()[:24]


def con_nguyen(ra, r):
    """Món dựng lần trước còn đủ tệp trên đĩa (không ai xoá / sửa tay) ⇒ giữ được."""
    tam = [t for ds in (r.get("tam") or {}).values() for t in ds]
    return all(os.path.isfile(os.path.join(ra, t)) for t in tam) and os.path.isfile(os.path.join(ra, r["ma"], "nguon-goc.json"))


def mo_ta_no(n):
    san = C.SAN_TEN.get(n.get("san"), "")
    dau = f"{n.get('ten', n.get('ma', ''))}" + (f" · {san}" if san else "")
    return f"{dau}: {n['ly_do']} ⇒ {n['cach']}"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Dựng bộ shop trên sàn (một lệnh)")
    ap.add_argument("ban_thao")
    ap.add_argument("--ra")
    ap.add_argument("--chi", help="chỉ dựng lại một sản phẩm (mã); món khác giữ nguyên như lần dựng trước")
    ap.add_argument("--lam-lai", action="store_true", help="dựng lại mọi món, kể cả món không đổi")
    a = ap.parse_args(argv)
    t0 = time.time()
    try:
        bt = C.doc_json(a.ban_thao)
        L.nap()
    except Exception as e:
        print(f"HỎNG — {e}")
        return C.MA_HONG
    shop = bt.get("shop") or {}
    ra = a.ra or os.path.join(C.RA_MAC_DINH, slug(shop.get("ten_shop", "shop")))
    ld = C.kiem_thu_muc_ra(ra)
    if ld:
        print("HỎNG: --ra", ld)
        return C.MA_HONG
    os.makedirs(ra, exist_ok=True)
    goc_bt = os.path.dirname(os.path.abspath(a.ban_thao))
    cac_sp = list(bt.get("san_pham") or [])
    if not cac_sp or (a.chi and not any(s.get("ma") == a.chi for s in cac_sp)):
        print("HỎNG — bản thảo không có sản phẩm" + (f" mã `{a.chi}`" if a.chi else ""))
        return C.MA_HONG

    # 1. chữ
    chan, xem = K.kiem(bt)
    print(f"[1/5] kiểm chữ: {len(chan)} chặn · {len(xem)} cần xem")
    if chan:
        ghi(os.path.join(ra, "kiem-chu.md"), "# Chữ cần sửa trước khi dựng\n\n" + "\n".join(f"- [CHẶN] {o}: {l}" for o, l in chan)
            + "\n" + "\n".join(f"- [XEM] {o}: {l}" for o, l in xem) + "\n")
        for o, l in chan:
            print(f"  [CHẶN] {o}: {l}")
        print(f"TRƯỢT — sửa bản thảo rồi chạy lại (danh sách ở {os.path.join(ra, 'kiem-chu.md')})")
        return C.MA_TRUOT

    try:
        import cham_anh as CA
        import ghep_anh as G
        CA.can_pillow()
    except (ImportError, SystemExit) as e:
        print(f"HỎNG — thiếu thư viện ảnh ({e}). Cài một lần: {C.cach_cai_anh()}")
        return C.MA_HONG
    chon = G.cac_san(shop)
    print("      sàn: " + ", ".join(C.SAN_TEN[x] for x in chon) + " (ô `shop.san` của bản thảo)")

    # món nào giữ nguyên (vòng 18): dấu ảnh + bản thảo giống lần trước và tệp còn đủ
    thu_muc = {s["ma"]: C.tim_thu_muc_anh(s.get("anh_chup"), goc_bt) for s in cac_sp}
    cu, cu_bang = {}, {}
    p_cu = os.path.join(ra, "bao-cao-dung.json")
    if os.path.isfile(p_cu) and not a.lam_lai:
        try:
            bc_cu = C.doc_json(p_cu)
            if bc_cu.get("san") == chon:
                cu = {r["ma"]: r for r in bc_cu.get("san_pham") or [] if r.get("van_tay")}
                cu_bang = bc_cu.get("_bang") or {}
        except (OSError, ValueError, KeyError):
            cu, cu_bang = {}, {}
    dau = {s["ma"]: van_tay(s, shop, thu_muc[s["ma"]], CA) for s in cac_sp}
    giu = {m for m, r in cu.items() if dau.get(m) == r.get("van_tay") and con_nguyen(ra, r) and m in cu_bang and m != a.chi}

    # 2. chấm ảnh
    bang, so_sanh_ra = [], []
    os.makedirs(os.path.join(ra, "so-sanh"), exist_ok=True)
    for s in cac_sp:
        if s["ma"] in giu:
            bang += cu_bang[s["ma"]]["bang"]
            so_sanh_ra += cu_bang[s["ma"]]["so_sanh"]
            continue
        tm = thu_muc[s["ma"]]
        if not tm or not os.path.isdir(tm):
            print(f"  ✗ {s['ma']}: không thấy thư mục ảnh `{s.get('anh_chup')}`")
            continue
        for p in CA.tim_anh([tm]):
            k = CA.cham(p)
            k["san_pham"] = s["ma"]
            k["tep"] = os.path.relpath(k["tep"], C.GOC).replace(os.sep, "/") if k["tep"].startswith(C.GOC) else os.path.basename(k["tep"])
            bang.append(k)
            if k["muc"] == "sửa nhẹ":
                rp = os.path.join(ra, "so-sanh", f"{s['ma']}--{os.path.splitext(os.path.basename(p))[0]}.png")
                buoc = so_sanh(CA, p, rp, k)
                if buoc:
                    so_sanh_ra.append({"tep": os.path.relpath(rp, ra).replace(os.sep, "/"), "buoc": buoc, "san_pham": s["ma"]})
    ghi(os.path.join(ra, "bang-cham-anh.json"), json.dumps(bang, ensure_ascii=False, indent=1))
    ghi(os.path.join(ra, "chup-lai.md"), CA.to_chup_lai(bang))
    n_lai = sum(1 for k in bang if k["muc"] == "chụp lại")
    print(f"[2/5] chấm {len(bang)} ảnh: chụp lại {n_lai} · sửa nhẹ {sum(1 for k in bang if k['muc'] == 'sửa nhẹ')}")

    # 3. ảnh
    bc = {"san": chon, "san_pham": [], "loi": [], "no": [], "chup_lai": n_lai, "so_sanh": so_sanh_ra, "_bang": {}}
    co_video = os.path.isfile(os.path.join(C.CONG_CU, "dung_video_san.py"))
    for s in cac_sp:
        tm = thu_muc[s["ma"]]
        if s["ma"] in giu:
            r = cu[s["ma"]]
            print(f"  {s['ma']}: giữ nguyên (ảnh và bản thảo món này không đổi từ lần dựng trước)")
        else:
            if not tm or not os.path.isdir(tm):
                bc["loi"].append(f"{s['ma']}: không thấy thư mục ảnh `{s.get('anh_chup')}` — chưa dựng ảnh")
                continue
            try:
                r = G.dung_bo(s, shop, tm, ra)
            except G.KhongVua as e:
                bc["loi"].append(f"{s['ma']}: {e}")
                continue
            r["van_tay"] = dau[s["ma"]]
            if co_video and tm and not any(x.lower().startswith("clip") and x.lower().endswith((".mp4", ".mov", ".m4v"))
                                           for x in os.listdir(tm)):
                r["no"].append({"loai": "chua_co_clip", "ma": s["ma"], "ten": s.get("ten_goi") or s["ma"],
                                "ly_do": "chưa có clip quay dọc nên chưa có video bán hàng (ảnh vẫn đăng được)",
                                "cach": f"quay 3–5 clip dọc theo `{s['ma']}/kich-ban-video.md`, bỏ vào thư mục ảnh của món rồi chạy tiếp"})
            print(f"  {s['ma']}: " + " · ".join(f"{C.SAN_TEN[x]} {len(r['tam'].get(x) or [])} tấm" for x in chon)
                  + f" · {r['phong_cach']}")
        bc["san_pham"].append(r)
        bc["_bang"][s["ma"]] = {"bang": [k for k in bang if k.get("san_pham") == s["ma"]],
                                "so_sanh": [x for x in so_sanh_ra if x.get("san_pham") == s["ma"]]}
        for x in r["loi"]:
            bc["loi"].append(f"{s['ma']}: {x}")
        bc["no"] += r.get("no") or []
    # (vòng 17, V13) tấm máy KHÔNG dựng được vì ảnh phải có dòng trong chup-lai.md
    them = [(f"{r['ma']} · {t}", l) for r in bc["san_pham"] for t, l in r.get("chup_lai") or []]
    if them:
        ghi(os.path.join(ra, "chup-lai.md"), CA.to_chup_lai(bang, them))
        bc["chup_lai"] = n_lai + len(them)
    dang = [(r["ma"], x) for r in bc["san_pham"] for x in chon if (r.get("tam") or {}).get(x)]
    bc["dang_duoc"] = [{"ma": m, "san": x} for m, x in dang]
    anh_shop = G.anh_shop(shop, cac_sp, lambda sp: thu_muc.get(sp["ma"]), ra)
    print(f"[3/5] ảnh: {sum(len(t) for r in bc['san_pham'] for t in (r.get('tam') or {}).values())} tấm sản phẩm + "
          f"{len(anh_shop['tam'])} ảnh shop")

    # 4. trang chữ
    kq = (chan, xem)
    bc["cho_dien"] = any("chủ shop điền" in l for _, l in xem)
    ghi(os.path.join(ra, "ho-so-shop.md"), T.ho_so_shop(bt, anh_shop, kq))
    for s in cac_sp:
        r = next((x for x in bc["san_pham"] if x["ma"] == s["ma"]), {"tam": {}})
        for san in chon:
            if s.get(san):
                ghi(os.path.join(ra, s["ma"], f"bai-{T.THU[san]}.md"), T.bai(s, san, (r.get("tam") or {}).get(san, []), kq))
        for san in set(T.THU) - set(chon):     # bài của sàn không chọn (sót từ lần dựng trước) ⇒ bỏ
            cu_bai = os.path.join(ra, s["ma"], f"bai-{T.THU[san]}.md")
            if os.path.isfile(cu_bai):
                os.remove(cu_bai)   # ghi: xoá bài máy dựng của sàn chủ không chọn, trong thư mục ra đã kiểm
        ghi(os.path.join(ra, s["ma"], "kich-ban-video.md"), T.kich_ban(s, shop.get("ten_shop", ""), shop.get("nganh_ma") or "mac_dinh", chon))
    try:
        import tong_ket as TK
    except ImportError:
        TK = None
    ghi(os.path.join(ra, "DOC-TRUOC.md"), T.doc_truoc(bt, bc, TK is not None))
    bc["anh_shop"] = anh_shop
    bc["kiem_chu"] = {"chan": chan, "xem": xem}
    # (vòng 16) đường tương đối tính từ thư mục bộ shop: không lộ đường máy, chép cả cụm đi nơi khác vẫn mở được
    bc["ban_thao"] = os.path.relpath(os.path.abspath(a.ban_thao), os.path.abspath(ra)).replace(os.sep, "/")
    ghi(os.path.join(ra, "bao-cao-dung.json"), json.dumps(bc, ensure_ascii=False, indent=1))
    print("[4/5] trang chữ: ho-so-shop.md, bài từng sàn, kịch bản video, DOC-TRUOC.md")

    # 5. trang tổng kết (gói có máy) + tờ xem chung (AI mở tờ này thay vì mở từng tấm)
    if TK is not None:
        ghi(os.path.join(ra, "tong-ket.html"), TK.trang(ra, bt, bc))
        TK.goi_tai(ra, bt, bc)
        print("[5/5] tong-ket.html")
    else:
        print("[5/5] (bản này không có trang tổng kết — mở DOC-TRUOC.md)")
    try:
        import to_xem as TX
        to = TX.lam(ra, bc)
        if to:
            print("      tờ xem chung (mở các tờ này để soát, chỉ mở riêng tấm nghi ngờ): " + ", ".join(to))
    except ImportError:
        pass
    for x in bc["loi"]:
        print(f"  ✗ {x}")
    chan_dang = [n for n in bc["no"] if n.get("san")]
    for n in chan_dang:
        print(f"  ⏳ CHƯA ĐĂNG ĐƯỢC — việc của chủ shop: {mo_ta_no(n)}")
    for n in bc["no"]:
        if not n.get("san"):
            print(f"  · chưa có video (ảnh vẫn đăng được) — {mo_ta_no(n)}")
    if bc["loi"]:
        print(f"TRƯỢT — {len(bc['loi'])} lỗi máy ✗ ở trên (sửa bản thảo / ảnh rồi chạy lại) — {ra} · {time.time() - t0:.0f} giây")
        return C.MA_TRUOT
    if not dang:
        print(f"CHƯA XONG — chưa món nào đăng được lên sàn nào; {len(chan_dang)} việc của chủ shop ở trên — {ra}")
        return C.MA_TRUOT
    ds = "; ".join(f"{next((s.get('ten_goi') or m) for s in cac_sp if s['ma'] == m)} lên {C.SAN_TEN[x]}" for m, x in dang)
    print(f"XONG phần đăng được — {len(dang)} bộ đủ ảnh để đăng ({ds})"
          + (f"; còn {len(chan_dang)} bộ CHƯA ĐĂNG ĐƯỢC chờ chủ shop chụp lại (⏳ ở trên, mục đầu DOC-TRUOC.md)" if chan_dang else "")
          + f" — {ra} · {time.time() - t0:.0f} giây")
    return C.MA_DAT


if __name__ == "__main__":
    sys.exit(main())

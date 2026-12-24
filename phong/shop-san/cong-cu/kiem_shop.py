#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kiem_shop.py — máy nghiệm của phòng Shop trên sàn: soi một thư mục đầu ra (bộ shop, video, báo cáo vận hành).

    py -B phong/shop-san/cong-cu/kiem_shop.py <thư mục ra> [--khong-co-thi-bo-qua]

Tìm trong thư mục (mọi tầng):
  - `ban-thao.json`        ⇒ chữ sẽ dán lên sàn qua `kiem_bai_san.py`: 0 dòng CHẶN;
  - `bao-cao-dung.json`    ⇒ bộ shop đủ tệp (DOC-TRUOC.md, ho-so-shop.md, bài từng sàn, kịch bản video); ảnh đúng cỡ `canh`
                             của khuon-anh.tsv, dưới trần dung lượng của luat-san.tsv; mỗi tấm có dòng nguồn gốc `ai_tao: không`;
                             bộ ảnh một sản phẩm ≥ 3 khuôn khác nhau; máy dựng báo lỗi máy (✗) ⇒ TRƯỢT;
                             (vòng 18) chỉ sàn trong `shop.san` có tệp; mỗi món × sàn đã chọn: có bìa, HOẶC có dòng nợ của chủ
                             (`no`) đúng món + sàn, DOC-TRUOC.md (và tong-ket.html nếu có) ghi CHƯA ĐĂNG ĐƯỢC, thư mục sàn đó
                             không có tấm nào (thiếu bìa mà không khai nợ ⇒ TRƯỢT); không món nào đăng được ⇒ TRƯỢT;
  - `bao-cao-video.json`   ⇒ hai bản video (TikTok Shop 1080×1920, Shopee ≤ 1280 px), mọi dòng luật sàn đã soát đều đạt;
  - `bao-cao-tuan.json`    ⇒ lãi từng đơn cộng lại khớp tổng, không có cột khách (tên, số điện thoại, địa chỉ) trên đĩa.
Không thấy gì: mặc định TRƯỢT; `--khong-co-thi-bo-qua` ⇒ KHÔNG ÁP (mã 0).
Mã thoát: 0 ĐẠT / KHÔNG ÁP · 1 TRƯỢT · 2 hỏng.
"""
import csv
import json
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402
import luat_san as L  # noqa: E402

TEP_BO = ("DOC-TRUOC.md", "ho-so-shop.md", "chup-lai.md")
RE_KHACH = re.compile(r"(?i)(tên người mua|ten_nguoi_mua|buyer_name|recipient|người nhận|số điện thoại|sdt|phone|địa chỉ nhận|"
                      r"dia_chi|address)")


def co_png(p):
    """(rộng, cao) đọc thẳng đầu tệp PNG/JPG — không cần Pillow."""
    with open(p, "rb") as f:
        dau = f.read(32)
        if dau[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", dau[16:24])
        f.seek(0)
        d = f.read()
    i = 2
    while i < len(d) - 9:
        if d[i] != 0xFF:
            i += 1
            continue
        m = d[i + 1]
        if m in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", d[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    return None


def doc_tsv_so(ten):
    with open(os.path.join(C.DU_LIEU, ten), encoding="utf-8", newline="") as f:
        return {r["khoa"]: float(r["gia_tri"]) for r in csv.DictReader(f, delimiter="\t")}


def _giao(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def soat_de(g, canh, dem=4):
    """(vòng 17) soát lại từ nguon-goc.json: chữ / thẻ đè hộp sản phẩm (không rõ sản phẩm ⇒ đè vùng ảnh), sản phẩm bị cắt
    ngoài tấm cận. Tấm dựng bằng bản cũ (chưa ghi hộp) ⇒ không soát được, báo để dựng lại."""
    if "hop_chu" not in g:
        return ["nguon-goc.json không có hộp chữ / hộp sản phẩm — dựng lại bằng dung_shop.py để máy soát được chữ đè sản phẩm"]
    cam = g.get("hop_sp") or g.get("vung_anh") or []
    loi = []
    for b in cam:
        trong = [b[0] + dem, b[1] + dem, b[2] - dem, b[3] - dem]
        if any(_giao(h, trong) > 0 for h in g.get("hop_chu") or []):
            loi.append("chữ đè lên sản phẩm")
        if any(_giao(h, trong) > 0 for h in g.get("hop_the") or []):
            loi.append("thẻ / dải màu đè lên sản phẩm")
    if not g.get("tam_can"):
        for b in g.get("hop_sp") or []:
            if b[0] < -1 or b[1] < -1 or b[2] > canh + 1 or b[3] > canh + 1 or not any(
                    b[0] >= a[0] - 1 and b[1] >= a[1] - 1 and b[2] <= a[2] + 1 and b[3] <= a[3] + 1 for a in g.get("vung_anh") or []):
                loi.append("sản phẩm bị cắt ra ngoài khung")
    return sorted(set(loi))


THU_SAN = {"shopee": "shopee", "tiktok-shop": "tiktok"}


def kiem_bo(goc, loi, ghi):
    bc = C.doc_json(os.path.join(goc, "bao-cao-dung.json"))
    k = doc_tsv_so("khuon-anh.tsv")
    tran = {"shopee": L.so("shopee", "anh_dung_luong", "mb"), "tiktok-shop": L.so("tiktok-shop", "anh_co", "mb")}
    for t in TEP_BO:
        if not os.path.isfile(os.path.join(goc, t)):
            loi.append(f"{goc}: thiếu {t}")
    if bc.get("kiem_chu", {}).get("chan"):
        loi.append(f"{goc}: bộ shop dựng khi chữ còn dòng CHẶN")
    moi = "san" in bc        # (vòng 18) báo cáo có sàn đã chọn + nợ của chủ; bản cũ: mọi sàn có trong r["tam"]
    chon = bc.get("san") or []
    no = {(n.get("ma"), n.get("san")) for n in bc.get("no") or [] if n.get("san")}
    try:
        doc_truoc = open(os.path.join(goc, "DOC-TRUOC.md"), encoding="utf-8").read()
    except OSError:
        doc_truoc = ""
    p_tk = os.path.join(goc, "tong-ket.html")
    tong_ket = open(p_tk, encoding="utf-8").read() if os.path.isfile(p_tk) else None
    dang_duoc = 0
    for r in bc.get("san_pham") or []:
        ma = r["ma"]
        try:
            ng = C.doc_json(os.path.join(goc, ma, "nguon-goc.json"))
        except (OSError, ValueError):
            loi.append(f"{ma}: thiếu nguon-goc.json")
            ng = {}
        cac = chon if moi else [x for x, t in r["tam"].items() if t]
        if moi:
            for san, thu in THU_SAN.items():     # sàn chủ không chọn: ⛔ một tệp nào
                d = os.path.join(goc, ma, thu)
                if san not in chon and (r["tam"].get(san) or (os.path.isdir(d) and os.listdir(d))):
                    loi.append(f"{ma}: có ảnh {C.SAN_TEN[san]} trong khi `shop.san` không chọn sàn này")
                if san not in chon and os.path.isfile(os.path.join(goc, ma, f"bai-{thu}.md")):
                    loi.append(f"{ma}: có bai-{thu}.md trong khi `shop.san` không chọn {C.SAN_TEN[san]}")
        for san in cac:
            tam = r["tam"].get(san) or []
            thu = os.path.join(goc, ma, THU_SAN.get(san, san))
            co_bia = bool(tam) and tam[0].split("/")[-1].startswith("01-bia")
            if tam and not co_bia:
                loi.append(f"{ma} · {C.SAN_TEN.get(san, san)}: tấm đầu không phải ảnh bìa")
            if not co_bia:
                # (vòng 18) thiếu bìa: chỉ qua khi là việc chủ còn nợ, đã khai đủ chỗ chủ đọc, và không có bộ thiếu bìa trên đĩa
                ten_san = C.SAN_TEN.get(san, san)
                if (ma, san) not in no:
                    loi.append(f"{ma} · {ten_san}: không có ảnh bìa mà không có dòng nợ của chủ shop tương ứng (bao-cao-dung.json `no`)")
                else:
                    ten = next((n.get("ten") for n in bc.get("no") or [] if n.get("ma") == ma and n.get("san") == san), ma)
                    if not any(ten in ln and ten_san in ln and "CHƯA ĐĂNG ĐƯỢC" in ln for ln in doc_truoc.splitlines()):
                        loi.append(f"{ma} · {ten_san}: DOC-TRUOC.md không ghi `{ten} · {ten_san}: CHƯA ĐĂNG ĐƯỢC`")
                    if tong_ket is not None and "CHƯA ĐĂNG ĐƯỢC" not in tong_ket:
                        loi.append(f"{ma} · {ten_san}: tong-ket.html không có khối CHƯA ĐĂNG ĐƯỢC")
                if os.path.isdir(thu) and any(x.lower().endswith((".png", ".jpg")) for x in os.listdir(thu)):
                    loi.append(f"{ma}/{os.path.basename(thu)}/: có ảnh mà không có bìa — chủ shop sẽ lỡ đăng bộ thiếu bìa")
                continue
            dang_duoc += 1
            vai = set()
            for t in tam:
                p = os.path.join(goc, t)
                if not os.path.isfile(p):
                    loi.append(f"{ma}: thiếu tệp {t}")
                    continue
                co = co_png(p)
                if co != (int(k["canh"]), int(k["canh"])):
                    loi.append(f"{t}: cỡ {co} ≠ {int(k['canh'])}×{int(k['canh'])}")
                mb = os.path.getsize(p) / 1048576
                if mb > tran[san]:
                    loi.append(f"{t}: {mb:.2f} MB > {tran[san]:g} MB")
                g = ng.get(t)
                if not g:
                    loi.append(f"{t}: không có dòng nguồn gốc")
                elif g.get("ai_tao") != "không":
                    loi.append(f"{t}: nguồn gốc ghi ai_tao = {g.get('ai_tao')!r} — ⛔ ảnh sản phẩm do AI vẽ")
                elif not g.get("anh_goc"):
                    loi.append(f"{t}: nguồn gốc không trỏ ảnh chụp thật nào")
                vai.add(t.split("/")[-1][3:].rsplit(".", 1)[0])
            # (vòng 17, NT1) tấm thừa trong thư mục sàn — sót từ lần dựng trước, chủ shop kéo cả thư mục lên sàn sẽ gặp
            if os.path.isdir(thu):
                co_ten = {t.split("/")[-1] for t in tam}
                for x in sorted(os.listdir(thu)):
                    if x.lower().endswith(".png") and x not in co_ten:
                        loi.append(f"{ma}/{os.path.basename(thu)}/{x}: tấm thừa không có trong bao-cao-dung.json (sót từ lần dựng trước)")
            for t in tam:
                g = ng.get(t) or {}
                loi.extend(f"{t}: {x}" for x in soat_de(g, int(k["canh"])))
            if len(tam) >= 3 and len(vai) < 3:
                loi.append(f"{ma} · {C.SAN_TEN.get(san, san)}: bộ ảnh chỉ {len(vai)} khuôn khác nhau (cần ≥ 3)")
        for san in ("shopee", "tiktok"):
            p = os.path.join(goc, ma, f"bai-{san}.md")
            if os.path.isdir(os.path.join(goc, ma, san)) and not os.path.isfile(p):
                loi.append(f"{ma}: thiếu bai-{san}.md")
        if not os.path.isfile(os.path.join(goc, ma, "kich-ban-video.md")):
            loi.append(f"{ma}: thiếu kich-ban-video.md")
    if moi and bc.get("san_pham") and not dang_duoc:
        loi.append(f"{goc}: không món nào đăng được lên sàn nào — chưa được báo xong")
    for x in bc.get("loi") or []:
        (loi if moi else ghi).append(f"máy dựng báo lỗi máy: {x}" if moi else f"máy dựng báo: {x}")
    for n in bc.get("no") or []:
        ghi.append(f"việc của chủ shop: {n.get('ten', n.get('ma'))}" + (f" · {C.SAN_TEN.get(n['san'], n['san'])}" if n.get("san") else "")
                   + f" — {n.get('ly_do', '')}")


def kiem_video(p, loi, ghi):
    """(vòng 17) mỗi sản phẩm hai bản: TikTok Shop 1080×1920, Shopee ≤ 1280 px — soát lại tệp thật và mọi dòng luật đã ghi."""
    k = doc_tsv_so("khuon-video-so.tsv")
    goc = os.path.dirname(p)
    for v in C.doc_json(p):
        if "ban" not in v:
            loi.append(f"{v.get('ma')}: bao-cao-video.json kiểu cũ (một tệp chung) — chạy lại dung_video_san.py để ra hai tệp theo sàn")
            continue
        if not v["ban"]:
            ghi.append(f"{v.get('ma')}: không có video — {'; '.join(v.get('loi') or [])}")
            continue
        for san, b in v["ban"].items():
            if not b.get("tep"):
                ghi.append(f"{v['ma']} · {san}: không có tệp — {'; '.join(b.get('loi') or [])}")
                continue
            tep = os.path.join(goc, b["tep"]) if not os.path.isabs(b["tep"]) else b["tep"]
            if not os.path.isfile(tep):
                loi.append(f"{v['ma']} · {san}: thiếu tệp video {b['tep']}")
                continue
            w, h = (b.get("co") or [0, 0])
            if san == "tiktok-shop" and [w, h] != [int(k["rong"]), int(k["cao"])]:
                loi.append(f"{v['ma']} · {san}: video {w}×{h} ≠ {int(k['rong'])}×{int(k['cao'])}")
            if san == "shopee" and (max(w, h) > 1280 or abs(w / max(h, 1) - 9 / 16) > 0.01):
                loi.append(f"{v['ma']} · shopee: video {w}×{h} — Shopee nhận cạnh ≤ 1280 px, Shopee Video cần 9:16")
            if abs(os.path.getsize(tep) / 1048576 - (b.get("mb") or 0)) > 0.05:
                loi.append(f"{v['ma']} · {san}: tệp trên đĩa khác báo cáo (đã sửa tay?) — chạy lại dung_video_san.py")
            sai = [x["dong"] for x in b.get("luat") or [] if not x.get("dat")]
            if sai or not b.get("luat"):
                loi.append(f"{v['ma']} · {san}: không đạt {', '.join(sai) or 'chưa soát luật'}")
            for d in b.get("doan") or []:
                if d["loai"].startswith("ảnh tĩnh") and d["dai"] > k["anh_tinh_moi_lan"] + 0.01:
                    loi.append(f"{v['ma']} · {san}: ảnh tĩnh {d['dai']} giây > {k['anh_tinh_moi_lan']:g}")
            # (vòng 18) 3 giây đầu thấy trọn sản phẩm, hoặc máy đã báo clip nào nên quay lại
            if "tron_3_giay_dau" in b and not b["tron_3_giay_dau"] and not v.get("quay_lai"):
                loi.append(f"{v['ma']} · {san}: 3 giây đầu không có cảnh thấy trọn sản phẩm mà máy không báo clip nào nên quay lại")


def kiem_tuan(p, loi, ghi):
    bc = C.doc_json(p)
    goc = os.path.dirname(p)
    tong = sum(d.get("lai", 0) for d in bc.get("don") or [])
    if bc.get("don") and abs(tong - bc.get("tong", {}).get("lai", 0)) > 0.5:
        loi.append(f"{p}: lãi từng đơn cộng lại {tong:,.0f} ≠ tổng {bc['tong']['lai']:,.0f}")
    for r, _, ds in os.walk(goc):
        for t in ds:
            if t.endswith((".csv", ".json", ".md")):
                with open(os.path.join(r, t), encoding="utf-8", errors="replace") as f:
                    dau = f.read(4000)
                if t.endswith(".csv") and RE_KHACH.search(dau.split("\n", 1)[0]):
                    loi.append(f"{os.path.join(r, t)}: tệp trên đĩa có cột thông tin người mua — máy phải bỏ khi đọc")


def kiem(ra):
    loi, ghi, thay = [], [], 0
    for r, dirs, ds in os.walk(ra):
        dirs.sort()
        if "ban-thao.json" in ds:
            thay += 1
            import kiem_bai_san as K
            chan, _ = K.kiem(C.doc_json(os.path.join(r, "ban-thao.json")))
            loi += [f"ban-thao.json · {o}: {l}" for o, l in chan]
        if "bao-cao-dung.json" in ds:
            thay += 1
            kiem_bo(r, loi, ghi)
        elif any(x in ds for x in ("ho-so-shop.md", "chup-lai.md", "bang-cham-anh.json")) or \
                any(os.path.isdir(os.path.join(r, x, "shopee")) for x in dirs):
            # (vòng 16) máy dựng dừng giữa chừng: có ảnh / trang chữ mà không có báo cáo dựng ⇒ bộ dở, không được qua
            thay += 1
            loi.append(f"{os.path.relpath(r, ra) or '.'}: bộ shop dựng dở (thiếu bao-cao-dung.json) — chạy lại dung_shop.py, đọc lỗi máy in")
        if "bao-cao-video.json" in ds:
            thay += 1
            kiem_video(os.path.join(r, "bao-cao-video.json"), loi, ghi)
        if "bao-cao-tuan.json" in ds:
            thay += 1
            kiem_tuan(os.path.join(r, "bao-cao-tuan.json"), loi, ghi)
    return thay, loi, ghi


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return C.MA_HONG
    ra = argv[0]
    if not os.path.isdir(ra):
        if "--khong-co-thi-bo-qua" in argv:
            print("KHÔNG ÁP — không có thư mục", ra)
            return C.MA_DAT
        print("HỎNG — không có thư mục", ra)
        return C.MA_HONG
    try:
        thay, loi, ghi = kiem(ra)
    except (L.ThieuLuat, OSError, ValueError, KeyError) as e:
        print(f"HỎNG — {e}")
        return C.MA_HONG
    if not thay:
        if "--khong-co-thi-bo-qua" in argv:
            print("KHÔNG ÁP — thư mục không có đầu ra phòng Shop trên sàn")
            return C.MA_DAT
        print("TRƯỢT — không thấy ban-thao.json / bao-cao-dung.json / bao-cao-video.json / bao-cao-tuan.json")
        return C.MA_TRUOT
    for x in loi:
        print("[TRƯỢT]", x)
    for x in ghi:
        print("[XEM]  ", x)
    print(("TRƯỢT" if loi else "ĐẠT") + f" — {thay} đầu ra · {len(loi)} lỗi · {len(ghi)} cần xem")
    return C.MA_TRUOT if loi else C.MA_DAT


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

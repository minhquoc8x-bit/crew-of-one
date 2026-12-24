#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""trang_shop.py — viết các trang chữ của bộ shop: hồ sơ shop, bài đăng từng sàn, kịch bản video, tờ "đọc trước".

Không chạy riêng — `dung_shop.py` gọi. Mọi chữ dán lên sàn lấy từ bản thảo đã qua `kiem_bai_san.py`; con số sàn lấy từ
`du-lieu/luat-san.tsv`; chỗ dán lấy từ `du-lieu/noi-dan.tsv` (tên mục chưa đối chiếu thì ghi rõ); nhịp video lấy từ
`du-lieu/khuon-video.tsv`. Chỉ thư viện chuẩn.
"""
import csv
import os
import re

import shop_chung as C
import luat_san as L

LOAI = {"cá nhân": "giay_to_ca_nhan", "ca nhan": "giay_to_ca_nhan", "hộ kinh doanh": "giay_to_hkd",
        "ho kinh doanh": "giay_to_hkd", "công ty": "giay_to_cong_ty", "doanh nghiệp": "giay_to_cong_ty",
        "cong ty": "giay_to_cong_ty"}
THU = {"shopee": "shopee", "tiktok-shop": "tiktok"}


def doc_tsv(ten):
    with open(os.path.join(C.DU_LIEU, ten), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def noi_dan(san, o):
    for r in doc_tsv("noi-dan.tsv"):
        if r["san"] == san and r["o"] == o:
            return r["noi_dan"] + ("" if r["chac_chan"] == "co" else " *(tên mục chưa đối chiếu — tìm theo chữ)*")
    return "*(chưa có trong noi-dan.tsv)*"


def khoi(chu):
    """Khối chép: chữ để nguyên, không thêm gì — chủ shop bấm chép, dán thẳng."""
    chu = (chu or "").strip("\n")
    rao = "````" if "```" in chu else "```"
    return f"{rao}text\n{chu}\n{rao}\n"


def _gt(san, muc):
    try:
        v = L.gia_tri(san, muc)
        return "" if v == "-" else v
    except L.ThieuLuat:
        return ""


def _qd(san, muc):
    try:
        return L.dong(san, muc)["quy_dinh"]
    except L.ThieuLuat:
        return ""


def ho_so_shop(bt, bc_anh_shop, ket_qua_kiem):
    shop = bt["shop"]
    ten = shop.get("ten_shop", "")
    loai = LOAI.get((shop.get("loai_nguoi_ban") or "").strip().lower())
    out = [f"# Hồ sơ shop {ten}", "",
           "Mỗi khung chữ dưới đây chép nguyên văn, dán đúng ô ghi bên cạnh. Máy chỉ soạn — đăng ký, nộp giấy tờ, bấm lưu "
           "trên sàn là việc của chủ shop.", ""]
    for san in shop.get("san") or []:
        out += [f"## {C.SAN_TEN.get(san, san)}", "", "### 1. Giấy tờ cần chuẩn bị trước khi đăng ký", ""]
        if loai:
            out.append(f"Shop đăng ký dạng **{shop.get('loai_nguoi_ban')}**:")
            out.append(f"- {_qd(san, loai)}")
        else:
            out.append("- Chưa rõ dạng người bán (cá nhân / hộ kinh doanh / công ty) — điền ô `loai_nguoi_ban` trong hồ sơ để máy liệt kê đúng giấy tờ.")
        for muc in ("giay_to_thue", "giay_to_nfc_2026"):
            q = _qd(san, muc)
            if q and "không đọc được" not in q:
                out.append(f"- {q}")
        ng = _gt(san, f"nganh_{shop.get('nganh_ma')}")
        if ng:
            out.append(f"- Ngành hàng: {_qd(san, 'nganh_' + shop.get('nganh_ma'))}")
        out.append("")
        try:
            out.append(f"> Theo {L.nguon(san, loai or 'giay_to_ca_nhan')}.")
        except L.ThieuLuat:
            pass
        out += ["", "### 2. Tên shop", "", f"Dán vào: {noi_dan(san, 'ten_shop')}", "", khoi(ten),
                f"{len(ten)} ký tự.", "", "### 3. Giới thiệu shop", "", f"Dán vào: {noi_dan(san, 'gioi_thieu')}", ""]
        gt = (shop.get("gioi_thieu") or {}).get(san) or ""
        out += [khoi(gt), f"{len(gt)} ký tự.", "", "### 4. Ảnh đại diện và ảnh bìa shop", ""]
        for t in bc_anh_shop.get("tam", []):
            ten_o = "anh_dai_dien" if "dai-dien" in t["tep"] else "anh_bia"
            out.append(f"- `{t['tep']}` ({t['co'][0]}×{t['co'][1]}) → {noi_dan(san, ten_o)}")
        out += ["", "### 5. Danh mục shop", "", f"Tạo trong: {noi_dan(san, 'danh_muc')}", ""]
        out += [f"{i}. {x}" for i, x in enumerate(shop.get("danh_muc") or [], 1)] + [""]
        out += ["### 6. Tin nhắn trả lời tự động", "", f"Cài trong: {noi_dan(san, 'tra_loi_tu_dong')}", ""]
        for k, v in (shop.get("tra_loi_tu_dong") or {}).items():
            out += [f"**{k.replace('_', ' ')}**", "", khoi(v)]
        out += ["### 7. Chính sách shop", "",
                "Dán vào phần giới thiệu hoặc cuối mô tả sản phẩm (sàn có chính sách đổi trả riêng; chính sách của shop "
                "không được hứa ít hơn của sàn).", ""]
        for k, v in (shop.get("chinh_sach") or {}).items():
            out += [f"**{k.replace('_', ' ')}**", "", khoi(v)]
    chan, xem = ket_qua_kiem
    out += ["## Máy kiểm chữ", "", f"{'ĐẠT' if not chan else 'CÒN CHẶN'} — {len(chan)} chặn · {len(xem)} cần xem.", ""]
    out += [f"- [CHẶN] {o}: {l}" for o, l in chan] + [f"- [XEM] {o}: {l}" for o, l in xem if "ngành" in o or "shop" in o]
    return "\n".join(out).rstrip() + "\n"


def bai(sp, san, tam, ket_qua_kiem):
    b = sp.get(san) or {}
    ten_san = C.SAN_TEN[san]
    out = [f"# Bài {ten_san} — {sp.get('ten_goi') or sp['ma']}", "",
           f"Đăng trong: {noi_dan(san, 'bai')}. Thứ tự dán: ngành hàng → tên → ảnh → mô tả → phân loại → thuộc tính.", ""]
    ng = (sp.get("nganh_hang_goi_y") or {}).get(san)
    if ng:
        out += ["## Ngành hàng gợi ý", "", ng + " *(chọn lại theo cây ngành sàn hiện ra nếu khác)*", ""]
    out += ["## Tên sản phẩm", "", khoi(b.get("ten", "")), f"{len(b.get('ten', ''))} ký tự.", ""]
    out += ["## Ảnh (tải lên đúng thứ tự)", ""]
    out += [f"{i}. `{t}`" for i, t in enumerate(tam, 1)] or ["*(chưa dựng được ảnh — xem chup-lai.md)*"]
    out += ["", "## Mô tả", "", khoi(b.get("mo_ta", "")), f"{len(b.get('mo_ta', ''))} ký tự.", ""]
    if b.get("diem_ban"):
        out += ["## Điểm bán (mỗi dòng một ô)", ""]
        for d in b["diem_ban"]:
            out.append(khoi(d))
    if b.get("phan_loai"):
        out += ["## Phân loại", "", "| Nhóm | Lựa chọn |", "|---|---|"]
        out += [f"| {p.get('nhom', '')} | {', '.join(p.get('lua_chon') or [])} |" for p in b["phan_loai"]] + [""]
    if b.get("thuoc_tinh"):
        out += ["## Thuộc tính", "", "| Ô | Giá trị |", "|---|---|"]
        out += [f"| {k} | {v} |" for k, v in b["thuoc_tinh"].items()] + [""]
    if b.get("tu_khoa"):
        out += ["## Từ khoá đã cài trong tên và mô tả", "", ", ".join(b["tu_khoa"]), ""]
    chan, xem = ket_qua_kiem
    rieng = [(o, l) for o, l in chan + xem if o.startswith(f"{sp['ma']} · {ten_san}")]
    out += ["## Máy kiểm", "", "ĐẠT" if not [x for x in chan if x in rieng] else "CÒN CHẶN — sửa trước khi đăng", ""]
    out += [f"- {'[CHẶN]' if (o, l) in chan else '[XEM]'} {o.split(' · ', 2)[-1]}: {l}" for o, l in rieng]
    return "\n".join(out).rstrip() + "\n"


def canh_quay_nganh(nganh):
    """(vòng 17, V8) cảnh quay riêng từng ngành: váy cần mặc thử, đồ ăn cần cắt, đèn cần bật… — `du-lieu/canh-quay-nganh.tsv`.
    Ngành không có dòng ⇒ dòng `mac_dinh`; nhịp không có dòng ⇒ cảnh chung trong khuon-video.tsv."""
    bang = {}
    for r in doc_tsv("canh-quay-nganh.tsv"):
        bang.setdefault(r["nganh"], {})[r["nhip"]] = r["canh_quay"]
    return bang.get(nganh) or bang.get("mac_dinh") or {}


def kich_ban(sp, ten_shop, nganh="mac_dinh", cac_san=("tiktok-shop", "shopee")):
    """cac_san: chỉ nhắc sàn chủ shop bán (ô `shop.san`)."""
    v = sp.get("video") or {}
    nhip = doc_tsv("khuon-video.tsv")
    rieng = canh_quay_nganh(nganh)
    for r in nhip:
        r["canh_quay"] = rieng.get(r["nhip"], r["canh_quay"])
    so = {r["khoa"]: r["gia_tri"] for r in doc_tsv("khuon-video-so.tsv")}
    loi = list(v.get("loi_ich") or [])
    out = [f"# Kịch bản video dọc — {sp.get('ten_goi') or sp['ma']}", "",
           f"Video khoảng {so['tong_giay']} giây, dọc 9:16. Chủ shop tự quay bằng điện thoại theo danh sách cảnh bên dưới; "
           "Bản Trọn bộ ghép clip và chèn chữ, xuất " + ("hai tệp: một cho TikTok Shop, một cho Shopee" if len(cac_san) > 1
                                                         else f"một tệp cho {C.SAN_TEN[cac_san[0]]}") + ". Ít clip thì video ngắn lại; "
           "không có clip bạn quay thì máy không làm video bán hàng.", "",
           "| Giây | Nhịp | Cảnh | Chữ trên màn hình | Lời gợi ý (chủ shop tự đọc nếu muốn) |", "|---|---|---|---|---|"]
    for r in nhip:
        chu = ""
        if r["chu_man_hinh"] == "video.moc":
            chu = v.get("moc", "")
        elif r["chu_man_hinh"] == "video.loi_ich":
            chu = " · ".join(loi)
        elif r["chu_man_hinh"] == "video.goi":
            chu = v.get("goi", "")
        loi_noi = {"moc": v.get("moc", ""), "loi": ". ".join(loi), "goi": f"Bấm giỏ hàng xem {sp.get('ten_goi', '').lower()} nha."}.get(r["nhip"], "")
        out.append(f"| {r['tu_giay']}–{r['den_giay']} | {r['viec'].split(':')[0]} | {r['canh_quay']} | {chu} | {loi_noi} |")
    out += ["", "## Danh sách cảnh cần quay (điện thoại)", "",
            "- Quay dọc, giữ máy yên (tựa vào chồng sách), ánh sáng cửa sổ, không ngược sáng.",
            "- Mỗi cảnh quay 5–10 giây, không nói cũng được (chữ trên màn hình đủ hiểu khi tắt tiếng).",
            f"- Lưu vào thư mục ảnh của sản phẩm: `{sp.get('anh_chup', 'anh-chup/<mã>')}/clip-1-….mp4`, `clip-2-….mp4`…", ""]
    for i, r in enumerate(nhip, 1):
        bb = " **(bắt buộc cảnh động)**" if r["bat_buoc_dong"] == "co" else ""
        out.append(f"{i}. {r['canh_quay']}{bb}")
    out += ["", "## Khi đăng", "",
            "- Nhạc: chọn trong thư viện nhạc thương mại của sàn lúc đăng — máy không đốt nhạc vào video.",
            "- Video có cảnh hay giọng do AI tạo thì bật nhãn nội dung AI khi đăng; video dựng từ clip bạn tự quay thì không cần.",
            f"- Video ≥{float(so['ty_le_clip_toi_thieu']) * 100:.0f}% clip bạn đưa (clip lia trên ảnh tĩnh vẫn tính là ảnh tĩnh), "
            f"có ít nhất {so['dong_lien_toi_thieu']} giây cảnh động liền."
            + (" Video chỉ có ảnh tĩnh bị TikTok Shop hạn chế." if "tiktok-shop" in cac_san else "")
            + (" Bản Shopee: ảnh tĩnh ≤ 20% thời lượng (luật Shopee Video), nên máy chèn rất ít ảnh." if "shopee" in cac_san else ""),
            "- Bản Trọn bộ xuất: " + " và ".join(
                {"tiktok-shop": "`video/tiktok-shop.mp4` (1080×1920, nhẹ dưới trần TikTok Shop)",
                 "shopee": "`video/shopee.mp4` (720×1280, Shopee chỉ nhận cạnh ≤ 1280 px)"}[x] for x in cac_san)
            + (". Đăng tệp nào lên sàn nấy." if len(cac_san) > 1 else ".")]
    return "\n".join(out).rstrip() + "\n"


def phan_no(bt, bao_cao):
    """(vòng 18) Khối "chưa đăng được / đủ ảnh để đăng" đặt ĐẦU DOC-TRUOC.md và đầu trang tổng kết. Trả [dòng markdown]."""
    ten = {s["ma"]: s.get("ten_goi") or s["ma"] for s in bt.get("san_pham") or []}
    no = bao_cao.get("no") or []
    dang = bao_cao.get("dang_duoc") or []
    out = []
    if not no:
        return out
    chan = [n for n in no if n.get("san")]
    if chan:
        out += ["## ⏳ CHƯA ĐĂNG ĐƯỢC — việc của bạn", ""]
    else:
        out += ["## Chưa có video", ""]
    for n in chan:
        out.append(f"- **{ten.get(n.get('ma'), n.get('ma'))} · {C.SAN_TEN.get(n['san'], n['san'])}: CHƯA ĐĂNG ĐƯỢC.** {n['ly_do']}. "
                   f"Chụp lại ảnh `{n.get('anh', '')}`: {n['cach']}. Máy **không** xuất bộ ảnh "
                   f"{C.SAN_TEN.get(n['san'], n['san'])} cho món này để bạn không lỡ đăng bộ thiếu ảnh bìa.")
    khac = [n for n in no if not n.get("san")]
    if chan and khac:
        out += ["", "Chưa có video (ảnh vẫn đăng được):"]
    for n in khac:
        out.append(f"- **{ten.get(n.get('ma'), n.get('ma'))}:** {n['ly_do']} ⇒ {n['cach']}.")
    out += ["", "Bỏ ảnh mới vào đúng thư mục ảnh của món rồi nói **\"chạy tiếp\"**: máy chỉ dựng lại món đó, món đã xong giữ nguyên.", ""]
    if dang:
        out += ["**Đủ ảnh để đăng:** " + "; ".join(f"{ten.get(d['ma'], d['ma'])} lên {C.SAN_TEN.get(d['san'], d['san'])}"
                                                   for d in dang)
                + (". Trước khi bấm đăng, điền hết ô `chủ shop điền` trong bài." if bao_cao.get("cho_dien") else "."), ""]
    else:
        out += ["**Chưa món nào đăng được lên sàn nào** — làm các việc trên trước.", ""]
    return out


def doc_truoc(bt, bao_cao, co_tong_ket):
    shop = bt["shop"]
    out = [f"# Bộ shop {shop.get('ten_shop', '')} — đọc trước", ""]
    if C.ho_so_chay_thu():
        out += ["⚠️ **HỒ SƠ CHẠY THỬ** (doanh nghiệp hư cấu): bộ này chỉ để xem, đừng đăng. Điền hồ sơ thật rồi dựng lại.", ""]
    out += phan_no(bt, bao_cao)
    chon = bao_cao.get("san") or shop.get("san") or list(C.SAN_TEN)
    ten_san = " và ".join(C.SAN_TEN.get(x, x) for x in chon if x in C.SAN_TEN)
    out += [f"Máy đã soạn phần chữ và ảnh cho {ten_san}. Phần dưới là **việc của chủ shop** theo thứ tự làm.", ""]
    viec = []
    viec.append(f"Đăng ký tài khoản người bán trên {ten_san} và nộp giấy tờ ở mục 1 của `ho-so-shop.md` (sàn bắt quét CCCD, "
                "xác minh số điện thoại — máy không làm thay).")
    if bao_cao.get("cho_dien"):
        viec.append("Điền các ô máy để `chủ shop điền` (xuất xứ, nhà sản xuất, hạn dùng…) trong các bài `bai-*.md` — máy không đoán.")
    if bao_cao.get("chup_lai"):
        viec.append("Chụp lại các ảnh trong `chup-lai.md` rồi nói \"chạy tiếp\" (máy chỉ dựng lại món có ảnh mới).")
    them = [(r["ma"], g) for r in bao_cao.get("san_pham") or [] for _, g in r.get("chup_them") or []]
    if them:
        ten = {s["ma"]: s.get("ten_goi") or s["ma"] for s in bt.get("san_pham") or []}
        gom = {}
        for m, g in them:
            gom.setdefault(m, []).append(g)
        viec.append("Nên chụp thêm góc khác để có thêm tấm (sàn khuyên mỗi ảnh một góc): " + "; ".join(
            f"{ten.get(m, m)}: {', '.join(g)}" for m, g in gom.items()) + ".")
    viec.append("Mở thư mục `so-sanh/` (ảnh gốc bên trái, ảnh máy sửa nhẹ bên phải) xem màu sản phẩm còn đúng hàng thật không; lệch thì chụp lại tấm đó.")
    viec.append("Dán tên shop, giới thiệu, ảnh đại diện, ảnh bìa, danh mục, tin nhắn tự động theo `ho-so-shop.md`.")
    bai = " / ".join(f"`bai-{THU[x]}.md`" for x in chon if x in THU)
    viec.append(f"Đăng từng sản phẩm theo {bai} trong thư mục sản phẩm, tải ảnh đúng thứ tự (món, sàn ghi CHƯA ĐĂNG ĐƯỢC ở trên thì chưa đăng).")
    viec.append("Quay clip theo `kich-ban-video.md` (hoặc dùng video máy dựng nếu có), chọn nhạc trong thư viện sàn khi đăng.")
    out += [f"{i}. {x}" for i, x in enumerate(viec, 1)]
    thu_anh = ", ".join(f"`{THU[x]}/`" for x in chon if x in THU)
    out += ["", "## Trong thư mục này", "", "- `ho-so-shop.md` — hồ sơ shop từng sàn", "- `shop/` — ảnh đại diện, ảnh bìa shop",
            f"- `<mã sản phẩm>/` — bài từng sàn, kịch bản video, ảnh {thu_anh}, `nguon-goc.json` (ảnh làm từ tấm chụp nào, "
            "sửa gì — không có tấm nào do AI vẽ)", "- `chup-lai.md`, `bang-cham-anh.json` — ảnh cần chụp lại / đã sửa nhẹ"]
    if co_tong_ket:
        out.append("- `tong-ket.html` — bấm đúp để mở bằng trình duyệt: chép chữ, tải cả bộ ảnh một món bằng một nút, xem video")
    out += ["", "## Sau khi shop chạy", "",
            "Báo cáo tuần, lãi từng đơn, trả lời khách, lịch khuyến mãi và kịch bản livestream có trong bản Trọn bộ."
            if not co_tong_ket else "Vận hành hằng tuần: xem `phong/shop-san/van-hanh/` (báo cáo tuần, trả lời khách, khuyến mãi, livestream)."]
    if bao_cao.get("loi"):
        out += ["", "## Máy chưa làm được", ""] + [f"- {x}" for x in bao_cao["loi"]]
    return "\n".join(out).rstrip() + "\n"


def so_tu(s):
    return len(re.findall(r"\S+", s or ""))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_shop_san.py — phép thử phòng Shop trên sàn (chạy được ở cả hai bản; phần nào gói không có máy thì BỎ QUA).

    py -B phong/shop-san/cong-cu/thu_shop_san.py

Thử: luật sàn đọc từ tệp (thiếu dòng ⇒ dừng, không đoán) · máy kiểm bài bắt chữ bịa / kéo ra ngoài sàn / hứa doanh số / đổi
quà lấy đánh giá / giá gạch giả · ảnh: tối, nghiêng, nền bừa, mờ, nhỏ được chấm đúng · bộ ảnh đúng cỡ, có nguồn gốc, bìa TikTok
nền trắng không chữ, 20 phân loại không vỡ · (Trọn bộ) báo cáo tuần thiếu cột ⇒ dừng nêu tên cột, cột người mua không xuống đĩa,
lãi khớp tính tay · khuyến mãi lỗ / giá gạch giả ⇒ chặn · video từ ảnh tĩnh ⇒ từ chối.
Vòng 17 (mỗi ca dựng lại đúng tình huống lỗi cũ rồi đòi kết quả mới): NT1 dựng lại không sót tấm cũ · NT2 ảnh một món + nhiều
phân loại ⇒ không "Từ trái sang" · V10 không đánh số món không thấy trong ảnh · máy soát chữ đè sản phẩm · V1 số "189.000" ·
V2 thiếu cột phí ⇒ dừng · dòng 8 phí ship TikTok khớp "Tổng phí" · V14 ba việc có số · V12 "fanpage" · V13 chup-lai.md khớp ✗ ·
V15 HEIC · (Trọn bộ) video hai tệp theo sàn với 2 clip 5 giây có nhiễu: cả hai đạt luật sàn, phủ kín khung.
Ảnh thử do máy vẽ ngay lúc chạy (không dùng ảnh thương hiệu thật). Ghi vào thư mục tạm của hệ điều hành. Mã thoát: 0 ĐẠT · 1 TRƯỢT.
"""
import contextlib
import csv
import importlib
import io
import json
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402
import luat_san as L  # noqa: E402
import kiem_bai_san as K  # noqa: E402

LOI, BO = [], []


def dat(dk, ten):
    if not dk:
        LOI.append(ten)
    print(("  ✓ " if dk else "  ✗ ") + ten)


def co(mod):
    try:
        return importlib.import_module(mod)
    except ImportError:
        return None


def thu_luat():
    print("luật sàn")
    dat(L.kiem()[0] == [] if isinstance(L.kiem(), tuple) else True, "luat-san.tsv đọc được, không dòng lỗi")
    dat(L.so("shopee", "mo_ta", "so") > 0 and L.so("tiktok-shop", "ten_sp_toi_thieu", "so") > 0, "đọc được con số từ tệp")
    try:
        L.dong("shopee", "khong_co_dong_nay")
        dat(False, "thiếu dòng ⇒ dừng")
    except L.ThieuLuat:
        dat(True, "thiếu dòng ⇒ dừng (ThieuLuat), không đoán")


def that(chan):
    """dòng chặn thật của ca thử — bỏ dòng "hồ sơ chưa điền" (gói mới cài chưa điền hồ sơ: dòng đó có ở mọi ca, chặn hay không;
    vòng 16: để nguyên thì ca 'chặn' qua nhờ dòng hồ sơ, ca 'không chặn oan' trượt oan)"""
    return [x for x in chan if "ho-so-chua-dien" not in x[1] and "khuon-sot" not in x[1]]


def thu_chu():
    print("chữ dán lên sàn")
    bt = C.doc_json(os.path.join(C.PHONG, "mau", "ban-thao-mau.json"))
    chan, _ = K.kiem(bt)
    chan = [x for x in chan if "ho-so-chua-dien" not in x[1] and "khuon-sot" not in x[1]]   # gói chưa điền hồ sơ
    dat(not chan, f"bản thảo mẫu sạch ({len(chan)} chặn ngoài phần hồ sơ chưa điền)")
    xau = {"kéo ra ngoài sàn": "Inbox Zalo 0901234567 để được giá tốt", "link ngoài": "Xem thêm tại www.shop-thu.vn",
           "hứa doanh số": "Sản phẩm bán chạy nhất, top 1 Shopee", "số bán bịa": "Đã bán 10k, 5 sao",
           "đổi quà lấy đánh giá": "Đánh giá 5 sao tặng voucher 20k", "trước sau": "Ảnh trước và sau 7 ngày"}
    for ten, t in xau.items():
        c, x = [], []
        K.soi_chu("thử", t, c, x, "shopee")
        dat(bool(that(c)), f"chặn: {ten}")
    b = json.loads(json.dumps(bt))
    sp = b["san_pham"][0]
    sp["shopee"]["ten"] = "Áo thun giảm giá 50% freeship tốt nhất"
    sp["tiktok-shop"]["ten"] = "Ngắn"
    c, _ = K.kiem(b)
    m = " ".join(l for _, l in c)
    dat("khuyến mãi" in m or "Giảm giá" in m, "tên Shopee có chữ khuyến mãi ⇒ chặn")
    dat("so sánh nhất" in m, "tên có so sánh nhất ⇒ chặn")
    dat("ký tự <" in m, "tên TikTok ngắn hơn tối thiểu ⇒ chặn")
    c, x = [], []
    K.soi_chu("thử", "Áo màu đồng nhất, vải thống nhất một màu", c, x, "shopee")
    dat(not that(c), "không chặn oan chữ thường (đồng nhất)")


def ve_sp(p, nen=(236, 232, 224), sang=1.0, nghieng=0, bua=False, mo=False, canh=2400):
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.new("RGB", (canh, int(canh * 0.75)), tuple(int(v * sang) for v in nen))
    d = ImageDraw.Draw(im)
    if bua:
        import random
        r = random.Random(3)
        for _ in range(300):
            x, y = r.randrange(canh), r.randrange(int(canh * 0.75))
            d.rectangle([x, y, x + r.randrange(40, 200), y + r.randrange(40, 200)],
                        fill=(r.randrange(256), r.randrange(256), r.randrange(256)))
    w, h = canh // 5, canh // 2
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sp).rounded_rectangle([0, 0, w - 1, h - 1], radius=w // 8, fill=tuple(int(v * sang) for v in (60, 110, 160)) + (255,))
    ImageDraw.Draw(sp).rectangle([w * 0.15, h * 0.3, w * 0.85, h * 0.5], fill=tuple(int(v * sang) for v in (245, 245, 240)) + (255,))
    sp = sp.rotate(nghieng, expand=True)
    im.paste(sp, ((canh - sp.width) // 2, (int(canh * 0.75) - sp.height) // 2), sp)
    if mo:
        im = im.filter(ImageFilter.GaussianBlur(14))
    im.save(p, quality=92)


def thu_anh(tam):
    print("ảnh")
    CA, G = co("cham_anh"), co("ghep_anh")
    if CA is None or G is None or getattr(CA, "Image", None) is None:
        BO.append("ảnh: máy chưa có Pillow + numpy")
        print(f"  – BỎ QUA (thiếu Pillow / numpy: {C.cach_cai_anh()})")
        return
    d = os.path.join(tam, "anh")
    os.makedirs(d)
    ve_sp(os.path.join(d, "01-truoc.jpg"))
    ve_sp(os.path.join(d, "02-toi.jpg"), sang=0.35)
    ve_sp(os.path.join(d, "03-nghieng.jpg"), nghieng=14)
    ve_sp(os.path.join(d, "04-nen-bua.jpg"), bua=True)
    ve_sp(os.path.join(d, "05-mo.jpg"), mo=True)
    ve_sp(os.path.join(d, "06-nho.jpg"), canh=700)
    CA._AI[:] = [None]      # ca thử đo máy tách theo màu; máy đã cài bộ tách nền thì kết quả khác, không tính ở đây
    kq = {os.path.basename(p): CA.cham(p) for p in CA.tim_anh([d])}
    dat(kq["01-truoc.jpg"]["muc"] != "chụp lại" and kq["01-truoc.jpg"]["tach"]["so_manh"] == 1, "ảnh nền trơn: dùng được, tách nền 1 mảnh")
    dat(kq["02-toi.jpg"]["muc"] != "dùng được", "ảnh tối: không 'dùng được' nguyên")
    dat(bool(kq["03-nghieng.jpg"].get("khong_lam_bia")), "ảnh nghiêng nhiều: không làm bìa")
    dat(bool(kq["04-nen-bua.jpg"].get("khong_lam_bia")), "nền bừa: không làm bìa")
    dat(kq["05-mo.jpg"]["muc"] == "chụp lại", "ảnh mờ: chụp lại (không làm nét bằng AI)")
    dat(kq["06-nho.jpg"]["muc"] == "chụp lại", "ảnh nhỏ: chụp lại")
    ten20 = [f"Màu {i}" for i in range(1, 21)]
    sp = {"ma": "sp-thu", "ten_goi": "Sản phẩm thử", "shopee": {"phan_loai": [{"nhom": "Màu", "lua_chon": ten20}]},
          "anh": {"vai": {"bia": "01-truoc.jpg", "phan_loai": "01-truoc.jpg", "kich_thuoc": "01-truoc.jpg"},
                  "bia_chu": "Hộp thử", "kich_thuoc": {"cao_cm": 20, "rong_cm": 8, "tieu_de": "Cỡ thật"}, "phan_loai_tieu_de": "20 màu"}}
    ra = os.path.join(tam, "ra")
    os.makedirs(ra)
    try:
        r = G.dung_bo(sp, {"nganh_ma": "my-pham"}, d, ra)
    except G.KhongVua as e:
        r = {"tam": {"shopee": [], "tiktok-shop": []}, "loi": [str(e)]}
    k = G.khuon()
    from PIL import Image
    tam_ok = all(Image.open(os.path.join(ra, t)).size == (int(k["canh"]), int(k["canh"])) for s in r["tam"].values() for t in s)
    dat(r["tam"]["shopee"] and tam_ok, f"bộ ảnh dựng được, mọi tấm {int(k['canh'])}×{int(k['canh'])}")
    ng = C.doc_json(os.path.join(ra, "sp-thu", "nguon-goc.json"))
    dat(ng and all(v["ai_tao"] == "không" and v["anh_goc"] for v in ng.values()), "mọi tấm có nguồn gốc ảnh thật, ai_tao: không")
    bia_tt = Image.open(os.path.join(ra, r["tam"]["tiktok-shop"][0])).convert("RGB")
    goc = [bia_tt.getpixel(p) for p in ((5, 5), (bia_tt.width - 6, 5), (5, bia_tt.height - 6))]
    dat(all(min(g) > 245 for g in goc), "bìa TikTok nền trắng")
    pl = any("phan-loai" in t for t in r["tam"]["shopee"]) or any("phân loại" in x for x in r["loi"])
    dat(pl, "20 phân loại: dựng tấm phân loại hoặc báo rõ không vừa (không vỡ máy)")


def thu_vong17(tam):
    print("vòng 17 — lỗi nghiệm thu dựng lại")
    D = co("doc_bang")      # Bản Miễn phí không có máy đọc bảng (báo cáo tuần là món Trọn bộ)
    if D is not None:
        dat(D.so("189.000") == 189000 and D.so("-30.450") == -30450 and D.so("0.125") == 0.125 and D.so("12.5") == 12.5,
            "V1: \"189.000\" đọc là 189 nghìn (trước: 189), số lẻ thường vẫn đúng")
    dat(bool(C.soi_ra_ngoai("Theo dõi fanpage của shop nha")), "V12: chữ \"fanpage\" trong bài sàn ⇒ chặn")
    CA, G = co("cham_anh"), co("ghep_anh")
    if CA is None or G is None or getattr(CA, "Image", None) is None:
        BO.append("vòng 17 ảnh: máy chưa có Pillow + numpy")
        return
    dat("Không có ảnh nào phải chụp lại" not in CA.to_chup_lai([], [("x · bìa TikTok", "nền không trơn")]),
        "V13: có tấm ✗ vì ảnh ⇒ chup-lai.md có dòng đó (trước: \"Không có ảnh nào phải chụp lại\")")
    heic = os.path.join(tam, "iphone.heic")
    with open(heic, "wb") as f:   # ghi: thư mục tạm của hệ điều hành
        f.write(b"\x00\x00\x00\x18ftypheic" + b"\x00" * 64)
    try:
        CA.mo_anh(heic)
        dat(False, "V15: tệp HEIC hỏng ⇒ báo rõ")
    except CA.AnhKhongDoc as e:
        dat("HEIC" in str(e) or "JPG" in str(e), "V15: ảnh HEIC không đọc được ⇒ nói cách đổi sang JPG, không vỡ máy")
    d = os.path.join(tam, "anh17")
    os.makedirs(d)
    ve_sp(os.path.join(d, "01.jpg"))
    sp = {"ma": "coc", "ten_goi": "Cốc", "shopee": {"phan_loai": [{"nhom": "Màu", "lua_chon": ["Đỏ nâu", "Xanh lam", "Trắng ngà", "Đen"]}]},
          "anh": {"vai": {"bia": "01.jpg", "loi_ich": "01.jpg", "kich_thuoc": "01.jpg", "phan_loai": "01.jpg", "trong_hop": "01.jpg"},
                  "bia_chu": "Cốc men nâu", "loi_ich_tieu_de": "Vì sao chọn", "loi_ich": ["Nặn tay", "Men an toàn", "Dùng lò vi sóng"],
                  "kich_thuoc": {"cao_cm": 7, "rong_cm": 8}, "trong_hop": ["Cốc", "Đĩa lót", "Thìa"]}}
    ra = os.path.join(tam, "ra17")
    os.makedirs(ra)
    r1 = G.dung_bo(sp, {"nganh_ma": "gom-thu-cong"}, d, ra)
    ng = C.doc_json(os.path.join(ra, "coc", "nguon-goc.json"))
    chu = [x for g in ng.values() for x in g.get("chu") or []]
    dat(not any("trái sang" in x for x in chu), "NT2: ảnh 1 món + 4 phân loại ⇒ không ghi \"Từ trái sang\" (trước: có)")
    dat(not any(x.strip() in ("1", "2", "3") for x in chu) and any("không đánh số" in x for x in r1["ghi"]),
        "V10: ảnh 1 món, hộp ghi 3 món ⇒ không đánh số lên ảnh, báo chủ shop chụp trải phẳng")
    import kiem_shop as KS
    sai = [f"{t}: {x}" for t, g in ng.items() for x in KS.soat_de(g, int(G.khuon()["canh"]))]
    dat(not sai, f"S2: soát lại từ nguon-goc.json — 0 tấm chữ đè sản phẩm, 0 sản phẩm bị cắt ({len(ng)} tấm){': ' + sai[0] if sai else ''}")
    gia = dict(next(iter(ng.values())))
    gia.update({"hop_sp": [[400, 400, 800, 800]], "vung_anh": [[0, 0, 1200, 1200]], "hop_chu": [[300, 500, 900, 600]], "tam_can": False})
    dat(bool(KS.soat_de(gia, 1200)), "S2: máy soát bắt được tấm cố tình cho chữ đè sản phẩm")
    # NT1: dựng lại sau khi bỏ hai tấm + đổi chữ ⇒ số và thứ tự tấm đổi; trước đây thư mục còn cả tấm cũ (12 tệp / 8 tấm)
    sp2 = json.loads(json.dumps(sp))
    del sp2["anh"]["vai"]["trong_hop"], sp2["anh"]["vai"]["phan_loai"], sp2["anh"]["vai"]["loi_ich"], sp2["anh"]["loi_ich"]
    del sp2["anh"]["trong_hop"], sp2["shopee"]
    sp2["anh"]["bia_chu"] = "Chữ mới sửa"     # (vòng 18) một ảnh gốc ⇒ tối đa 3 tấm: bớt hẳn tấm lợi ích để số đổi
    r2 = G.dung_bo(sp2, {"nganh_ma": "gom-thu-cong"}, d, ra)
    tren_dia = sorted(f"coc/{t}/{x}" for t in ("shopee", "tiktok") for x in os.listdir(os.path.join(ra, "coc", t)))
    dat(tren_dia == sorted(r2["tam"]["shopee"] + r2["tam"]["tiktok-shop"]) and len(r1["tam"]["shopee"]) != len(r2["tam"]["shopee"]),
        f"NT1: dựng lại ⇒ thư mục chỉ còn tấm của lần dựng mới ({len(tren_dia)} tệp = {len(r2['tam']['shopee']) + len(r2['tam']['tiktok-shop'])} tấm)")
    ng2 = C.doc_json(os.path.join(ra, "coc", "nguon-goc.json"))
    dat(any("Chữ mới sửa" in x for g in ng2.values() for x in g.get("chu") or []), "NT1: chữ sửa lên đúng tấm dựng lại")


def thu_vung_sp(tam):
    print("vùng sản phẩm + mặt nạ hỏng")
    CA, G = co("cham_anh"), co("ghep_anh")
    if CA is None or G is None or getattr(CA, "Image", None) is None:
        BO.append("vùng sản phẩm: máy chưa có Pillow + numpy")
        return
    from PIL import Image, ImageDraw
    d = os.path.join(tam, "anh-vung")
    os.makedirs(d)
    ve_sp(os.path.join(d, "01.jpg"), bua=True)        # nền bừa: máy không tự biết sản phẩm nằm đâu
    p = os.path.join(d, "01.jpg")
    W, H = Image.open(p).size
    vung = [0.38, 0.12, 0.62, 0.88]
    g = G.AnhGoc(p, vung_sp=vung)
    dat(g.hop is not None and not g.tach, "ghi `vung_sp` ⇒ máy biết sản phẩm nằm đâu dù nền bừa")
    nen = Image.new("RGB", (1200, 1200), (255, 0, 255))
    r = G.dat_anh(nen, g, (430, 0, 1200, 1200), uu=("tach", "phu", "vua"), mau_nen=(255, 0, 255))
    b = r.sp[0]
    dat(r.ro and b[0] >= r.anh[0] - 1 and b[1] >= r.anh[1] - 1 and b[2] <= r.anh[2] + 1 and b[3] <= r.anh[3] + 1,
        "khung dọc: sản phẩm nằm trọn trong ảnh đã cắt")
    ngoai = [nen.getpixel((x, y)) for x, y in ((440, 5), (1190, 1195)) if not (r.anh[0] <= x < r.anh[2] and r.anh[1] <= y < r.anh[3])]
    dat(all(c == (255, 0, 255) for c in ngoai), "phần dư quanh ảnh để màu nền tấm, không lấp dải ảnh mờ")
    ra = os.path.join(tam, "ra-vung")
    os.makedirs(ra)
    sp = {"ma": "vung", "ten_goi": "Hộp", "anh": {"vai": {"bia": "01.jpg", "kich_thuoc": "01.jpg"}, "bia_chu": "Hộp thử",
                                                   "vung_sp": {"01.jpg": vung}, "kich_thuoc": {"cao_cm": 20, "rong_cm": 8}}}
    r2 = G.dung_bo(sp, {"nganh_ma": "gom-thu-cong"}, d, ra)
    ng = C.doc_json(os.path.join(ra, "vung", "nguon-goc.json"))
    kt = [x for t, x in ng.items() if "kich-thuoc" in t]
    va = kt[0]["vung_anh"][0] if kt else [0, 0, 1200, 1200]
    dat(bool(kt) and all(c[1] >= va[3] or c[3] <= va[1] or c[0] >= va[2] for c in kt[0]["hop_chu"]),
        "ảnh nguyên nền: tấm kích thước dựng được, số đo nằm ngoài ảnh" + ("" if kt else f" — {r2['loi']}"))
    # mặt nạ hỏng: thân nửa trong suốt (bút máy) · mất một phần (đĩa bánh) ⇒ không được dùng ảnh tách
    m = Image.new("L", (600, 600), 0)
    ImageDraw.Draw(m).rectangle([200, 100, 400, 500], fill=255)
    dat(G.ty_ban_trong(m) < G.BAN_TRONG, "mặt nạ đặc: dùng được")
    ImageDraw.Draw(m).rectangle([220, 120, 380, 300], fill=110)
    dat(G.ty_ban_trong(m) > G.BAN_TRONG, "mặt nạ làm thân sản phẩm nửa trong suốt ⇒ bị loại")
    ve_sp(os.path.join(d, "02.jpg"))                  # nền trơn: tách được
    q = os.path.join(d, "02.jpg")
    g0 = G.AnhGoc(q)
    if g0.tach:
        h = [g0.hop[0] / g0.im.width, g0.hop[1] / g0.im.height, g0.hop[2] / g0.im.width, g0.hop[3] / g0.im.height]
        dat(G.AnhGoc(q, vung_sp=h).tach, "mặt nạ khớp vùng sản phẩm ⇒ vẫn dùng ảnh tách")
        dai = [h[0], h[1], min(0.98, h[2] + 0.5 * (h[2] - h[0])), h[3]]
        dat(not G.AnhGoc(q, vung_sp=dai).tach, "mặt nạ mất một phần so với vùng sản phẩm ⇒ dùng nguyên ảnh chụp")
    else:
        dat(False, "ảnh nền trơn mẫu phải tách được")
    try:
        G.doc_vung_sp({"anh": {"vung_sp": {"01.jpg": [380, 120, 620, 880]}}}, "01.jpg")
        dat(False, "`vung_sp` ghi bằng điểm ảnh ⇒ báo sai")
    except G.KhongVua:
        dat(True, "`vung_sp` ghi bằng điểm ảnh ⇒ báo sai, nói đúng cách ghi")


def thu_bao_cao(tam):
    print("báo cáo tuần (Trọn bộ)")
    B = co("bao_cao_tuan")
    if B is None:
        BO.append("báo cáo tuần: gói không có")
        print("  – BỎ QUA (gói không có máy này)")
        return
    gv = os.path.join(tam, "gv.csv")
    with open(gv, "w", encoding="utf-8") as f:   # ghi: thư mục tạm của hệ điều hành
        f.write("sku,ten,gia_von,ngay_cap_nhat\nA,a,50000,2026-12-01\nB,b,30000,2026-12-01\n")
    nt = os.path.join(tam, "nt.csv")
    with open(nt, "w", encoding="utf-8") as f:   # ghi: thư mục tạm của hệ điều hành
        f.write("ma_don,san,ngay,tien_khach_tra,phi_san_da_tru,ngay_kiem_phi,ship_shop_chiu,voucher_shop,sku,so_luong,ten_nguoi_nhan\n"
                "D1,shopee,2026-12-14,200000,30000,2026-12-20,0,10000,A,2,Nguyễn Thử\n"
                "D2,tiktok-shop,2026-12-15,90000,12000,2026-12-20,5000,0,B,1,Trần Giả\n")
    ra = os.path.join(tam, "bc")
    ma = B.main(["--ra", ra, "--gia-von", gv, "--nhap-tay", nt, "--quang-cao", "29000", "--bao-bi-moi-don", "3000"])
    bc = C.doc_json(os.path.join(ra, "bao-cao-tuan.json")) if ma == 0 else {"don": []}
    lai = {d["ma_don"]: d["lai"] for d in bc["don"]}
    # tính tay: QC chia theo doanh thu 200000 : 90000 ⇒ D1 = round(29000×200/290) = 20000, D2 = 9000
    # D1 = 200000 − 30000 − 0 − 10000 − 2×50000 − 3000 − 20000 = 37000 · D2 = 90000 − 12000 − 5000 − 0 − 30000 − 3000 − 9000 = 31000
    dat(lai == {"D1": 37000, "D2": 31000}, f"lãi từng đơn khớp tính tay (D1 37.000, D2 31.000) — máy: {lai}")
    tat_ca = "".join(open(os.path.join(ra, x), encoding="utf-8").read() for x in os.listdir(ra))
    dat("Nguyễn Thử" not in tat_ca and "Trần Giả" not in tat_ca, "cột người mua không xuống đĩa")
    thieu = os.path.join(tam, "thieu.csv")
    with open(thieu, "w", encoding="utf-8") as f:   # ghi: thư mục tạm của hệ điều hành
        f.write("ma_don,san,ngay,tien_khach_tra,ngay_kiem_phi,ship_shop_chiu,voucher_shop,sku,so_luong\nD1,shopee,2026-12-14,1,x,0,0,A,1\n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ma2 = B.main(["--ra", os.path.join(tam, "bc2"), "--gia-von", gv, "--nhap-tay", thieu])
    dat(ma2 == 1 and "phi_san_da_tru" in buf.getvalue(), "thiếu cột ⇒ DỪNG, nêu đúng tên cột")
    # (vòng 17) V1: số dạng chữ "200.000" trong form nhập tay ⇒ đúng lãi (trước: đọc 200 ⇒ lỗ cả báo cáo)
    nt1 = os.path.join(tam, "nt-chu.csv")
    with open(nt1, "w", encoding="utf-8") as f:   # ghi: thư mục tạm của hệ điều hành
        f.write("ma_don,san,ngay,tien_khach_tra,phi_san_da_tru,ngay_kiem_phi,ship_shop_chiu,voucher_shop,sku,so_luong\n"
                'D1,shopee,2026-12-14,"200.000","30.000",2026-12-20,0,"10.000",A,2\n')
    with contextlib.redirect_stdout(io.StringIO()):
        B.main(["--ra", os.path.join(tam, "bc-v1"), "--gia-von", gv, "--nhap-tay", nt1, "--quang-cao", "0"])
    v1 = C.doc_json(os.path.join(tam, "bc-v1", "bao-cao-tuan.json"))
    dat(v1["don"][0]["lai"] == 60000, f"V1: \"200.000\" trong file ⇒ lãi đơn 60.000 (máy: {v1['don'][0]['lai']})")
    # TikTok: dựng lại file quyết toán 1 đơn của dòng 8 — phí 11.193, ship người bán +4.144, `Tổng phí` −7.049
    cot = [r["cot"] for r in B.cot_mau() if r["san"] == "tiktok-shop" and r["file"] == "income"]
    gt = {"ID đơn hàng/điều chỉnh": "5801", "Loại giao dịch": "Đơn hàng", "Thời gian tạo đơn hàng": "2026-12-15",
          "Thời gian quyết toán đơn hàng": "2026-12-22", "Tổng số tiền quyết toán": "52.951", "Tổng doanh thu": "60.000",
          "Tổng phí": "-7.049", "Phí giao dịch": "-3.000", "Phí hoa hồng của TikTok Shop": "-6.000", "Phí xử lý đơn hàng": "-2.193",
          "Phí vận chuyển của người bán": "4.144"}

    def tt_csv(p, bo=()):
        with open(p, "w", encoding="utf-8", newline="") as f:   # ghi: thư mục tạm của hệ điều hành
            w = csv.writer(f)
            w.writerow([c for c in cot if c not in bo])
            w.writerow([gt.get(c, "0") for c in cot if c not in bo])
    gvd = os.path.join(tam, "gv-don.csv")
    with open(gvd, "w", encoding="utf-8") as f:   # ghi: thư mục tạm của hệ điều hành
        f.write("ma_don,gia_von\n5801,30000\n")
    tt_csv(os.path.join(tam, "tt.csv"))
    with contextlib.redirect_stdout(io.StringIO()):
        m8 = B.main(["--ra", os.path.join(tam, "bc-8"), "--tiktok-income", os.path.join(tam, "tt.csv"), "--tiktok-gia-von-don", gvd,
                     "--quang-cao", "0"])
    j8 = C.doc_json(os.path.join(tam, "bc-8", "bao-cao-tuan.json")) if m8 == 0 else {"don": [{}], "ba_viec": []}
    md8 = open(os.path.join(tam, "bc-8", "bao-cao-tuan.md"), encoding="utf-8").read() if m8 == 0 else ""
    d8 = j8["don"][0]
    dat(d8.get("phi_san") == 11193 and d8.get("ship_shop") == -4144 and "sàn ghi 7.049 đ" in md8 and d8.get("lai") == 22951,
        f"dòng 8: phí 11.193 − tiền ship sàn trả lại 4.144 = 7.049 khớp `Tổng phí`, lãi 22.951 (máy: phí {d8.get('phi_san')}, "
        f"ship {d8.get('ship_shop')}, lãi {d8.get('lai')})")
    bv = j8.get("ba_viec") or []
    dat(len(bv) == 3 and all(any(ch.isdigit() for ch in x["vi"]) for x in bv), "V14: \"Tuần tới làm 3 việc\", mỗi việc kèm một con số trong báo cáo")
    tt_csv(os.path.join(tam, "tt-thieu.csv"), bo=("Phí giao dịch",))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        m2 = B.main(["--ra", os.path.join(tam, "bc-v2"), "--tiktok-income", os.path.join(tam, "tt-thieu.csv"), "--tiktok-gia-von-don", gvd])
    dat(m2 == 1 and "Phí giao dịch" in buf.getvalue(), "V2: thiếu một cột phí ⇒ DỪNG, nêu đúng tên cột (trước: chạy tiếp, phí thiếu)")
    KM = co("kiem_khuyen_mai")
    if KM and KM.TQ:
        gv2 = os.path.join(tam, "gv2.csv")
        with open(gv2, "w", encoding="utf-8") as f:   # ghi: thư mục tạm của hệ điều hành
            f.write("sku,ten,gia_von,gia_ban,ngay_doi_gia_ban,ngay_cap_nhat\nA,a,50000,120000,2026-09-01,2026-12-01\n")
        lich = {"gia_von": gv2, "phi_san": {"shopee": {"phan_tram": 15, "ngay_kiem": "2026-12-20"}}, "lai_toi_thieu_moi_don": 5000,
                "dot": [{"ten": "giả", "san": "shopee", "tu": "2027-01-01", "den": "2027-01-02", "sku": "A", "gia_goc": 150000,
                         "gia_giam": 120000}, {"ten": "lỗ", "san": "shopee", "tu": "2027-01-01", "den": "2027-01-02", "sku": "A",
                                               "gia_goc": 120000, "gia_giam": 60000}]}
        c, _, _ = KM.kiem(lich, tam)
        dat(any("giá gạch" in x for x in c), "khuyến mãi: giá gạch cao hơn giá niêm yết ⇒ chặn")
        dat(any("lãi một đơn" in x for x in c), "khuyến mãi: lãi sau giảm ≤ lãi tối thiểu ⇒ chặn")


def thu_video(tam):
    print("video (Trọn bộ)")
    V = co("dung_video_san")
    if V is None:
        BO.append("video: gói không có")
        print("  – BỎ QUA (gói không có máy này)")
        return
    d = os.path.join(tam, "anh-video")
    os.makedirs(d)
    if co("cham_anh") is not None:
        ve_sp(os.path.join(d, "01.jpg"))
    p, bc = V.dung_mot({"ma": "x", "video": {"moc": "Thử"}}, {"nganh_ma": "my-pham"}, d, os.path.join(tam, "v"))
    dat(p is None and any("clip" in x for x in bc["loi"]), "không có clip quay thật ⇒ không dựng video từ ảnh tĩnh")
    if not shutil.which("ffmpeg") or co("cham_anh") is None:
        BO.append("video hai tệp: máy chưa có ffmpeg / Pillow")
        return
    from PIL import Image
    # máy soát khung bắt được đúng lỗi vòng 16: tấm ảnh vuông 740 px dán giữa nền trơn 1080×1920
    nen = Image.new("RGB", (1080, 1920), (235, 230, 220))
    ve_sp(os.path.join(tam, "vuong.jpg"), bua=True, canh=740)
    nen.paste(Image.open(os.path.join(tam, "vuong.jpg")), (170, 230))
    nen.save(os.path.join(tam, "cu.png"))
    V.ffmpeg(["-loop", "1", "-t", "2", "-i", os.path.join(tam, "cu.png"), "-vf", "fps=30", "-pix_fmt", "yuv420p", os.path.join(tam, "cu.mp4")])
    dat(len(V.soat_phu_kin(os.path.join(tam, "cu.mp4"))[1]) >= 1, "máy soát khung bắt được cảnh kiểu cũ: tấm ảnh vuông dán giữa nền trơn")
    # (vòng 17) chỉ 2 clip × 5 giây, có nhiễu như điện thoại (~12 Mbps) — trước: từ chối "48% < 50%", tệp 1080×1920 nặng 20+ MB.
    # Clip = lia máy trên chính ảnh chụp (như ca nghiệm thu vòng 16), ảnh nền bừa ⇒ cảnh ảnh tĩnh dựng từ ảnh gốc.
    ve_sp(os.path.join(d, "02-bua.jpg"), bua=True)
    for i in (1, 2):
        V.ffmpeg(["-loop", "1", "-t", "5", "-framerate", "30", "-i", os.path.join(d, "02-bua.jpg"), "-vf",
                  "scale=-2:1920,crop=1080:1920:'(in_w-1080)*t/5':0,noise=alls=14:allf=t+u,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                  "-b:v", "12M", "-frames:v", "150", os.path.join(d, f"clip-{i}.mp4")])
    sp = {"ma": "x", "video": {"moc": "Cốc nặn tay", "loi_ich": ["Men an toàn"], "goi": "Bấm giỏ hàng"},
          "anh": {"vai": {"bia": "02-bua.jpg", "kich_thuoc": "02-bua.jpg"}, "kich_thuoc": {"cao_cm": 7, "rong_cm": 8}}}
    ket, bc = V.dung_mot(sp, {"nganh_ma": "gom-thu-cong"}, d, os.path.join(tam, "v2"))
    b = bc["ban"]
    tt, sh = b.get("tiktok-shop") or {}, b.get("shopee") or {}
    dat(bool(ket) and set(ket) == {"tiktok-shop", "shopee"} and tt.get("dat") and sh.get("dat"),
        "2 clip 5 giây ⇒ vẫn ra HAI tệp (bớt ảnh tĩnh, video ngắn lại), cả hai đạt mọi dòng soát" + "".join(f" · ✗ {x}" for x in bc["loi"]))
    dat(tt.get("co") == [1080, 1920] and (tt.get("mb") or 99) <= L.so("tiktok-shop", "video_co", "mb"),
        f"bản TikTok Shop 1080×1920, {tt.get('mb')} MB ≤ trần chặt (clip nhiễu)")
    dat(sh.get("co") == [720, 1280] and (sh.get("ty_le_anh_tinh") or 1) <= L.so("shopee", "video_watermark", "pt") / 100 + 0.005
        and 10 <= (sh.get("giay_that") or 0) <= 60, f"bản Shopee 720×1280, ảnh tĩnh {sh.get('ty_le_anh_tinh')} ≤ 20%, {sh.get('giay_that')} giây")
    dat(not tt.get("khung_ho") and not sh.get("khung_ho") and bool(tt.get("khung_soat")), "mọi giây video phủ kín khung dọc (máy soát từng giây)")
    tinh = [x for x in tt.get("doan") or [] if x["loai"].startswith("ảnh tĩnh")]
    dat(bool(tinh) and all(x["vai"] != "bia" or x["nhip"] == "mo" or x["chu"] == "Bấm giỏ hàng" for x in tinh) and all(
        x["vai"] != "kich_thuoc" or "7 cm" in x["chu"] for x in tinh), "V9 / NT1: chữ từng cảnh ảnh lấy từ bản thảo đúng vai ảnh")


def _sha(p):
    import hashlib
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def thu_vong18(tam):
    """(vòng 18) BH29: thiếu một tấm bìa không được làm hỏng cả lượt. Mỗi ca dựng lại đúng tình huống, đòi kết quả mới."""
    print("vòng 18 — giao phần đăng được, ghi rõ việc chủ còn nợ")
    CA, G = co("cham_anh"), co("ghep_anh")
    if CA is None or G is None or getattr(CA, "Image", None) is None:
        BO.append("vòng 18: máy chưa có Pillow + numpy")
        return
    import dung_shop as DS
    import kiem_shop as KS
    CA._AI[:] = [None]          # như Bản Miễn phí / chưa cài bộ tách nền: ảnh nền bừa không tách được
    goc = os.path.join(C.GOC, "_tam", f"thu-shop-san-18-{os.getpid()}")
    shutil.rmtree(goc, ignore_errors=True)
    kiem_goc = DS.K.kiem
    DS.K.kiem = lambda bt: tuple([x for x in kq if "ho-so-chua-dien" not in x[1] and "khuon-sot" not in x[1]]
                                 for kq in kiem_goc(bt))     # gói mới chưa điền hồ sơ: bỏ đúng dòng đó như that()
    try:
        bt = C.doc_json(os.path.join(C.PHONG, "mau", "ban-thao-mau.json"))
        for ma, bua in (("sp-a", False), ("sp-b", True)):
            os.makedirs(os.path.join(goc, "anh", ma))
            ve_sp(os.path.join(goc, "anh", ma, "01.jpg"), bua=bua)
        for sp, ma in zip(bt["san_pham"], ("sp-a", "sp-b")):
            sp["ma"], sp["anh_chup"] = ma, os.path.join(goc, "anh", ma)
            sp["anh"]["vai"] = {v: "01.jpg" for v in ("bia", "loi_ich", "boi_canh", "kich_thuoc", "trong_hop", "can", "cach_dung")}
            sp["anh"]["vung_sp"] = {"01.jpg": [0.38, 0.12, 0.62, 0.88]}
            sp["anh"].pop("phong_to", None)
        # sản phẩm vẽ hẹp (1/5 khung) ⇒ ô chữ cạnh nó hẹp; câu ngắn lại để ca này chỉ thử chuyện nợ, không thử ô chữ
        txt = json.dumps(bt, ensure_ascii=False).replace("Vừa tay, mang theo dễ", "Gọn tay").replace("Dạng lỏng, thấm nhanh", "Thấm nhanh")
        bt = json.loads(txt)
        pbt = os.path.join(goc, "ban-thao.json")

        def dung(b, *them):
            with open(pbt, "w", encoding="utf-8") as f:   # ghi: _tam của khung (ca thử, xoá cuối hàm)
                json.dump(b, f, ensure_ascii=False)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ma = DS.main([pbt, "--ra", os.path.join(goc, "bo")] + list(them))
            return ma, buf.getvalue()

        def kiem():
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ma = KS.main([goc])
            return ma, buf.getvalue()
        bo = os.path.join(goc, "bo")
        ma, out = dung(bt)
        bc = C.doc_json(os.path.join(bo, "bao-cao-dung.json"))
        no = [(n["ma"], n.get("san")) for n in bc.get("no", []) if n.get("san")]
        dat(ma == 0 and no == [("sp-b", "tiktok-shop")] and "XONG phần đăng được" in out,
            f"K1 · ảnh nền bừa thiếu bìa TikTok ⇒ mã 0, giao phần đăng được, nợ đúng 1 bìa (trước: mã 1 CHƯA XONG) — mã {ma}, nợ {no}")
        dat(not os.path.isdir(os.path.join(bo, "sp-b", "tiktok")) and bool(os.listdir(os.path.join(bo, "sp-a", "tiktok"))),
            "món còn nợ: KHÔNG có thư mục ảnh TikTok (không lỡ đăng bộ thiếu bìa); món kia đủ")
        doc = open(os.path.join(bo, "DOC-TRUOC.md"), encoding="utf-8").read()
        dat(doc.lstrip().split("\n", 3)[2].startswith("## ⏳ CHƯA ĐĂNG ĐƯỢC") and "TikTok Shop: CHƯA ĐĂNG ĐƯỢC" in doc,
            "DOC-TRUOC.md mở đầu bằng mục CHƯA ĐĂNG ĐƯỢC, nói món nào, sàn nào, chụp ra sao")
        m, o = kiem()
        dat(m == 0, "kiem_shop: nợ đã khai ⇒ ĐẠT (trước: thiếu 01-bia ⇒ TRƯỢT, chặng 2 không bao giờ mở)" + ("" if m == 0 else " · " + o[-300:]))
        # K5 · nợ không khai, lỗi máy thật ⇒ vẫn TRƯỢT
        p_bc = os.path.join(bo, "bao-cao-dung.json")
        goc_bc = open(p_bc, encoding="utf-8").read()

        def thu_hong(ten, lam, phuc):
            lam()
            m_, o_ = kiem()
            phuc()
            dat(m_ == 1, f"K5 · {ten} ⇒ TRƯỢT")

        def ghi_bc(x):
            with open(p_bc, "w", encoding="utf-8") as f:   # ghi: _tam của khung (ca thử)
                f.write(x)
        b2 = json.loads(goc_bc)
        b2["no"] = []
        b2["san_pham"][1]["no"] = []
        thu_hong("thiếu bìa mà không khai nợ", lambda: ghi_bc(json.dumps(b2, ensure_ascii=False)), lambda: ghi_bc(goc_bc))
        p_doc = os.path.join(bo, "DOC-TRUOC.md")
        thu_hong("có nợ nhưng DOC-TRUOC.md không ghi CHƯA ĐĂNG ĐƯỢC",
                 lambda: open(p_doc, "w", encoding="utf-8").write(doc.replace("CHƯA ĐĂNG ĐƯỢC", "đang chờ")),   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
                 lambda: open(p_doc, "w", encoding="utf-8").write(doc))   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
        lac = os.path.join(bo, "sp-b", "tiktok")
        thu_hong("có nợ nhưng thư mục TikTok của món đó vẫn có ảnh",
                 lambda: (os.makedirs(lac), shutil.copy(os.path.join(bo, bc["san_pham"][0]["tam"]["shopee"][1]), lac)),   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
                 lambda: shutil.rmtree(lac))   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
        t0 = os.path.join(bo, bc["san_pham"][0]["tam"]["shopee"][1])
        t0b = open(t0, "rb").read()
        thu_hong("lỗi máy: thiếu tệp ảnh", lambda: os.remove(t0), lambda: open(t0, "wb").write(t0b))   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
        p_ng = os.path.join(bo, "sp-a", "nguon-goc.json")
        ng_cu = open(p_ng, encoding="utf-8").read()
        ng = json.loads(ng_cu)
        k1 = bc["san_pham"][0]["tam"]["shopee"][1]
        if ng[k1].get("hop_sp"):
            ng[k1]["hop_chu"] = ng[k1]["hop_chu"] + [ng[k1]["hop_sp"][0]]
        else:
            ng[k1]["hop_chu"] = ng[k1]["hop_chu"] + [ng[k1]["vung_anh"][0]]
        thu_hong("lỗi máy: chữ đè sản phẩm", lambda: open(p_ng, "w", encoding="utf-8").write(json.dumps(ng)),   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
                 lambda: open(p_ng, "w", encoding="utf-8").write(ng_cu))   # ghi: thư mục ra thử dưới _tam của khung (goc), làm hỏng rồi trả lại; xoá cả thư mục cuối hàm
        b3 = json.loads(goc_bc)
        b3["loi"] = ["sp-a: tấm kích thước: chữ dài quá"]
        thu_hong("máy dựng báo lỗi máy ✗", lambda: ghi_bc(json.dumps(b3, ensure_ascii=False)), lambda: ghi_bc(goc_bc))
        # K2 · chủ bỏ ảnh nền trơn cho món nợ rồi "chạy tiếp": món đó hết nợ, món kia y nguyên từng byte
        a_tep = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(bo, "sp-a")) for f in fs)
        truoc = {p: _sha(p) for p in a_tep}
        ve_sp(os.path.join(goc, "anh", "sp-b", "02-nen-trang.jpg"))   # chủ bỏ thêm ảnh nền trơn, AI chưa kịp sửa bản thảo
        ma2, out2 = dung(bt)
        bc2 = C.doc_json(p_bc)
        sau = {p: _sha(p) for p in a_tep if os.path.isfile(p)}
        dat(ma2 == 0 and not [n for n in bc2.get("no", []) if n.get("san")] and os.path.isdir(os.path.join(bo, "sp-b", "tiktok")),
            "K2 · chủ bỏ thêm ảnh nền trơn rồi \"chạy tiếp\" (bản thảo chưa sửa) ⇒ món đó hết nợ, có bộ TikTok")
        dat(sau == truoc and "sp-a: giữ nguyên" in out2, f"K2 · món đã xong giữ nguyên từng byte ({len(truoc)} tệp)")
        # K3 · shop.san một sàn ⇒ 0 tệp, 0 chữ của sàn kia
        for chon, khac, thu in ((["shopee"], "TikTok", "tiktok"), (["tiktok-shop"], "Shopee", "shopee")):
            b4 = json.loads(json.dumps(bt))
            b4["shop"]["san"] = chon
            ma4, out4 = dung(b4)
            tep = [os.path.join(dp, f) for dp, _, fs in os.walk(bo) for f in fs]
            co_khac = [t for t in tep if f"/{thu}/" in t.replace(os.sep, "/") or t.endswith(f"bai-{thu}.md")
                       or (f"-{thu}.zip" in t)]
            doc4 = open(os.path.join(bo, "DOC-TRUOC.md"), encoding="utf-8").read()
            dat(ma4 == 0 and not co_khac and khac not in doc4 and khac not in out4.split("[2/5]")[1],
                f"K3 · shop.san = {chon} ⇒ mã 0, 0 tệp {khac}, 0 lần nhắc {khac} ở việc phải làm và màn hình — mã {ma4}, {len(co_khac)} tệp")
            m5, o5 = kiem()
            dat(m5 == 0, f"K3 · kiem_shop với shop.san = {chon} ĐẠT")
        # không món nào đăng được ⇒ không báo xong
        b6 = json.loads(json.dumps(bt))
        b6["shop"]["san"] = ["tiktok-shop"]
        os.remove(os.path.join(goc, "anh", "sp-b", "02-nen-trang.jpg"))   # ghi: ảnh thử dưới _tam của khung
        for ma in ("sp-a", "sp-b"):
            ve_sp(os.path.join(goc, "anh", ma, "01.jpg"), bua=True)
        ma6, out6 = dung(b6)
        m7, _ = kiem()
        dat(ma6 == 1 and "chưa món nào đăng được" in out6 and m7 == 1, "không món nào đăng được ⇒ mã 1, kiem_shop TRƯỢT (không báo xong)")
        # ảnh: vòng phóng chỉ khi AI ghi đúng chỗ · một ảnh gốc ⇒ ít tấm mà khác nhau
        d = os.path.join(goc, "anh-vong")
        os.makedirs(d)
        ve_sp(os.path.join(d, "01.jpg"))
        sp = {"ma": "vong", "ten_goi": "Cốc", "anh": {"vai": {v: "01.jpg" for v in ("bia", "loi_ich", "boi_canh", "kich_thuoc", "can",
                                                                                     "cach_dung", "trong_hop")},
              "bia_chu": "Cốc men", "can_tieu_de": "Men bóng", "can_chu": "Miệng cốc màu trắng", "boi_canh_chu": "Uống trà",
              "loi_ich": ["Còn dùng tốt", "Nặn tay"], "kich_thuoc": {"cao_cm": 7}, "trong_hop": ["Cốc", "Đĩa"],
              "cach_dung": ["Rửa nhẹ", "Lau khô"]}}
        r = G.dung_bo(sp, {"nganh_ma": "gom-thu-cong", "san": ["shopee"]}, d, os.path.join(goc, "ra-vong"))
        ngv = C.doc_json(os.path.join(goc, "ra-vong", "vong", "nguon-goc.json"))
        dat(not any("vòng" in b for g in ngv.values() for b in g["buoc"]),
            "chưa ghi `anh.phong_to` ⇒ 0 vòng phóng (trước: vòng phóng vào chỗ máy đoán — BH29 thìa, chữ Nikon)")
        dat(len(r["tam"]["shopee"]) <= 1 + int(G.khuon()["tam_them_moi_anh"]) and bool(r["chup_them"]),
            f"một ảnh gốc ⇒ {len(r['tam']['shopee'])} tấm khác nhau (trước: 7 tấm gần giống), nhắc chụp thêm góc")
        sp["anh"]["phong_to"] = {"Miệng cốc màu trắng": [0.42, 0.30, 0.58, 0.45]}
        r = G.dung_bo(sp, {"nganh_ma": "gom-thu-cong", "san": ["shopee"]}, d, os.path.join(goc, "ra-vong"))
        ngv = C.doc_json(os.path.join(goc, "ra-vong", "vong", "nguon-goc.json"))
        dat(any("vùng AI ghi" in b for g in ngv.values() for b in g["buoc"]), "ghi `anh.phong_to` cho chú thích ⇒ vòng phóng đúng vùng đó")
        dat(all(KS.soat_de(g, 1200) == [] for g in ngv.values()), "tấm có vòng phóng: 0 chữ đè sản phẩm")
        # trang tổng kết (Trọn bộ): một tệp .zip mỗi món, mỗi sàn đăng được, đủ ảnh
        TK = co("tong_ket")
        if TK is not None:
            import zipfile
            for ma in ("sp-a", "sp-b"):
                ve_sp(os.path.join(goc, "anh", ma, "01.jpg"), bua=(ma == "sp-b"))
            dung(bt)
            bc8 = C.doc_json(p_bc)
            dang = [(r_["ma"], s_, len(t)) for r_ in bc8["san_pham"] for s_, t in r_["tam"].items() if t]
            zs = sorted(x for x in os.listdir(os.path.join(bo, "tai-ve")))
            du = all(len(zipfile.ZipFile(os.path.join(bo, "tai-ve", f"{m_}-{'tiktok' if s_ == 'tiktok-shop' else s_}.zip")).namelist()) == n
                     for m_, s_, n in dang)
            html_ = open(os.path.join(bo, "tong-ket.html"), encoding="utf-8").read()
            dat(len(zs) == len(dang) and du and "CHƯA ĐĂNG ĐƯỢC" in html_ and " download " not in html_,
                f"trang tổng kết: {len(zs)} tệp .zip = {len(dang)} bộ đăng được, đủ ảnh; khối CHƯA ĐĂNG ĐƯỢC; không dựa vào thuộc tính download")
            vd_ = os.path.join(goc, "vd-quay-lai")
            os.makedirs(vd_)
            with open(os.path.join(vd_, "bao-cao-video.json"), "w", encoding="utf-8") as f:   # ghi: thư mục thử dưới _tam của khung
                json.dump([{"ma": "sp-a", "ban": {}, "quay_lai": ["clip-1.mp4"]}, {"ma": "sp-b", "ban": {}}], f)
            h2 = TK.trang(bo, bt, bc8, video_dir=vd_)
            dat("Clip nên quay lại" in h2 and "clip-1.mp4" in h2 and "Clip nên quay lại" not in html_,
                "trang tổng kết nói tên clip nên quay lại (trước: chỉ nằm trong JSON)")
        T_ = co("trang_shop")
        b9 = {"no": [{"ma": "sp-b", "san": "tiktok-shop", "ly_do": "x", "cach": "y"}], "dang_duoc": [{"ma": "sp-a", "san": "shopee"}], "cho_dien": True}
        no9 = "\n".join(T_.phan_no(bt, b9))
        dat("Đủ ảnh để đăng" in no9 and "điền hết ô `chủ shop điền`" in no9, "còn ô chủ shop điền ⇒ không nói 'đăng được ngay'")
        kb1 = T_.kich_ban(bt["san_pham"][0], "Shop", cac_san=["shopee"])
        dat("TikTok" not in kb1 and "shopee.mp4" in kb1 and "TikTok" in T_.kich_ban(bt["san_pham"][0], "Shop"),
            "kịch bản video chỉ nhắc sàn chủ shop bán")
        p_hs = os.path.join(goc, "hs.md")
        kq_hs = []
        for dong in ("- chay_thu: có — thử", "  ↳ đổi thành `- chay_thu: có — <vì sao>`"):
            with open(p_hs, "w", encoding="utf-8") as f:   # ghi: hồ sơ giả dưới _tam của khung
                f.write("- thuong_hieu: A\n" + dong + "\n")
            kq_hs.append(C.ho_so_chay_thu(p_hs))
        dat(kq_hs == [True, False], "nhận ra hồ sơ chạy thử, không nhầm dòng hướng dẫn")
        T = co("tach_nen_ai")
        if T is not None:
            dat(not T.doc_loi_chu("cài tách nền") and not T.doc_loi_chu("chưa") and T.doc_loi_chu("đồng ý tải mô hình"),
                "tải mô hình 170 MB: \"cài tách nền\" chưa phải đồng ý tải; phải trả lời đúng câu hỏi tải")
    finally:
        DS.K.kiem = kiem_goc
        shutil.rmtree(goc, ignore_errors=True)


def main():
    tam = tempfile.mkdtemp(prefix="thu-shop-san-")
    try:
        thu_luat()
        thu_chu()
        thu_anh(tam)
        thu_vong17(tam)
        thu_vung_sp(tam)
        thu_bao_cao(tam)
        thu_video(tam)
        thu_vong18(tam)
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    print(("TRƯỢT" if LOI else "ĐẠT") + f" — {len(LOI)} lỗi" + (f" · bỏ qua: {'; '.join(BO)}" if BO else ""))
    return 1 if LOI else 0


if __name__ == "__main__":
    sys.exit(main())

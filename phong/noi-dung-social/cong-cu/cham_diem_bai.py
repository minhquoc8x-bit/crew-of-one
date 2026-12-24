#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cham_diem_bai.py — thang điểm bài 100 điểm + cổng 3 vòng (12/12/2026).

Nguồn ý: AgriciDaniel/claude-blog (github.com/AgriciDaniel/claude-blog, giấy phép MIT, xem 12/12/2026) — thang 100 điểm
chia 5 nhóm, máy chấm trước rồi người mới xét, và vòng "sửa → chấm lại" tối đa 3 lần, hết 3 lần thì trả chẩn đoán
chứ không giao bài nửa vời. Viết lại từ đầu cho MNMD, không chép mã hay chữ của họ. Tiêu chí lấy từ luật của chính
khung: `phong/noi-dung-social/luat-viet-rut-gon.md` (mục 1, 3, 4, 7) và luật phòng SEO/GEO (Bản Trọn bộ).
Thang + ngưỡng: `phong/noi-dung-social/thang-diem-bai.md`.

Hai loại bài (máy nhận theo tên tệp):
  bai-fb-*.md   bài mạng xã hội (phòng Nội dung & Social)
  bai-web-*.md  bài trên web cho Google/AI trích dẫn (phòng SEO/GEO viết, chữ theo luật phòng Nội dung)

Chạy (từ gốc khung):
  py -B phong/noi-dung-social/cong-cu/cham_diem_bai.py <tệp hoặc thư mục ra> [--ho-so P] [--json]
     chấm, in điểm từng nhóm + việc cần sửa. KHÔNG ghi tệp nào (dùng được trong dòng `lenh:` của KIỂM CHUNG).
  …  --ghi-vong     người viết chấm một vòng: ghi một dòng vào `cham-diem.tsv` cạnh thư mục ra (ngoài `ra/`), đếm vòng.
  …  --khong-co-thi-bo-qua   không có bài nào ⇒ KHÔNG ÁP, mã 0.
Mã thoát: 0 = mọi bài qua cổng (≥ NGUONG, 0 lỗi chặn) · 1 = còn bài chưa qua · 2 = sai tham số / không có bài
          · 3 = đã hết 3 vòng mà còn bài chưa qua ⇒ DỪNG, báo chủ thật là chưa xong, kèm chẩn đoán.
Chỉ thư viện chuẩn.
"""
import glob
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402

NGUONG = 85          # qua cổng: ≥ 85 và 0 lỗi chặn
NGUONG_SUA = 70      # 70–84: sửa nhóm thấp nhất rồi chấm lại · < 70: viết lại
SO_VONG = 3
LOG = "cham-diem.tsv"

# luat-viet-rut-gon.md mục 3 — cụm cắt bỏ (so không dấu hoa/thường)
SAO = ["trong thời đại ngày nay", "trong bối cảnh hiện nay", "hãy cùng khám phá", "không chỉ", "giải pháp tối ưu",
       "giải pháp toàn diện", "nâng tầm trải nghiệm", "khẳng định vị thế", "vô cùng", "tuyệt vời", "hàng đầu",
       "nâng cao trải nghiệm", "nhiều chuyên gia cho rằng", "theo nghiên cứu", "tóm lại", "đáp ứng mọi nhu cầu",
       "mang đến cho bạn", "đồng hành cùng bạn"]
LIEN_HE = ["nhắn", "gọi", "inbox", "zalo", "page", "đặt", "ghé", "liên hệ", "hotline", "tin nhắn", "để lại"]
RE_SO = re.compile(r"\d")
RE_CAU = re.compile(r"(?<=[.!?…])\s+|\n+")
RE_TU = re.compile(r"\w+", re.U)
RE_HEAD = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.M)
RE_NGAY = re.compile(r"\b(\d{1,2}/\d{1,2}/\d{4}|\d{4}-\d{2}-\d{2})\b")
RE_ANH = re.compile(r"!\[([^\]]*)\]\(")


def tu(s):
    return RE_TU.findall(s)


def cau(s):
    s = re.sub(r"^#{1,6}\s.*$", "", s, flags=re.M)
    return [c.strip() for c in RE_CAU.split(s) if len(tu(c)) >= 2]


def doan(s):
    return [d.strip() for d in re.split(r"\n\s*\n", s) if d.strip() and not d.strip().startswith(("#", "|", "- ", "* ", "!["))]


def thap(s):
    return s.lower()


def ds(v):
    if not v or KP.RE_KHUON.search(v) or v.strip().lower() in KP.TRONG:
        return []
    return [x.strip() for x in re.split(r"\s·\s|,", v) if x.strip()]


def nhom_du_lieu(bai, o, diem, loi, viec):
    """Dữ liệu thật (luat-viet-rut-gon mục 1, 6) — 30 điểm."""
    t = thap(bai)
    d = 0
    if RE_SO.search(bai):
        d += 10
    else:
        viec.append("thêm một con số / ngày / giờ thật lấy từ hồ sơ hoặc brief")
    ten = [x for x in [o.get("thuong_hieu"), o.get("tu_xung")] if x and not KP.RE_KHUON.search(x)]
    if any(thap(x) in t for x in ten):
        d += 5
    else:
        viec.append("bài chưa có tên doanh nghiệp hay cách tự xưng của hồ sơ")
    # chi tiết của CHÍNH hồ sơ: một cặp hai tiếng liền nhau lấy từ ô sản phẩm/dịch vụ, chuyện nghề hoặc câu khách hỏi
    nguon = [o.get("san_pham_dich_vu"), o.get("cau_khach_hay_hoi")] + [v for k, v in o.items() if k.startswith("chuyen_")]
    cap = {" ".join(w[i:i + 2]) for x in nguon for y in ds(x) for w in [tu(thap(y))] for i in range(len(w) - 1)}
    cap = {c for c in cap if not re.search(r"\d", c)}
    tu_bai = tu(t)
    cap_bai = {" ".join(tu_bai[i:i + 2]) for i in range(len(tu_bai) - 1)}
    if cap & cap_bai or not cap:
        d += 10
    else:
        viec.append("chưa có chi tiết nào lấy từ hồ sơ (sản phẩm/dịch vụ, chuyện nghề, câu khách hỏi)")
    if re.search(r"\b(nhầm|sai|lỗi|thiếu|quên|hỏng|trễ|chưa|không nhận|không làm|không bán|tiếc)\b", t):
        d += 5
    else:
        viec.append("thiếu một chỗ thừa nhận giới hạn, sai lầm hoặc điều không làm (mục 6)")
    diem["du_lieu"] = (d, 30)


def nhom_nhip(bai, diem, viec, toi_da=20):
    cs = cau(bai)
    if not cs:
        diem["nhip"] = (0, toi_da)
        return
    dai = [len(tu(c)) for c in cs]
    d = 0
    # đếm theo TIẾNG (tiếng Việt một âm tiết một chữ): 20 tiếng ≈ một hơi đọc
    if dai[0] <= 20:
        d += 8
    elif dai[0] <= 25:
        d += 4
        viec.append(f"câu đầu {dai[0]} tiếng — cắt còn ≤ 20 (mục 4)")
    else:
        viec.append(f"câu đầu {dai[0]} tiếng — cắt còn ≤ 20 (mục 4)")
    if max(dai) >= 3 * min(dai):
        d += 8
    elif max(dai) >= 2 * min(dai):
        d += 4
        viec.append("câu dài nhất mới gấp 2 câu ngắn nhất — thêm một câu chốt ngắn cho đủ 3 lần (mục 4)")
    else:
        viec.append("câu dài ngắn gần bằng nhau — thêm một câu chốt ngắn (mục 4)")
    if sum(dai) / len(dai) <= 25:
        d += 4
    else:
        viec.append("câu trung bình dài quá 25 tiếng — ngắt bằng dấu chấm")
    diem["nhip"] = (round(d * toi_da / 20), toi_da)


def nhom_sao(bai, diem, viec, toi_da=25):
    t = thap(bai)
    gap = [c for c in SAO if c in t]
    for c in gap:
        viec.append(f'bỏ cụm sáo "{c}" (luat-viet-rut-gon mục 3)')
    diem["khong_sao"] = (max(0, toi_da - 5 * len(gap)), toi_da)


def nhom_giong(bai, o, diem, viec):
    d = 0
    hoa = [w for w in tu(bai) if len(w) >= 4 and w.isupper() and not w.isdigit()
           and not any(w.lower() in thap(x) for x in [o.get("thuong_hieu") or ""])]
    if not hoa:
        d += 5
    else:
        viec.append(f"bỏ VIẾT HOA cả chữ: {', '.join(hoa[:3])} (mục 7)")
    if bai.count("!") <= 1:
        d += 5
    else:
        viec.append(f"{bai.count('!')} dấu chấm than — giữ tối đa 1 (mục 7)")
    diem["giong"] = (d, 10)


def nhom_loi_moi(bai, o, diem, viec, toi_da=15):
    ds_doan = doan(bai)
    cuoi = thap(" ".join(ds_doan[-2:])) if ds_doan else ""
    kenh = [w for x in ds(o.get("kenh_chot_don")) for w in tu(thap(x)) if len(w) >= 4]
    if any(w in cuoi for w in LIEN_HE + kenh):
        diem["loi_moi"] = (toi_da, toi_da)
    else:
        diem["loi_moi"] = (0, toi_da)
        viec.append("đoạn cuối chưa có lời mời + cách liên hệ của ô kenh_chot_don (mục 7)")


def cham_fb(bai, o):
    diem, loi, viec = {}, [], []
    nhom_du_lieu(bai, o, diem, loi, viec)
    nhom_nhip(bai, diem, viec)
    nhom_sao(bai, diem, viec)
    nhom_giong(bai, o, diem, viec)
    nhom_loi_moi(bai, o, diem, viec)
    return diem, loi, viec


def cham_web(bai, o):
    """5 nhóm theo khung của claude-blog, tiêu chí là luật MNMD: Nội dung 30 · SEO 25 · Tin cậy 15 · Kỹ thuật 15 · AI trích 15."""
    diem, loi, viec = {}, [], []
    # Nội dung 30 = dữ liệu thật (đổi về 15) + không sáo 10 + độ dài 5
    tam = {}
    nhom_du_lieu(bai, o, tam, loi, viec)
    nhom_sao(bai, tam, viec, 10)
    so_tu = len(tu(bai))
    dai = 5 if so_tu >= 600 else 0
    if not dai:
        viec.append(f"bài web {so_tu} từ — cần ≥ 600 để trả lời đủ câu khách gõ")
    diem["noi_dung"] = (round(tam["du_lieu"][0] / 2) + tam["khong_sao"][0] + dai, 30)
    # SEO 25
    h = [(len(m.group(1)), m.group(2)) for m in RE_HEAD.finditer(bai)]
    h1 = [x for c, x in h if c == 1]
    h2 = [x for c, x in h if c == 2]
    m = re.search(r"(?im)^\s*(?:<!--\s*)?câu khách gõ\s*:\s*(.+?)\s*(?:-->)?\s*$", bai)
    kw = thap(m.group(1)) if m else ""
    d = 0
    if len(h1) == 1:
        d += 5
    else:
        viec.append(f"cần đúng 1 tiêu đề # (đang có {len(h1)})")
    if len(h2) >= 3:
        d += 5
    else:
        viec.append(f"cần ≥ 3 mục ## (đang có {len(h2)})")
    if not kw:
        viec.append('thiếu dòng "câu khách gõ: …" (lấy từ tu-khoa.csv / ô cau_khach_hay_hoi) — 15 điểm SEO không chấm được')
    else:
        dau = thap((doan(bai) or [""])[0])
        for ok, ten in ((h1 and kw in thap(h1[0]), "tiêu đề #"), (kw in dau, "đoạn mở"), (any(kw in thap(x) for x in h2), "một mục ##")):
            if ok:
                d += 5
            else:
                viec.append(f"câu khách gõ chưa có trong {ten}")
    diem["seo"] = (d, 25)
    # Tin cậy 15
    d = 0
    t = thap(bai)
    ten = [x for x in [o.get("thuong_hieu"), o.get("chu")] if x and not KP.RE_KHUON.search(x)]
    if re.search(r"(?im)^\s*(người viết|tác giả|viết bởi)\s*:", bai) or any(thap(x) in t for x in ten):
        d += 5
    else:
        viec.append("ghi người viết hoặc tên doanh nghiệp")
    if re.search(r"(?im)https?://|^\s*nguồn\s*:", bai):
        d += 5
    else:
        viec.append('thiếu nguồn cho số liệu/luật nhắc tới (link hoặc dòng "Nguồn:")')
    if RE_NGAY.search(bai):
        d += 5
    else:
        viec.append("thiếu ngày cập nhật (dd/mm/yyyy)")
    diem["tin_cay"] = (d, 15)
    # Kỹ thuật 15
    d = 0
    nhay = any(b - a > 1 for (a, _), (b, _) in zip(h, h[1:]))
    if not nhay:
        d += 5
    else:
        viec.append("tiêu đề nhảy cấp (vd ## sang ####)")
    anh = RE_ANH.findall(bai)
    if all(a.strip() for a in anh):
        d += 5
    else:
        viec.append("ảnh thiếu chữ mô tả (alt) trong ![…]")
    if all(len(tu(x)) <= 120 for x in doan(bai)):
        d += 5
    else:
        viec.append("có đoạn dài hơn 120 từ — tách đoạn")
    diem["ky_thuat"] = (d, 15)
    # AI trích 15
    d = 0
    dau = (doan(bai) or [""])[0]
    if 0 < len(tu(dau)) <= 60:
        d += 5
    else:
        viec.append("đoạn mở nên trả lời thẳng câu khách gõ trong ≤ 60 từ")
    if sum(1 for _, x in h if x.rstrip().endswith("?")) >= 3:
        d += 5
    else:
        viec.append("cần ≥ 3 mục tiêu đề là câu hỏi của khách (kết thúc bằng ?)")
    if re.search(r"(?m)^\s*([-*]|\d+\.)\s+\S|^\|.+\|", bai):
        d += 5
    else:
        viec.append("thêm một danh sách hoặc bảng (AI dễ trích)")
    diem["ai_trich"] = (d, 15)
    return diem, loi, viec


def loai_bai(p):
    b = os.path.basename(p).lower()
    if b.startswith("bai-fb-"):
        return "fb"
    if b.startswith("bai-web-"):
        return "web"
    return None


def cham_tep(p, o):
    bai = open(p, encoding="utf-8").read()
    loai = loai_bai(p)
    loi = []
    if not bai.strip():
        loi.append("tệp rỗng")
    if KP.RE_KHUON.search(bai):
        loi.append("còn chữ khuôn {{…}}")
    diem, l2, viec = (cham_fb if loai == "fb" else cham_web)(bai, o)
    loi += l2
    tong = sum(d for d, _ in diem.values())
    muc = "qua cổng" if tong >= NGUONG and not loi else ("sửa rồi chấm lại" if tong >= NGUONG_SUA and not loi else "viết lại")
    return {"tep": p, "loai": loai, "tong": tong, "nhom": {k: f"{d}/{m}" for k, (d, m) in diem.items()},
            "loi_chan": loi, "viec": viec, "muc": muc, "qua": muc == "qua cổng"}


def tim_bai(dich):
    if os.path.isfile(dich):
        return [dich] if loai_bai(dich) else []
    return sorted(p for p in glob.glob(os.path.join(dich, "**", "*.md"), recursive=True) if loai_bai(p))


def doc_vong(log, ten):
    if not os.path.isfile(log):
        return 0
    return sum(1 for d in open(log, encoding="utf-8") if d.split("\t")[1:2] == [ten])


def main(a):
    if not a or a[0].startswith("--"):
        print(__doc__)
        return 2
    dich = os.path.abspath(a[0])
    ho_so = os.path.abspath(a[a.index("--ho-so") + 1]) if "--ho-so" in a else os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")
    o = KP.doc_ho_so(ho_so) if os.path.isfile(ho_so) else {}
    bai = tim_bai(dich)
    if not bai:
        if "--khong-co-thi-bo-qua" in a:
            print(f"KHÔNG ÁP — {os.path.basename(dich)} không có bài bai-fb-*.md / bai-web-*.md để chấm điểm.")
            return 0
        print("KHÔNG CÓ BÀI — tên bài phải là bai-fb-*.md hoặc bai-web-*.md.")
        return 2
    kq = [cham_tep(p, o) for p in bai]
    het = False
    if "--ghi-vong" in a:
        thu_muc = dich if os.path.isdir(dich) else os.path.dirname(dich)
        log = os.path.join(os.path.dirname(thu_muc) if os.path.basename(thu_muc) == "ra" else thu_muc, LOG)
        sys.path.insert(0, os.path.join(GOC, "cong-cu"))
        import vung_an_toan as VAT  # vòng 13 · KW: --ghi-vong chỉ ghi cham-diem.tsv của một việc (hoặc trong vùng an toàn)
        ld = VAT.ly_do_cam_ghi(log, them=("dieu-phoi/giao-viec/*/" + LOG,), ten=LOG)
        if ld:
            print(VAT.bao_tu_choi("cham_diem_bai.py", "--ghi-vong", log, ld))
            return 2
        for r in kq:
            ten = os.path.relpath(r["tep"], thu_muc).replace("\\", "/")
            v = doc_vong(log, ten) + 1
            r["vong"] = v
            if v > SO_VONG:
                r["muc"] = f"đã hết {SO_VONG} vòng — không chấm thêm"
                het = True
                continue
            with open(log, "a", encoding="utf-8", newline="\n") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M')}\t{ten}\t{v}\t{r['tong']}\t{r['muc']}\n")
            if v == SO_VONG and not r["qua"]:
                het = True
    if "--json" in a:
        print(json.dumps(kq, ensure_ascii=False, indent=1))
    else:
        for r in kq:
            vong = f" · vòng {r['vong']}/{SO_VONG}" if "vong" in r else ""
            print(f"{os.path.basename(r['tep'])} ({r['loai']}) — {r['tong']}/100 · {r['muc']}{vong}")
            print("   " + " · ".join(f"{k} {v}" for k, v in r["nhom"].items()))
            for x in r["loi_chan"]:
                print("   ⛔ " + x)
            for x in r["viec"][:6]:
                print("   - " + x)
    chua = [r for r in kq if not r["qua"]]
    if het and chua:
        print(f"DỪNG — đã {SO_VONG} vòng mà {len(chua)} bài chưa qua cổng ({NGUONG}/100, 0 lỗi chặn). "
              "Không giao bài này; báo chủ doanh nghiệp là chưa xong, kèm các dòng việc cần sửa ở trên.")
        return 3
    print(f"KẾT LUẬN: {'ĐẠT' if not chua else 'CHƯA QUA CỔNG'} — {len(kq) - len(chua)}/{len(kq)} bài ≥ {NGUONG}/100 và 0 lỗi chặn.")
    return 0 if not chua else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

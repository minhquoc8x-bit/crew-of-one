#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tom_so_tuan.py — VÒNG ĐO SOCIAL (vòng 3 · G6): bảng số tuần CHỦ DÁN ⇒ 5 dòng tóm vào kế hoạch tuần sau.

⛔ Máy KHÔNG đọc tài khoản mạng xã hội, không mở mạng: chỉ đọc tệp CSV chủ dán số từ trang quản lý
(TikTok Studio, Meta Business Suite, Zalo OA…). Khuôn: `phong/noi-dung-social/xay-kenh/_MAU-SO-TUAN.csv`.

Tệp: `phong/noi-dung-social/xay-kenh/<YYYY-Www>/so-tuan.csv` — đầu tuần Www (chặng 1 · đo, cùng chỗ SO-LIEU.md) chủ dán số
  các bài của TUẦN TRƯỚC; 5 dòng tóm vào `xay-kenh/<YYYY-Www>/KE-HOACH.md` mục 1 (kế hoạch tuần này = "brief tuần sau" của
  các bài vừa đo). Mỗi bài một dòng, cột:
    kenh, ma_bai, ngay_dang, dang, quang_cao, luot_xem, tuong_tac, tin_nhan
  quang_cao: có/không (bài có quảng cáo KHÔNG tính vào số — luật căn cứ của kế hoạch tuần).
  Ô số để trống / "không có" ⇒ KHÔNG CÓ SỐ (không tính là 0, ⛔ ước). "1.234" / "1,234" ⇒ 1234 · "1,2K" ⇒ 1200 (ghi là số làm tròn của nền tảng).
  luot_xem = lượt xem/lượt tiếp cận nền tảng ghi · tuong_tac = thích + bình luận + chia sẻ (nền tảng gộp sẵn thì chép số gộp)
  · tin_nhan = tin nhắn/bình luận HỎI GIÁ hoặc HỎI MUA chủ đếm được từ bài đó.

Lệnh:
  py -B phong/noi-dung-social/xay-kenh/tom_so_tuan.py <so-tuan.csv>                 in 5 dòng tóm
  py -B … <so-tuan.csv> --ghi-vao <KE-HOACH.md cùng tuần>     ghi 5 dòng vào mục 1 của kế hoạch tuần này (chưa có tệp ⇒ chép
                                                              khuôn _MAU-KE-HOACH.md rồi ghi) · tự tìm so-tuan.csv tuần trước để so
  py -B … <so-tuan.csv> --kiem <KE-HOACH.md>                  kế hoạch có đủ 3 số (lượt xem · tương tác · tin nhắn) của bảng
                                                              này, và dấu băm khớp bảng hiện tại (chủ sửa bảng sau khi tóm ⇒ TRƯỢT)
  --tuan-truoc <csv>   so với bảng tuần trước (mặc định: xay-kenh/<tuần trước>/so-tuan.csv nếu có)
Mã thoát: 0 = xong / đủ · 1 = bảng sai (cột thiếu, ô không phải số) hoặc --kiem thiếu số · 2 = hỏng (không có tệp…).
Chỉ thư viện chuẩn.
"""
import argparse
import csv
import datetime
import hashlib
import io
import os
import re
import shutil
import statistics
import sys
import sys as _sys_utf8  # (vòng 8 · BH24 B2) mở Claude Code không qua MO.bat ⇒ cửa sổ cp1252 ⇒ in tiếng Việt chết
for _s in (_sys_utf8.stdout, _sys_utf8.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "cong-cu"))
import vung_an_toan as VAT  # noqa: E402  (vòng 13 · KW2/KW4/KW5: --ghi-vao chỉ ghi KE-HOACH.md trong vùng an toàn)
CHO_KE_HOACH = ("phong/noi-dung-social/xay-kenh/*/KE-HOACH.md",)
KHUON_KH = os.path.join(HERE, "_MAU-KE-HOACH.md")
COT = ["kenh", "ma_bai", "ngay_dang", "dang", "quang_cao", "luot_xem", "tuong_tac", "tin_nhan"]
SO = ["luot_xem", "tuong_tac", "tin_nhan"]
TEN_SO = {"luot_xem": "Lượt xem", "tuong_tac": "Tương tác", "tin_nhan": "Tin nhắn hỏi giá/hỏi mua"}
KHONG = {"", "không có", "khong co", "-", "—", "n/a", "na"}
RE_TUAN = re.compile(r"(\d{4})-W(\d{2})")
DAU_MUC1 = re.compile(r"(?m)^## 1\..*$")
MOC = "<!-- so-tuan:"


class BangSai(Exception):
    pass


def doc_so(s, dong, cot):
    """-> (int | None, làm_tròn: bool)"""
    v = (s or "").strip().lower().replace(" ", " ")
    if v in KHONG:
        return None, False
    m = re.fullmatch(r"(\d+(?:[.,]\d+)?)\s*([kn]|nghìn|ngàn|tr|triệu|m)", v)
    if m:
        nhan = 1000 if m.group(2) in ("k", "n", "nghìn", "ngàn") else 1_000_000
        return int(round(float(m.group(1).replace(",", ".")) * nhan)), True
    if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+|\d+", v):
        return int(re.sub(r"[.,]", "", v)), False
    raise BangSai(f"dòng {dong}, cột {cot}: '{s}' không phải số (để trống hoặc ghi 'không có' nếu nền tảng không cho số — ⛔ ước)")


def doc_bang(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        t = f.read()
    mau = t[:2000]
    try:
        kieu = csv.Sniffer().sniff(mau, delimiters=",;\t")
    except csv.Error:
        kieu = csv.excel
    r = csv.DictReader(io.StringIO(t), dialect=kieu)
    cot = [c.strip().lower() for c in (r.fieldnames or [])]
    thieu = [c for c in COT if c not in cot]
    if thieu:
        raise BangSai(f"thiếu cột: {', '.join(thieu)} (khuôn: xay-kenh/_MAU-SO-TUAN.csv)")
    bai, loi = [], []
    for i, d in enumerate(r, start=2):
        d = {(k or "").strip().lower(): (v or "").strip() for k, v in d.items()}
        if not any(d.get(c) for c in COT):
            continue
        if not d["ma_bai"]:
            loi.append(f"dòng {i}: thiếu ma_bai")
            continue
        qc = d["quang_cao"].lower()
        if qc not in ("có", "co", "không", "khong"):
            loi.append(f"dòng {i}: quang_cao '{d['quang_cao']}' — ghi 'có' hoặc 'không'")
            continue
        b = {"kenh": d["kenh"] or "?", "ma": d["ma_bai"], "dang": d["dang"] or "?", "qc": qc in ("có", "co"), "tron": False}
        for c in SO:
            try:
                b[c], tron = doc_so(d[c], i, c)
                b["tron"] |= tron
            except BangSai as e:
                loi.append(str(e))
        bai.append(b)
    if loi:
        raise BangSai(" · ".join(loi[:6]) + (f" · (+{len(loi) - 6} lỗi)" if len(loi) > 6 else ""))
    if not bai:
        raise BangSai("bảng không có dòng bài nào")
    return bai


def bam(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]


def so_vn(n):
    return f"{n:,}".replace(",", ".")


def tong(bai, c):
    co = [b[c] for b in bai if b[c] is not None]
    return (sum(co) if co else None), len(co)


def tuan_cua(p, ep=None):
    m = RE_TUAN.search(ep or os.path.abspath(p))
    return (int(m.group(1)), int(m.group(2))) if m else None


def doi_tuan(t, buoc):
    d = datetime.date.fromisocalendar(t[0], t[1], 1) + datetime.timedelta(weeks=buoc)
    y, w, _ = d.isocalendar()
    return y, w


def ten_tuan(t):
    return f"{t[0]}-W{t[1]:02d}" if t else "tuần ?"


def so_sanh(nay, truoc):
    if nay is None or truoc is None:
        return ""
    if truoc == 0:
        return f" · tuần trước {so_vn(truoc)}"
    return f" · tuần trước {so_vn(truoc)} ({(nay - truoc) / truoc * 100:+.0f}%)"


def tom(p, p_truoc=None, tuan=None):
    """-> (5 dòng, {luot_xem, tuong_tac, tin_nhan: int|None}, ghi_chú)"""
    bai = doc_bang(p)
    t = tuan_cua(p, tuan)
    dung = [b for b in bai if not b["qc"]]
    qc = len(bai) - len(dung)
    truoc = None
    if p_truoc and os.path.isfile(p_truoc):
        try:
            truoc = [b for b in doc_bang(p_truoc) if not b["qc"]]
        except BangSai:
            truoc = None
    so, L = {}, []
    kenh = sorted({b["kenh"] for b in bai})
    L.append(f"- Số đo đầu tuần {ten_tuan(t)} ({', '.join(kenh)}): {len(bai)} bài · {qc} bài có quảng cáo không tính số · "
             f"nguồn: so-tuan.csv chủ dán (căn cứ G)" + (" · có số làm tròn của nền tảng (K)" if any(b["tron"] for b in bai) else ""))
    for c in ("luot_xem", "tuong_tac"):
        v, n = tong(dung, c)
        so[c] = v
        vt = tong(truoc, c)[0] if truoc else None
        if v is None:
            L.append(f"- {TEN_SO[c]}: không có số (0/{len(dung)} bài có số)")
            continue
        them = ""
        if c == "luot_xem" and n:
            them = f" · trung vị {so_vn(int(statistics.median([b[c] for b in dung if b[c] is not None])))}/bài"
        if c == "tuong_tac" and so.get("luot_xem"):
            them = f" · {v / so['luot_xem'] * 100:.1f}% lượt xem".replace(".", ",")
        L.append(f"- {TEN_SO[c]}: {so_vn(v)} ({n}/{len(dung)} bài có số){them}{so_sanh(v, vt)}")
    v, n = tong(dung, "tin_nhan")
    so["tin_nhan"] = v
    if v is None:
        L.append(f"- {TEN_SO['tin_nhan']}: không có số (0/{len(dung)} bài có số) — thước cuối của vòng là khách tìm tới, tuần sau nhớ đếm")
    else:
        nhieu = max((b for b in dung if b["tin_nhan"] is not None), key=lambda b: b["tin_nhan"])
        vt = tong(truoc, "tin_nhan")[0] if truoc else None
        L.append(f"- {TEN_SO['tin_nhan']}: {so_vn(v)} ({n}/{len(dung)} bài có số) · nhiều nhất {nhieu['ma']} ({so_vn(nhieu['tin_nhan'])})"
                 f"{so_sanh(v, vt)}")
    co_xem = [b for b in dung if b["luot_xem"] is not None]
    if len(co_xem) < 3:
        L.append(f"- Tốt nhất / kém nhất: chưa đủ mẫu ({len(co_xem)} bài không quảng cáo có số lượt xem, cần ≥ 3)")
    else:
        tot = max(co_xem, key=lambda b: b["luot_xem"])
        kem = min(co_xem, key=lambda b: b["luot_xem"])
        L.append(f"- Tốt nhất: {tot['ma']} ({tot['dang']}) {so_vn(tot['luot_xem'])} xem · kém nhất: {kem['ma']} ({kem['dang']}) "
                 f"{so_vn(kem['luot_xem'])} xem — vì sao là giả thuyết, chưa đo")
    ghi = f"{MOC} {os.path.basename(p)} tuần {ten_tuan(t)} · sha256 {bam(p)} · máy tom_so_tuan.py · ⛔ sửa tay 5 dòng trên -->"
    return L, so, ghi


def tim_truoc(p, tuan):
    t = tuan_cua(p, tuan)
    if not t:
        return None
    goc = os.path.dirname(os.path.dirname(os.path.abspath(p)))
    q = os.path.join(goc, ten_tuan(doi_tuan(t, -1)), "so-tuan.csv")
    return q if os.path.isfile(q) else None


def ghi_vao(kh, L, ghi):
    if not os.path.isfile(kh):
        os.makedirs(os.path.dirname(os.path.abspath(kh)), exist_ok=True)
        shutil.copy(KHUON_KH, kh)
    t = open(kh, encoding="utf-8").read().replace("\r\n", "\n")
    m = DAU_MUC1.search(t)
    if not m:
        raise BangSai(f"{kh} không có mục '## 1.' (kế hoạch không theo khuôn _MAU-KE-HOACH.md)")
    sau = re.search(r"(?m)^## ", t[m.end():])
    cuoi = m.end() + (sau.start() if sau else len(t) - m.end())
    # giữ dòng chấm kế hoạch tuần trước do thợ đã điền (chặng 1 bước 4) — máy không tự chấm
    giu = [d for d in t[m.end():cuoi].splitlines()
           if d.startswith("- Kế hoạch tuần trước") and "<" not in d]
    t = t[:m.end()] + "\n" + "\n".join(L + giu) + "\n" + ghi + "\n\n" + t[cuoi:].lstrip("\n")
    with open(kh, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)


def kiem(kh, p, so):
    if not os.path.isfile(kh):
        return [f"không có {kh}"]
    t = open(kh, encoding="utf-8").read()
    m = DAU_MUC1.search(t)
    if not m:
        return ["kế hoạch không có mục '## 1.'"]
    sau = re.search(r"(?m)^## ", t[m.end():])
    muc1 = t[m.end(): m.end() + (sau.start() if sau else len(t))]
    loi = []
    for c in SO:
        v = so[c]
        if v is None:
            if f"{TEN_SO[c]}: không có số" not in muc1:
                loi.append(f"mục 1 thiếu dòng '{TEN_SO[c]}: không có số'")
        elif not re.search(rf"{re.escape(TEN_SO[c])}: {re.escape(so_vn(v))}\b", muc1):
            loi.append(f"mục 1 thiếu {TEN_SO[c]} = {so_vn(v)} (từ {os.path.basename(p)})")
    mm = re.search(r"sha256 ([0-9a-f]{12})", muc1) if MOC in muc1 else None
    if not mm:
        loi.append("mục 1 không có dấu nguồn so-tuan (5 dòng không do máy ghi — chạy --ghi-vao)")
    elif mm.group(1) != bam(p):
        loi.append(f"dấu băm mục 1 ({mm.group(1)}) ≠ bảng hiện tại ({bam(p)}) — chủ đã sửa bảng sau khi tóm, chạy lại --ghi-vao")
    return loi


def main():
    ap = argparse.ArgumentParser(description="Bảng số tuần chủ dán ⇒ 5 dòng tóm vào kế hoạch tuần sau (không đọc tài khoản MXH)")
    ap.add_argument("csv")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--ghi-vao")
    g.add_argument("--kiem")
    ap.add_argument("--tuan-truoc")
    ap.add_argument("--tuan", help="YYYY-Www khi tên thư mục không có tuần")
    a = ap.parse_args()
    if not os.path.isfile(a.csv):
        print(f"HỎNG: không có {a.csv} — chủ dán số vào khuôn xay-kenh/_MAU-SO-TUAN.csv, lưu thành xay-kenh/<YYYY-Www>/so-tuan.csv")
        return 2
    p_truoc = a.tuan_truoc or tim_truoc(a.csv, a.tuan)
    try:
        L, so, ghi = tom(a.csv, p_truoc, a.tuan)
    except BangSai as e:
        print(f"BẢNG SAI: {e}")
        return 1
    if a.kiem:
        loi = kiem(a.kiem, a.csv, so)
        if loi:
            print("TRƯỢT: " + " · ".join(loi))
            return 1
        # Python 3.10: không lồng f-string cùng loại ngoặc (cú pháp 3.12) — tách ra trước.
        tung_so = ", ".join("%s %s" % (TEN_SO[c], so_vn(so[c]) if so[c] is not None else "không có số") for c in SO)
        print(f"ĐẠT: mục 1 của {a.kiem} có đủ 3 số của {os.path.basename(a.csv)} ({tung_so}) · băm khớp")
        return 0
    print("\n".join(L))
    if p_truoc:
        print(f"(so với {os.path.relpath(p_truoc)})")
    if a.ghi_vao:
        ld = VAT.ly_do_cam_ghi(a.ghi_vao, them=CHO_KE_HOACH, ten="KE-HOACH.md")
        if ld:
            print(VAT.bao_tu_choi("tom_so_tuan.py", "--ghi-vao", a.ghi_vao, ld))
            return 2
        try:
            ghi_vao(a.ghi_vao, L, ghi)
        except BangSai as e:
            print(f"HỎNG: {e}")
            return 2
        print(f"ĐÃ GHI 5 dòng vào mục 1 của {a.ghi_vao}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""luat_san.py — đọc LUẬT SÀN từ tệp dữ liệu `phong/shop-san/du-lieu/luat-san.tsv` (mọi con số có nguồn + ngày tra).

Vì sao có tệp này: quy cách sàn đổi theo đợt (tên, ảnh, video, nhãn AI…) ⇒ ⛔ viết cứng con số trong mã. Mọi máy của phòng
hỏi số qua đây; dòng thiếu hay giá trị đọc không ra ⇒ máy DỪNG và nói dòng nào, ⛔ đoán.

Tệp tsv: 7 cột `san · muc · quy_dinh · gia_tri · nguon · ngay_tra · chac_chan` (`san`: shopee | tiktok-shop | chung;
`chac_chan`: co = đọc thẳng trang chính thức · khong = nguồn phụ). Dòng `ngay_tra` quá 90 ngày ⇒ máy in cảnh báo
"luật sàn có thể đã đổi" kèm trang để kiểm lại.

Lệnh (gốc khung):
  py -B phong/shop-san/cong-cu/luat_san.py kiem                 kiểm tệp tsv (cột, URL, ngày, trùng) + dòng đã cũ · mã 0/1
  py -B phong/shop-san/cong-cu/luat_san.py xem [--san shopee]    in bảng gọn để đọc
  py -B phong/shop-san/cong-cu/luat_san.py tra <san> <muc>       in một dòng
Mã thoát: 0 ĐẠT · 1 TRƯỢT · 2 gọi sai / thiếu tệp.
"""
import argparse
import csv
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_chung as C  # noqa: E402

TEP = os.path.join(C.DU_LIEU, "luat-san.tsv")
COT = ["san", "muc", "quy_dinh", "gia_tri", "nguon", "ngay_tra", "chac_chan"]
CU_SAU_NGAY = 90


class ThieuLuat(Exception):
    """Dòng luật cần mà không có / không đọc được số ⇒ máy dừng."""


_BANG = None


def nap(p=TEP):
    global _BANG
    if _BANG is not None and p == TEP:
        return _BANG
    if not os.path.isfile(p):
        raise ThieuLuat(f"thiếu tệp luật sàn {os.path.relpath(p, C.GOC)}")
    with open(p, encoding="utf-8", newline="") as f:
        hang = list(csv.reader(f, delimiter="\t"))
    if not hang or hang[0] != COT:
        raise ThieuLuat(f"tiêu đề {os.path.basename(p)} sai: {hang[0] if hang else 'rỗng'}")
    bang = {}
    for h in hang[1:]:
        if len(h) == 7:
            bang[(h[0], h[1])] = dict(zip(COT, [C.nfc(x) for x in h]))
    if p == TEP:
        _BANG = bang
    return bang


def dong(san, muc):
    b = nap()
    if (san, muc) not in b:
        raise ThieuLuat(f"luat-san.tsv không có dòng `{san} · {muc}`")
    return b[(san, muc)]


def gia_tri(san, muc):
    return dong(san, muc)["gia_tri"]


def nguon(san, muc):
    d = dong(san, muc)
    return f"{d['nguon']} (tra {d['ngay_tra']}{'' if d['chac_chan'] == 'co' else ', nguồn phụ'})"


def so(san, muc, kieu="so", thu_tu=0):
    """Rút một số từ gia_tri. kieu: so (số trơn) · mb (dung lượng MB) · px (cạnh, '600x600' ⇒ 600) · pt (%) · giay (khoảng
    '10-60s' ⇒ (10, 60))."""
    v = gia_tri(san, muc)
    if kieu == "mb":
        ds = re.findall(r"(\d+(?:[.,]\d+)?)\s*MB", v, re.I)
        if len(ds) > thu_tu:
            return float(ds[thu_tu].replace(",", "."))
    elif kieu == "px":
        ds = re.findall(r"(\d{3,4})\s*[x×]\s*(\d{3,4})", v)
        if len(ds) > thu_tu:
            return int(ds[thu_tu][0]), int(ds[thu_tu][1])
    elif kieu == "pt":
        ds = re.findall(r"(\d+(?:[.,]\d+)?)\s*%", v)
        if len(ds) > thu_tu:
            return float(ds[thu_tu].replace(",", "."))
    elif kieu == "giay":
        m = re.search(r"(\d+)\s*[-–]\s*(\d+)\s*s", v)
        if m:
            return int(m.group(1)), int(m.group(2))
    else:
        ds = re.findall(r"(?<![\d.])(\d+)(?![\d.]*\s*(?:MB|%|x|×))", v)
        if len(ds) > thu_tu:
            return int(ds[thu_tu])
    raise ThieuLuat(f"không đọc được số ({kieu}) ở dòng `{san} · {muc}` = `{v}` — sửa tệp luật, ⛔ đoán")


def danh_sach(san, muc, ngan=r"\|"):
    v = gia_tri(san, muc)
    return [x.strip() for x in re.split(ngan, v) if x.strip() and x.strip() != "-"]


def cu(ngay_tra, hom_nay=None):
    try:
        d = date.fromisoformat(ngay_tra)
    except ValueError:
        return True
    return ((hom_nay or C.bay_gio().date()) - d).days > CU_SAU_NGAY


def canh_bao_cu(cac_dong):
    """['san · muc tra <ngày> — kiểm lại <nguồn>'] cho các dòng đã dùng mà quá 90 ngày."""
    ra = []
    for san, muc in cac_dong:
        try:
            d = dong(san, muc)
        except ThieuLuat:
            continue
        if cu(d["ngay_tra"]):
            ra.append(f"luật sàn có thể đã đổi: `{san} · {muc}` tra ngày {d['ngay_tra']} (quá {CU_SAU_NGAY} ngày) — "
                      f"mở lại {d['nguon']} kiểm, rồi sửa luat-san.tsv")
    return ra


def kiem(p=TEP):
    loi, cb = [], []
    try:
        with open(p, encoding="utf-8", newline="") as f:
            hang = list(csv.reader(f, delimiter="\t"))
    except OSError as e:
        return [f"không mở được {p}: {e}"], []
    if not hang or hang[0] != COT:
        return [f"tiêu đề sai: {hang[0] if hang else 'rỗng'}"], []
    cap = set()
    for i, h in enumerate(hang[1:], start=2):
        if len(h) != 7:
            loi.append(f"dòng {i}: {len(h)} cột (phải 7)")
            continue
        san, muc, qd, gt, ng, ngay, cc = h
        if san not in ("shopee", "tiktok-shop", "chung"):
            loi.append(f"dòng {i}: san lạ `{san}`")
        if not re.fullmatch(r"https?://\S+", ng):
            loi.append(f"dòng {i}: nguon không phải URL")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", ngay):
            loi.append(f"dòng {i}: ngay_tra sai dạng")
        elif cu(ngay):
            cb.append(f"dòng {i} `{san} · {muc}` tra {ngay} — quá {CU_SAU_NGAY} ngày, kiểm lại {ng}")
        if cc not in ("co", "khong"):
            loi.append(f"dòng {i}: chac_chan=`{cc}`")
        if not qd.strip():
            loi.append(f"dòng {i}: quy_dinh rỗng")
        if (san, muc) in cap:
            loi.append(f"dòng {i}: trùng `{san} · {muc}`")
        cap.add((san, muc))
        if muc.startswith("bieu_phi") and re.search(r"\d+([.,]\d+)?\s*%", qd + gt):
            loi.append(f"dòng {i}: dòng biểu phí có tỷ lệ % — phí ⛔ ghi trong tệp luật (người mua tự chép kèm ngày kiểm)")
    return loi, cb


def main():
    ap = argparse.ArgumentParser(description="Luật sàn từ du-lieu/luat-san.tsv")
    sp = ap.add_subparsers(dest="lenh", required=True)
    sp.add_parser("kiem")
    x = sp.add_parser("xem")
    x.add_argument("--san", choices=["shopee", "tiktok-shop", "chung"])
    t = sp.add_parser("tra")
    t.add_argument("san")
    t.add_argument("muc")
    a = ap.parse_args()
    if a.lenh == "kiem":
        loi, cb = kiem()
        for x in loi:
            print("  ✗", x)
        for x in cb:
            print("  ⚠", x)
        n = len(nap())
        print(("TRƯỢT" if loi else "ĐẠT") + f" — luat-san.tsv {n} dòng · {len(loi)} lỗi · {len(cb)} dòng đã cũ")
        return C.MA_TRUOT if loi else C.MA_DAT
    try:
        if a.lenh == "tra":
            d = dong(a.san, a.muc)
            print(f"{d['san']} · {d['muc']}\n  {d['quy_dinh']}\n  giá trị: {d['gia_tri']}\n  nguồn: {nguon(a.san, a.muc)}")
            return C.MA_DAT
        for (san, muc), d in sorted(nap().items()):
            if a.san and san != a.san:
                continue
            print(f"{san:12} {muc:28} {d['gia_tri'][:40]:40} {d['ngay_tra']} {d['chac_chan']}")
        return C.MA_DAT
    except ThieuLuat as e:
        print("HỎNG:", e)
        return C.MA_HONG


if __name__ == "__main__":
    sys.exit(main())

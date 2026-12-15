#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_bat.py — phép thử mọi tệp .bat của khung (vòng 12 · BH26 G10).

    py -B cong-cu/cai-dat/thu_bat.py          (macOS/Linux: python3 -B …)

Vì sao: người mua đọc thông báo trong cửa sổ đen; `cai_fablecut.bat` ("DUNG: khong thay lenh node", mã 9) và `MO.bat`
("[LOI] Chua cai Claude Code") in tiếng Việt không dấu. Đổi sang có dấu thì tệp phải đúng ba điều cmd.exe cần:
  · UTF-8, KHÔNG có BOM (BOM dính vào `@echo off` dòng 1 ⇒ cmd báo lệnh lạ);
  · xuống dòng CRLF hết (cmd đọc .bat LF nhảy nhầm nhãn `goto`);
  · `chcp 65001` đứng TRƯỚC dòng đầu tiên có chữ ngoài ASCII (chưa đổi bảng mã ⇒ chữ có dấu thành rác).
Thêm: dòng `echo`/`set /p` của hai tệp G10 không còn chữ tiếng Việt viết không dấu. Tệp không có trong gói (Bản Miễn phí
không có phòng Video) ⇒ bỏ qua. Mã thoát: 0 mọi ca đúng · 1 có ca sai. Chỉ thư viện chuẩn.
"""
import os
import re
import sys

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G10 = ("MO.bat", "phong/video/cong-cu/cai_fablecut.bat")
# chữ tiếng Việt mà viết không dấu thì khác bản có dấu (bỏ `xong`, `co` — `Gõ CO` là chữ người mua gõ)
KHONG_DAU = re.compile(r"(?i)(?<![\w%!-])(khong|chua|cai|roi|lenh|thay|duoc|lai|tai|giai|nen|buoc|kiem|cua|nay|vao|dung|"
                       r"hop|phai|chay|ban|tro|len|can|deu|loi|bam|huong|dan|chan|thieu|moi|tu|nang|cap|giup|nguoi|"
                       r"lam|mot|lan|cach|tren|may|thi|doi|doc|dong|mang|cham|viec|phan|van|con|luc|nao|thoat)(?![\w%!])")


def tep_bat(goc):
    ra = []
    for d, ds, fs in os.walk(goc):
        ds[:] = [x for x in ds if x not in ("node_modules", ".git", "_tam", "fablecut")]
        ra += [os.path.relpath(os.path.join(d, f), goc).replace(os.sep, "/") for f in fs if f.lower().endswith(".bat")]
    return sorted(ra)


def kiem_tep(b):
    """bytes của một .bat -> list lỗi (rỗng = đạt)."""
    loi = []
    if b.startswith(b"\xef\xbb\xbf"):
        loi.append("có BOM UTF-8 (cmd đọc `@echo off` thành lệnh lạ)")
    try:
        s = b.decode("utf-8")
    except UnicodeDecodeError as e:
        return loi + [f"không phải UTF-8 ({e})"]
    if re.search(r"(?<!\r)\n", s):
        loi.append("có dòng xuống LF (cần CRLF)")
    dong = s.replace("\r\n", "\n").split("\n")
    dau = next((i for i, d in enumerate(dong) if any(ord(c) > 127 for c in d)), None)
    chcp = next((i for i, d in enumerate(dong) if re.match(r"(?i)\s*chcp\s+65001\b", d)), None)
    if dau is not None and (chcp is None or chcp > dau):
        loi.append(f"dòng {dau + 1} có chữ ngoài ASCII mà `chcp 65001` chưa chạy trước đó")
    return loi


def con_khong_dau(s):
    """Dòng echo / set /p còn chữ tiếng Việt không dấu -> list (số dòng, chữ)."""
    ra = []
    for i, d in enumerate(s.replace("\r\n", "\n").split("\n"), 1):
        m = re.match(r"(?i)\s*(?:@?echo(?![.:])\s|set\s+/p\s+\w+=)(.*)$", d)
        if not m:
            continue
        van = re.sub(r"https?://\S+|%[^%\s]+%|![^!\s]+!|\"[^\"]*\"|\S*[\\/]\S*", " ", m.group(1))
        ra += [(i, w) for w in KHONG_DAU.findall(van)]
    return ra


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    kq = []
    # máy tự thử máy (bytes giả)
    tot = "@echo off\r\nchcp 65001 >nul\r\necho Không thấy lệnh\r\n".encode("utf-8")
    kq.append(("máy: tệp đúng (UTF-8, CRLF, chcp trước chữ có dấu) ⇒ không lỗi", kiem_tep(tot) == [], ""))
    kq.append(("máy: có BOM ⇒ bắt", any("BOM" in x for x in kiem_tep(b"\xef\xbb\xbf" + tot)), ""))
    kq.append(("máy: LF ⇒ bắt", any("LF" in x for x in kiem_tep(tot.replace(b"\r\n", b"\n"))), ""))
    sau = "@echo off\r\necho Không thấy\r\nchcp 65001 >nul\r\n".encode("utf-8")
    kq.append(("máy: chữ có dấu trước chcp ⇒ bắt", any("chcp" in x for x in kiem_tep(sau)), ""))
    kq.append(("máy: cp1258 (không phải UTF-8) ⇒ bắt", any("UTF-8" in x for x in kiem_tep(b"@echo off\r\necho Kh\xf4ng\r\n")), ""))
    kq.append(("máy: `echo DUNG: khong thay lenh` ⇒ bắt chữ không dấu", len(con_khong_dau('echo DUNG: khong thay lenh "node".')) >= 3, ""))
    kq.append(("máy: lệnh/đường dẫn/biến/`Gõ CO` không tính", con_khong_dau(
        'echo   CHẠY:  cong-cu\\mo_fablecut.bat\r\nset /p OKFF=Vẫn cài tiếp? Gõ CO rồi Enter: \r\necho %APP% "node"') == [], ""))
    # tệp thật
    ds = tep_bat(GOC)
    kq.append((f"khung có .bat để kiểm ({len(ds)} tệp)", len(ds) > 0, ""))
    for r in ds:
        b = open(os.path.join(GOC, r), "rb").read()
        loi = kiem_tep(b)
        kq.append((f"{r}: UTF-8 không BOM · CRLF · chcp trước chữ có dấu", not loi, "; ".join(loi)))
    for r in G10:
        p = os.path.join(GOC, r)
        if not os.path.isfile(p):
            continue
        sot = con_khong_dau(open(p, "rb").read().decode("utf-8", "replace"))
        kq.append((f"{r}: thông báo echo có dấu (G10)", not sot,
                   " · ".join(f"dòng {i}: {w}" for i, w in sot[:8])))
    dat = 0
    for ten, ok, ghi in kq:
        dat += ok
        print(f"{'ĐẠT ' if ok else 'TRƯỢT'} · {ten}" + ("" if ok else f" · {ghi}"))
    print(f"\n{dat} đạt · {len(kq) - dat} trượt")
    return 0 if dat == len(kq) else 1


if __name__ == "__main__":
    sys.exit(main())

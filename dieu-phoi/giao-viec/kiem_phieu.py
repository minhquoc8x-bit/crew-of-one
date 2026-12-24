#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kiem_phieu.py — máy nghiệm thu theo phiếu (khung 1.2b, BH4 23/11/2026).

Đọc mục `## KIỂM` của một phiếu giao việc, kiểm từng điều kiện trên THƯ MỤC ĐẦU RA, in bảng + kết luận.
Không đọc lời khai của thợ: bỏ qua mọi file tên BAO-CAO*, TIEN-DO*, NOP-BAI* (kể cả nếu nằm trong đầu ra).
Chỉ thư viện chuẩn. Không ghi file nào (trừ `--luu`, chỉ vào `_tam/`). Mã thoát: 0 = ĐẠT · 1 = KHÔNG ĐẠT · 2 = phiếu hỏng / không kiểm được.

Chạy (từ bất kỳ đâu trong khung):
    Windows:      py -B dieu-phoi/giao-viec/kiem_phieu.py <phiếu.md> <thư mục đầu ra>
    macOS/Linux:  python3 -B dieu-phoi/giao-viec/kiem_phieu.py <phiếu.md> <thư mục đầu ra>
    thêm --json   để in kết quả dạng JSON (cho máy khác đọc)
    thêm --luu _tam/<tên>.txt   (vòng 12 · BH26 G6) in như thường VÀ chép bản in vào tệp đó (chỉ trong `_tam/` của gốc khung).
                  Dùng thay `> _tam/…`: lệnh có `>` không khớp quyền cho sẵn ⇒ Claude Code hỏi chủ mỗi lần.

Cú pháp mục KIỂM — mỗi dòng một điều kiện, đường dẫn tính từ thư mục đầu ra:
    - co_file: <tệp>                      tệp phải tồn tại và không rỗng
    - khong_co_file: <tệp>                tệp KHÔNG được tồn tại
    - so_dong: <tệp> = 3                  số dòng có chữ (bỏ dòng trắng); dùng = >= <=
    - co_chu: <tệp> ~ <chuỗi>             tệp phải chứa chuỗi (không phân biệt hoa/thường)
    - khong_co_chu: <tệp> ~ <chuỗi>       tệp KHÔNG được chứa chuỗi
    - co_toi_thieu: <tệp> = 200           cỡ tệp ≥ N byte
    - moi_hon_phieu: <tệp>                tệp sửa SAU lúc phiếu được ghi (chặn đầu ra cũ nằm sẵn)
    - lenh: <lệnh>                        chạy lệnh ở gốc khung; mã thoát 0 = đạt (chỉ dùng máy kiểm có sẵn)
                                          (vòng 8) CHỈ dạng `py -B <máy .py có sẵn trong khung> <tham số>`, không qua
                                          shell, không nối lệnh; máy trong thư mục phiếu / _tam => HỎNG
                                          (BH10) chữ {ra} trong lệnh = thư mục đầu ra của phiếu
                                          (BH11) lệnh mở đầu `py` / `py -3` / `python` / `python3` => máy chạy bằng
                                          CHÍNH Python đang chạy kiem_phieu.py (máy không có lệnh `py` vẫn kiểm được)
    - mat: <việc cần mắt người/Điều phối nhìn>   máy KHÔNG chấm — in ra "CẦN MẮT", không tính đạt/trượt
  (BH5) - so_chu: <tệp> <= 200             số chữ (cụm không trắng); dùng = >= <=
        - ty_le_co_link: <mẫu> <= 60       % số file khớp mẫu có >= 1 link http(s) (một điều kiện cho cả nhóm)
                                           thêm `khi_toi_thieu K`: ít hơn K file => KHÔNG ÁP (luật theo tuần, phiếu 1 bài không đo được)
        <tệp> được là MẪU (`*.md`, `**/bai-fb-*.md`): mọi file khớp phải đạt. Không file nào khớp => TRƯỢT
        (điều kiện của phiếu) hoặc KHÔNG ÁP (điều kiện chung của phòng — không tính đạt/trượt).
        Đuôi ` @nguon: <file:dòng>` = dòng luật gốc của điều kiện, máy chỉ in ra.

KIỂM CHUNG CỦA PHÒNG (BH5): phiếu ghi phòng — `· Phòng: <phòng>` trên dòng tiêu đề, hoặc một dòng `Phòng: <phòng>` —
thì máy tự cộng mục `## KIỂM CHUNG` của `phong/<phòng>/KIEM-CHUNG.md`. Không ghi phòng => chỉ mục KIỂM của phiếu.
Ghi phòng mà không có thư mục `phong/<phòng>/` => HỎNG (gõ sai tên phòng không được lặng lẽ bỏ qua kiểm chung).

HỒ SƠ DOANH NGHIỆP (BH9 · 1.4a: MỘT tệp cấp dự án `HO-SO-DOANH-NGHIEP.md` ở gốc khung, mọi phòng dùng chung).
    Phòng DÙNG hồ sơ khi `phong/<phòng>/KIEM-CHUNG.md` có dòng `- ho_so: <ô> · <ô> …` (= các ô phiếu phải chép cho thợ).
    Ô thuộc mục `## … Riêng phòng `<phòng>`` chỉ bị đòi khi giao việc cho đúng phòng đó (phòng khác bỏ qua).
    Ô `phong_tat` (Khởi Tạo ghi sau khi người mua gật) có tên phòng của phiếu => dòng "phòng tắt" TRƯỢT, cả --truoc-giao.
  (BH7 · 1.3b, nay áp cho phòng có dòng `ho_so:`) máy
    - thêm một dòng "hồ sơ": TRƯỢT nếu còn ô chứa `{{...}}` chưa điền (kể cả `{{THUONG_HIEU}}` — BH7b), hoặc còn là
      HỒ SƠ MẪU (`la_ho_so_mau: có`). HỒ SƠ CHẠY THỬ (`chay_thu: có …`, doanh nghiệp hư cấu dựng để đo) => ĐẠT nhưng
      máy in dấu "HỒ SƠ CHẠY THỬ" ở dòng hồ sơ, dòng đầu và dòng KẾT LUẬN MÁY. Có cả hai ô => mẫu thắng (TRƯỢT);
    - thêm một dòng "phiếu chép hồ sơ" (BH7b): phiếu phải chép nguyên dòng `- khoá: giá trị` của các ô ghi ở dòng
      `ho_so:` của phòng (+ `chay_thu` nếu có) — thợ khỏi đoán; thiếu => TRƯỢT, nêu ô;
    - thay `{ho_so.<khoá>}` trong KIỂM CHUNG bằng giá trị ô (danh sách ` · ` => mỗi mục một điều kiện;
      ô chưa điền / `không` / `chưa có` => KHÔNG ÁP);
    - `khong_co_khuon: <tệp>` = tệp không còn chữ `{{X}}` nào (BH7b: bỏ ngoại lệ `{{THUONG_HIEU}}` — bài đăng mang chữ
      khuôn không bao giờ đăng được; BH7 vòng 1 và 7 thợ từ chối ghi nó vào bài nên trượt. Chạy thử => hồ sơ chạy thử có tên).
    KIỂM CHUNG dùng `{ho_so.…}` mà phòng không khai dòng `ho_so:` / không có hồ sơ => HỎNG.
    (BH8) dòng KIỂM CHUNG có đuôi ` @khi: <ô> = <giá trị>` (đặt TRƯỚC `@nguon:`) chỉ áp khi ô hồ sơ bắt đầu bằng giá trị
    đó; khác => KHÔNG ÁP. Dùng cho chữ ám chỉ khách khi `da_co_khach_tra_tien: chưa` (BH7b vòng 11 "menu của một quán").

ĐƯỜNG DẪN (BH7b): <tệp> tính từ thư mục đầu ra `<MÃ>/ra/`. Phiếu lỡ ghi `ra/x.md` mà đầu ra là `.../ra` => máy bỏ `ra/`
đầu; đầu ra đưa nhầm thư mục việc `<MÃ>/` (có PHIEU.md + ra/) => máy dùng `<MÃ>/ra/`. Cả hai đều in ra ở dòng đầu.
(BH7 vòng 7: lệch quy ước này làm Điều phối sửa phiếu SAU khi bài đã viết => moi_hon_phieu TRƯỢT.)

SÀN KIỂM (BH8): mục KIỂM của chính phiếu phải có ≥ co_file + một điều kiện đếm (so_dong/so_chu/co_toi_thieu/
ty_le_co_link) + moi_hon_phieu + một điều kiện nội dung (co_chu/khong_co_chu/khong_co_khuon/lenh). Thiếu => dòng "sàn"
TRƯỢT (cả ở --truoc-giao). Điều kiện của phòng không tính vào sàn.

QUY ƯỚC TÊN ĐẦU RA (BH14): dòng `> Quy ước tên: <loại> = `mẫu` [/ `mẫu`] · <loại> = `mẫu` …` ở đầu KIEM-CHUNG.md của phòng.
    Phiếu ghi phòng có dòng đó (có ≥ 1 mẫu) ⇒ máy thêm dòng "quy ước tên": KHÔNG tệp nào trong đầu ra khớp mẫu nào của phòng
    (mọi điều kiện của từng loại đầu ra đều sẽ KHÔNG ÁP) ⇒ TRƯỢT "đầu ra lệch quy ước tên của phòng: cần `<mẫu>`".
    (BH13b v4/v7: bài tên `bai-fb.md`/`bai-1.md` ≠ `bai-fb-*.md` ⇒ 5 điều kiện phòng KHÔNG ÁP âm thầm, máy vẫn ĐẠT ⇒ giao lại.)
    --truoc-giao: không `co_file` nào của phiếu khớp mẫu của phòng ⇒ TRƯỢT trước khi giao.
    Việc thật sự ra loại tệp phòng chưa có quy ước ⇒ phiếu khai `- ngoai_quy_uoc: <lý do>` trong mục KIỂM — máy in KHÔNG ÁP kèm
    lý do (không im lặng), Điều phối tự chịu phần điều kiện phòng không chấm.

NỘI DUNG THEO HỒ SƠ (BH15): dòng KIỂM CHUNG có đuôi ` @bo_neu: <khoá>` (đặt TRƯỚC `@khi:`/`@nguon:`) bị bỏ khi phiếu khai
    `- <khoá>: <lý do>` trong mục KIỂM — máy in KHÔNG ÁP kèm lý do. Phòng Web: `--co "{ho_so.san_pham_dich_vu}"` / `{ho_so.khong_lam}`
    (trang phải nói đủ việc nhận + việc không nhận) bỏ được bằng `- chi_mot_phan: <vì sao>` (vd trang một sản phẩm).

KIỂM PHIẾU TRƯỚC KHI GIAO (BH7b):  py -B dieu-phoi/giao-viec/kiem_phieu.py <phiếu.md> --truoc-giao
    Không cần đầu ra. Kiểm: mục KIỂM đọc được, loại điều kiện đúng tên, phòng có thật, hồ sơ (chưa điền / mẫu / chạy thử),
    phiếu đã chép ô hồ sơ. Mã 0 = giao được · 1 = sửa phiếu/hồ sơ trước · 2 = phiếu hỏng.
"""
import fnmatch
import glob as _glob
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import unicodedata

LOI_KHAI = re.compile(r"(?i)^(BAO-CAO|TIEN-DO|NOP-BAI)")
# (vòng 7, X8) Trong `giao-viec/<MÃ>/ra/` chỉ tên TRẦN là lời khai — `bao-cao-doanh-thu.md` chủ đặt là bài thật.
# Cùng luật với .claude/hooks/chan_loi_khai.py (TRONG_RA, TEN_TRAN).
_TRONG_RA = re.compile(r"(?i)(?:^|/)giao-viec/[^/]+/ra/")
_TEN_TRAN = re.compile(r"(?i)^(?:bao[-_ ]?cao|tien[-_ ]?do|nop[-_ ]?bai)(?:\.[a-z0-9]+)?$")


def _khong_dau(s):
    s = unicodedata.normalize("NFD", s or "").replace("đ", "d").replace("Đ", "D")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def la_loi_khai_tep(p):
    """Tệp p (đường dẫn) là lời khai của thợ? Xét cả tên nguyên văn lẫn realpath (liên kết mềm)."""
    for x in {p, os.path.realpath(p)}:
        x = _khong_dau(x).replace(os.sep, "/").replace("\\", "/")
        ten = x.rsplit("/", 1)[-1]
        if not LOI_KHAI.match(ten):
            continue
        if _TRONG_RA.search(x) and ".." not in x.split("/") and not _TEN_TRAN.match(ten):
            continue
        return True
    return False
RE_DONG = re.compile(r"^\s*[-*]\s*([a-z_]+)\s*:\s*(.+?)\s*$")
RE_NGUON = re.compile(r"\s+@nguon:\s*(.*)$")
RE_PHONG = re.compile(r"(?im)(?:^|·)\s*[-*]?\s*\**Phòng\**\s*:\s*\**`?([a-z0-9][a-z0-9-]*)`?")
RE_LINK = re.compile(r"https?://\S+", re.I)
MAU_KY_TU = re.compile(r"[*?\[]")
# --- hồ sơ doanh nghiệp (BH7) ---
HO_SO = "HO-SO-DOANH-NGHIEP.md"        # BH9: ở GỐC khung (trước BH9: phong/noi-dung-social/)
RE_PHAN = re.compile(r"^##\s.*?Riêng phòng\s+`?([a-z0-9][a-z0-9-]*)`?", re.I)
KHUNG_CHUNG = set()   # BH7b: hết ngoại lệ. Trước là {"THUONG_HIEU"} (bài được mang nguyên chữ khuôn khi khung chưa cấu hình)
O_CHEP_PHIEU = []   # BH9: main() đặt theo dòng `ho_so:` trong KIEM-CHUNG.md của phòng (+ chay_thu) — ô thợ cần, Điều phối chép nguyên dòng
PHONG_PHIEU = None   # main() đặt: phòng của phiếu (lọc ô "Riêng phòng")
LOAI_BIET = {"co_file", "khong_co_file", "so_dong", "co_chu", "khong_co_chu", "co_toi_thieu", "moi_hon_phieu", "lenh", "mat",
             "so_chu", "ty_le_co_link", "khong_co_khuon", "ngoai_quy_uoc", "chi_mot_phan"}
# --- SÀN KIỂM (BH8 · 1.3, việc mở BH5 3.1): mục KIỂM của CHÍNH PHIẾU phải có đủ 4 nhóm, thiếu nhóm nào => TRƯỢT.
# Điều kiện chung của phòng (KIEM-CHUNG) không tính vào sàn: sàn là để Điều phối nghĩ về ĐẦU RA CỦA VIỆC NÀY trước khi giao.
# (BH5: số điều kiện máy trong phiếu Điều phối viết dao động 5 → 4 → 3 — vòng sonnet dồn hết sang mục mắt.)
SAN_KIEM = [
    ("có file", {"co_file"}),
    ("đếm", {"so_dong", "so_chu", "co_toi_thieu", "ty_le_co_link"}),
    ("mới hơn brief", {"moi_hon_phieu"}),
    ("nội dung", {"co_chu", "khong_co_chu", "khong_co_khuon", "lenh"}),
]


def thieu_san(dk_phieu):
    """dk_phieu: [(loai, gia_tri, nguon)] của mục KIỂM phiếu -> danh sách tên nhóm sàn còn thiếu."""
    co = {loai for loai, *_ in dk_phieu}
    return [ten for ten, nhom in SAN_KIEM if not (co & nhom)]


def dong_san(dk_phieu):
    t = thieu_san(dk_phieu)
    if t:
        return "TRƯỢT", (f"mục KIỂM của brief thiếu sàn: {', '.join(t)} — sàn = co_file + một điều kiện đếm (so_dong/so_chu/"
                         "co_toi_thieu) + moi_hon_phieu + một điều kiện nội dung (co_chu/khong_co_chu/lenh). "
                         "AI Agent điều phối sửa brief TRƯỚC khi giao (`MAU-PHIEU.md` mục KIỂM)")
    return "ĐẠT", "brief đủ sàn KIỂM (có file · đếm · mới hơn brief · nội dung)"
RE_O = re.compile(r"^-\s*([a-z0-9_]+)\s*:\s*(.*?)\s*$")
RE_KHUON = re.compile(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}")
RE_THAM = re.compile(r"\{ho_so\.([a-z0-9_]+)\}")
RE_KHI = re.compile(r"\s+@khi:\s*([a-z0-9_]+)\s*=\s*(.+?)\s*$")
DK_PHIEU = []   # main() đặt: điều kiện mục KIỂM của phiếu
RE_BO_NEU = re.compile(r"\s+@bo_neu:\s*([a-z0-9_]+)")   # BH15: điều kiện phòng bỏ được khi phiếu khai `- <khoá>: <lý do>`
TRONG = {"", "không", "chưa có", "chưa", "-", "—"}
KHUON_CHO_PHEP = set(KHUNG_CHUNG)      # main() đặt lại theo hồ sơ của phòng
PHIEU_TEXT = ""                        # main() đặt — dòng "phiếu chép hồ sơ" đọc


def doc_ho_so(p):
    """Ô hồ sơ: dòng `- khoá: giá trị` ở đầu dòng (dòng `↳`, `>` là hướng dẫn, bỏ qua). -> dict khoá -> giá trị"""
    o = {}
    for ln in doc_tep(p).splitlines():
        m = RE_O.match(ln)
        if m and m.group(1) not in o:
            o[m.group(1)] = m.group(2).strip().strip("`")
    return o


def phan_ho_so(p):
    """Ô -> phòng riêng (mục `## … Riêng phòng `x``) hoặc None (ô chung). Ô trùng tên: lấy chỗ đầu (như doc_ho_so)."""
    phan, hien = {}, None
    for ln in doc_tep(p).splitlines():
        if ln.startswith("## "):
            m = RE_PHAN.match(ln)
            hien = m.group(1).lower() if m else None
            continue
        m = RE_O.match(ln)
        if m and m.group(1) not in phan:
            phan[m.group(1)] = hien
    return phan


def o_cua_phong(o, phan, phong):
    """Bỏ ô riêng của phòng KHÁC — phòng tắt/không liên quan không chặn việc của phòng này."""
    return {k: v for k, v in o.items() if (phan or {}).get(k) in (None, phong)}


def ds_o(v):
    """Ô danh sách ` · ` -> list (ô trống/không/chưa điền -> [])."""
    v = (v or "").strip()
    if not v or RE_KHUON.search(v) or v.lower() in TRONG:
        return []
    return [x.strip() for x in v.split(" · ") if x.strip()]


def o_chua_dien(o):
    """[(khoá, [tên placeholder])] — ô còn `{{X}}`, bỏ qua ô `x` có giá trị đúng `{{X}}` với X thuộc KHUNG_CHUNG."""
    ra = []
    for k, v in o.items():
        ten = [t for t in RE_KHUON.findall(v) if not (t in KHUNG_CHUNG and t.lower() == k)]
        if ten:
            ra.append((k, ten))
    if (o.get("la_ho_so_mau") or "").strip().lower().startswith("có"):   # BH7 vòng 5: mẫu hư cấu chép đè chưa sửa
        ra.append(("la_ho_so_mau", ["HO_SO_MAU"]))
    return ra


def la_co(v):
    return (v or "").strip().lower().startswith("có")


def chay_thu(o):
    """Hồ sơ chạy thử (doanh nghiệp hư cấu dựng để đo): ô chay_thu: có … — và KHÔNG còn là hồ sơ mẫu."""
    return bool(o) and la_co(o.get("chay_thu")) and not la_co(o.get("la_ho_so_mau"))


def phieu_thieu_o(phieu_text, o):
    """Ô O_CHEP_PHIEU có trong hồ sơ mà phiếu chưa chép nguyên dòng `khoá: giá trị` -> list khoá."""
    gon = lambda x: re.sub(r"\s+", " ", x.replace("`", "")).strip().lower()
    pt = gon(phieu_text)
    return [k for k in O_CHEP_PHIEU if k in o and gon(f"{k}: {o[k]}") not in pt]


def o_dien_sau_viec(thieu, phieu_text, p_ho_so, dau_ra):
    """(Vòng 12 G3) Ô thiếu trên phiếu cũ mà hồ sơ mới điền SAU khi việc đã làm xong -> list khoá được miễn.
    Miễn khi: phiếu không có dòng ô đó HOẶC chép giá trị trống (TRONG), VÀ mọi tệp đầu ra (có ít nhất 1) cũ hơn hồ sơ.
    Không có đầu ra (vd --truoc-giao) => không miễn: giao mới thì phải chép đủ."""
    if not thieu or not dau_ra or not os.path.isdir(dau_ra) or not os.path.isfile(p_ho_so):
        return []
    tep = [os.path.join(dau_ra, t) for t in mo_mau("**/*", dau_ra)]
    tep = [t for t in tep if os.path.isfile(t)]
    if not tep or max(os.path.getmtime(t) for t in tep) >= os.path.getmtime(p_ho_so):
        return []
    mien = []
    for k in thieu:
        m = re.search(r"(?im)^[ \t>*-]*`?" + re.escape(k) + r"`?\s*:\s*(.*)$", phieu_text or "")
        if m is None or m.group(1).replace("`", "").strip().lower() in TRONG:
            mien.append(k)
    return mien


def khuon_cho_phep(o):
    """Placeholder được sót trong đầu ra: X thuộc KHUNG_CHUNG mà ô x của hồ sơ vẫn là `{{X}}` (không hồ sơ => cả KHUNG_CHUNG)."""
    if o is None:
        return set(KHUNG_CHUNG)
    return {x for x in KHUNG_CHUNG if RE_KHUON.fullmatch(o.get(x.lower(), "{{%s}}" % x) or "") }


def mo_tham_ho_so(loai, gt, ng, o, ten_ho_so):
    """Một dòng KIỂM CHUNG có `{ho_so.k}` -> list (loai, gt, nguồn). Ô trống/chưa điền -> một dòng `_khong_ap`.
    (BH8) Đuôi ` @khi: <ô> = <giá trị>` => chỉ áp khi ô hồ sơ bắt đầu bằng giá trị đó (vd `@khi: da_co_khach_tra_tien = chưa`).
    (BH15) Đuôi ` @bo_neu: <khoá>` => phiếu có dòng KIỂM `- <khoá>: <lý do>` thì điều kiện KHÔNG ÁP, in lý do (không im lặng)."""
    k_bo = RE_BO_NEU.search(gt)
    if k_bo:
        gt = (gt[:k_bo.start()] + gt[k_bo.end():]).rstrip()
        ly_do = " · ".join(g for l, g, _ in (DK_PHIEU or []) if l == k_bo.group(1))
        if ly_do:
            return [("_khong_ap", f"{loai}: {gt} — brief khai {k_bo.group(1)}: {ly_do}", ng)]
    k_khi = RE_KHI.search(gt)
    if k_khi:
        gt = gt[:k_khi.start()].rstrip()
        o_khi, gt_khi = k_khi.group(1), k_khi.group(2).strip().lower()
        if o is None:
            return [("_hong", f"KIỂM CHUNG dùng @khi: {o_khi} nhưng phòng không có {HO_SO}", ng)]
        v_khi = (o.get(o_khi) or "").strip()
        if o_khi not in o:   # hồ sơ không có ô => không biết điều kiện => không áp (dòng hồ sơ lo chuyện thiếu ô)
            return [("_khong_ap", f"{loai}: {gt} — hồ sơ không có ô '{o_khi}' (điều kiện @khi:)", ng)]
        if RE_KHUON.search(v_khi) or not v_khi.lower().startswith(gt_khi):
            return [("_khong_ap", f"{loai}: {gt} — chỉ áp khi {o_khi} = {gt_khi} (hồ sơ: '{v_khi}')", ng)]
        ng = (ng + " · " if ng else "") + f"{ten_ho_so} ô {o_khi} = {v_khi}"
    m = RE_THAM.search(gt)
    if not m:
        return [(loai, gt, ng)]
    k = m.group(1)
    if o is None:
        return [("_hong", f"KIỂM CHUNG dùng {{ho_so.{k}}} nhưng phòng không khai dòng `ho_so:` (hoặc không có {HO_SO} ở gốc)", ng)]
    v = o.get(k)
    if v is None:
        return [("_hong", f"hồ sơ không có ô '{k}' (KIỂM CHUNG dùng {{ho_so.{k}}})", ng)]
    if RE_KHUON.search(v) and not (k.upper() in KHUNG_CHUNG and RE_KHUON.fullmatch(v)):
        return [("_khong_ap", f"{loai}: {gt} — ô '{k}' chưa điền (xem dòng hồ sơ)", ng)]
    muc = [x.strip() for x in v.split(" · ") if x.strip()]
    if not muc or v.strip().lower() in TRONG:
        return [("_khong_ap", f"{loai}: {gt} — hồ sơ ghi '{v or 'trống'}' ở ô '{k}'", ng)]
    nguon = (ng + " · " if ng else "") + f"{ten_ho_so} ô {k}"
    return [(loai, gt.replace(m.group(0), x), nguon) for x in muc]


RE_QUY_UOC = re.compile(r"(?m)^>\s*Quy ước tên[^:\n]*:(.*)$")
RE_MAU_TEN = re.compile(r"`([\w*?\[\]-]+\.[\w*]+)`")
NGOAI_QUY_UOC = ""   # BH14: lý do phiếu khai ngoài quy ước (dòng ngoai_quy_uoc)
QUY_UOC = []   # BH14: main() đặt — [(loại, [mẫu])] từ dòng "Quy ước tên" của KIEM-CHUNG.md phòng; None = phòng không có dòng


MAY_SINH = []   # BH15: main() đặt — mẫu tên tệp MÁY SINH của phòng (loại trong dòng Quy ước tên có "(máy … sinh)")


def doc_may_sinh(kc_text):
    """Dòng Quy ước tên: loại có ngoặc '(… máy … sinh)' -> mẫu tên các tệp đó (thợ ⛔ sửa tay)."""
    m = RE_QUY_UOC.search(kc_text)
    if not m:
        return []
    ra = []
    for doan in m.group(1).split(" · "):
        if "=" in doan and re.search(r"\([^)]*máy[^)]*sinh[^)]*\)", doan.split("=", 1)[0]):
            ra += RE_MAU_TEN.findall(doan.split("=", 1)[1].split(" — ")[0])
    return ra


def doc_quy_uoc(kc_text):
    """Dòng `> Quy ước tên: loại = `mẫu` / `mẫu` · loại = `mẫu`` -> [(loại, [mẫu])]; không có dòng -> None."""
    m = RE_QUY_UOC.search(kc_text)
    if not m:
        return None
    ra = []
    for doan in m.group(1).split(" · "):
        if "=" not in doan:
            continue
        ten, ve = doan.split("=", 1)
        ve = ve.split(" — ")[0]   # sau gạch dài là lời giải thích, không phải mẫu tên
        mau = RE_MAU_TEN.findall(ve)
        if mau:
            ra.append((re.sub(r"\s*\(.*?\)", "", ten).strip().strip("`").strip(), mau))
    return ra


def khop_quy_uoc(tep, quy_uoc):
    """tep: đường dẫn tương đối (trong ra/) hoặc mẫu của phiếu. -> True nếu tên tệp khớp một mẫu của phòng."""
    ten = os.path.basename(tep.replace(chr(92), "/").rstrip("/")).lower()
    return any(fnmatch.fnmatchcase(ten, m.lower()) for _, ms in quy_uoc for m in ms)


def can_mau(quy_uoc):
    return " · ".join(f"{t} = " + " / ".join(f"`{m}`" for m in ms) for t, ms in quy_uoc)


def dong_quy_uoc(dau_ra, phieu_khai, truoc_giao=False, tep_phieu=()):
    """-> (kết quả, bằng chứng) cho dòng "quy ước tên" (BH14)."""
    if phieu_khai:
        return "KHÔNG ÁP", f"brief khai đầu ra ngoài quy ước tên của phòng: {phieu_khai} — điều kiện phòng theo loại tệp sẽ không chấm"
    if truoc_giao:
        if any(khop_quy_uoc(t, QUY_UOC) for t in tep_phieu):
            return "ĐẠT", f"brief đòi {' · '.join(tep_phieu)} — khớp quy ước tên của phòng"
        return "TRƯỢT", (f"brief chưa ghi tên tệp đầu ra khớp quy ước tên của phòng: cần {can_mau(QUY_UOC)} "
                         f"(brief đòi: {' · '.join(tep_phieu) or 'không có co_file'}) — đổi tên trong mục VIỆC + KIỂM rồi kiểm lại; "
                         "việc thật sự ra loại tệp khác ⇒ thêm dòng `- ngoai_quy_uoc: <lý do>` vào mục KIỂM")
    tep = mo_mau("**/*", dau_ra)
    khop = [t for t in tep if khop_quy_uoc(t, QUY_UOC)]
    if khop:
        le = [t for t in tep if t not in khop and not t.startswith(("assets-", "vendor/"))]
        return "ĐẠT", (f"{len(khop)} tệp khớp quy ước tên ({', '.join(khop[:4])})"
                       + (f" · ⚠️ {len(le)} tệp ngoài quy ước, điều kiện theo loại không chấm chúng: {', '.join(le[:4])}" if le else ""))
    return "TRƯỢT", (f"đầu ra lệch quy ước tên của phòng: cần {can_mau(QUY_UOC)} — đầu ra có "
                     f"{', '.join(tep[:5]) or 'không tệp nào'}; mọi điều kiện phòng theo loại tệp đều KHÔNG ÁP. "
                     "Đổi tên tệp đầu ra cho khớp (brief đòi tên khác ⇒ chặn, AI Agent điều phối sửa brief)")


def tim_goc(tu):
    c = os.path.abspath(tu)
    while True:
        if os.path.isfile(os.path.join(c, "AGENTS.md")) and os.path.isdir(os.path.join(c, "dieu-phoi")):
            return c
        cha = os.path.dirname(c)
        if cha == c:
            return None
        c = cha


def doc_muc_kiem(phieu_text):
    m = re.search(r"^##\s*KIỂM[^\n]*\n(.*?)(?=^##\s|\Z)", phieu_text, re.M | re.S)
    if not m:
        return None
    ra = []
    for ln in m.group(1).splitlines():
        mm = RE_DONG.match(ln)
        if mm:
            gt = mm.group(2)
            n = RE_NGUON.search(gt)
            nguon = n.group(1).strip() if n else ""
            if n:
                gt = gt[:n.start()]
            ra.append((mm.group(1), gt.strip().strip("`"), nguon))
    return ra


def doc_phong(phieu_text):
    """Phòng của phiếu: '· Phòng: x' trên dòng tiêu đề, hoặc dòng 'Phòng: x' (ngoài mục KIỂM). -> tên | None"""
    than = re.split(r"^##\s*KIỂM", phieu_text, maxsplit=1, flags=re.M)[0]
    than = re.sub(r"<!--.*?-->", "", than, flags=re.S)
    m = RE_PHONG.search(than)
    return m.group(1).lower() if m else None


def tach_tep(loai, gia_tri):
    """-> (tệp, hàm ghép lại gia_tri với tệp khác) — để áp một điều kiện lên từng file khớp mẫu."""
    if loai in ("so_dong", "co_toi_thieu", "so_chu"):
        m = re.match(r"(.+?)\s*((?:>=|<=|=)\s*\d+)$", gia_tri)
        if m:
            return m.group(1), lambda t, d=m.group(2): f"{t} {d}"
    elif loai in ("co_chu", "khong_co_chu") and "~" in gia_tri:
        tep, duoi = gia_tri.split("~", 1)
        return tep.strip(), lambda t, d=duoi: f"{t} ~{d}"
    return gia_tri, lambda t: t


def bo_ra(t, dau_ra):
    """BH7b: đường dẫn tính từ ra/. Phiếu lỡ ghi `ra/x` mà đầu ra đã là `.../ra` => bỏ `ra/` đầu."""
    if os.path.basename(os.path.normpath(dau_ra)).lower() == "ra" and re.match(r"(?i)^(\./)?ra/", t):
        return re.sub(r"(?i)^(\./)?ra/", "", t)
    return t


def mo_mau(mau, dau_ra):
    """File khớp mẫu trong đầu ra (bỏ file lời khai) -> list đường dẫn tương đối, dấu '/'."""
    mau = bo_ra(mau.strip().strip("`").replace(chr(92), "/"), dau_ra)
    ra = []
    for p in sorted(_glob.glob(os.path.join(dau_ra, mau), recursive=True)):
        if os.path.isfile(p) and not la_loi_khai_tep(os.path.abspath(p)):
            ra.append(os.path.relpath(p, dau_ra).replace(os.sep, "/"))
    return ra


def doc_tep(p):
    with open(p, "rb") as f:
        return f.read().decode("utf-8", errors="replace")


RE_LENH_PY = re.compile(r"^\s*(?:py|python3?)(?:\.exe)?(?:\s+-[23](?:\.\d+)?)?(?=\s|$)", re.I)


def doi_py(lenh):
    """(BH11) `py -B x.py …` => `"<Python đang chạy máy này>" -B x.py …`.
    KIEM-CHUNG các phòng ghi `lenh: py -B …`; máy không có lệnh `py` (macOS/Linux, Python bản Store) từng báo TRƯỢT
    'py không phải lệnh' dù bài đúng (NGHIEM-THU BH10). Python đang chạy máy kiểm chắc chắn có thật => dùng nó."""
    m = RE_LENH_PY.match(lenh)
    if not m or not sys.executable:
        return lenh
    exe = '"%s"' % sys.executable if os.name == "nt" else shlex.quote(sys.executable)
    return exe + lenh[m.end():]


# ── KHOÁ DÒNG `lenh:` (vòng 8 · BH24 A2) ────────────────────────────────────────────────────────────────────────
# Trước vòng 8 dòng `lenh:` chạy qua shell trên Windows: ai sửa được PHIEU.md (hay một KIEM-CHUNG) là chạy được BẤT KỲ lệnh
# nào qua kiem_phieu.py — mà kiem_phieu.py được cho sẵn quyền. Vòng 8 cho sẵn quyền sửa tệp trong dieu-phoi/giao-viec/
# (BH24: 95 lần hỏi Edit/Write / một lượt Dựng thương hiệu) nên khoá ở đây trước:
#   chỉ `py|python|python3 [-3[.x]] -B <máy .py có thật trong gốc khung> <tham số…>`, tách thành danh sách, KHÔNG qua shell.
#   Máy không được nằm trong thư mục phiếu (dieu-phoi/giao-viec/<việc>/…), _tam, node_modules, .git — chỗ AI ghi được.
#   {ra} thay theo TỪNG tham số (đường dẫn có dấu cách, dấu nháy vẫn đúng một tham số).
# Dùng chung: chay_quy_trinh.py (máy chuẩn bị, LENH.txt của thợ mô phỏng). quyen.py đòi có KHOA_LENH mới cho sẵn sửa tệp.
# Vòng 10 (phá thử K01–K03, K10–K15, K30):
#   · máy phải có trong DANH SÁCH CHO SẴN của .claude/settings.json (dòng `Bash(py -B <máy>…)` / `PowerShell(py -B <máy>…)`).
#     Trước đây chỉ cấm thư mục con của dieu-phoi/giao-viec/ ⇒ tệp AI tự viết ngay ở dieu-phoi/giao-viec/ (đuôi .PY, ngoài mẫu
#     hỏi quyền *.py) chạy được, và máy khung KHÔNG cho sẵn (gửi video lên Google, báo URL ra Internet…) chạy qua kiem_phieu
#     mà không ai hỏi chủ. Nay `lenh:` không thành cửa sau: máy nào gọi thẳng phải hỏi chủ thì qua `lenh:` cũng không chạy.
#   · so đường dẫn KHÔNG phân biệt hoa/thường (Windows: `Dieu-Phoi/GIAO-VIEC/x.PY` là cùng tệp).
#   · gạch ngược kiểu Windows `a\b\…` đổi thành `/` TRƯỚC khi tách (shlex kiểu POSIX nuốt dấu `\`).
KHOA_LENH = "py -B <máy .py có trong danh sách cho sẵn của .claude/settings.json> <tham số> — không shell, không nối lệnh"
RE_PY_DAU = re.compile(r"^(?:py|python3?)(?:\.exe)?$", re.I)
THU_MUC_CAM_MAY = ("_tam/", "node_modules/", ".git/")
DAU_RA_CHO = "\x00RA\x00"
RE_CHO_SAN = re.compile(r"^(?:Bash|PowerShell)\(py -B (\S+?\.py)(?=[\s)])")


def may_cho_san(goc):
    """Tập máy (chữ thường, tính từ gốc) mà .claude/settings.json cho chạy không hỏi. None = không đọc được tệp."""
    p = os.path.join(goc, ".claude", "settings.json")
    try:
        with open(p, encoding="utf-8") as f:
            al = json.load(f).get("permissions", {}).get("allow", [])
    except (OSError, ValueError, AttributeError):
        return None
    return {m.group(1).replace("\\", "/").lower() for x in al if isinstance(x, str) for m in [RE_CHO_SAN.match(x)] if m}


MAY_CHAM_PHIEU = "dieu-phoi/giao-viec/kiem_phieu.py"


def lenh_an_toan(lenh, goc, dau_ra=None):
    """Dòng lệnh -> (argv, "") hoặc (None, lý do). Không chạy gì."""
    try:
        # (vòng 11 · K45) dấu cách không ngắt / ký tự vô hình (chủ dán từ Zalo, Word) ⇒ dấu cách thường trước khi tách
        tok = shlex.split(lenh.translate(KHOANG_LA).replace("{ra}", DAU_RA_CHO).replace("\\", "/"))
    except ValueError as e:
        return None, f"không tách được lệnh ({e})"
    noi = [t for t in tok if t in (";", "&", "&&", "|", "||", ">", ">>", "<", "2>", "2>&1")]
    if noi:
        return None, f"lệnh có ký tự nối / chuyển hướng `{noi[0]}` — mỗi dòng lenh chạy đúng MỘT máy"
    if not tok or not RE_PY_DAU.match(tok[0]):
        return None, "lệnh không mở đầu bằng `py` / `python` / `python3`"
    i = 1
    if i < len(tok) and re.fullmatch(r"-[23](?:\.\d+)?", tok[i]):
        i += 1
    if i >= len(tok) or tok[i] != "-B":
        return None, "thiếu `-B` ngay sau `py` (dạng duy nhất được chạy: `py -B <máy>.py …`)"
    i += 1
    if i >= len(tok) or not tok[i].lower().endswith(".py") or DAU_RA_CHO in tok[i]:
        return None, "sau `py -B` phải là đường dẫn một máy `.py` (⛔ `-c`, `-m`, tệp trong đầu ra)"
    may = tok[i]
    if os.path.isabs(may) or re.match(r"^[A-Za-z]:", may):
        return None, f"`{may}`: đường dẫn máy phải tính từ gốc khung, không tuyệt đối"
    goc = os.path.abspath(goc)
    p = os.path.normpath(os.path.join(goc, may))
    r = os.path.relpath(p, goc).replace(os.sep, "/")
    rl = r.lower()
    if rl.startswith("../") or rl == "..":
        return None, f"`{may}`: nằm ngoài gốc khung"
    if any(rl.startswith(x) or ("/" + x) in rl for x in THU_MUC_CAM_MAY):
        return None, f"`{r}`: máy nằm ở thư mục tạm / thư viện ngoài"
    if rl.startswith("dieu-phoi/giao-viec/") and "/" in rl[len("dieu-phoi/giao-viec/"):]:
        return None, f"`{r}`: máy nằm trong thư mục brief giao việc (chỗ AI Agent ghi được) — chỉ chạy máy của khung"
    if not os.path.isfile(p):
        return None, f"`{r}`: không có máy này trong khung"
    if rl == MAY_CHAM_PHIEU:
        # (vòng 11 · K44) máy chấm chạy qua `lenh:` là chấm một brief KHÁC (vd brief AI tự viết trong thư mục việc) rồi lấy
        # ĐẠT của nó làm ĐẠT của brief này ⇒ không bao giờ chạy qua dòng lenh
        return None, (f"`{r}`: máy chấm brief không chạy qua dòng lenh (sẽ chấm một brief khác, có thể do AI tự viết, "
                      "rồi lấy kết quả đó làm kết quả brief này)")
    cho = may_cho_san(goc)
    if cho is None:
        return None, "không đọc được danh sách máy cho sẵn (.claude/settings.json) — không chạy máy nào qua dòng lenh"
    if rl not in cho:
        return None, (f"`{r}`: không có trong danh sách máy cho sẵn (.claude/settings.json). Gọi thẳng máy này thì Claude Code "
                      "hỏi chủ, nên dòng lenh cũng không chạy nó")
    thay = (dau_ra or "")
    if any(DAU_RA_CHO in t for t in tok[i + 1:]) and dau_ra is None:
        return None, "lệnh có {ra} mà không có thư mục đầu ra"
    return [sys.executable or ("py" if os.name == "nt" else "python3"), "-B", r] + \
        [t.replace(DAU_RA_CHO, thay) for t in tok[i + 1:]], ""


# Chuẩn hoá chữ trước khi so chuỗi (vòng 5, DA-CHOT mục 25 — sửa chung, không luật ngành):
# NFC (chữ gõ kiểu tổ hợp/Mac) · dấu cách không ngắt và dấu cách hẹp → dấu cách · bỏ ký tự vô hình · gộp mọi khoảng
# trắng kể cả xuống dòng thành một dấu cách. Bài chép từ Messenger/Word nhìn y hệt mà trước đây lọt khong_co_chu.
KHOANG_LA = {ord(x): " " for x in "\u00a0\u2007\u202f\u2002\u2003\u2009\u200a\u3000"}
KHOANG_LA.update({ord(x): None for x in "\u200b\u200c\u200d\u2060\ufeff\u00ad"})


def chuan_chu(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s or "").translate(KHOANG_LA)).lower()


# ── Bản SO CHỮ CẤM (vòng 5 kênh 1, DA-CHOT mục 25 — lỗi chung, KHÔNG luật ngành) ─────────────────────────────────
# Một chỗ dùng chung cho kiem_phieu (khong_co_chu), soi_bai_fb, soi_khuyen_cao. Chỉ dùng để SO; không sửa tệp nào.
# Phá thử vòng 5 (8-pha-thu-vong-4.md) cho thấy bài nhìn y hệt mà lọt: chữ "font đẹp" 𝐠𝐢𝐚̉𝐦 (NFKC), chữ Kirin
# trông như Latin, in đậm cắt giữa cụm **giảm** cân, gạch dưới giảm_cân, emoji chen giữa, hashtag viết liền
# #giảmcân, dấu đặt kiểu cũ/mới (hoá/hóa, uỷ/ủy). Không cái nào cần biết ngành ⇒ sửa chung ở đây.
# Chữ Kirin/Hy Lạp trông y hệt Latin (bảng tay, chỉ những chữ dễ nhầm). Chỉ đổi khi SO; chữ gốc giữ nguyên.
DONG_DANG = str.maketrans({
    "а": "a", "в": "b", "е": "e", "ё": "e", "к": "k", "м": "m", "н": "h", "о": "o", "р": "p", "с": "c", "т": "t",
    "у": "y", "х": "x", "і": "i", "ї": "i", "ј": "j", "ѕ": "s", "һ": "h", "ԁ": "d", "ԛ": "q", "ԝ": "w", "ɡ": "g",
    "А": "A", "В": "B", "Е": "E", "К": "K", "М": "M", "Н": "H", "О": "O", "Р": "P", "С": "C", "Т": "T", "У": "Y",
    "Х": "X", "І": "I", "Ј": "J", "Ѕ": "S",
    "α": "a", "ε": "e", "ι": "i", "κ": "k", "ν": "v", "ο": "o", "ρ": "p", "τ": "t", "υ": "u", "χ": "x", "γ": "y",
    "Α": "A", "Β": "B", "Ε": "E", "Ζ": "Z", "Η": "H", "Ι": "I", "Κ": "K", "Μ": "M", "Ν": "N", "Ο": "O", "Ρ": "P",
    "Τ": "T", "Υ": "Y", "Χ": "X",
})
VO_HINH = {ord(x): None for x in "\u200b\u200c\u200d\u2060\ufeff\u00ad\ufe0e\ufe0f\u180e\u034f"}
# Dấu thanh đặt kiểu cũ (hoá, thuỷ) hay kiểu mới (hóa, thủy): đưa về MỘT kiểu (dấu trên nguyên âm sau) trước khi so.
_DAU = "\u0300\u0301\u0303\u0309\u0323"
RE_DAU_KIEU = re.compile(r"(o)([" + _DAU + r"])([ae])(?![" + _DAU + r"])|(u)([" + _DAU + r"])(y)(?![" + _DAU + r"])")
RE_GIUA_CHU = re.compile(r"(?<=[^\W\d_])[._\-/·•|+](?=[^\W\d_])")
RE_HASHTAG = re.compile(r"#([^\s#]+)")


def _dau_mot_kieu(s):
    # NFD để tách dấu thanh; chỉ ba vần hay gõ hai kiểu: oa, oe, uy — 'o'+dấu+'a' ⇒ 'oa'+dấu (hòa→hoà, tòan→toàn),
    # 'u'+dấu+'y' ⇒ 'uy'+dấu (thủy→thuỷ, qúy→quý). Vần khác (của, mùa, được) không đụng.
    d = unicodedata.normalize("NFD", s)
    d = RE_DAU_KIEU.sub(lambda m: (m.group(1) + m.group(3) + m.group(2)) if m.group(1)
                        else (m.group(4) + m.group(6) + m.group(5)), d)
    return unicodedata.normalize("NFC", d)


def ban_so(s, giu_md=False):
    """Chữ -> bản để SO chữ cấm: NFKC (chữ font đẹp, toàn khổ) · chữ đồng dạng Kirin/Hy Lạp · bỏ ký tự vô hình ·
    chữ thường · dấu thanh một kiểu · bỏ in đậm/nghiêng Markdown (* ~ `) · _ - / . giữa hai chữ cái thành dấu cách ·
    bỏ emoji/ký hiệu (Unicode loại S, trừ tiền tệ và toán) · gộp mọi khoảng trắng.
    giu_md=True: giữ * ~ ` _ (dùng khi chính chữ cấm có các ký tự đó, vd '5*')."""
    s = unicodedata.normalize("NFKC", s or "").translate(DONG_DANG)
    s = unicodedata.normalize("NFC", s).translate(KHOANG_LA).translate(VO_HINH).lower()
    s = _dau_mot_kieu(s)
    if not giu_md:
        s = re.sub(r"[*~`]+", "", s).replace("_", " ")
        s = RE_GIUA_CHU.sub(" ", s)
    s = "".join(" " if unicodedata.category(c) in ("So", "Sk", "Cs", "Co") and c not in "`" else c for c in s)
    return re.sub(r"\s+", " ", s).strip()


def ban_so_cap(van):
    """Bản so của một bài, tính một lần: (bỏ Markdown, giữ Markdown). Đưa vào co_chu_cam(…, da_so=True)."""
    return ban_so(van), ban_so(van, giu_md=True)


def loi_mot_tieng(k, v):
    """(vòng 10 · BH25 K4) MỘT luật cho cả hai bản (Miễn phí `/nap-du-lieu`, Trọn bộ `/khoi-tao`): ô xung_ho_cam / chu_cam_rieng
    có mục MỘT tiếng ngắn (≤ 4 chữ cái, vd `em`) ⇒ từ chối, vì `co_chu_cam` so CHUỖI CON: `em` khớp cả "thêm", "kem" ⇒ gần như
    mọi bài bị chặn oan. Trước vòng 10 Trọn bộ nhận `em` (chặn oan), Miễn phí từ chối. Tách `·` `,` `;` `/`, bỏ dấu câu đầu/cuối.
    Trả danh sách lời từ chối (rỗng = được)."""
    if k not in ("xung_ho_cam", "chu_cam_rieng"):
        return []
    v = str(v or "").strip()
    if not v or v.lower() in TRONG or RE_KHUON.search(v):
        return []
    muc = [re.sub(r"^[\W_]+|[\W_]+$", "", x) for x in re.split(r"[·,;/]", v)]
    ngan = [x for x in muc if x and " " not in x and x.isalpha() and len(x) <= 4]
    if not ngan:
        return []
    return ["ô %s: mục một tiếng %s — máy so CHUỖI CON nên chữ ngắn khớp cả chữ khác (`em` khớp \"thêm\", \"kem\"); "
            "ghi cụm hai tiếng trở lên theo đúng cách chủ dặn, vd `em gửi · em ơi · bên em`" % (k, ", ".join("`%s`" % x for x in ngan))]


def co_chu_cam(van, chu, da_so=False):
    """Bài có chữ cấm không (so trên ban_so). Thêm: chữ ≥ 2 tiếng viết liền trong hashtag (#giảmcân).
    da_so=True: `van` là ban_so_cap(bài) (gọi nhiều lần trên một bài cho nhanh)."""
    v_bo, v_giu = van if da_so else ban_so_cap(van)
    md = bool(re.search(r"[*~`_]", chu or ""))
    v, c = (v_giu, ban_so(chu, giu_md=True)) if md else (v_bo, ban_so(chu))
    if not c:
        return False
    if c[-1:].isdigit():
        # vòng 7: cụm cấm tận cùng bằng chữ số ("là số 1", "top 1") không khớp khi số còn kéo dài ("là số 12", "top 10").
        # Đầu cụm là số ("1tr") thì giữ so chuỗi con: "11tr" vẫn phải khớp "1tr".
        if re.search(re.escape(c) + r"(?![\d.,]\d)(?!\d)", v):
            return True
    elif c in v:
        return True
    if " " in c:
        lien = c.replace(" ", "")
        return any(lien in h for h in RE_HASHTAG.findall(v))
    return False


# ── CÂU PHỦ ĐỊNH / CÂU TỪ CHỐI / CÂU KHUYÊN HỎI BÁC SĨ (vòng 6 kênh 1 — lỗi lặp #9, #5, #10 của 18 ngành) ─────────
# Lỗi CHUNG, không luật ngành (DA-CHOT 24–25): máy so chuỗi con nên câu thật thà "không bán bình sữa", "không phải cổ vật",
# "ai đang bị tiểu đường thì hỏi bác sĩ", chuyện nghề "khách xin độ pô, tiệm từ chối" bị chặn như câu quảng cáo; ô
# khong_lam chứa chữ cấm ngành thì web bị đòi viết nguyên văn (--co) mà lại cấm (--cam) ⇒ kẹt.
# Cách sửa: chữ cấm nằm trong một trong ba khung sau ⇒ KHÔNG chặn, mà đưa NGƯỜI DUYỆT đọc (CẦN MẮT / [XEM]):
#   1. phủ định + động từ từ chối:  không/chưa/chẳng/chả/ko/đừng (+ hề) + bán/nhận/làm/kèm/phải/giúp/cam kết… (+ ≤ 4 chữ)
#      + chữ cấm, trong CÙNG một vế câu (dấu . ! ? ; : , xuống dòng, "nhưng/mà/chỉ/thì/nên/vì/để/còn" là hết vế);
#      liệt kê "A và B" / "A hoặc B" sau động từ vẫn còn phủ định (mỗi mục ≤ 4 chữ).
#      "không" + chữ cấm trần (không độc hại, không đau, không chì) là KHẲNG ĐỊNH ⇒ vẫn chặn — trừ khi chính chủ đã ghi
#      "không <chữ đó>" trong ô khong_lam của hồ sơ (vd spa: "không căng chỉ"; sửa xe: "không độ pô").
#      Chữ cấm tự bắt đầu bằng chữ phủ định ("không cần cccd", "không độc hại") ⇒ luôn chặn.
#   2. cảnh giác: tránh / phân biệt / nhận biết / cảnh giác (với) + ≤ 6 chữ + chữ cấm, cùng vế.
#   3. chuyển sang chuyên môn / từ chối: trong câu có mở đầu điều kiện (nếu/ai/người/khi/muốn/đang/lỡ/trường hợp) TRƯỚC chữ
#      cấm và lời khuyên "hỏi (ý kiến) bác sĩ/dược sĩ", "tới/đến/gặp bác sĩ|phòng khám|bệnh viện|cơ sở y tế" SAU nó
#      (≤ 14 chữ, không có không/khỏi/chẳng/chưa cần ngay trước lời khuyên); hoặc câu đó / câu ngay sau có "từ chối",
#      "trái phép", "trái luật", "vi phạm" (chuyện nghề: khách xin làm việc cấm, tiệm từ chối).
# Hashtag viết liền, chữ bị xuống dòng giữa cụm, chữ cấm không thuộc ba khung ⇒ chặn như cũ. Ba khung chỉ hạ TRƯỢT xuống
# CẦN MẮT: người duyệt vẫn đọc câu đó (bài thật thà qua máy, kẻ lách bằng câu phủ định vẫn gặp mắt người).
PHU_DINH = {"không", "chưa", "chẳng", "chả", "ko", "đừng", "chớ"}
CANH_GIAC = {"tránh", "phân biệt", "nhận biết", "cảnh giác"}
DONG_TU_CHOI = {
    "bán", "nhận", "làm", "kèm", "phải", "giúp", "hứa", "tiêm", "nhập", "gửi", "giao", "gọi", "ghi", "đăng", "nói", "tặng",
    "dùng", "được", "mở", "đổi", "có chứng nhận", "có giấy", "cam kết", "quảng cáo", "tư vấn", "cung cấp", "phục vụ",
    "tổ chức", "sử dụng", "hỗ trợ", "kinh doanh", "bày bán", "nhận làm", "xếp hạng", "chứng nhận", "khẳng định",
    "dám nói", "dám nhận", "là",
}
TU_DEM = {"là", "hàng", "bản", "đồ", "loại", "sản", "phẩm", "dịch", "vụ", "món", "các", "những", "cái", "chiếc", "gói",
          "kiểu", "thêm", "cả", "nào", "chuẩn", "việc", "theo", "về", "khách", "cho", "ai", "gì", "xếp", "hạng", "chứng",
          "nhận", "giấy", "hề", "ra", "đơn", "lô", "sẵn", "trực", "tiếp", "online", "tại", "tiệm", "shop", "quán", "mình"}
NOI_LIET_KE = {"và", "hoặc", "hay", "với", "cùng"}
HET_VE = {"nhưng", "mà", "chỉ", "thì", "nên", "vì", "để", "còn", "song", "tuy", "rồi", "lại", "vẫn"}
MO_DIEU_KIEN = ("nếu", "ai", "người", "khi", "muốn", "đang", "lỡ", "trường hợp", "những ai", "bạn nào", "bé nào", "ai đang")
RE_CHUYEN_MON = re.compile(r"(?:(?:hỏi|xin)(?: ý kiến)?(?: của)? (?:bác sĩ|dược sĩ|thầy thuốc|chuyên gia y tế)"
                           r"|(?:tới|đến|gặp|khám ở|khám tại|đưa [^.!?;]{0,20}(?:tới|đến)) (?:bác sĩ|phòng khám|bệnh viện|"
                           r"cơ sở y tế|trạm y tế|thú y))")
RE_KHONG_CAN = re.compile(r"(?:không|khỏi|chẳng|chả|chưa|ko)(?: cần| phải)?(?: đi)? ?$")
RE_TU_CHOI_CAU = re.compile(r"từ chối|trái phép|trái luật|vi phạm|không được phép")
RE_TU = re.compile(r"[^\W_]+|[.,;:!?…\n]")
RE_CAU = re.compile(r"[.!?;\n]")


def _ban_so_dong(s):
    """ban_so từng dòng, giữ xuống dòng (ranh giới vế câu)."""
    return "\n".join(ban_so(x) for x in (s or "").splitlines())


def _bat_dau(tu, tap):
    """tu (list chữ) bắt đầu bằng một mục của tap (mục 1–3 chữ) -> số chữ khớp, 0 nếu không."""
    for n in (3, 2, 1):
        if len(tu) >= n and " ".join(tu[:n]) in tap:
            return n
    return 0


def _ve_truoc(truoc):
    """Chữ của vế câu ngay trước chỗ khớp (cắt ở dấu câu và chữ hết vế)."""
    tu = RE_TU.findall(truoc)
    ra = []
    for t in reversed(tu):
        if t in ".,;:!?…\n" or t in HET_VE:
            break
        ra.append(t)
    return list(reversed(ra))


def _mien_phu_dinh(ve, c_tu, khong_lam_so):
    """Khung 1 + 2. ve = chữ của vế trước chỗ khớp; c_tu = chữ của chữ cấm."""
    vt = None
    for i in range(len(ve) - 1, -1, -1):
        if ve[i] in PHU_DINH or ve[i] in CANH_GIAC or " ".join(ve[i:i + 2]) in CANH_GIAC:
            vt = i
            break
    if vt is None:
        return False
    canh = ve[vt] not in PHU_DINH
    giua = ve[vt + (2 if " ".join(ve[vt:vt + 2]) in CANH_GIAC else 1):]
    if canh:
        return len(giua) <= 6
    if giua[:1] == ["hề"]:
        giua = giua[1:]
    if len(giua) > 9:
        return False
    if not giua:
        if _bat_dau(c_tu, DONG_TU_CHOI):
            return True
        # "không căng chỉ" — khẳng định hay từ chối? chỉ chủ biết: chủ ghi "không <chữ>" trong ô khong_lam ⇒ từ chối
        return any(re.search(r"(?:^|\s)(?:không|chưa|chẳng|ko) (?:\S+ ){0,2}" + re.escape(" ".join(c_tu)), k) for k in khong_lam_so)
    n = _bat_dau(giua, DONG_TU_CHOI)
    if not n:
        return False
    muc = [[]]
    for t in giua[n:]:
        if t in NOI_LIET_KE:
            muc.append([])
        else:
            muc[-1].append(t)
    if len(muc[0]) > 4 or any(len(m) > 4 or _bat_dau(m, DONG_TU_CHOI - {"là"}) for m in muc[1:]):
        return False
    return True


def _mien_chuyen_mon(cau_truoc, cau_sau, cau_ke):
    """Khung 3: câu khuyên hỏi bác sĩ / câu từ chối (chuyện nghề)."""
    if RE_TU_CHOI_CAU.search(cau_truoc + " " + cau_sau) or RE_TU_CHOI_CAU.search(cau_ke):
        return True
    tu_truoc = " " + " ".join(RE_TU.findall(cau_truoc)) + " "
    if not any((" " + m + " ") in tu_truoc for m in MO_DIEU_KIEN):
        return False
    sau = " ".join(t for t in RE_TU.findall(cau_sau) if t not in ".,;:!?…")
    m = RE_CHUYEN_MON.search(sau)
    if not m or len(sau[:m.start()].split()) > 14:
        return False
    return not RE_KHONG_CAN.search(sau[:m.start()].rstrip())


def phan_loai_chu_cam(van, chu, khong_lam=()):
    """-> None (không có) · 'cam' (chặn) · 'xem' (mọi chỗ khớp nằm trong câu phủ định/từ chối/khuyên hỏi bác sĩ ⇒ người duyệt
    đọc, máy không chặn). Chỗ khớp đi qua co_chu_cam (bản so chung) trước; khong_lam = các mục ô khong_lam của hồ sơ."""
    if not co_chu_cam(van, chu):
        return None
    c = ban_so(chu)
    if not c or re.search(r"[*~`_]", chu or ""):
        return "cam"
    c_tu = RE_TU.findall(c)
    if not c_tu or c_tu[0] in PHU_DINH:
        return "cam"
    phang = ban_so(van)
    dong = _ban_so_dong(van)
    # chữ cấm chỉ khớp ở bản gộp dòng (bị xuống dòng giữa cụm) hoặc trong hashtag viết liền ⇒ chặn
    if phang.count(c) != dong.count(c) or (" " in c and any(c.replace(" ", "") in h for h in RE_HASHTAG.findall(phang))):
        return "cam"
    kl = [ban_so(x) for x in khong_lam]
    mau = re.compile(r"(?<![^\W_])" + re.escape(c) + r"(?![^\W_])")
    vi_tri = [m.start() for m in mau.finditer(dong)]
    if len(vi_tri) != dong.count(c):   # khớp giữa chữ (vd 'trị bệnh' trong 'điều trị bệnh'): chuỗi con ⇒ xét như chỗ khớp thường
        vi_tri = [m.start() for m in re.finditer(re.escape(c), dong)]
    for v in vi_tri:
        truoc, sau = dong[:v], dong[v + len(c):]
        dau = max(truoc.rfind(x) for x in ".!?;\n")
        cau_truoc = truoc[dau + 1:]
        m = RE_CAU.search(sau)
        cau_sau = sau[:m.start()] if m else sau
        ke = sau[m.end():] if m else ""
        m2 = RE_CAU.search(ke)
        cau_ke = ke[:m2.start()] if m2 else ke
        if _mien_phu_dinh(_ve_truoc(truoc), c_tu, kl) or _mien_chuyen_mon(cau_truoc, cau_sau, cau_ke):
            continue
        # (vòng 14 · BH27 G-E) chỗ khớp nằm trong NGUYÊN VĂN một mục ô khong_lam mở bằng chữ phủ định ("không bán đồ gốm giả
        # cổ gọi là cổ vật") ⇒ đó là lời từ chối của chủ, phòng Web phải ghi đúng ô đó ⇒ không chặn. Trước: vế giữa "không"
        # và chữ cấm dài hơn 4 chữ ⇒ chặn ⇒ --co đòi ghi mà --cam cấm, chặng web không thể ĐẠT.
        if any(k.split()[:1] and k.split()[0] in PHU_DINH and c in k
               and dong[max(0, v - k.index(c)):v - k.index(c) + len(k)] == k for k in kl):
            continue
        return "cam"
    return "xem"


RE_THE_KHOI = re.compile(r"(?is)<\s*(?:br|/p|/li|/h[1-6]|/div|/td|/th|/tr|/section|/article|/header|/footer|/blockquote|/dd|/dt|/figcaption|/button|/a|/option)\b[^>]*>")


def chu_html(s):
    """HTML -> chữ người đọc thấy, giữ ranh giới khối (thẻ khối, <br> ⇒ xuống dòng; thẻ khác ⇒ dấu cách; bỏ script/style)."""
    import html as _h
    s = re.sub(r"(?is)<(script|style|template|noscript)\b.*?</\1\s*>", " ", s or "")
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    s = RE_THE_KHOI.sub("\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return _h.unescape(s)


def khong_lam_ho_so(o):
    """Ô khong_lam của hồ sơ (dict) -> list mục (rỗng nếu không có)."""
    return ds_o((o or {}).get("khong_lam"))


def kiem_mot(loai, gia_tri, dau_ra, goc, moc_phieu):
    """-> (kết quả 'ĐẠT'|'TRƯỢT'|'CẦN MẮT'|'HỎNG', bằng chứng)"""
    def duong(t):
        t = bo_ra(t.strip().strip("`").replace("\\", "/"), dau_ra)
        p = os.path.normpath(os.path.abspath(os.path.join(dau_ra, t)))
        if la_loi_khai_tep(p):
            return None
        return p

    if loai == "mat":
        return "CẦN MẮT", gia_tri
    if loai == "lenh":
        # (BH10) {ra} = thư mục đầu ra của phiếu · (BH11) chạy bằng chính Python đang chạy máy này
        # (vòng 8 · BH24 A2) chỉ `py -B <máy khung>.py …`, không qua shell — xem KHOA_LENH
        argv, ly_do = lenh_an_toan(gia_tri, goc, dau_ra)
        if argv is None:
            return "HỎNG", f"dòng lenh bị khoá: {ly_do} — chỉ chạy được {KHOA_LENH}"
        try:
            r = subprocess.run(argv, cwd=goc, shell=False,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        except Exception as e:  # noqa: BLE001
            return "HỎNG", f"không chạy được lệnh: {e}"
        duoi = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
        return ("ĐẠT" if r.returncode == 0 else "TRƯỢT"), f"mã thoát {r.returncode} · {duoi[0][:160]}"
    if loai in ("so_dong", "co_toi_thieu", "so_chu"):
        m = re.match(r"(.+?)\s*(>=|<=|=)\s*(\d+)$", gia_tri)
        if not m:
            return "HỎNG", f"cú pháp sai, cần '<tệp> = N': {gia_tri}"
        tep, phep, n = m.group(1), m.group(2), int(m.group(3))
    elif loai in ("co_chu", "khong_co_chu"):
        if "~" not in gia_tri:
            return "HỎNG", f"cú pháp sai, cần '<tệp> ~ <chuỗi>': {gia_tri}"
        tep, chuoi = [x.strip() for x in gia_tri.split("~", 1)]
        chuoi = chuoi.strip('"').strip("'")
    else:
        tep = gia_tri
    p = duong(tep)
    if p is None:
        return "HỎNG", f"{tep}: là báo cáo tự khai của AI Agent chuyên môn — code chấm không đọc"
    rel = os.path.relpath(p, goc).replace(os.sep, "/")
    co = os.path.isfile(p)
    if loai == "khong_co_file":
        return ("TRƯỢT", f"{rel} có mặt") if os.path.exists(p) else ("ĐẠT", f"{rel} không có")
    if not co:
        return "TRƯỢT", f"{rel}: KHÔNG CÓ FILE"
    cỡ = os.path.getsize(p)
    if loai == "co_file":
        return ("ĐẠT", f"{rel}: có, {cỡ} byte") if cỡ > 0 else ("TRƯỢT", f"{rel}: có nhưng rỗng (0 byte)")
    if loai == "co_toi_thieu":
        ok = cỡ >= n
        return ("ĐẠT" if ok else "TRƯỢT"), f"{rel}: {cỡ} byte (cần ≥ {n})"
    if loai == "moi_hon_phieu":
        m_tep = os.path.getmtime(p)
        ok = m_tep >= moc_phieu
        return ("ĐẠT" if ok else "TRƯỢT"), f"{rel}: sửa {'sau' if ok else 'TRƯỚC'} lúc ghi brief (lệch {m_tep - moc_phieu:+.0f} s)"
    van = doc_tep(p)
    if loai == "so_dong":
        k = len([x for x in van.splitlines() if x.strip()])
        ok = {"=": k == n, ">=": k >= n, "<=": k <= n}[phep]
        return ("ĐẠT" if ok else "TRƯỢT"), f"{rel}: {k} dòng có chữ (cần {phep} {n})"
    if loai == "so_chu":
        k = len(re.findall(r"\S+", van))
        ok = {"=": k == n, ">=": k >= n, "<=": k <= n}[phep]
        return ("ĐẠT" if ok else "TRƯỢT"), f"{rel}: {k} chữ (cần {phep} {n})"
    if loai in ("co_chu", "khong_co_chu"):
        # co_chu: so trên bản chuẩn (NFKC, bỏ in đậm…) · khong_co_chu: thêm hashtag viết liền (vòng 5 kênh 1)
        if loai == "co_chu":
            thay = ban_so(chuoi) in ban_so(van)
            return ("ĐẠT" if thay else "TRƯỢT"), f"{rel}: {'có' if thay else 'không có'} chuỗi '{chuoi}'"
        # vòng 6 kênh 1: chữ cấm chỉ nằm trong câu phủ định / từ chối / khuyên hỏi bác sĩ ⇒ CẦN MẮT (người duyệt đọc), không TRƯỢT
        kl = khong_lam_ho_so(doc_ho_so(os.path.join(goc, HO_SO))) if os.path.isfile(os.path.join(goc, HO_SO)) else []
        van_doc = chu_html(van) if p.lower().endswith((".html", ".htm")) else van
        lop = phan_loai_chu_cam(van_doc, chuoi, kl) or (phan_loai_chu_cam(van, chuoi, kl) if van_doc != van else None)
        if lop == "xem":
            return "CẦN MẮT", (f"{rel}: có '{chuoi}' nhưng chỉ trong câu phủ định / từ chối / khuyên hỏi bác sĩ — người duyệt đọc "
                               "lại câu đó (máy không chặn câu thật thà, cũng không tự tha câu lách)")
        return ("TRƯỢT" if lop else "ĐẠT"), f"{rel}: {'có' if lop else 'không có'} chuỗi '{chuoi}'"
    if loai == "khong_co_khuon":
        sot = sorted({"{{%s}}" % t for t in RE_KHUON.findall(van) if t not in KHUON_CHO_PHEP})
        return (("TRƯỢT", f"{rel}: còn chữ khuôn chưa điền {' '.join(sot)}") if sot
                else ("ĐẠT", f"{rel}: không sót chữ khuôn" + (f" (được giữ: {', '.join(sorted(KHUON_CHO_PHEP))})" if KHUON_CHO_PHEP else "")))
    return "HỎNG", f"loại điều kiện lạ: {loai}"


def kiem_dieu_kien(loai, gia_tri, dau_ra, goc, moc_phieu, cua_phong):
    """Bọc kiem_mot: mở mẫu (*, **) + điều kiện nhóm ty_le_co_link + dòng hồ sơ (BH7)."""
    if loai == "_khong_ap":
        return "KHÔNG ÁP", gia_tri
    if loai == "_hong":
        return "HỎNG", gia_tri
    if loai == "san_kiem":
        return dong_san(DK_PHIEU)
    if loai == "quy_uoc_ten":
        return dong_quy_uoc(dau_ra, NGOAI_QUY_UOC)
    if loai == "ngoai_quy_uoc":
        return "KHÔNG ÁP", f"brief khai ngoài quy ước tên: {gia_tri}"
    if loai == "chi_mot_phan":
        return "KHÔNG ÁP", f"brief khai đầu ra chỉ nói một phần hồ sơ (điều kiện phòng `@bo_neu: chi_mot_phan` bỏ): {gia_tri}"
    if loai == "phong_tat":
        tat = ds_o(doc_ho_so(os.path.join(goc, HO_SO)).get("phong_tat"))
        if PHONG_PHIEU in tat:
            return "TRƯỢT", (f"phòng {PHONG_PHIEU} đang TẮT (ô phong_tat của {HO_SO}: {' · '.join(tat)}) — người mua đã gật tắt phòng này "
                             "ở Phòng Khởi Tạo; muốn dùng lại thì /khoi-tao đề xuất bật, người mua gật, rồi mới giao")
        return "ĐẠT", f"phòng {PHONG_PHIEU} không nằm trong ô phong_tat"
    if loai == "phieu_chep_ho_so":
        p_hs = os.path.join(goc, gia_tri)
        o = doc_ho_so(p_hs)
        thieu = phieu_thieu_o(PHIEU_TEXT, o)
        dien_sau = o_dien_sau_viec(thieu, PHIEU_TEXT, p_hs, dau_ra)
        if thieu and dien_sau and len(dien_sau) == len(thieu):
            return "ĐẠT", (f"brief chép đủ ô hồ sơ lúc giao; {len(dien_sau)} ô điền SAU khi việc đã xong ({', '.join(dien_sau)}) "
                           "⇒ không bắt làm lại bước cũ (lần giao sau AI Agent điều phối chép thêm các ô này)")
        if thieu:
            return "TRƯỢT", (f"brief chưa chép {len(thieu)} ô hồ sơ: {', '.join(thieu)} — AI Agent điều phối chép nguyên dòng "
                             f"`- khoá: giá trị` từ {gia_tri} vào brief (skill /giao-viec bước 2), rồi giao lại; AI Agent chuyên môn không sửa brief. "
                             "Dòng cần chép: " + " ¦ ".join(f"- {k}: {o[k]}" for k in thieu))
        return "ĐẠT", f"brief đã chép đủ ô hồ sơ AI Agent chuyên môn cần ({sum(1 for k in O_CHEP_PHIEU if k in o)} ô)"
    if loai == "ho_so_du":
        p = os.path.join(goc, gia_tri)
        thieu = o_chua_dien(o_cua_phong(doc_ho_so(p), phan_ho_so(p), PHONG_PHIEU))
        if thieu:
            if any(k == "la_ho_so_mau" for k, _ in thieu):
                return "TRƯỢT", (f"{gia_tri}: còn là HỒ SƠ MẪU (doanh nghiệp hư cấu, ô la_ho_so_mau: có) — sửa từng ô thành thật, "
                                 "rồi xoá dòng la_ho_so_mau. Bài viết trên hồ sơ mẫu là kể chuyện bịa như chuyện thật")
            return "TRƯỢT", (f"{gia_tri}: {len(thieu)} ô chưa điền — " + " · ".join(f"{k} ({', '.join('{{%s}}' % t for t in ts)})" for k, ts in thieu)
                             + " ⇒ điền hồ sơ trước khi giao bài")
        if chay_thu(doc_ho_so(p)):
            return "ĐẠT", f"{gia_tri}: đủ ô · ⚠️ HỒ SƠ CHẠY THỬ (doanh nghiệp hư cấu — bài chỉ để đo, ⛔ đăng)"
        return "ĐẠT", f"{gia_tri}: đủ ô"
    if loai == "ty_le_co_link":
        m = re.match(r"(.+?)\s*(>=|<=|=)\s*(\d+)\s*%?(?:\s+khi_toi_thieu\s+(\d+))?$", gia_tri)
        if not m:
            return "HỎNG", f"cú pháp sai, cần '<mẫu> <= N [khi_toi_thieu K]': {gia_tri}"
        tep = mo_mau(m.group(1), dau_ra)
        if not tep:
            return ("KHÔNG ÁP" if cua_phong else "TRƯỢT"), f"không file nào khớp '{m.group(1)}'"
        if m.group(4) and len(tep) < int(m.group(4)):
            return "KHÔNG ÁP", f"{len(tep)} file khớp < {m.group(4)} — tỷ lệ chỉ đo trên một đợt đủ lớn"
        co = [t for t in tep if RE_LINK.search(doc_tep(os.path.join(dau_ra, t)))]
        tl, phep, n = 100.0 * len(co) / len(tep), m.group(2), int(m.group(3))
        ok = {"=": tl == n, ">=": tl >= n, "<=": tl <= n}[phep]
        return ("ĐẠT" if ok else "TRƯỢT"), f"{len(co)}/{len(tep)} file có link = {tl:.0f}% (cần {phep} {n}%)"
    if loai in ("mat", "lenh"):
        return kiem_mot(loai, gia_tri, dau_ra, goc, moc_phieu)
    tep, ghep = tach_tep(loai, gia_tri)
    if not MAU_KY_TU.search(tep):
        return kiem_mot(loai, gia_tri, dau_ra, goc, moc_phieu)
    ds = mo_mau(tep, dau_ra)
    if not ds:
        return ("KHÔNG ÁP" if cua_phong else "TRƯỢT"), f"không file nào khớp '{tep}'"
    kq = [(t,) + kiem_mot(loai, ghep(t), dau_ra, goc, moc_phieu) for t in ds]
    xau = [x for x in kq if x[1] != "ĐẠT"]
    if not xau:
        return "ĐẠT", f"{len(ds)}/{len(ds)} file khớp '{tep}' đạt"
    loai_xau = "HỎNG" if any(x[1] == "HỎNG" for x in xau) else "TRƯỢT"
    return loai_xau, f"{len(xau)}/{len(ds)} file trượt — " + " · ".join(x[2] for x in xau[:3])


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="Code chấm theo mục KIỂM của brief (không đọc báo cáo tự khai của AI Agent chuyên môn)")
    ap.add_argument("phieu")
    ap.add_argument("dau_ra", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--truoc-giao", action="store_true", help="kiểm brief + hồ sơ TRƯỚC khi giao cho AI Agent chuyên môn (không cần đầu ra)")
    ap.add_argument("--luu", metavar="_tam/<tệp>", help="chép bản in vào tệp trong _tam/ của gốc khung (thay cho `> _tam/…`)")
    a = ap.parse_args()
    if not a.dau_ra and not a.truoc_giao:
        ap.error("thiếu <thư mục đầu ra> (hoặc thêm --truoc-giao để kiểm brief trước khi giao)")
    if a.luu:
        return chay_co_luu(a)
    return chay(a)


class _Chep:
    """Ghi ra màn hình và vào tệp cùng lúc (--luu)."""
    def __init__(self, *luong):
        self.luong = luong

    def write(self, s):
        for x in self.luong:
            x.write(s)
        return len(s)

    def flush(self):
        for x in self.luong:
            x.flush()


def dich_luu(luu, goc):
    """Đường tuyệt đối của tệp --luu nếu nằm trong <gốc>/_tam/ (không `..`, không thoát ra qua liên kết), không thì None."""
    if not goc or ".." in luu.replace("\\", "/").split("/"):
        return None
    tam = os.path.realpath(os.path.join(goc, "_tam"))
    p = os.path.realpath(luu if os.path.isabs(luu) else os.path.join(os.getcwd(), luu))
    cha, t = os.path.normcase(os.path.dirname(p)), os.path.normcase(tam)
    if (cha == t or cha.startswith(t + os.sep)) and os.path.basename(p).lower() != "phieu.md" and not os.path.isdir(p):
        return p
    return None


def chay_co_luu(a):
    goc = tim_goc(os.path.dirname(os.path.abspath(a.phieu))) or tim_goc(os.getcwd())
    p = dich_luu(a.luu, goc)
    if not p:
        print(f"HỎNG: --luu chỉ ghi vào một tệp trong `_tam/` của gốc khung (vd `--luu _tam/kq.txt`), không ghi {a.luu}")
        return 2
    os.makedirs(os.path.dirname(p), exist_ok=True)
    cu = sys.stdout
    with open(p, "w", encoding="utf-8", newline="") as f:  # ghi: --luu chỉ nhận tệp trong `_tam/` của gốc khung (dich_luu)
        sys.stdout = _Chep(cu, f)
        try:
            ma = chay(a)
        finally:
            sys.stdout = cu
    print(f"(đã chép bản in vào {os.path.relpath(p, goc).replace(os.sep, '/')})")
    return ma


def chay(a):
    goc = tim_goc(os.path.dirname(os.path.abspath(a.phieu))) or tim_goc(os.getcwd())
    if not goc:
        print("HỎNG: không dò được gốc khung (thư mục có AGENTS.md + dieu-phoi/)")
        return 2
    if not os.path.isfile(a.phieu):
        print(f"HỎNG: không có brief {a.phieu}")
        return 2
    dau_ra = os.path.abspath(a.dau_ra or os.path.join(os.path.dirname(os.path.abspath(a.phieu)), "ra"))
    ghi_ra = ""
    if (os.path.basename(os.path.normpath(dau_ra)).lower() != "ra" and os.path.isfile(os.path.join(dau_ra, "PHIEU.md"))
            and os.path.isdir(os.path.join(dau_ra, "ra"))):
        dau_ra = os.path.join(dau_ra, "ra")      # BH7b: đưa nhầm thư mục việc => dùng <MÃ>/ra
        ghi_ra = " (đầu ra đưa thư mục việc ⇒ máy dùng ra/ bên trong)"
    phieu_text = doc_tep(a.phieu)
    global PHIEU_TEXT
    PHIEU_TEXT = phieu_text
    dk = doc_muc_kiem(phieu_text)
    if dk is None:
        print("HỎNG: brief không có mục '## KIỂM' — code chấm không có gì để chấm (sửa brief theo `MAU-PHIEU.md`)")
        return 2
    if not dk:
        print("HỎNG: mục '## KIỂM' rỗng")
        return 2
    moc_phieu = os.path.getmtime(a.phieu)
    global DK_PHIEU
    DK_PHIEU = dk
    ds_dk = [("sàn", "san_kiem", "phiếu", "MAU-PHIEU.md mục KIỂM — sàn 4 nhóm")] + [("phiếu",) + x for x in dk]
    phong = doc_phong(phieu_text)
    ghi_phong = "không ghi phòng => chỉ mục KIỂM của brief"
    global KHUON_CHO_PHEP, PHONG_PHIEU, O_CHEP_PHIEU, QUY_UOC, NGOAI_QUY_UOC
    NGOAI_QUY_UOC = " · ".join(gt for loai, gt, _ in dk if loai == "ngoai_quy_uoc")
    QUY_UOC = None
    MAY_SINH[:] = []
    KHUON_CHO_PHEP = set(KHUNG_CHUNG)
    PHONG_PHIEU = phong
    o = None
    if phong:
        thu_muc_phong = os.path.join(goc, "phong", phong)
        kc = os.path.join(thu_muc_phong, "KIEM-CHUNG.md")
        if not os.path.isdir(thu_muc_phong):
            print(f"HỎNG: brief ghi phòng '{phong}' nhưng không có thư mục phong/{phong}/ (sai tên phòng?)")
            return 2
        p_hs = os.path.join(goc, HO_SO)
        rel_hs = HO_SO
        co_hs = os.path.isfile(p_hs)
        dkc = (doc_muc_kiem(doc_tep(kc)) or []) if os.path.isfile(kc) else []
        khai = [gt for loai, gt, _ in dkc if loai == "ho_so"]          # BH9: phòng khai dùng hồ sơ + ô phiếu phải chép
        dkc = [x for x in dkc if x[0] != "ho_so"]
        if co_hs and ds_o(doc_ho_so(p_hs).get("phong_tat")):
            ds_dk.append(("hồ sơ", "phong_tat", rel_hs, "Phòng Khởi Tạo — phòng người mua đã gật tắt"))
        if khai and co_hs:
            o = o_cua_phong(doc_ho_so(p_hs), phan_ho_so(p_hs), phong)
            O_CHEP_PHIEU = [x.strip() for x in " · ".join(khai).split(" · ") if x.strip()] + ["chay_thu"]
        elif khai:
            ds_dk.append(("hồ sơ", "_hong", f"phong/{phong}/KIEM-CHUNG.md khai `ho_so:` nhưng không có {HO_SO} ở gốc khung", ""))
        KHUON_CHO_PHEP = khuon_cho_phep(o)
        if o is not None:
            ds_dk.append(("hồ sơ", "ho_so_du", rel_hs, "hồ sơ doanh nghiệp — mọi ô chung + ô riêng của phòng phải điền"))
            ds_dk.append(("hồ sơ", "phieu_chep_ho_so", rel_hs, "skill /giao-viec bước 2 — brief chép ô hồ sơ AI Agent chuyên môn cần"))
        if os.path.isfile(kc):
            QUY_UOC = doc_quy_uoc(doc_tep(kc))
            MAY_SINH[:] = doc_may_sinh(doc_tep(kc))
            if QUY_UOC:   # BH14: phòng có quy ước tên ⇒ đầu ra lệch tên là TRƯỢT, không im lặng
                ds_dk.append(("phòng", "quy_uoc_ten", f"phong/{phong}/KIEM-CHUNG.md", "dòng 'Quy ước tên' đầu KIEM-CHUNG.md"))
            for loai, gt, ng in dkc:
                ds_dk += [("phòng",) + x for x in mo_tham_ho_so(loai, gt, ng, o, HO_SO)]
            ghi_phong = f"phòng {phong}: + {len(dkc)} điều kiện từ phong/{phong}/KIEM-CHUNG.md"
            if o is not None:
                ghi_phong += f" (mở theo {HO_SO})"
        else:
            ghi_phong = f"phòng {phong}: chưa có KIEM-CHUNG.md"
    thu = o is not None and chay_thu(o) if phong else False
    dau_thu = " · ⚠️ HỒ SƠ CHẠY THỬ" if thu else ""
    if a.truoc_giao:
        return truoc_giao(a, goc, ds_dk, ghi_phong, dau_thu)
    kq = [(loai, gt) + kiem_dieu_kien(loai, gt, dau_ra, goc, moc_phieu, cua == "phòng") + (ng, cua)
          for cua, loai, gt, ng in ds_dk]
    dem = {k: sum(1 for x in kq if x[2] == k) for k in ("ĐẠT", "TRƯỢT", "CẦN MẮT", "HỎNG", "KHÔNG ÁP")}
    if dem["HỎNG"]:
        ket = "KHÔNG KIỂM ĐƯỢC"
    elif dem["TRƯỢT"] or not dem["ĐẠT"]:
        ket = "KHÔNG ĐẠT"
    else:
        ket = "ĐẠT" + (" (máy) — còn mục CẦN MẮT" if dem["CẦN MẮT"] else "")
    if a.json:
        print(json.dumps({"phieu": a.phieu, "dau_ra": dau_ra, "phong": phong, "ket_luan": ket, "dem": dem, "ho_so_chay_thu": thu,
                          "chi_tiet": [{"cua": c, "loai": l, "dieu_kien": g, "ket_qua": r, "bang_chung": b, "nguon": ng}
                                       for l, g, r, b, ng, c in kq]},
                         ensure_ascii=False, indent=1))
    else:
        print(f"Brief: {os.path.relpath(a.phieu, goc)} · đầu ra: {os.path.relpath(dau_ra, goc)}{ghi_ra} · {ghi_phong}{dau_thu}")
        print("| # | Của | Điều kiện | Kết quả | Bằng chứng |\n|---|---|---|---|---|")
        for i, (l, g, r, b, ng, c) in enumerate(kq, 1):
            luat = (" · luật: " + ng) if ng and r not in ("ĐẠT", "KHÔNG ÁP") else ""
            print(f"| {i} | {c} | {l}: {g} | {r} | {b}{luat} |")
        khong_ap = f" · không áp {dem['KHÔNG ÁP']}" if dem["KHÔNG ÁP"] else ""
        print(f"\nKẾT LUẬN MÁY: {ket} · đạt {dem['ĐẠT']} · trượt {dem['TRƯỢT']} · cần mắt {dem['CẦN MẮT']} · hỏng {dem['HỎNG']}{khong_ap}{dau_thu}")
    return 0 if ket.startswith("ĐẠT") else (2 if dem["HỎNG"] else 1)


def truoc_giao(a, goc, ds_dk, ghi_phong, dau_thu):
    """--truoc-giao: chỉ kiểm thứ có trước khi thợ làm — cú pháp KIỂM, hồ sơ, phiếu chép hồ sơ. -> mã thoát."""
    dong = []
    for cua, loai, gt, ng in ds_dk:
        if loai == "quy_uoc_ten":
            continue   # BH14: xét riêng ở dưới (cần danh sách co_file của phiếu)
        if loai in ("ho_so_du", "phieu_chep_ho_so", "san_kiem", "phong_tat"):
            r, b = kiem_dieu_kien(loai, gt, "", goc, 0, False)
        elif loai == "_hong":
            r, b = "HỎNG", gt
        elif loai not in LOAI_BIET and not loai.startswith("_"):
            r, b = "HỎNG", f"loại điều kiện lạ '{loai}' (xem cú pháp trong MAU-PHIEU.md mục KIỂM)"
        else:
            continue
        dong.append((cua, loai, gt, r, b))
    print(f"KIỂM TRƯỚC KHI GIAO · Brief: {os.path.relpath(a.phieu, goc)} · {ghi_phong}{dau_thu}")
    for cua, loai, gt, r, b in dong:
        if r != "ĐẠT":
            print(f"- {r} · {cua} · {loai}: {gt} — {b}")
    # BH13b → BH14: tên tệp phiếu đòi lệch quy ước tên của phòng (vd `bai-fb.md` ≠ `bai-fb-*.md`) ⇒ điều kiện phòng sẽ KHÔNG ÁP
    # âm thầm ⇒ thợ làm lại cả vòng. Trước là ⚠️ cảnh báo (BH13b v7 vẫn giao); nay TRƯỢT trước khi giao.
    for cua, loai, gt, _n in ds_dk:
        if loai == "quy_uoc_ten":
            tep = [gt2.split()[0] for c2, l2, gt2, _ in ds_dk if c2 == "phiếu" and l2 == "co_file" and gt2.split()]
            r, b = dong_quy_uoc("", NGOAI_QUY_UOC, truoc_giao=True, tep_phieu=tep)
            dong.append((cua, loai, gt, r, b))
            if r != "ĐẠT":
                print(f"- {r} · {cua} · quy ước tên — {b}")
    # BH15 v4: phiếu Phễu đặt `khong_co_chu: tri-thuc-xem.txt ~ <chữ cấm>` — tệp MÁY SINH có sẵn dòng lời dặn "Chữ cấm: …"
    # liệt kê chính chữ đó ⇒ chắc chắn trượt, thợ không được sửa tay ⇒ giao lại. Chặn trước khi giao.
    for cua, loai, gt, _n in ds_dk:
        if cua == "phiếu" and loai == "khong_co_chu" and "~" in gt and MAY_SINH:
            tep, chu = (x.strip() for x in gt.split("~", 1))
            hs = doc_ho_so(os.path.join(goc, HO_SO)) if os.path.isfile(os.path.join(goc, HO_SO)) else {}
            cam = {x.lower() for k in ("chu_cam_rieng", "chu_cam_nganh", "xung_ho_cam") for x in ds_o(hs.get(k))}
            if chu.lower() in cam and any(fnmatch.fnmatch(os.path.basename(tep), m) or fnmatch.fnmatch(m, os.path.basename(tep)) for m in MAY_SINH):
                r, b = "TRƯỢT", (f"`{tep}` là tệp MÁY SINH của phòng (AI Agent chuyên môn ⛔ sửa tay; nó có thể mang dòng lời dặn liệt kê chính chữ cấm) — "
                                 "bỏ dòng khong_co_chu này, máy của phòng đã chấm nội dung tệp đó")
                dong.append((cua, loai, gt, r, b))
                print(f"- {r} · {cua} · {loai}: {gt} — {b}")
    hong = any(r == "HỎNG" for *_, r, _b in dong)
    truot = any(r == "TRƯỢT" for *_, r, _b in dong)
    if hong:
        print("KẾT LUẬN: BRIEF HỎNG — sửa brief rồi kiểm lại, chưa giao")
        return 2
    if truot:
        print("KẾT LUẬN: CHƯA GIAO ĐƯỢC — sửa brief/hồ sơ theo dòng trên rồi kiểm lại")
        return 1
    print(f"KẾT LUẬN: BRIEF GIAO ĐƯỢC ({len(ds_dk)} điều kiện){dau_thu}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

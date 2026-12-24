#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""so_do.py — SƠ ĐỒ HỆ THỐNG TỰ SINH (vòng 3 · G3): bản đồ phòng đang bật + quy trình chạy được, xuất Mermaid.

Đọc từ khung THẬT, không vẽ tay:
  - phòng = thư mục `phong/<x>/` có AGENTS.md hoặc so.md (tên hiển thị lấy từ sinh_bang.TEN_PHONG);
  - phòng tắt = ô `phong_tat` của HO-SO-DOANH-NGHIEP.md (đúng như kiem_phieu đọc);
  - quy trình = `dieu-phoi/quy-trinh/*.json` (đúng tệp chay_quy_trinh.py chạy): mỗi chặng một mũi tên phòng gửi → phòng nhận;
    quy trình có chặng rơi vào phòng tắt / phòng gói không có ⇒ KHÔNG chạy được ⇒ mũi tên đứt nét + lý do ở bảng dưới.

Lệnh (chạy từ đâu cũng được; gốc khung tự dò từ chỗ đặt script, hoặc --goc):
  py -B dieu-phoi/bang-dieu-khien/so_do.py                 in khối Mermaid (dán vào README/landing)
  py -B dieu-phoi/bang-dieu-khien/so_do.py --md            in cả phần Markdown: khối ```mermaid + bảng quy trình
  py -B dieu-phoi/bang-dieu-khien/so_do.py --ghi [P]       ghi phần Markdown vào P (mặc định dieu-phoi/bang-dieu-khien/SO-DO.md)
  py -B dieu-phoi/bang-dieu-khien/so_do.py --kiem [P]      so P với bản sinh lại từ khung: lệch ⇒ mã 1 (sơ đồ cũ, ai đó vẽ tay
                                                            hoặc khung/hồ sơ đã đổi) — chạy lại --ghi
Cũng gọi được qua bảng điều khiển: `py dieu-phoi/bang-dieu-khien/sinh_bang.py --so-do`.
Chỉ thư viện chuẩn. Mã thoát: 0 = xong / khớp · 1 = --kiem lệch · 2 = hỏng (không có khung, quy trình JSON hỏng).
Hiển thị trên GitHub: `flowchart LR`, id nút chỉ chữ không dấu, nhãn trong ngoặc kép, không dùng ký tự Mermaid dễ vỡ
(ngoặc kép, #, ;, ngoặc vuông/nhọn trong nhãn đã được thay).
"""
import argparse
import glob
import json
import os
import re
import sys
import sys as _sys_utf8  # (vòng 8 · BH24 B2) mở Claude Code không qua MO.bat ⇒ cửa sổ cp1252 ⇒ in tiếng Việt chết
for _s in (_sys_utf8.stdout, _sys_utf8.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.dont_write_bytecode = True
DIR = os.path.dirname(os.path.abspath(__file__))
SO_DO_MD = "dieu-phoi/bang-dieu-khien/SO-DO.md"
HO_SO = "HO-SO-DOANH-NGHIEP.md"
DAU = "<!-- MÁY SINH: dieu-phoi/bang-dieu-khien/so_do.py --ghi — ⛔ sửa tay (sửa tay thì --kiem báo lệch) -->"
TEN_DU_PHONG = {"web": "Web", "seo-geo": "SEO/GEO", "video": "Video", "youtube": "YouTube", "noi-dung-social": "Nội dung & Social",
                "pheu": "Phễu", "khach-hang": "Khách hàng", "khoi-tao": "Khởi Tạo", "van-phong": "Văn phòng"}


def la_goc(c):
    return os.path.isfile(os.path.join(c, "AGENTS.md")) and os.path.isdir(os.path.join(c, "dieu-phoi"))


def do_goc():
    c = DIR
    while True:
        if la_goc(c):
            return c
        cha = os.path.dirname(c)
        if cha == c:
            return None
        c = cha


def ten_phong():
    """Tên hiển thị từ sinh_bang.TEN_PHONG (một nguồn), bỏ biểu tượng đầu; thiếu sinh_bang ⇒ bảng dự phòng."""
    try:
        sys.path.insert(0, DIR)
        import sinh_bang  # noqa: E402
        return {k: re.sub(r"^[^\wÀ-ỹ]+", "", t).strip() for k, t in sinh_bang.TEN_PHONG}
    except Exception:
        return dict(TEN_DU_PHONG)


def doc_o(goc, khoa):
    p = os.path.join(goc, HO_SO)
    if not os.path.isfile(p):
        return None
    for ln in open(p, encoding="utf-8").read().splitlines():
        m = re.match(r"^-\s*([a-z0-9_]+)\s*:\s*(.*?)\s*$", ln)
        if m and m.group(1) == khoa:
            return m.group(2).strip().strip("`")
    return None


def ds_tat(goc):
    v = (doc_o(goc, "phong_tat") or "").strip()
    if v.lower() in ("", "không", "chưa có", "chưa", "-", "—") or "{{" in v:
        return []
    return [x.strip() for x in v.split(" · ") if x.strip()]


def ds_phong(goc):
    d = os.path.join(goc, "phong")
    if not os.path.isdir(d):
        return []
    thu_tu = list(TEN_DU_PHONG)
    co = [x for x in os.listdir(d) if not x.startswith(("_", ".")) and os.path.isdir(os.path.join(d, x))
          and (os.path.isfile(os.path.join(d, x, "AGENTS.md")) or os.path.isfile(os.path.join(d, x, "so.md")))]
    return sorted(co, key=lambda x: (thu_tu.index(x) if x in thu_tu else 99, x))


def ma_qt(qt):
    return "".join(w[0] for w in re.findall(r"[a-z0-9]+", qt["ten"])).upper()


def ds_qt(goc):
    ra = []
    for p in sorted(glob.glob(os.path.join(goc, "dieu-phoi", "quy-trinh", "*.json"))):
        with open(p, encoding="utf-8") as f:
            qt = json.load(f)
        if not isinstance(qt, dict) or not isinstance(qt.get("chang"), list) or "ten" not in qt:
            raise ValueError(f"{os.path.relpath(p, goc)} không phải quy trình (thiếu ten / chang)")
        ra.append(qt)
    return ra


def chay_duoc(qt, co, tat):
    for c in qt["chang"]:
        for p in (c["phong"], c.get("nhan")):
            if not p or p == "dieu-phoi":
                continue
            if p not in co:
                return False, f"chặng {c['so']}: gói không có phòng {p}"
            if p in tat:
                return False, f"chặng {c['so']}: phòng {p} đã tắt (ô phong_tat)"
    return True, ""


def nhan(s):
    """Nhãn an toàn cho Mermaid trên GitHub."""
    s = re.sub(r"[\"#;\[\]<>{}|`]", " ", str(s))
    return re.sub(r"\s+", " ", s).strip()


def id_nut(k):
    return "P_" + re.sub(r"[^A-Za-z0-9]", "_", k)


def sinh(goc):
    """-> (mermaid, bảng_md, tóm_tắt dict)"""
    ten = ten_phong()
    co, tat = ds_phong(goc), ds_tat(goc)
    tat_co = [p for p in tat if p in co]
    tat_la = [p for p in tat if p not in co]
    bat = [p for p in co if p not in tat]
    qts = ds_qt(goc)
    L = ["flowchart LR"]
    L.append('  CHU(["Chủ shop"]) -->|"việc, câu hỏi"| DP["AI Agent điều phối"]')
    ghi_hs = "Hồ sơ doanh nghiệp" + (f"<br/>tắt: {nhan(', '.join(tat_co))}" if tat_co else "<br/>không tắt phòng nào")
    L.append(f'  HS[("{ghi_hs}")] -.->|"luật, ô hồ sơ"| DP')
    L.append(f'  subgraph BAT["Phòng đang bật: {len(bat)}"]')
    L.append("    direction TB")
    for p in bat:
        L.append(f'    {id_nut(p)}["{nhan(ten.get(p, p))}"]')
    L.append("  end")
    if tat_co:
        L.append(f'  subgraph TAT["Phòng đã tắt: {len(tat_co)}"]')
        for p in tat_co:
            L.append(f'    {id_nut(p)}["{nhan(ten.get(p, p))} - tắt"]')
        L.append("  end")
    L.append('  DP -->|"phiếu giao việc"| BAT')
    bang = []
    for qt in qts:
        duoc, ly_do = chay_duoc(qt, co, tat)
        ma = ma_qt(qt)
        for c in qt["chang"]:
            a = id_nut(c["phong"]) if c["phong"] in co else None
            b = "DP" if c.get("nhan") == "dieu-phoi" else (id_nut(c["nhan"]) if c.get("nhan") in co else None)
            if not a or not b:
                continue
            mui = "-->" if duoc else "-.->"
            L.append(f'  {a} {mui}|"{ma} {c["so"]}: {nhan(c.get("ten", ""))[:40]}"| {b}')
        bang.append((ma, qt.get("tieu_de") or qt["ten"], len(qt["chang"]),
                     " → ".join([c["phong"] for c in qt["chang"]] + [qt["chang"][-1].get("nhan", "")]),
                     "chạy được" if duoc else f"KHÔNG — {ly_do}", qt["ten"]))
    L.append("  classDef tat fill:#eeeeee,stroke:#999999,stroke-dasharray: 4 3,color:#777777")
    if tat_co:
        L.append("  class " + ",".join(id_nut(p) for p in tat_co) + " tat")
    mm = "\n".join(L)
    md = ["| Mã | Quy trình | Chặng | Đường đi | Trạng thái | Lệnh chạy |", "|---|---|---|---|---|---|"]
    for ma, td, n, duong, tt, t in bang:
        md.append(f"| {ma} | {td} | {n} | {duong} | {tt} | `py -B dieu-phoi/quy-trinh/chay_quy_trinh.py {t}` |")
    tom = {"phong": len(co), "bat": bat, "tat": tat_co, "tat_khong_co": tat_la,
           "quy_trinh": len(qts), "chay_duoc": sum(1 for x in bang if x[4] == "chạy được")}
    return mm, "\n".join(md), tom


def phan_md(goc):
    mm, bang, tom = sinh(goc)
    L = [DAU, "", "## Sơ đồ hệ thống (máy sinh)", "",
         f"{tom['phong']} phòng trong gói · {len(tom['bat'])} đang bật"
         + (f" · tắt: {', '.join(tom['tat'])}" if tom["tat"] else "")
         + f" · {tom['chay_duoc']}/{tom['quy_trinh']} quy trình liên phòng chạy được. "
         "Mũi tên liền = quy trình chạy được; đứt nét = không chạy được (lý do ở bảng).", "",
         "```mermaid", mm, "```", "",
         bang if tom["quy_trinh"] else "Gói này chưa có quy trình liên phòng (`dieu-phoi/quy-trinh/*.json`) — mỗi việc là một phiếu một phòng.", ""]
    if tom["tat_khong_co"]:
        L.append(f"⚠️ Ô phong_tat ghi phòng gói không có: {', '.join(tom['tat_khong_co'])} (sửa ô hồ sơ).")
        L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sơ đồ hệ thống tự sinh (Mermaid) từ khung + hồ sơ thật")
    ap.add_argument("--goc")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--md", action="store_true")
    g.add_argument("--ghi", nargs="?", const=SO_DO_MD)
    g.add_argument("--kiem", nargs="?", const=SO_DO_MD)
    a = ap.parse_args(argv)
    goc = os.path.abspath(a.goc) if a.goc else do_goc()
    if not goc or not la_goc(goc):
        print("HỎNG: không tìm thấy gốc khung (thư mục có AGENTS.md + dieu-phoi/) — dùng --goc")
        return 2
    try:
        if a.ghi or a.kiem:
            moi = phan_md(goc)
        elif a.md:
            print(phan_md(goc))
            return 0
        else:
            print(sinh(goc)[0])
            return 0
    except (ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"HỎNG: {e}")
        return 2
    p = a.ghi or a.kiem
    p = p if os.path.isabs(p) else os.path.join(goc, p)
    if a.ghi:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        # ghi: chỉ khi gọi thẳng `so_do.py --ghi` (người làm khung) — máy này không có quyền cho sẵn; sinh_bang chỉ nạp hàm sinh()
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(moi)
        print(f"ĐÃ GHI: {os.path.relpath(p, goc)}")
        return 0
    if not os.path.isfile(p):
        print(f"TRƯỢT: chưa có {os.path.relpath(p, goc)} — chạy --ghi")
        return 1
    cu = open(p, encoding="utf-8").read().replace("\r\n", "\n")
    if cu == moi:
        print(f"KHỚP: {os.path.relpath(p, goc)} đúng với khung + hồ sơ hiện tại")
        return 0
    lech = [x for x in moi.splitlines() if x not in cu.splitlines()][:5]
    print(f"TRƯỢT: {os.path.relpath(p, goc)} lệch bản sinh lại (sửa tay, hoặc phòng/hồ sơ/quy trình đã đổi) — chạy --ghi. "
          "Dòng mới chưa có trong tệp: " + " ¦ ".join(lech))
    return 1


if __name__ == "__main__":
    sys.exit(main())

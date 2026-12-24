#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""quyen.py — quyền dựng sẵn trong `.claude/settings.json`: hết cảnh "Allow Claude to use PowerShell?" hỏi lặp,
mà KHÔNG mở quyền ngoài đúng các máy kiểm của khung (vòng 7 kênh 2 · 14/12/2026).

Vì sao: người mua than "mỗi lần chạy máy cứ hỏi allow claude to use powershell? hỏi rất nhiều lần" (nghiên cứu nỗi đau người mua). Trước vòng này `settings.json` chỉ cho sẵn 13 máy; tài liệu của khung
bảo AI gõ ~45 máy khác nhau ⇒ mỗi máy lạ là một lần hỏi.

Máy làm gì:
  1. Dò mọi lệnh `py -B <đường dẫn>.py` trong tài liệu khung (.md, .json: skill, agent, AGENTS, NAP-PHONG, quy trình…).
     Chỉ nhận đường dẫn tính từ gốc khung và tệp có thật — đó là "lệnh khung bảo AI gõ".
  2. Mỗi máy ⇒ 4 luật cho đúng MỘT tệp: `Bash(py -B <p>)`, `Bash(py -B <p> *)`, `PowerShell(py -B <p>)`, `PowerShell(py -B <p> *)`.
     ⛔ Luật rộng hơn một tệp (`py *`, `py -B *`, `Bash`, `PowerShell` trơn, ký tự đại diện giữa đường dẫn).
  3. Máy gọi mạng (urllib.request, http.client, requests, socket) phải được xếp tay ở bảng MANG dưới đây — có lý do; máy gọi
     dịch vụ TRẢ TIỀN hay đẩy gì lên mạng ⇒ KHÔNG cho sẵn (để Claude Code hỏi: cổng người số 1 "tiền").
  4. Sửa tệp cho sẵn: CHỈ trong `dieu-phoi/giao-viec/**` (phiếu + đầu ra thợ — BH24: 95 lần hỏi Edit/Write một lượt Dựng
     thương hiệu), và chỉ khi ba khoá cùng có (thiếu một ⇒ KIỂM báo lỗi):
       a. `kiem_phieu.py` có KHOA_LENH: dòng `lenh:` chỉ chạy `py -B <máy .py có sẵn trong khung>`, không qua shell, máy
          không nằm trong thư mục phiếu (trước vòng 8: AI sửa PHIEU.md + gọi kiem_phieu = chạy được BẤT KỲ lệnh nào);
          `chay_quy_trinh.py` (máy chuẩn bị, LENH.txt thợ mô phỏng) dùng cùng khoá đó;
       b. mục `ask` của settings giữ HỎI khi ghi tệp Python vào đó (`*.py` `*.pyw` `*.pyc` `*.pyd`): kiem_phieu.py nằm ngay
          trong dieu-phoi/giao-viec/, Python nạp module cùng thư mục với máy TRƯỚC thư viện chuẩn — một `json.py` AI ghi vào
          đó sẽ chạy mỗi lần gọi kiem_phieu. (Claude Code: deny > ask > allow.)
       c. không luật Edit/Write nào khác.
  5. Giữ nguyên: mọi luật khác người làm khung tự viết, cả mục `deny`, `hooks`, `blockReadsOutsideWorkingDirectories`.

Chạy ở gốc khung (Windows `py -B`, macOS/Linux `python3 -B`):
    py -B cong-cu/cai-dat/quyen.py              # KIỂM: 0 = đủ luật, không luật thừa/rộng, guardrail còn nguyên
    py -B cong-cu/cai-dat/quyen.py --ghi        # ghi lại mục allow (máy sinh) — chỉ người làm khung chạy
    py -B cong-cu/cai-dat/quyen.py --lenh "py -B dieu-phoi/bang-dieu-khien/sinh_bang.py --chi-md"
                                                # lệnh này có chạy thẳng không, hay Claude Code sẽ hỏi (giả lập cách khớp luật)
    py -B cong-cu/cai-dat/quyen.py --goc <thư mục gói> [--settings <tệp>]   # kiểm một gói đã dựng
Mã thoát: 0 ĐẠT · 1 KHÔNG ĐẠT · 2 gọi sai.

Cách khớp luật (giả lập, theo tài liệu Claude Code "Permissions", đọc 14/12/2026): `Tool(x *)` = lệnh là `x` hoặc bắt đầu bằng
`x ` · `Tool(x)` = đúng `x` · lệnh nối (`;` `&&` `||` `|`) bị tách, từng phần phải khớp. Giả lập này CHƯA đối chiếu trên
Claude Code Windows thật.
Chỉ thư viện chuẩn. Không gọi mạng. Không đọc ngoài gốc khung.
"""
import argparse
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DAY = os.path.dirname(os.path.abspath(__file__))
GOC_MAC_DINH = os.path.abspath(os.path.join(DAY, "..", ".."))
BO_THU_MUC = {"_tam", "node_modules", ".git", "__pycache__", "giu-lai-khi-nang-cap", "ho-so-cu", "lich-su"}
DUOI_TAI_LIEU = (".md", ".json")
RE_LENH = re.compile(r"(?<![\w./-])py -B ((?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.py)(?![\w/.-])")
RE_LUAT_MAY = re.compile(r"^(Bash|PowerShell)\(py -B ([A-Za-z0-9_./-]+\.py)( \*)?\)$")
RE_MANG = re.compile(r"^\s*(?:import|from)\s+(?:urllib\.request|http\.client|requests|socket)\b|urllib\.request\.|\bsocket\.",
                     re.M)
CONG_CU = ("Bash", "PowerShell")

# Máy gọi mạng: đường dẫn -> (cho sẵn?, lý do). Máy mới gọi mạng mà chưa có ở đây ⇒ KIỂM báo lỗi "chưa xếp".
MANG = {
    "cong-cu/phu-thuoc/cai_phu_thuoc.py": (True, "tải món bên thứ ba — máy TỰ hỏi người mua từng món trước khi tải (cổng người nằm trong máy)"),
    "phong/seo-geo/cong-cu/tim_tu_khoa.py": (True, "chỉ đọc gợi ý tìm kiếm công khai, miễn phí, không khoá"),
    "phong/youtube/cong-cu/goi_y_youtube.py": (True, "chỉ đọc gợi ý tìm kiếm YouTube công khai; không gọi dịch vụ trả tiền (đầu tệp)"),
    "phong/khach-hang/cong-cu/kiem_kho_link.py": (True, "chỉ mở link trong KHO-LINK của chính shop để xem còn sống, không gửi gì"),
    "phong/shop-san/cong-cu/api_chi_doc.py": (False, "gọi API của sàn bằng khoá của chủ shop (dữ liệu shop đi ra mạng; khoá sàn có cả quyền ghi — máy tự chặn điểm cuối ghi) ⇒ để Claude Code hỏi mỗi lần"),
    # (vòng 17) tải mô hình ~170 MB qua thư viện rembg (pooch) — RE_MANG không thấy, nên xếp tay; tải lớn ⇒ để Claude Code hỏi
    "phong/shop-san/cong-cu/tach_nen_ai.py": (False, "lệnh `tai --dong-y` tải mô hình ~170 MB từ GitHub qua thư viện rembg (miễn phí nhưng lớn) ⇒ để Claude Code hỏi mỗi lần"),
    "phong/video/cong-cu/kiem_khoa_gemini.py": (True, "một lệnh chỉ-đọc liệt kê model, không tốn hạn mức sinh chữ (đầu tệp); khoá đi trong header, máy che khoá khi in"),
}
# Sửa tệp cho sẵn: chỉ thư mục phiếu, kèm 2 khoá (mục 4 đầu tệp). Luật Edit/Write khác trong allow ⇒ KIỂM báo lỗi.
SUA_CHO_SAN = ["Edit(./dieu-phoi/giao-viec/**)", "Write(./dieu-phoi/giao-viec/**)"]
HOI_BAT_BUOC = [f"{cc}(./dieu-phoi/giao-viec/**/*.{d})" for cc in ("Edit", "Write") for d in ("py", "pyw", "pyc", "pyd")]
# (vòng 14 · QW1/QW4) khuôn phiếu + README của thư mục giao việc: tệp khung nằm trong vùng cho sẵn ⇒ sửa phải hỏi chủ
HOI_BAT_BUOC += [f"{cc}(./dieu-phoi/giao-viec/{t})" for cc in ("Edit", "Write") for t in ("MAU-PHIEU.md", "README.md")]
DENY_BAT_BUOC = ["Read(./**/.env)", "Read(./**/*.env)", "Read(./**/*.key)", "Read(./**/*.pem)"]
HOOK_BAT_BUOC = ("chan_loi_khai.py", "chan_bao_xong.py")


def rel(p, goc):
    return os.path.relpath(p, goc).replace("\\", "/")


def quet_lenh(goc):
    """-> {đường dẫn máy: [tệp tài liệu nhắc tới]} — chỉ máy có thật trong gốc."""
    ra = {}
    for r, ds, fs in os.walk(goc):
        ds[:] = sorted(d for d in ds if d not in BO_THU_MUC)
        # thư mục từng việc (dieu-phoi/giao-viec/<MÃ>/) là bài của người mua, không phải tài liệu khung
        if rel(r, goc) == "dieu-phoi/giao-viec":
            ds[:] = []
        for f in sorted(fs):
            if not f.endswith(DUOI_TAI_LIEU):
                continue
            p = os.path.join(r, f)
            try:
                s = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for m in RE_LENH.finditer(s.replace("\\", "/")):
                may = m.group(1)
                if os.path.isfile(os.path.join(goc, may)):
                    ra.setdefault(may, []).append(rel(p, goc))
    return ra


def la_may_mang(goc, may):
    try:
        return bool(RE_MANG.search(open(os.path.join(goc, may), encoding="utf-8", errors="replace").read()))
    except OSError:
        return False


def may_cho_san(goc):
    """-> (danh sách máy được cho sẵn, [lỗi], [máy cố ý để hỏi (máy, lý do)])."""
    loi, de_hoi, cho = [], [], []
    for may in sorted(quet_lenh(goc)):
        if may in MANG or la_may_mang(goc, may):     # máy xếp tay ở MANG tính là máy mạng dù RE_MANG không thấy
            if may not in MANG:
                loi.append(f"máy `{may}` gọi mạng mà chưa xếp ở bảng MANG của quyen.py (cho sẵn hay để hỏi, kèm lý do)")
                continue
            ok, ly_do = MANG[may]
            if not ok:
                de_hoi.append((may, ly_do))
                continue
        cho.append(may)
    return cho, loi, de_hoi


def luat_cho(may):
    return [f"{t}(py -B {may}{d})" for t in CONG_CU for d in ("", " *")]


def doc_settings(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def allow_moi(cu, cho):
    """Giữ luật người viết tay (giữ thứ tự), thay khối máy sinh (luật `py -B <máy>` + SUA_CHO_SAN) bằng bản mới, sắp xếp."""
    tay = [x for x in cu if not RE_LUAT_MAY.match(x) and x not in SUA_CHO_SAN]
    sinh = [r for m in cho for r in luat_cho(m)]
    return tay + sinh + SUA_CHO_SAN


# ---------------------------------------------------------------- giả lập khớp luật
def tach_lenh_noi(lenh):
    """Tách lệnh nối thành từng lệnh đơn (bỏ qua chữ trong nháy)."""
    phan, cur, q = [], "", None
    i = 0
    while i < len(lenh):
        c = lenh[i]
        if q:
            cur += c
            if c == q:
                q = None
        elif c in "\"'":
            q = c
            cur += c
        elif lenh.startswith("&&", i) or lenh.startswith("||", i):
            phan.append(cur)
            cur = ""
            i += 1
        elif c in ";|\n":
            phan.append(cur)
            cur = ""
        else:
            cur += c
        i += 1
    phan.append(cur)
    return [p.strip() for p in phan if p.strip()]


def khop_mot(luat, cong_cu, lenh):
    m = re.match(r"^(\w+)\((.*)\)$", luat)
    if not m or m.group(1) != cong_cu:
        return False
    mau = m.group(2)
    if mau.endswith(" *"):
        goc = mau[:-2]
        return lenh == goc or lenh.startswith(goc + " ")
    return lenh == mau


def co_chuyen_huong(p):
    """(vòng 12 · BH26 G6) phần lệnh có chuyển hướng ra tệp (`>`, `>>`, `*>`, `2>` — trừ gộp luồng `2>&1`), ngoài nháy."""
    q = None
    for i, c in enumerate(p):
        if q:
            q = None if c == q else q
        elif c in "\"'":
            q = c
        elif c == ">" and not p.startswith(">&", i) and not (i and p[i - 1] == ">" and p.startswith("&", i + 1)):
            return True
    return False


def chay_thang(allow, deny, cong_cu, lenh):
    """-> (chạy thẳng?, [phần lệnh sẽ bị hỏi])."""
    hoi = []
    for p in tach_lenh_noi(lenh):
        if any(khop_mot(x, cong_cu, p) for x in deny):
            hoi.append(p + "  (bị CẤM)")
        elif co_chuyen_huong(p):
            # BH26 (Windows thật): `py -B …kiem_phieu.py … > _tam/x.txt` khớp luật `py -B …kiem_phieu.py *` mà Claude Code VẪN hỏi
            hoi.append(p + "  (có chuyển hướng `>` ra tệp — Claude Code hỏi; kiem_phieu dùng `--luu _tam/<tệp>`)")
        elif not any(khop_mot(x, cong_cu, p) for x in allow):
            hoi.append(p)
    return not hoi, hoi


# ---------------------------------------------------------------- kiểm
def khoa_lenh_loi(goc):
    """Khoá (a) mục 4: kiem_phieu.py chạy dòng `lenh:` không qua shell, qua lenh_an_toan; chay_quy_trinh.py dùng cùng khoá."""
    loi = []
    kp = os.path.join(goc, "dieu-phoi", "giao-viec", "kiem_phieu.py")
    if not os.path.isfile(kp):
        return loi
    s = open(kp, encoding="utf-8").read()
    if "KHOA_LENH" not in s or "def lenh_an_toan" not in s or "shell=(os.name" in s or "shell=True" in s:
        loi.append("cho sẵn sửa tệp trong giao-viec mà kiem_phieu.py chưa khoá dòng `lenh:` (KHOA_LENH, không shell)")
    cq = os.path.join(goc, "dieu-phoi", "quy-trinh", "chay_quy_trinh.py")
    if os.path.isfile(cq):
        s = open(cq, encoding="utf-8").read()
        if "KP.lenh_an_toan" not in s or "shell=True" in s:
            loi.append("cho sẵn sửa tệp trong giao-viec mà chay_quy_trinh.py chưa dùng khoá lệnh của kiem_phieu (LENH.txt)")
    return loi


def kiem(goc, p_set, in_chi_tiet=True):
    loi = []
    try:
        d = doc_settings(p_set)
    except (OSError, ValueError) as e:
        return [f"không đọc được {p_set}: {e}"], {}
    per = d.get("permissions") or {}
    allow, deny = per.get("allow") or [], per.get("deny") or []
    cho, loi_mang, de_hoi = may_cho_san(goc)
    loi += loi_mang
    # 1. đủ luật cho mọi máy khung bảo gõ
    thieu = [r for m in cho for r in luat_cho(m) if r not in allow]
    if thieu:
        loi.append(f"thiếu {len(thieu)} luật cho máy khung bảo AI gõ (vd `{thieu[0]}`) — chạy `quyen.py --ghi`")
    # 2. không luật thừa (máy không còn) / không luật rộng
    for x in allow:
        m = RE_LUAT_MAY.match(x)
        if m and not os.path.isfile(os.path.join(goc, m.group(2))):
            loi.append(f"luật trỏ máy không có trong gói: `{x}`")
        if m and m.group(2) in dict(de_hoi):
            loi.append(f"luật cho sẵn máy cố ý để hỏi: `{x}`")
        lenh = re.match(r"^(\w+)(?:\((.*)\))?$", x)
        if not lenh:
            loi.append(f"luật lạ: `{x}`")
            continue
        cc, mau = lenh.group(1), lenh.group(2)
        if cc in CONG_CU:
            if mau is None or mau.strip() in ("", "*"):
                loi.append(f"luật cho cả {cc} không giới hạn: `{x}`")
            elif "*" in mau[:-2] or not mau.endswith(" *") and "*" in mau:
                loi.append(f"luật có ký tự đại diện giữa lệnh (rộng hơn một tệp): `{x}`")
            elif re.match(r"^(py|python3?)( -B)?( \*)?$", mau.strip()):
                loi.append(f"luật cho mọi lệnh Python: `{x}`")
        if cc in ("Edit", "Write", "MultiEdit", "NotebookEdit") and x not in SUA_CHO_SAN:
            loi.append(f"luật cho sẵn sửa tệp `{x}` — chỉ được cho sẵn đúng {', '.join(SUA_CHO_SAN)} (mục 4 đầu tệp)")
    # 2b. sửa tệp cho sẵn ⇒ phải đủ khoá (mục 4 đầu tệp)
    if any(x in allow for x in SUA_CHO_SAN):
        ask = per.get("ask") or []
        thieu_hoi = [x for x in HOI_BAT_BUOC if x not in ask]
        if thieu_hoi:
            loi.append(f"cho sẵn sửa tệp trong giao-viec mà `ask` thiếu `{thieu_hoi[0]}` (ghi tệp Python vào đó phải còn hỏi)")
        for x in HOI_BAT_BUOC:
            if x in allow:
                loi.append(f"`{x}` nằm trong allow — phải ở `ask`")
        loi += khoa_lenh_loi(goc)
    # 3. guardrail còn nguyên
    for x in DENY_BAT_BUOC:
        if x not in deny:
            loi.append(f"deny thiếu `{x}` (chặn đọc tệp khoá)")
    if per.get("blockReadsOutsideWorkingDirectories") is not True:
        loi.append("mất `blockReadsOutsideWorkingDirectories: true`")
    if per.get("defaultMode") in ("bypassPermissions", "acceptEdits", "auto", "dontAsk"):
        loi.append(f"defaultMode `{per.get('defaultMode')}` — khung không đổi chế độ quyền của người mua")
    lenh_hook = json.dumps(d.get("hooks") or {}, ensure_ascii=False)
    for h in HOOK_BAT_BUOC:
        if h not in lenh_hook:
            loi.append(f"mất hook `{h}`")
    pre = (d.get("hooks") or {}).get("PreToolUse") or []
    if not any(hh.get("onFailure") == "block" for x in pre for hh in x.get("hooks", [])):
        loi.append("hook PreToolUse mất `onFailure: block` (hook hỏng thì phải đóng cửa, không mở)")
    # 4. mọi lệnh mẫu trong tài liệu (lệnh đơn) chạy thẳng theo giả lập
    mau_lenh = {}
    for may, tl in quet_lenh(goc).items():
        if may in cho:
            mau_lenh[f"py -B {may}"] = tl[0]
    hong = []
    for lenh in sorted(mau_lenh):
        for cc in CONG_CU:
            ok, _ = chay_thang(allow, deny, cc, lenh)
            ok2, _ = chay_thang(allow, deny, cc, lenh + " --mot-tham-so")
            if not (ok and ok2):
                hong.append(f"{cc}: `{lenh}`")
    if hong:
        loi.append(f"{len(hong)} lệnh mẫu vẫn bị hỏi theo giả lập (vd {hong[0]})")
    so = {"may_cho_san": len(cho), "luat_may": len([x for x in allow if RE_LUAT_MAY.match(x)]),
          "de_hoi": de_hoi, "allow": len(allow)}
    if in_chi_tiet:
        print(f"Máy khung bảo AI gõ (có thật trong gói): {len(cho) + len(de_hoi)} · cho sẵn: {len(cho)} · cố ý để Claude Code hỏi: {len(de_hoi)}")
        for m, ly in de_hoi:
            print(f"  ĐỂ HỎI {m}: {ly}")
        print(f"Luật allow: {len(allow)} (máy sinh: {so['luat_may']}, luật tay: {len(allow) - so['luat_may']}) · deny: {len(deny)}")
    return loi, so


def main(argv=None):
    ap = argparse.ArgumentParser(description="Quyền dựng sẵn cho đúng máy kiểm của khung")
    ap.add_argument("--goc", default=GOC_MAC_DINH, help="gốc khung / gói (mặc định: khung chứa máy này)")
    ap.add_argument("--settings", help="tệp settings.json (mặc định <gốc>/.claude/settings.json)")
    ap.add_argument("--ghi", action="store_true", help="ghi lại mục allow (người làm khung)")
    ap.add_argument("--lenh", help="giả lập: lệnh này chạy thẳng hay bị hỏi")
    a = ap.parse_args(argv)
    goc = os.path.abspath(a.goc)
    p_set = a.settings or os.path.join(goc, ".claude", "settings.json")
    if not os.path.isfile(p_set):
        print(f"HỎNG: không có {p_set}")
        return 2
    if a.lenh:
        d = doc_settings(p_set)
        per = d.get("permissions") or {}
        for cc in CONG_CU:
            ok, hoi = chay_thang(per.get("allow") or [], per.get("deny") or [], cc, a.lenh.strip())
            print(f"{cc}: " + ("CHẠY THẲNG (không hỏi)" if ok else "SẼ HỎI: " + " · ".join(hoi)))
        return 0
    if a.ghi:
        d = doc_settings(p_set)
        cho, loi, _ = may_cho_san(goc)
        if loi:
            for x in loi:
                print("LỖI:", x)
            print("KHÔNG GHI — xếp máy gọi mạng vào bảng MANG trước.")
            return 1
        cu = d["permissions"].get("allow") or []
        d["permissions"]["allow"] = allow_moi(cu, cho)
        hoi_cu = d["permissions"].get("ask") or []
        d["permissions"]["ask"] = [x for x in hoi_cu if x not in HOI_BAT_BUOC] + HOI_BAT_BUOC
        with open(p_set, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
        print(f"Đã ghi {rel(p_set, goc)}: allow {len(cu)} → {len(d['permissions']['allow'])} luật ({len(cho)} máy × 4 + luật tay giữ nguyên).")
    loi, _ = kiem(goc, p_set)
    for x in loi:
        print("LỖI:", x)
    print(f"KẾT LUẬN: {'ĐẠT' if not loi else 'KHÔNG ĐẠT'} — {len(loi)} lỗi")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())

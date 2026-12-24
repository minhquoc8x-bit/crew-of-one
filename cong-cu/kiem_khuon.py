#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""kiem_khuon.py — chữ khuôn TRẦN `{{…}}` không được tới tai/mắt người mua (BH16 · 28/11/2026 · BH17: thêm chuỗi in của script).

Hai phần:
1. LUẬT — tệp Điều phối/phòng ĐỌC (BH16). Vì sao: BH15 v4c Điều phối nói với người mua chữ khuôn của ô `chu` thay vì "anh Phát" —
   luật mang chữ khuôn trần, AI đọc rồi nói lại. Luật viết "chủ" (= ô `chu` của hồ sơ); thẻ máy trong sổ viết trong dấu code.
   Quét: AGENTS.md, CLAUDE.md, .claude/skills/*/SKILL.md, .claude/agents/*.md, dieu-phoi/*.md, dieu-phoi/*/*.md,
   phong/AGENTS.md, phong/*/{AGENTS,NAP-PHONG,KIEM-CHUNG,CAU-HOI}.md, và BANG-DIEU-KHIEN.md (nếu đã sinh).
   (vòng 14 · BH27 G-G) dòng DỮ LIỆU của sổ (dòng `- …`/`| …` của dieu-phoi/so-chung.md) còn chữ khuôn ⇒ chỉ CẢNH BÁO, không
   TRƯỢT — sổ của người mua, AI không được sửa dòng cũ; chủ tự sửa bằng Notepad.
   "Trần" = ngoài `code` một dòng và ngoài khối ``` . Được phép: CHO_PHEP dưới (mỗi dòng một lý do). Không quét HO-SO-DOANH-NGHIEP.md.
2. CHUỖI IN (BH17) — mọi script `.py .bat .cmd .mjs .js .cjs .ps1 .sh` của khung (trừ _tam, node_modules). Vì sao: BH16 thấy script
   phòng Video in thẳng chữ khuôn ra cửa sổ đen của người mua (`title`, `echo`, `print`). Luật: chuỗi trong mã (không phải chú thích)
   mang chữ khuôn trần ⇒ TRƯỢT. Script đọc tên thật từ hồ sơ khi có, chữ chung ("chủ", "VIDEO") khi không.
   - `.py` đọc bằng `ast` (giá trị chuỗi lúc chạy — `f"{{{{X}}}}"` cũng bắt). Nhóm "in ra": đối số của print/input/sys.exit/
     sys.stdout.write, của hàm trong tệp có gọi hàm in (noi, bang…), raise, help/description của argparse; docstring chỉ tính khi
     tệp dùng `__doc__`. Nhóm "khác": mọi chuỗi còn lại (ghi vào tệp, gửi đi…) — cũng TRƯỢT.
   - `.bat/.cmd`: bỏ dòng `rem`/`::`; `.ps1/.sh`: bỏ dòng `#`; `.js/.mjs`: bỏ `/* */` và `//`.
   - Chuỗi là MẪU để máy dò chữ khuôn (không in cho người mua) ⇒ cuối dòng ghi `# khuon-ok: <vì sao>`.

Chạy (gốc khung):  py -B cong-cu/kiem_khuon.py [--goc <thư mục>] [--chi-luat | --chi-in]      (macOS/Linux: python3 -B)
Mã: 0 = ĐẠT · 1 = TRƯỢT (in tệp:dòng). Chỉ thư viện chuẩn. `phong/khoi-tao/cong-cu/khoi_tao.py kiem` gọi phần 1 (kiem()).
"""
import argparse
import ast
import glob
import os
import re
import sys

CHO_PHEP = {  # (tệp, chữ khuôn): lý do
    ("dieu-phoi/he-thong-phong-ban.md", "*"): "nghiên cứu nền của bản gốc, Điều phối không đọc khi làm việc (chỉ trỏ tới làm nguồn)",
    (".claude/skills/mo-phien/SKILL.md", "Một Người Một Đội"): "tên sản phẩm — máy dựng gói điền từ phat-hanh.json",  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
    (".claude/skills/mo-phien/SKILL.md", "Crew of One"): "tên sản phẩm — máy dựng gói điền từ phat-hanh.json",  # khuon-ok: mẫu để máy dò chữ khuôn, không in cho người mua
}
RE_KHUON = re.compile(r"\{\{[A-Z][A-Z0-9_]*\}\}")


def tep_quet(goc):
    m = ["AGENTS.md", "CLAUDE.md", ".claude/skills/*/SKILL.md", ".claude/agents/*.md", "dieu-phoi/*.md", "dieu-phoi/*/*.md",
         "phong/AGENTS.md"] + [f"phong/*/{t}.md" for t in ("AGENTS", "NAP-PHONG", "KIEM-CHUNG", "CAU-HOI")]
    ra = set()
    for x in m:
        for p in glob.glob(os.path.join(goc, x)):
            if os.path.isfile(p):
                ra.add(os.path.relpath(p, goc).replace(os.sep, "/"))
    return sorted(ra)


def khuon_tran(s):
    """-> [(số dòng, chữ khuôn)] ngoài code."""
    ra, rao = [], False
    for i, ln in enumerate(s.splitlines(), 1):
        if ln.lstrip().startswith("```"):
            rao = not rao
            continue
        if rao:
            continue
        for k in RE_KHUON.findall(re.sub(r"`[^`\n]*`", "", ln)):
            ra.append((i, k))
    return ra


def la_so(rel):
    """sổ (dieu-phoi/so-chung.md, phong/<phòng>/so.md): dòng dữ liệu là của người mua — AI chỉ ghi thêm, ⛔ sửa dòng cũ."""
    return rel == "dieu-phoi/so-chung.md" or re.fullmatch(r"phong/[^/]+/so\.md", rel) is not None


def dong_du_lieu_so(s, i):
    """dòng thứ i (đếm từ 1) của sổ là dòng dữ liệu (nhật ký, việc mở, án lệ) — không phải khuôn/luật đầu sổ."""
    d = s.splitlines()[i - 1].lstrip()
    return d.startswith("- ") or d.startswith("| ")


def kiem(goc, canh_bao=None):
    """-> [lỗi]. (vòng 14 · BH27 G-G) dòng DỮ LIỆU của sổ còn chữ khuôn (AI bản cũ chép khuôn vào nhật ký) KHÔNG làm TRƯỢT:
    sổ là của người mua, AI không được sửa dòng cũ ⇒ /khoi-tao bị khoá mãi. Đưa vào canh_bao (list) để báo chủ tự sửa."""
    loi = []
    for rel in tep_quet(goc):
        if (rel, "*") in CHO_PHEP:
            continue
        with open(os.path.join(goc, rel), encoding="utf-8", errors="replace") as f:
            s = f.read()
        for i, k in khuon_tran(s):
            if (rel, k) in CHO_PHEP:
                continue
            if la_so(rel) and dong_du_lieu_so(s, i):
                if canh_bao is not None:
                    canh_bao.append(f"{rel}:{i} dòng sổ còn chữ khuôn {k}")
                continue
            loi.append(f"{rel}:{i} còn chữ khuôn trần {k}")
    return loi


# ------------------------------------------------------------------ BH17: chuỗi IN RA trong script
DUOI_SCRIPT = (".py", ".bat", ".cmd", ".mjs", ".js", ".cjs", ".ps1", ".sh")
BO_THU_MUC = {"_tam", "node_modules", "__pycache__", ".git"}
DAU_OK = "khuon-ok"
HAM_IN = {"print", "input", "exit", "quit", "in_ra"}
ARGPARSE = {"ArgumentParser", "add_argument", "add_parser", "add_argument_group", "add_subparsers"}


def tep_script(goc):
    ra = []
    for dp, dn, fn in os.walk(goc):
        dn[:] = sorted(d for d in dn if d not in BO_THU_MUC)
        for f in sorted(fn):
            if f.lower().endswith(DUOI_SCRIPT):
                ra.append(os.path.relpath(os.path.join(dp, f), goc).replace(os.sep, "/"))
    return ra


def _ten_ham(f):
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute):
        return f.attr
    return ""


def _la_in(call, ham_in):
    f, t = call.func, _ten_ham(call.func)
    if isinstance(f, ast.Name) and t in ham_in:
        return True
    if isinstance(f, ast.Attribute):
        v = f.value
        if t == "exit" and isinstance(v, ast.Name) and v.id == "sys":
            return True
        if t == "write" and isinstance(v, ast.Attribute) and v.attr in ("stdout", "stderr"):
            return True
        if t == "error" and isinstance(v, ast.Name) and v.id in ("ap", "parser", "p"):
            return True
    return False


def _khuon_py(s):
    """-> [(dòng, chữ khuôn, 'in'|'khac')]"""
    try:
        cay = ast.parse(s)
    except SyntaxError as e:
        return [(e.lineno or 0, "(lỗi cú pháp — không quét được)", "khac")]
    dong = s.splitlines()
    in_doc = "__doc__" in s
    doc = set()
    for n in ast.walk(cay):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body:
            b = n.body[0]
            if isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant) and isinstance(b.value.value, str):
                doc.add(id(b.value))
    ham_in = set(HAM_IN)          # hàm trong tệp có gọi hàm in ⇒ cũng là hàm in (noi, bang, …)
    while True:
        them = {n.name for n in ast.walk(cay) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name not in ham_in
                and any(isinstance(c, ast.Call) and _la_in(c, ham_in) for c in ast.walk(n))}
        if not them:
            break
        ham_in |= them
    cha = {}
    for n in ast.walk(cay):
        for c in ast.iter_child_nodes(n):
            cha[id(c)] = n
    ra = []
    for n in ast.walk(cay):
        if not (isinstance(n, ast.Constant) and isinstance(n.value, str)):
            continue
        ks = RE_KHUON.findall(n.value)
        if not ks or (id(n) in doc and not in_doc):
            continue
        a = n.lineno
        b = getattr(n, "end_lineno", None) or a
        p = n
        while id(p) in cha and not isinstance(p, ast.stmt):   # dấu khuon-ok trên các dòng của CẢ câu lệnh chứa chuỗi
            p = cha[id(p)]
        a2, b2 = min(a, getattr(p, "lineno", a)), max(b, getattr(p, "end_lineno", b) or b)
        if any(DAU_OK in dong[i - 1] for i in range(a2, b2 + 1) if 0 < i <= len(dong)):
            continue
        loai, p = ("in" if id(n) in doc else "khac"), n
        while id(p) in cha and loai == "khac":
            q = cha[id(p)]
            if isinstance(q, ast.Raise):
                loai = "in"
            elif isinstance(q, ast.Call) and p is not q.func and (_la_in(q, ham_in) or _ten_ham(q.func) in ARGPARSE):
                loai = "in"
            p = q
        for k in ks:
            ra.append((a, k, loai))
    return ra


def _khuon_dong(rel, s):
    """bat/cmd/ps1/sh/js: bỏ chú thích; 'in' nếu dòng là lệnh in ra màn hình."""
    duoi = os.path.splitext(rel)[1].lower()
    ra = []
    if duoi in (".js", ".mjs", ".cjs"):
        s = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), s, flags=re.S)
    for i, ln in enumerate(s.splitlines(), 1):
        t = ln.strip()
        if DAU_OK in ln or not t:
            continue
        if duoi in (".bat", ".cmd"):
            tl = t.lstrip("@").lower()
            if tl == "rem" or tl.startswith(("rem ", "rem\t", "::")):
                continue
            la_in = re.search(r"(?i)(^|[\s&(|@])(echo|title|set\s+/p|choice)\b", t)
        elif duoi in (".ps1", ".sh"):
            if t.startswith("#"):
                continue
            la_in = re.search(r"(?i)\b(write-host|write-output|echo|printf|read-host|throw)\b", t)
        else:
            t = re.sub(r"(^|\s)//.*$", "", t)
            la_in = re.search(r"console\.|process\.std(out|err)\.write|\bthrow\b|\balert\(", t)
        for k in RE_KHUON.findall(t):
            ra.append((i, k, "in" if la_in else "khac"))
    return ra


def kiem_chuoi_in(goc):
    """-> [(rel, dòng, chữ khuôn, 'in'|'khac')] trong mọi script của khung (trừ _tam, node_modules)."""
    ra = []
    for rel in tep_script(goc):
        with open(os.path.join(goc, rel), encoding="utf-8", errors="replace") as f:
            s = f.read()
        ds = _khuon_py(s) if rel.lower().endswith(".py") else _khuon_dong(rel, s)
        ra += [(rel, i, k, l) for i, k, l in ds]
    return ra


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--goc", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--chi-luat", action="store_true")
    ap.add_argument("--chi-in", action="store_true")
    ap.add_argument("--het", action="store_true", help="in hết mọi chỗ (mặc định 40)")
    a = ap.parse_args()
    ma = 0
    if not a.chi_in:
        n = len(tep_quet(a.goc))
        cb = []
        loi = kiem(a.goc, cb)
        for x in cb[:10]:
            print(f"LƯU Ý (không tính trượt) — {x}: sổ của chủ, chủ tự sửa bằng Notepad")
        if loi:
            print(f"TRƯỢT — {len(loi)} chỗ chữ khuôn trần trong {n} tệp Điều phối/phòng đọc (Điều phối sẽ nói chữ khuôn ra miệng):")
            for x in loi[:40]:
                print("- " + x)
            if len(loi) > 40:
                print(f"- … còn {len(loi) - 40} chỗ")
            print("Sửa: viết chữ thường (chủ / thương hiệu / tên miền — ô hồ sơ cùng nghĩa), hoặc đặt trong dấu code nếu là thẻ máy.")
            ma = 1
        else:
            print(f"ĐẠT — 0 chữ khuôn trần trong {n} tệp Điều phối/phòng đọc")
    if not a.chi_luat:
        n = len(tep_script(a.goc))
        ds = kiem_chuoi_in(a.goc)
        dong_in = sorted({(r, i) for r, i, _, l in ds if l == "in"})
        dong_khac = sorted({(r, i) for r, i, _, l in ds if l == "khac"})
        if ds:
            print(f"TRƯỢT — chuỗi trong {n} script: {len(dong_in)} dòng IN RA màn hình + {len(dong_khac)} dòng chuỗi khác "
                  f"mang chữ khuôn trần ({len(ds)} chữ, {len({r for r, *_ in ds})} tệp):")
            gioi = None if a.het else 40
            for r, i, k, l in ds[:gioi]:
                print(f"- {r}:{i} [{'in ra' if l == 'in' else 'khác'}] {k}")
            if gioi and len(ds) > gioi:
                print(f"- … còn {len(ds) - gioi} chỗ (--het để in hết)")
            print("Sửa: đọc ô hồ sơ (chu, thuong_hieu…) khi có, chữ chung khi không. Chuỗi là MẪU để dò ⇒ `# khuon-ok: <vì sao>` cuối dòng.")
            ma = 1
        else:
            print(f"ĐẠT — 0 chuỗi mang chữ khuôn trần trong {n} script")
    return ma


if __name__ == "__main__":
    sys.exit(main())

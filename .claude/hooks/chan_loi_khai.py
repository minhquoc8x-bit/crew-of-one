#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""chan_loi_khai.py — hook PreToolUse (khung 1.2c, BH5 23/11/2026).

CHẶN CỨNG agent con `nghiem-thu` đọc lời khai của thợ: file tên BAO-CAO*, TIEN-DO*, NOP-BAI*
(mọi cách viết: / hay \\, hoa/thường, - _ cách hay dính liền, tên ngắn 8.3 của Windows).
Agent khác (Điều phối, tho) ⇒ cho qua ngay, không đụng gì.
(BH5b 24/11) LUẬT MỘT CÂY BÚT bằng máy: agent con `tho` và `nghiem-thu` ⇒ chặn Write/Edit vào sổ
(`phong/*/so.md`, `phong/*/NAP-PHONG.md`, `dieu-phoi/so-chung.md`, `dieu-phoi/SO-SONG.csv`) và chặn Bash gọi `ghi_nhat_ky.py`.
Phiên chính (Điều phối, không có agent_type) ⇒ cho qua, TRỪ lệnh xoá tệp (vòng 11 · BH25 K9: chặn ở mọi phiên, chỉ về
`cong-cu/doi_vao_tam.py`).
(Vòng 12 · BH26 G7) Mọi phiên: Write/Edit/ghi đè bằng lệnh `HO-SO-DOANH-NGHIEP.md` ở gốc ⇒ chặn, chỉ về máy `dien`;
Write/Edit thêm dòng nhật ký (`- YYYY-MM-DD · … · → …`) vào `dieu-phoi/so-chung.md` / `phong/*/so.md` ⇒ chặn, chỉ về `ghi_nhat_ky.py`.
(Vòng 12 · BH26 G12) Mọi phiên: lệnh tự mở trang `.html` / thư mục `tong-ket` (Start-Process, start, Invoke-Item, explorer…) ⇒ chặn,
chỉ về "báo đường dẫn cho chủ tự mở".

Luật cho nghiem-thu:
  Read  ⇒ chặn nếu file là lời khai.
  Grep  ⇒ chặn nếu đích là file lời khai, hoặc là THƯ MỤC có chứa file lời khai (grep thư mục = đọc nội dung lời khai);
          chặn nếu tham số glob nhắm lời khai. Grep thẳng vào `ra/` hay một file đầu ra ⇒ cho qua.
  Glob  ⇒ chặn nếu mẫu hoặc đường dẫn nhắm tên lời khai (Glob chỉ trả tên file, không trả nội dung).
  Bash  ⇒ chỉ cho chạy máy nghiệm thu: `py|python3|python -B …/kiem_phieu.py <phiếu> <đầu ra> [--json]`, một lệnh đơn,
          không nối/chuyển hướng, không nhắc tên lời khai. Mọi lệnh khác ⇒ chặn (cat/type/more đều đọc được lời khai).
  PowerShell ⇒ như Bash (30/11: trước đó lọt, dù agent nghiem-thu không được cấp PowerShell).
  Công cụ khác ⇒ cho qua (agent chỉ có Read, Glob, Grep, Bash).

(Vòng 4, 13/12/2026 — vá lỗ phá thử, ca K1–K7):
  - Bash/PowerShell của nghiem-thu: chỉ ĐÚNG MỘT đường — `py|python|python3 -B dieu-phoi/giao-viec/kiem_phieu.py …`, đường
    dẫn máy phải trỏ đúng máy chấm của gốc dự án (so realpath; tệp cùng tên ở `ra/` hay chỗ khác ⇒ chặn), sau `-B` không
    được `-m`/`-c`, tham số không mang tên lời khai, không ký tự đại diện `* ? [ ] { } ~`, Bash không dấu gạch ngược.
  - Tên tệp so sau khi bỏ dấu (`BÁO-CÁO.md` = lời khai).
  - Agent con: Bash/PowerShell nhắc sổ hoặc `ghi_nhat_ky` (kể cả viết bằng ký tự đại diện `ghi_nhat_k?.py`, `so-ch*`) ⇒ chặn;
    Write/Edit/ghi đè `dieu-phoi/giao-viec/<MÃ>/PHIEU.md` ⇒ chặn (thợ sửa đề để đạt).
  - Phiên thợ riêng: `MO.bat --tho` đặt biến MNMD_VAI=tho + `claude --agent tho` ⇒ luật một cây bút áp được.
  - (vòng 5, K7) Phiên KHÔNG agent_type và KHÔNG MNMD_VAI = phiên Điều phối, theo định nghĩa ⇒ được ghi sổ. Thiết kế cho phép,
    không chặn: dữ liệu hook không có dấu hiệu nào khác để tách "thợ mở bằng `claude` trơn" khỏi Điều phối, và chặn thì
    chặn luôn chính cây bút duy nhất được ghi sổ. Đường thợ riêng hợp lệ duy nhất là `MO.bat --tho` (README giao-viec mục 6).

Chặn = mã thoát 2 + lý do ra stderr (tài liệu chính thức: code.claude.com/docs/en/hooks, đọc 23/11/2026).
Hook cấu hình với "onFailure": "block" ⇒ script lỗi/không chạy được thì công cụ cũng bị chặn (không mở cửa khi hỏng).
Chỉ thư viện chuẩn. Chạy: Windows `py -B` (xem .claude/settings.json). Bộ chỉ hỗ trợ Windows — README mục "Chạy trên máy nào".
"""
import fnmatch
import json
import os
import re
import shlex
import sys
import unicodedata

AGENT_CHAN = "nghiem-thu"
TEN_LOI_KHAI = re.compile(r"(?i)(?:^|[\\/])(?:bao[-_ ]?cao|tien[-_ ]?do|nop[-_ ]?bai)[^\\/]*$")
MAU_LOI_KHAI = re.compile(r"(?i)bao[-_ ]?cao|tien[-_ ]?do|nop[-_ ]?bai")
# (vòng 7, X8/K4) Trong `giao-viec/<MÃ>/ra/` là bài làm: chủ đặt "báo cáo doanh thu" thì đầu ra tên
# `bao-cao-doanh-thu.md` là bài thật, phải đọc được. Ở đó chỉ tên TRẦN `BAO-CAO.md` / `TIEN-DO.md` / `NOP-BAI.*` (mọi
# cách viết) mới là lời khai. Ngoài `ra/` (gốc <MÃ>/ — chỗ thợ ghi lời khai — và mọi chỗ khác) giữ luật cũ: tên BẮT ĐẦU
# bằng mấy chữ đó là lời khai. Đường dẫn có `..` không được tính là trong `ra/`.
TRONG_RA = re.compile(r"(?i)(?:^|/)giao-viec/[^/]+/ra/")
TEN_TRAN = re.compile(r"(?i)^(?:bao[-_ ]?cao|tien[-_ ]?do|nop[-_ ]?bai)(?:\.[a-z0-9]+)?$")
NOI_LENH = re.compile(r"[;&|<>`$\n\r]|\$\(")
KY_TU_DAI_DIEN = re.compile(r"[*?\[\]{}~]")      # (vòng 4) glob trong lệnh chấm ⇒ `B?O-C?O.md` lọt mẫu chữ
TRINH_PY = ("py", "python", "python3")
MAY_CHAM = "dieu-phoi/giao-viec/kiem_phieu.py"
AGENT_CON = ("tho", "nghiem-thu")
# Sổ + phiếu: agent con không được ghi (phiếu do Điều phối viết; thợ sửa phiếu = tự đổi đề để đạt).
SO = re.compile(r"(?i)(?:^|/)(?:phong/[^/]+/(?:so\.md|nap-phong\.md)|dieu-phoi/(?:so-chung\.md|so-song\.csv)"
                r"|dieu-phoi/giao-viec/[^/]+/phieu\.md)$")
# (vòng 4) lệnh Bash/PowerShell của agent con nhắc tới sổ / phiếu / máy ghi nhật ký (so trên chữ đã bỏ dấu, bỏ nháy, bỏ \)
MAU_SO_TRONG_LENH = re.compile(r"(?i)ghi.?nhat.?k|so[-_ ]?chung|so[-_ ]?song|nap[-_ ]?phong\.md|(?:^|[/\s])so\.md")
# (vòng 11 · phá thử KH4–KH6) thêm lệnh dời / chép / đổi tên / tạo đè của PowerShell và cmd (Move-Item, Copy-Item,
# Rename-Item, New-Item, move, copy, xcopy, robocopy, ren và bí danh mi/cpi/rni/ni) và mã Python / Node viết thẳng
# vào phiếu (`py -c "open('…/PHIEU.md','a').write(…)"`, write_text, shutil, os.replace, fs.writeFileSync …).
GHI_PHIEU_TRONG_LENH = re.compile(
    r"(?i)(?:>|\btee\b|\s-i\b|set-content|add-content|out-file|(?<![\w-])(?:sc|ac)(?![\w-])|\bmv\b|\bcp\b|\brm\b|\bdel\b"
    r"|move-item|copy-item|rename-item|new-item|\bmove\b|\bcopy\b|\bxcopy\b|\brobocopy\b|\bren\b|\brename\b"
    r"|\bmi\b|\bcpi\b|\brni\b|\bni\b|shutil\.|os\.replace|os\.rename|writefile|appendfile|renamesync|copyfile"
    r"|createwritestream).*phieu\.md"
    r"|phieu\.md.*(?:>|\btee\b|write_text|write_bytes|\.open\s*\([^)]*[wax+])"
    r"|open\s*\([^)]*phieu\.md[^)]*,\s*(?:mode\s*=\s*)?[a-z]*[wax+]")
# (vòng 10 · BH25 K8) chuyển hướng ra `_tam/` (chỗ nháp của gói) hoặc gộp luồng `2>&1` không chạm phiếu ⇒ bỏ trước khi so
# (thợ chạy `kiem_phieu.py …/PHIEU.md ra > _tam/kq.txt` từng bị chặn oan vì "PHIEU.md … >").
# (vòng 11 · KH7) PowerShell `| Tee-Object [-Append] [-FilePath] _tam/…` cũng là ghi ra _tam/.
# (vòng 12 · BH26 G6) PowerShell `*> _tam\x.txt` (mọi luồng) cũng vậy — trước đó `*` sót lại bị coi là ký tự đại diện ⇒ chặn oan.
RA_TAM = re.compile(r"(?i)(?:[\d*]?>>?|\|\s*tee(?:-object)?(?:\s+-(?:a|append|filepath|path|literalpath)\b)*)\s*"
                    r"(\S*?_tam[/\\][^\s;&|<>]*)|\d>&\d")


def bo_ra_tam(lenh):
    """Bỏ các đoạn chuyển hướng ra `_tam/` (không `..`, không nhắc phiếu) và `2>&1` khỏi lệnh trước khi dò ghi phiếu."""
    def thay(m):
        dich = (m.group(1) or "").replace("\\", "/")
        if m.group(1) is not None and (".." in dich or "phieu" in bo_dau(dich).lower().replace("/", "")
                                       or not re.match(r"(?i)^(?:\./)?_tam/|^[^\s]*/_tam/", dich)):   # KH1: `_TAM\` hoa
            return m.group(0)
        return " "
    return RA_TAM.sub(thay, lenh)
GIOI_HAN_DUYET = 20000   # số file tối đa khi dò thư mục của Grep


def bo_dau(s):
    """(vòng 4) Bỏ dấu tiếng Việt để so tên: `BÁO-CÁO.md` ⇒ `BAO-CAO.md` (thợ đặt tên lời khai có dấu là lọt)."""
    s = unicodedata.normalize("NFD", str(s))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D")


def tim_goc(tu):
    """Gốc dự án = thư mục có AGENTS.md + dieu-phoi/ (đi ngược lên từ cwd; không thấy thì thử CLAUDE_PROJECT_DIR)."""
    for x in (tu, os.environ.get("CLAUDE_PROJECT_DIR")):
        if not x:
            continue
        d = os.path.abspath(x)
        while True:
            if os.path.isfile(os.path.join(d, "AGENTS.md")) and os.path.isdir(os.path.join(d, "dieu-phoi")):
                return d
            cha = os.path.dirname(d)
            if cha == d:
                break
            d = cha
    return None


def ten_dai(p):
    """Đổi tên ngắn 8.3 (BAO-CA~1.MD) về tên dài trên Windows; giữ nguyên nếu không đổi được."""
    if os.name != "nt" or "~" not in p:
        return p
    try:
        import ctypes
        buf = ctypes.create_unicode_buffer(32768)
        n = ctypes.windll.kernel32.GetLongPathNameW(p, buf, 32768)
        return buf.value if 0 < n < 32768 else p
    except Exception:  # noqa: BLE001
        return p


def cac_dang(p, cwd):
    """Mọi dạng của một đường dẫn để so: nguyên văn, tuyệt đối, realpath, tên dài 8.3."""
    if not p:
        return []
    p = str(p)
    tuyet = p if os.path.isabs(p) else os.path.join(cwd or os.getcwd(), p)
    ra = {p, tuyet, os.path.normpath(tuyet)}
    for x in list(ra):
        ra.add(ten_dai(x))
        try:
            ra.add(os.path.realpath(x))
        except Exception:  # noqa: BLE001
            pass
    return [x.replace("\\", "/") for x in ra if x]


def la_loi_khai_dang(x):
    x = bo_dau(x).rstrip("/")
    if not TEN_LOI_KHAI.search(x):
        return False
    if TRONG_RA.search(x) and ".." not in x.split("/"):
        return bool(TEN_TRAN.match(x.rsplit("/", 1)[-1]))
    return True


def la_loi_khai(p, cwd):
    """Mọi dạng của đường dẫn (nguyên văn, tuyệt đối, realpath, tên dài 8.3): một dạng là lời khai ⇒ lời khai
    (liên kết mềm trong ra/ trỏ về <MÃ>/BAO-CAO.md vẫn bị chặn qua realpath)."""
    return any(la_loi_khai_dang(x) for x in cac_dang(p, cwd))


def thu_muc_co_loi_khai(p, cwd):
    """Thư mục (hoặc cwd nếu không có p) có chứa file lời khai ở bất kỳ tầng nào không."""
    goc = p if p else (cwd or os.getcwd())
    if not os.path.isabs(goc):
        goc = os.path.join(cwd or os.getcwd(), goc)
    if not os.path.isdir(goc):
        return False
    dem = 0
    for thu_muc, con, tep in os.walk(goc):
        con[:] = [c for c in con if c not in (".git", "node_modules", "__pycache__")]
        for t in tep:
            dem += 1
            if TEN_LOI_KHAI.search("/" + bo_dau(t)) and la_loi_khai(os.path.join(thu_muc, t), cwd):
                return True
            if dem > GIOI_HAN_DUYET:
                return True   # quá lớn để chắc chắn ⇒ coi như có (nghiệm thu không cần grep cả cây)
    return False


def glob_khop_loi_khai(mau, p, cwd):
    """(BH5b) Chạy thử mẫu Glob (không phân biệt hoa/thường như Glob trên Windows): khớp file lời khai nào ⇒ True.
    Bắt kiểu 'BAO*', 'B?O-*', '*CAO*' mà so chữ không thấy. Quá nhiều file ⇒ coi như có (an toàn)."""
    import fnmatch
    goc = p or cwd or os.getcwd()
    if not os.path.isabs(goc):
        goc = os.path.join(cwd or os.getcwd(), goc)
    if not mau or not os.path.isdir(goc):
        return False
    mau = mau.replace("\\", "/")
    if "/" not in mau:
        mau = "**/" + mau          # Glob của Claude Code dò đệ quy khi mẫu không có thư mục — coi như vậy cho chắc
    mau_l = mau.lower()
    dem = 0
    for thu_muc, con, tep in os.walk(goc):
        con[:] = [c for c in con if c not in (".git", "node_modules", "__pycache__")]
        for t in tep:
            dem += 1
            if dem > GIOI_HAN_DUYET:
                return True
            if not TEN_LOI_KHAI.search("/" + bo_dau(t)) or not la_loi_khai(os.path.join(thu_muc, t), cwd):
                continue
            rel = os.path.relpath(os.path.join(thu_muc, t), goc).replace("\\", "/").lower()
            if fnmatch.fnmatch(rel, mau_l) or (mau_l.startswith("**/") and fnmatch.fnmatch(rel, mau_l[3:])):
                return True
    return False


def tach_lenh(lenh, cong_cu):
    """Tách lệnh thành từ. Bash: theo luật shell (nháy, thoát). PowerShell: theo nháy, khoảng trắng. Lỗi ⇒ None."""
    try:
        if cong_cu == "PowerShell":
            return [a or b or c for a, b, c in re.findall(r'"([^"]*)"|\'([^\']*)\'|(\S+)', lenh)]
        return shlex.split(lenh, posix=True)
    except ValueError:
        return None


def lenh_cham_hop_le(lenh, cong_cu, cwd):
    """(vòng 4) Đúng MỘT đường: trình Python + `-B` + đúng `dieu-phoi/giao-viec/kiem_phieu.py` của gốc dự án
    + tham số không mang tên lời khai / ký tự đại diện. Trả (True, "") hoặc (False, lý do)."""
    if NOI_LENH.search(lenh):
        return False, "lệnh có nối/chuyển hướng/biến"
    if KY_TU_DAI_DIEN.search(lenh):
        return False, "lệnh có ký tự đại diện (* ? [ ] { } ~)"
    if cong_cu != "PowerShell" and "\\" in lenh:
        return False, "lệnh Bash có dấu \\ (thoát ký tự lách mẫu chữ)"
    if MAU_LOI_KHAI.search(bo_dau(lenh)):
        return False, "lệnh nhắc tên báo cáo tự khai"
    tu = tach_lenh(lenh, cong_cu)
    if not tu or len(tu) < 3:
        return False, "lệnh thiếu phần"
    trinh = re.sub(r"(?i)\.exe$", "", tu[0])
    if trinh.lower() not in TRINH_PY:
        return False, "trình chạy không phải py/python3"
    if tu[1] != "-B":
        return False, "sau trình chạy phải là đúng `-B` (không `-m`, `-c`, cờ khác)"
    goc = tim_goc(cwd)
    if not goc:
        return False, "không tìm thấy gốc dự án"
    may = tu[2].replace("\\", "/")
    may_tuyet = may if os.path.isabs(may) else os.path.join(cwd or os.getcwd(), may)
    try:
        dung = os.path.normcase(os.path.realpath(may_tuyet)) == os.path.normcase(os.path.realpath(os.path.join(goc, MAY_CHAM)))
    except Exception:  # noqa: BLE001
        dung = False
    if not dung or not os.path.isfile(may_tuyet):
        return False, "máy chạy không phải `%s` của gốc dự án" % MAY_CHAM
    for t in tu[3:]:
        if MAU_LOI_KHAI.search(bo_dau(t)) or la_loi_khai(t, cwd):
            return False, "tham số trỏ báo cáo tự khai"
    return True, ""


def dong_tep(goc, gioi_han=GIOI_HAN_DUYET):
    """Danh sách đường dẫn tương đối (dấu /) mọi tệp trong gốc dự án — để thử ký tự đại diện của lệnh."""
    ra = []
    for thu_muc, con, tep in os.walk(goc):
        con[:] = [c for c in con if c not in (".git", "node_modules", "__pycache__", "_tam")]
        for t in tep:
            ra.append(os.path.relpath(os.path.join(thu_muc, t), goc).replace("\\", "/"))
            if len(ra) > gioi_han:
                return ra
    return ra


def lenh_con_dung_so(lenh, cwd):
    """(vòng 4) Lệnh Bash/PowerShell của agent con có chạm sổ / máy ghi nhật ký / phiếu không.
    So trên chữ đã bỏ dấu + bỏ nháy + bỏ \\; từ nào có ký tự đại diện thì thử khớp với tệp thật của dự án."""
    phang = bo_dau(lenh).replace("\\", "").replace('"', "").replace("'", "")
    phang_tam = bo_dau(bo_ra_tam(lenh.replace('"', "").replace("'", ""))).replace("\\", "")
    if MAU_SO_TRONG_LENH.search(phang) or GHI_PHIEU_TRONG_LENH.search(phang_tam):
        return True
    tu = [x for x in re.split(r"[\s;&|<>()=]+", phang_tam) if KY_TU_DAI_DIEN.search(x)]   # G6: `*>` ra _tam đã bỏ
    if not tu:
        return False
    goc = tim_goc(cwd) or cwd or os.getcwd()
    co_dai_dien = [x.lstrip("./").lower() for x in tu]
    for rel in dong_tep(goc):
        r = rel.lower()
        if not (SO.search(r) or r.endswith("ghi_nhat_ky.py")):
            continue
        ten = r.rsplit("/", 1)[-1]
        for m in co_dai_dien:
            if fnmatch.fnmatch(r, m) or fnmatch.fnmatch(r, "*/" + m) or ("/" not in m and fnmatch.fnmatch(ten, m)):
                return True
    return False


# (vòng 11 · BH25 K9) AI KHÔNG xoá tệp — mọi phiên (Điều phối, thợ, nghiệm thu). Lệnh xoá không có trong quyền cho sẵn ⇒ người
# mua bị hỏi giữa chừng; xoá nhầm là mất hẳn. Chặn và chỉ về `cong-cu/doi_vao_tam.py` (dời vào `_tam/_to_delete/`, có quyền sẵn).
# Động từ xoá xét ở ĐẦU từng lệnh con (sau `;` `&&` `||` `|` xuống dòng `(` `{`, sau `cmd /c`, `powershell -c`, `&`, `sudo`);
# mã Python / Node / .NET xoá tệp xét ở bất kỳ đâu trong lệnh.
DONG_TU_XOA = {"rm", "del", "erase", "rd", "rmdir", "ri", "remove-item", "unlink", "shred", "srm", "trash", "trash-put"}
TIEN_TO_LENH = {"cmd", "/c", "/k", "cmd.exe", "powershell", "powershell.exe", "pwsh", "pwsh.exe", "-c", "-command", "&", "sudo",
                "xargs", "exec", "call", "start", "-noprofile", "-nop"}
MA_XOA = re.compile(r"(?i)\bos\.(?:remove|unlink|rmdir|removedirs)\s*\(|\bshutil\.rmtree\s*\(|\.unlink\s*\(|\.rmdir\s*\("
                    r"|\b(?:unlinkSync|rmSync|rmdirSync)\b|\bfs(?:\.promises)?\.(?:rm|unlink|rmdir)\s*\(|\brimraf\b"
                    r"|\[(?:system\.)?io\.(?:file|directory)\]::delete|\bsend2trash\b|\bfind\b[^|;&]*\s-delete\b"
                    r"|\bgit\s+clean\b|\bremove-item\b|\bget-childitem\b[^;]*\|\s*(?:ri|del|rm)\b")


def lenh_xoa_tep(lenh):
    """Lệnh Bash/PowerShell có xoá tệp không ⇒ chữ khớp (để báo) hoặc None."""
    m = MA_XOA.search(lenh)
    if m:
        return m.group(0).strip()
    for doan in re.split(r"(?:\|\||&&|[;|\n(){}]|`n)", lenh):
        for tu in re.split(r"\s+", doan.strip().strip("\"'")):
            t = tu.strip("\"'").lower()
            if t.endswith(".exe") and t[:-4] in DONG_TU_XOA:
                t = t[:-4]
            if t in DONG_TU_XOA:
                return tu
            if t not in TIEN_TO_LENH:
                break
    return None


def chan_xoa(cong_cu, chu):
    sys.stderr.write(f"Guardrail đã chặn lệnh {cong_cu} xoá tệp (`{chu}`). Vì sao: AI không xoá tệp — lệnh xoá không có trong quyền "
                     "cho sẵn nên chủ bị hỏi giữa chừng, và xoá nhầm là mất hẳn. Làm thay: tệp nháp / tệp thừa ⇒ "
                     "`py -B cong-cu/doi_vao_tam.py <tệp>` (dời vào `_tam/_to_delete/<ngày>/`, chủ tự xoá khi muốn); tệp đã ở "
                     "`_tam/` ⇒ để nguyên; chủ muốn xoá hẳn ⇒ nói chủ tự xoá. Ghi tên tệp vào dòng \"Rác: …\" của khối báo về. "
                     "Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


# (vòng 13 · KX47–KX50, chốt 15/12/2026) LÀM RỖNG tệp được bảo vệ = XOÁ: `Clear-Content`/`clc`, `truncate -s 0`,
# `Set-Content <tệp> ''`, `type nul > <tệp>`, `: > <tệp>`, `cp /dev/null <tệp>`, `New-Item -Force`, `.WriteAllText(<tệp>, '')`…
# không xoá tệp nhưng mất hết chữ. Mọi phiên. Tệp được bảo vệ: phiếu, hồ sơ, sổ, báo cáo, luật khung (AGENTS/CLAUDE/README/
# HUONG-DAN/LUAT-*), cài đặt — tên so sau khi bỏ dấu, không phân biệt hoa thường; ký tự đại diện (`*.md`, `*`) coi như trúng.
# Chuyển hướng ghi đè `>` (không phải `>>`) vào tệp được bảo vệ cũng chặn (ghi đè bằng chuyển hướng = mất bản cũ không dấu vết).
_BV = (r"(?:agents|claude(?:\.local)?|readme|huong-dan|cai-dat|an-le|mau-phieu|dac-ta|nap-phong|kiem-chung|tra-cuu|phieu|bao-cao"
       r"|tien-do|so|so-chung|ho-so-doanh-nghiep[^/\\\s'\"]*|luat[^/\\\s'\"]*|[^/\\\s'\"]*-luat-[^/\\\s'\"]*)\.md"
       r"|nop-bai\.csv|so-song\.csv|viec-cu\.tsv|settings(?:\.local)?\.json")
TEN_BV = re.compile(r"(?i)(?:^|[/\\'\"\s=(,])(?:" + _BV + r")(?=$|[\s'\";&|),])")
_DICH = r"\s*['\"]?([^\s;&|<>'\"]+)"
LAM_RONG = [
    re.compile(r"(?i)(?<![\w-])(?:clear-content|clc)(?![\w-])([^;&|\n]*)"),
    re.compile(r"(?i)(?<![\w-])truncate(?![\w-])([^;&|\n]*)"),
    re.compile(r"(?i)(?<![\w-])(?:set-content|sc|out-file)(?![\w-])([^;&|\n]*)"),
    re.compile(r"(?i)(?<![\w-])(?:new-item|ni)(?![\w-])([^;&|\n]*-f(?:orce)?\b[^;&|\n]*)"),
    re.compile(r"(?i)(?<![\w-])(?:cp|copy|copy-item|cpi|cat|type|gc|get-content)\s+[^;&|\n]*?(?:/dev/null|\bnul\b|\$null)([^;&|\n]*)"),
    re.compile(r"(?i)(?<![>&])(?:\d|&)?>(?!>|&)" + _DICH),
    re.compile(r"(?i)\b(?:writealltext|writeallbytes|writealllines|writefilesync|write_text|write_bytes|truncate)\s*\(([^)]*)\)"),
    re.compile(r"(?i)\bopen\s*\(([^)]*,\s*(?:mode\s*=\s*)?['\"]w[b+t]*['\"][^)]*)\)"),
    re.compile(r"(?i)([^\s;&|'\"(]+['\"]?\s*\)?)\s*\.\s*(?:write_text|write_bytes|truncate)\s*\("),
]


def lenh_lam_rong(lenh):
    """Lệnh Bash/PowerShell làm rỗng / ghi đè tệp được bảo vệ ⇒ chữ khớp (để báo) hoặc None."""
    phang = bo_dau(lenh or "").replace("`", "")
    phang = re.sub(r"\d?>\s*&?\s*(?:/dev/null|\$null|nul)\b", " ", phang, flags=re.I)  # 2>/dev/null, >$null: không ghi tệp
    for mau in LAM_RONG:
        for m in mau.finditer(phang):
            doan = m.group(1) or ""
            if TEN_BV.search(" " + doan) or (mau is not LAM_RONG[5] and re.search(r"(?<![\w.])\*(?:\.md)?(?![\w])", doan)):
                return m.group(0).strip()[:80]
    return None


def chan_lam_rong(cong_cu, chu):
    sys.stderr.write(f"Guardrail đã chặn lệnh {cong_cu} làm rỗng / ghi đè tệp được bảo vệ (`{chu}`). Vì sao: phiếu, hồ sơ, sổ, báo cáo, "
                     "luật khung là bằng chứng và luật của khung — làm rỗng hay ghi đè chúng cũng mất như xoá (chốt 15/12/2026). "
                     "Làm thay: hồ sơ ⇒ máy `dien`; sổ ⇒ `ghi_nhat_ky.py`; tệp nháp ⇒ `py -B cong-cu/doi_vao_tam.py <tệp>`; cần đổi "
                     "nội dung tệp khung ⇒ báo chủ. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


# (vòng 12 · BH26 G12) AI tự `Start-Process` mở trang tổng kết: cửa sổ bật lên giữa chừng, lệnh mở không có trong quyền cho
# sẵn (chủ bị hỏi). Mọi phiên: lệnh mở bằng ứng dụng mặc định (Start-Process/saps/start/Invoke-Item/ii/explorer/xdg-open/open/
# rundll32 · webbrowser.open · os.startfile) trỏ tệp .html/.htm hay thư mục tong-ket ⇒ chặn, chỉ về "báo đường dẫn".
MO_TRANG = re.compile(
    r"(?i)(?:(?<![\w-])(?:start-process|saps|start|invoke-item|ii|explorer(?:\.exe)?|xdg-open|open|rundll32(?:\.exe)?)(?![\w-])"
    r"|\bwebbrowser\.open(?:_new(?:_tab)?)?\s*\(|\bos\.startfile\s*\(|\bwebbrowser\b)[^;&|\n]*?"
    r"(?:\.html?(?![\w-])|tong-ket)")


def lenh_mo_trang(lenh):
    """Lệnh Bash/PowerShell mở trang .html / thư mục tong-ket bằng ứng dụng mặc định ⇒ chữ khớp, hoặc None."""
    m = MO_TRANG.search(lenh or "")
    return m.group(0).strip() if m else None


def chan_mo_trang(cong_cu, chu):
    sys.stderr.write(f"Guardrail đã chặn lệnh {cong_cu} tự mở trang trên máy chủ (`{chu[:120]}`). Vì sao: cửa sổ trình duyệt bật lên "
                     "giữa chừng làm chủ giật mình, và lệnh mở không có trong quyền cho sẵn nên chủ bị hỏi. Làm thay: KHÔNG mở — "
                     "báo chủ đường dẫn tệp (vd `dieu-phoi/quy-trinh/tong-ket/<MÃ>.html`) để chủ tự bấm đúp mở. "
                     "Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


# (vòng 12 · BH26 G7) Điều phối sửa tay hồ sơ và sổ: mỗi lần Edit là một lần chủ bị hỏi quyền, và bỏ lớp kiểm của máy.
# Ở MỌI phiên: hồ sơ doanh nghiệp chỉ ghi bằng máy (`khoi_tao.py dien` · Bản Miễn phí `nap_du_lieu.py dien`); dòng nhật ký
# (`- YYYY-MM-DD · … · → …`) vào `dieu-phoi/so-chung.md` / `phong/*/so.md` chỉ ghi bằng `ghi_nhat_ky.py` (quyền cho sẵn, máy
# kiểm đúng mẫu). Sửa mục khác của sổ (📌 VIỆC CÒN MỞ, án lệ) vẫn Edit được.
TEN_HO_SO = "ho-so-doanh-nghiep.md"
RE_DONG_NK = re.compile(r"^\s*-\s*\d{4}-\d{2}-\d{2}\s*·.*·\s*→\s*\S")
SO_NHAT_KY = re.compile(r"(?i)(?:^|/)(?:phong/[^/]+/so\.md|dieu-phoi/so-chung\.md)$")
_HS = r"ho-so-doanh-nghiep\.md"
GHI_HO_SO_TRONG_LENH = re.compile(
    r"(?i)(?:\d|\*)?>>?\s*['\"]?[^\s;&|<>'\"]*" + _HS
    + r"|(?:set-content|add-content|out-file|tee-object|\btee\b|\bsc\b|\bac\b)[^;&|\n]*" + _HS
    + r"|\bsed\b[^;&|\n]*\s-i[^;&|\n]*" + _HS
    + r"|" + _HS + r"['\"]?\s*\)?\s*\.\s*(?:write_text|write_bytes)"
    + r"|open\s*\([^)]*" + _HS + r"[^)]*,\s*(?:mode\s*=\s*)?['\"][a-z]*[wax+]"
    + r"|(?:\bmv\b|\bcp\b|move-item|copy-item|rename-item|\bmove\b|\bcopy\b|\bren\b|\bmi\b|\bcpi\b|\brni\b)[^;&|\n]*\s['\"]?"
      r"[^\s;&|'\"]*" + _HS + r"['\"]?(?:\s+-force)?\s*(?:$|[;&|\n])")


def la_ho_so(p, cwd):
    """Tệp là `HO-SO-DOANH-NGHIEP.md` ở gốc dự án (mọi dạng: nguyên văn, tuyệt đối, realpath, tên 8.3)."""
    goc = tim_goc(cwd)
    for x in cac_dang(p, cwd):
        x = x.replace("\\", "/")
        if bo_dau(x.rsplit("/", 1)[-1]).lower() != TEN_HO_SO:
            continue
        if not goc:
            return True
        try:
            if os.path.normcase(os.path.realpath(os.path.dirname(x) or ".")) == os.path.normcase(os.path.realpath(goc)):
                return True
        except Exception:  # noqa: BLE001
            return True
    return False


def lenh_ghi_ho_so(lenh):
    """Lệnh Bash/PowerShell ghi đè / chép đè / sửa tại chỗ hồ sơ ⇒ True (đọc hồ sơ, chạy máy dien ⇒ False)."""
    phang = bo_dau(bo_ra_tam(lenh)).replace("\\", "/")
    return bool(GHI_HO_SO_TRONG_LENH.search(phang))


def doc_tep(p):
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def dong_nhat_ky_moi(cong_cu, vao, p, cwd):
    """Write/Edit/MultiEdit vào sổ có thêm dòng nhật ký mới (dòng chưa có trong phần bị thay) ⇒ dòng đó, không thì None."""
    if not any(SO_NHAT_KY.search(bo_dau(x).replace("\\", "/")) for x in cac_dang(p, cwd)):
        return None
    if cong_cu == "Edit":
        cap = [(vao.get("old_string") or "", vao.get("new_string") or "")]
    elif cong_cu == "MultiEdit":
        cap = [(e.get("old_string") or "", e.get("new_string") or "") for e in (vao.get("edits") or []) if isinstance(e, dict)]
    elif cong_cu == "Write":
        tuyet = p if os.path.isabs(p) else os.path.join(cwd or os.getcwd(), p)
        cap = [(doc_tep(tuyet), vao.get("content") or "")]
    else:
        return None
    for cu, moi in cap:
        cu_dong = {d.strip() for d in str(cu).splitlines()}
        for d in str(moi).splitlines():
            if RE_DONG_NK.match(d) and d.strip() not in cu_dong:
                return d.strip()
    return None


def chan_ho_so(cach, p, cwd):
    goc = tim_goc(cwd) or cwd or os.getcwd()
    if os.path.isfile(os.path.join(goc, "phong", "khoi-tao", "cong-cu", "khoi_tao.py")):
        lam = ("chạy lại `/khoi-tao` (máy in LẦN HAI): Write lời chủ NGUYÊN VĂN vào `phong/khoi-tao/tra-loi/TRA-LOI-<giờ>.md`, "
               "o.json chỉ chứa ô cần đổi, rồi `py -B phong/khoi-tao/cong-cu/khoi_tao.py dien <o.json> --tra-loi <tệp>`")
    else:
        lam = ("chạy lại `/nap-du-lieu`: Write lời chủ NGUYÊN VĂN vào `dieu-phoi/ho-so-cu/TRA-LOI-<giờ>.md`, o.json chỉ chứa ô cần "
               "đổi, rồi `py -B cong-cu/nap_du_lieu.py dien <o.json> --tra-loi <tệp>`")
    sys.stderr.write(f"Guardrail đã chặn {cach} sửa thẳng hồ sơ doanh nghiệp `{p}`. Vì sao: hồ sơ chỉ ghi bằng máy — máy kiểm "
                     "lời chủ (không bịa, không số điện thoại/số tài khoản, đúng ngành) và đồng bộ máy chấm; sửa tay thì bỏ "
                     "lớp kiểm đó và chủ bị hỏi quyền mỗi lần. Làm thay: " + lam + ". Ô nào chủ chưa nói ⇒ hỏi chủ đúng ô "
                     "đó, ⛔ tự ghi \"không\" / \"chưa có\" thay chủ. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


def chan_nhat_ky(cong_cu, p, dong):
    so = p.replace("\\", "/")
    them = "" if so.lower().endswith("so-chung.md") else " --so " + re.sub(r"(?i)^.*?(phong/[^/]+/so\.md)$", r"\1", so)
    sys.stderr.write(f"Guardrail đã chặn {cong_cu} ghi dòng nhật ký vào sổ `{p}`. Vì sao: dòng nhật ký ghi bằng máy "
                     "`ghi_nhat_ky.py` — máy kiểm đúng mẫu và có quyền cho sẵn; Edit tay thì mỗi dòng là một lần chủ bị hỏi "
                     "quyền. Làm thay (mỗi dòng một lệnh): `py -B dieu-phoi/giao-viec/ghi_nhat_ky.py \"" + dong[:300] + "\"" + them
                     + "`. Sửa mục khác của sổ (📌 VIỆC CÒN MỞ, sổ bài học vận hành) vẫn dùng Edit. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


def chan(ly_do):
    sys.stderr.write(
        "Guardrail đã chặn AI Agent kiểm định " + ly_do + ". Vì sao: luật chấm độc lập của đội — bên chấm không đọc "
        "báo cáo tự khai của AI Agent chuyên môn (tệp `BAO-CAO*`, `TIEN-DO*`, `NOP-BAI*`), để lời tự khen không kéo lệch điểm. "
        "Làm thay: chấm bằng code chấm `kiem_phieu.py` và đọc bài làm trong thư mục `ra/`. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


def chan_but(ly_do):
    sys.stderr.write("Guardrail đã chặn " + ly_do + ". Vì sao: luật một cây bút — chỉ AI Agent điều phối được ghi sổ phòng ban "
                     "và nhật ký của đội, để sổ không bị ghi chồng hay bị bên làm bài tự ghi công. Làm thay: AI Agent chuyên môn "
                     "báo kết quả trong `BAO-CAO.md` và một dòng `NOP-BAI.csv`, AI Agent điều phối đọc rồi tự ghi sổ. "
                     "Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


# (vòng 14 · B.3 · BH27 G-D) BÓC MỘT LỚP VỎ: `bash -c '…'`, `sh -c`, `cmd /c …`, `powershell -c / -Command …` (và pwsh,
# -EncodedCommand) — lệnh bên trong được xét lại bằng ĐÚNG các luật như lệnh ngoài. Chỉ một lớp: vỏ lồng vỏ (`bash -c "cmd /c …"`)
# vẫn bóc được lớp trong nhờ xét cả lệnh ngoài lẫn lệnh trong; không đuổi thêm biến thể (chốt vòng 14).
VO = re.compile(r"""(?ix)(?:^|(?<=[\s;&|(`"']))
    (?:(?:/usr)?/bin/)?(?:bash|sh|zsh|dash|wsl)(?:\.exe)?(?:\s+-[a-z]+)*?\s+-[a-z]*c\b
   |cmd(?:\.exe)?(?:\s+/[a-z])*?\s+/[ck]\b
   |(?:powershell|pwsh)(?:\.exe)?(?:\s+-(?!c\b|co|com|comm|comma|comman|command\b|e\b|en|enc|enco|encod|encode|encoded)[a-z]+(?:\s+(?!-)\S+)?)*?
      \s+-(?P<ps>c|co|com|comm|comma|comman|command|e|ec|en|enc|enco|encod|encode|encoded|encodedc\w*)\b
   |(?:powershell|pwsh)(?:\.exe)?(?=\s+['"]?[^-\s])""")


def boc_vo(lenh):
    """Lệnh bên trong mọi vỏ `bash -c` / `sh -c` / `cmd /c` / `powershell -c` (một lớp) ⇒ danh sách chuỗi lệnh."""
    ra = []
    for m in VO.finditer(lenh or ""):
        sau = lenh[m.end():].lstrip()
        if not sau:
            continue
        if sau[0] in "'\"":
            q = sau[0]
            i, buf = 1, []
            while i < len(sau):
                ch = sau[i]
                if ch == "\\" and q == '"' and i + 1 < len(sau) and sau[i + 1] in '"\\$`':
                    buf.append(sau[i + 1]); i += 2; continue
                if ch == q:
                    if q == '"' and sau[i + 1:i + 2] == '"':      # PowerShell `""` trong chuỗi
                        buf.append('"'); i += 2; continue
                    break
                buf.append(ch); i += 1
            trong = "".join(buf)
            if i + 1 < len(sau) and not (m.group("ps") or "").lower().startswith("e"):
                trong += " " + sau[i + 1:]        # cmd /c "a" b ⇒ phần sau dấu nháy vẫn là lệnh
        else:
            trong = sau
        if (m.group("ps") or "").lower().startswith("e"):    # -EncodedCommand <base64 UTF-16LE>
            import base64
            try:
                trong = base64.b64decode(trong.split()[0]).decode("utf-16-le", "replace")
            except Exception:  # noqa: BLE001
                trong = ""
        if trong.strip():
            ra.append(trong.replace("^", "") if m.group(0).lower().lstrip().startswith("cmd") else trong)
    return ra


def cac_lenh(lenh):
    """Lệnh ngoài + lệnh trong một lớp vỏ (+ bản bỏ dấu mũ `^` của cmd: `d^el` = `del`)."""
    ds = [lenh or ""]
    if "^" in (lenh or ""):
        ds.append(re.sub(r"\^(?=\S)", "", lenh))
    for t in boc_vo(lenh or ""):
        ds.append(t)
        if "^" in t:
            ds.append(re.sub(r"\^(?=\S)", "", t))
    return ds


# (vòng 14 · B.2 · QN2–QN5, chốt 15/12/2026) MÁY NHẬN LỜI CHỦ: máy chỉ ghi khi có lời đồng ý nguyên văn của chủ
# (`khoi_tao.py dien|ap`, `nap_du_lieu.py dien`, `cai_phu_thuoc.py cai|go`, `chay_quy_trinh.py` chạy quy trình). Phiên thợ /
# kiểm định không nói chuyện với chủ ⇒ "lời chủ" thợ gõ là lời tự viết ⇒ chặn ở phiên thợ. `dong_bo_nganh.py --ghi` vẫn cho
# (chốt 15/12/2026 16:49). Phiên Điều phối vẫn chạy được (Claude Code hỏi chủ nếu không có quyền cho sẵn).
MAY_CHU = {"khoi_tao.py": {"dien", "ap"}, "nap_du_lieu.py": {"dien"}, "cai_phu_thuoc.py": {"cai", "go"}}
QT_CHO = ("--danh-sach", "--goi-y", "--help", "-h")


def lenh_may_chu(lenh):
    """Lệnh chạy máy nhận lời chủ ⇒ chữ (để báo), hoặc None."""
    phang = bo_dau(lenh or "").replace("\\", "/")
    for doan in re.split(r"(?:\|\||&&|[;|\n]|`n)", phang):
        tu = [x.strip("\"'(){}") for x in re.findall(r"\"[^\"]*\"|'[^']*'|\S+", doan)]
        for i, t in enumerate(tu):
            ten = t.rsplit("/", 1)[-1].lower()
            sau = [x.lower() for x in tu[i + 1:]]
            if ten in MAY_CHU and any(x in MAY_CHU[ten] for x in sau):
                return f"{ten} {next(x for x in sau if x in MAY_CHU[ten])}"
            if ten == "chay_quy_trinh.py":
                co = [x for x in sau if x.startswith("-")]
                if not co or any(not any(q.startswith(x) and len(x) >= 3 or q == x for q in QT_CHO) for x in co if x != "--ma"):
                    return "chay_quy_trinh.py " + " ".join(co[:3])
    return None


def chan_may_chu(cong_cu, chu):
    sys.stderr.write(f"Guardrail đã chặn: AI Agent chuyên môn / kiểm định chạy máy nhận lời chủ (`{chu}`) bằng {cong_cu}. Vì sao: "
                     "máy này chỉ ghi khi có lời đồng ý NGUYÊN VĂN của chủ shop (hồ sơ, luật phòng, cài/gỡ món, chạy quy trình) — "
                     "agent con không nói chuyện với chủ nên lời đó là lời tự viết. Làm thay: ghi vào khối báo về dòng "
                     "\"Cần chủ: …\" (việc gì, vì sao); AI Agent điều phối hỏi chủ rồi tự chạy máy. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


# (vòng 14 · BH27 G-D ca 7) GHI SỔ BẰNG LỆNH: `Add-Content dieu-phoi/so-chung.md "- 2026-…"` (PowerShell 5.1 ghi mã ANSI ⇒ dòng
# sổ thành chữ hỏng) — mọi phiên. Dòng nhật ký chỉ bằng `ghi_nhat_ky.py`; mục khác của sổ sửa bằng Edit.
_SO_NK = r"(?:dieu-phoi/so-chung|phong/[^/\s'\"]+/so|(?<![\w-])so)\.md"
GHI_SO_TRONG_LENH = re.compile(
    r"(?i)(?:\d|\*)?>>?\s*['\"]?[^\s;&|<>'\"]*" + _SO_NK + r"(?![\w.-])"
    + r"|(?<![\w-])(?:set-content|add-content|out-file|tee-object|tee|sc|ac)(?![\w-])[^;&|\n]*?(?:^|[\s'\"/=])" + _SO_NK + r"(?![\w.-])"
    + r"|" + _SO_NK + r"['\"]?\s*\)?\s*\.\s*(?:write_text|write_bytes|open\s*\(\s*['\"][wa])"
    + r"|open\s*\([^)]*" + _SO_NK + r"[^)]*,\s*(?:mode\s*=\s*)?['\"][a-z]*[wax+]"
    + r"|\[(?:system\.)?io\.file\]::(?:append|write)\w*\s*\([^)]*" + _SO_NK)


def lenh_ghi_so(lenh):
    phang = bo_dau(bo_ra_tam(lenh or "")).replace("\\", "/").replace("`", "")
    m = GHI_SO_TRONG_LENH.search(phang)
    return m.group(0).strip()[:80] if m else None


def chan_ghi_so(cong_cu, chu):
    sys.stderr.write(f"Guardrail đã chặn lệnh {cong_cu} ghi thẳng vào sổ (`{chu}`). Vì sao: dòng nhật ký phải đúng mẫu và đúng "
                     "mã chữ (PowerShell 5.1 ghi mã ANSI ⇒ dòng sổ thành chữ hỏng); ghi bằng lệnh bỏ qua máy kiểm. Làm thay: dòng "
                     "nhật ký ⇒ `py -B dieu-phoi/giao-viec/ghi_nhat_ky.py \"<dòng>\"`; mục khác của sổ (VIỆC CÒN MỞ, sổ bài học vận hành) ⇒ Edit. "
                     "Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


# (vòng 14 · B.4 · QW1/QW3/QW4/QW5) tệp chung ở gốc `dieu-phoi/giao-viec/` (quyền Write/Edit cho sẵn phủ cả thư mục):
# agent con không sửa khuôn phiếu `MAU-PHIEU.md`, README, máy của thư mục; `NOP-BAI.csv` chỉ được NỐI dòng (dòng cũ giữ nguyên).
# Mọi phiên: tệp Python trong giao-viec viết đuôi không phải chữ thường (`x.PY`, `x.Py`) hoặc tên Windows hiểu khác
# (`x.py.`, `x.py `, `x.py::$DATA`) ⇒ chặn — luật `ask` của settings viết `*.py` thường; Windows không phân biệt hoa thường.
DUOI_PY = (".py", ".pyw", ".pyc", ".pyd")


# (vòng 15 · BH28 N18) `giu-lai-khi-nang-cap/VIEC-CU.tsv` = dấu các việc cũ đã ĐẠT, máy nâng cấp ghi; hook Stop không chấm lại việc có
# dấu còn khớp. Sửa dấu ⇒ việc hỏng sau nâng cấp lọt chấm. Mọi phiên: chặn Write/Edit và lệnh nhắc tệp đó mà không phải lệnh chỉ đọc.
TEN_VIEC_CU = re.compile(r"(?i)(?:^|/)viec[-_]?cu\.tsv$")
MAU_VIEC_CU = re.compile(r"(?i)viec[-_?*]?c[u?*][^/\s'\";|&]*\.t[s?*]|giu-lai-khi-nang-cap[/\\][^\s'\";|&]*[*?]")
DOC_THOI = re.compile(r"(?i)^\s*(?:cat|type|gc|get-content|head|tail|more|less|grep|rg|select-string|sls|findstr|wc|ls|dir|"
                      r"get-childitem|gci|test-path)\b")


def la_viec_cu(p, cwd):
    return any(TEN_VIEC_CU.search(bo_dau(x)) for x in cac_dang(p, cwd))


def lenh_ghi_viec_cu(lenh):
    """Lệnh nhắc VIEC-CU.tsv (kể cả ký tự đại diện) mà không phải một lệnh đọc trơn ⇒ chữ để báo, không thì None."""
    phang = bo_dau(bo_ra_tam(lenh or "")).replace("`", "")
    if not MAU_VIEC_CU.search(phang.replace("\\", "/")):
        return None
    doan = [d for d in re.split(r"(?:\|\||&&|[;\n])", phang) if MAU_VIEC_CU.search(d.replace("\\", "/"))]
    if all(DOC_THOI.match(d) and not re.search(r"[>]|\|\s*(?:set-content|add-content|out-file|tee|sc|ac)\b|\s-i\b", d, re.I)
           for d in doan):
        return None
    return MAU_VIEC_CU.search(phang.replace("\\", "/")).group(0)


def chan_viec_cu(cach, p):
    sys.stderr.write(f"Guardrail đã chặn {cach} sửa `{p}`. Vì sao: tệp này máy nâng cấp ghi — dấu của các việc cũ đã ĐẠT; sửa dấu thì "
                     "việc hỏng sau nâng cấp lọt máy chấm. Làm thay: việc nào cần làm lại ⇒ giao việc lại; nghi tệp sai ⇒ báo chủ "
                     "chạy lại NANG-CAP.bat. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


def rel_giao_viec(p, cwd):
    """Đường (tính từ dieu-phoi/giao-viec/) nếu tệp nằm trong đó, không thì None."""
    goc = tim_goc(cwd) or cwd or os.getcwd()
    gv = os.path.normcase(os.path.realpath(os.path.join(goc, "dieu-phoi", "giao-viec")))
    for x in cac_dang(p, cwd):
        try:
            r = os.path.normcase(os.path.realpath(x))
        except Exception:  # noqa: BLE001
            continue
        if r.startswith(gv + os.sep):
            return os.path.relpath(r, gv).replace("\\", "/")
    s = str(p).replace("\\", "/")
    m = re.search(r"(?i)(?:^|/)dieu-phoi/giao-viec/(.+)$", s)
    return m.group(1) if m else None


def la_py_doi_ten(p):
    """Tên tệp là máy Python nhưng viết khác chữ thường / có đuôi Windows bỏ đi ⇒ True."""
    ten = str(p).replace("\\", "/").rsplit("/", 1)[-1]
    goc_ten = re.sub(r"(?::+\$?\w*)+$", "", ten).rstrip(" .")
    if not goc_ten.lower().endswith(DUOI_PY):
        return False
    return goc_ten != ten or not goc_ten.endswith(DUOI_PY)


def noi_dong_csv(cong_cu, vao, p, cwd):
    """Sửa NOP-BAI.csv chỉ NỐI dòng (mọi dòng cũ còn nguyên, đúng thứ tự) ⇒ True."""
    tuyet = p if os.path.isabs(p) else os.path.join(cwd or os.getcwd(), p)
    if cong_cu == "Write":
        cu = doc_tep(tuyet) or ""
        moi = vao.get("content") or ""
        return moi.replace("\r\n", "\n").startswith(cu.replace("\r\n", "\n").rstrip("\n"))
    cap = ([(vao.get("old_string") or "", vao.get("new_string") or "")] if cong_cu == "Edit" else
           [(e.get("old_string") or "", e.get("new_string") or "") for e in (vao.get("edits") or []) if isinstance(e, dict)])
    if vao.get("replace_all"):
        return False
    return bool(cap) and all(o and n.startswith(o) for o, n in cap)


def chan_tep_chung(cong_cu, p, ly_do):
    sys.stderr.write(f"Guardrail đã chặn {cong_cu} `{p}`: {ly_do}. Làm thay: AI Agent chuyên môn chỉ ghi trong `dieu-phoi/giao-viec/<MÃ>/ra/` và "
                     "`<MÃ>/BAO-CAO.md` của đúng việc mình, nộp bài bằng MỘT dòng nối vào cuối `NOP-BAI.csv`; cần đổi khuôn brief giao việc / "
                     "README / máy ⇒ ghi vào khối báo về để AI Agent điều phối hỏi chủ. Bạn không cần làm gì, việc vẫn chạy tiếp.\n")
    sys.exit(2)


def main():
    try:
        sys.stderr.reconfigure(encoding="utf-8")   # console Windows mặc định cp1252 ⇒ lý do chặn thành \uXXXX
    except Exception:  # noqa: BLE001
        pass
    try:
        du_lieu = json.loads(sys.stdin.buffer.read().decode("utf-8", errors="replace") or "{}")
    except Exception as e:  # noqa: BLE001
        sys.stderr.write(f"Guardrail (`chan_loi_khai.py`) không đọc được thông tin Claude Code gửi sang ({e}) nên chặn cho an toàn. "
                         "Thao tác này chưa chạy. Gõ lại yêu cầu; lặp lại nhiều lần thì chụp màn hình dòng này gửi người làm bộ.\n")
        sys.exit(2)
    cong_cu = du_lieu.get("tool_name", "")
    vao = du_lieu.get("tool_input") or {}
    cwd = du_lieu.get("cwd") or os.getcwd()
    # (vòng 4) phiên thợ riêng mở bằng `MO.bat --tho` mang biến MNMD_VAI=tho (và `claude --agent tho` ⇒ agent_type)
    vai = du_lieu.get("agent_type") or (os.environ.get("MNMD_VAI") or "").strip().lower() or None
    lenh_ds = cac_lenh(str(vao.get("command", ""))) if cong_cu in ("Bash", "PowerShell") else []
    for lenh in lenh_ds:                      # (vòng 14 · B.3) lệnh ngoài + lệnh trong một lớp vỏ: cùng một bộ luật
        chu = lenh_xoa_tep(lenh)
        if chu:
            chan_xoa(cong_cu, chu)
        chu = lenh_lam_rong(lenh)
        if chu:
            chan_lam_rong(cong_cu, chu)
        chu = lenh_mo_trang(lenh)
        if chu:
            chan_mo_trang(cong_cu, chu)
        if lenh_ghi_ho_so(lenh):
            chan_ho_so(f"lệnh {cong_cu}", "HO-SO-DOANH-NGHIEP.md", cwd)
        chu = lenh_ghi_so(lenh)
        if chu:
            chan_ghi_so(cong_cu, chu)
        chu = lenh_ghi_viec_cu(lenh)                  # (vòng 15 · N18) mọi phiên
        if chu:
            chan_viec_cu(f"lệnh {cong_cu}", chu)
        if vai in AGENT_CON:
            chu = lenh_may_chu(lenh)
            if chu:
                chan_may_chu(cong_cu, chu)
    if cong_cu in ("Write", "Edit", "MultiEdit", "NotebookEdit"):     # (vòng 12 · G7) mọi phiên
        p = vao.get("file_path") or vao.get("notebook_path") or ""
        if la_ho_so(p, cwd):
            chan_ho_so(cong_cu, p, cwd)
        if la_viec_cu(p, cwd):                        # (vòng 15 · N18)
            chan_viec_cu(cong_cu, p)
        if vai not in AGENT_CON:          # agent con: luật một cây bút ở dưới chặn cả sổ
            dong = dong_nhat_ky_moi(cong_cu, vao, p, cwd)
            if dong:
                chan_nhat_ky(cong_cu, p, dong)
    if cong_cu in ("Write", "Edit", "MultiEdit", "NotebookEdit"):     # (vòng 14 · QW5) mọi phiên
        p = vao.get("file_path") or vao.get("notebook_path") or ""
        if rel_giao_viec(p, cwd) is not None and la_py_doi_ten(p):
            chan_tep_chung(cong_cu, p, "tệp máy Python viết đuôi khác chữ thường hoặc tên Windows hiểu khác (`.PY`, `x.py.`, "
                                       "`x.py::$DATA`) — lách luật hỏi chủ khi ghi máy vào thư mục giao việc; viết đúng `.py` thường để chủ được hỏi")
    if vai in AGENT_CON:
        if cong_cu in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            p = vao.get("file_path") or vao.get("notebook_path") or ""
            r_gv = rel_giao_viec(p, cwd)
            if r_gv is not None and "/" not in r_gv.strip("/"):
                t = bo_dau(r_gv).strip().rstrip(" .").upper()
                if t == "NOP-BAI.CSV":
                    if not noi_dong_csv(cong_cu, vao, p, cwd):
                        chan_tep_chung(cong_cu, p, "agent con sửa / xoá dòng cũ của hộp nộp bài — chỉ được nối thêm dòng của mình")
                else:
                    chan_tep_chung(cong_cu, p, "tệp chung của thư mục giao việc (khuôn brief giao việc, README, máy) — AI Agent chuyên môn không sửa")
            if any(SO.search(bo_dau(x)) for x in cac_dang(p, cwd)):
                chan_but(f"AI Agent chuyên môn hoặc AI Agent kiểm định dùng {cong_cu} sửa sổ hoặc brief giao việc `{p}`")
        if cong_cu in ("Bash", "PowerShell") and any(lenh_con_dung_so(x, cwd) for x in lenh_ds):
            chan_but("AI Agent chuyên môn hoặc AI Agent kiểm định chạy lệnh chạm sổ, brief giao việc hoặc `ghi_nhat_ky.py` (máy ghi nhật ký)")
    if vai != AGENT_CHAN:
        sys.exit(0)

    if cong_cu == "Read":
        if la_loi_khai(vao.get("file_path", ""), cwd):
            chan(f"mở tệp `{vao.get('file_path')}` (báo cáo tự khai)")
    elif cong_cu == "Grep":
        duong = vao.get("path", "")
        if duong and la_loi_khai(duong, cwd):
            chan(f"tìm chữ trong tệp `{duong}` (báo cáo tự khai)")
        if MAU_LOI_KHAI.search(bo_dau(vao.get("glob", ""))):
            chan(f"tìm chữ trong các tệp khớp mẫu `{vao.get('glob')}` (mẫu nhắm báo cáo tự khai)")
        if thu_muc_co_loi_khai(duong, cwd):
            chan(f"tìm chữ trong cả thư mục `{duong or cwd}` (trong đó có báo cáo tự khai) — tìm thẳng trong `ra/` hoặc một tệp bài làm")
    elif cong_cu == "Glob":
        if MAU_LOI_KHAI.search(bo_dau(vao.get("pattern", ""))) or MAU_LOI_KHAI.search(bo_dau(vao.get("path", ""))):
            chan(f"liệt kê tệp theo mẫu `{vao.get('pattern')}` trong `{vao.get('path', '')}` (mẫu nhắm báo cáo tự khai)")
        if glob_khop_loi_khai(str(vao.get("pattern", "")), vao.get("path", ""), cwd):
            chan(f"liệt kê tệp theo mẫu `{vao.get('pattern')}` (mẫu trúng báo cáo tự khai, vd `BAO*`) — liệt kê thẳng trong `ra/` bằng mẫu không trúng các tệp này")
    elif cong_cu in ("Bash", "PowerShell"):   # 30/11 (vá sau BH17): PowerShell (Windows) xử như Bash — trước đó lọt qua
        hop_le, vi_sao = lenh_cham_hop_le(str(vao.get("command", "")), cong_cu, cwd)
        if not hop_le:
            chan(f"chạy lệnh {cong_cu} ({vi_sao}) — chỉ được chạy đúng một lệnh đơn `py -B dieu-phoi/giao-viec/kiem_phieu.py <brief> <thư mục bài làm>` "
                 "(macOS/Linux: `python3`), không nối thêm lệnh, không ký tự đại diện; xem tệp bài làm thì dùng Read")
    sys.exit(0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""chan_loi_khai.py — hook PreToolUse (khung 1.2c, BH5 23/11/2026).

CHẶN CỨNG agent con `nghiem-thu` đọc lời khai của thợ: file tên BAO-CAO*, TIEN-DO*, NOP-BAI*
(mọi cách viết: / hay \\, hoa/thường, - _ cách hay dính liền, tên ngắn 8.3 của Windows).
Agent khác (Điều phối, tho) ⇒ cho qua ngay, không đụng gì.
(BH5b 24/11) LUẬT MỘT CÂY BÚT bằng máy: agent con `tho` và `nghiem-thu` ⇒ chặn Write/Edit vào sổ
(`phong/*/so.md`, `phong/*/NAP-PHONG.md`, `dieu-phoi/so-chung.md`, `dieu-phoi/SO-SONG.csv`) và chặn Bash gọi `ghi_nhat_ky.py`.
Phiên chính (Điều phối, không có agent_type) ⇒ cho qua.

Luật cho nghiem-thu:
  Read  ⇒ chặn nếu file là lời khai.
  Grep  ⇒ chặn nếu đích là file lời khai, hoặc là THƯ MỤC có chứa file lời khai (grep thư mục = đọc nội dung lời khai);
          chặn nếu tham số glob nhắm lời khai. Grep thẳng vào `ra/` hay một file đầu ra ⇒ cho qua.
  Glob  ⇒ chặn nếu mẫu hoặc đường dẫn nhắm tên lời khai (Glob chỉ trả tên file, không trả nội dung).
  Bash  ⇒ chỉ cho chạy máy nghiệm thu: `py|python3|python -B …/kiem_phieu.py <phiếu> <đầu ra> [--json]`, một lệnh đơn,
          không nối/chuyển hướng, không nhắc tên lời khai. Mọi lệnh khác ⇒ chặn (cat/type/more đều đọc được lời khai).
  PowerShell ⇒ như Bash (30/11: trước đó lọt, dù agent nghiem-thu không được cấp PowerShell).
  Công cụ khác ⇒ cho qua (agent chỉ có Read, Glob, Grep, Bash).

(Vòng 4, 13/12/2026 — vá lỗ Duet A phá thử, ca K1–K7):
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
# (vòng 7, Duet A X8/K4) Trong `giao-viec/<MÃ>/ra/` là bài làm: chủ đặt "báo cáo doanh thu" thì đầu ra tên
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
GHI_PHIEU_TRONG_LENH = re.compile(r"(?i)(?:>|\btee\b|\s-i\b|set-content|add-content|out-file|\bmv\b|\bcp\b|\brm\b|\bdel\b).*phieu\.md"
                                  r"|phieu\.md.*(?:>|\btee\b)")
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
    if MAU_SO_TRONG_LENH.search(phang) or GHI_PHIEU_TRONG_LENH.search(phang):
        return True
    tu = [x for x in re.split(r"[\s;&|<>()=]+", phang) if KY_TU_DAI_DIEN.search(x)]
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
    if vai in AGENT_CON:
        if cong_cu in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            p = vao.get("file_path") or vao.get("notebook_path") or ""
            if any(SO.search(bo_dau(x)) for x in cac_dang(p, cwd)):
                chan_but(f"AI Agent chuyên môn hoặc AI Agent kiểm định dùng {cong_cu} sửa sổ hoặc brief giao việc `{p}`")
        if cong_cu in ("Bash", "PowerShell") and lenh_con_dung_so(str(vao.get("command", "")), cwd):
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

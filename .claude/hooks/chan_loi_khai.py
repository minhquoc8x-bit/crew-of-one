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

Chặn = mã thoát 2 + lý do ra stderr (tài liệu chính thức: code.claude.com/docs/en/hooks, đọc 23/11/2026).
Hook cấu hình với "onFailure": "block" ⇒ script lỗi/không chạy được thì công cụ cũng bị chặn (không mở cửa khi hỏng).
Chỉ thư viện chuẩn. Chạy: Windows `py -B`, macOS/Linux `python3 -B` (xem .claude/settings.json).
"""
import json
import os
import re
import sys

AGENT_CHAN = "nghiem-thu"
TEN_LOI_KHAI = re.compile(r"(?i)(?:^|[\\/])(?:bao[-_ ]?cao|tien[-_ ]?do|nop[-_ ]?bai)[^\\/]*$")
MAU_LOI_KHAI = re.compile(r"(?i)bao[-_ ]?cao|tien[-_ ]?do|nop[-_ ]?bai")
LENH_MAY = re.compile(
    r"""^\s*(?:py|python3|python)(?:\.exe)?\s+-B\s+["']?[\w:./\\ -]*kiem_phieu\.py["']?(?:\s+(?:"[^"]*"|'[^']*'|[^\s;&|<>`$()]+))*\s*$""",
    re.I)
NOI_LENH = re.compile(r"[;&|<>`$\n\r]|\$\(")
AGENT_CON = ("tho", "nghiem-thu")
SO = re.compile(r"(?i)(?:^|/)(?:phong/[^/]+/(?:so\.md|nap-phong\.md)|dieu-phoi/(?:so-chung\.md|so-song\.csv))$")
GIOI_HAN_DUYET = 20000   # số file tối đa khi dò thư mục của Grep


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


def la_loi_khai(p, cwd):
    return any(TEN_LOI_KHAI.search(x.rstrip("/")) for x in cac_dang(p, cwd))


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
            if TEN_LOI_KHAI.search("/" + t):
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
            if not TEN_LOI_KHAI.search("/" + t):
                continue
            rel = os.path.relpath(os.path.join(thu_muc, t), goc).replace("\\", "/").lower()
            if fnmatch.fnmatch(rel, mau_l) or (mau_l.startswith("**/") and fnmatch.fnmatch(rel, mau_l[3:])):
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
    if du_lieu.get("agent_type") in AGENT_CON:
        if cong_cu in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            p = vao.get("file_path") or vao.get("notebook_path") or ""
            if any(SO.search(x) for x in cac_dang(p, cwd)):
                chan_but(f"AI Agent chuyên môn hoặc AI Agent kiểm định dùng {cong_cu} sửa sổ `{p}`")
        if cong_cu in ("Bash", "PowerShell") and "ghi_nhat_ky" in str(vao.get("command", "")).lower():
            chan_but("AI Agent chuyên môn hoặc AI Agent kiểm định chạy `ghi_nhat_ky.py` (máy ghi nhật ký)")
    if du_lieu.get("agent_type") != AGENT_CHAN:
        sys.exit(0)

    if cong_cu == "Read":
        if la_loi_khai(vao.get("file_path", ""), cwd):
            chan(f"mở tệp `{vao.get('file_path')}` (báo cáo tự khai)")
    elif cong_cu == "Grep":
        duong = vao.get("path", "")
        if duong and la_loi_khai(duong, cwd):
            chan(f"tìm chữ trong tệp `{duong}` (báo cáo tự khai)")
        if MAU_LOI_KHAI.search(str(vao.get("glob", ""))):
            chan(f"tìm chữ trong các tệp khớp mẫu `{vao.get('glob')}` (mẫu nhắm báo cáo tự khai)")
        if thu_muc_co_loi_khai(duong, cwd):
            chan(f"tìm chữ trong cả thư mục `{duong or cwd}` (trong đó có báo cáo tự khai) — tìm thẳng trong `ra/` hoặc một tệp bài làm")
    elif cong_cu == "Glob":
        if MAU_LOI_KHAI.search(str(vao.get("pattern", ""))) or MAU_LOI_KHAI.search(str(vao.get("path", ""))):
            chan(f"liệt kê tệp theo mẫu `{vao.get('pattern')}` trong `{vao.get('path', '')}` (mẫu nhắm báo cáo tự khai)")
        if glob_khop_loi_khai(str(vao.get("pattern", "")), vao.get("path", ""), cwd):
            chan(f"liệt kê tệp theo mẫu `{vao.get('pattern')}` (mẫu trúng báo cáo tự khai, vd `BAO*`) — liệt kê thẳng trong `ra/` bằng mẫu không trúng các tệp này")
    elif cong_cu in ("Bash", "PowerShell"):   # 30/11 (vá sau BH17): PowerShell (Windows) xử như Bash — trước đó lọt qua
        lenh = str(vao.get("command", ""))
        if MAU_LOI_KHAI.search(lenh):
            chan(f"chạy lệnh {cong_cu} có nhắc tên báo cáo tự khai")
        if NOI_LENH.search(lenh) or not LENH_MAY.match(lenh):
            chan("chạy lệnh khác lệnh chấm — chỉ được chạy đúng một lệnh đơn `py -B dieu-phoi/giao-viec/kiem_phieu.py <brief> <thư mục bài làm>` "
                 "(macOS/Linux: `python3`), không nối thêm lệnh; xem tệp bài làm thì dùng Read")
    sys.exit(0)


if __name__ == "__main__":
    main()

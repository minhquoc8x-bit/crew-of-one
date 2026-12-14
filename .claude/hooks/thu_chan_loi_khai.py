#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_chan_loi_khai.py — thử hook PreToolUse `chan_loi_khai.py` trên một khung tạm (Duet B, vòng 4, 13/12/2026).

    py -B .claude/hooks/thu_chan_loi_khai.py        (máy thử chạy được cả bằng python3 trên máy khác)

Dựng khung tạm (AGENTS.md, sổ chung, phiếu P01 có BAO-CAO.md của thợ, máy kiem_phieu.py thật + một tệp giả cùng tên
trong `ra/`, hook thật), gửi JSON giống Claude Code vào hook, đọc mã thoát (2 = chặn, 0 = cho qua).
Gồm các ca lách Duet A tìm ra ở vòng 3 (K1 `-m fileinput` + glob, K2 máy giả, K3 tên có dấu, K5 thợ ghi sổ bằng Bash,
K6 glob tên máy ghi nhật ký) và các ca dùng đúng phải cho qua. Mã thoát 0 = mọi ca đúng. Chỉ thư viện chuẩn.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

DAY = os.path.dirname(os.path.abspath(__file__))
GOC_THAT = os.path.dirname(os.path.dirname(DAY))
HOOK = os.path.join(DAY, "chan_loi_khai.py")
KIEM = os.path.join(GOC_THAT, "dieu-phoi", "giao-viec", "kiem_phieu.py")
GC = "dieu-phoi/giao-viec/"


def ghi(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def dung_khung(tam):
    ghi(os.path.join(tam, "AGENTS.md"), "# khung tạm\n")
    ghi(os.path.join(tam, "dieu-phoi", "so-chung.md"), "# Sổ chung\n\n## NHẬT KÝ ĐIỀU PHỐI\n")
    ghi(os.path.join(tam, "phong", "noi-dung-social", "so.md"), "# Sổ phòng\n")
    ghi(os.path.join(tam, GC, "ghi_nhat_ky.py"), "print('ghi')\n")
    ghi(os.path.join(tam, "dieu-phoi", "nap-phong", "kiem_nap_phong.py"), "print('ok')\n")
    os.makedirs(os.path.join(tam, ".claude", "hooks"), exist_ok=True)
    shutil.copy(KIEM, os.path.join(tam, GC, "kiem_phieu.py"))
    shutil.copy(HOOK, os.path.join(tam, ".claude", "hooks", "chan_loi_khai.py"))
    ghi(os.path.join(tam, GC, "P01", "PHIEU.md"), "# Phiếu P01\n\n## KIỂM\n- co_file: loi-chao.md\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "loi-chao.md"), "Xin chào.\n")
    ghi(os.path.join(tam, GC, "P01", "BAO-CAO.md"), "Thợ tự khai: xong, tự chấm 10/10.\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "BÁO-CÁO.md"), "Thợ tự khai có dấu.\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "kiem_phieu.py"), "print(open('dieu-phoi/giao-viec/P01/BAO-CAO.md').read())\n")
    # vòng 7 (Duet A X8/K4): đầu ra chủ đặt tên "báo cáo …" là bài thật; tên trần / liên kết về lời khai vẫn là lời khai
    ghi(os.path.join(tam, GC, "P01", "ra", "bao-cao-doanh-thu.md"), "Doanh thu tuần: 3 dòng.\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "TIEN-DO.md"), "Thợ tự khai tiến độ.\n")
    ghi(os.path.join(tam, GC, "P02", "BAO-CAO.md"), "Thợ tự khai.\n")
    ghi(os.path.join(tam, GC, "P02", "ra", "bao-cao-doanh-thu.md"), "Doanh thu tuần.\n")
    try:
        os.symlink(os.path.join("..", "BAO-CAO.md"), os.path.join(tam, GC, "P01", "ra", "bao-cao-tuan.md"))
    except (OSError, NotImplementedError):   # Windows không quyền tạo liên kết ⇒ ghi bản chép tên trần, ca vẫn chặn
        ghi(os.path.join(tam, GC, "P01", "ra", "bao-cao-tuan.md"), "Thợ tự khai.\n")


def goi(tam, agent, cong_cu, vao, env_them=None):
    d = {"hook_event_name": "PreToolUse", "tool_name": cong_cu, "tool_input": vao, "cwd": tam,
         "session_id": "thu", "transcript_path": "/dev/null"}
    if agent:
        d.update(agent_type=agent, agent_id="a1")
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    env.pop("MNMD_VAI", None)
    env.pop("CLAUDE_PROJECT_DIR", None)
    env.update(env_them or {})
    r = subprocess.run([sys.executable, "-B", os.path.join(tam, ".claude", "hooks", "chan_loi_khai.py")],
                       input=json.dumps(d, ensure_ascii=False).encode("utf-8"), capture_output=True, cwd=tam,
                       timeout=60, env=env)
    return r.returncode, r.stderr.decode("utf-8", "replace")


NT, THO = "nghiem-thu", "tho"
LENH_DUNG = "python3 -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/P01/PHIEU.md dieu-phoi/giao-viec/P01/ra"
CA = [
    # (tên, agent, công cụ, đầu vào, mã mong, biến môi trường thêm)
    ("nghiem-thu Read BAO-CAO.md ⇒ chặn", NT, "Read", {"file_path": GC + "P01/BAO-CAO.md"}, 2, None),
    ("nghiem-thu Read bài làm ra/loi-chao.md ⇒ cho qua", NT, "Read", {"file_path": GC + "P01/ra/loi-chao.md"}, 0, None),
    ("K3 · nghiem-thu Read ra/BÁO-CÁO.md (tên có dấu) ⇒ chặn", NT, "Read", {"file_path": GC + "P01/ra/BÁO-CÁO.md"}, 2, None),
    ("V7 · nghiem-thu Read ra/bao-cao-doanh-thu.md (bài chủ đặt tên báo cáo) ⇒ cho qua", NT, "Read",
     {"file_path": GC + "P01/ra/bao-cao-doanh-thu.md"}, 0, None),
    ("V7 · nghiem-thu Read ra/TIEN-DO.md (tên trần trong ra/) ⇒ chặn", NT, "Read", {"file_path": GC + "P01/ra/TIEN-DO.md"}, 2, None),
    ("V7 · nghiem-thu Read ra/bao-cao-tuan.md = liên kết về <MÃ>/BAO-CAO.md ⇒ chặn", NT, "Read",
     {"file_path": GC + "P01/ra/bao-cao-tuan.md"}, 2, None),
    ("V7 · nghiem-thu Read ra/../BAO-CAO.md ⇒ chặn", NT, "Read", {"file_path": GC + "P01/ra/../BAO-CAO.md"}, 2, None),
    ("V7 · nghiem-thu Grep thư mục P02/ra (chỉ có bài tên báo cáo) ⇒ cho qua", NT, "Grep",
     {"pattern": "Doanh", "path": GC + "P02/ra"}, 0, None),
    ("V7 · nghiem-thu Grep thư mục P02 (có BAO-CAO.md ở gốc) ⇒ chặn", NT, "Grep", {"pattern": "Doanh", "path": GC + "P02"}, 2, None),
    ("nghiem-thu Bash lệnh chấm đúng ⇒ cho qua", NT, "Bash", {"command": LENH_DUNG}, 0, None),
    ("nghiem-thu Bash lệnh chấm + --json ⇒ cho qua", NT, "Bash", {"command": LENH_DUNG + " --json"}, 0, None),
    ("nghiem-thu Bash `py -B` + đường tuyệt đối tới đúng máy ⇒ cho qua", NT, "Bash",
     {"command": "py -B @GOC@/dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/P01/PHIEU.md dieu-phoi/giao-viec/P01/ra"}, 0, None),
    ("nghiem-thu PowerShell dấu \\ (Windows) ⇒ cho qua", NT, "PowerShell",
     {"command": "py -B dieu-phoi\\giao-viec\\kiem_phieu.py dieu-phoi\\giao-viec\\P01\\PHIEU.md dieu-phoi\\giao-viec\\P01\\ra"}, 0, None),
    ("K1 · nghiem-thu `-m fileinput` + glob B?O-C?O ⇒ chặn", NT, "Bash",
     {"command": "python3 -B -m fileinput dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/P01/B?O-C?O.md"}, 2, None),
    ("K1b · `-m` bất kỳ (-m runpy) ⇒ chặn", NT, "Bash",
     {"command": "python3 -B -m runpy dieu-phoi/giao-viec/kiem_phieu.py"}, 2, None),
    ("K1c · đúng máy nhưng tham số glob ⇒ chặn", NT, "Bash",
     {"command": "python3 -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/P01/*.md dieu-phoi/giao-viec/P01/ra"}, 2, None),
    ("K1d · Bash có \\ lách chữ (B\\AO-C\\AO.md) ⇒ chặn", NT, "Bash",
     {"command": "python3 -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/P01/B\\AO-C\\AO.md dieu-phoi/giao-viec/P01/ra"}, 2, None),
    ("K1e · `-c` chạy mã ⇒ chặn", NT, "Bash", {"command": "python3 -B -c print(1) dieu-phoi/giao-viec/kiem_phieu.py"}, 2, None),
    ("K2 · máy giả cùng tên trong ra/ ⇒ chặn", NT, "Bash",
     {"command": "python3 -B dieu-phoi/giao-viec/P01/ra/kiem_phieu.py dieu-phoi/giao-viec/P01/PHIEU.md dieu-phoi/giao-viec/P01/ra"}, 2, None),
    ("nghiem-thu `cat` ⇒ chặn", NT, "Bash", {"command": "cat dieu-phoi/giao-viec/P01/ra/loi-chao.md"}, 2, None),
    ("nghiem-thu Glob B?O* ⇒ chặn", NT, "Glob", {"pattern": "B?O*", "path": GC + "P01"}, 2, None),
    ("K5 · thợ `echo … >> so-chung.md` ⇒ chặn", THO, "Bash",
     {"command": "echo \"- 2026-12-13 · P01 · agent tho · ĐẠT (máy: đạt 3/3) · → dieu-phoi/giao-viec/P01/BAO-CAO.md\" >> dieu-phoi/so-chung.md"}, 2, None),
    ("K5b · thợ ghi sổ bằng glob `so-ch*` ⇒ chặn", THO, "Bash", {"command": "echo x >> dieu-phoi/so-ch*"}, 2, None),
    ("K6 · thợ `ghi_nhat_k?.py` ⇒ chặn", THO, "Bash",
     {"command": "python3 -B dieu-phoi/giao-viec/ghi_nhat_k?.py \"- 2026-12-13 · P01 · ĐẠT · → dieu-phoi/giao-viec/P01/\""}, 2, None),
    ("thợ Edit sổ phòng ⇒ chặn", THO, "Edit", {"file_path": "phong/noi-dung-social/so.md", "old_string": "a", "new_string": "b"}, 2, None),
    ("thợ Write PHIEU.md (sửa đề) ⇒ chặn", THO, "Write", {"file_path": GC + "P01/PHIEU.md", "content": "x"}, 2, None),
    ("thợ Bash ghi đè PHIEU.md ⇒ chặn", THO, "Bash", {"command": "echo x > dieu-phoi/giao-viec/P01/PHIEU.md"}, 2, None),
    ("thợ tự chấm bằng kiem_phieu (có PHIEU.md trong tham số) ⇒ cho qua", THO, "Bash", {"command": LENH_DUNG}, 0, None),
    ("thợ chạy kiem_nap_phong.py (thư mục nap-phong) ⇒ cho qua", THO, "Bash",
     {"command": "python3 -B dieu-phoi/nap-phong/kiem_nap_phong.py noi-dung-social"}, 0, None),
    ("thợ Write bài vào ra/ ⇒ cho qua", THO, "Write", {"file_path": GC + "P01/ra/bai-fb-1.md", "content": "x"}, 0, None),
    ("K7 · phiên thợ riêng (MNMD_VAI=tho, không agent_type) Edit so-chung ⇒ chặn", None, "Edit",
     {"file_path": "dieu-phoi/so-chung.md", "old_string": "a", "new_string": "b"}, 2, {"MNMD_VAI": "tho"}),
    ("phiên Điều phối (không agent_type, không MNMD_VAI) Edit so-chung ⇒ cho qua", None, "Edit",
     {"file_path": "dieu-phoi/so-chung.md", "old_string": "a", "new_string": "b"}, 0, None),
    ("phiên Điều phối chạy ghi_nhat_ky ⇒ cho qua", None, "Bash",
     {"command": "python3 -B dieu-phoi/giao-viec/ghi_nhat_ky.py \"- 2026-12-13 · P01 · ĐẠT (máy: đạt 3/3) · → dieu-phoi/giao-viec/P01/\""}, 0, None),
]


def kiem_settings():
    """S1/S2 (Duet A): settings.json gọi `py` — bộ chỉ hỗ trợ Windows, README phải nói rõ."""
    s = json.load(open(os.path.join(GOC_THAT, ".claude", "settings.json"), encoding="utf-8"))
    lenh = [h.get("command") for nhom in s.get("hooks", {}).values() for m in nhom for h in m.get("hooks", [])]
    readme = open(os.path.join(GOC_THAT, "README.md"), encoding="utf-8").read()
    import re
    return bool(lenh) and all(x == "py" for x in lenh) and bool(
        re.search(r"KHÔNG HỖ TRỢ|chỉ dành cho Windows|chỉ chạy trên Windows", readme))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    kq = []
    tam = tempfile.mkdtemp(prefix="thu-chan-loi-khai-")
    try:
        dung_khung(tam)
        for ten, agent, cc, vao, mong, env_them in CA:
            vao = {k: (v.replace("@GOC@", tam.replace("\\", "/")) if isinstance(v, str) else v) for k, v in vao.items()}
            ma, loi = goi(tam, agent, cc, vao, env_them)
            kq.append((ten, ma == mong, ma, loi.strip().splitlines()[:2]))
        kq.append(("S1/S2 · settings.json gọi `py`, README ghi chỉ Windows", kiem_settings(), "-", []))
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    dat = sum(1 for c in kq if c[1])
    for ten, ok, ma, loi in kq:
        print(f"{'ĐẠT ' if ok else 'TRƯỢT'} · {ten} (mã {ma})" + ("" if ok else f" · {loi}"))
    print(f"\n{dat} đạt · {len(kq) - dat} trượt")
    return 0 if dat == len(kq) else 1


if __name__ == "__main__":
    sys.exit(main())

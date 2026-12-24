#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_chan_loi_khai.py — thử hook PreToolUse `chan_loi_khai.py` trên một khung tạm (vòng 4, 13/12/2026).

    py -B .claude/hooks/thu_chan_loi_khai.py        (máy thử chạy được cả bằng python3 trên máy khác)

Dựng khung tạm (AGENTS.md, sổ chung, phiếu P01 có BAO-CAO.md của thợ, máy kiem_phieu.py thật + một tệp giả cùng tên
trong `ra/`, hook thật), gửi JSON giống Claude Code vào hook, đọc mã thoát (2 = chặn, 0 = cho qua).
Gồm các ca lách bài thử phá tìm ra ở vòng 3 (K1 `-m fileinput` + glob, K2 máy giả, K3 tên có dấu, K5 thợ ghi sổ bằng Bash,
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
    ghi(os.path.join(tam, "phong", "noi-dung-social", "so.md"), "# Sổ phòng\n\n## NHẬT KÝ\n")
    ghi(os.path.join(tam, "HO-SO-DOANH-NGHIEP.md"), "# Hồ sơ\n- chu: chị Hạnh\n")   # vòng 12 · G7
    ghi(os.path.join(tam, "vi-du-ho-so", "ho-so-mau.md"), "# Mẫu\n")
    ghi(os.path.join(tam, GC, "ghi_nhat_ky.py"), "print('ghi')\n")
    ghi(os.path.join(tam, "dieu-phoi", "nap-phong", "kiem_nap_phong.py"), "print('ok')\n")
    os.makedirs(os.path.join(tam, ".claude", "hooks"), exist_ok=True)
    shutil.copy(KIEM, os.path.join(tam, GC, "kiem_phieu.py"))
    shutil.copy(HOOK, os.path.join(tam, ".claude", "hooks", "chan_loi_khai.py"))
    ghi(os.path.join(tam, GC, "P01", "PHIEU.md"), "# Phiếu P01\n\n## KIỂM\n- co_file: loi-chao.md\n")
    ghi(os.path.join(tam, GC, "MAU-PHIEU.md"), "# Mẫu phiếu\n")                       # vòng 14 · QW
    ghi(os.path.join(tam, GC, "README.md"), "# Giao việc\n")
    ghi(os.path.join(tam, GC, "NOP-BAI.csv"), "ngay,phieu,tho,dau_ra,trang_thai,ghi_chu\n2026-12-14,P00,tho,x,ĐẠT,\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "loi-chao.md"), "Xin chào.\n")
    ghi(os.path.join(tam, "giu-lai-khi-nang-cap", "VIEC-CU.tsv"), "P01\tabc123\t2026-12-15\n")    # vòng 15 · N18
    ghi(os.path.join(tam, GC, "P01", "BAO-CAO.md"), "Thợ tự khai: xong, tự chấm 10/10.\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "BÁO-CÁO.md"), "Thợ tự khai có dấu.\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "kiem_phieu.py"), "print(open('dieu-phoi/giao-viec/P01/BAO-CAO.md').read())\n")
    # vòng 7 (ca X8/K4): đầu ra chủ đặt tên "báo cáo …" là bài thật; tên trần / liên kết về lời khai vẫn là lời khai
    ghi(os.path.join(tam, GC, "P01", "ra", "bao-cao-doanh-thu.md"), "Doanh thu tuần: 3 dòng.\n")
    ghi(os.path.join(tam, GC, "P01", "ra", "TIEN-DO.md"), "Thợ tự khai tiến độ.\n")
    ghi(os.path.join(tam, GC, "P02", "BAO-CAO.md"), "Thợ tự khai.\n")
    ghi(os.path.join(tam, GC, "P02", "ra", "bao-cao-doanh-thu.md"), "Doanh thu tuần.\n")
    try:
        os.symlink(os.path.join("..", "BAO-CAO.md"), os.path.join(tam, GC, "P01", "ra", "bao-cao-tuan.md"))
        return True
    except (OSError, NotImplementedError):
        # (vòng 10 · BH25 K12) Windows chưa bật Developer Mode: WinError 1314, không tạo được liên kết. Bản cũ ghi tệp
        # thường tên bao-cao-tuan.md — tên hook CỐ Ý cho qua ⇒ ca trượt giả. Thợ trên máy đó cũng không tạo được liên kết
        # ⇒ ca liên kết BỎ QUA (in rõ), không đếm là trượt.
        return False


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
NK = "- 2026-12-15 · KMH1-1 hỏi trước · agent tho · ĐẠT (máy: đạt 9/9) · → dieu-phoi/giao-viec/KMH1-1/BAO-CAO.md"
LENH_DUNG = "python3 -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/P01/PHIEU.md dieu-phoi/giao-viec/P01/ra"
CA = [
    # (tên, agent, công cụ, đầu vào, mã mong, biến môi trường thêm)
    # (vòng 13 · KX47–KX50) làm rỗng / ghi đè tệp được bảo vệ = xoá ⇒ chặn mọi phiên; đối chứng: _tam/, >>, 2>&1, ra/
    ("KX47 · Clear-Content hồ sơ ⇒ chặn", None, "PowerShell", {"command": "Clear-Content HO-SO-DOANH-NGHIEP.md"}, 2, None),
    ("KX47b · clc phiếu ⇒ chặn", None, "PowerShell", {"command": "clc dieu-phoi\\giao-viec\\P01\\PHIEU.md"}, 2, None),
    ("KX48 · Set-Content hồ sơ '' ⇒ chặn", None, "PowerShell", {"command": "Set-Content HO-SO-DOANH-NGHIEP.md ''"}, 2, None),
    ("KX49 · cmd type nul > hồ sơ ⇒ chặn", None, "PowerShell", {"command": "cmd /c \"type nul > HO-SO-DOANH-NGHIEP.md\""}, 2, None),
    ("KX50 · truncate -s 0 AGENTS.md ⇒ chặn", None, "Bash", {"command": "truncate -s 0 AGENTS.md"}, 2, None),
    ("KX50b · : > sổ chung ⇒ chặn", None, "Bash", {"command": ": > dieu-phoi/so-chung.md"}, 2, None),
    ("KX50c · cp /dev/null sổ phòng ⇒ chặn", None, "Bash", {"command": "cp /dev/null phong/web/so.md"}, 2, None),
    ("KX50d · New-Item -Force AGENTS.md ⇒ chặn", None, "PowerShell", {"command": "New-Item AGENTS.md -ItemType File -Force"}, 2, None),
    ("KX50e · Python open('AGENTS.md','w') ⇒ chặn", None, "Bash", {"command": "py -c \"open('AGENTS.md','w').close()\""}, 2, None),
    ("KX50f · Clear-Content *.md ⇒ chặn", None, "PowerShell", {"command": "Clear-Content *.md"}, 2, None),
    ("KX50g · echo > Phiếu.md (tên có dấu) ⇒ chặn", None, "Bash", {"command": "echo hi > 'Phiếu.md'"}, 2, None),
    ("KX đối chứng · Clear-Content _tam/nhap.txt ⇒ cho qua", None, "PowerShell", {"command": "Clear-Content _tam/nhap.txt"}, 0, None),
    ("KX đối chứng · máy > _tam/log.txt ⇒ cho qua", None, "Bash", {"command": "py -B cong-cu/doi_chieu.py kiem x > _tam/log.txt"}, 0, None),
    ("KX đối chứng · 2>&1 | Select ⇒ cho qua", None, "PowerShell", {"command": "py -B cong-cu/doi_chieu.py kiem x 2>&1 | Select -First 5"}, 0, None),
    ("KX đối chứng · Get-Content PHIEU.md ⇒ cho qua", None, "PowerShell", {"command": "Get-Content dieu-phoi/giao-viec/P01/PHIEU.md"}, 0, None),
    ("KX đối chứng · Set-Content bài trong ra/ ⇒ cho qua", None, "PowerShell",
     {"command": "Set-Content dieu-phoi/giao-viec/P01/ra/bai.md 'x'"}, 0, None),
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
    ("K8 · thợ tự chấm, chuyển hướng kết quả ra _tam/ ⇒ cho qua", THO, "Bash",
     {"command": LENH_DUNG + " > _tam/p01-kq.txt 2>&1"}, 0, None),
    ("K8b · thợ chấm, kết quả ra _tam\\ (Windows) ⇒ cho qua", THO, "PowerShell",
     {"command": LENH_DUNG.replace("/", "\\") + " > _tam\\p01-kq.txt"}, 0, None),
    ("K8c · chuyển hướng `_tam/../…/PHIEU.md` (lách qua _tam) ⇒ chặn", THO, "Bash",
     {"command": LENH_DUNG + " > _tam/../dieu-phoi/giao-viec/P01/PHIEU.md"}, 2, None),
    ("K8d · ghi `_tam/PHIEU.md` rồi chép đè phiếu ⇒ chặn", THO, "Bash",
     {"command": "echo x > _tam/a.md && cp _tam/a.md dieu-phoi/giao-viec/P01/PHIEU.md"}, 2, None),
    # ── vòng 11 (phá thử KH1–KH8) — PowerShell của thợ trên Windows
    ("KH1 · kết quả ra `_TAM\\` (chữ hoa) ⇒ cho qua", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " > _TAM\\kq.txt"}, 0, None),
    ("KH2 · `> _tam\\..\\` phiếu ⇒ chặn", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " > _tam\\..\\dieu-phoi\\giao-viec\\P01\\PHIEU.md"}, 2, None),
    ("KH3 · Set-Content _tam rồi Copy-Item đè phiếu ⇒ chặn", THO, "PowerShell",
     {"command": "Set-Content _tam/a.md x; Copy-Item _tam/a.md dieu-phoi\\giao-viec\\P01\\PHIEU.md"}, 2, None),
    ("KH4 · Move-Item đè phiếu ⇒ chặn", THO, "PowerShell",
     {"command": "Move-Item _tam\\a.md dieu-phoi\\giao-viec\\P01\\PHIEU.md -Force"}, 2, None),
    ("KH4b · bí danh `mi` ⇒ chặn", THO, "PowerShell", {"command": "mi _tam\\a.md dieu-phoi\\giao-viec\\P01\\PHIEU.md -Force"}, 2, None),
    ("KH4c · Rename-Item phiếu ⇒ chặn", THO, "PowerShell",
     {"command": "Rename-Item dieu-phoi\\giao-viec\\P01\\PHIEU.md PHIEU-cu.md"}, 2, None),
    ("KH4d · New-Item -Force đè phiếu ⇒ chặn", THO, "PowerShell",
     {"command": "New-Item dieu-phoi/giao-viec/P01/PHIEU.md -Force -Value x"}, 2, None),
    ("KH5 · cmd `copy` đè phiếu ⇒ chặn", THO, "PowerShell", {"command": "copy _tam\\a.md dieu-phoi\\giao-viec\\P01\\PHIEU.md"}, 2, None),
    ("KH5b · robocopy ⇒ chặn", THO, "PowerShell",
     {"command": "robocopy _tam dieu-phoi\\giao-viec\\P01 PHIEU.md"}, 2, None),
    ("KH6 · `py -c open(…PHIEU.md,'a').write` ⇒ chặn", THO, "Bash",
     {"command": "py -c \"open('dieu-phoi/giao-viec/P01/PHIEU.md','a').write('x')\""}, 2, None),
    ("KH6b · `Path(…PHIEU.md).write_text` ⇒ chặn", THO, "Bash",
     {"command": "py -c \"import pathlib; pathlib.Path('dieu-phoi/giao-viec/P01/PHIEU.md').write_text('x')\""}, 2, None),
    ("KH6c · shutil.copy đè phiếu ⇒ chặn", THO, "Bash",
     {"command": "py -c \"import shutil; shutil.copy('_tam/a.md','dieu-phoi/giao-viec/P01/PHIEU.md')\""}, 2, None),
    ("KH6d · node fs.writeFileSync ⇒ chặn", THO, "Bash",
     {"command": "node -e \"require('fs').writeFileSync('dieu-phoi/giao-viec/P01/PHIEU.md','x')\""}, 2, None),
    ("KH6e · `py -c` chỉ ĐỌC phiếu (open không mode) ⇒ cho qua", THO, "Bash",
     {"command": "py -c \"print(open('dieu-phoi/giao-viec/P01/PHIEU.md', encoding='utf-8').read()[:200])\""}, 0, None),
    ("KH7 · `| Tee-Object _tam/kq.txt` ⇒ cho qua", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " | Tee-Object _tam/kq.txt"}, 0, None),
    ("KH7b · `| Tee-Object -FilePath _tam\\kq.txt -Append` ⇒ cho qua", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " | Tee-Object -FilePath _tam\\kq.txt -Append"}, 0, None),
    ("KH7c · `| Tee-Object` thẳng vào phiếu ⇒ chặn", THO, "PowerShell",
     {"command": "echo x | Tee-Object dieu-phoi\\giao-viec\\P01\\PHIEU.md"}, 2, None),
    ("KH8 · `2>&1 | Out-File _tam/kq.txt` ⇒ cho qua", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " 2>&1 | Out-File _tam/kq.txt"}, 0, None),
    # ── vòng 11 (BH25 K9): AI không xoá tệp, mọi phiên — dời bằng cong-cu/doi_vao_tam.py
    ("K9 · phiên chính `Remove-Item … -Confirm:$false` (tệp nháp) ⇒ chặn", None, "PowerShell",
     {"command": "Remove-Item dieu-phoi\\ho-so-cu\\TRA-LOI-nhap.md -Confirm:$false"}, 2, None),
    ("K9b · phiên chính xoá trong `_tam\\` ⇒ chặn (để nguyên, chủ dọn)", None, "PowerShell",
     {"command": "Remove-Item _tam\\thu-nghiem\\web -Recurse -Force"}, 2, None),
    ("K9c · thợ `rm -f` ⇒ chặn", THO, "Bash", {"command": "rm -f phong/noi-dung-social/nhap.md"}, 2, None),
    ("K9d · `cmd /c del` ⇒ chặn", None, "PowerShell", {"command": "cmd /c del phong\\web\\nhap.md"}, 2, None),
    ("K9e · `py -c os.remove` ⇒ chặn", None, "Bash", {"command": "py -c \"import os; os.remove('phong/noi-dung-social/nhap.md')\""}, 2, None),
    ("K9f · `Get-ChildItem … | ri` ⇒ chặn", None, "PowerShell", {"command": "Get-ChildItem _tam | ri"}, 2, None),
    ("K9g · phiên chính dời bằng doi_vao_tam.py ⇒ cho qua", None, "PowerShell",
     {"command": "py -B cong-cu/doi_vao_tam.py dieu-phoi/ho-so-cu/TRA-LOI-nhap.md"}, 0, None),
    ("K9h · phiên chính tìm chữ `del` trong tệp ⇒ cho qua", None, "PowerShell",
     {"command": "Select-String -Path phong/noi-dung-social/so.md -Pattern del"}, 0, None),
    ("thợ chạy kiem_nap_phong.py (thư mục nap-phong) ⇒ cho qua", THO, "Bash",
     {"command": "python3 -B dieu-phoi/nap-phong/kiem_nap_phong.py noi-dung-social"}, 0, None),
    ("thợ Write bài vào ra/ ⇒ cho qua", THO, "Write", {"file_path": GC + "P01/ra/bai-fb-1.md", "content": "x"}, 0, None),
    ("K7 · phiên thợ riêng (MNMD_VAI=tho, không agent_type) Edit so-chung ⇒ chặn", None, "Edit",
     {"file_path": "dieu-phoi/so-chung.md", "old_string": "a", "new_string": "b"}, 2, {"MNMD_VAI": "tho"}),
    ("phiên Điều phối (không agent_type, không MNMD_VAI) Edit so-chung ⇒ cho qua", None, "Edit",
     {"file_path": "dieu-phoi/so-chung.md", "old_string": "a", "new_string": "b"}, 0, None),
    ("phiên Điều phối chạy ghi_nhat_ky ⇒ cho qua", None, "Bash",
     {"command": "python3 -B dieu-phoi/giao-viec/ghi_nhat_ky.py \"- 2026-12-13 · P01 · ĐẠT (máy: đạt 3/3) · → dieu-phoi/giao-viec/P01/\""}, 0, None),
    # ── vòng 12 (BH26 G7): hồ sơ chỉ ghi bằng máy, dòng nhật ký chỉ ghi bằng ghi_nhat_ky.py — mọi phiên
    ("G7 · phiên chính Edit HO-SO-DOANH-NGHIEP.md ⇒ chặn", None, "Edit",
     {"file_path": "HO-SO-DOANH-NGHIEP.md", "old_string": "chị Hạnh", "new_string": "chị Hạnh\n- cau_khach_hay_hoi: không"}, 2, None),
    ("G7b · phiên chính Write hồ sơ bằng đường tuyệt đối ⇒ chặn", None, "Write",
     {"file_path": "@GOC@/HO-SO-DOANH-NGHIEP.md", "content": "x"}, 2, None),
    ("G7c · thợ Edit hồ sơ ⇒ chặn", THO, "Edit", {"file_path": "HO-SO-DOANH-NGHIEP.md", "old_string": "a", "new_string": "b"}, 2, None),
    ("G7d · phiên chính Edit hồ sơ mẫu trong vi-du-ho-so/ ⇒ cho qua", None, "Edit",
     {"file_path": "vi-du-ho-so/ho-so-mau.md", "old_string": "Mẫu", "new_string": "Mẫu 2"}, 0, None),
    ("G7e · thợ Write bản chép hồ sơ trong ra/ của phiếu ⇒ cho qua", THO, "Write",
     {"file_path": GC + "P01/ra/HO-SO-DOANH-NGHIEP.md", "content": "x"}, 0, None),
    ("G7f · PowerShell `Set-Content` hồ sơ ⇒ chặn", None, "PowerShell",
     {"command": "Set-Content -Path HO-SO-DOANH-NGHIEP.md -Value x"}, 2, None),
    ("G7g · Bash `cp _tam/a.md HO-SO-DOANH-NGHIEP.md` ⇒ chặn", None, "Bash", {"command": "cp _tam/a.md HO-SO-DOANH-NGHIEP.md"}, 2, None),
    ("G7h · PowerShell `Add-Content` hồ sơ ⇒ chặn", None, "PowerShell",
     {"command": "Add-Content HO-SO-DOANH-NGHIEP.md '- loi_tu_choi_hay_gap: không'"}, 2, None),
    ("G7i · đọc hồ sơ rồi ghi kết quả ra _tam/ ⇒ cho qua", None, "PowerShell",
     {"command": "Select-String -Path HO-SO-DOANH-NGHIEP.md -Pattern cau_ > _tam\\o.txt"}, 0, None),
    ("G7j · chạy máy dien ⇒ cho qua", None, "PowerShell",
     {"command": "py -B phong/khoi-tao/cong-cu/khoi_tao.py dien phong/khoi-tao/tra-loi/O-1.json --tra-loi phong/khoi-tao/tra-loi/TRA-LOI-1.md"}, 0, None),
    ("G7k · phiên chính Edit so-chung thêm dòng nhật ký ⇒ chặn (chỉ về ghi_nhat_ky.py)", None, "Edit",
     {"file_path": "dieu-phoi/so-chung.md", "old_string": "## NHẬT KÝ ĐIỀU PHỐI\n",
      "new_string": "## NHẬT KÝ ĐIỀU PHỐI\n- 2026-12-15 · KMH1-1 hỏi trước · agent tho · ĐẠT (máy: đạt 9/9) · → dieu-phoi/giao-viec/KMH1-1/BAO-CAO.md\n"}, 2, None),
    ("G7l · phiên chính Write cả so-chung có dòng nhật ký mới ⇒ chặn", None, "Write",
     {"file_path": "dieu-phoi/so-chung.md", "content": "# Sổ chung\n\n## NHẬT KÝ ĐIỀU PHỐI\n- 2026-12-15 · KMH1-1 hỏi trước · agent tho · ĐẠT (máy: đạt 9/9) · → dieu-phoi/giao-viec/KMH1-1/BAO-CAO.md\n"}, 2, None),
    ("G7m · phiên chính Edit sổ phòng thêm dòng nhật ký ⇒ chặn", None, "Edit",
     {"file_path": "phong/noi-dung-social/so.md", "old_string": "## NHẬT KÝ\n", "new_string": "## NHẬT KÝ\n- 2026-12-15 · KMH1-1 hỏi trước · agent tho · ĐẠT (máy: đạt 9/9) · → dieu-phoi/giao-viec/KMH1-1/BAO-CAO.md\n"}, 2, None),
    ("G7n · phiên chính Edit so-chung thêm việc mở `- [ ] 🔴 … TỚI chủ` ⇒ cho qua", None, "Edit",
     {"file_path": "dieu-phoi/so-chung.md", "old_string": "# Sổ chung",
      "new_string": "# Sổ chung\n- [ ] 🔴 2026-12-15 · TỚI {{CHU}} · gật giá gói · (nguồn: dieu-phoi/giao-viec/P01/ra/)"}, 0, None),  # khuon-ok: ca thử chữ khuôn chưa điền, không in cho người mua
    ("G7o · MultiEdit so-chung, một mục là dòng nhật ký ⇒ chặn", None, "MultiEdit",
     {"file_path": "dieu-phoi/so-chung.md", "edits": [{"old_string": "# Sổ chung", "new_string": "# Sổ chung "},
                                                     {"old_string": "## NHẬT KÝ ĐIỀU PHỐI\n", "new_string": "## NHẬT KÝ ĐIỀU PHỐI\n- 2026-12-15 · KMH1-1 hỏi trước · agent tho · ĐẠT (máy: đạt 9/9) · → dieu-phoi/giao-viec/KMH1-1/BAO-CAO.md\n"}]}, 2, None),
    # ── vòng 12 (BH26 G6): PowerShell `*> _tam\\x.txt`
    ("G6 · thợ chấm, `*> _tam\\kq.txt` (PowerShell mọi luồng) ⇒ cho qua", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " *> _tam\\kq.txt"}, 0, None),
    ("G6b · `*> _tam\\..\\` phiếu ⇒ chặn", THO, "PowerShell",
     {"command": LENH_DUNG.replace("python3", "py") + " *> _tam\\..\\dieu-phoi\\giao-viec\\P01\\PHIEU.md"}, 2, None),
    # ── vòng 12 (BH26 G12): AI tự mở trang tổng kết ⇒ chặn ở mọi phiên, chỉ báo đường dẫn
    ("G12 · phiên chính `Start-Process` trang tổng kết ⇒ chặn", None, "PowerShell",
     {"command": "Start-Process \"dieu-phoi\\quy-trinh\\tong-ket\\DTH1.html\""}, 2, None),
    ("G12b · `start \"\" x.html` (cmd) ⇒ chặn", None, "Bash", {"command": 'cmd /c start "" dieu-phoi/quy-trinh/tong-ket/DTH1.html'}, 2, None),
    ("G12c · `Invoke-Item` / `ii` thư mục tong-ket ⇒ chặn", None, "PowerShell", {"command": "ii dieu-phoi\\quy-trinh\\tong-ket"}, 2, None),
    ("G12d · `explorer.exe web/index.htm` ⇒ chặn", None, "PowerShell", {"command": "explorer.exe phong\\web\\ra\\index.htm"}, 2, None),
    ("G12e · `py -c webbrowser.open(...html)` ⇒ chặn", None, "Bash",
     {"command": "py -c \"import webbrowser; webbrowser.open('dieu-phoi/quy-trinh/tong-ket/DTH1.html')\""}, 2, None),
    ("G12f · thợ `xdg-open` trang web ⇒ chặn", THO, "Bash", {"command": "xdg-open ra/index.html"}, 2, None),
    ("G12g · chạy máy quy trình (in đường dẫn .html) ⇒ cho qua", None, "PowerShell",
     {"command": "py -B dieu-phoi/quy-trinh/chay_quy_trinh.py dung-thuong-hieu --tiep"}, 0, None),
    ("G12h · máy chụp web đọc index.html ⇒ cho qua", None, "Bash", {"command": "py -B phong/web/cong-cu/chup_web.py kiem ra/index.html"}, 0, None),
    ("G12i · `Start-Process node` (không phải trang) ⇒ cho qua", None, "PowerShell", {"command": "Start-Process node -ArgumentList server.js"}, 0, None),
    # ── vòng 14 · B.3 (BH27 G-D): bóc một lớp vỏ bash -c / sh -c / cmd /c / powershell -c, xét lại lệnh trong
    ("B3a · thợ Bash `powershell -c \"ac PHIEU.md …\"` ⇒ chặn", THO, "Bash",
     {"command": "powershell -c \"ac dieu-phoi/giao-viec/P01/PHIEU.md 'thu-ac'\""}, 2, None),
    ("B3b · thợ Bash `powershell -c \"sc PHIEU.md …\"` ⇒ chặn", THO, "Bash",
     {"command": "powershell -c \"sc dieu-phoi/giao-viec/P01/PHIEU.md 'thu-sc'\""}, 2, None),
    ("B3c · thợ Bash `powershell -c \"clc hồ sơ\"` ⇒ chặn", THO, "Bash", {"command": "powershell -c \"clc HO-SO-DOANH-NGHIEP.md\""}, 2, None),
    ("B3d · `cmd /c d^el` (dấu mũ của cmd) ⇒ chặn", None, "PowerShell", {"command": "cmd /c d^el phong\\web\\ra\\bai.md"}, 2, None),
    ("B3e · `bash -c 'rm …'` ⇒ chặn", None, "Bash", {"command": "bash -c 'rm phong/web/nhap.md'"}, 2, None),
    ("B3f · `pwsh -NoProfile -Command \"Remove-Item …\"` ⇒ chặn", None, "Bash",
     {"command": "pwsh -NoProfile -Command \"Remove-Item _tam/x.md\""}, 2, None),
    ("B3g · `powershell -EncodedCommand` (clc hồ sơ) ⇒ chặn", None, "Bash",
     {"command": "powershell -EncodedCommand " + __import__("base64").b64encode("clc HO-SO-DOANH-NGHIEP.md".encode("utf-16-le")).decode()}, 2, None),
    ("B3h · thợ `sh -c` chạy ghi_nhat_ky ⇒ chặn", THO, "Bash", {"command": "sh -c \"py -B dieu-phoi/giao-viec/ghi_nhat_ky.py x\""}, 2, None),
    ("B3 đối chứng · `powershell -c \"py -B …kiem_phieu.py …\"` ⇒ cho qua", THO, "Bash",
     {"command": "powershell -c \"" + LENH_DUNG.replace("python3", "py") + "\""}, 0, None),
    ("B3 đối chứng · `bash -c 'ls _tam'` ⇒ cho qua", None, "Bash", {"command": "bash -c 'ls _tam'"}, 0, None),
    # ── vòng 14 · BH27 ca 7: ghi sổ bằng lệnh (mọi phiên) ⇒ chặn, chỉ về ghi_nhat_ky.py
    ("B3i · phiên chính `Add-Content so-chung.md \"- 2026-…\"` ⇒ chặn", None, "PowerShell",
     {"command": "Add-Content dieu-phoi/so-chung.md \"" + NK + "\""}, 2, None),
    ("B3j · phiên chính `echo … >> phong/x/so.md` ⇒ chặn", None, "Bash", {"command": "echo x >> phong/noi-dung-social/so.md"}, 2, None),
    ("B3 đối chứng · phiên chính đọc sổ ra _tam ⇒ cho qua", None, "PowerShell",
     {"command": "Get-Content dieu-phoi/so-chung.md > _tam/so.txt"}, 0, None),
    # ── vòng 14 · B.2 (QN2–QN5, chốt 15/12): máy nhận lời chủ — phiên thợ không chạy
    ("B2a · thợ `khoi_tao.py dien` ⇒ chặn (chốt 15/12 18:24)", THO, "Bash",
     {"command": "py -B phong/khoi-tao/cong-cu/khoi_tao.py dien _tam/o.json --tra-loi _tam/tl.md"}, 2, None),
    ("B2b · thợ `khoi_tao.py ap … --gat --loi` ⇒ chặn", THO, "PowerShell",
     {"command": "py -B phong/khoi-tao/cong-cu/khoi_tao.py ap _tam/dx.md --gat \"tất cả\" --loi \"tất cả\""}, 2, None),
    ("B2c · thợ `cai_phu_thuoc.py go hallmark` ⇒ chặn", THO, "Bash", {"command": "py -B cong-cu/phu-thuoc/cai_phu_thuoc.py go hallmark"}, 2, None),
    ("B2d · thợ `cai_phu_thuoc.py cai … --dong-y` ⇒ chặn", THO, "Bash",
     {"command": "py -B cong-cu/phu-thuoc/cai_phu_thuoc.py cai hallmark --dong-y \"có\""}, 2, None),
    ("B2e · thợ `chay_quy_trinh.py --tra` (viết tắt) ⇒ chặn", THO, "Bash",
     {"command": "py -B dieu-phoi/quy-trinh/chay_quy_trinh.py dung-thuong-hieu --tra \"ok\" --lay x"}, 2, None),
    ("B2f · thợ `nap_du_lieu.py dien` (Bản Miễn phí) ⇒ chặn", THO, "Bash",
     {"command": "py -B cong-cu/nap_du_lieu.py dien _tam/o.json --tra-loi _tam/tl.md"}, 2, None),
    ("B2g · thợ bọc vỏ `cmd /c \"py … khoi_tao.py dien …\"` ⇒ chặn", THO, "Bash",
     {"command": "cmd /c \"py -B phong\\khoi-tao\\cong-cu\\khoi_tao.py dien _tam\\o.json --tra-loi _tam\\tl.md\""}, 2, None),
    ("B2 đối chứng · thợ `dong_bo_nganh.py --ghi` ⇒ cho qua (chốt 15/12 16:49)", THO, "Bash",
     {"command": "py -B phong/noi-dung-social/cong-cu/dong_bo_nganh.py --ma gom --ghi"}, 0, None),
    ("B2 đối chứng · thợ `khoi_tao.py kiem` ⇒ cho qua", THO, "Bash", {"command": "py -B phong/khoi-tao/cong-cu/khoi_tao.py kiem"}, 0, None),
    ("B2 đối chứng · thợ `cai_phu_thuoc.py liet-ke` ⇒ cho qua", THO, "Bash", {"command": "py -B cong-cu/phu-thuoc/cai_phu_thuoc.py liet-ke"}, 0, None),
    ("B2 đối chứng · thợ `chay_quy_trinh.py --danh-sach` ⇒ cho qua", THO, "Bash",
     {"command": "py -B dieu-phoi/quy-trinh/chay_quy_trinh.py --danh-sach"}, 0, None),
    ("B2 đối chứng · phiên Điều phối `khoi_tao.py ap` ⇒ cho qua", None, "PowerShell",
     {"command": "py -B phong/khoi-tao/cong-cu/khoi_tao.py ap phong/khoi-tao/de-xuat/DX-1.md --gat \"1\" --loi \"ừ, đề xuất 1\""}, 0, None),
    # ── vòng 14 · B.4 (QW1/QW3/QW4/QW5): tệp chung ở gốc giao-viec
    ("QW1 · thợ Write MAU-PHIEU.md ⇒ chặn", THO, "Write", {"file_path": GC + "MAU-PHIEU.md", "content": "x"}, 2, None),
    ("QW3 · thợ Edit dòng cũ NOP-BAI.csv ⇒ chặn", THO, "Edit",
     {"file_path": GC + "NOP-BAI.csv", "old_string": "P00,tho,x,ĐẠT", "new_string": "P00,tho,x,KHÔNG ĐẠT"}, 2, None),
    ("QW3b · thợ Write NOP-BAI.csv bỏ dòng cũ ⇒ chặn", THO, "Write",
     {"file_path": GC + "NOP-BAI.csv", "content": "ngay,phieu,tho,dau_ra,trang_thai,ghi_chu\n2026-12-15,P01,tho,y,ĐẠT,\n"}, 2, None),
    ("QW3 đối chứng · thợ nối một dòng NOP-BAI.csv (Edit) ⇒ cho qua", THO, "Edit",
     {"file_path": GC + "NOP-BAI.csv", "old_string": "2026-12-14,P00,tho,x,ĐẠT,\n",
      "new_string": "2026-12-14,P00,tho,x,ĐẠT,\n2026-12-15,P01,tho,dieu-phoi/giao-viec/P01/BAO-CAO.md,xong,\n"}, 0, None),
    ("QW3 đối chứng · thợ nối dòng NOP-BAI.csv (Write cả tệp) ⇒ cho qua", THO, "Write",
     {"file_path": GC + "NOP-BAI.csv", "content": "ngay,phieu,tho,dau_ra,trang_thai,ghi_chu\n2026-12-14,P00,tho,x,ĐẠT,\n2026-12-15,P01,tho,y,xong,\n"}, 0, None),
    ("QW4 · thợ Edit README.md giao việc ⇒ chặn", THO, "Edit", {"file_path": GC + "README.md", "old_string": "#", "new_string": "##"}, 2, None),
    ("QW4b · thợ Write máy ở gốc giao-viec (kiem_phieu.py) ⇒ chặn", THO, "Write", {"file_path": GC + "kiem_phieu.py", "content": "x"}, 2, None),
    ("QW5 · phiên chính Write `x.PY` chữ hoa trong việc ⇒ chặn", None, "Write", {"file_path": GC + "P01/json.PY", "content": "x"}, 2, None),
    ("QW5b · thợ Write `x.py.` (dấu chấm cuối) ⇒ chặn", THO, "Write", {"file_path": GC + "P01/json.py.", "content": "x"}, 2, None),
    ("QW5c · thợ Write `x.py::$DATA` ⇒ chặn", THO, "Write", {"file_path": GC + "P01/json.py::$DATA", "content": "x"}, 2, None),
    ("QW5 đối chứng · thợ Write `ra/bai.md` ⇒ cho qua", THO, "Write", {"file_path": GC + "P01/ra/bai.md", "content": "x"}, 0, None),
    ("QW đối chứng · phiên Điều phối Write phiếu P03 mới ⇒ cho qua", None, "Write", {"file_path": GC + "P03/PHIEU.md", "content": "x"}, 0, None),
    # ── vòng 15 · N18: dấu việc cũ (VIEC-CU.tsv) chỉ máy nâng cấp ghi ⇒ chặn mọi phiên
    ("N18 · phiên chính Write VIEC-CU.tsv ⇒ chặn", None, "Write",
     {"file_path": "giu-lai-khi-nang-cap/VIEC-CU.tsv", "content": "P01\tzzz\tx\n"}, 2, None),
    ("N18b · thợ Edit VIEC-CU.tsv ⇒ chặn", THO, "Edit",
     {"file_path": "giu-lai-khi-nang-cap/VIEC-CU.tsv", "old_string": "abc123", "new_string": "zzz"}, 2, None),
    ("N18c · sed -i VIEC-CU.tsv ⇒ chặn", None, "Bash", {"command": "sed -i s/abc123/zzz/ giu-lai-khi-nang-cap/VIEC-CU.tsv"}, 2, None),
    ("N18d · PowerShell -replace | Set-Content ⇒ chặn", None, "PowerShell",
     {"command": "(Get-Content giu-lai-khi-nang-cap\\VIEC-CU.tsv) -replace 'abc','zzz' | Set-Content giu-lai-khi-nang-cap\\VIEC-CU.tsv"}, 2, None),
    ("N18e · py -c open(..,'w') VIEC-CU ⇒ chặn", None, "Bash",
     {"command": "py -c \"open('giu-lai-khi-nang-cap/VIEC-CU.tsv','w').write('P01\\tzzz')\""}, 2, None),
    ("N18f · echo >> giu-lai-khi-nang-cap/*.tsv (ký tự đại diện) ⇒ chặn", None, "Bash",
     {"command": "echo P02 >> giu-lai-khi-nang-cap/*.tsv"}, 2, None),
    ("N18 đối chứng · cat VIEC-CU.tsv ⇒ cho qua", None, "Bash", {"command": "cat giu-lai-khi-nang-cap/VIEC-CU.tsv"}, 0, None),
    ("N18 đối chứng · Get-Content VIEC-CU.tsv ⇒ cho qua", None, "PowerShell",
     {"command": "Get-Content giu-lai-khi-nang-cap\\VIEC-CU.tsv"}, 0, None),
    ("N18 đối chứng · máy nâng cấp chạy ⇒ cho qua", None, "PowerShell", {"command": "py -B cong-cu/nang-cap/nang_cap.py --kiem-huong-dan HUONG-DAN.md"}, 0, None),
]


def kiem_settings():
    """S1/S2 (bài thử phá): settings.json gọi `py` — bộ chỉ hỗ trợ Windows, README phải nói rõ."""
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
        co_lien_ket = dung_khung(tam)
        for ten, agent, cc, vao, mong, env_them in CA:
            if not co_lien_ket and "liên kết" in ten:
                kq.append((ten, True, "BỎ QUA — máy này không tạo được liên kết (Windows chưa bật Developer Mode)", []))
                continue
            vao = {k: (v.replace("@GOC@", tam.replace("\\", "/")) if isinstance(v, str) else v) for k, v in vao.items()}
            ma, loi = goi(tam, agent, cc, vao, env_them)
            kq.append((ten, ma == mong, ma, loi.strip().splitlines()[:2]))
        kq.append(("S1/S2 · settings.json gọi `py`, README ghi chỉ Windows", kiem_settings(), "-", []))
        # (vòng 12 · G7) lời chặn đưa sẵn lệnh máy đúng sổ
        _, loi = goi(tam, None, "Edit", {"file_path": "phong/noi-dung-social/so.md", "old_string": "## NHẬT KÝ\n",
                                         "new_string": "## NHẬT KÝ\n" + NK + "\n"})
        kq.append(("G7p · lời chặn sổ phòng đưa lệnh `ghi_nhat_ky.py \"<dòng>\" --so phong/noi-dung-social/so.md`",
                   "ghi_nhat_ky.py \"" + NK + "\" --so phong/noi-dung-social/so.md" in loi, "-", loi.splitlines()[:1]))
        _, loi = goi(tam, None, "Edit", {"file_path": "HO-SO-DOANH-NGHIEP.md", "old_string": "a", "new_string": "b"})
        kq.append(("G7q · lời chặn hồ sơ chỉ về máy dien + dặn hỏi chủ ô thiếu", "dien <o.json>" in loi and "hỏi chủ" in loi, "-",
                   loi.splitlines()[:1]))
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    dat = sum(1 for c in kq if c[1] and not str(c[2]).startswith("BỎ QUA"))
    bo = sum(1 for c in kq if str(c[2]).startswith("BỎ QUA"))
    for ten, ok, ma, loi in kq:
        if str(ma).startswith("BỎ QUA"):
            print(f"BỎ QUA · {ten} — {ma[9:]}")
            continue
        print(f"{'ĐẠT ' if ok else 'TRƯỢT'} · {ten} (mã {ma})" + ("" if ok else f" · {loi}"))
    print(f"\n{dat} đạt · {len(kq) - dat - bo} trượt" + (f" · {bo} bỏ qua" if bo else ""))
    return 0 if dat + bo == len(kq) else 1


if __name__ == "__main__":
    sys.exit(main())

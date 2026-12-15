# -*- coding: utf-8 -*-
"""Phép thử bộ "cài một lần" (vòng 7 kênh 2): quyen.py · kiem_may.py · uoc_luot.py.

Chạy:  py -B cong-cu/cai-dat/thu_cai_dat.py        (Windows)   ·   python3 -B cong-cu/cai-dat/thu_cai_dat.py
Mã thoát 0 = mọi ca ĐẠT. Không đụng mạng, không gọi Claude thật (dùng "claude giả" đặt trước PATH),
không sửa tệp nào của gói: mọi thứ ghi ra đều nằm trong thư mục tạm và bị xoá khi xong.
Gói thiếu uoc_luot.py (Bản Miễn phí) ⇒ phần đó tự bỏ qua.
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

DAY = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.abspath(os.path.join(DAY, "..", ".."))
sys.path.insert(0, DAY)
WIN = os.name == "nt"

import quyen as Q  # noqa: E402

KQ = []


def ca(ten, dung, chi_tiet=""):
    KQ.append((ten, bool(dung)))
    print(("ĐẠT  " if dung else "TRƯỢT") + f" {ten}" + (f" — {chi_tiet}" if chi_tiet and not dung else ""))


# ---------------------------------------------------------------- 1. quyen.py: giả lập so khớp luật
def thu_gia_lap():
    allow = ["Bash(py -B cong-cu/quet_khoa.py)", "Bash(py -B cong-cu/quet_khoa.py *)", "Bash(git status)"]
    deny = ["Bash(rm *)"]
    f = Q.chay_thang
    ca("giả lập: lệnh trần khớp luật đúng tên", f(allow, deny, "Bash", "py -B cong-cu/quet_khoa.py")[0])
    ca("giả lập: lệnh kèm tham số khớp luật ' *'", f(allow, deny, "Bash", "py -B cong-cu/quet_khoa.py --tat-ca")[0])
    ca("giả lập: tiền tố dính chữ (quet_khoa.pyx) KHÔNG khớp", not f(allow, deny, "Bash", "py -B cong-cu/quet_khoa.pyx")[0])
    ca("giả lập: lệnh nối — một vế lạ ⇒ bị hỏi", not f(allow, deny, "Bash", "py -B cong-cu/quet_khoa.py && curl x")[0])
    ca("giả lập: lệnh nối — hai vế đều có luật ⇒ chạy thẳng", f(allow, deny, "Bash", "git status && py -B cong-cu/quet_khoa.py")[0])
    ok, hoi = f(allow + ["Bash(rm -rf x)"], deny, "Bash", "rm -rf x")
    ca("giả lập: deny thắng allow", not ok and "CẤM" in hoi[0])
    ca("giả lập: máy lạ (không có luật) ⇒ bị hỏi", not f(allow, deny, "Bash", "py -B cong-cu/may_la.py")[0])
    ca("giả lập: luật Bash không cho PowerShell", not f(allow, deny, "PowerShell", "git status")[0])
    ca("giả lập: dấu ; trong nháy không tách lệnh", Q.tach_lenh_noi('py -B a.py "x;y"') == ['py -B a.py "x;y"'])
    # vòng 12 · BH26 G6: lệnh có `>` ra tệp — Claude Code thật vẫn hỏi dù khớp luật ' *'
    ca("giả lập G6: `> _tam/x.txt` ⇒ bị hỏi", not f(allow, deny, "Bash", "py -B cong-cu/quet_khoa.py > _tam/x.txt")[0])
    ca("giả lập G6: PowerShell `*> _tam\\x.txt` ⇒ bị hỏi",
       not f(["PowerShell(py -B cong-cu/quet_khoa.py *)"], deny, "PowerShell", "py -B cong-cu/quet_khoa.py *> _tam\\x.txt")[0])
    ca("giả lập G6: `2>&1` (gộp luồng, không ra tệp) ⇒ chạy thẳng", f(allow, deny, "Bash", "py -B cong-cu/quet_khoa.py 2>&1")[0])
    ca("giả lập G6: `>` trong nháy không phải chuyển hướng", f(allow, deny, "Bash", 'py -B cong-cu/quet_khoa.py "a > b"')[0])
    ca("giả lập G6: kiem_phieu `--luu _tam/kq.txt` (thay `>`) ⇒ chạy thẳng theo settings thật",
       Q.chay_thang(json.load(open(os.path.join(GOC, ".claude", "settings.json"), encoding="utf-8"))["permissions"]["allow"], [],
                    "PowerShell", "py -B dieu-phoi/giao-viec/kiem_phieu.py dieu-phoi/giao-viec/A/PHIEU.md dieu-phoi/giao-viec/A/ra --luu _tam/kq.txt")[0])


# ---------------------------------------------------------------- 2. quyen.kiem trên settings thật + settings hỏng
def thu_kiem(tam):
    p_set = os.path.join(GOC, ".claude", "settings.json")
    loi, _ = Q.kiem(GOC, p_set, in_chi_tiet=False)
    ca("quyen.kiem: settings.json của gói ĐẠT", not loi, "; ".join(map(str, loi))[:300])
    goc_d = json.load(open(p_set, encoding="utf-8"))

    def hong(ten, sua):
        d = copy.deepcopy(goc_d)
        sua(d)
        p = os.path.join(tam, "settings-hong.json")
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        loi2, _ = Q.kiem(GOC, p, in_chi_tiet=False)
        ca(f"quyen.kiem bắt được: {ten}", loi2)

    hong("luật rộng Bash(py *)", lambda d: d["permissions"]["allow"].append("Bash(py *)"))
    hong("luật cho sửa tệp sẵn ngoài thư mục phiếu (Edit)", lambda d: d["permissions"]["allow"].append("Edit(./phong/**)"))
    hong("luật cho sửa cả gốc (Write)", lambda d: d["permissions"]["allow"].append("Write(./**)"))
    # vòng 8 · BH24 A2: cho sẵn sửa tệp trong giao-viec ⇒ ghi tệp Python vào đó phải còn hỏi
    hong("cho sẵn sửa giao-viec mà mất ask *.py", lambda d: d["permissions"].__setitem__(
        "ask", [x for x in d["permissions"].get("ask", []) if not x.endswith("*.py)")]))
    hong("luật ask *.py chuyển sang allow", lambda d: d["permissions"]["allow"].append("Write(./dieu-phoi/giao-viec/**/*.py)"))
    hong("mất luật cấm đọc .env", lambda d: d["permissions"].__setitem__(
        "deny", [x for x in d["permissions"]["deny"] if ".env" not in x]))

    def bo_onfailure(d):
        for nhom in d.get("hooks", {}).values():
            for m in nhom:
                for h in m.get("hooks", []):
                    h.pop("onFailure", None)
    hong("hook mất onFailure: block", bo_onfailure)

    def bo_mot_may(d):
        al = d["permissions"]["allow"]
        x = next(r for r in al if "quet_khoa.py" in r)
        d["permissions"]["allow"] = [r for r in al if "quet_khoa.py" not in r]
        return x
    hong("thiếu luật cho một máy tài liệu bảo AI gõ", bo_mot_may)
    hong("luật trỏ máy không có trong gói", lambda d: d["permissions"]["allow"].extend(
        ["Bash(py -B cong-cu/khong_co_that.py)", "Bash(py -B cong-cu/khong_co_that.py *)"]))


# ---------------------------------------------------------------- 3. kiem_may.py với claude giả
CLAUDE_GIA = r'''import json, os, sys
a = sys.argv[1:]
cd = os.environ.get("CHE_DO", "ok")
if a[:1] == ["--version"]:
    print("2.1.346 (Claude Code)")
elif a[:1] == ["auth"]:
    print(json.dumps({"loggedIn": cd != "chua-dang-nhap", "authMethod": "claude.ai"}))
elif a[:1] == ["-p"]:
    if cd == "chan":
        print(json.dumps({"type": "result", "is_error": False, "num_turns": 3, "result": "KHONG",
                          "permission_denials": [{"tool_name": "Bash", "tool_input": {"command": "py -B cong-cu/quet_khoa.py"}}],
                          "modelUsage": {"h": {"inputTokens": 10, "outputTokens": 20}}}))
    elif cd == "loi":
        print(json.dumps({"type": "result", "is_error": True, "result": "Not logged in", "num_turns": 1}))
    else:
        print(json.dumps({"type": "result", "is_error": False, "num_turns": 2, "result": "SAN SANG 588", "permission_denials": [],
                          "modelUsage": {"h": {"inputTokens": 12, "outputTokens": 40, "cacheReadInputTokens": 21000}}}))
'''


def thu_khoa_tai_ve(tam):
    """(vòng 10 · BH25 K11) KIEM-MAY đếm MỌI tệp mang dấu 'tải từ Internet', không chỉ 4 tệp gốc."""
    import importlib
    sys.path.insert(0, DAY)
    KM = importlib.import_module("kiem_may")
    g = os.path.join(tam, "khoa")
    for r in ("MO.bat", "a/b.py", "a/c.md", "d/e.txt", "_tam/rac.txt"):
        os.makedirs(os.path.dirname(os.path.join(g, r)), exist_ok=True)
        open(os.path.join(g, r), "w", encoding="utf-8").write("x\n")
    for r in ("a/b.py", "a/c.md", "d/e.txt", "_tam/rac.txt"):          # ngoài Windows: luồng phụ ghi thành tệp `tên:Zone.Identifier`
        if os.name == "nt":
            p = os.path.join(g, r) + ":Zone.Identifier"
        else:
            p = os.path.join(g, r + ":Zone.Identifier")
        open(p, "w", encoding="utf-8").write("[ZoneTransfer]\nZoneId=3\n")
    cu = (KM.GOC, KM.WIN, list(KM.KET))
    try:
        KM.GOC, KM.WIN = g, True
        del KM.KET[:]
        KM.kiem_khoa_tai_ve()
        dong = " ".join(str(x) for x in KM.KET)
        ca("KIEM-MAY: đếm mọi tệp mang dấu tải về (3/4, bỏ _tam) — K11", "3/4 tệp còn dấu" in dong, dong[:300])
    finally:
        KM.GOC, KM.WIN = cu[0], cu[1]
        KM.KET[:] = cu[2]


def thu_kiem_may(tam):
    gia = os.path.join(tam, "gia")
    os.makedirs(gia)
    open(os.path.join(gia, "claude_gia.py"), "w", encoding="utf-8").write(CLAUDE_GIA)
    if WIN:
        open(os.path.join(gia, "claude.cmd"), "w", encoding="ascii").write(f'@"{sys.executable}" -B "%~dp0claude_gia.py" %*\r\n')
    else:
        p = os.path.join(gia, "claude")
        open(p, "w", encoding="utf-8").write(f'#!/bin/sh\nexec "{sys.executable}" -B "$(dirname "$0")/claude_gia.py" "$@"\n')
        os.chmod(p, 0o755)
    bao = os.path.join(GOC, "_tam", "kiem-may.txt")
    cu = open(bao, "rb").read() if os.path.isfile(bao) else None

    def chay(che_do, *tham):
        env = dict(os.environ, CHE_DO=che_do, PATH=gia + os.pathsep + os.environ.get("PATH", ""), PYTHONUTF8="1")
        r = subprocess.run([sys.executable, "-B", os.path.join(DAY, "kiem_may.py"), *tham], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", env=env, timeout=300)
        return r.returncode, r.stdout + r.stderr

    try:
        # Máy thử không thoả điều kiện ngoài khung (ổ đĩa, OneDrive…) thì ca "ok" có thể có ❌ không liên quan;
        # chỉ xét dòng của mục Claude Code / chạy thử.
        ma, ra = chay("ok", "--chay-thu", "--claude")
        ca("kiem_may: claude ổn ⇒ dòng chạy thử ✅ SAN SANG", "✅ Chạy thử (Claude)" in ra and "SAN SANG" in ra, ra[-400:])
        ca("kiem_may: chạy thử máy (quet_khoa) không lỗi", "❌ Chạy thử (máy)" not in ra, ra[-400:])
        ma, ra = chay("chan", "--chay-thu", "--claude")
        ca("kiem_may: Claude bị chặn quyền ⇒ ❌ [L06], mã 1", ma == 1 and "[L06]" in ra, ra[-400:])
        ma, ra = chay("loi", "--chay-thu", "--claude")
        ca("kiem_may: Claude báo lỗi ⇒ ❌ [L05]", ma == 1 and "[L05]" in ra, ra[-400:])
        ma, ra = chay("chua-dang-nhap")
        ca("kiem_may: chưa đăng nhập ⇒ có ❌, mã 1", ma == 1 and "❌" in ra, ra[-400:])
        ma, ra = chay("ok", "--mo")
        ca("kiem_may --mo: không in ✅/⚠️ (chỉ lỗi chặn)", "✅" not in ra and "⚠️" not in ra, ra[-400:])
    finally:
        if cu is None:
            if os.path.isfile(bao):
                os.remove(bao)
        else:
            open(bao, "wb").write(cu)


# ---------------------------------------------------------------- 4. uoc_luot.py (chỉ Bản Trọn bộ)
def thu_uoc_luot(tam):
    if not os.path.isfile(os.path.join(DAY, "uoc_luot.py")) or not os.path.isdir(os.path.join(GOC, "dieu-phoi", "quy-trinh")):
        print("BỎ QUA uoc_luot (gói này không có quy trình liên phòng)")
        return
    import uoc_luot as U
    qt_tam = os.path.join(tam, "quy-trinh")
    os.makedirs(os.path.join(qt_tam, "nhat-ky"))
    shutil.copy(os.path.join(U.QT, "dung-thuong-hieu.json"), qt_tam)
    sd_tam = os.path.join(tam, "SO-DO-LUOT.tsv")
    shutil.copy(U.SO_DO, sd_tam)
    QT0, SD0 = U.QT, U.SO_DO
    U.QT, U.SO_DO = qt_tam, sd_tam
    try:
        sd = U.doc_so_do()
        ca("uoc_luot: đọc sổ đo có bai-fb 614.044", sd.get("bai-fb", {}).get("token") == 614044)
        qt = U.doc_qt("dung-thuong-hieu")
        tong = U.dong_tong(qt)
        ca("uoc_luot: dòng tổng có ước token, KHÔNG ghi % hạn mức (vòng 10)", "ƯỚC TOKEN" in tong[0] and not any("hạn mức" in x for x in tong))
        n1, n2 = U.dong_cho(qt, 1, "THUCAIDAT"), U.dong_cho(qt, 2, "THUCAIDAT")
        ca("uoc_luot: chặng 1 không nhắc 'đóng cửa sổ'", "đóng cửa sổ" not in n1[0])
        ca("uoc_luot: chặng 2 nhắc mở phiên mới", "mở phiên mới" in n2[0])
        ca("uoc_luot: dòng chờ có lệnh làm tiếp kèm mã", "THUCAIDAT" in n2[1] and "/mo-phien" in n2[1])
        nk = os.path.join(qt_tam, "nhat-ky", "THUCAIDAT.md")
        open(nk, "w", encoding="utf-8").write(
            f"# Nhật ký quy trình {qt['tieu_de']} · mã THUCAIDAT\n\n"
            "- 2026-12-14 10:00:00 · chặng 1 ĐẠT — ok\n- 2026-12-14 10:00:01 · chặng 2 — chờ thợ (chưa có ra/ban-giao.json)\n")
        ds = U.doc_nhat_ky()
        ca("uoc_luot: đọc nhật ký ⇒ chờ ở chặng 2", ds and ds[0][0] == "THUCAIDAT" and ds[0][2].startswith("CHỜ") and ds[0][3] == 2)
        ca("uoc_luot: tìm lại tên quy trình từ tiêu đề", U.ten_qt_tu_tieu_de(qt["tieu_de"]) == "dung-thuong-hieu")
        open(nk, "a", encoding="utf-8").write("- 2026-12-14 11:00:00 · XONG 3/3 chặng đã chọn ĐẠT\n")
        ca("uoc_luot: nhật ký có XONG ⇒ trạng thái XONG", U.doc_nhat_ky()[0][2] == "XONG")
        rc = U.main(["ghi-do", "--viec", "bai-fb", "--token", "500000", "--phan-tram", "12"])
        sd = U.doc_so_do()["bai-fb"]
        ca("uoc_luot ghi-do: thêm lần đo, trung vị + % đúng", rc == 0 and sd["n"] == 2 and sd["token"] == 557022 and sd["pct"] == 12)
        ca("uoc_luot ghi-do: mã việc bậy bị từ chối", U.main(["ghi-do", "--viec", "Bai FB", "--token", "1"]) == 2)
        ca("uoc_luot ghi-do: % ngoài (0,100] bị từ chối", U.main(["ghi-do", "--viec", "bai-fb", "--token", "1", "--phan-tram", "150"]) == 2)
    finally:
        U.QT, U.SO_DO = QT0, SD0


def main():
    tam = tempfile.mkdtemp(prefix="thu-cai-dat-")
    try:
        thu_gia_lap()
        thu_kiem(tam)
        thu_uoc_luot(tam)
        thu_kiem_may(tam)
        thu_khoa_tai_ve(tam)
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    hong = [t for t, d in KQ if not d]
    print(f"\n{len(KQ) - len(hong)}/{len(KQ)} ca ĐẠT" + (f" — TRƯỢT: {', '.join(hong)}" if hong else ""))
    return 1 if hong else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kiem_may.py — kiểm máy người mua MỘT lệnh, nói tiếng Việt, mỗi chỗ hỏng kèm cách sửa (vòng 7 kênh 2 · 14/12/2026).

Người mua không gõ lệnh này: bấm đúp `KIEM-MAY.bat` ở gốc khung. Máy KHÔNG cài gì, KHÔNG sửa gì ngoài `_tam/kiem-may.txt`,
KHÔNG gọi mạng (trừ bước 3 dưới đây, khi người mua gõ C để đồng ý).

  py -B cong-cu/cai-dat/kiem_may.py               # 1. kiểm máy: Python, Claude Code, đăng nhập, chỗ đặt thư mục, khoá tải về,
                                                   #    ổ đĩa, luật quyền, hook chặn, đồ phòng cần (Node…), đồ cài thêm trong tài khoản
  py -B cong-cu/cai-dat/kiem_may.py --chay-thu    # 2. + chạy thử một việc nhỏ thật bằng máy (quét khoá, 0 lượt Claude)
  py -B cong-cu/cai-dat/kiem_may.py --chay-thu --claude
                                                   # 3. + nhờ Claude Code (model Haiku, chế độ không hỏi) chạy đúng việc đó:
                                                   #    thấy tận mắt quyền dựng sẵn chạy thẳng, hook không chặn oan, và đo
                                                   #    lượt này tốn bao nhiêu token. Tốn ~1 lượt nhỏ của gói Claude.
  --mo   bản gọn cho MO.bat: chỉ in khi có lỗi chặn, im khi ổn.
Mã thoát: 0 SẴN SÀNG · 1 còn lỗi chặn (❌) · 2 gọi sai.
Mỗi lỗi có mã Lxx — tra `LOI-HAY-GAP.md` ở gốc khung.
Chỉ thư viện chuẩn. Chạy được cả macOS/Linux (python3) để thợ kiểm; phần chỉ-Windows ghi "bỏ qua (không phải Windows)".
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

for _st in (sys.stdout, sys.stderr):
    try:
        _st.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass

DAY = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.abspath(os.path.join(DAY, "..", ".."))
WIN = os.name == "nt"
PY_LENH = "py" if WIN else "python3"
DUONG_TOI_DA = 170          # HUONG-DAN mục 7: gốc dài quá ~170 ký tự dễ chạm giới hạn 260 ký tự của Windows
O_DIA_TOI_THIEU_GB = 2
VIEC_NHO = ["-B", "cong-cu/quet_khoa.py"]     # việc nhỏ thật: chỉ đọc, có sẵn trong cả 2 gói, đã được cho sẵn quyền

OK, CANH, LOI, TIN = "✅", "⚠️ ", "❌", "ℹ️ "
KET = []   # (mức, mục, ghi, cách sửa, mã)


def ghi(muc, ten, noi, sua="", ma=""):
    KET.append((muc, ten, noi, sua, ma))


def chay(lenh, timeout=30, **kw):
    """-> (mã, chữ ra) — không bao giờ ném lỗi."""
    try:
        r = subprocess.run(lenh, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout, **kw)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except FileNotFoundError:
        return 127, "không có lệnh"
    except subprocess.TimeoutExpired:
        return 124, f"quá {timeout} giây"
    except Exception as e:  # noqa: BLE001
        return 1, f"{type(e).__name__}: {e}"


def lenh_claude():
    """Đường dẫn claude chạy được bằng subprocess (Windows: claude.exe hoặc claude.cmd)."""
    return shutil.which("claude")


# ---------------------------------------------------------------- 1. Python
def kiem_python():
    v = sys.version_info
    if v[:2] < (3, 10):
        ghi(LOI, "Python", f"Python {v.major}.{v.minor} cũ (cần 3.10 trở lên)",
            "Cài Python mới: https://www.python.org/downloads/ (tick \"py launcher\") hoặc `winget install -e --id Python.Python.3.12`", "L04")
    else:
        ghi(OK, "Python", f"Python {v.major}.{v.minor}.{v.micro}")
    if WIN:
        if "WindowsApps" in sys.executable:
            ghi(LOI, "Lệnh py", "đang chạy Python bản Microsoft Store — bản này KHÔNG có lệnh `py`, hook của khung sẽ chặn mọi công cụ",
                "Gỡ Python Store, cài từ python.org (tick \"py launcher\"). Rồi Settings > Apps > Advanced app settings > App execution aliases: tắt python.exe/python3.exe", "L04")
        elif not shutil.which("py"):
            ghi(LOI, "Lệnh py", "không có lệnh `py` — thiếu py thì hook của khung chặn MỌI công cụ của Claude Code",
                "Cài lại Python từ python.org, nhớ tick \"py launcher\" và \"Add python.exe to PATH\"", "L04")
        else:
            ghi(OK, "Lệnh py", "có")


# ---------------------------------------------------------------- 2. Claude Code + đăng nhập
def kiem_claude():
    c = lenh_claude()
    if not c:
        ghi(LOI, "Claude Code", "chưa cài — lệnh `claude` không có trên máy",
            "Mở PowerShell, dán: irm https://claude.ai/install.ps1 | iex — xong đóng hết cửa sổ, bấm lại KIEM-MAY.bat", "L03")
        return False
    ma, ra = chay([c, "--version"], timeout=30)
    phien_ban = (ra.strip().splitlines() or ["?"])[0][:60]
    ghi(OK if ma == 0 else CANH, "Claude Code", f"có ({phien_ban})" if ma == 0 else f"có nhưng `claude --version` lỗi: {phien_ban}",
        "" if ma == 0 else "Cài lại: irm https://claude.ai/install.ps1 | iex", "" if ma == 0 else "L03")
    ma, ra = chay([c, "auth", "status"], timeout=30)
    try:
        d = json.loads(ra[ra.index("{"):ra.rindex("}") + 1])
    except ValueError:
        ghi(CANH, "Đăng nhập", "không đọc được trạng thái đăng nhập (bản Claude Code cũ?)",
            "Mở MO.bat, gõ /login nếu được hỏi. Hoặc cập nhật: claude update", "L05")
        return True
    if d.get("loggedIn"):
        cach = d.get("authMethod") or "?"
        ghi(OK, "Đăng nhập", f"đã đăng nhập ({cach})")
        if str(cach).lower() in ("api_key", "apikey", "api-key"):
            ghi(CANH, "Cách trả tiền", "đang đăng nhập bằng KHOÁ API — mỗi lượt trừ tiền theo token, không dùng hạn mức gói Pro",
                "Nếu anh/chị có gói Pro: gõ claude, rồi /logout và /login chọn tài khoản Claude (Pro/Max)", "L05")
    else:
        ghi(LOI, "Đăng nhập", "Claude Code chưa đăng nhập",
            "Bấm MO.bat, chọn đăng nhập bằng tài khoản Claude (gói Pro), làm theo trình duyệt mở ra", "L05")
    return True


# ---------------------------------------------------------------- 3. Chỗ đặt thư mục
def kiem_cho_dat():
    g = GOC
    ten = os.path.basename(g)
    cha = os.path.basename(os.path.dirname(g))
    if WIN and re.search(r"\\AppData\\Local\\Temp\\", g, re.I):
        ghi(LOI, "Chỗ đặt", "đang chạy từ BÊN TRONG tệp zip (thư mục tạm của Windows) — tắt máy là mất hết",
            "Bấm chuột phải tệp .zip > Extract All, chọn ổ D:\\ hoặc C:\\, rồi chạy KIEM-MAY.bat trong thư mục vừa giải nén", "L01")
        return
    if ten and ten.lower() == cha.lower():
        ghi(CANH, "Chỗ đặt", f"thư mục lồng nhau ({cha}\\{ten}) — dễ mở nhầm thư mục ngoài",
            f"Chuyển mọi thứ trong {ten}\\ ra ngoài một cấp, hoặc luôn bấm MO.bat ở thư mục trong cùng", "L01")
    if len(g) > DUONG_TOI_DA:
        ghi(CANH, "Đường dẫn", f"dài {len(g)} ký tự — Windows giới hạn 260 ký tự cho cả đường dẫn tệp, tệp sâu bên trong có thể lỗi",
            "Chuyển thư mục lên gần gốc ổ, ví dụ D:\\mnmd\\", "L09")
    else:
        ghi(OK, "Đường dẫn", f"{len(g)} ký tự (dưới {DUONG_TOI_DA})")
    if re.search(r"onedrive", g, re.I):
        ghi(CANH, "OneDrive", "thư mục nằm trong OneDrive — OneDrive có thể giữ tệp 'chỉ trên mây' hoặc khoá tệp khi đang đồng bộ",
            "Chuyển thư mục ra ngoài OneDrive (ví dụ D:\\mnmd\\), hoặc chuột phải thư mục > Always keep on this device", "L10")
    if WIN and re.search(r"\\Program Files", g, re.I):
        ghi(LOI, "Chỗ đặt", "nằm trong Program Files — Windows không cho ghi tệp ở đây",
            "Chuyển sang D:\\mnmd\\ hoặc thư mục Documents", "L01")


def kiem_khoa_tai_ve():
    if not WIN:
        ghi(TIN, "Khoá tải về", "bỏ qua (không phải Windows)")
        return
    # (vòng 10 · BH25 K11) đếm MỌI tệp của khung (trước chỉ đếm 4 tệp gốc ⇒ báo "4 tệp" khi cả 590 tệp mang dấu)
    bi, tong = [], 0
    for g, ds, fs in os.walk(GOC):
        ds[:] = [d for d in ds if d not in ("_tam", ".git", "node_modules", "__pycache__")]
        for f in fs:
            if ":" in f:                  # luồng phụ (máy thử ngoài Windows ghi `tệp:Zone.Identifier` thành tệp thường)
                continue
            tong += 1
            p = os.path.join(g, f)
            try:
                with open(p + ":Zone.Identifier", encoding="utf-8", errors="replace") as fz:
                    if re.search(r"ZoneId\s*=\s*[34]", fz.read()):
                        bi.append(os.path.relpath(p, GOC).replace(os.sep, "/"))
            except OSError:
                pass
    if bi:
        ghi(CANH, "Khoá tải về", f"{len(bi)}/{tong} tệp còn dấu 'tải từ Internet' (vd {bi[0]}) — Windows sẽ hiện \"Windows protected your PC\"",
            f"Mở PowerShell, dán: Get-ChildItem -LiteralPath \"{GOC}\" -Recurse | Unblock-File", "L02")
    else:
        ghi(OK, "Khoá tải về", "không còn dấu 'tải từ Internet'")


def kiem_o_dia():
    try:
        gb = shutil.disk_usage(GOC).free / 1024 ** 3
    except OSError:
        return
    if gb < O_DIA_TOI_THIEU_GB:
        ghi(CANH, "Ổ đĩa", f"còn {gb:.1f} GB — dưới {O_DIA_TOI_THIEU_GB} GB, việc tạo ảnh/video/web dễ hỏng giữa chừng",
            "Dọn ổ, hoặc chuyển thư mục khung sang ổ khác còn trống", "L11")
    else:
        ghi(OK, "Ổ đĩa", f"còn {gb:.0f} GB")


# ---------------------------------------------------------------- 4. Luật quyền + hook
def doc_settings():
    p = os.path.join(GOC, ".claude", "settings.json")
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError) as e:
        ghi(LOI, "Luật khung", f"không đọc được .claude/settings.json ({type(e).__name__})",
            "Giải nén lại gói từ tệp zip gốc (tệp luật hỏng hoặc thiếu)", "L12")
        return None


def kiem_quyen():
    sys.path.insert(0, DAY)
    try:
        import quyen  # noqa: E402
    except ImportError:
        ghi(CANH, "Quyền dựng sẵn", "thiếu cong-cu/cai-dat/quyen.py", "Giải nén lại gói", "L12")
        return
    p_set = os.path.join(GOC, ".claude", "settings.json")
    loi, so = quyen.kiem(GOC, p_set, in_chi_tiet=False)
    if loi:
        ghi(CANH, "Quyền dựng sẵn", f"{len(loi)} chỗ lệch: {loi[0][:150]}",
            "Không tự sửa settings.json. Giải nén lại gói; nếu vẫn lệch, gửi tệp _tam/kiem-may.txt cho người bán", "L06")
    else:
        ghi(OK, "Quyền dựng sẵn", f"{so['may_cho_san']} máy kiểm chạy thẳng không hỏi; sửa tệp và lệnh lạ vẫn hỏi; chặn đọc tệp khoá còn nguyên")
    if os.path.isfile(os.path.join(GOC, ".claude", "settings.local.json")):
        ghi(TIN, "Quyền riêng", "có .claude/settings.local.json — đây là chỗ Claude Code ghi khi anh/chị bấm \"Yes, and don't ask again\"; khung không đụng tới")


def lenh_hook(d, ten):
    for x in (d.get("hooks") or {}).get("PreToolUse", []) + (d.get("hooks") or {}).get("Stop", []):
        for h in x.get("hooks", []):
            if ten in json.dumps(h):
                return h
    return None


def kiem_hook(d):
    h = lenh_hook(d, "chan_loi_khai.py")
    if not h:
        ghi(LOI, "Hook chặn", "settings.json mất hook chan_loi_khai.py", "Giải nén lại gói", "L12")
        return
    may = os.path.join(GOC, ".claude", "hooks", "chan_loi_khai.py")
    if not os.path.isfile(may):
        ghi(LOI, "Hook chặn", "thiếu .claude/hooks/chan_loi_khai.py — hook hỏng thì MỌI công cụ bị chặn", "Giải nén lại gói", "L12")
        return
    py = h.get("command") if WIN else sys.executable   # Windows: đúng lệnh Claude Code sẽ gọi (`py`)
    env = dict(os.environ, CLAUDE_PROJECT_DIR=GOC)
    env.pop("MNMD_VAI", None)
    qua = json.dumps({"tool_name": "Read", "tool_input": {"file_path": os.path.join(GOC, "AGENTS.md")}, "cwd": GOC})
    chan = json.dumps({"tool_name": "Read", "agent_type": "nghiem-thu", "cwd": GOC,
                       "tool_input": {"file_path": os.path.join(GOC, "dieu-phoi", "giao-viec", "VD", "BAO-CAO.md")}})
    m1, r1 = chay([py, "-B", may], input=qua, env=env, cwd=GOC)
    m2, r2 = chay([py, "-B", may], input=chan, env=env, cwd=GOC)
    if m1 == 0 and m2 == 2:
        ghi(OK, "Hook chặn", "chạy được: cho qua việc thường, chặn đúng ca phải chặn")
    elif m1 == 127:
        ghi(LOI, "Hook chặn", f"không gọi được `{py}` — Claude Code sẽ chặn MỌI công cụ (\"hook error\")",
            "Cài Python từ python.org, tick \"py launcher\"", "L04")
    else:
        ghi(LOI, "Hook chặn", f"chạy lệch (việc thường: mã {m1}, ca phải chặn: mã {m2}) · {(r1 or r2).strip()[:120]}",
            "Gửi tệp _tam/kiem-may.txt cho người bán", "L06")


# ---------------------------------------------------------------- 5. Đã tin thư mục chưa (Claude Code tự hỏi lần đầu)
def kiem_tin_thu_muc():
    p = os.path.join(os.path.expanduser("~"), ".claude.json")
    try:
        d = json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        ghi(TIN, "Tin thư mục", "chưa mở Claude Code lần nào trên máy này — lần đầu bấm MO.bat sẽ hỏi \"Do you trust the files…\": chọn Yes")
        return
    du_an = d.get("projects") or {}
    ung = {GOC, GOC.replace("\\", "/")}
    ung |= {x[0].lower() + x[1:] for x in list(ung) if x} | {x[0].upper() + x[1:] for x in list(ung) if x}
    for k in ung:
        if k in du_an:
            if du_an[k].get("hasTrustDialogAccepted"):
                ghi(OK, "Tin thư mục", "đã chọn Yes ở câu hỏi tin thư mục")
            else:
                ghi(CANH, "Tin thư mục", "Claude Code đã mở ở đây nhưng CHƯA tin thư mục — luật dựng sẵn và hook không chạy, việc gì cũng hỏi",
                    "Bấm MO.bat, ở câu \"Do you trust the files in this folder?\" chọn Yes", "L07")
            return
    ghi(TIN, "Tin thư mục", "chưa mở Claude Code ở thư mục này — lần đầu bấm MO.bat sẽ hỏi \"Do you trust…\": chọn Yes")


# ---------------------------------------------------------------- 6. Đồ phòng cần (Bản Trọn bộ) + đồ cài thêm trong tài khoản
def kiem_do_phong():
    p = os.path.join(GOC, "cong-cu", "phu-thuoc")
    if not os.path.isfile(os.path.join(p, "yeu_cau_may.py")):
        return
    sys.path.insert(0, p)
    try:
        import yeu_cau_may as Y  # noqa: E402
        ket = Y.do_may(Y.doc())
    except Exception as e:  # noqa: BLE001
        ghi(TIN, "Đồ phòng cần", f"không dò được ({type(e).__name__})")
        return
    ket = [x for x in ket if x[0].get("ma") not in ("python", "claude-code", "o-dia")]   # 3 món này đã kiểm ở trên
    thieu = [(m, g, ph) for m, co, g, ph in ket if not co]
    bb = [(m, g) for m, g, ph in thieu if any(muc == "bat_buoc" for _, muc, _ in ph)]
    if not thieu:
        ghi(OK, "Đồ phòng cần", f"đủ {len(ket)} món cho các phòng đang bật")
        return
    for m, g in bb:
        ghi(CANH, "Đồ phòng cần", f"thiếu {m['ten']} ({g}) — phòng cần món này sẽ dừng, phòng khác vẫn chạy",
            f"Cài: {m['cai_windows']}", "L08")
    tc = [m["ten"] for m, g, ph in thieu if (m, g) not in bb]
    if tc:
        ghi(TIN, "Đồ tuỳ chọn", "chưa có: " + ", ".join(tc) + " — không cần cho việc đầu tiên (bảng đủ: cong-cu/phu-thuoc/YEU-CAU-MAY.md)")


CAI_ANH_MIEN_PHI = "py -m pip install pillow numpy"   # giống hệt README Bản Miễn phí và shop_chung.cach_cai_anh()


def kiem_thu_vien_anh(gon=False):
    """(vòng 18) Phòng Shop trên sàn cần Pillow + numpy. Bản Trọn bộ đã dò qua yeu_cau_may (món `thu-vien-anh`); bản Miễn phí
    không có máy đó ⇒ dò ở đây, báo TRƯỚC khi chạy, một cách cài. `gon` (MO.bat): báo một lần, lần sau im nếu vẫn như cũ."""
    if not os.path.isdir(os.path.join(GOC, "phong", "shop-san")):
        return
    if os.path.isfile(os.path.join(GOC, "cong-cu", "phu-thuoc", "yeu_cau_may.py")):
        return
    import importlib.util
    thieu = [t for t, m in (("Pillow", "PIL"), ("numpy", "numpy")) if importlib.util.find_spec(m) is None]
    dau = os.path.join(GOC, "_tam", "thu-vien-anh.txt")
    if gon:
        try:
            cu = open(dau, encoding="utf-8").read().strip()
        except OSError:
            cu = None
        if thieu and cu != ",".join(thieu):
            print(f"[MAY] Phòng Shop trên sàn cần {' + '.join(thieu)} (đọc, ghép ảnh chụp). Cài một lần — mở PowerShell ở thư mục này, dán: "
                  f"{CAI_ANH_MIEN_PHI} — rồi bấm lại MO.bat.")
        try:
            os.makedirs(os.path.dirname(dau), exist_ok=True)
            with open(dau, "w", encoding="utf-8") as f:   # ghi: _tam của khung (dấu đã báo, để lần sau không báo lại)
                f.write(",".join(thieu))
        except OSError:
            pass
        return
    if thieu:
        ghi(CANH, "Thư viện ảnh", f"thiếu {', '.join(thieu)} — phòng Shop trên sàn dừng ở bước ảnh (chữ vẫn soạn được)",
            f"Mở PowerShell ở thư mục này, dán: {CAI_ANH_MIEN_PHI} — rồi bấm lại KIEM-MAY.bat", "L08")
    else:
        ghi(OK, "Thư viện ảnh", "có Pillow, numpy cho phòng Shop trên sàn")


def kiem_do_cai_them():
    """Đồ cài thêm trong TÀI KHOẢN (không phải của khung) — mỗi lượt Claude nạp thêm, tốn token (HUONG-DAN mục 5)."""
    nha = os.path.join(os.path.expanduser("~"), ".claude")
    dem = {}
    for ten, thu_muc in (("skill riêng", "skills"), ("agent riêng", "agents")):
        q = os.path.join(nha, thu_muc)
        try:
            dem[ten] = len([x for x in os.listdir(q) if not x.startswith(".")])
        except OSError:
            dem[ten] = 0
    try:
        s = json.load(open(os.path.join(nha, "settings.json"), encoding="utf-8"))
        dem["plugin"] = len([k for k, v in (s.get("enabledPlugins") or {}).items() if v])
    except (OSError, ValueError):
        dem["plugin"] = 0
    tong = sum(dem.values())
    noi = ", ".join(f"{v} {k}" for k, v in dem.items() if v) or "không có"
    if tong >= 10:
        ghi(CANH, "Đồ cài thêm", f"tài khoản có {noi} — mỗi lượt Claude đọc thêm mô tả của chúng (đo 13/12: 30 món ≈ +7.000 token/lượt)",
            "Không bắt buộc. Muốn tiết kiệm: gỡ bớt skill/plugin/agent không dùng trong ~/.claude/ (khung không đụng tới)", "L13")
    else:
        ghi(TIN, "Đồ cài thêm", f"tài khoản: {noi}")


# ---------------------------------------------------------------- 7. Chạy thử việc nhỏ thật
def chay_thu_may():
    t = time.time()
    ma, ra = chay([PY_LENH if WIN else sys.executable] + VIEC_NHO, timeout=180, cwd=GOC,
                  env=dict(os.environ, PYTHONUTF8="1"))
    dong = (ra.strip().splitlines() or [""])[-1][:140]
    if ma == 0:
        ghi(OK, "Chạy thử (máy)", f"quét khoá cả thư mục trong {time.time() - t:.1f} giây: {dong}")
        return True
    if ma == 1 and "có khoá" in ra:
        ghi(CANH, "Chạy thử (máy)", f"chạy được, nhưng có tệp lọt khoá: {dong}",
            "Xoá khoá khỏi tệp đó (khoá đặt trong biến môi trường, không ghi vào tệp)", "L14")
        return True
    ghi(LOI, "Chạy thử (máy)", f"quét khoá hỏng (mã {ma}): {dong}", "Gửi _tam/kiem-may.txt cho người bán", "L06")
    return False


# Một dòng, không có ký tự < > | & ^ % " — nếu `claude` là claude.cmd (cài qua npm), cmd.exe đọc lại dòng lệnh và các ký tự đó vỡ.
LOI_NHAC = ("Chạy đúng MỘT lệnh sau bằng công cụ dòng lệnh, không làm gì khác, không đọc tệp nào: {lenh} . "
            "Sau đó trả lời đúng một dòng: SAN SANG kèm số file đã quét nếu lệnh chạy xong, hoặc KHONG kèm lý do.")


def chay_thu_claude():
    """Nhờ Claude Code chạy đúng việc nhỏ ở chế độ KHÔNG HỎI (dontAsk: lệnh chưa được cho sẵn ⇒ bị từ chối, không treo)."""
    c = lenh_claude()
    if not c:
        return
    lenh = f"{PY_LENH} " + " ".join(VIEC_NHO)
    t = time.time()
    ma, ra = chay([c, "-p", LOI_NHAC.format(lenh=lenh), "--model", "haiku", "--permission-mode", "dontAsk",
                   "--output-format", "json", "--max-turns", "4"], timeout=300, cwd=GOC,
                  env=dict(os.environ, CLAUDE_PROJECT_DIR=GOC))
    try:
        d = json.loads(ra[ra.index("{"):ra.rindex("}") + 1])
    except ValueError:
        ghi(LOI, "Chạy thử (Claude)", f"Claude Code không trả kết quả đọc được (mã {ma}): {ra.strip()[:160]}",
            "Bấm MO.bat xem Claude Code có mở được không; chưa đăng nhập thì gõ /login", "L05")
        return
    tu_choi = d.get("permission_denials") or []
    token = 0
    for u in (d.get("modelUsage") or {}).values():
        token += sum(int(u.get(k) or 0) for k in ("inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens"))
    if not token:
        u = d.get("usage") or {}
        token = sum(int(u.get(k) or 0) for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    tra_loi = str(d.get("result") or "").strip()
    do = f"{d.get('num_turns', '?')} bước, " + f"{token:,}".replace(",", ".") + f" token, {time.time() - t:.0f} giây"
    if d.get("is_error"):
        ghi(LOI, "Chạy thử (Claude)", f"lỗi: {tra_loi[:160]} ({do})",
            "Chưa đăng nhập ⇒ bấm MO.bat gõ /login · hết hạn mức ⇒ chờ tới giờ mở lại (Claude Code báo giờ)", "L05")
    elif tu_choi:
        bi = "; ".join(str((x.get("tool_input") or {}).get("command") or x.get("tool_name"))[:80] for x in tu_choi[:3])
        ghi(LOI, "Chạy thử (Claude)", f"Claude Code vẫn bị chặn quyền {len(tu_choi)} lần ({bi}) — đây là lỗi khung, không phải lỗi anh/chị",
            "Gửi _tam/kiem-may.txt cho người bán (kèm dòng này)", "L06")
    elif tra_loi.upper().startswith("SAN SANG"):
        ghi(OK, "Chạy thử (Claude)", f"Claude Code tự chạy việc nhỏ, không hỏi quyền lần nào: \"{tra_loi[:60]}\" ({do})")
    else:
        ghi(CANH, "Chạy thử (Claude)", f"Claude trả lời lạ: \"{tra_loi[:100]}\" ({do})", "Chạy lại KIEM-MAY.bat; vẫn vậy thì gửi _tam/kiem-may.txt", "L06")


# ---------------------------------------------------------------- in
def in_ket(gon=False):
    loi = [x for x in KET if x[0] == LOI]
    canh = [x for x in KET if x[0] == CANH]
    dong = []
    for muc, ten, noi, sua, ma in KET:
        if gon and muc != LOI:
            continue
        dong.append(f"{muc} {ten}: {noi}" + (f"  [{ma}]" if ma else ""))
        if sua and muc in (LOI, CANH):
            dong.append(f"     → Cách sửa: {sua}")
    if loi:
        dong.append(f"\nKẾT LUẬN: CHƯA SẴN SÀNG — {len(loi)} lỗi chặn (❌). Sửa theo dòng \"Cách sửa\", rồi bấm lại KIEM-MAY.bat."
                    "\n          Tra lỗi theo mã [Lxx]: mở LOI-HAY-GAP.md ở thư mục này.")
    elif not gon:
        dong.append(f"\nKẾT LUẬN: ĐÃ SẴN SÀNG" + (f" ({len(canh)} điều nên xem — ⚠️, không chặn)" if canh else "")
                    + ". Bước tiếp: bấm MO.bat.")
    s = "\n".join(dong)
    if s:
        print(s)
    if gon:                      # bản gọn cho MO.bat: không ghè lên báo cáo đầy đủ của KIEM-MAY.bat
        return 1 if loi else 0
    try:
        os.makedirs(os.path.join(GOC, "_tam"), exist_ok=True)
        with open(os.path.join(GOC, "_tam", "kiem-may.txt"), "w", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M") + f" · {sys.platform} · Python {sys.version.split()[0]}\n"
                    + "\n".join(f"{m} {t}: {n} {('[' + c + ']') if c else ''}" for m, t, n, _, c in KET) + "\n")
    except OSError:
        pass
    return 1 if loi else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Kiểm máy người mua một lệnh")
    ap.add_argument("--chay-thu", action="store_true", help="chạy thử một việc nhỏ thật (0 lượt Claude)")
    ap.add_argument("--claude", action="store_true", help="kèm --chay-thu: nhờ Claude Code chạy việc nhỏ (tốn ~1 lượt nhỏ)")
    ap.add_argument("--mo", action="store_true", help="bản gọn cho MO.bat: chỉ in lỗi chặn")
    ap.add_argument("--thieu-node", action="store_true",
                    help="(vòng 10 · BH25 K10) nút .bat của bot không thấy Node: in thông báo CÓ DẤU rồi thoát mã 7 "
                         "(mã riêng: .bat biết Python đã in xong; Python hỏng thì .bat in bản không dấu)")
    a = ap.parse_args(argv)
    if a.thieu_node:
        print("\nDỪNG — máy chưa có Node.js (cần bản 18 trở lên), nút này không chạy được.\n"
              "       Cài bản LTS ở https://nodejs.org, mở lại cửa sổ rồi bấm đúp lại nút này.\n"
              "       Kiểm cả máy: bấm đúp KIEM-MAY.bat ở gốc khung.\n")
        return 7
    if not a.mo:
        print(f"Kiểm máy cho thư mục: {GOC}\n")
    kiem_python()
    co_claude = kiem_claude() if not a.mo else bool(lenh_claude())
    kiem_cho_dat()
    if not a.mo:
        kiem_khoa_tai_ve()
        kiem_o_dia()
    d = doc_settings()
    if d is not None:
        kiem_hook(d)
        if not a.mo:
            kiem_quyen()
    if not a.mo:
        kiem_tin_thu_muc()
        kiem_do_phong()
        kiem_thu_vien_anh()
        kiem_do_cai_them()
    else:
        kiem_thu_vien_anh(gon=True)
    if a.chay_thu:
        if chay_thu_may() and a.claude and co_claude and not any(x[0] == LOI for x in KET):
            chay_thu_claude()
        elif a.claude and any(x[0] == LOI for x in KET):
            ghi(TIN, "Chạy thử (Claude)", "bỏ qua — sửa lỗi ❌ ở trên trước, không tốn lượt vô ích")
    return in_ket(gon=a.mo)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_chan_bao_xong.py — thử hook Stop `chan_bao_xong.py` trên một khung tạm (12/12/2026; thêm ca vòng 4 13/12/2026).

    py -B .claude/hooks/thu_chan_bao_xong.py        (máy thử chạy được cả bằng python3 trên máy khác)

Dựng khung tạm (AGENTS.md, sổ chung, máy kiem_phieu.py thật, hook thật), rồi thử từng ca:
cho qua khi không có phiếu / đã ghi nhật ký kết luận khớp máy; chặn khi phiếu mở chưa có đầu ra, đầu ra trượt máy,
đạt mà chưa ghi nhật ký, dòng sổ chỉ nhắc mã (không kết luận), dòng ĐẠT giả không khớp máy, mã gần giống (P010),
phiếu bỏ quên lâu ngày, lần dừng lặp (tối đa 3 lần rồi cho dừng kèm cảnh báo). Mã thoát 0 = mọi ca đúng. Chỉ thư viện chuẩn.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

DAY = os.path.dirname(os.path.abspath(__file__))
GOC_THAT = os.path.dirname(os.path.dirname(DAY))
HOOK = os.path.join(DAY, "chan_bao_xong.py")
KIEM = os.path.join(GOC_THAT, "dieu-phoi", "giao-viec", "kiem_phieu.py")

PHIEU = """MODEL: inherit · EFFORT: low — ca thử

# Phiếu {ma} — ca thử hook · 2026-12-12 · Điều phối giao · thợ: agent con `tho`

## 1. ĐỌC TRƯỚC
- không có

## 2. VIỆC
1. Viết `loi-chao.md` ba dòng, có chữ "xin chào".

## 3. ĐƯỢC GHI
- Đầu ra: `dieu-phoi/giao-viec/{ma}/ra/**`

## 4. CẤM ĐỤNG
- Mọi sổ.

## 5. BÁO VỀ
- Tự kiểm bằng kiem_phieu.py.

## 6. GÓC KHUẤT
- không có

## KIỂM
- co_file: loi-chao.md
- so_dong: loi-chao.md >= 3
- moi_hon_phieu: loi-chao.md
- co_chu: loi-chao.md ~ xin chào
"""

SO_CHUNG = """# Sổ chung

## NHẬT KÝ ĐIỀU PHỐI
<!-- mới nhất lên đầu -->
{dong}
"""


def dung_khung(tam, dong_nhat_ky=""):
    os.makedirs(os.path.join(tam, "dieu-phoi", "giao-viec"), exist_ok=True)
    os.makedirs(os.path.join(tam, ".claude", "hooks"), exist_ok=True)
    with open(os.path.join(tam, "AGENTS.md"), "w", encoding="utf-8") as f:
        f.write("# khung tạm\n")
    with open(os.path.join(tam, "dieu-phoi", "so-chung.md"), "w", encoding="utf-8") as f:
        f.write(SO_CHUNG.format(dong=dong_nhat_ky))
    shutil.copy(KIEM, os.path.join(tam, "dieu-phoi", "giao-viec", "kiem_phieu.py"))
    shutil.copy(HOOK, os.path.join(tam, ".claude", "hooks", "chan_bao_xong.py"))


def them_phieu(tam, ma, bai=None, tuoi_gio=0):
    thu = os.path.join(tam, "dieu-phoi", "giao-viec", ma)
    os.makedirs(os.path.join(thu, "ra"), exist_ok=True)
    p = os.path.join(thu, "PHIEU.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write(PHIEU.format(ma=ma))
    luc = time.time() - tuoi_gio * 3600
    os.utime(p, (luc - 60, luc - 60))
    if bai is not None:
        b = os.path.join(thu, "ra", "loi-chao.md")
        with open(b, "w", encoding="utf-8") as f:
            f.write(bai)
        os.utime(b, (luc, luc))


def chay(tam, vao=None):
    vao = vao if vao is not None else {"hook_event_name": "Stop", "stop_hook_active": False, "cwd": tam,
                                       "session_id": "thu"}
    r = subprocess.run([sys.executable, "-B", os.path.join(tam, ".claude", "hooks", "chan_bao_xong.py")],
                       input=json.dumps(vao).encode("utf-8"), capture_output=True, cwd=tam, timeout=60,
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    return r.returncode, r.stderr.decode("utf-8", "replace")


BAI_DAT = "Xin chào cả nhà.\nHôm nay tiệm mở cửa.\nGhé chơi nhé.\n"
BAI_TRUOT = "Một dòng thôi.\n"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ca = []

    def thu(ten, ma_mong, dung, vao=None, chua=None, lan=1, chua_ra=None):
        tam = tempfile.mkdtemp(prefix="thu-chan-bao-xong-")
        try:
            dung(tam)
            for i in range(lan):
                v = vao(tam, i) if vao else None
                if i == lan - 1 and chua_ra is not None:
                    # lần cuối: đọc cả stdout (systemMessage)
                    r = subprocess.run([sys.executable, "-B", os.path.join(tam, ".claude", "hooks", "chan_bao_xong.py")],
                                       input=json.dumps(v).encode("utf-8"), capture_output=True, cwd=tam, timeout=60,
                                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
                    ma, loi = r.returncode, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
                else:
                    ma, loi = chay(tam, v)
            dung_ca = ma == ma_mong and (chua is None or chua in loi) and (chua_ra is None or chua_ra in loi)
            ca.append((ten, dung_ca, ma, loi.strip().splitlines()[:3]))
        finally:
            shutil.rmtree(tam, ignore_errors=True)

    def k(dong=""):
        return lambda tam: dung_khung(tam, dong)

    def kp(dong="", ma="P01", **kw):
        def f(tam):
            dung_khung(tam, dong)
            them_phieu(tam, ma, **kw)
        return f

    def dung_lap(tam, i):
        return {"hook_event_name": "Stop", "stop_hook_active": i > 0, "cwd": tam, "session_id": "lap"}

    D_DAT = "- 2026-12-12 · P01 ca thử · agent tho · ĐẠT (máy 4/4) · → dieu-phoi/giao-viec/P01/BAO-CAO.md"
    D_KDAT = "- 2026-12-12 · P01 ca thử · agent tho · KHÔNG ĐẠT (máy 2/4) · → dieu-phoi/giao-viec/P01/ra"
    thu("không có phiếu ⇒ cho qua", 0, k())
    thu("phiếu mở, chưa có đầu ra ⇒ chặn", 2, kp(), chua="chưa có đầu ra")
    thu("đầu ra trượt máy ⇒ chặn", 2, kp(bai=BAI_TRUOT), chua="chưa ĐẠT")
    thu("đạt mà chưa ghi nhật ký ⇒ chặn", 2, kp(bai=BAI_DAT), chua="chưa ghi nhật ký")
    thu("đạt, đã ghi nhật ký ĐẠT (máy) ⇒ cho qua", 0, kp(dong=D_DAT, bai=BAI_DAT))
    thu("trượt nhưng đã ghi nhật ký KHÔNG ĐẠT ⇒ cho qua", 0, kp(dong=D_KDAT, bai=BAI_TRUOT))
    # vòng 4 — các lỗ bài thử phá tìm ra (món 9)
    thu("X1 · dòng sổ chỉ nhắc mã (lúc giao việc, không kết luận) ⇒ vẫn chặn", 2,
        kp(dong="- 2026-12-12 · giao P01 cho agent tho · → dieu-phoi/giao-viec/P01/PHIEU.md", bai=BAI_TRUOT), chua="chưa ĐẠT")
    thu("X2 · dòng ĐẠT giả (máy chạy lại trượt) ⇒ chặn", 2, kp(dong=D_DAT, bai=BAI_TRUOT), chua="không khớp máy")
    thu("X3 · dòng ĐẠT ghi cho P01 không đóng P010 ⇒ chặn", 2, kp(dong=D_DAT, ma="P010", bai=BAI_TRUOT), chua="P010")
    thu("X4 · phiếu bỏ quên 30 giờ, trượt, chưa ghi ⇒ vẫn chặn", 2, kp(bai=BAI_TRUOT, tuoi_gio=30), chua="chưa ĐẠT")
    thu("X5 · lần dừng lặp (stop_hook_active) lần 2 ⇒ vẫn chặn", 2, kp(bai=BAI_TRUOT), vao=dung_lap, lan=2)
    thu("X6 · lặp quá 3 lần ⇒ cho dừng kèm cảnh báo cho chủ", 0, kp(bai=BAI_TRUOT), vao=dung_lap, lan=4,
        chua_ra="systemMessage")
    thu("đầu vào thiếu stop_hook_active ⇒ vẫn chấm", 2, kp(bai=BAI_TRUOT), vao=lambda tam, i: {"cwd": tam})

    def lien_ket_hong(tam):
        dung_khung(tam)
        them_phieu(tam, "P01", bai=BAI_TRUOT)
        try:
            os.symlink(os.path.join(tam, "khong-co"), os.path.join(tam, "dieu-phoi", "giao-viec", "P01", "ra", "hong.md"))
        except (OSError, NotImplementedError):
            pass
    thu("X7 · liên kết mềm hỏng trong ra/ ⇒ không làm hỏng hook, vẫn chặn", 2, lien_ket_hong)

    # vòng 12 · BH26 G5: máy chấm chạy lâu (web 17,5 giây) vẫn chấm kịp; G7: lời chặn đưa sẵn lệnh ghi nhật ký
    def cham_cham(tam):
        dung_khung(tam)
        them_phieu(tam, "P01", bai=BAI_DAT)
        with open(os.path.join(tam, "dieu-phoi", "giao-viec", "kiem_phieu.py"), "w", encoding="utf-8") as f:
            f.write("import time\ntime.sleep(19)\nprint('ĐẠT 4/4')\n")
    thu("G5 · máy chấm chạy 19 giây ⇒ vẫn chấm xong (báo ĐẠT chưa ghi nhật ký, không 'quá hạn')", 2, cham_cham,
        chua="chưa ghi nhật ký")
    thu("G7 · đạt chưa ghi ⇒ lời chặn đưa sẵn lệnh `ghi_nhat_ky.py` đúng mẫu cho P01", 2, kp(bai=BAI_DAT),
        chua='ghi_nhat_ky.py \"- ')
    thu("G7b · trượt ⇒ lời chặn đưa sẵn lệnh ghi KHÔNG ĐẠT", 2, kp(bai=BAI_TRUOT), chua="KHÔNG ĐẠT (máy:")

    import importlib.util
    spec = importlib.util.spec_from_file_location("cbx", HOOK)
    cbx = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cbx)
    st = json.load(open(os.path.join(GOC_THAT, ".claude", "settings.json"), encoding="utf-8"))
    han_hook = [h.get("timeout", 60) for m in st["hooks"]["Stop"] for h in m["hooks"] if "chan_bao_xong" in " ".join(h.get("args", []))]
    ca.append(("G5b · hạn mỗi lần ≥ 18 giây, quỹ cả lượt + 10 giây ≤ hạn hook trong settings.json",
               cbx.HAN_GIAY >= 18 and bool(han_hook) and cbx.TONG_GIAY + 10 <= min(han_hook) and cbx.HAN_GIAY <= cbx.TONG_GIAY,
               "-", [f"HAN_GIAY={cbx.HAN_GIAY} TONG_GIAY={cbx.TONG_GIAY} hook={han_hook}"]))

    dat = sum(1 for c in ca if c[1])
    for ten, ok, ma, loi in ca:
        print(f"{'ĐẠT ' if ok else 'TRƯỢT'} · {ten} (mã {ma})" + ("" if ok else f" · {loi}"))
    print(f"\n{dat} đạt · {len(ca) - dat} trượt")
    return 0 if dat == len(ca) else 1


if __name__ == "__main__":
    sys.exit(main())

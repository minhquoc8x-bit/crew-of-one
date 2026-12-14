#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""chan_bao_xong.py — hook Stop "không ĐẠT thì không xong" (Duet B, 12/12/2026; vá vòng 4 13/12/2026).

Ý tưởng lấy từ kết quả Duet A (ket-qua/duet-a/1-doi-thu-ban-mien-phi.md, món 1), viết lại từ đầu,
không chép mã của ai.

Khi phiên Điều phối sắp kết thúc lượt, hook này dò mọi phiếu `dieu-phoi/giao-viec/<MÃ>/PHIEU.md`.
Một phiếu chỉ ĐÓNG khi sổ (`dieu-phoi/so-chung.md`, `phong/*/so.md`) có DÒNG KẾT LUẬN cho đúng mã đó:
  dòng nhật ký `- YYYY-MM-DD · … · ĐẠT (máy…) · → …giao-viec/<MÃ>…`  hoặc  `… · KHÔNG ĐẠT (máy…) · → …`
  (mã so bằng ranh giới: `giao-viec/P01` khớp `P01`, `P01/`, không khớp `P010`).
Dòng nhắc mã mà không có kết luận (dòng lúc giao việc, "đang làm"…) KHÔNG đóng phiếu.
Dòng ĐẠT phải KHỚP máy chấm thật: hook chạy lại `kiem_phieu.py` — máy không ĐẠT ⇒ dòng đó là ĐẠT giả, phiếu vẫn mở
(bắt cả dòng ĐẠT do thợ tự ghi bằng Bash, dòng ĐẠT của một phiếu cũ cùng mã).
Dòng KHÔNG ĐẠT là nói thật ⇒ đóng phiếu (chủ biết việc chưa xong).

Với mỗi phiếu chưa đóng (không giới hạn tuổi — phiếu bỏ quên cũng phải có dòng kết luận):
  - chưa có đầu ra trong `ra/`                 ⇒ chặn.
  - `kiem_phieu.py PHIEU.md ra` không ĐẠT      ⇒ chặn: sửa cho đạt, hoặc nói thật với chủ và ghi nhật ký KHÔNG ĐẠT.
  - ĐẠT nhưng chưa ghi nhật ký                  ⇒ chặn: nhắc bước 5 của /giao-viec (ghi_nhat_ky.py).
Phiếu đã có dòng ĐẠT: chỉ chạy lại máy cho các phiếu có động tĩnh trong GIO_KIEM_LAI giờ qua (mới nhất trước).

Lần dừng lặp (`stop_hook_active` = true): vẫn kiểm, vẫn chặn — tối đa LAN_CHAN_TOI_DA lần liên tiếp mỗi phiên
(đếm trong `_tam/chan_bao_xong.json`), quá thì cho dừng nhưng in cảnh báo cho chủ (`systemMessage`) để không lặp vô tận.
Lỗi khi đọc một phiếu (vd liên kết mềm hỏng trong `ra/`) ⇒ báo phiếu đó, không cho qua cả lượt.
Chặn = mã thoát 2 + lý do ra stderr (code.claude.com/docs/en/hooks). Script hỏng hẳn ⇒ cho qua (không khoá chết phiên).
Chỉ thư viện chuẩn. Chạy: Windows `py -B` (xem .claude/settings.json).
"""
import glob
import json
import os
import re
import subprocess
import sys
import time

GIO_KIEM_LAI = 168       # phiếu có dòng ĐẠT + động tĩnh trong 7 ngày qua ⇒ chạy lại máy để đối chiếu
TOI_DA_CHAY = 4          # chạy máy nghiệm thu tối đa ngần này lần mỗi lần dừng (hook có hạn giờ 60 giây)
HAN_GIAY = 12            # hạn giờ cho mỗi lần chạy kiem_phieu.py
LAN_CHAN_TOI_DA = 3      # chặn liên tiếp tối đa ngần này lần trong một phiên rồi cho dừng (kèm cảnh báo)
RE_KET_LUAN = re.compile(r"·\s*(KHÔNG ĐẠT|ĐẠT)\s*\(\s*máy")
RE_DONG_SO = re.compile(r"^\s*-\s*\d{4}-\d{2}-\d{2}\s*·")


def tim_goc(tu):
    d = os.path.abspath(tu)
    while True:
        if os.path.isfile(os.path.join(d, "AGENTS.md")) and os.path.isdir(os.path.join(d, "dieu-phoi")):
            return d
        cha = os.path.dirname(d)
        if cha == d:
            return None
        d = cha


def doc(p):
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def dong_nhat_ky(goc):
    so = [os.path.join(goc, "dieu-phoi", "so-chung.md")] + glob.glob(os.path.join(goc, "phong", "*", "so.md"))
    return [d.replace("\\", "/") for p in so for d in doc(p).splitlines() if RE_DONG_SO.match(d)]


def ket_luan(dong_so, ma):
    """Các kết luận ('ĐẠT' / 'KHÔNG ĐẠT') trong sổ cho đúng mã phiếu."""
    tro = re.compile(r"giao-viec/" + re.escape(ma) + r"(?![\w-])")
    kq = []
    for d in dong_so:
        if not tro.search(d):
            continue
        m = RE_KET_LUAN.search(d)
        if m:
            kq.append(m.group(1))
    return kq


def file_ra(thu_muc_ra):
    kq = []
    for g, _, ten in os.walk(thu_muc_ra):
        kq += [os.path.join(g, t) for t in ten]
    return kq


def luc_sua(p):
    """Giờ sửa, không đi theo liên kết mềm (liên kết hỏng không làm hỏng cả hook)."""
    try:
        return os.lstat(p).st_mtime
    except OSError:
        return 0


def chay_kiem(goc, phieu, ra):
    may = os.path.join(goc, "dieu-phoi", "giao-viec", "kiem_phieu.py")
    try:
        r = subprocess.run([sys.executable, "-B", may, phieu, ra], cwd=goc, capture_output=True,
                           timeout=HAN_GIAY, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        return r.returncode, r.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return 9, "quá hạn giờ"
    except OSError as e:
        return 9, "không chạy được máy chấm (%s)" % e


def dong_cuoi(ra_may):
    dong = [d for d in ra_may.splitlines() if d.strip()][-1:] or ["không rõ"]
    return dong[0][:160]


def danh_gia(goc, bay_gio):
    """Trả danh sách dòng lỗi (rỗng = cho qua)."""
    dong_so = dong_nhat_ky(goc)
    can_chay = []   # (giờ sửa, mã, phiếu, ra, kiểu)
    loi = []
    for p in sorted(glob.glob(os.path.join(goc, "dieu-phoi", "giao-viec", "*", "PHIEU.md"))):
        thu = os.path.dirname(p)
        ma = os.path.basename(thu)
        thu_ra = os.path.join(thu, "ra")
        try:
            ra = file_ra(thu_ra)
            moi = max([luc_sua(x) for x in ra + [p]])
            kl = ket_luan(dong_so, ma)
        except Exception as e:  # noqa: BLE001 — một phiếu lỗi thì báo phiếu đó, không cho qua cả lượt
            loi.append(f"- {ma}: không đọc được brief/đầu ra ({e}) — kiểm lại thư mục `{ma}/ra/`.")
            continue
        if "KHÔNG ĐẠT" in kl:
            continue                                   # nói thật là chưa đạt ⇒ đóng
        if "ĐẠT" in kl:
            if bay_gio - moi <= GIO_KIEM_LAI * 3600:
                can_chay.append((moi, ma, p, thu_ra, "doi-chieu"))
            continue
        if not ra:
            loi.append(f"- {ma}: brief giao việc đã gửi nhưng `ra/` chưa có đầu ra nào để kiểm định.")
            continue
        can_chay.append((moi, ma, p, thu_ra, "mo"))
    can_chay.sort(reverse=True)
    for i, (_, ma, phieu, thu_ra, kieu) in enumerate(can_chay):
        if i >= TOI_DA_CHAY:
            if kieu == "mo":
                loi.append(f"- {ma}: còn mở, chưa kịp kiểm trong lượt này (quá {TOI_DA_CHAY} brief) — ghi nhật ký kết luận cho các brief cũ.")
            continue
        ma_thoat, ra_may = chay_kiem(goc, phieu, thu_ra)
        if kieu == "doi-chieu":
            if ma_thoat != 0:
                loi.append(f"- {ma}: sổ ghi ĐẠT nhưng kiểm định tự động `kiem_phieu.py` chạy lại chưa ĐẠT (mã {ma_thoat}; "
                           f"{dong_cuoi(ra_may)}) — dòng ĐẠT không khớp máy. Sửa đầu ra cho đạt, hoặc ghi nhật ký KHÔNG ĐẠT có số.")
        elif ma_thoat == 0:
            loi.append(f"- {ma}: kiểm định tự động ĐẠT nhưng chưa ghi nhật ký (bước 5 `/giao-viec`: `ghi_nhat_ky.py`).")
        else:
            loi.append(f"- {ma}: kiểm định tự động `kiem_phieu.py` chưa ĐẠT (mã {ma_thoat}; {dong_cuoi(ra_may)}).")
    return loi


def dem_lan(goc, phien, dat=None):
    """Đọc / ghi số lần đã chặn liên tiếp của phiên trong `_tam/chan_bao_xong.json`."""
    p = os.path.join(goc, "_tam", "chan_bao_xong.json")
    try:
        bang = json.loads(doc(p) or "{}")
    except ValueError:
        bang = {}
    if not isinstance(bang, dict):
        bang = {}
    if dat is None:
        try:
            return int(bang.get(phien, 0) or 0)
        except (TypeError, ValueError):
            return 0
    if len(bang) > 50:
        bang = {}
    bang[phien] = dat
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(bang, f)
    except OSError:
        pass
    return dat


def main():
    try:
        du_lieu = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    except ValueError:
        du_lieu = {}
    goc = tim_goc(du_lieu.get("cwd") or os.getcwd()) or tim_goc(os.path.dirname(os.path.abspath(__file__)))
    if not goc:
        sys.exit(0)
    phien = str(du_lieu.get("session_id") or "khong-ro")
    lap = bool(du_lieu.get("stop_hook_active"))
    loi = danh_gia(goc, time.time())
    if not loi:
        dem_lan(goc, phien, 0)
        sys.exit(0)
    lan = (dem_lan(goc, phien) if lap else 0) + 1
    if lan > LAN_CHAN_TOI_DA:
        dem_lan(goc, phien, 0)
        sys.stdout.write(json.dumps({"systemMessage": (
            "⚠️ Guardrail `chan_bao_xong`: AI Agent điều phối đã được nhắc %d lần mà vẫn còn brief giao việc chưa ĐẠT. "
            "Đừng coi lượt này là xong:\n" % LAN_CHAN_TOI_DA) + "\n".join(loi)}, ensure_ascii=False))
        sys.exit(0)
    dem_lan(goc, phien, lan)
    sys.stderr.write(
        "CHƯA XONG — còn brief giao việc đang mở (guardrail `chan_bao_xong`):\n" + "\n".join(loi) + "\n"
        "Sửa đầu ra cho kiểm định tự động ĐẠT rồi ghi nhật ký; nếu không kịp, nói thật với chủ là việc nào chưa đạt "
        "và ghi nhật ký KHÔNG ĐẠT có số. Không báo 'xong' khi việc chưa ĐẠT.\n")
    sys.exit(2)


if __name__ == "__main__":
    for _luong in (sys.stderr, sys.stdout):
        try:
            _luong.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:  # hỏng hẳn thì cho qua, không khoá chết phiên
        sys.stderr.write(f"chan_bao_xong: lỗi nội bộ, cho qua ({e})\n")
        sys.exit(0)

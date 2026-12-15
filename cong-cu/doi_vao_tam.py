#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""doi_vao_tam.py — dời tệp nháp / tệp thừa vào `_tam/_to_delete/<ngày>/` thay cho XOÁ (vòng 11 · BH25 K9, 15/12/2026).

Vì sao: thợ Windows BH25 thấy AI Bản Miễn phí xoá tệp trả lời nháp nó vừa tạo bằng `Remove-Item … -Confirm:$false`.
Lệnh xoá không có trong quyền cho sẵn ⇒ người mua bị hỏi "cho xoá không?" giữa chừng; xoá nhầm thì mất hẳn.
Luật khung: AI KHÔNG xoá tệp. Tệp thừa ⇒ dời bằng máy này (có trong quyền cho sẵn, không hỏi), chủ tự xoá `_tam/_to_delete/`
khi muốn. Hook `chan_loi_khai.py` chặn lệnh xoá và chỉ về máy này.

Máy chỉ dời tệp NHÁP. Từ chối (để nguyên, báo chủ):
  - ngoài gốc khung, chính gốc khung, thư mục cấp một (`phong/`, `dieu-phoi/`…), tệp đã ở trong `_tam/`;
  - `.claude/`, `.git/`, `cong-cu/` (máy của khung), nhật ký quy trình `dieu-phoi/quy-trinh/nhat-ky/`;
  - máy (`.py` `.pyw` `.bat` `.cmd` `.ps1`), hồ sơ, luật, sổ, brief, báo cáo tự khai (`AGENTS.md`, `CLAUDE.md`, `README.md`,
    `HO-SO-DOANH-NGHIEP.md`, `PHIEU.md`, `BAO-CAO.md`, `TIEN-DO.md`, `NOP-BAI.csv`, `so.md`, `so-chung.md`, `SO-SONG.csv`,
    `NAP-PHONG.md`, `KIEM-CHUNG.md`, `LICENSE`);
  - thư mục có chứa một trong các tệp trên.

Chạy ở gốc khung (Windows `py -B`, macOS/Linux `python3 -B`):
    py -B cong-cu/doi_vao_tam.py <tệp hoặc thư mục> [<tệp> …]
Mã thoát: 0 dời hết · 1 có tệp bị từ chối (tệp hợp lệ khác vẫn dời) · 2 gọi sai.
Chỉ thư viện chuẩn. Không gọi mạng. Không xoá gì.
"""
import datetime
import os
import shutil
import sys
import unicodedata

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHO_RAC = ("_tam", "_to_delete")
GOC_CAM = {".claude", ".git", "cong-cu"}
THU_MUC_CAM = ("dieu-phoi/quy-trinh/nhat-ky",)
DUOI_MAY = (".py", ".pyw", ".bat", ".cmd", ".ps1")
TEN_CAM = {"AGENTS.MD", "CLAUDE.MD", "README.MD", "HO-SO-DOANH-NGHIEP.MD", "PHIEU.MD", "BAO-CAO.MD", "TIEN-DO.MD",
           "NOP-BAI.CSV", "SO.MD", "SO-CHUNG.MD", "SO-SONG.CSV", "NAP-PHONG.MD", "KIEM-CHUNG.MD", "LICENSE"}


def bo_dau(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D")


def tep_cam(ten):
    """Lý do tệp này không được dời (tên đã bỏ dấu, so không phân biệt hoa thường), hoặc None."""
    t = bo_dau(ten).upper()
    if t.lower().endswith(DUOI_MAY):
        return "là máy của khung"
    if t in TEN_CAM:
        return "là hồ sơ / luật / sổ / brief / báo cáo — để nguyên"
    return None


def ly_do_tu_choi(p):
    """Đường tuyệt đối đã realpath ⇒ lý do từ chối hoặc None."""
    goc = os.path.realpath(GOC)
    if not os.path.exists(p):
        return "không có tệp này"
    if p == goc or not p.startswith(goc + os.sep):
        return "nằm ngoài gốc khung (hoặc là chính gốc khung)"
    rel = os.path.relpath(p, goc).replace(os.sep, "/")
    phan = rel.split("/")
    if phan[0].lower() == "_tam":
        return "đã ở trong `_tam/` (chỗ nháp) — để nguyên, chủ dọn"
    if phan[0].lower() in GOC_CAM:
        return f"nằm trong `{phan[0]}/` (khung)"
    if any(rel.lower() == t or rel.lower().startswith(t + "/") for t in THU_MUC_CAM):
        return "là nhật ký quy trình (bằng chứng chủ đồng ý) — để nguyên"
    if os.path.isdir(p):
        if len(phan) == 1:
            return "là thư mục cấp một của khung"
        for goc_con, _ds_tm, ds_tep in os.walk(p):
            for ten in ds_tep:
                lt = tep_cam(ten)
                if lt:
                    return f"thư mục có `{os.path.relpath(os.path.join(goc_con, ten), goc)}` ({lt})"
        return None
    return tep_cam(phan[-1])


def dich_cho(rel, ngay):
    dich = os.path.join(GOC, *CHO_RAC, ngay, *rel.split("/"))
    goc_dich, n = dich, 2
    while os.path.exists(dich):
        dich = f"{goc_dich}-{n}"
        n += 1
    return dich


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if not argv or any(a in ("-h", "--help") for a in argv):
        print(__doc__.strip().split("\n\n")[-1])
        return 2
    ngay = datetime.datetime.now().strftime("%Y%m%d")
    tu_choi = 0
    for a in argv:
        p = os.path.realpath(a if os.path.isabs(a) else os.path.join(os.getcwd(), a))
        ly_do = ly_do_tu_choi(p)
        if ly_do:
            tu_choi += 1
            print(f"✗ `{a}`: {ly_do}. Không dời.")
            continue
        rel = os.path.relpath(p, os.path.realpath(GOC)).replace(os.sep, "/")
        dich = dich_cho(rel, ngay)
        os.makedirs(os.path.dirname(dich), exist_ok=True)
        shutil.move(p, dich)
        print(f"✓ dời `{rel}` ⇒ `{os.path.relpath(dich, GOC).replace(os.sep, '/')}` (chủ xoá `_tam/_to_delete/` khi muốn)")
    return 1 if tu_choi else 0


if __name__ == "__main__":
    sys.exit(main())

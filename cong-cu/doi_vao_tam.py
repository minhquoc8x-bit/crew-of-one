#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""doi_vao_tam.py — dời tệp nháp / tệp thừa vào `_tam/_to_delete/<ngày>/` thay cho XOÁ (vòng 11 · BH25 K9, 15/12/2026).

Vì sao: thợ Windows BH25 thấy AI Bản Miễn phí xoá tệp trả lời nháp nó vừa tạo bằng `Remove-Item … -Confirm:$false`.
Lệnh xoá không có trong quyền cho sẵn ⇒ người mua bị hỏi "cho xoá không?" giữa chừng; xoá nhầm thì mất hẳn.
Luật khung: AI KHÔNG xoá tệp. Tệp thừa ⇒ dời bằng máy này (có trong quyền cho sẵn, không hỏi), chủ tự xoá `_tam/_to_delete/`
khi muốn. Hook `chan_loi_khai.py` chặn lệnh xoá và chỉ về máy này.

Máy chỉ dời tệp NHÁP. Từ chối (để nguyên, báo chủ):
  - ngoài gốc khung, chính gốc khung, thư mục cấp một (`phong/`, `dieu-phoi/`…), thư mục một phòng, tệp đã ở trong `_tam/`;
  - `.claude/`, `.git/`, `cong-cu/` (máy của khung), `vi-du-ho-so/`, `docs/`, nhật ký quy trình `dieu-phoi/quy-trinh/nhat-ky/`,
    trang tổng kết `dieu-phoi/quy-trinh/tong-ket/`;
  - máy (`.py` `.pyw` `.bat` `.cmd` `.ps1` `.vbs` `.sh` `.js` `.mjs` `.cjs` `.ts` `.toml`), cấu hình (`package.json`,
    `wrangler.toml`, `settings.json`, `dieu-phoi/quy-trinh/*.json`), hồ sơ (cả bản chép `HO-SO-DOANH-NGHIEP (1).md`), luật
    (`AGENTS.md`, `CLAUDE.md`, `README.md`, tệp `LUAT…`, `phong/*/nganh/`), sổ, brief, báo cáo tự khai (`PHIEU.md`,
    `BAO-CAO.md`, `TIEN-DO.md`, `NOP-BAI.csv`, `so.md`, `so-chung.md`, `SO-SONG.csv`, `NAP-PHONG.md`, `KIEM-CHUNG.md`),
    `NGUON-BEN-THU-BA.md`, `LICENSE`; mọi tệp có trong bảng băm của gói (`cong-cu/nang-cap/BANG-BAM-GOI.tsv`, Bản Trọn bộ);
  - thư mục `dieu-phoi/giao-viec/<MÃ>/ra/` (cả thư mục đầu ra) và tệp trong `ra/` của việc đã đóng ĐẠT trong sổ (bài chủ
    đã nhận) — vòng 13 · DT;
  - thư mục có chứa một trong các thứ trên.
(Vòng 13 · phá thử DT20–DT31: luật nằm ở `cong-cu/vung_an_toan.py`, dùng chung với các máy có cờ ghi tệp.)

Chạy ở gốc khung (Windows `py -B`, macOS/Linux `python3 -B`):
    py -B cong-cu/doi_vao_tam.py <tệp hoặc thư mục> [<tệp> …]
Mã thoát: 0 dời hết · 1 có tệp bị từ chối (tệp hợp lệ khác vẫn dời) · 2 gọi sai.
Chỉ thư viện chuẩn. Không gọi mạng. Không xoá gì.
"""
import datetime
import os
import shutil
import sys

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHO_RAC = ("_tam", "_to_delete")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vung_an_toan as VAT  # noqa: E402  — (vòng 13 · DT) MỘT bộ luật "tệp nào được dời" cho cả khung


def ly_do_tu_choi(p):
    """Đường tuyệt đối đã realpath ⇒ lý do từ chối hoặc None (luật ở `cong-cu/vung_an_toan.py`)."""
    return VAT.ly_do_cam_doi(p)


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

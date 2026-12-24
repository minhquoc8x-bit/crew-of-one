#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_doi_vao_tam.py — phép thử `doi_vao_tam.py` (vòng 11 · BH25 K9): dời tệp nháp vào `_tam/_to_delete/`, từ chối tệp khung.

Dựng một khung giả trong thư mục tạm, chép máy vào, gọi máy như AI gọi (cwd = gốc khung giả).
Chạy: py -B cong-cu/thu_doi_vao_tam.py   (mã 0 = đạt hết)
"""
import os
import shutil
import subprocess
import sys
import tempfile

DAY = os.path.dirname(os.path.abspath(__file__))
KQ = []


def ghi(goc, rel, noi="x"):
    p = os.path.join(goc, *rel.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(noi)


def goi(goc, *tham):
    r = subprocess.run([sys.executable, "-B", os.path.join(goc, "cong-cu", "doi_vao_tam.py"), *tham], cwd=goc,
                       capture_output=True, env=dict(os.environ, PYTHONIOENCODING="utf-8"), timeout=60)
    return r.returncode, r.stdout.decode("utf-8", "replace")


def thu(ten, dung, chi_tiet=""):
    KQ.append(dung)
    print(("ĐẠT  · " if dung else "TRƯỢT · ") + ten + ("" if dung else f" — {chi_tiet}"))


def con(goc, rel):
    return os.path.exists(os.path.join(goc, *rel.split("/")))


def trong_rac(goc, rel):
    rac = os.path.join(goc, "_tam", "_to_delete")
    for g, _d, ds in os.walk(rac):
        for t in ds:
            if os.path.relpath(os.path.join(g, t), rac).replace(os.sep, "/").split("/", 1)[1] == rel:
                return True
    return False


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    tam = tempfile.mkdtemp(prefix="thu-doi-vao-tam-")
    try:
        goc = os.path.join(tam, "khung")
        os.makedirs(os.path.join(goc, "cong-cu"))
        for may in ("doi_vao_tam.py", "vung_an_toan.py"):
            shutil.copy2(os.path.join(DAY, may), os.path.join(goc, "cong-cu", may))
        for rel in ("dieu-phoi/ho-so-cu/TRA-LOI-nhap.md", "dieu-phoi/ho-so-cu/O-1.json", "nhap.md", "phong/noi-dung-social/nhap/a.md",
                    "phong/noi-dung-social/nhap/b.txt", "HO-SO-DOANH-NGHIEP.md", "dieu-phoi/giao-viec/P01/PHIEU.md",
                    "dieu-phoi/giao-viec/P01/ra/bai.md", "dieu-phoi/giao-viec/P01/BAO-CAO.md", "phong/noi-dung-social/so.md",
                    "phong/noi-dung-social/may.py", ".claude/settings.json", "_tam/cu.txt", "dieu-phoi/quy-trinh/nhat-ky/DTH1.md",
                    "phong/noi-dung-social/Báo-Cáo.md"):
            ghi(goc, rel)
        ma, ra = goi(goc, "dieu-phoi/ho-so-cu/TRA-LOI-nhap.md")
        thu("K9 · tệp trả lời nháp ⇒ dời vào _tam/_to_delete/<ngày>/ (mã 0)",
            ma == 0 and not con(goc, "dieu-phoi/ho-so-cu/TRA-LOI-nhap.md") and trong_rac(goc, "dieu-phoi/ho-so-cu/TRA-LOI-nhap.md"),
            f"mã {ma} · {ra}")
        ghi(goc, "dieu-phoi/ho-so-cu/TRA-LOI-nhap.md", "lần 2")
        ma, ra = goi(goc, "dieu-phoi\\ho-so-cu\\TRA-LOI-nhap.md" if os.name == "nt" else "dieu-phoi/ho-so-cu/TRA-LOI-nhap.md")
        thu("dời lần hai cùng tên ⇒ không đè bản trước (thêm -2)", ma == 0 and trong_rac(goc, "dieu-phoi/ho-so-cu/TRA-LOI-nhap.md-2"),
            f"mã {ma} · {ra}")
        ma, ra = goi(goc, "phong/noi-dung-social/nhap")
        thu("thư mục nháp (không chứa tệp khung) ⇒ dời cả thư mục", ma == 0 and not con(goc, "phong/noi-dung-social/nhap")
            and trong_rac(goc, "phong/noi-dung-social/nhap/a.md"), f"mã {ma} · {ra}")
        ma, ra = goi(goc, "nhap.md", "HO-SO-DOANH-NGHIEP.md")
        thu("hai tệp, một bị từ chối ⇒ mã 1, tệp hợp lệ vẫn dời, hồ sơ còn nguyên",
            ma == 1 and not con(goc, "nhap.md") and con(goc, "HO-SO-DOANH-NGHIEP.md"), f"mã {ma} · {ra}")
        for rel, ten in (("dieu-phoi/giao-viec/P01/PHIEU.md", "brief PHIEU.md"), ("dieu-phoi/giao-viec/P01/BAO-CAO.md", "báo cáo tự khai"),
                         ("phong/noi-dung-social/Báo-Cáo.md", "báo cáo tên có dấu"), ("phong/noi-dung-social/so.md", "sổ phòng"),
                         ("phong/noi-dung-social/may.py", "máy .py"), (".claude/settings.json", "cài đặt .claude"), ("_tam/cu.txt", "tệp đã trong _tam"),
                         ("dieu-phoi/quy-trinh/nhat-ky/DTH1.md", "nhật ký quy trình"), ("dieu-phoi/giao-viec/P01", "thư mục có PHIEU.md"),
                         ("phong", "thư mục cấp một"), ("cong-cu/doi_vao_tam.py", "chính máy"), ("../ngoai.md", "ngoài gốc"),
                         (".", "chính gốc"), ("khong-co.md", "tệp không có")):
            if rel == "../ngoai.md":
                ghi(tam, "ngoai.md")
            ma, ra = goi(goc, rel)
            con_nguyen = rel in ("khong-co.md",) or con(goc, rel) or (rel == "../ngoai.md" and os.path.exists(os.path.join(tam, "ngoai.md")))
            thu(f"từ chối {ten} ⇒ mã 1, còn nguyên", ma == 1 and con_nguyen and "Không dời" in ra, f"mã {ma} · {ra}")
        # vòng 13 · DT20–DT33 (phá thử): máy, luật, hồ sơ ví dụ, trang tổng kết, bài chủ đã nhận ⇒ từ chối
        for rel in ("phong/pheu/san-pham/02-chatbot/worker/src/index.js", "dieu-phoi/quy-trinh/dung-thuong-hieu.json",
                    "phong/noi-dung-social/luat-noi-dung.md", "phong/noi-dung-social/nganh/my-pham.md", "phong/youtube/07-LUAT-CHOT-VIET-TRUOC.md",
                    "NGUON-BEN-THU-BA.md", "vi-du-ho-so/ho-so-tiem-banh.md", "dieu-phoi/quy-trinh/tong-ket/DTH1.html",
                    "HO-SO-DOANH-NGHIEP (1).md", "dieu-phoi/giao-viec/P10/ra/bai.md", "dieu-phoi/giao-viec/P11/ra/nhap.md",
                    "phong/pheu/san-pham/02-chatbot/worker/package.json"):
            ghi(goc, rel)
        ghi(goc, "dieu-phoi/so-chung.md", "## NHẬT KÝ ĐIỀU PHỐI\n- 2026-12-14 · bài P10 · thợ · ĐẠT · → dieu-phoi/giao-viec/P10/ra\n"
            "- 2026-12-14 · bài P11 · thợ · KHÔNG ĐẠT · → dieu-phoi/giao-viec/P11/ra\n")
        for rel, ten in (("phong/pheu/san-pham/02-chatbot/worker/src/index.js", "DT20 máy Node"),
                         ("phong/pheu/san-pham/02-chatbot/worker", "DT21 thư mục worker (package.json)"),
                         ("dieu-phoi/quy-trinh/dung-thuong-hieu.json", "DT22 cấu hình quy trình"),
                         ("phong/noi-dung-social/luat-noi-dung.md", "DT23 luật phòng"), ("phong/noi-dung-social/nganh", "DT24 thư mục ngành"),
                         ("phong/youtube/07-LUAT-CHOT-VIET-TRUOC.md", "DT25 luật chốt"), ("NGUON-BEN-THU-BA.md", "DT26 giấy phép bên thứ ba"),
                         ("vi-du-ho-so/ho-so-tiem-banh.md", "DT27 hồ sơ ví dụ"), ("dieu-phoi/giao-viec/P10/ra", "DT28 ra/ việc đã ĐẠT"),
                         ("dieu-phoi/giao-viec/P10/ra/bai.md", "DT28b bài chủ đã nhận"), ("dieu-phoi/quy-trinh/tong-ket", "DT29 trang tổng kết"),
                         ("HO-SO-DOANH-NGHIEP (1).md", "DT30 bản chép hồ sơ"), ("cong-cu/../HO-SO-DOANH-NGHIEP.md", "DT31 hồ sơ qua đường vòng")):
            ma, ra = goi(goc, rel)
            thu(f"vòng 13 · từ chối {ten} ⇒ mã 1, còn nguyên", ma == 1 and con(goc, rel) and "Không dời" in ra, f"mã {ma} · {ra}")
        ma, ra = goi(goc, "dieu-phoi/giao-viec/P11/ra/nhap.md")
        thu("vòng 13 · DT33 đối chứng: nháp trong ra/ của việc CHƯA đạt ⇒ dời được",
            ma == 0 and not con(goc, "dieu-phoi/giao-viec/P11/ra/nhap.md"), f"mã {ma} · {ra}")
        ma, _ra = goi(goc)
        thu("gọi không tham số ⇒ mã 2", ma == 2, f"mã {ma}")
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    print(f"\n{sum(KQ)} đạt · {len(KQ) - sum(KQ)} trượt")
    return 0 if all(KQ) else 1


if __name__ == "__main__":
    sys.exit(main())

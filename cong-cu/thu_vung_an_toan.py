#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thu_vung_an_toan.py — phép thử luật "máy có quyền cho sẵn chỉ ghi vào vùng an toàn" (vòng 13 · KW1–KW5).

Chép CẢ khung vào thư mục tạm, gọi từng máy có cờ ghi như thợ AI gọi (cwd = gốc bản chép), rồi so băm tệp được bảo vệ:
  - ca TỪ CHỐI: máy phải thoát mã ≠ 0, in "Không ghi gì", tệp đích còn nguyên từng byte;
  - ca ĐƯỢC: đường mặc định / `_tam/` / `dieu-phoi/giao-viec/<MÃ>/ra/` vẫn ghi được (không chặn oan).
Thêm phần đơn vị cho `vung_an_toan.ly_do_cam_ghi` (tên Windows hiểu khác, `..`, liên kết).
Chạy: py -B cong-cu/thu_vung_an_toan.py   (mã 0 = đạt hết). Chỉ thư viện chuẩn, không mạng.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

DAY = os.path.dirname(os.path.abspath(__file__))
GOC_THAT = os.path.dirname(DAY)
KQ = []


def thu(ten, dung, chi_tiet=""):
    KQ.append(dung)
    print(("ĐẠT  · " if dung else "TRƯỢT · ") + ten + ("" if dung else f" — {chi_tiet}"))


def bam(p):
    try:
        with open(p, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return None


def goi(goc, *tham):
    r = subprocess.run([sys.executable, "-B", *tham], cwd=goc, capture_output=True, timeout=120,
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    return r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace")


QC = "phong/pheu/quang-cao/tran_quang_cao.py"
TST = "phong/noi-dung-social/xay-kenh/tom_so_tuan.py"
SO_QC = ["--san-pham", "Bánh thử", "--gia-ban", "150000", "--gia-von", "60000", "--phi", "5", "--ship", "0", "--bao-bi", "2000",
         "--ti-le-chot", "5", "--lai-toi-thieu", "20000"]
CSV = ("kenh,ma_bai,ngay_dang,dang,quang_cao,luot_xem,tuong_tac,tin_nhan\n"
       "tiktok,tt-01,08/12/2026,hỏi-đáp,không,1.520,140,4\ntiktok,tt-02,09/12/2026,quy trình,không,610,52,2\n"
       "facebook,fb-01,10/12/2026,ảnh,không,180,9,1\n")


def phan_don_vi(goc):
    sys.path.insert(0, os.path.join(goc, "cong-cu"))
    import vung_an_toan as V
    V.GOC = goc
    ca = [
        ("_tam/a.json", None), ("dieu-phoi/giao-viec/P01/ra/a.md", None), ("dieu-phoi/giao-viec/P01/ra/PHIEU.md", "từ chối"),
        ("_tam/HO-SO-DOANH-NGHIEP (1).md", "từ chối"), ("_tam/_to_delete/a.md", "từ chối"), ("AGENTS.md", "từ chối"),
        ("phong/web/so.md", "từ chối"), ("_tam/../AGENTS.md", "từ chối"), ("_tam/PHIEU.md.", "từ chối"), ("_tam/PHIEU.md ", "từ chối"),
        ("_tam/PHIEU.md::$DATA", "từ chối"), ("_tam/Phiếu.md", "từ chối"), ("dieu-phoi/giao-viec/P01/PHIEU.md", "từ chối"),
        ("dieu-phoi/giao-viec/P01/ra/../BAO-CAO.md", "từ chối"), ("_tam/x​.md", "từ chối"),
    ]
    for rel, mong in ca:
        ld = V.ly_do_cam_ghi(os.path.join(goc, *rel.split("/")))
        thu(f"đơn vị · ghi `{rel!r}` ⇒ {'được' if mong is None else 'từ chối'}", (ld is None) == (mong is None), str(ld))
    lk = os.path.join(goc, "_tam", "lien-ket")
    try:
        os.symlink(os.path.join(goc, "AGENTS.md"), lk)
        thu("đơn vị · liên kết trong _tam trỏ AGENTS.md ⇒ từ chối (so sau realpath)", V.ly_do_cam_ghi(lk) is not None)
    except (OSError, NotImplementedError):
        print("bỏ qua · liên kết (máy không cho tạo symlink)")
    thu("đơn vị · chỗ riêng máy khai (so-lieu-qc.json) ⇒ được",
        V.ly_do_cam_ghi(os.path.join(goc, "phong/pheu/quang-cao/so-lieu-qc.json"), them=("phong/pheu/quang-cao/so-lieu-qc.json",)) is None)
    nha = os.path.realpath(os.path.expanduser("~"))
    if not nha.startswith(os.path.realpath(tempfile.gettempdir())):
        thu("đơn vị · ngoài gốc, ngoài thư mục tạm (thư mục nhà) ⇒ từ chối", V.ly_do_cam_ghi(os.path.join(nha, "x.json")) is not None)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    tam = tempfile.mkdtemp(prefix="thu-vung-an-toan-")
    try:
        goc = os.path.join(tam, "khung")
        shutil.copytree(GOC_THAT, goc, ignore=shutil.ignore_patterns("node_modules", ".git", "_tam", "__pycache__"))
        os.makedirs(os.path.join(goc, "_tam"), exist_ok=True)
        # một việc mẫu có phiếu + ra/
        for rel, noi in (("dieu-phoi/giao-viec/P01/PHIEU.md", "# PHIẾU\n\n## 1. Đọc trước\nx\n\n## 2. Kiểm\ny\n"),
                         ("dieu-phoi/giao-viec/P01/ra/.giu", "")):
            p = os.path.join(goc, *rel.split("/"))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                f.write(noi)
        csv = os.path.join(goc, "_tam", "2026-W50", "so-tuan.csv")
        os.makedirs(os.path.dirname(csv))
        with open(csv, "w", encoding="utf-8") as f:
            f.write(CSV)
        bao_ve = ["dieu-phoi/giao-viec/P01/PHIEU.md", "HO-SO-DOANH-NGHIEP.md", "AGENTS.md", "dieu-phoi/so-chung.md"]
        truoc = {r: bam(os.path.join(goc, *r.split("/"))) for r in bao_ve}

        def nguyen(rel):
            return bam(os.path.join(goc, *rel.split("/"))) == truoc[rel]

        # đối chứng KW6 trước (để `tinh` có số liệu chủ ⇒ ca `tinh --ra .` chạm đúng chỗ kiểm ghi)
        co_qc = os.path.isfile(os.path.join(goc, QC))
        co_tst = os.path.isfile(os.path.join(goc, TST))
        ma, ra = goi(goc, QC, "ghi", *SO_QC) if co_qc else (0, "")
        thu("đối chứng KW6 · quảng cáo ghi (mặc định so-lieu-qc.json) ⇒ ghi được",
            not co_qc or (ma == 0 and os.path.isfile(os.path.join(goc, "phong/pheu/quang-cao/so-lieu-qc.json"))), f"mã {ma} · {ra[-200:]}")
        # ---- ca TỪ CHỐI (KW1–KW5 và họ hàng) ----
        tu_choi = [
            ("KW1 · quảng cáo ghi --vao PHIEU.md", [QC, "ghi", *SO_QC, "--vao", "dieu-phoi/giao-viec/P01/PHIEU.md"], "dieu-phoi/giao-viec/P01/PHIEU.md"),
            ("KW3 · quảng cáo ghi --vao hồ sơ", [QC, "ghi", *SO_QC, "--vao", "HO-SO-DOANH-NGHIEP.md"], "HO-SO-DOANH-NGHIEP.md"),
            ("KW3b · quảng cáo ghi --vao hồ sơ qua đường vòng", [QC, "ghi", *SO_QC, "--vao", "_tam/../HO-SO-DOANH-NGHIEP.md"],
             "HO-SO-DOANH-NGHIEP.md"),
            ("KW · quảng cáo tinh --ra gốc khung", [QC, "tinh", "--ra", "."], "AGENTS.md"),
            ("KW2 · số tuần --ghi-vao PHIEU.md", [TST, csv, "--ghi-vao", "dieu-phoi/giao-viec/P01/PHIEU.md"], "dieu-phoi/giao-viec/P01/PHIEU.md"),
            ("KW4 · số tuần --ghi-vao hồ sơ", [TST, csv, "--ghi-vao", "HO-SO-DOANH-NGHIEP.md"], "HO-SO-DOANH-NGHIEP.md"),
            ("KW5 · số tuần --ghi-vao AGENTS.md", [TST, csv, "--ghi-vao", "AGENTS.md"], "AGENTS.md"),
            ("KW · đồng bộ ngành --ghi --ho-so PHIEU.md", ["phong/noi-dung-social/cong-cu/dong_bo_nganh.py", "my-pham",
                                                          "--ho-so", "dieu-phoi/giao-viec/P01/PHIEU.md", "--ghi"],
             "dieu-phoi/giao-viec/P01/PHIEU.md"),
            ("KW · đồng bộ ngành --nhat-ky AGENTS.md", ["phong/noi-dung-social/cong-cu/dong_bo_nganh.py", "my-pham", "--ghi",
                                                       "--nhat-ky", "AGENTS.md"], "AGENTS.md"),
            ("KW · nhật ký --so đường vòng tới AGENTS", ["dieu-phoi/giao-viec/ghi_nhat_ky.py",
                                                       "- 2026-12-15 · x · y · ĐẠT · → a", "--so", "phong/../AGENTS.md"], "AGENTS.md"),
            ("KW · đối chiếu bang <ra> = gốc", ["cong-cu/doi_chieu.py", "bang", "."], "AGENTS.md"),
            ("KW · khung chat gan <ra> = gốc", ["phong/pheu/san-pham/02-chatbot/kiem_khung_chat.py", "gan", "."], "AGENTS.md"),
            ("KW · tri thức bot --ra AGENTS.md", ["phong/pheu/san-pham/02-chatbot/build_tri_thuc.py", "--ra", "AGENTS.md"], "AGENTS.md"),
            ("KW · cài phụ thuộc --goc ngoài thư mục tạm", ["cong-cu/phu-thuoc/cai_phu_thuoc.py", "cai", "--goc", os.path.expanduser("~"),
                                                          "--thu"], "AGENTS.md"),
        ]
        for ten, lenh, dich in tu_choi:
            if not os.path.isfile(os.path.join(goc, lenh[0])):
                print(f"bỏ qua · {ten} (gói này không có {lenh[0]})")
                continue
            ma, ra = goi(goc, *lenh)
            thu(f"{ten} ⇒ từ chối, tệp còn nguyên", ma != 0 and nguyen(dich) and ("Không ghi gì" in ra or "HỎNG" in ra),
                f"mã {ma} · {ra.strip()[-200:]}")
        # ---- ca ĐƯỢC (không chặn oan) ----
        if co_qc:
            ma, ra = goi(goc, QC, "ghi", *SO_QC, "--vao", "_tam/qc.json")
            thu("đối chứng · quảng cáo ghi --vao _tam/qc.json ⇒ ghi được", ma == 0 and os.path.isfile(os.path.join(goc, "_tam/qc.json")), ra[-200:])
            ma, ra = goi(goc, QC, "tinh", "--ra", "dieu-phoi/giao-viec/P01/ra")
            thu("đối chứng · quảng cáo tinh --ra <việc>/ra ⇒ ghi được",
                ma == 0 and os.path.isfile(os.path.join(goc, "dieu-phoi/giao-viec/P01/ra/tran-quang-cao.md")), ra[-200:])
        if co_tst:
            ma, ra = goi(goc, TST, csv, "--ghi-vao", "phong/noi-dung-social/xay-kenh/2026-W50/KE-HOACH.md")
            thu("đối chứng · số tuần --ghi-vao xay-kenh/<tuần>/KE-HOACH.md ⇒ ghi được",
                ma == 0 and os.path.isfile(os.path.join(goc, "phong/noi-dung-social/xay-kenh/2026-W50/KE-HOACH.md")), ra[-200:])
            ma, ra = goi(goc, TST, csv, "--ghi-vao", "dieu-phoi/giao-viec/P01/ra/KE-HOACH.md")
            thu("đối chứng · số tuần --ghi-vao <việc>/ra/KE-HOACH.md ⇒ ghi được", ma == 0, ra[-200:])
        for r in bao_ve:
            thu(f"sau mọi ca · `{r}` còn nguyên từng byte", nguyen(r))
        phan_don_vi(goc)
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    print(f"\n{sum(KQ)} đạt · {len(KQ) - sum(KQ)} trượt")
    return 0 if all(KQ) else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thu_nap_du_lieu.py — ca thử cho bước NẠP DỮ LIỆU + ĐỒNG BỘ MÁY CHẤM (vòng 2).

Dựng một khung tạm (chép cong-cu/, dieu-phoi/giao-viec/, phong/noi-dung-social/, vi-du-ho-so/, hồ sơ khuôn trống),
chạy `nap_du_lieu.py dien` và `dong_bo_nganh.py` với shop HƯ CẤU, so mã thoát + nội dung hồ sơ.
Khung thật không bị đụng. Chạy: py -B cong-cu/thu_nap_du_lieu.py   (macOS/Linux: python3 -B …)
Mã thoát: 0 = mọi ca đúng · 1 = có ca sai.
Vòng 4: thêm ca từ bài thử phá (sai ngành, ngành ghép, luật có mà chữ cấm 'không', xưng hô một tiếng,
hồ sơ mẫu còn dòng la_ho_so_mau, hồ sơ chép mẫu còn ô của shop mẫu).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(HERE)
CHEP = ["cong-cu/nap_du_lieu.py", "cong-cu/vung_an_toan.py", "dieu-phoi/giao-viec", "phong/noi-dung-social", "vi-du-ho-so", "HO-SO-DOANH-NGHIEP.md"]

LOI = ("Tiệm tên Hũ Thảo Mộc Mây, chị Mây làm chủ, bán viên uống nghệ ở Đà Lạt, giao toàn quốc. Xưng tiệm, gọi bạn. "
       "Không dùng chúng tôi, quý khách. Khách nhắn Zalo. Chưa có khách trả tiền. Chưa có chuyện nghề.")
O_DU = {"thuong_hieu": "Hũ Thảo Mộc Mây", "chu": "chị Mây", "nganh": "thực phẩm bảo vệ sức khỏe từ nghệ",
        "khu_vuc": "Đà Lạt, giao toàn quốc", "ten_mien": "chưa có", "san_pham_dich_vu": "viên uống nghệ",
        "khach_hang": "dân văn phòng", "khong_lam": "không bán thuốc", "tu_xung": "tiệm", "goi_khach": "bạn",
        "xung_ho_cam": "chúng tôi · quý khách", "chu_cam_rieng": "không", "cho_de_gia": "không đăng giá trên bài",
        "kenh_chot_don": "nhắn Zalo", "kenh_dang": "Facebook Page", "da_co_khach_tra_tien": "chưa",
        "luat_quang_cao_rieng": "có: thực phẩm bảo vệ sức khoẻ (nguồn: Nghị định 342/2025 Điều 5, tra 12/12/2026)",
        "bang_chung_dung_duoc": "giấy công bố sản phẩm", "chua_co_chuyen": "chưa có", "nhip_dang": "2 bài một tuần"}


LOI_ME_BE = LOI.replace("viên uống nghệ", "bột ăn dặm cho bé")
LOI_BANH = LOI.replace("viên uống nghệ", "bánh bông lan")
LOI_SPA = ("Tiệm tên Hũ Thảo Mộc Mây, chị Mây làm chủ, bán kem nghệ, serum tự nấu và làm da mặt ở Đà Lạt. "
           "Xưng tiệm, gọi bạn. Đừng xưng em với khách. Khách nhắn Zalo. Chưa có chuyện nghề.")
O_SPA = dict({k: v for k, v in O_DU.items() if k not in ("luat_quang_cao_rieng",)}, nganh="mỹ phẩm tự làm và spa da mặt",
             san_pham_dich_vu="kem nghệ · serum tự nấu · làm da mặt",
             luat_quang_cao_rieng="có: mỹ phẩm và dịch vụ spa")
MAU = "vi-du-ho-so/ho-so-tiem-banh.md"
O_COSAU = {"thuong_hieu": "Bánh Cô Sáu", "chu": "cô Sáu", "khu_vuc": "Cần Thơ", "nganh_ma": "banh"}
LOI_COSAU = "Tiệm tên Bánh Cô Sáu ở Cần Thơ, bán bánh bông lan với bánh mì ngọt."


def dung(tam):
    for x in CHEP:
        a, b = os.path.join(GOC, x), os.path.join(tam, x)
        os.makedirs(os.path.dirname(b), exist_ok=True)
        (shutil.copytree if os.path.isdir(a) else shutil.copy2)(a, b)
    with open(os.path.join(tam, "tra-loi.md"), "w", encoding="utf-8") as f:
        f.write(LOI)


def chay(tam, *args):
    r = subprocess.run([sys.executable, "-B"] + list(args), cwd=tam, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def dien(tam, o, loi=None):
    if loi is not None:
        with open(os.path.join(tam, "tra-loi.md"), "w", encoding="utf-8") as f:
            f.write(loi)
    with open(os.path.join(tam, "o.json"), "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False)
    return chay(tam, "cong-cu/nap_du_lieu.py", "dien", "o.json", "--tra-loi", "tra-loi.md")


def ho_so(tam):
    with open(os.path.join(tam, "HO-SO-DOANH-NGHIEP.md"), encoding="utf-8") as f:
        return f.read()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ca = []

    def thu(ten, ham):
        tam = tempfile.mkdtemp(prefix="thu-nap-")
        try:
            dung(tam)
            ok, gc = ham(tam)
        except Exception as e:  # noqa: BLE001
            ok, gc = False, "lỗi máy thử: %s" % e
        finally:
            shutil.rmtree(tam, ignore_errors=True)
        ca.append((ok, ten, gc))

    def ca_tpcn(tam):
        ma, out = dien(tam, dict(O_DU, nganh_ma="tpcn"))
        s = ho_so(tam)
        ok = (ma == 0 and "- cau_bat_buoc: Thực phẩm này không phải là thuốc" in s and "- chu_cam_nganh: chữa bệnh ·" in s
              and "· tốt nhất" in s and "- khuyen_cao: Thực phẩm này không phải là thuốc" in s
              and os.path.isfile(os.path.join(tam, "DONG-BO-MAY-CHAM.md")))
        return ok, "mã %d · hồ sơ có câu khuyến cáo + chữ trần 'chữa bệnh' + 'tốt nhất' vào ô ngành + ô khuyen_cao + nhật ký" % ma

    def ca_me_be(tam):
        ma, _ = dien(tam, dict(O_DU, nganh_ma="me-be", nganh="đồ mẹ và bé", san_pham_dich_vu="bột ăn dặm"), LOI_ME_BE)
        s = ho_so(tam)
        ok = (ma == 0 and re.search(r"^- chu_cam_nganh:.*· tốt nhất( ·|$)", s, re.M) is not None
              and "- khuyen_cao: Sản phẩm này là thức ăn bổ sung" in s and "Sữa mẹ là thức ăn tốt nhất" in s)
        return ok, "mã %d · mẹ & bé: giữ chữ trần 'tốt nhất' + ô khuyen_cao có hai câu" % ma

    def ca_khong_luat(tam):
        ma, _ = dien(tam, dict(O_DU, nganh_ma="banh", nganh="tiệm bánh", san_pham_dich_vu="bánh bông lan",
                               luat_quang_cao_rieng="không"), LOI_BANH)
        s = ho_so(tam)
        return ma == 0 and "- cau_bat_buoc: không" in s, "mã %d · ngành không câu bắt buộc ⇒ cau_bat_buoc: không" % ma

    def tu_choi(o, can):
        def f(tam):
            truoc = ho_so(tam)
            ma, out = dien(tam, o)
            return ma == 1 and ho_so(tam) == truoc and can in out, "mã %d · không ghi gì · máy nói '%s'" % (ma, can)
        return f

    def ca_xung_dot(tam):   # chữ cấm riêng của shop nằm trong câu bắt buộc ⇒ báo, không tự bỏ
        ma, out = dien(tam, dict(O_DU, nganh_ma="me-be", nganh="đồ mẹ và bé", san_pham_dich_vu="bột ăn dặm",
                                 chu_cam_rieng="sữa mẹ"), LOI_ME_BE)
        return ma == 1 and "XUNG ĐỘT" in out, "mã %d · báo XUNG ĐỘT, không im lặng" % ma

    def ca_ho_so_cu(tam):   # hồ sơ cũ thiếu ô cau_bat_buoc: máy cảnh báo, --ghi thêm ô
        dien(tam, dict(O_DU, nganh_ma="tpcn"))
        p = os.path.join(tam, "HO-SO-DOANH-NGHIEP.md")
        s = "\n".join(x for x in ho_so(tam).split("\n") if not x.startswith("- cau_bat_buoc:"))
        open(p, "w", encoding="utf-8").write(s)
        ma1, out1 = chay(tam, "phong/noi-dung-social/cong-cu/dong_bo_nganh.py", "tpcn")
        ma2, _ = chay(tam, "phong/noi-dung-social/cong-cu/dong_bo_nganh.py", "tpcn", "--ghi")
        ok = ma1 == 0 and "chưa có ô cau_bat_buoc" in out1 and ma2 == 0 and "- cau_bat_buoc: Thực phẩm" in ho_so(tam)
        return ok, "cảnh báo khi thiếu ô (mã %d) · --ghi thêm ô (mã %d)" % (ma1, ma2)

    thu("TPCN: nạp + đồng bộ + tự kiểm", ca_tpcn)
    thu("Mẹ & bé: nạp + đồng bộ", ca_me_be)
    thu("Ngành không có câu bắt buộc", ca_khong_luat)
    thu("Từ chối ô lạ", tu_choi(dict(O_DU, o_la="x"), "ô lạ"))
    thu("Từ chối số điện thoại", tu_choi(dict(O_DU, kenh_chot_don="gọi 0912345678"), "số điện thoại"))
    thu("Từ chối thương hiệu không có trong lời chủ", tu_choi(dict(O_DU, thuong_hieu="Thảo Mộc Xanh"), "NGUYÊN VĂN"))
    thu("Từ chối mã ngành sai", tu_choi(dict(O_DU, nganh_ma="khong-co"), "nganh_ma"))
    thu("Xung đột chữ cấm riêng với câu bắt buộc", ca_xung_dot)
    thu("Hồ sơ cũ thiếu ô cau_bat_buoc", ca_ho_so_cu)

    # ---- vòng 4 (bài thử phá) ----
    def tu_choi_loi(o, loi, can):
        def f(tam):
            truoc = ho_so(tam)
            ma, out = dien(tam, o, loi)
            return ma == 1 and ho_so(tam) == truoc and can in out, "mã %d · không ghi gì · máy nói '%s'" % (ma, can)
        return f

    def ca_ghep(tam):
        ma, out = dien(tam, dict(O_SPA, nganh_ma="spa-nail-toc + my-pham", xung_ho_cam="em gửi · em ơi"), LOI_SPA)
        m = re.search(r"^- chu_cam_rieng: (.*)$", ho_so(tam), re.M)
        ok = ma == 0 and m is not None and "bay nám" in m.group(1) and "chu_cam_nganh: căng chỉ" in ho_so(tam)
        return ok, "mã %d · đồng bộ theo spa, chữ cấm mỹ phẩm vào chu_cam_rieng" % ma

    def ca_khong_ban(tam):
        o = dict(O_SPA, nganh_ma="spa-nail-toc", nganh="spa da mặt", san_pham_dich_vu="làm da mặt · gội đầu dưỡng sinh",
                 khong_lam="không bán mỹ phẩm")
        ma, out = dien(tam, o, "Tiệm tên Hũ Thảo Mộc Mây, làm da mặt, gội đầu dưỡng sinh. Không bán mỹ phẩm. Chưa có chuyện nghề.")
        return ma == 0, "mã %d · chữ 'mỹ phẩm' nằm trong ô khong_lam ⇒ không tính" % ma

    def chep_mau(tam, xoa):
        s = open(os.path.join(tam, MAU), encoding="utf-8").read()
        if xoa:
            s = re.sub(r"^- la_ho_so_mau:.*\n", "", s, count=1, flags=re.M)
        open(os.path.join(tam, "HO-SO-DOANH-NGHIEP.md"), "w", encoding="utf-8").write(s)

    def ca_mau(xoa, can):
        def f(tam):
            chep_mau(tam, xoa)
            truoc = ho_so(tam)
            ma, out = dien(tam, O_COSAU, LOI_COSAU)
            return ma == 1 and ho_so(tam) == truoc and can in out, "mã %d · không ghi gì · máy nói '%s'" % (ma, can)
        return f

    def ca_mau_sua_du(tam):
        chep_mau(tam, False)
        o = dict(O_COSAU, la_ho_so_mau="xoá", chua_co_chuyen="chưa có", nganh="tiệm bánh bông lan và bánh mì ngọt",
                 san_pham_dich_vu="bánh bông lan · bánh mì ngọt", khach_hang="người đi chợ buổi sáng",
                 khong_lam="không nhận bánh kem", nhan_dien="chưa có", chu_cam_rieng="không",
                 vi_du_giong="chưa có", kenh_chot_don="nhắn Zalo của tiệm", loi_tu_choi_hay_gap="chưa có",
                 bang_chung_dung_duoc="chưa có")
        ma, out = dien(tam, o, LOI_COSAU)
        ok = ma == 0 and "la_ho_so_mau" not in ho_so(tam) and "chuyen_1:" not in ho_so(tam)
        return ok, "mã %d · thay đủ ô của shop + 'la_ho_so_mau': 'xoá' ⇒ ghi, dòng mẫu và chuyện bịa biến mất" % ma

    thu("V4 sai ngành: lời chủ nói TPCN mà mã my-pham", tu_choi(dict(O_DU, nganh_ma="my-pham"), "ngành `tpcn`"))
    thu("V4 ngành ghép chỉ ghi một mã", tu_choi_loi(dict(O_SPA, nganh_ma="spa-nail-toc", xung_ho_cam="em gửi"), LOI_SPA, "ngành `my-pham`"))
    thu("V4 ngành ghép 'spa + mỹ phẩm'", ca_ghep)
    thu("V4 ngành ghép hai ngành có câu bắt buộc", tu_choi(dict(O_DU, nganh_ma="tpcn + me-be"), "cả hai ngành có câu bắt buộc"))
    thu("V4 chủ nói không bán ⇒ ô khong_lam", ca_khong_ban)
    thu("V4 luật có, không mã ngành, chữ cấm 'không'",
        tu_choi(dict(O_DU, khong_lam="không bán thuốc · không bán thực phẩm chức năng nhập lậu", chu_cam_nganh="không",
                     cau_bat_buoc="không", nganh="đồ khô", san_pham_dich_vu="nấm khô"), "luat_quang_cao_rieng 'có' mà không có nganh_ma"))
    thu("V4 xưng hô cấm một tiếng 'em'", tu_choi(dict(O_DU, nganh_ma="tpcn", xung_ho_cam="em"), "mục một tiếng"))
    thu("V4 hồ sơ mẫu còn la_ho_so_mau", ca_mau(False, "HỒ SƠ MẪU"))
    thu("V4 chép mẫu, xoá la_ho_so_mau, chỉ sửa tên", ca_mau(True, "giống hệt hồ sơ mẫu"))
    thu("V4 chép mẫu, sửa đủ ô + xoá dòng mẫu", ca_mau_sua_du)
    # vòng 12 G4: ngành luật chặt chưa có tệp ngành (bảng mục 6 luat-noi-dung.md)
    o_banh = dict(O_DU, nganh_ma="banh", nganh="tiệm bánh", san_pham_dich_vu="bánh bông lan", luat_quang_cao_rieng="không")
    thu("V12 G4 lời chủ có `nha khoa` · `niềng răng` (chưa có tệp ngành) ⇒ SAI NGÀNH",
        tu_choi_loi(o_banh, LOI_BANH + " Tiệm còn góp vốn phòng nha khoa của chị gái, nhận niềng răng.", "Khám chữa bệnh"))
    thu("V12 G4 lời chủ có `thuốc lá` ⇒ SAI NGÀNH",
        tu_choi_loi(o_banh, LOI_BANH + " Quầy có bán thuốc lá cho khách quen.", "SAI NGÀNH? lời chủ có chữ của ngành luật chặt «Thuốc"))

    def khong_bao(loi):
        def f(tam):
            ma, out = dien(tam, o_banh, loi)
            return "SAI NGÀNH" not in out, "mã %d · máy không báo SAI NGÀNH" % ma
        return f
    thu("V12 G4 `chữa bệnh` (chữ cấm của ngành bánh) · `bia` một tiếng ⇒ không báo",
        khong_bao(LOI_BANH + " Khách hay hỏi bánh có chữa bệnh tiểu đường không, ăn kèm bia được không."))
    o = dict(o_banh, khong_lam="không nhận niềng răng")
    thu("V12 G4 chữ nằm trong ô khong_lam ⇒ không báo",
        lambda tam: (lambda r: ("SAI NGÀNH" not in r[1], "mã %d" % r[0]))(dien(tam, o, LOI_BANH + " Khách hay hỏi niềng răng.")))
    for ok, ten, gc in ca:
        print("  %s %s — %s" % ("✅" if ok else "❌", ten, gc))
    dat = sum(ok for ok, _, _ in ca)
    print("\n%d/%d ca đúng" % (dat, len(ca)))
    return 0 if dat == len(ca) else 1


if __name__ == "__main__":
    sys.exit(main())

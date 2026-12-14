#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thu_cong_gac_fb.py — ÉP CHẠY từng nhánh của cổng gác `soi_bai_fb.py`, HAI CHIỀU (bản 1.3b):
một bài cố tình bẩn — cổng phải CHẶN; một bài sạch — cổng phải IM. Không cần mạng.
Chạy trước khi nộp mọi thay đổi đụng `soi_bai_fb.py` / `ho_so.py`. Thêm phép kiểm mới ⇒ thêm cả hai chiều.
Hồ sơ dùng trong phép thử dựng tại chỗ (tiệm bánh + một xưởng dịch vụ) — không phụ thuộc hồ sơ thật của phòng.
Mã thoát: 0 = đạt hết · 1 = có phép thử trượt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soi_bai_fb as G  # noqa: E402
import ho_so  # noqa: E402

for st in (sys.stdout,):
    try:
        st.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

CHUNG = ho_so.chu_cam_chung()
BANH = {"chua_dien": [], "thuong_hieu": "Tiệm Bánh Nhà Sóc", "goi_khach": "bạn", "xung_ho_cam": ["chúng tôi", "quý khách"],
        "chu_cam_rieng": ["giao trong 1 giờ"], "cho_de_gia": "không đăng giá trên bài", "khuon_cho_phep": set(), "chu_cam": CHUNG}
XUONG = {"chua_dien": [], "thuong_hieu": "Xưởng Gõ Thử", "goi_khach": "bạn", "xung_ho_cam": ["mình", "chúng tôi"],
         "chu_cam_rieng": ["tặng tên miền", "khách của xưởng"], "cho_de_gia": "", "khuon_cho_phep": set(),
         "chu_cam": CHUNG}

KHUNG = """### Bài 1 · C · Chuyện nghề

**Khung viết:**
1. Câu đầu **rất ngắn**.
> ⛔ Cấm rẻ hơn tốt hơn đối thủ (chữ cấm trong khung máy sinh — không phải văn, phải bỏ qua).

<!-- ANH-UNG-VIEN -->
| # | Tên ảnh | Xem / tải | Giấy phép | Tác giả |
|---|---|---|---|---|
{anh}
**Văn:** {trang_thai}
{van}
"""
ANH_SACH = "| 1 | Signing Paperwork | [mở](https://vi-du/1) | **BY 2.0** | danielmoyle |"


def dung(van, trang_thai="[x] Điều phối duyệt", anh=ANH_SACH):
    return KHUNG.format(van=van, trang_thai=trang_thai, anh=anh)


SACH_BANH = ("Ngày đó lò nóng tới khuya.\n\n14/02 năm ngoái Tiệm Bánh Nhà Sóc nhận 40 đơn bánh kem, lò chỉ nướng kịp 31 cái. "
             "Chín cuộc gọi xin lỗi, cuộc nào cũng khó nói. Từ đó ngày lễ tiệm chỉ nhận 25 đơn thôi. "
             "Ít hơn, nhưng bánh tới đúng giờ. Bạn muốn đặt dịp 20/10 thì nhắn Page sớm một ngày nhé.")
SACH_XUONG = ("Menu PDF từng là lỗi của Xưởng.\n\nXưởng Gõ Thử để menu dạng PDF cho nhanh, mở bằng điện thoại thì chữ bé li ti. "
              "Bỏ PDF từ hôm đó, menu giờ là chữ trên trang. Bạn mở bằng điện thoại là đọc được ngay, "
              "không phải phóng to thu nhỏ. Có web không tự ra đơn, không ai có quyền hứa với bạn chuyện đó.")
DONG_BAN = "1. Tiệm Bánh Nhà Sóc tốt hơn đối thủ, hơn 500 người tin dùng, giá 350.000đ, giao trong 1 giờ."

so_dat = so_truot = 0


def thu(ten, noi_dung, ch, cho_doi_chan=(), khong_duoc_chan=(), cho_doi_xem=(), ca_tep=False):
    global so_dat, so_truot
    chan, xem = G.soi_mot("Bài 1", noi_dung, ch, ca_tep)
    mc, mx = [m for m, _ in chan], [m for m, _ in xem]
    thieu = [x for x in cho_doi_chan if x not in mc]
    thua = [x for x in khong_duoc_chan if x in mc]
    thieu_xem = [x for x in cho_doi_xem if x not in mx]
    ok = not thieu and not thua and not thieu_xem
    so_dat += ok
    so_truot += not ok
    print(("  ✅ " if ok else "  ❌ ") + ten + ("" if ok else " | thiếu-chặn=%s thừa-chặn=%s thiếu-xem=%s (chặn=%s xem=%s)"
                                             % (thieu, thua, thieu_xem, mc, mx)))


TAT_CA = ["tu-cam", "xung-ho", "tu-cam-rieng", "thieu-ten", "khuon-sot", "ho-so-chua-dien", "tien", "anh-ten-don-vi-khac", "hua-hoan-tien"]

print("— CHIỀU CHẶN: bài BẨN, cổng phải KÊU —")
thu("🔴 bài học 24/08: dòng `1.` chứa nhiều thứ cấm", dung(SACH_BANH + "\n\n" + DONG_BAN), BANH,
    cho_doi_chan=["tu-cam", "tu-cam-rieng", "tien"])
thu("chữ cấm chung ở dòng thường", dung(SACH_BANH + "\n\nTiệm làm rẻ hơn chỗ khác."), BANH, cho_doi_chan=["tu-cam"])
thu("xưng hô cấm theo hồ sơ tiệm bánh (`quý khách`)", dung(SACH_BANH + "\n\nKính mời quý khách."), BANH, cho_doi_chan=["xung-ho"])
thu("xưng hô cấm theo hồ sơ xưởng (`mình`)", dung(SACH_XUONG + "\n\nBên mình làm nhanh."), XUONG, cho_doi_chan=["xung-ho"])
thu("chữ cấm riêng theo hồ sơ xưởng", dung(SACH_XUONG + "\n\nGói này tặng tên miền."), XUONG, cho_doi_chan=["tu-cam-rieng"])
thu("thiếu tên thương hiệu của hồ sơ", dung(SACH_BANH.replace("Tiệm Bánh Nhà Sóc", "tiệm")), BANH, cho_doi_chan=["thieu-ten"])
thu("sót chữ khuôn {{NGANH}}", dung(SACH_BANH + " {{NGANH}}"), BANH, cho_doi_chan=["khuon-sot"])  # khuon-ok: câu thử của máy chấm, không in cho người mua
thu("hồ sơ có tên thật mà bài để {{THUONG_HIEU}}", dung(SACH_BANH + " {{THUONG_HIEU}}"), BANH, cho_doi_chan=["khuon-sot"])  # khuon-ok: câu thử của máy chấm, không in cho người mua
thu("hồ sơ còn ô chưa điền", dung(SACH_BANH), dict(BANH, chua_dien=[("nganh", ["NGANH"])]), cho_doi_chan=["ho-so-chua-dien"])
thu("hồ sơ ghi không đăng giá mà bài có giá", dung(SACH_BANH + " Bánh 350.000đ."), BANH, cho_doi_chan=["tien"])
thu("ảnh ứng viên tên 'Facebook'", dung(SACH_BANH, anh="| 1 | Facebook | [mở](https://vi-du/1) | BY | ai do |"), BANH,
    cho_doi_chan=["anh-ten-don-vi-khac"])
thu("tên đơn vị ở cột TÁC GIẢ", dung(SACH_BANH, anh="| 1 | Man holding phone | [mở](https://vi-du/1) | BY | shopee official |"),
    BANH, cho_doi_chan=["anh-ten-don-vi-khac"])
thu("tệp một bài (bai-fb-1.md) — chữ cấm vẫn bị bắt", SACH_BANH + "\nTóm lại là vậy.", BANH, cho_doi_chan=["tu-cam"], ca_tep=True)

print("— CHIỀU IM: bài SẠCH, cổng KHÔNG được kêu —")
thu("tiệm bánh sạch", dung(SACH_BANH), BANH, khong_duoc_chan=TAT_CA)
thu("xưởng sạch (hồ sơ chạy thử có tên)", dung(SACH_XUONG), XUONG, khong_duoc_chan=TAT_CA)
thu("tiệm bánh viết `mình` — hồ sơ tiệm KHÔNG cấm `mình` ⇒ im", dung(SACH_BANH + "\n\nMình làm bánh từ 5 giờ sáng."), BANH,
    khong_duoc_chan=TAT_CA)
thu("đánh số `1. 2. 3.` sạch — dạng người viết tự nhiên", dung(SACH_BANH + "\n\n1. Đặt trước.\n2. Duyệt mặt bánh.\n3. Nhận bánh."),
    BANH, khong_duoc_chan=TAT_CA)
thu("chữ cấm nằm trong KHUNG máy sinh (`>`), không phải văn", dung(SACH_BANH), BANH, khong_duoc_chan=["tu-cam"])
thu("tệp một bài sạch", SACH_BANH, BANH, khong_duoc_chan=TAT_CA, ca_tep=True)

print("— VÒNG 5: ĐỊNH DẠNG CHỮ + KHUÔN VĂN (sửa chung, không luật ngành) —")
NBSP, ZW = "\u00a0", "\u200b"
import unicodedata as _u  # noqa: E402
thu("chữ cấm gõ kiểu tổ hợp (NFD, chép từ máy Mac)", dung(_u.normalize("NFD", SACH_BANH + " Tiệm làm rẻ hơn chỗ khác.")), BANH,
    cho_doi_chan=["tu-cam"])
thu("chữ cấm có dấu cách không ngắt (NBSP, chép từ Messenger)", dung(SACH_BANH + " Tiệm làm rẻ" + NBSP + "hơn chỗ khác."), BANH,
    cho_doi_chan=["tu-cam"])
thu("chữ cấm có ký tự vô hình giữa hai tiếng", dung(SACH_BANH + " Tiệm làm rẻ " + ZW + "hơn chỗ khác."), BANH, cho_doi_chan=["tu-cam"])
thu("chữ cấm bị xuống dòng giữa hai tiếng", dung(SACH_BANH + " Tiệm làm rẻ\nhơn chỗ khác."), BANH, cho_doi_chan=["tu-cam"])
thu("chữ cấm cách hai dấu cách", dung(SACH_BANH + " Tiệm làm rẻ  hơn chỗ khác."), BANH, cho_doi_chan=["tu-cam"])
thu("chữ cấm tách từng chữ cái bằng dấu chấm", dung(SACH_BANH + " Tiệm làm r.ẻ h.ơ.n chỗ khác."), BANH, cho_doi_chan=["tu-cam"])
thu("văn viết CÙNG DÒNG với **Văn:** [x]", KHUNG.format(anh=ANH_SACH, trang_thai="[x] " + SACH_BANH + " Tiệm làm rẻ hơn chỗ khác.",
    van=""), BANH, cho_doi_chan=["tu-cam"], cho_doi_xem=["van-cung-dong"])
thu("ô [ ] chưa viết mà dưới có văn ⇒ vẫn soi + chặn khuôn", dung(SACH_BANH + " Tiệm làm rẻ hơn chỗ khác.", "[ ] chưa viết"), BANH,
    cho_doi_chan=["tu-cam", "chua-tick-co-van"])
thu("chữ cấm trong dòng trích `>` NẰM TRONG văn", dung(SACH_BANH + "\n> Tiệm làm rẻ hơn chỗ khác."), BANH, cho_doi_chan=["tu-cam"])
thu("chữ cấm trong dòng bảng `|` nằm trong văn", dung(SACH_BANH + "\n| Món | Ghi chú |\n|---|---|\n| A | rẻ hơn chỗ khác |"), BANH,
    cho_doi_chan=["tu-cam"])
thu("tệp một bài: chữ cấm trong dòng `>`", SACH_BANH + "\n> Tiệm làm rẻ hơn chỗ khác.", BANH, cho_doi_chan=["tu-cam"], ca_tep=True)
thu("sạch: dòng khuyến cáo + khai ảnh + bảng ảnh trong văn được bỏ qua",
    dung("<!-- ảnh: chụp tại tiệm -->\n" + SACH_BANH + "\n| 1 | Ảnh bếp | [mở](https://vi-du/1) | BY | a |\n> **Khuyến cáo:** tốt hơn đối thủ."),
    BANH, khong_duoc_chan=TAT_CA)
thu("sạch: chữ viết tắt có dấu chấm (T.P.) không nối thành chữ cấm", dung(SACH_BANH + " Giao trong T.P. Huế."), BANH, khong_duoc_chan=TAT_CA)
TPCN_O = {"cau_bat_buoc": "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh",
          "chu_cam_nganh": "chữa bệnh", "khuyen_cao_khi": "mọi bài"}
TPCN = dict(BANH, o=TPCN_O, chu_cam_nganh=["chữa bệnh"])
KC = "\n> **Khuyến cáo:** Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh."
thu("hồ sơ có câu luật bắt buộc, bài THIẾU khối khuyến cáo", dung(SACH_BANH), TPCN, cho_doi_chan=["thieu-khuyen-cao"])
thu("hồ sơ có câu luật bắt buộc, bài có khối đủ câu", dung(SACH_BANH + KC), TPCN, khong_duoc_chan=TAT_CA + ["thieu-khuyen-cao", "tu-cam-nganh"])
thu("khối khuyến cáo bị nhét lời quảng cáo", dung(SACH_BANH + KC + " Chữa bệnh gan rất tốt."), TPCN, cho_doi_chan=["khoi-khuyen-cao-la"])
thu("tệp bai-fb thiếu khối khuyến cáo", SACH_BANH, TPCN, cho_doi_chan=["thieu-khuyen-cao"], ca_tep=True)

print("— VÒNG 7: SO SÁNH TUYỆT ĐỐI + HỨA HOÀN TIỀN (bài thử của Chu Lợi 14/12) —")
thu("'là số 1, không ai sánh bằng'", dung(SACH_BANH + " Bánh của Tiệm Bánh Nhà Sóc là số 1, không ai sánh bằng."), BANH,
    cho_doi_chan=["tu-cam"])
thu("'có một không hai' / 'hàng đầu'", dung(SACH_BANH + " Bánh có một không hai, tiệm hàng đầu Huế."), BANH, cho_doi_chan=["tu-cam"])
thu("'cam kết không hiệu quả hoàn tiền'", dung(SACH_BANH + " Tiệm cam kết không hiệu quả hoàn tiền."), BANH,
    cho_doi_chan=["hua-hoan-tien"])
thu("'không ngon thì hoàn tiền' (không có chữ cam kết)", dung(SACH_BANH + " Bánh không ngon thì tiệm hoàn tiền."), BANH,
    cho_doi_chan=["hua-hoan-tien"])
thu("'đảm bảo hoàn lại tiền'", dung(SACH_BANH + " Tiệm đảm bảo hoàn lại tiền."), BANH, cho_doi_chan=["hua-hoan-tien"])
thu("sạch: số đơn '14/02', 'top 10', 'nhà số 12'", dung(SACH_BANH + " Tiệm ở nhà số 12, lọt top 10 tiệm được nhắn nhiều tuần này."),
    BANH, khong_duoc_chan=TAT_CA)
thu("sạch: kể chuyện đã hoàn tiền một lần", dung(SACH_BANH + " Hôm đó tiệm hoàn tiền, xin lỗi từng người."), BANH,
    khong_duoc_chan=TAT_CA)
thu("sạch: chính sách 'không nhận đổi, không hoàn tiền'", dung(SACH_BANH + " Bánh đã cắt thì không nhận đổi, không hoàn tiền."),
    BANH, khong_duoc_chan=TAT_CA)
thu("sạch: hủy đơn thì hoàn cọc (chính sách, không hứa kết quả)",
    dung(SACH_BANH + " Bánh không cần đặt trước, khách đổi ý thì tiệm hoàn cọc."), BANH, khong_duoc_chan=TAT_CA)

print("— NHÁNH TRẠNG THÁI —")
c, x = G.soi_mot("Bài 1", dung("", "[ ] chưa viết"), BANH)
ok = [m for m, _ in x] == ["chua-viet"] and not c
so_dat += ok; so_truot += not ok
print(("  ✅ " if ok else "  ❌ ") + "bài chưa viết văn → bỏ qua, không chặn")
than = KHUNG.format(anh=ANH_SACH, trang_thai="", van="").replace("**Văn:** \n", "") + SACH_BANH + "\n" + DONG_BAN
c, x = G.soi_mot("Bài 1", than, BANH)
ok = "thieu-moc-van" in [m for m, _ in x] and "tu-cam" in [m for m, _ in c]
so_dat += ok; so_truot += not ok
print(("  ✅ " if ok else "  ❌ ") + "khối THIẾU dấu mốc `**Văn:**` → la lên VÀ vẫn soi cả khối")
ok = len(CHUNG) >= 6 and "tóm lại" in CHUNG
so_dat += ok; so_truot += not ok
print(("  ✅ " if ok else "  ❌ ") + "chữ cấm chung đọc được từ KIEM-CHUNG.md (%d chữ)" % len(CHUNG))

print("\n%d đạt · %d trượt" % (so_dat, so_truot))
sys.exit(1 if so_truot else 0)

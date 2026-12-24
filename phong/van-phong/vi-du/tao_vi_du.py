#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tao_vi_du.py — sinh bộ FORM GIẢ + DỮ LIỆU GIẢ cho phòng Văn phòng (BH6, 24/11/2026).

Đồ của NGƯỜI DỰNG KHUNG (cần Python + openpyxl) — người dùng cuối KHÔNG cần chạy file này: các file mẫu đã có sẵn.
Mọi tên công ty, tên khách, con số trong đây là BỊA. Không lấy từ file thật nào.

Chạy:  py -B tao_vi_du.py [--ra <thư mục xlsx>]
       .xlsx ghi ra <khung>/_tam/van-phong-vi-du/ (mặc định — file nhị phân không để trong khung: máy kiem_sach không đọc được);
       .csv + dap-an.json ghi cạnh script.
Sinh:  cong-no-gia.xlsx · xuat-phan-mem-ke-toan.xlsx · form-bao-cao-tuan.xlsx · ban-hang-thang-10.csv · ban-hang-thang-11.csv
       · don-san.csv (việc f, vòng 2)
       dap-an.json (đáp án tính bằng Python, để máy so với kết quả công thức Excel)
Bẫy cố ý (văn phòng VN hay gặp): ngày lưu dạng chữ dd/mm/yyyy · số dạng chữ "1.000.000" · khoảng trắng thừa ·
dòng cộng chen giữa bảng · tiêu đề 2 tầng + ô gộp · tên có dấu dựng sẵn (NFC) lẫn tổ hợp (NFD) · CSV UTF-8 không BOM ·
một cột phông TCVN3 (.VnTime) đời cũ · tiêu đề bảng lệch dòng (file xuất phần mềm kế toán).
"""
import csv
import json
import os
import unicodedata
from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

D = os.path.dirname(os.path.abspath(__file__))
X = os.path.join(D, "..", "..", "..", "_tam", "van-phong-vi-du")  # chỗ ghi .xlsx (đổi bằng --ra)
VANG = PatternFill("solid", fgColor="FFF2CC")

# Bảng mã TCVN3 (ABC) cho vài chữ cần dùng — đủ để dựng một cột "phông cũ"
TCVN3 = {"ô": "«", "ơ": "¬", "ư": "\xad", "đ": "®", "â": "©", "ê": "ª", "ă": "¨", "á": "¸", "à": "µ", "ả": "¶", "ã": "·",
         "ạ": "¹", "ố": "è", "ồ": "å", "ổ": "æ", "ỗ": "ç", "ộ": "é", "ớ": "í", "ờ": "ê", "ở": "ë", "ợ": "î", "ứ": "ø",
         "ừ": "õ", "ử": "ö", "ữ": "÷", "ự": "ù", "ế": "Õ", "ề": "Ò", "ể": "Ó", "ệ": "Ö", "í": "Ý", "ì": "×", "ị": "Þ",
         "ó": "ã", "ò": "ß", "ọ": "ä", "ú": "ó", "ù": "ï", "ụ": "ô", "é": "Ð", "è": "Ì", "ậ": "Ë", "ấ": "Ê", "ầ": "Ç",
         "ẩ": "È", "ặ": "Æ", "ắ": "¾", "ằ": "»", "ý": "ý", "ỳ": "ú", "ỹ": "ü", "ỷ": "û", "ỵ": "þ", "Đ": "§"}


def tcvn3(s):
    return "".join(TCVN3.get(ch, ch) for ch in unicodedata.normalize("NFC", s))


def nfd(s):
    return unicodedata.normalize("NFD", s)


# ---------- 1. Sổ công nợ giả (kiểu báo cáo công nợ quá hạn: mỗi khách một sheet + sheet tổng hợp) ----------
KHACH = [  # mã, tên (bịa), hạn thanh toán (ngày)
    ("KH01", "Công ty Mẫu Một", 30),
    ("KH02", "Cửa hàng Ví Dụ Hai", 15),
    ("KH03", "Đại lý Thử Nghiệm Ba", 45),
]
# (ngày, số CT, nội dung, phải thu, đã thu) — bẫy được cài theo cột "bay"
GIAO_DICH = {
    "KH01": [(date(2026, 9, 3), "HD001", "Bán hàng tháng 9", 12500000, 12500000, ""),
             (date(2026, 9, 20), "HD007", "Bán hàng tháng 9", 8000000, 3000000, "ngay_chu"),
             (date(2026, 10, 2), "HD012", "Bán hàng tháng 10", 15000000, 0, "so_chu"),
             ("TONG", "", "Cộng tháng 9–10", None, None, "dong_tong"),
             (date(2026, 10, 25), "HD019", "  Bán hàng tháng 10  ", 6200000, 0, "khoang_trang"),
             (date(2026, 11, 10), "HD025", "Bán hàng tháng 11", 9400000, 0, "")],
    "KH02": [(date(2026, 10, 5), "HD014", "Bán hàng tháng 10", 4300000, 4300000, ""),
             (date(2026, 10, 28), "HD020", "Bán hàng tháng 10", 7750000, 2000000, "ngay_chu"),
             (date(2026, 11, 12), "HD027", "Bán hàng tháng 11", 5100000, 0, "")],
    "KH03": [(date(2026, 8, 15), "HD003", "Bán hàng tháng 8", 21000000, 10000000, "so_chu"),
             (date(2026, 9, 30), "HD010", "Bán hàng tháng 9", 3600000, 0, ""),
             (date(2026, 11, 1), "HD022", "Bán hàng tháng 11", 11000000, 0, "")],
}
NGAY_CHOT = date(2026, 11, 20)  # ngày chốt báo cáo


def so_cham(n):
    return f"{n:,}".replace(",", ".")


def tao_cong_no():
    wb = Workbook()
    th = wb.active
    th.title = "TongHop"
    dap_an = {"ngay_chot": NGAY_CHOT.isoformat(), "khach": {}}
    for ma, ten, han in KHACH:
        ws = wb.create_sheet(ma)
        ws["A1"] = "CÔNG TY TNHH MẪU ABC (tên bịa)"
        ws["A2"] = f"SỔ CHI TIẾT CÔNG NỢ PHẢI THU — {ten}"
        ws["A3"] = "Hạn thanh toán (ngày):"
        ws["D3"] = han
        ws["A4"] = "Ngày chốt:"
        ws["D4"] = NGAY_CHOT
        ws["D4"].number_format = "dd/mm/yyyy"
        # tiêu đề 2 tầng (dòng 6–7), ô gộp
        ws["A6"], ws["C6"], ws["D6"], ws["F6"], ws["G6"], ws["H6"] = "Chứng từ", "Nội dung", "Số tiền", "Còn lại", "Hạn trả", "Ngày trễ"
        ws["A7"], ws["B7"], ws["D7"], ws["E7"] = "Ngày", "Số", "Phải thu", "Đã thu"
        ws["I6"] = tcvn3("Ghi chú")  # cột phông cũ
        for g in ("A6:B6", "C6:C7", "D6:E6", "F6:F7", "G6:G7", "H6:H7", "I6:I7"):
            ws.merge_cells(g)
        for c in "ABCDEFGHI":
            for r in (6, 7):
                ws[f"{c}{r}"].font = Font(bold=True)
                ws[f"{c}{r}"].alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws["I6"].font = Font(name=".VnTime", bold=True)
        r = 8
        tong_con = tong_qua_han = tong_phai_thu = 0
        for ngay, so, nd, pt, dt, bay in GIAO_DICH[ma]:
            if ngay == "TONG":
                ws[f"C{r}"] = nd
                ws[f"D{r}"] = f"=SUM(D8:D{r-1})"
                ws[f"E{r}"] = f"=SUM(E8:E{r-1})"
                ws[f"C{r}"].font = Font(bold=True)
                r += 1
                continue
            ws[f"A{r}"] = ngay.strftime("%d/%m/%Y") if bay == "ngay_chu" else ngay
            if bay != "ngay_chu":
                ws[f"A{r}"].number_format = "dd/mm/yyyy"
            ws[f"B{r}"] = so
            ws[f"C{r}"] = nfd(nd) if r % 2 else nd  # dựng sẵn / tổ hợp lẫn lộn
            ws[f"D{r}"] = so_cham(pt) if bay == "so_chu" else pt
            ws[f"E{r}"] = dt
            con = pt - dt
            han_tra = date.fromordinal(ngay.toordinal() + han)
            tre = max(0, (NGAY_CHOT - han_tra).days)
            ws[f"F{r}"] = con
            ws[f"G{r}"] = han_tra
            ws[f"G{r}"].number_format = "dd/mm/yyyy"
            ws[f"H{r}"] = tre
            ws[f"I{r}"] = tcvn3("Đã đối chiếu") if r % 3 == 0 else tcvn3("Chưa gọi khách")
            ws[f"I{r}"].font = Font(name=".VnTime")
            tong_phai_thu += pt
            tong_con += con
            if tre > 0:
                tong_qua_han += con
            r += 1
        dap_an["khach"][ma] = {"ten": ten, "phai_thu": tong_phai_thu, "con_lai": tong_con, "qua_han": tong_qua_han,
                               "so_dong_giao_dich": len([g for g in GIAO_DICH[ma] if g[0] != "TONG"])}
        ws.column_dimensions["C"].width = 26
    th["B2"] = "BÁO CÁO CÔNG NỢ QUÁ HẠN (dữ liệu giả)"
    th["B3"] = "Ngày chốt:"
    th["C3"] = NGAY_CHOT
    th["C3"].number_format = "dd/mm/yyyy"
    for i, t in enumerate(["STT", "Mã KH", "Tên khách", "Hạn TT (ngày)", "Tổng còn lại", "Trong đó quá hạn", "Ghi chú"]):
        th.cell(row=5, column=2 + i, value=t).font = Font(bold=True)
    for i, (ma, ten, han) in enumerate(KHACH):
        r = 6 + i
        th[f"B{r}"], th[f"C{r}"] = i + 1, ma
        th[f"D{r}"] = nfd(ten) if i == 1 else ten
        th[f"E{r}"] = han
        # để TRỐNG F, G: đó là chỗ người dùng nhờ AI viết công thức
    dap_an["tong"] = {k: sum(v[k] for v in dap_an["khach"].values()) for k in ("phai_thu", "con_lai", "qua_han")}
    wb.save(os.path.join(X, "cong-no-gia.xlsx"))
    return dap_an


# ---------- 2. File xuất từ phần mềm kế toán: tiêu đề lệch dòng, cột không dấu ----------
def tao_xuat_ke_toan():
    wb = Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    ws["A1"] = "PHAN MEM KE TOAN MAU (ten bia)"
    ws["A2"] = "SO CHI TIET CONG NO - TAT CA KHACH HANG"
    ws["A3"] = "Tu ngay 01/08/2026 den ngay 20/11/2026"
    ws["A5"] = "Don vi tinh: dong"
    hd = ["NgayCT", "SoCT", "MaKH", "NoiDungCT", "PSNo", "PSCo"]
    for i, t in enumerate(hd):
        ws.cell(row=7, column=1 + i, value=t)
    r = 8
    for ma, _, _ in KHACH:
        for ngay, so, nd, pt, dt, bay in GIAO_DICH[ma]:
            if ngay == "TONG":
                continue
            ws.cell(row=r, column=1, value=ngay.strftime("%d/%m/%Y"))  # phần mềm xuất ngày dạng chữ
            ws.cell(row=r, column=2, value=so)
            ws.cell(row=r, column=3, value=ma)
            ws.cell(row=r, column=4, value=nd.strip())
            ws.cell(row=r, column=5, value=pt)
            ws.cell(row=r, column=6, value=dt)
            r += 1
    ws.cell(row=r, column=4, value="Tong cong")
    ws.cell(row=r, column=5, value=f"=SUM(E8:E{r-1})")
    ws.cell(row=r, column=6, value=f"=SUM(F8:F{r-1})")
    wb.save(os.path.join(X, "xuat-phan-mem-ke-toan.xlsx"))


# ---------- 3. Form báo cáo tuần của "công ty" (trống — đúng kiểu người dùng tải lên được) ----------
def tao_form_tuan():
    wb = Workbook()
    ws = wb.active
    ws.title = "BaoCaoTuan"
    ws["A1"] = "CÔNG TY TNHH MẪU ABC (tên bịa)"
    ws["A2"] = "BÁO CÁO DOANH THU TUẦN"
    ws["A3"] = "Tuần:"
    ws["C3"] = "Từ ngày:"
    ws["E3"] = "Đến ngày:"
    for i, t in enumerate(["STT", "Nhóm hàng", "Số đơn", "Doanh thu", "So với tuần trước (%)", "Ghi chú"]):
        c = ws.cell(row=5, column=1 + i, value=t)
        c.font = Font(bold=True)
        c.fill = VANG
    for i, n in enumerate(["Văn phòng phẩm", "Đồ gia dụng", "Thực phẩm khô"]):
        ws.cell(row=6 + i, column=1, value=i + 1)
        ws.cell(row=6 + i, column=2, value=n)
    ws.cell(row=9, column=2, value="Tổng cộng").font = Font(bold=True)
    wb.save(os.path.join(X, "form-bao-cao-tuan.xlsx"))


# ---------- 4. CSV bán hàng 2 tháng (UTF-8 KHÔNG BOM ⇒ mở đúp bằng Excel là vỡ dấu) ----------
BAN = {
    10: [("01/10/2026", "Văn phòng phẩm", "Bút bi xanh", 120, "5.000"), ("03/10/2026", "Đồ gia dụng", "Hộp nhựa", 15, "45.000"),
         ("08/10/2026", "Thực phẩm khô", "Gạo 5kg", 10, "120.000"), ("15/10/2026", "Văn phòng phẩm ", "Giấy A4", 30, "68.000"),
         ("22/10/2026", "Đồ gia dụng", "Khăn lau", 40, "12.000")],
    11: [("02/11/2026", "Văn phòng phẩm", "Bút bi xanh", 80, "5.000"), ("05/11/2026", "Thực phẩm khô", "Mì gói thùng", 6, "110.000"),
         ("12/11/2026", " Đồ gia dụng", "Hộp nhựa", 20, "45.000"), ("18/11/2026", "Văn phòng phẩm", "Giấy A4", 25, "68.000")],
}


def tao_csv():
    tong = {}
    for th, dong in BAN.items():
        p = os.path.join(D, f"ban-hang-thang-{th}.csv")
        with open(p, "w", encoding="utf-8", newline="") as f:  # cố ý KHÔNG BOM
            w = csv.writer(f)
            w.writerow(["Ngày", "Nhóm hàng", "Mặt hàng", "Số lượng", "Đơn giá"])
            for i, (ng, nh, mh, sl, dg) in enumerate(dong):
                w.writerow([ng, nfd(nh) if i == 1 else nh, mh, sl, dg])
                k = nh.strip()
                tong[k] = tong.get(k, 0) + sl * int(dg.replace(".", ""))
    return tong


# ---------- 5. Đơn sàn TMĐT (việc f — lãi từng đơn) — vòng 2, Việc 3 ----------
# Ý lấy từ minhnv0807/ai-business-skills (MIT, Copyright (c) 2025 Over Powers Agency), skill `76-van-hanh-san-tmdt` bước 1:
# lãi từng đơn = doanh thu − giá vốn − từng khoản phí sàn (mỗi phí một cột có tên, KHÔNG gõ cứng %) − ship shop chịu
# − voucher shop − quảng cáo; ROAS hoà vốn = 1 ÷ biên lãi trước quảng cáo. Viết lại cho MNMD; ghi công NGUON-BEN-THU-BA.md.
# Tỷ lệ phí dưới đây là GIẢ ĐỊNH để dựng bài tập — không phải biểu phí thật của sàn nào.
# Bẫy: giá bán dạng chữ "189.000" · trạng thái có khoảng trắng thừa · đơn hoàn (shop vẫn mất ship + quảng cáo) · đơn lỗ vì voucher.
DON = [  # mã đơn, sàn, ngày, trạng thái, mặt hàng, SL, giá bán, giá vốn, phí sàn %, phí thanh toán %, ship shop chịu, voucher shop, QC phân bổ
    ("D001", "Sàn A", "02/11/2026", "Đã giao", "Bình giữ nhiệt", 1, 189000, 95000, 6, 3, 0, 0, 15000),
    ("D002", "Sàn A", "03/11/2026", "Đã giao", "Bình giữ nhiệt", 2, 189000, 95000, 6, 3, 0, 20000, 15000),
    ("D003", "Sàn B", "04/11/2026", "Đã giao ", "Hộp cơm 3 ngăn", 1, 125000, 70000, 5, 2, 12000, 0, 18000),
    ("D004", "Sàn B", "05/11/2026", "Hoàn", "Hộp cơm 3 ngăn", 1, 125000, 70000, 5, 2, 25000, 0, 18000),
    ("D005", "Sàn A", "07/11/2026", "Đã giao", "Túi giữ nhiệt", 1, 79000, 52000, 6, 3, 0, 15000, 12000),
    ("D006", "Sàn B", "09/11/2026", "Đã giao", "Bình giữ nhiệt", 1, 199000, 95000, 5, 2, 0, 0, 10000),
]
SO_CHU_DON = {"D002", "D006"}   # giá bán lưu dạng chữ có dấu chấm


def tao_don_san():
    p = os.path.join(D, "don-san.csv")
    with open(p, "w", encoding="utf-8", newline="") as f:  # cùng kiểu CSV xuất từ trang người bán: UTF-8 không BOM
        w = csv.writer(f)
        w.writerow(["Mã đơn", "Sàn", "Ngày", "Trạng thái", "Mặt hàng", "Số lượng", "Giá bán", "Giá vốn",
                    "Phí sàn (%)", "Phí thanh toán (%)", "Ship shop chịu", "Voucher shop", "Quảng cáo phân bổ"])
        for d in DON:
            r = list(d)
            if d[0] in SO_CHU_DON:
                r[6] = so_cham(d[6])
            w.writerow(r)
    lai, tong_dt, tong_truoc_qc = {}, 0, 0
    for ma, _, _, tt, _, sl, gia, von, ps, ptt, ship, vc, qc in DON:
        hoan = tt.strip() == "Hoàn"
        dt = 0 if hoan else sl * gia
        truoc_qc = dt - (0 if hoan else sl * von) - dt * (ps + ptt) / 100 - ship - vc
        lai[ma] = round(truoc_qc - qc)
        tong_dt += dt
        tong_truoc_qc += truoc_qc
    return {"lai_tung_don": lai, "tong_lai": sum(lai.values()), "don_lo": sorted(k for k, v in lai.items() if v < 0),
            "doanh_thu": tong_dt, "lai_truoc_quang_cao": round(tong_truoc_qc),
            "roas_hoa_von": round(tong_dt / tong_truoc_qc, 2),
            "ghi_chu": "tỷ lệ phí là GIẢ ĐỊNH của bài tập; đơn hoàn: doanh thu, giá vốn, phí sàn, voucher = 0, shop vẫn chịu ship + quảng cáo"}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    if "--ra" in sys.argv:
        X = sys.argv[sys.argv.index("--ra") + 1]
    os.makedirs(X, exist_ok=True)
    da = tao_cong_no()
    tao_xuat_ke_toan()
    tao_form_tuan()
    da["doanh_thu_theo_nhom_2_thang"] = tao_csv()
    da["doanh_thu_tong_2_thang"] = sum(da["doanh_thu_theo_nhom_2_thang"].values())
    da["don_san"] = tao_don_san()
    with open(os.path.join(D, "dap-an.json"), "w", encoding="utf-8") as f:
        json.dump(da, f, ensure_ascii=False, indent=2)
    print(json.dumps(da, ensure_ascii=False, indent=2))

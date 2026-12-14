#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""soi_nhan_ai.py — bài có ảnh/video do AI tạo thì phải có nhãn đọc được (Duet B vòng 2, 13/12/2026).

Luật: Luật Trí tuệ nhân tạo 134/2025/QH15 Điều 11 khoản 3–4 (hiệu lực 01/03/2026) — bên đưa nội dung AI ra công chúng
phải báo rõ; ảnh/video AI giống người thật phải gắn nhãn dễ nhận biết. Nghị định 142/2026/NĐ-CP Điều 18: nhãn hiện
trước hoặc ngay khi người xem gặp nội dung, được ghi ở caption. Bảng: `phong/noi-dung-social/luat-noi-dung.md` mục 6.
Ý lấy từ minhnv0807/ai-business-skills (giấy phép MIT, Copyright (c) 2025 Over Powers Agency) — danh sách LẤY của
Duet A, món 1. Viết lại từ đầu cho MNMD, không chép mã của họ. Ghi công: NGUON-BEN-THU-BA.md.

Quy ước trong tệp bài (bai-fb-*.md, carousel-*.md): một dòng khai ảnh, người viết ghi khi chọn ảnh:
  <!-- ảnh: ai -->          ảnh/video do AI tạo hoặc sửa thành cảnh khác ⇒ thân bài PHẢI có câu nhãn
  <!-- ảnh: chụp thật -->   ảnh tự chụp / ảnh kho có giấy phép
  <!-- ảnh: không -->       bài không ảnh
Câu nhãn: giá trị ô `nhan_ai` của hồ sơ, hoặc một cụm báo rõ AI ("tạo bằng AI", "do AI tạo", "ảnh AI"…).
Nhãn phải nằm trong chữ người đọc thấy — nhãn để trong chú thích HTML `<!-- -->` không tính.

Chạy (từ gốc khung):
  py -B phong/noi-dung-social/cong-cu/soi_nhan_ai.py <tệp hoặc thư mục ra> [--ho-so P] [--khong-co-thi-bo-qua]
Mã thoát: 0 = không bài nào khai ảnh AI mà thiếu nhãn · 1 = có bài thiếu · 2 = không có bài / sai tham số
          (--khong-co-thi-bo-qua: không có bài ⇒ KHÔNG ÁP, mã 0). Không ghi tệp nào. Chỉ thư viện chuẩn.
Máy KHÔNG nhìn ảnh: bài không khai, hoặc khai sai, là mục mắt của người duyệt (AGENTS.md mục 4).

Vòng 4 (Duet B, theo bài thử phá của Duet A vòng 3 mục 0 món 6) — hai lỗ ĐỊNH DẠNG:
  - dòng khai chỉ nhận ĐÚNG 3 giá trị (`ai` · `chụp thật` · `không`, có dấu hoặc không dấu). Giá trị khác
    (`AI tạo`, `ảnh AI`, `có`…) ⇒ CHẶN "khai lạ" — trước đây máy bỏ qua cả bài;
  - cụm nhãn đứng sau chữ phủ định ("không phải ảnh AI", "chẳng phải AI") KHÔNG tính là nhãn; bài khai `ai` mà
    thân bài lại nói "không phải ảnh AI" ⇒ CHẶN "nhãn ngược".
"""
import glob
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(GOC, "dieu-phoi", "giao-viec"))
import kiem_phieu as KP  # noqa: E402

MAU = ("bai-fb-*.md", "carousel-*.md")
RE_KHAI = re.compile(r"<!--\s*(?:ảnh|anh)\s*:\s*([^>]*?)\s*-->", re.I)
RE_CHU_THICH = re.compile(r"<!--.*?-->", re.S)
CUM_NHAN = ["tạo bằng ai", "do ai tạo", "ai tạo", "ảnh ai", "video ai", "minh hoạ ai", "minh họa ai",
            "tạo bởi ai", "sinh bằng ai", "ai-generated", "ai generated"]


def nfc(s):
    return unicodedata.normalize("NFC", s or "").lower()


def tim_bai(dich):
    if os.path.isfile(dich):
        return [dich]
    ra = []
    for m in MAU:
        ra += glob.glob(os.path.join(dich, "**", m), recursive=True)
    return sorted(set(ra))


KHAI_HOP_LE = {"ai": "ai", "chụp thật": "chụp thật", "chup that": "chụp thật", "không": "không", "khong": "không"}
RE_PHU_DINH = re.compile(r"(?:không|chẳng|chả|ko|k|khong)\s+(?:phải|phai|dùng|dung|có|co|hề|he)\s+(?:là\s+|la\s+)?$")


def co_nhan(thay, c):
    """Cụm nhãn c có mặt và KHÔNG đứng ngay sau chữ phủ định (bỏ qua mạo từ ảnh/hình/video/là)."""
    for m in re.finditer(r"(?<!\w)" + re.escape(c) + r"(?!\w)", thay):
        truoc = re.sub(r"(?:ảnh|anh|hình|hinh|video|clip)\s*$", "", thay[max(0, m.start() - 40):m.start()].rstrip()).rstrip() + " "
        if not RE_PHU_DINH.search(truoc):
            return True
    return False


def soi_mot(van, nhan_ai=""):
    """-> (khai, loi): khai = 'ai' / 'chụp thật' / 'không' / '' (chưa khai) · loi = '' khi đạt."""
    m = RE_KHAI.search(van)
    khai = nfc(m.group(1)).strip() if m else ""
    if m and khai not in KHAI_HOP_LE:
        return khai, ("dòng khai ảnh ghi \"%s\" — chỉ nhận đúng một trong ba: <!-- ảnh: ai --> · <!-- ảnh: chụp thật --> · "
                      "<!-- ảnh: không --> (ảnh AI thì ghi `ai` và thân bài có câu nhãn)" % m.group(1).strip())
    khai = KHAI_HOP_LE.get(khai, khai)
    if khai not in ("ai",):
        return khai, ""
    thay = nfc(RE_CHU_THICH.sub(" ", van))
    cum = list(CUM_NHAN)
    if nhan_ai and not KP.RE_KHUON.search(nhan_ai) and nfc(nhan_ai).strip() not in KP.TRONG:
        cum.insert(0, nfc(nhan_ai).strip())
    if any(co_nhan(thay, c) for c in cum):
        return khai, ""
    if any(re.search(r"(?<!\w)" + re.escape(c) + r"(?!\w)", thay) for c in cum):
        return khai, ("khai ảnh AI nhưng câu nhãn trong bài lại phủ định (\"không phải ảnh AI\") — nhãn ngược, "
                      "ghi đúng câu \"%s\" (Luật 134/2025 Điều 11)" % (nhan_ai or "Ảnh minh hoạ tạo bằng AI"))
    return khai, ("khai ảnh AI nhưng chữ người đọc thấy không có câu nhãn — ghi \"%s\" vào thân bài "
                  "(Luật 134/2025 Điều 11; nhãn trong <!-- --> không tính)" % (nhan_ai or "Ảnh minh hoạ tạo bằng AI"))


def main(a):
    bo_qua = "--khong-co-thi-bo-qua" in a
    ho_so = os.path.abspath(a[a.index("--ho-so") + 1]) if "--ho-so" in a else os.path.join(GOC, "HO-SO-DOANH-NGHIEP.md")
    vt = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1] == "--ho-so")]
    if not vt:
        print(__doc__)
        return 2
    o = KP.doc_ho_so(ho_so) if os.path.isfile(ho_so) else {}
    bai = [b for d in vt for b in tim_bai(d)]
    if not bai:
        print("KHÔNG ÁP — không có tệp bai-fb-*.md / carousel-*.md." if bo_qua else "Không có bài để soi.")
        return 0 if bo_qua else 2
    hong = chua_khai = 0
    for p in bai:
        with open(p, encoding="utf-8") as f:
            khai, loi = soi_mot(f.read(), o.get("nhan_ai", ""))
        if loi:
            hong += 1
            print("✗ %s: %s" % (os.path.basename(p), loi))
        elif not khai:
            chua_khai += 1
            print("· %s: chưa khai dòng <!-- ảnh: … --> — người duyệt xem ảnh" % os.path.basename(p))
        else:
            print("✓ %s: ảnh %s" % (os.path.basename(p), khai))
    print("\n%d bài · %d thiếu nhãn AI · %d chưa khai ảnh (máy không nhìn ảnh)." % (len(bai), hong, chua_khai))
    return 1 if hong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

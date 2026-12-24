#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vung_an_toan.py — luật CHUNG "máy có quyền cho sẵn chỉ ghi / dời trong vùng an toàn" (vòng 13 · 15/12/2026).

Vì sao: phá thử vòng 13 (KW1–KW5) cho thấy máy có quyền cho sẵn nhận cờ ghi tệp (`tran_quang_cao.py ghi --vao`,
`tom_so_tuan.py --ghi-vao`…) với đường bất kỳ ⇒ thợ ghi đè PHIEU.md, hồ sơ, AGENTS.md mà không ai được hỏi (lệnh có trong
quyền cho sẵn, hook không có động từ nào để bắt). Chốt 15/12/2026: phải chặn, và đóng ở CHÍNH MÁY có quyền
cho sẵn (máy tự từ chối đường ra ngoài vùng an toàn), không chỉ ở hook — hook đọc chữ lệnh không bao giờ đuổi kịp mọi cách viết.

Một chỗ cho mọi máy (không chép lại luật vào từng máy):
  ly_do_cam_ghi(đường, …)  ⇒ None nếu máy ĐƯỢC ghi vào đó, không thì một câu lý do (máy in rồi thoát mã 2, không ghi gì).
  ly_do_cam_doi(đường)     ⇒ như trên cho `doi_vao_tam.py` (dời tệp thừa vào `_tam/_to_delete/`).

VÙNG AN TOÀN để ghi (tính từ gốc khung, so sau realpath — `..` và liên kết không thoát được):
  - `_tam/**` (chỗ nháp của khung), trừ `_tam/_to_delete/**` (đồ chủ sắp xoá — chỉ doi_vao_tam đặt vào);
  - `dieu-phoi/giao-viec/<MÃ>/ra/**` (đầu ra của một việc — chỗ quy trình và thợ ghi bài);
  - chỗ riêng từng máy tự khai (vd `phong/pheu/quang-cao/so-lieu-qc.json`), truyền qua `them=`;
  - ngoài gốc khung: CHỈ thư mục tạm của hệ điều hành (máy thử của khung dựng gốc giả ở đó).
Trong vùng an toàn vẫn từ chối TỆP ĐƯỢC BẢO VỆ: phiếu, hồ sơ (kể cả bản chép `… (1).md`), sổ, luật khung (AGENTS/CLAUDE/
README…), lời khai, máy (.py .bat .ps1 .js …). Tên so sau khi bỏ dấu, không phân biệt hoa thường; tên Windows hiểu khác
(`PHIEU.md.`, `PHIEU.md ` dấu cách cuối, `PHIEU.md::$DATA`) bị từ chối thẳng.

Chỉ thư viện chuẩn. Không ghi gì. Thử: `cong-cu/thu_vung_an_toan.py`.
"""
import fnmatch
import os
import re
import tempfile
import unicodedata

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Tên tệp được bảo vệ (đã bỏ dấu, HOA). Ghi đè / dời / làm rỗng = hỏng khung hoặc mất bằng chứng.
TEN_BAO_VE = {
    "AGENTS.MD", "CLAUDE.MD", "CLAUDE.LOCAL.MD", "README.MD", "HUONG-DAN.MD", "CAI-DAT.MD", "AN-LE.MD", "LOI-HAY-GAP.MD",
    "NGUON-BEN-THU-BA.MD", "LICENSE", "TRA-CUU.MD", "MAU-PHIEU.MD", "DAC-TA.MD",
    "HO-SO-DOANH-NGHIEP.MD", "PHIEU.MD", "BAO-CAO.MD", "TIEN-DO.MD", "NOP-BAI.CSV",
    "SO.MD", "SO-CHUNG.MD", "SO-SONG.CSV", "NAP-PHONG.MD", "KIEM-CHUNG.MD",
    "SETTINGS.JSON", "SETTINGS.LOCAL.JSON", "PACKAGE.JSON", "PACKAGE-LOCK.JSON", "WRANGLER.TOML", ".ENV",
    "PHU-THUOC.JSON", "DA-CAI.JSON", "BANG-BAM-GOI.TSV", "QUY-UOC.TSV", "BAN-TRUOC.TSV",
    "VIEC-CU.TSV",   # vòng 14 · G-C: dấu việc cũ — sửa tay ⇒ hook bỏ qua việc cũ đã đổi
}
DUOI_MAY = (".py", ".pyw", ".bat", ".cmd", ".ps1", ".psm1", ".vbs", ".sh", ".js", ".mjs", ".cjs", ".ts", ".toml")
# Thư mục của khung (tính từ gốc): không ghi, không dời thứ gì trong đó.
THU_MUC_KHUNG = (".claude", ".git", "cong-cu", "vi-du-ho-so", "docs", "dieu-phoi/quy-trinh/nhat-ky",
                 "dieu-phoi/quy-trinh/tong-ket", "dieu-phoi/nap-phong", "dieu-phoi/bang-dieu-khien")


def bo_dau(s):
    s = unicodedata.normalize("NFKC", str(s))
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D")


def _goc():
    return os.path.realpath(GOC)


def _trong(p, cha):
    return p == cha or p.startswith(cha.rstrip(os.sep) + os.sep)


def ten_la(duong):
    """Lý do nếu chuỗi đường dẫn có dạng Windows hiểu khác chữ ghi (dễ lách so tên), không thì None."""
    s = str(duong).replace("\\", "/")
    s2 = re.sub(r"^[A-Za-z]:", "", s)          # bỏ ổ đĩa `C:`
    if ":" in s2:
        return "đường có dấu `:` (luồng dữ liệu ẩn của Windows như `::$DATA`)"
    for phan in s.split("/"):
        if phan not in ("", ".", "..") and (phan.endswith(".") or phan.endswith(" ")):
            return f"tên `{phan}` kết thúc bằng dấu chấm hoặc dấu cách (Windows bỏ đi ⇒ thành tệp khác)"
    if any(unicodedata.category(c) in ("Cf", "Cc") for c in s):
        return "đường có ký tự vô hình"
    return None


def ten_bao_ve(ten):
    """Lý do tệp tên này được bảo vệ (bất kể ở đâu), hoặc None."""
    t = bo_dau(ten).strip().upper()
    goc_ten = re.sub(r"\s*\(\d+\)(?=\.[^.]*$|$)", "", t)              # `HO-SO-DOANH-NGHIEP (1).md` — bản chép Windows
    goc_ten = re.sub(r"\s*-\s*(COPY|BAN SAO)(\s*\(\d+\))?(?=\.[^.]*$|$)", "", goc_ten)
    if t.lower().endswith(DUOI_MAY):
        return "là máy của khung"
    if goc_ten in TEN_BAO_VE or t in TEN_BAO_VE:
        return "là phiếu / hồ sơ / sổ / luật khung / lời khai"
    if "HO-SO-DOANH-NGHIEP" in t.replace("_", "-").replace(" ", "-"):
        return "là hồ sơ doanh nghiệp (hoặc bản chép của nó)"
    if t.endswith(".MD") and re.search(r"(^|[-_ ])LUAT([-_ .]|$)", t):
        return "là luật (tệp LUAT…)"
    return None


def _rel(p, goc):
    return os.path.relpath(p, goc).replace(os.sep, "/")


def _khop(rel, mau):
    r, m = rel.lower(), mau.lower()
    return fnmatch.fnmatchcase(r, m) or (m.endswith("/**") and (r == m[:-3] or fnmatch.fnmatchcase(r, m[:-3] + "/*")))


def la_ra_viec(rel):
    """`dieu-phoi/giao-viec/<MÃ>/ra` hoặc trong nó."""
    return re.match(r"(?i)^dieu-phoi/giao-viec/[^/]+/ra(/|$)", rel) is not None


def ly_do_cam_ghi(duong, them=(), duoi=None, ten=None, cwd=None, thu_muc=False, vung_chung=True, bo_qua_ten=False):
    """Máy có quyền cho sẵn sắp ghi vào `duong` (tệp, hoặc thư mục nếu thu_muc=True).
    them: mẫu đường riêng của máy (tính từ gốc, `*` một tầng, `**` mọi tầng) được ghi ngoài hai vùng chung.
    duoi: tuple đuôi tệp bắt buộc (vd (".json",)) · ten: tên tệp bắt buộc (so bỏ dấu, không phân biệt hoa thường).
    vung_chung=False: chỉ chỗ riêng `them` (+ thư mục tạm của hệ điều hành), không mở `_tam/`, `ra/`.
    bo_qua_ten=True: máy SINH RA để sửa đúng tệp đó (vd đồng bộ ngành sửa hồ sơ) ⇒ không xét tên bảo vệ; chỗ ghi vẫn bị giới hạn.
    Trả None = được ghi; chuỗi = lý do từ chối."""
    if duong is None or str(duong).strip() == "":
        return "không có đường dẫn"
    la = ten_la(duong)
    if la:
        return la
    goc = _goc()
    p = os.path.realpath(str(duong) if os.path.isabs(str(duong)) else os.path.join(cwd or os.getcwd(), str(duong)))
    ten_tep = os.path.basename(p)
    if not thu_muc:
        if ten and bo_dau(ten_tep).upper() != bo_dau(ten).upper():
            return f"máy này chỉ ghi tệp tên `{ten}`"
        if duoi and not ten_tep.lower().endswith(tuple(d.lower() for d in duoi)):
            return f"máy này chỉ ghi tệp đuôi {' / '.join(duoi)}"
    if _trong(p, goc):
        if p == goc:
            return "là chính gốc khung"
        rel = _rel(p, goc)
        rieng = any(_khop(rel, m) for m in them)
        # (vòng 14) ngoặc: vung_chung=False thì ra/ cũng không mở (trước đây `and … or la_ra_viec` mở ra/ cho mọi máy)
        chung = vung_chung and ((_khop(rel, "_tam/**") and not _khop(rel, "_tam/_to_delete/**")) or la_ra_viec(rel))
        if not (rieng or chung):
            cho = (["`_tam/`", "`dieu-phoi/giao-viec/<MÃ>/ra/`"] if vung_chung else []) + [f"`{m}`" for m in them]
            return "nằm ngoài vùng an toàn — máy này chỉ ghi vào " + " hoặc ".join(cho)
        if bo_qua_ten:
            return None
        if not rieng:
            if not thu_muc:
                lt = ten_bao_ve(ten_tep)
                # trong `_tam/` và `ra/` không có máy của khung ⇒ đuôi .js/.py ở đó là bài/nháp (vd tri-thuc.js thử), được ghi
                if lt and lt != "là máy của khung":
                    return f"`{rel}` {lt}"
        elif not thu_muc:
            # chỗ riêng máy tự khai: vẫn không được trùng tên tệp bảo vệ (trừ khi chính mẫu khai đúng tên đó)
            lt = ten_bao_ve(ten_tep)
            if lt and not any(rel.lower() == m.lower() for m in them):
                return f"`{rel}` {lt}"
        return None
    tam = os.path.realpath(tempfile.gettempdir())
    if _trong(p, tam) and not _trong(goc, p):
        if not thu_muc and not bo_qua_ten:
            lt = ten_bao_ve(ten_tep)
            if lt and lt != "là máy của khung":
                return f"`{ten_tep}` {lt}"
        return None
    return "nằm ngoài gốc khung"


# ---------------------------------------------------------------------------------------------------------------------
# doi_vao_tam.py (DT): dời chỉ tệp NHÁP
# ---------------------------------------------------------------------------------------------------------------------
def _bang_bam(goc):
    """Danh sách tệp của gói (Bản Trọn bộ có `cong-cu/nang-cap/BANG-BAM-GOI.tsv`) ⇒ set đường (thường), hoặc set rỗng."""
    p = os.path.join(goc, "cong-cu", "nang-cap", "BANG-BAM-GOI.tsv")
    try:
        with open(p, encoding="utf-8") as f:
            return {ln.split("\t", 1)[0].strip().lower() for ln in f if ln.strip() and not ln.startswith("#")}
    except OSError:
        return set()


def _viec_da_nhan(goc, ma):
    """Việc `giao-viec/<ma>` đã đóng ĐẠT trong sổ (dòng nhật ký có ĐẠT trỏ giao-viec/<ma>) ⇒ bài trong ra/ là bài chủ đã nhận."""
    so = [os.path.join(goc, "dieu-phoi", "so-chung.md")]
    phong = os.path.join(goc, "phong")
    if os.path.isdir(phong):
        so += [os.path.join(phong, x, "so.md") for x in os.listdir(phong)]
    mau = re.compile(r"(?i)giao-viec[/\\]" + re.escape(ma) + r"(?:[/\\]|\b)")
    for p in so:
        try:
            with open(p, encoding="utf-8", errors="replace") as f:
                for ln in f:
                    if mau.search(ln) and re.search(r"(?<!KHÔNG )\bĐẠT\b", ln) and not re.search(r"KHÔNG ĐẠT", ln):
                        return True
        except OSError:
            continue
    return False


def _ly_do_tep_doi(rel, goc, bam):
    phan = rel.split("/")
    lt = ten_bao_ve(phan[-1])
    if lt:
        return lt
    if rel.lower() in bam:
        return "là tệp có sẵn của gói (máy, luật, mẫu) — để nguyên"
    if re.match(r"(?i)^dieu-phoi/quy-trinh/[^/]+\.json$", rel):
        return "là cấu hình quy trình — để nguyên"
    if re.match(r"(?i)^phong/[^/]+/nganh/", rel):
        return "là luật ngành — để nguyên"
    m = re.match(r"(?i)^dieu-phoi/giao-viec/([^/]+)/ra/", rel)
    if m and _viec_da_nhan(goc, m.group(1)):
        return f"là bài chủ đã nhận (việc `{m.group(1)}` đã đóng ĐẠT trong sổ) — để nguyên"
    return None


def ly_do_cam_doi(p):
    """Đường tuyệt đối đã realpath ⇒ lý do `doi_vao_tam.py` không được dời, hoặc None."""
    goc = _goc()
    if not os.path.lexists(p):
        return "không có tệp này"
    if p == goc or not _trong(p, goc):
        return "nằm ngoài gốc khung (hoặc là chính gốc khung)"
    rel = _rel(p, goc)
    phan = rel.split("/")
    if phan[0].lower() == "_tam":
        return "đã ở trong `_tam/` (chỗ nháp) — để nguyên, chủ dọn"
    for t in THU_MUC_KHUNG:
        if rel.lower() == t or rel.lower().startswith(t + "/"):
            if t == "dieu-phoi/quy-trinh/nhat-ky":
                return "là nhật ký quy trình (bằng chứng chủ đồng ý) — để nguyên"
            if t == "dieu-phoi/quy-trinh/tong-ket":
                return "là trang tổng kết quy trình của chủ — để nguyên"
            return f"nằm trong `{t}/` (khung)"
    if re.match(r"(?i)^dieu-phoi/giao-viec/[^/]+/ra$", rel):
        return "là thư mục đầu ra `ra/` của một việc (bài làm) — dời từng tệp nháp, không dời cả `ra/`"
    bam = _bang_bam(goc)
    if os.path.isdir(p):
        if len(phan) == 1:
            return "là thư mục cấp một của khung"
        if re.match(r"(?i)^phong/[^/]+$", rel):
            return "là thư mục một phòng của khung"
        for goc_con, ds_tm, ds_tep in os.walk(p):
            for tm in ds_tm:
                r2 = _rel(os.path.join(goc_con, tm), goc)
                if re.match(r"(?i)^dieu-phoi/giao-viec/[^/]+/ra$", r2):
                    return f"thư mục có `{r2}/` (đầu ra của một việc)"
            for t in ds_tep:
                r2 = _rel(os.path.join(goc_con, t), goc)
                lt = _ly_do_tep_doi(r2, goc, bam)
                if lt:
                    return f"thư mục có `{r2}` ({lt})"
        return None
    return _ly_do_tep_doi(rel, goc, bam)


def bao_tu_choi(may, co, duong, ly_do):
    """Câu in khi máy từ chối ghi (mã 2)."""
    return (f"HỎNG: {may} không ghi `{duong}` ({co}): {ly_do}. Máy có quyền cho sẵn chỉ ghi vào vùng an toàn "
            f"(`_tam/` hoặc `dieu-phoi/giao-viec/<MÃ>/ra/`, hoặc chỗ mặc định của máy). Không ghi gì.")

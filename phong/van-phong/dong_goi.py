#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dong_goi.py — đóng gói skill phòng Văn phòng thành file zip tải lên Claude.ai (BH6, 24/11/2026).

Chạy:   py -B dong_goi.py [--ra <thư mục ra>]          (macOS/Linux: python3 -B)
Ra:     <thư mục ra>/tro-ly-van-phong.zip          — thư mục skill nằm ở GỐC zip (luật Claude.ai)
        <thư mục ra>/tro-ly-van-phong-khong-dau.zip — bản dự phòng: mô tả không dấu (nếu trang tải báo
                                                       "Invalid characters in skill name or description")
Kiểm trước khi nén (lấy giới hạn chặt hơn giữa hai nguồn, xem 24/11/2026):
  - support.claude.com/en/articles/12512198 : name ≤ 64 ký tự, description ≤ 200 ký tự, thư mục = tên skill, thư mục ở gốc zip
  - platform.claude.com/docs/en/agents-and-tools/agent-skills/overview : name chỉ chữ thường/số/gạch nối, không chứa
    "anthropic"/"claude", không thẻ XML; description không rỗng, ≤ 1.024 ký tự, không thẻ XML
Chỉ thư viện chuẩn. Mã thoát: 0 = đóng gói xong · 1 = vi phạm luật, không đóng gói.
"""
import argparse
import os
import re
import sys
import unicodedata
import zipfile

GOC = os.path.dirname(os.path.abspath(__file__))
TEN = "tro-ly-van-phong"
THU_MUC = os.path.join(GOC, "skill", TEN)
CHO_PHEP = {".md", ".ps1"}           # chỉ đồ của skill; ⛔ file nội bộ, file tạm
CAM_TEN = re.compile(r"(?i)(^\.|~\$|\.pyc$|__pycache__|^BAO-CAO|^TIEN-DO|^NOP-BAI|\.env)")  # lời khai: chỉ tên BẮT ĐẦU bằng (BH6: "viec-e-bao-cao-form.md" từng bị lọc nhầm)


def bo_dau(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = s.replace("—", "-").replace("–", "-").replace("…", "...")
    return "".join(c for c in s if ord(c) < 128)  # bản dự phòng: thuần ASCII


def kiem(skill_md):
    loi = []
    m = re.match(r"^---\r?\nname: *(.+?)\r?\ndescription: *(.+?)\r?\n---\r?\n", skill_md)
    if not m:
        return ["frontmatter phải mở đầu file: ---, name:, description:, ---"], None, None
    name, desc = m.group(1).strip(), m.group(2).strip()
    if len(name) > 64:
        loi.append(f"name {len(name)} > 64 ký tự")
    if not re.fullmatch(r"[a-z0-9-]+", name):
        loi.append("name chỉ được chữ thường, số, gạch nối")
    if re.search(r"anthropic|claude", name):
        loi.append("name chứa từ cấm (anthropic/claude)")
    if name != TEN:
        loi.append(f"name '{name}' khác tên thư mục '{TEN}'")
    if not desc:
        loi.append("description rỗng")
    if len(desc) > 200:
        loi.append(f"description {len(desc)} > 200 ký tự (giới hạn trang hỗ trợ Claude.ai)")
    # BH6: YAML không ngoặc kép — ": " hoặc " #" làm hỏng dòng (Claude Code bỏ skill khỏi danh sách tự gọi; vòng f-sonnet)
    if ": " in desc or " #" in desc or desc[:1] in "\"'[{&*!|>%@`-":
        loi.append("description có ': ' / ' #' / ký tự đầu đặc biệt — hỏng YAML khi không ngoặc kép (đổi ':' thành '—')")
    if re.search(r"<[^>]+>", name + desc):
        loi.append("có thẻ XML trong name/description")
    return loi, name, desc


def nen(ra_zip, skill_md_moi):
    with zipfile.ZipFile(ra_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(THU_MUC)):
            p = os.path.join(THU_MUC, f)
            if not os.path.isfile(p) or CAM_TEN.search(f) or os.path.splitext(f)[1].lower() not in CHO_PHEP:
                continue
            if f == "SKILL.md":
                z.writestr(f"{TEN}/SKILL.md", skill_md_moi.encode("utf-8"))
            else:
                z.write(p, f"{TEN}/{f}")
        return z.namelist()


def main():
    ap = argparse.ArgumentParser()
    # vòng 13 · KW: mặc định cũ `../../../_tam/bh6` nằm NGOÀI gốc khung (chỗ thử của xưởng) ⇒ đổi về `_tam/van-phong` trong khung
    ap.add_argument("--ra", default=os.path.join(GOC, "..", "..", "_tam", "van-phong"))
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(GOC, "..", "..", "cong-cu"))
    import vung_an_toan as VAT  # vòng 13 · KW: --ra chỉ ghi vào vùng an toàn
    ld = VAT.ly_do_cam_ghi(a.ra, thu_muc=True)
    if ld:
        print(VAT.bao_tu_choi("dong_goi.py", "--ra", a.ra, ld))
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    md = open(os.path.join(THU_MUC, "SKILL.md"), encoding="utf-8").read()
    loi, name, desc = kiem(md)
    if loi:
        print("KHÔNG ĐÓNG GÓI:\n- " + "\n- ".join(loi))
        return 1
    bo_qua = [f for f in os.listdir(THU_MUC) if CAM_TEN.search(f) or os.path.splitext(f)[1].lower() not in CHO_PHEP]
    os.makedirs(a.ra, exist_ok=True)
    z1 = os.path.join(a.ra, f"{TEN}.zip")
    ds = nen(z1, md)
    md2 = md.replace(f"description: {desc}", f"description: {bo_dau(desc)}", 1)
    z2 = os.path.join(a.ra, f"{TEN}-khong-dau.zip")
    nen(z2, md2)
    print(f"name: {name} ({len(name)} ký tự) · description: {len(desc)} ký tự")
    print(f"ĐÃ GHI {os.path.abspath(z1)} ({os.path.getsize(z1)} byte, {len(ds)} file)")
    print(f"ĐÃ GHI {os.path.abspath(z2)} (bản dự phòng mô tả không dấu)")
    for n in ds:
        print("  " + n)
    nhac = set(re.findall(r"`([\w.-]+\.(?:md|ps1))`", md))
    thieu = sorted(x for x in nhac if f"{TEN}/{x}" not in ds)
    if thieu:
        print("LỖI: SKILL.md nhắc tới tệp không có trong zip: " + ", ".join(thieu))
        return 1
    print(f"SKILL.md nhắc {len(nhac)} tệp — đủ trong zip")
    # BH6b: luật nền đi CẠNH zip, không vào zip — người dùng dán nó vào Settings → Your Claude → Instructions
    # (áp cho mọi chat, không chờ model tự gọi skill). Nằm trong skill thì chỉ được đọc khi skill đã bật = vô nghĩa.
    ln = open(os.path.join(GOC, "LUAT-NEN.txt"), encoding="utf-8").read()
    if len(ln) > 1000 or TEN not in ln:
        print(f"LỖI: LUAT-NEN.txt {len(ln)} ký tự (trần 1.000) hoặc thiếu tên skill")
        return 1
    with open(os.path.join(a.ra, "LUAT-NEN.txt"), "w", encoding="utf-8", newline="\r\n") as f:
        f.write(ln)  # CRLF: Notepad cũ mở không dính dòng
    print(f"ĐÃ GHI {os.path.abspath(os.path.join(a.ra, 'LUAT-NEN.txt'))} ({len(ln)} ký tự)")
    if bo_qua:
        print("bỏ qua (không thuộc skill): " + ", ".join(bo_qua))
    return 0


if __name__ == "__main__":
    sys.exit(main())

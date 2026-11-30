# -*- coding: utf-8 -*-
"""Máy kiểm KẾ HOẠCH TUẦN (khuôn xay-kenh/_MAU-KE-HOACH.md) — Điều phối viết 04/11/2026.
Chỉ dùng thư viện chuẩn. Chạy: py -B kiem_ke_hoach.py <đường dẫn KE-HOACH.md>
Kiểm: mỗi bài ở mục 3 và mỗi câu hỏi ở mục 2 có CĂN CỨ mã nguồn hợp lệ, có thước + ngưỡng bằng số,
hashtag có căn cứ T, không dùng lời "kinh nghiệm/xu hướng chung" làm căn cứ, tiền trong chữ thì phải trỏ hồ sơ (K: / cho_de_gia).
Bản 1.3b (BH7): mọi ngành — giá lấy từ ô cho_de_gia của HO-SO-DOANH-NGHIEP.md, thêm mã nguồn H (câu hỏi thật).
Mã thoát: 0 = mọi dòng đạt · 1 = có dòng trượt · 2 = không đọc được file/khuôn.
Máy chỉ kiểm HÌNH THỨC căn cứ; căn cứ có đúng hay không là việc Điều phối soát bằng mắt."""
import re, sys
try:
    sys.stdout.reconfigure(encoding='utf-8')  # vá 04/11: chạy qua ống dẫn trên Windows từng văng UnicodeEncodeError
except Exception:
    pass

MA = re.compile(r'(?<![A-Za-z])([SGMCQTAKH])\s*:')
CAM = ['kinh nghiệm', 'xu hướng chung', 'theo cảm nhận', 'chắc là', 'có lẽ']
TIEN = re.compile(r'(\d[\d.,]*\s*(k|tr\d*|triệu|nghìn|ngàn|đ|vnđ|chẹo)\b)|(\d{1,3}([.,]\d{3})+)', re.I)

def bang(s, tieu_de):
    m = re.search(r'^##\s*' + re.escape(tieu_de) + r'.*?$', s, re.M)
    if not m:
        return None
    phan = s[m.end():]
    k = re.search(r'^##\s', phan, re.M)
    phan = phan[:k.start()] if k else phan
    dong = [l.strip() for l in phan.splitlines() if l.strip().startswith('|')]
    if len(dong) < 2:
        return [], []
    cot = [c.strip().lower() for c in dong[0].strip('|').split('|')]
    rows = []
    for l in dong[2:]:
        o = [c.strip() for c in l.strip('|').split('|')]
        if any(o):
            rows.append(dict(zip(cot, o + [''] * (len(cot) - len(o)))))
    return cot, rows

def tim(row, *khoa):
    # Vá 04/11 (thợ W46 bắt lỗi): khớp ĐÚNG tên cột trước — "giờ đăng (căn cứ)" từng bị đọc thay cột "căn cứ".
    for x in khoa:
        for k, v in row.items():
            if k == x:
                return v
    for k, v in row.items():
        if any(x in k for x in khoa):
            return v
    return ''

def kiem_can_cu(cc, loi):
    if not MA.search(cc):
        loi.append('CĂN CỨ không có mã nguồn S/G/M/C/Q/T/A/K/H')
    for c in CAM:
        if c in cc.lower():
            loi.append(f'CĂN CỨ dùng lời "{c}"')

def main(p):
    try:
        s = open(p, encoding='utf-8').read()
    except Exception as e:
        print('KHÔNG ĐỌC ĐƯỢC', p, e); return 2
    b2 = bang(s, '2.'); b3 = bang(s, '3.')
    if b3 is None or b2 is None:
        print('KHÔNG THẤY mục 2 hoặc mục 3 theo khuôn'); return 2
    truot = 0; tong = 0
    for i, r in enumerate(b2[1], 1):
        tong += 1; loi = []
        kiem_can_cu(tim(r, 'căn cứ'), loi)
        if not re.search(r'\d', tim(r, 'ngưỡng')):
            loi.append('ngưỡng không có số')
        print(('TRƯỢT' if loi else 'ĐẠT ').ljust(6), f'câu hỏi #{i}', '· '.join(loi))
        truot += bool(loi)
    for r in b3[1]:
        tong += 1; loi = []
        ma = tim(r, 'mã') or '?'
        cc = tim(r, 'căn cứ')
        kiem_can_cu(cc, loi)
        if not re.search(r'\d', tim(r, 'ngưỡng')):
            loi.append('thước + ngưỡng không có số')
        ht = tim(r, 'hashtag')
        if '#' in ht and not re.search(r'T\s*:', ht + ' ' + cc):
            loi.append('có hashtag mà không có căn cứ T')
        gio = tim(r, 'giờ')
        if gio and not ('(' in gio or MA.search(gio)):
            loi.append('giờ đăng không ghi căn cứ')
        chu = tim(r, 'tiêu đề', 'caption') + ' ' + tim(r, 'đề cho thợ')
        if TIEN.search(chu) and not re.search(r'cho_de_gia|HO-SO|K\s*:', cc + ' ' + chu):
            loi.append('chữ có số tiền mà không trỏ hồ sơ doanh nghiệp (K: ô cho_de_gia)')
        if not tim(r, 'nhãn'):
            loi.append('ô Nhãn AI / pháp lý trống (ghi "không cần" nếu không cần)')
        print(('TRƯỢT' if loi else 'ĐẠT ').ljust(6), ma, '· '.join(loi))
        truot += bool(loi)
    print(f'--- {tong} dòng · {truot} trượt')
    if tong == 0:
        print('KHÔNG CÓ DÒNG NÀO'); return 2
    return 1 if truot else 0

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))

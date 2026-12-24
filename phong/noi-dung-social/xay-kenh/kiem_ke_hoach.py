# -*- coding: utf-8 -*-
"""Máy kiểm KẾ HOẠCH TUẦN (khuôn xay-kenh/_MAU-KE-HOACH.md) — Điều phối viết 04/11/2026.
Chỉ dùng thư viện chuẩn. Chạy: py -B kiem_ke_hoach.py <đường dẫn KE-HOACH.md>
Kiểm: mỗi bài ở mục 3 và mỗi câu hỏi ở mục 2 có CĂN CỨ mã nguồn hợp lệ, có thước + ngưỡng bằng số,
hashtag có căn cứ T, không dùng lời "kinh nghiệm/xu hướng chung" làm căn cứ, tiền trong chữ thì phải trỏ hồ sơ (K: / cho_de_gia).
Bản 1.3b (BH7): mọi ngành — giá lấy từ ô cho_de_gia của HO-SO-DOANH-NGHIEP.md, thêm mã nguồn H (câu hỏi thật).
Mã thoát: 0 = mọi dòng đạt · 1 = có dòng trượt · 2 = không đọc được file/khuôn.
Máy chỉ kiểm HÌNH THỨC căn cứ; căn cứ có đúng hay không là việc Điều phối soát bằng mắt.
Vòng 6 (lỗi #8): khi tìm thấy HO-SO-DOANH-NGHIEP.md (đi ngược thư mục từ KE-HOACH, hoặc --ho-so <tệp>),
máy đối lịch với hồ sơ — mọi số lấy từ ô hồ sơ, không có giờ/ngành nào viết cứng trong máy:
  · giờ đăng phải nằm trong gio_tra_loi, còn ít nhất 1 tiếng trả lời tin trước giờ nghỉ, rơi vào ngày tiệm trả lời;
  · số bài mỗi tuần (trừ YouTube — ô riêng nhip_dang_youtube) không vượt nhip_dang, không có tuần trống giữa lịch;
  · bài nhắc hàng "theo mùa" (ô san_pham_dich_vu) hoặc hàng có trong ô mua_vu: đăng trong mùa ghi ở mua_vu,
    nếu không thì dòng lịch phải ghi `mùa: …` nói rõ (vd `mùa: chuyện cũ, không chào bán` / `mùa: hồ sơ chưa ghi — chủ duyệt`).
  Hồ sơ ghi `chưa có` ở ô nào thì bỏ qua phép đối của ô đó."""
import datetime, os, re, sys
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

CHUA = {'', 'chưa có', 'không', 'chưa', 'không có'}
THU = {'hai': 0, 'ba': 1, 'tư': 2, 'bốn': 2, 'năm': 3, 'sáu': 4, 'bảy': 5,
       '2': 0, '3': 1, '4': 2, '5': 3, '6': 4, '7': 5, 'chủ nhật': 6, 'cn': 6}
TEN_THU = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy', 'Chủ nhật']
RE_KHUNG = re.compile(r'(\d{1,2})\s*(?:h|giờ|:)\s*(\d{2})?\s*(?:sáng|chiều|tối)?\s*(?:–|-|—|đến|tới)\s*(\d{1,2})\s*(?:h|giờ|:)\s*(\d{2})?', re.I)
RE_THU = re.compile(r'(?:thứ\s*)?(hai|ba|tư|năm|sáu|bảy|[2-7])\s*(?:–|-|—|đến|tới)\s*(?:thứ\s*(hai|ba|tư|năm|sáu|bảy|[2-7])|(chủ nhật|cn))', re.I)
RE_NGAY = re.compile(r'(?<!\d)(\d{1,2})/(\d{1,2})/(\d{4})(?!\d)|(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)')
RE_NGAY_NGAN = re.compile(r'(?<![\d/])(\d{1,2})/(\d{1,2})(?![\d/])')
RE_GIO = re.compile(r'(?<![\d/])(\d{1,2})\s*[:h]\s*(\d{2})(?!\d)')
RE_NHIP = re.compile(r'(\d+)\s*(?:(?:–|-|—|đến|tới)\s*(\d+))?\s*(?:bài|lần)', re.I)
RE_MUA = re.compile(r'tháng\s*(\d{1,2})\s*(?:(?:–|-|—|đến|tới)\s*(?:tháng\s*)?(\d{1,2}))?', re.I)


def doc_ho_so(p):
    o = {}
    for dong in open(p, encoding='utf-8'):
        m = re.match(r'^- (\w+):\s*(.*?)\s*$', dong)
        if m and m.group(1) not in o:
            o[m.group(1)] = m.group(2)
    return o


def tim_ho_so(p_kh):
    d = os.path.dirname(os.path.abspath(p_kh))
    for _ in range(7):
        f = os.path.join(d, 'HO-SO-DOANH-NGHIEP.md')
        if os.path.isfile(f):
            return f
        cha = os.path.dirname(d)
        if cha == d:
            break
        d = cha
    return None


def co(o, k):
    return (o.get(k) or '').strip().lower() not in CHUA


def khung_gio(v):
    """'7h–19h mỗi ngày' -> (420, 1140, {0..6}); None nếu không đọc được giờ"""
    m = RE_KHUNG.search(v)
    if not m:
        return None
    a = int(m.group(1)) * 60 + int(m.group(2) or 0)
    b = int(m.group(3)) * 60 + int(m.group(4) or 0)
    if re.search(r'chiều|tối', v[m.start():m.end()], re.I) and b < 12 * 60:
        b += 12 * 60
    ngay = set(range(7))
    t = RE_THU.search(v)
    if t:
        x = THU[t.group(1).lower()]
        y = 6 if t.group(3) else THU[t.group(2).lower()]
        ngay = set(range(x, y + 1)) if x <= y else set(range(x, 7)) | set(range(0, y + 1))
    return a, b, ngay


def nhip(v):
    m = RE_NHIP.search(v)
    if not m:
        return None
    lo = int(m.group(1)); hi = int(m.group(2) or lo)
    return min(lo, hi), max(lo, hi)


def hang_mua(o):
    """-> {tên hàng: set(tháng) | None}; None = hồ sơ nói 'theo mùa' mà chưa ghi tháng"""
    ds = {}
    if co(o, 'san_pham_dich_vu'):
        for muc in o['san_pham_dich_vu'].split(' · '):
            if re.search(r'theo mùa', muc, re.I):
                ten = re.sub(r'\s*\(?theo mùa\)?\s*', ' ', muc, flags=re.I).strip(' ,.;-').lower()
                if ten:
                    ds[ten] = None
    if co(o, 'mua_vu'):
        for muc in re.split(r'\s+·\s+|;', o['mua_vu']):
            m = RE_MUA.search(muc)
            if not m:
                continue
            ten = muc[:m.start()].strip(' :,-–').lower()
            a = int(m.group(1)); b = int(m.group(2) or a)
            thang = set(range(a, b + 1)) if a <= b else set(range(a, 13)) | set(range(1, b + 1))
            if ten:
                ds[ten] = thang
    return ds


def ngay_cua(chu):
    m = RE_NGAY.search(chu)
    if not m:
        return None
    try:
        if m.group(1):
            return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        return datetime.date(int(m.group(4)), int(m.group(5)), int(m.group(6)))
    except ValueError:
        return None


def ngay_ngan(chu, nam, thang_truoc):
    """'T3 15/12' (không ghi năm) -> date; năm lấy theo lịch, sang năm khi tháng lùi"""
    m = RE_NGAY_NGAN.search(chu)
    if not m:
        return None
    d, t = int(m.group(1)), int(m.group(2))
    if thang_truoc and t < thang_truoc:
        nam += 1
    try:
        return datetime.date(nam, t, d)
    except ValueError:
        return None


def gio_cua(chu):
    chu = RE_NGAY.sub(' ', chu)
    m = RE_GIO.search(chu)
    if not m:
        return None
    h, p = int(m.group(1)), int(m.group(2))
    return h * 60 + p if h < 24 and p < 60 else None


def hhmm(x):
    return '%dh%s' % (x // 60, '%02d' % (x % 60) if x % 60 else '')


def chu_tep(goc, row, p_kh=None):
    """chữ của các tệp bài mà dòng lịch trỏ tới (đường dẫn trong `…`).
    Tìm theo thứ tự: gốc dự án + đường dẫn, cạnh KE-HOACH, rồi mọi thư mục ra/ của
    phiếu cùng mã dự án (dieu-phoi/giao-viec/<MÃ>-*/ra/) — agent hay chỉ ghi tên tệp trần."""
    out = []
    noi = []
    if p_kh:
        d_kh = os.path.dirname(os.path.abspath(p_kh))
        noi.append(d_kh)
        phieu = os.path.basename(os.path.dirname(d_kh)) if os.path.basename(d_kh) == 'ra' else ''
        gv = os.path.dirname(os.path.dirname(d_kh)) if phieu else ''
        ma = re.sub(r'-\d+-.*$', '', phieu) if phieu else ''
        if gv and os.path.isdir(gv):
            for x in sorted(os.listdir(gv)):
                if (not ma or re.sub(r'-\d+-.*$', '', x) == ma) and os.path.isdir(os.path.join(gv, x, 'ra')):
                    noi.append(os.path.join(gv, x, 'ra'))
    for c in row.values():
        for t in re.findall(r'`([^`]+\.(?:md|txt|html))`', c):
            thu = [os.path.join(goc, t) if goc else t]
            thu += [os.path.join(n, t) for n in noi]
            if os.sep not in t and '/' not in t:
                thu += [os.path.join(n, os.path.basename(t)) for n in noi]
            for f in thu:
                if os.path.isfile(f):
                    try:
                        out.append(open(f, encoding='utf-8').read())
                    except Exception:
                        pass
                    break
    return '\n'.join(out)


def doi_ho_so(rows, o, goc, p_kh=None):
    """-> {chỉ số dòng: [lỗi]}, [lỗi chung của lịch]"""
    loi = {i: [] for i in range(len(rows))}
    chung = []
    kg = khung_gio(o.get('gio_tra_loi', '')) if co(o, 'gio_tra_loi') else None
    nh = nhip(o.get('nhip_dang', '')) if co(o, 'nhip_dang') else None
    mua = hang_mua(o)
    ngay_dong = []
    nam = None
    for r in rows:
        d0 = ngay_cua(' '.join(r.values()))
        if d0:
            nam = d0.year; break
    nam = nam or datetime.date.today().year
    thang_truoc = 0
    for i, r in enumerate(rows):
        gio_o = tim(r, 'giờ')
        d = ngay_cua(gio_o) or ngay_cua(' '.join(r.values()))
        if d is None:
            d = ngay_ngan(gio_o, nam, thang_truoc)
        if d is not None:
            nam, thang_truoc = d.year, d.month
        t = gio_cua(gio_o)
        ngay_dong.append(d)
        if kg:
            a, b, thu = kg
            if t is not None and not (a <= t <= b - 60):
                loi[i].append(f'giờ đăng {hhmm(t)} ngoài giờ trả lời tin của hồ sơ ({o["gio_tra_loi"]}) — '
                              f'đăng trong {hhmm(a)}–{hhmm(b - 60)} để còn ≥ 1 tiếng trả lời')
            if d is not None and d.weekday() not in thu:
                loi[i].append(f'ngày đăng {d.strftime("%d/%m")} ({TEN_THU[d.weekday()]}) tiệm không trả lời tin ({o["gio_tra_loi"]})')
        if mua:
            o_dong = ' '.join(r.values())
            chu = (o_dong + '\n' + chu_tep(goc, r, p_kh)).lower()
            for ten, thang in mua.items():
                if not re.search(r'(?<!\w)' + re.escape(ten) + r'(?!\w)', chu):
                    continue
                if re.search(r'mùa\s*:', o_dong, re.I):
                    continue
                if thang is None:
                    loi[i].append(f'bài nhắc "{ten}" (hàng theo mùa) mà hồ sơ chưa ghi tháng ở ô mua_vu — '
                                  f'ghi `mùa: …` vào dòng lịch (vd `mùa: hồ sơ chưa ghi — chủ duyệt`) hoặc đổi bài')
                elif d is not None and d.month not in thang:
                    loi[i].append(f'bài nhắc "{ten}" đăng tháng {d.month}, ngoài mùa ở hồ sơ (mua_vu: tháng '
                                  f'{",".join(map(str, sorted(thang)))}) — dời ngày, hoặc ghi `mùa: chuyện cũ, không chào bán`')
    if nh:
        lo, hi = nh
        ds = [(d, i) for i, d in enumerate(ngay_dong)
              if d is not None and 'youtube' not in tim(rows[i], 'kênh').lower()]
        if ds:
            # tuần lịch Thứ Hai–Chủ Nhật (ISO), không phải khung 7 ngày từ bài đầu
            def thu2(d):
                return d - datetime.timedelta(days=d.weekday())
            m0 = thu2(min(d for d, _ in ds))
            tuan = {}
            for d, i in ds:
                tuan.setdefault((thu2(d) - m0).days // 7, []).append(i)
            def ten_tuan(k):
                a = m0 + datetime.timedelta(days=7 * k)
                return f'tuần {a.strftime("%d/%m")}–{(a + datetime.timedelta(days=6)).strftime("%d/%m")}'
            for k in sorted(tuan):
                if len(tuan[k]) > hi:
                    chung.append(f'{ten_tuan(k)} có {len(tuan[k])} bài, hồ sơ nhip_dang "{o["nhip_dang"]}" — tối đa {hi}')
            for k in range(max(tuan) + 1):
                if k not in tuan:
                    chung.append(f'{ten_tuan(k)} trống giữa lịch (nhip_dang "{o["nhip_dang"]}")')
    return loi, chung


def main(p, p_hs=None):
    try:
        s = open(p, encoding='utf-8').read()
    except Exception as e:
        print('KHÔNG ĐỌC ĐƯỢC', p, e); return 2
    b2 = bang(s, '2.'); b3 = bang(s, '3.')
    if b3 is None or b2 is None:
        print('KHÔNG THẤY mục 2 hoặc mục 3 theo khuôn'); return 2
    truot = 0; tong = 0
    p_hs = p_hs or tim_ho_so(p)
    o = {}
    if p_hs:
        try:
            o = doc_ho_so(p_hs)
        except Exception as e:
            print('KHÔNG ĐỌC ĐƯỢC hồ sơ', p_hs, e); return 2
        goc = os.path.dirname(os.path.abspath(p_hs))
        print('Đối lịch với hồ sơ:', p_hs)
    else:
        goc = None
        print('(không thấy HO-SO-DOANH-NGHIEP.md — bỏ qua phép đối giờ trả lời / nhịp / mùa)')
    loi_hs, loi_chung = doi_ho_so(b3[1], o, goc, p) if o else ({}, [])
    for i, r in enumerate(b2[1], 1):
        tong += 1; loi = []
        kiem_can_cu(tim(r, 'căn cứ'), loi)
        if not re.search(r'\d', tim(r, 'ngưỡng')):
            loi.append('ngưỡng không có số')
        print(('TRƯỢT' if loi else 'ĐẠT ').ljust(6), f'câu hỏi #{i}', '· '.join(loi))
        truot += bool(loi)
    for j, r in enumerate(b3[1]):
        tong += 1; loi = list(loi_hs.get(j, []))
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
    for l in loi_chung:
        tong += 1; truot += 1
        print('TRƯỢT ', 'lịch', l)
    print(f'--- {tong} dòng · {truot} trượt')
    if tong == 0:
        print('KHÔNG CÓ DÒNG NÀO'); return 2
    return 1 if truot else 0

if __name__ == '__main__':
    a = sys.argv[1:]
    hs = None
    if '--ho-so' in a:
        k = a.index('--ho-so')
        if k + 1 >= len(a):
            print(__doc__); sys.exit(2)
        hs = a[k + 1]; del a[k:k + 2]
    if len(a) != 1:
        print(__doc__); sys.exit(2)
    sys.exit(main(a[0], hs))

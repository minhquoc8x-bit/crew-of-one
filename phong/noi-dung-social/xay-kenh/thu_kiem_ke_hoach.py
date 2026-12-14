# -*- coding: utf-8 -*-
"""Ca thử kiem_ke_hoach.py — phần đối lịch với hồ sơ (vòng 6, lỗi #8: giờ 19:00, nhịp, mùa).
Chạy: py -B thu_kiem_ke_hoach.py   (mã 0 = mọi ca đạt)"""
import io, os, sys, tempfile, contextlib
import sys as _sys_utf8  # (vòng 8 · BH24 B2) mở Claude Code không qua MO.bat ⇒ cửa sổ cp1252 ⇒ in tiếng Việt chết
for _s in (_sys_utf8.stdout, _sys_utf8.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_ke_hoach as K

DAU = '''# KẾ HOẠCH
## 2. Câu hỏi
| # | Câu hỏi | So cái gì với cái gì | Thước + ngưỡng | Căn cứ vì sao hỏi |
|---|---|---|---|---|
| 1 | Bài chuyện có kéo tin nhắn? | fb-1 với fb-2 | tin nhắn ≥ 2 | K: hồ sơ chuyen_1 |
## 3. Danh sách bài
| Mã | Kênh | Giờ đăng (căn cứ) | Dạng / tệp | Đề cho người làm | CĂN CỨ | Thước + ngưỡng | Tiêu đề / caption | Hashtag | Nhãn | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
'''

def dong(ma, ngay, gio, de='khách quen', kenh='Facebook Page', can_cu='K: hồ sơ chuyen_1'):
    return f'| {ma} | {kenh} | {ngay} {gio} (A: chưa đủ mẫu) | bài chữ | {de} | {can_cu} | tin nhắn ≥ 2 | Tiêu đề | không | không cần | kế hoạch |\n'

HS = '''- thuong_hieu: Vườn Thử
- san_pham_dich_vu: bưởi da xanh · chôm chôm theo mùa
- nhip_dang: 3 bài một tuần
- gio_tra_loi: {gio}
- mua_vu: {mua}
'''

def chay(bang, gio='7h–19h mỗi ngày', mua='chưa có', co_ho_so=True):
    d = tempfile.mkdtemp()
    ra = os.path.join(d, 'dieu-phoi', 'giao-viec', 'X-7-noi-dung-social', 'ra')
    os.makedirs(ra)
    if co_ho_so:
        open(os.path.join(d, 'HO-SO-DOANH-NGHIEP.md'), 'w', encoding='utf-8').write(HS.format(gio=gio, mua=mua))
    p = os.path.join(ra, 'KE-HOACH.md')
    open(p, 'w', encoding='utf-8').write(DAU + bang)
    f = io.StringIO()
    with contextlib.redirect_stdout(f):
        ma = K.main(p)
    return ma, f.getvalue()

DUNG = (dong('fb-1', '14/12/2026', '09:00') + dong('fb-2', '16/12/2026', '10:30')
        + dong('fb-3', '18/12/2026', '17:00') + dong('fb-4', '21/12/2026', '08:00'))
ca = []
def thu(ten, dk):
    ca.append((ten, bool(dk)))

m, o = chay(DUNG); thu('lịch đúng giờ, đúng nhịp ⇒ ĐẠT', m == 0)
m, o = chay(DUNG.replace('17:00', '19:00')); thu('19:00 với giờ trả lời 7h–19h ⇒ TRƯỢT', m == 1 and 'ngoài giờ trả lời' in o)
m, o = chay(DUNG.replace('17:00', '18:30')); thu('18:30 còn nửa tiếng ⇒ TRƯỢT', m == 1 and 'ngoài giờ trả lời' in o)
m, o = chay(DUNG.replace('17:00', '06:30')); thu('6:30 trước giờ mở ⇒ TRƯỢT', m == 1)
m, o = chay(DUNG, gio='17h–21h thứ Hai tới thứ Sáu')
thu('giờ sáng với lớp tối 17h–21h ⇒ TRƯỢT', m == 1 and 'ngoài giờ trả lời' in o)
b = dong('fb-1', '14/12/2026', '17:30') + dong('fb-2', '19/12/2026', '18:00')
m, o = chay(b, gio='17h–21h thứ Hai tới thứ Sáu'); thu('ngày 19/12/2026 Thứ Bảy, lớp nghỉ ⇒ TRƯỢT', m == 1 and 'Thứ Bảy' in o)
m, o = chay(b, gio='17h–21h thứ 2 tới thứ 7'); thu('"thứ 2 tới thứ 7" đọc được ⇒ ĐẠT', m == 0)
m, o = chay(DUNG, gio='chưa có'); thu('hồ sơ chưa có giờ trả lời ⇒ bỏ qua phép đối giờ', m == 0)
nhieu = DUNG + dong('fb-5', '15/12/2026', '09:00')
m, o = chay(nhieu); thu('một tuần lịch có 4 bài với nhịp 3 ⇒ TRƯỢT', m == 1 and 'tối đa 3' in o)
m, o = chay(nhieu.replace('| fb-5 | Facebook Page', '| yt-1 | YouTube')); thu('video YouTube không tính vào nhịp Page ⇒ ĐẠT', m == 0)
tr = dong('fb-1', '01/12/2026', '09:00') + dong('fb-2', '20/12/2026', '09:00')
m, o = chay(tr); thu('tuần trống giữa lịch ⇒ TRƯỢT', m == 1 and 'trống' in o)
cc = DUNG + dong('fb-5', '23/12/2026', '09:00', de='khách đặt chôm chôm')
m, o = chay(cc); thu('chôm chôm (theo mùa) mà hồ sơ chưa ghi tháng ⇒ TRƯỢT', m == 1 and 'chôm chôm' in o)
m, o = chay(cc.replace('khách đặt chôm chôm', 'khách đặt chôm chôm · mùa: hồ sơ chưa ghi — chủ duyệt'))
thu('… có ghi "mùa:" ⇒ ĐẠT', m == 0)
m, o = chay(cc, mua='chôm chôm tháng 5–8'); thu('chôm chôm đăng tháng 12, mùa tháng 5–8 ⇒ TRƯỢT', m == 1 and 'ngoài mùa' in o)
m, o = chay(cc.replace('23/12/2026', '23/06/2027').replace('21/12/2026', '21/06/2027').replace('18/12/2026', '18/06/2027').replace('16/12/2026', '16/06/2027').replace('14/12/2026', '14/06/2027'), mua='chôm chôm tháng 5–8')
thu('chôm chôm đăng tháng 6, trong mùa ⇒ ĐẠT', m == 0)
m, o = chay(cc, mua='chôm chôm tháng 11–2'); thu('mùa vắt qua năm (tháng 11–2) ⇒ tháng 12 ĐẠT', m == 0)
m, o = chay(DUNG.replace('17:00', '19:00'), co_ho_so=False); thu('không thấy hồ sơ ⇒ như cũ, không đối giờ', m == 0 and 'bỏ qua' in o)
# tuần tính theo lịch Thứ Hai–Chủ Nhật: Thứ 5, 6, 7 rồi Thứ 2, 3, 4 là hai tuần 3 bài
ls = ''.join(dong(f'fb-{k}', f'{n}/12/2026', '09:00') for k, n in enumerate([17, 18, 19, 21, 22, 23], 1))
m, o = chay(ls); thu('Thứ 5–7 rồi Thứ 2–4 là hai tuần lịch, mỗi tuần 3 bài ⇒ ĐẠT', m == 0)
# tên tệp trần (`bai-fb-5.md`) nằm ở ra/ của phiếu khác cùng mã: vẫn đọc thân bài để soi mùa
def chay_tep(bang, than, mua='chưa có'):
    d = tempfile.mkdtemp()
    gv = os.path.join(d, 'dieu-phoi', 'giao-viec')
    ra = os.path.join(gv, 'X-7-noi-dung-social', 'ra'); os.makedirs(ra)
    ra5 = os.path.join(gv, 'X-5-bai-fb', 'ra'); os.makedirs(ra5)
    open(os.path.join(d, 'HO-SO-DOANH-NGHIEP.md'), 'w', encoding='utf-8').write(HS.format(gio='6h–20h mỗi ngày', mua=mua))
    open(os.path.join(ra5, 'bai-fb-5.md'), 'w', encoding='utf-8').write(than)
    p = os.path.join(ra, 'KE-HOACH.md')
    open(p, 'w', encoding='utf-8').write(DAU + bang)
    f = io.StringIO()
    with contextlib.redirect_stdout(f):
        ma = K.main(p)
    return ma, f.getvalue()
bt = DUNG.replace('| bài chữ |', '| bài / `bai-fb-5.md` |', 1)
m, o = chay_tep(bt, 'Vườn vừa hái chôm chôm, ai đặt nhắn vườn.')
thu('tên tệp trần, thân bài nhắc chôm chôm mà hồ sơ chưa ghi tháng ⇒ TRƯỢT', m == 1 and 'chôm chôm' in o)
m, o = chay_tep(bt, 'Bưởi da xanh vườn nhà, vỏ mỏng.')
thu('tên tệp trần, thân bài không nhắc hàng theo mùa ⇒ ĐẠT', m == 0)
thu('đọc "8h30–20h, thứ 2 tới thứ 7"', K.khung_gio('8h30–20h, thứ 2 tới thứ 7') == (510, 1200, set(range(6))))
thu('đọc nhịp "2–3 bài một tuần"', K.nhip('2–3 bài một tuần') == (2, 3))

dat = sum(1 for _, x in ca if x)
for ten, x in ca:
    print('ĐẠT ' if x else 'HỎNG', ten)
print(f'--- {dat}/{len(ca)} ca đạt')
sys.exit(0 if dat == len(ca) else 1)

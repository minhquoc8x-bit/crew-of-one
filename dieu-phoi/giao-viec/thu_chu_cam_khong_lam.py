# -*- coding: utf-8 -*-
"""Phép thử (vòng 14 · BH27 G-E): chữ cấm ngành nằm trong NGUYÊN VĂN một mục ô khong_lam (lời từ chối của chủ) không bị chặn.
Trước: hồ sơ ví dụ gốm có `khong_lam: không bán đồ gốm giả cổ gọi là cổ vật` và `chu_cam_nganh: … cổ vật …` ⇒ phòng Web phải
ghi đúng ô khong_lam (--co) mà --cam chặn ⇒ chặng web không thể ĐẠT. Nay: chỗ khớp nằm trọn trong mục khong_lam mở bằng chữ
phủ định ⇒ 'xem' (người duyệt đọc), không 'cam'. Viết khác đi / bỏ chữ phủ định ⇒ vẫn chặn.
Chạy: py -B dieu-phoi/giao-viec/thu_chu_cam_khong_lam.py"""
import os
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kiem_phieu as KP  # noqa: E402

ok, loi = 0, []


def thu(ten, dk):
    global ok
    if dk:
        ok += 1
    else:
        loi.append(ten)


HS = os.path.join(GOC, "vi-du-ho-so", "ho-so-gom-nha-dat.md")
o = KP.doc_ho_so(HS)
kl = KP.khong_lam_ho_so(o)
cam = KP.ds_o(o.get("chu_cam_nganh"))
thu("hồ sơ ví dụ gốm còn đúng dạng lỗi BH27 (khong_lam có 'cổ vật', chu_cam_nganh cấm 'cổ vật')",
    any("cổ vật" in x for x in kl) and "cổ vật" in cam)
muc = next(x for x in kl if "cổ vật" in x)
for ten, van, mong in [
        ("ghi nguyên văn mục khong_lam ⇒ không chặn", "Nhà Đất %s." % muc, "xem"),
        ("mục khong_lam viết hoa đầu câu ⇒ không chặn", muc[:1].upper() + muc[1:] + ".", "xem"),
        ("bỏ chữ 'không' ⇒ chặn", "Nhà Đất " + muc.replace("không ", "", 1) + ".", "cam"),
        ("'cổ vật' ở câu khác ⇒ chặn", "Nhà Đất %s. Bình men tro này là cổ vật." % muc, "cam"),
        ("viết khác mục khong_lam (chèn chữ) ⇒ chặn", "Nhà Đất không bán đồ gốm giả cổ, bình này là cổ vật.", "cam"),
        ("không có chữ cấm ⇒ None", "Nhà Đất không gửi hàng ra nước ngoài.", None)]:
    thu(ten, KP.phan_loai_chu_cam(van, "cổ vật", kl) == mong)

print("thu_chu_cam_khong_lam: %d/%d" % (ok, ok + len(loi)))
for x in loi:
    print("  SAI:", x)
sys.exit(1 if loi else 0)

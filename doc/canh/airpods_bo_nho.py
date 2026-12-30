# -*- coding: utf-8 -*-
"""Cảnh vẽ bằng code của reel airpods-pro-3-day-bo-nho (30/12/2026). HAI cảnh dạng chung (không logo, không vẽ lại giao diện iOS,
không vẽ sản phẩm của hãng nào: điện thoại và tai nghe chỉ là nét đơn giản).

  ap_so_dai   hai dòng số phiên bản: "tai nghe đang chạy 9.1.47.0" rồi "danh mục cập nhật ghi" với số 3431000029700000
              (16 chữ số) NHẤP NHÁY màu hổ phách, nhãn "16 chữ số" (điều kiện 4 của de-tai.md)
  ap_vong_tai vòng tải lặp: đám mây, mũi tên tải xuống điện thoại, mũi tên sang tai nghe bị bật lại có dấu X đỏ, mỗi vòng thêm
              một khối "18 MB" chồng lên cạnh điện thoại, bộ đếm tới 8 (điều kiện 10 của de-tai.md)

Số lấy từ research.md (N1: Apple Developer Forums thread 865782; N2: MacRumors 28/12/2026). Chữ trong dải y 420-1250 (phụ đề ở y ~1330-1490).
CHỖ ĐẶT: tệp này nằm trong thư mục reel vì phiên viết chỉ được sửa thư mục reel. Trên máy, chép thành doc/canh/airpods_bo_nho.py
(mockup.py chỉ nạp doc/canh/*.py) rồi mới chạy tai_nguyen.py --tat-ca. mockup.py exec tệp này trong không gian tên của nó
(dùng thẳng scene, text, font, ease, easeio, seg, W, H, Image, ImageDraw, math).
"""


def _ap_nen(t):
    """Nền chuyển sắc xanh than, hai vệt sáng mềm trôi chậm (khung không đứng yên)."""
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W].astype('float32')
    top, bot = np.array([30, 41, 59], 'float32'), np.array([15, 23, 42], 'float32')
    base = top + (bot - top) * (yy / H)[..., None]
    for cx, cy, a in ((-140 + 260 * t, 380, 30), (1220 - 240 * t, 1500, 24)):
        base = base + (a * np.exp(-(((xx - cx) / 430.0) ** 2 + ((yy - cy) / 430.0) ** 2)))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype('uint8'))


_AP_TRANG = (241, 245, 249)
_AP_MO = (148, 163, 184)
_AP_HO = (251, 191, 36)
_AP_DO = (248, 113, 113)
_AP_XANH = (56, 189, 248)


@scene('ap_so_dai', 4.4)
def ap_so_dai(t, dur):
    """Số phiên bản: tai nghe chạy 9.1.47.0; danh mục ghi số 16 chữ số nhấp nháy."""
    img = _ap_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Số phiên bản', 540, 470, 72, _AP_TRANG + (255,), 'ExtraBold')
    a = seg(t, 0.15, 0.4)
    if a > 0:
        text(d, 'tai nghe đang chạy', 540, 610, 44, _AP_MO + (int(255 * a),), 'SemiBold')
        d.rounded_rectangle((250, 660, 830, 780), 30, fill=(30, 41, 59, int(255 * a)), outline=_AP_XANH + (int(255 * a),), width=4)
        text(d, '9.1.47.0', 540, 720, 76, _AP_XANH + (int(255 * a),), 'ExtraBold')
    b = seg(t, 1.1, 0.4)
    if b > 0:
        text(d, 'danh mục cập nhật ghi', 540, 870, 44, _AP_MO + (int(255 * b),), 'SemiBold')
        # nhấp nháy: sáng tối theo nhịp khoảng 2,5 lần mỗi giây sau khi hiện
        nhay = 0.55 + 0.45 * math.cos(2 * math.pi * 2.5 * max(0.0, t - 1.5)) if t > 1.5 else 1.0
        al = int(255 * b * nhay)
        d.rounded_rectangle((60, 920, 1020, 1060), 30, fill=(69, 26, 3, int(220 * b)), outline=_AP_HO + (al,), width=5)
        so = '3431000029700000'
        f = font(78, 'ExtraBold')
        while f.getlength(so) > 900:
            f = font(f.size - 2, 'ExtraBold')
        d.text((540, 990), so, font=f, fill=_AP_HO + (al,), anchor='mm')
    c = seg(t, 2.1, 0.35)
    if c > 0:
        pop = 1 + 0.12 * math.sin(clamp((t - 2.1) / 0.5) * math.pi)
        w = 520 * pop
        d.rounded_rectangle((540 - w / 2, 1120, 540 + w / 2, 1220), 50, fill=_AP_HO + (int(255 * c),))
        text(d, '16 chữ số', 540, 1170, int(54 * pop), (24, 18, 6, int(255 * c)), 'ExtraBold')
    return img


def _ap_may(d, x, y, a=255):
    """Điện thoại nét đơn giản (không dáng máy của hãng nào), tâm (x, y)."""
    d.rounded_rectangle((x - 95, y - 175, x + 95, y + 175), 30, outline=(203, 213, 225, a), width=8, fill=(15, 23, 42, a))
    d.rounded_rectangle((x - 25, y - 160, x + 25, y - 150), 5, fill=(71, 85, 105, a))


def _ap_tai(d, x, y, a=255):
    """Một tai nghe nét đơn giản: đầu tròn và cuống ngắn."""
    d.ellipse((x - 42, y - 42, x + 42, y + 42), outline=(226, 232, 240, a), width=8)
    d.rounded_rectangle((x - 12, y + 30, x + 12, y + 120), 12, outline=(226, 232, 240, a), width=8)


def _ap_may_mua(d, x, y, a=255):
    """Đám mây nét đơn giản."""
    col = (148, 163, 184, a)
    for cx, cy, r in ((x - 70, y + 10, 55), (x, y - 25, 75), (x + 75, y + 10, 55)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.rounded_rectangle((x - 125, y + 5, x + 130, y + 65), 30, fill=col)


@scene('ap_vong_tai', 3.4)
def ap_vong_tai(t, dur):
    """Vòng tải lặp: mây -> điện thoại -> tai nghe bật lại X; mỗi vòng thêm một khối 18 MB, đếm tới 8."""
    img = _ap_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Mỗi lần kết nối', 540, 455, 62, _AP_TRANG + (255,), 'ExtraBold')
    mx, my = 430, 620          # mây
    px, py = 430, 1010         # điện thoại
    ex, ey = 860, 980          # tai nghe
    _ap_may_mua(d, mx, my)
    _ap_may(d, px, py)
    _ap_tai(d, ex, ey - 40)
    n_vong = 8
    vong = (dur * 0.92) / n_vong
    k = min(n_vong, int(t / vong) + 1)          # vòng đang chạy (1..8)
    u = (t % vong) / vong if t < vong * n_vong else 1.0
    # mũi tên tải xuống từ mây tới điện thoại (nửa đầu vòng)
    a1 = clamp(u / 0.45)
    if u < 1.0:
        yb = my + 75 + (py - 190 - (my + 75)) * a1
        d.line([(mx, my + 75), (mx, yb)], fill=_AP_XANH + (255,), width=14)
        d.polygon([(mx - 26, yb - 10), (mx + 26, yb - 10), (mx, yb + 22)], fill=_AP_XANH + (255,))
    # mũi tên sang tai nghe rồi dấu X đỏ (nửa sau vòng)
    if u >= 0.45:
        a2 = clamp((u - 0.45) / 0.3)
        xb = px + 115 + (ex - 70 - (px + 115)) * a2
        d.line([(px + 115, py - 40), (xb, py - 40)], fill=_AP_HO + (255,), width=12)
        if u >= 0.75:
            s = 1 + 0.25 * math.sin(clamp((u - 0.75) / 0.25) * math.pi)
            r = 44 * s
            d.ellipse((ex - r - 6, ey - 150 - r, ex + r - 6, ey - 150 + r), fill=_AP_DO + (255,))
            d.line([(ex - 6 - r * 0.45, ey - 150 - r * 0.45), (ex - 6 + r * 0.45, ey - 150 + r * 0.45)], fill=(255, 255, 255, 255), width=10)
            d.line([(ex - 6 - r * 0.45, ey - 150 + r * 0.45), (ex - 6 + r * 0.45, ey - 150 - r * 0.45)], fill=(255, 255, 255, 255), width=10)
            text(d, 'từ chối', ex - 6, ey + 120, 40, _AP_DO + (255,), 'ExtraBold')
    # các khối 18 MB chồng lên cạnh điện thoại (không bị xóa): số khối = số vòng đã xong (+ khối đang rơi)
    xong = min(n_vong, int(t / vong) + (1 if u >= 0.9 else 0))
    for i in range(xong):
        y0 = 1215 - i * 46
        d.rounded_rectangle((70, y0 - 40, 240, y0), 8, fill=(245, 158, 11, 255), outline=(120, 53, 15, 255), width=3)
        text(d, '18 MB', 155, y0 - 20, 26, (24, 18, 6, 255), 'ExtraBold')
    text(d, 'bản sao thứ %d' % k, 760, 1215, 44, _AP_HO + (255,), 'ExtraBold')
    return img

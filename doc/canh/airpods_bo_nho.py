# -*- coding: utf-8 -*-
"""Cảnh vẽ bằng code của reel airpods-pro-3-day-bo-nho (30/12/2026, sửa theo duyệt vòng 1). BỐN cảnh dạng chung (không logo, không vẽ lại
giao diện iOS, không vẽ sản phẩm của hãng nào: điện thoại và tai nghe chỉ là nét đơn giản).

  ap_so_dai   hai dòng số phiên bản: "tai nghe đang chạy 9.1.47.0" rồi "danh sách Apple đưa lên mạng ghi" 91.3431000029700000
              ("91." màu đỏ, phần sau 16 chữ số NHẤP NHÁY màu hổ phách), ngoặc và nhãn "16 chữ số" chỉ vào phần sau
              (điều kiện 4 của de-tai.md)
  ap_so_lon   so phần đầu: "danh sách ghi" 91 > "tai nghe đang chạy" 9 (9.1.47.0), nhãn "lớn hơn bản đang chạy" rồi
              "iPhone tưởng có bản mới"
  ap_vong_tai vòng lặp: mây tải MỘT lần (vòng 1), từ vòng 2 điện thoại tự chép lại bản sao, mũi tên sang tai nghe bị bật lại có dấu
              X đỏ, mỗi vòng thêm một khối "18 MB" chồng lên cạnh điện thoại, bộ đếm tới 8 (điều kiện 10 của de-tai.md)
  ap_buoc_bt  các bước Cài đặt → Bluetooth → chữ i cạnh tên tai nghe → Quên thiết bị này, nền tối viền hổ phách (khác màu s_duong)

Số lấy từ research.md (N1: Apple Developer Forums thread 865782; N2: MacRumors 28/12/2026; N4: trang hỗ trợ Apple). Chữ trong dải
y 560-1250 cho hai cảnh nằm dưới chữ to của beat (y 376-461), phụ đề ở y ~1330-1490.
CHỖ ĐẶT: bản chính nằm trong thư mục reel; bản chép giống hệt ở doc/canh/airpods_bo_nho.py (mockup.py chỉ nạp doc/canh/*.py).
Sửa bản nào thì chép sang bản kia. mockup.py exec tệp này trong không gian tên của nó
(dùng thẳng scene, text, font, seg, clamp, W, H, Image, ImageDraw, math). Thời lượng trong @scene bằng "giay" trong tai-nguyen.json
để mốc giây trong hàm là giây thật.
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


@scene('ap_so_dai', 4.8)
def ap_so_dai(t, dur):
    """Số phiên bản: tai nghe đang chạy 9.1.47.0; danh sách Apple đưa lên mạng ghi 91.3431000029700000 (phần sau 16 chữ số
    nhấp nháy), ngoặc và nhãn "16 chữ số" chỉ vào phần sau ("lớn hơn" là cảnh sau, ap_so_lon). KHÔNG có dòng tiêu đề riêng: chữ to của beat
    (y 376-461) nằm trên cùng, nên mọi chữ ở đây đặt từ y 590 trở xuống (không đè nhau). Mốc giây theo lời câu 3
    ("ghi sai" khoảng 1,8 giây, "mười sáu chữ số" khoảng 3,3)."""
    img = _ap_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    a = seg(t, 0.2, 0.4)
    if a > 0:
        text(d, 'tai nghe đang chạy', 540, 600, 44, _AP_MO + (int(255 * a),), 'SemiBold')
        d.rounded_rectangle((250, 645, 830, 765), 30, fill=(30, 41, 59, int(255 * a)), outline=_AP_XANH + (int(255 * a),), width=4)
        text(d, '9.1.47.0', 540, 705, 76, _AP_XANH + (int(255 * a),), 'ExtraBold')
    b = seg(t, 1.7, 0.4)
    if b > 0:
        text(d, 'danh sách Apple đưa lên mạng ghi', 540, 850, 42, _AP_MO + (int(255 * b),), 'SemiBold')
        # nhấp nháy phần sau (16 chữ số): sáng tối khoảng 2,5 lần mỗi giây sau khi hiện
        nhay = 0.55 + 0.45 * math.cos(2 * math.pi * 2.5 * (t - 2.1)) if t > 2.1 else 1.0
        d.rounded_rectangle((50, 895, 1030, 1035), 30, fill=(69, 26, 3, int(220 * b)), outline=_AP_HO + (int(255 * b),), width=5)
        dau, sau = '91.', '3431000029700000'
        f = font(76, 'ExtraBold')
        while f.getlength(dau + sau) > 920:
            f = font(f.size - 2, 'ExtraBold')
        w1, w2 = f.getlength(dau), f.getlength(sau)
        x0 = 540 - (w1 + w2) / 2
        d.text((x0, 965), dau, font=f, fill=_AP_DO + (int(255 * b),), anchor='lm')
        d.text((x0 + w1, 965), sau, font=f, fill=_AP_HO + (int(255 * b * nhay),), anchor='lm')
        c = seg(t, 3.1, 0.35)
        if c > 0:
            xs0, xs1 = x0 + w1, x0 + w1 + w2
            d.line([(xs0, 1050), (xs0, 1064), (xs1, 1064), (xs1, 1050)], fill=_AP_HO + (int(255 * c),), width=5)
            pop = 1 + 0.12 * math.sin(clamp((t - 3.1) / 0.5) * math.pi)
            text(d, '16 chữ số', (xs0 + xs1) / 2, 1104, int(44 * pop), _AP_HO + (int(255 * c),), 'ExtraBold')
    return img


@scene('ap_so_lon', 2.0)
def ap_so_lon(t, dur):
    """So hai phần đầu: danh sách ghi 91, tai nghe đang chạy 9 (9.1.47.0): 91 lớn hơn, nên iPhone tưởng luôn có bản mới.
    Không dòng tiêu đề riêng (chữ to của beat ở trên); chữ từ y 600 trở xuống."""
    img = _ap_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    a = seg(t, 0.0, 0.3)
    text(d, 'danh sách ghi', 290, 620, 40, _AP_MO + (int(255 * a),), 'SemiBold')
    text(d, 'tai nghe đang chạy', 790, 620, 40, _AP_MO + (int(255 * a),), 'SemiBold')
    pop = 1 + 0.08 * math.sin(clamp(t / 0.6) * math.pi)
    d.rounded_rectangle((110, 670, 470, 900), 36, fill=(69, 26, 3, int(230 * a)), outline=_AP_HO + (int(255 * a),), width=6)
    text(d, '91', 290, 785, int(150 * pop), _AP_HO + (int(255 * a),), 'ExtraBold')
    d.rounded_rectangle((610, 670, 970, 900), 36, fill=(30, 41, 59, int(240 * a)), outline=_AP_XANH + (int(255 * a),), width=5)
    text(d, '9', 790, 760, 120, _AP_XANH + (int(255 * a),), 'ExtraBold')
    text(d, '(9.1.47.0)', 790, 860, 36, _AP_XANH + (int(255 * a),), 'SemiBold')
    b = seg(t, 0.25, 0.3)
    if b > 0:
        text(d, '>', 540, 780, int(140 * (0.8 + 0.2 * b)), _AP_TRANG + (int(255 * b),), 'ExtraBold')
    c = seg(t, 0.55, 0.35)
    if c > 0:
        pc = 1 + 0.12 * math.sin(clamp((t - 0.55) / 0.5) * math.pi)
        w = 760 * pc
        d.rounded_rectangle((540 - w / 2, 1000, 540 + w / 2, 1100), 50, fill=_AP_HO + (int(255 * c),))
        text(d, 'lớn hơn bản đang chạy', 540, 1050, int(50 * pc), (24, 18, 6, int(255 * c)), 'ExtraBold')
    e = seg(t, 1.0, 0.35)
    if e > 0:
        text(d, 'iPhone tưởng có bản mới', 540, 1180, 46, _AP_TRANG + (int(255 * e),), 'ExtraBold')
    return img


def _ap_may(d, x, y, a=255):
    """Điện thoại nét đơn giản (không dáng máy của hãng nào), tâm (x, y)."""
    d.rounded_rectangle((x - 95, y - 175, x + 95, y + 175), 30, outline=(203, 213, 225, a), width=8, fill=(15, 23, 42, a))
    d.rounded_rectangle((x - 25, y - 160, x + 25, y - 150), 5, fill=(71, 85, 105, a))


def _ap_tai(d, x, y, a=255):
    """Một tai nghe nét đơn giản: đầu tròn và cuống ngắn."""
    d.ellipse((x - 42, y - 42, x + 42, y + 42), outline=(226, 232, 240, a), width=8)
    d.rounded_rectangle((x - 12, y + 30, x + 12, y + 120), 12, outline=(226, 232, 240, a), width=8)


def _ap_may_mua(d, x, y, col=(148, 163, 184, 255)):
    """Đám mây nét đơn giản (màu đặc: không chồng mờ các hình tròn)."""
    for cx, cy, r in ((x - 70, y + 10, 55), (x, y - 25, 75), (x + 75, y + 10, 55)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.rounded_rectangle((x - 125, y + 5, x + 130, y + 65), 30, fill=col)


@scene('ap_vong_tai', 4.8)
def ap_vong_tai(t, dur):
    """Vòng lặp: mây tải bản cập nhật xuống điện thoại MỘT lần (vòng 1); từ vòng 2 điện thoại tự chép lại bản sao (vòng sáng quanh
    máy, không mũi tên từ mây), mũi tên sang tai nghe bị bật lại X "từ chối", mỗi vòng thêm một khối "18 MB", đếm tới 8.
    KHÔNG có dòng tiêu đề riêng (chữ to của beat ở y 376-461): mây bắt đầu từ y khoảng 560."""
    img = _ap_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    mx, my = 430, 660          # mây
    px, py = 430, 1030         # điện thoại
    ex, ey = 860, 1010         # tai nghe
    n_vong = 8
    vong = (dur * 0.92) / n_vong
    k = min(n_vong, int(t / vong) + 1)          # vòng đang chạy (1..8)
    u = (t % vong) / vong if t < vong * n_vong else 1.0
    _ap_may_mua(d, mx, my, (148, 163, 184, 255) if k == 1 else (71, 85, 105, 255))   # sau vòng 1 mây tối đi: không tải lại
    if k > 1:
        text(d, 'tải 1 lần', mx, my + 110, 36, _AP_MO + (255,), 'SemiBold')
    _ap_may(d, px, py)
    _ap_tai(d, ex, ey - 40)
    a1 = clamp(u / 0.45)
    if u < 1.0 and k == 1:
        # vòng 1: mũi tên tải từ mây xuống điện thoại
        yb = my + 75 + (py - 190 - (my + 75)) * a1
        d.line([(mx, my + 75), (mx, yb)], fill=_AP_XANH + (255,), width=14)
        d.polygon([(mx - 26, yb - 10), (mx + 26, yb - 10), (mx, yb + 22)], fill=_AP_XANH + (255,))
    elif u < 0.45:
        # vòng 2 trở đi: điện thoại tự chép lại bản sao (vòng sáng nở quanh máy)
        r = 110 + 50 * a1
        d.rounded_rectangle((px - r * 0.9, py - r * 1.25, px + r * 0.9, py + r * 1.25), 40,
                            outline=_AP_XANH + (int(200 * (1 - a1)),), width=8)
        text(d, 'chép lại', px, py + 205, 40, _AP_XANH + (int(255 * (1 - a1 * 0.5)),), 'ExtraBold')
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
    # các khối 18 MB chồng lên cạnh điện thoại (bản sao chất lại): số khối = số vòng đã xong
    xong = min(n_vong, int(t / vong) + (1 if u >= 0.9 else 0))
    for i in range(xong):
        y0 = 1235 - i * 46
        d.rounded_rectangle((70, y0 - 40, 240, y0), 8, fill=(245, 158, 11, 255), outline=(120, 53, 15, 255), width=3)
        text(d, '18 MB', 155, y0 - 20, 26, (24, 18, 6, 255), 'ExtraBold')
    text(d, 'bản sao thứ %d' % k, 760, 1235, 44, _AP_HO + (255,), 'ExtraBold')
    return img


@scene('ap_buoc_bt', 5.6)
def ap_buoc_bt(t, dur, buoc=('Cài đặt', 'Bluetooth', 'Chữ i cạnh tên tai nghe', 'Quên thiết bị này'),
               tieu_de='Nếu mục này tăng nhanh', moc=(0.5, 1.1, 1.7, 3.6)):
    """Các bước tạm ngắt tai nghe, KHÁC MÀU với s_duong (so_do_buoc nền sáng, viền xanh): nền xanh than, hộp tối viền hổ phách,
    bước đang đọc sáng hổ phách. Không chép giao diện iOS: chữ i vẽ trong vòng tròn đơn giản. Mốc `moc` theo lời câu 7
    tính từ "tạm vào" (Cài đặt khoảng 0,6 giây, Bluetooth 1,2, chữ i 1,8, Quên thiết bị này 3,9). Beat này (thẻ cuối) không có
    chữ to của beat nên tiêu đề đặt ở y 470."""
    img = _ap_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, tieu_de, 540, 470, 60, _AP_TRANG + (255,), 'ExtraBold')
    n = len(buoc)
    top, gap, bh = 580, 170, 120
    for i, b in enumerate(buoc):
        k = seg(t, moc[i], 0.4)
        if k <= 0:
            continue
        y = top + i * gap
        on = moc[i] <= t and (i == n - 1 or t < moc[i + 1])
        x0, x1 = 120 + (1 - k) * 60, W - 120 - (1 - k) * 60
        d.rounded_rectangle((x0, y, x1, y + bh), 30, fill=(30, 41, 59, int(240 * k)),
                            outline=(_AP_HO if on else (71, 85, 105)) + (int(255 * k),), width=8 if on else 4)
        d.ellipse((x0 + 24, y + bh / 2 - 32, x0 + 88, y + bh / 2 + 32), fill=(_AP_HO if on else (71, 85, 105)) + (int(255 * k),))
        text(d, str(i + 1), x0 + 56, y + bh / 2, 38, (24, 18, 6, int(255 * k)), 'ExtraBold')
        f = font(50, 'ExtraBold')
        while f.getlength(b) > x1 - x0 - 150:
            f = font(f.size - 2, 'ExtraBold')
        d.text((x0 + 116, y + bh / 2), b, font=f, fill=(_AP_HO if on else _AP_TRANG) + (int(255 * k),), anchor='lm')
        if i < n - 1:
            a = seg(t, moc[i + 1] - 0.3, 0.3)
            if a > 0:
                ya = y + bh + 6
                yb = ya + (gap - bh - 12) * a
                d.line([(W / 2, ya), (W / 2, yb)], fill=_AP_HO + (255,), width=10)
    return img

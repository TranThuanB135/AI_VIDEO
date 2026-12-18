# -*- coding: utf-8 -*-
"""Cảnh của reel gia-dien-thoai-1983 (19/12/2026): HAI cảnh vẽ bằng code, dạng chung (không logo, không hãng, không hình điện thoại thật).

  gia_hai_cot          hai cột cùng thang: điện thoại DynaTAC 3.995 USD và ô tô Yugo 3.990 USD, chênh đúng 5 USD
  gia_muoi_dien_thoai  một thanh dài "hơn 12.000 USD tiền hôm nay" lấp dần bằng mười hình điện thoại trơn, mỗi chiếc 1.199 USD

Số liệu: giá DynaTAC 3.995 USD (1984; Time, AP 2005); Yugo GV 3.990 USD (Time 9/9/1985); quy ra tiền hôm nay khoảng 12.400 USD
(CPI, Fed Minneapolis, đọc 19/12/2026; Wikipedia ghi 12.800); iPhone 18 Pro từ 1.199 USD (apple.com/shop, đọc 19/12/2026). Thang đúng tỉ lệ:
10 × 1.199 = 11.990 USD, nhỏ hơn thanh 12.400 USD một chút. Cả hai cảnh có nhãn "Hình minh họa". mockup.py exec file này.
"""


def _gd_ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


@scene('gia_hai_cot', 3.0)
def gia_hai_cot(t, dur):
    """Hai cột gần như bằng nhau (3.995 và 3.990 USD cùng thang từ 0); nhãn nhỏ "+5 USD" ở đầu cột trái."""
    img = Image.new('RGB', (W, H), (243, 246, 251))
    d = ImageDraw.Draw(img, 'RGBA')
    ink, mute = (15, 23, 42), (100, 116, 139)
    base, top = 1130, 520
    full = base - top
    d.line((120, base, W - 120, base), fill=(148, 163, 184, 255), width=4)
    cols = ((290, 'Điện thoại DynaTAC', '3.995 USD', 3995, (37, 99, 235)),
            (790, 'Ô tô Yugo (1985)', '3.990 USD', 3990, (234, 88, 12)))
    for i, (cx, name, val, v, col) in enumerate(cols):
        k = _gd_ease((t - 0.1 - i * 0.35) / 0.8)
        h = full * (v / 3995.0) * k
        d.rounded_rectangle((cx - 150, base - h, cx + 150, base), 14, fill=col + (255,))
        text(d, name, cx, base + 60, 42, ink, 'ExtraBold')
        if k > 0.5:
            a = int(255 * _gd_ease((k - 0.5) / 0.5))
            text(d, val, cx, base - h + 80, 46, (255, 255, 255, a), 'ExtraBold')
    k = _gd_ease((t - 1.6) / 0.5)
    if k > 0:
        a = int(255 * k)
        d.line((140, top, 440, top), fill=(220, 38, 38, a), width=4)
        text(d, '+5 USD', 290, top - 36, 44, (220, 38, 38, a), 'ExtraBold')
    return label(img)


@scene('gia_muoi_dien_thoai', 3.0)
def gia_muoi_dien_thoai(t, dur):
    """Thanh dài ≈ 12.400 USD (tiền hôm nay), mười hình điện thoại trơn 1.199 USD hiện lần lượt, còn một khoảng nhỏ."""
    img = Image.new('RGB', (W, H), (243, 246, 251))
    d = ImageDraw.Draw(img, 'RGBA')
    ink, mute, blue = (15, 23, 42), (100, 116, 139), (37, 99, 235)
    x0, x1, y0, y1 = 70, W - 70, 700, 1000
    d.rounded_rectangle((x0, y0, x1, y1), 28, fill=(226, 232, 240, 255), outline=(148, 163, 184, 255), width=4)
    text(d, 'Giá DynaTAC hôm nay: hơn 12.000 USD', W / 2, 600, 50, ink, 'ExtraBold')
    sc = (x1 - x0 - 24) / 12400.0                       # px mỗi USD, đúng thang
    pw = 1199 * sc
    for i in range(10):
        a = _gd_ease((t - 0.3 - i * 0.17) / 0.25)
        if a <= 0:
            continue
        px = x0 + 12 + i * pw
        d.rounded_rectangle((px + 4, y0 + 40, px + pw - 4, y1 - 40), 12, fill=blue + (int(255 * a),))
        d.rounded_rectangle((px + 12, y0 + 70, px + pw - 12, y1 - 70), 6, fill=(255, 255, 255, int(70 * a)))
    k = _gd_ease((t - 2.1) / 0.5)
    if k > 0:
        text(d, '10 chiếc iPhone 18 Pro', W / 2, 1110, 56, blue + (int(255 * k),), 'ExtraBold')
        text(d, 'mỗi chiếc 1.199 USD (giá Mỹ)', W / 2, 1180, 40, mute + (int(255 * k),), 'SemiBold')
    return label(img)

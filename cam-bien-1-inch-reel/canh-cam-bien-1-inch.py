# -*- coding: utf-8 -*-
"""Cảnh của reel cam-bien-1-inch (30/12/2026): HAI sơ đồ vẽ bằng code, dạng chung (không logo, không vẽ sản phẩm của hãng nào).

TỆP NÀY ĐANG NẰM TRONG THƯ MỤC REEL (người viết không được sửa thư mục dùng chung doc/ khi hai reel khác đang làm song song).
Đề xuất: máy chủ chép nguyên tệp này thành doc/canh/cam_bien_1inch.py trước khi chạy tai_nguyen.py --tat-ca
(mockup.py exec mọi doc/canh/*.py; tên hàm, biến đều có tiền tố _cb để không đè cảnh khác).

  cb_khung  điều kiện 7 của de-tai.md: ô vuông cạnh 25,4 mm (1 inch) và hình chữ nhật 13,2 x 8,8 mm (thông số Sony) vẽ ĐÚNG TỈ LỆ,
            chồng chung góc trên trái; đường chéo hình chữ nhật tô màu, ghi "khoảng 16 mm"; thanh dưới so đường chéo với một inch,
            có vạch hai phần ba và nhãn "1 inch" ở đầu thanh xám để thấy "chưa tới hai phần ba".
  cb_ong    điều kiện 8: đầu ống thu hình nhìn thẳng. Vòng ngoài là đường kính ngoài của ống (1 inch), khung chữ nhật nhỏ bên trong
            là phần thu hình (đường chéo khoảng 16 mm, khoảng hai phần ba) được khoanh sáng, nhãn "phần thu hình: chéo khoảng 2/3".
Sửa vòng 1 (30/12/2026): thêm nhãn "1 inch" cuối thanh so (cb_khung); nhãn cb_ong nói rõ là đường chéo. Chữ to (head) của beat cheo,
duong_kinh đã bỏ trong script.py nên dòng tiêu đề y 440 của hai sơ đồ không còn bị đè.

Số lấy từ: Sony DSC-RX100 “1.0" type (13.2 x 8.8mm)”; DPReview “the outer diameter of the long glass envelope of the tube”,
“approximately two thirds of the designated size”; tài liệu Oxford “16 mm diagonal”, “outside diameter of 1" (25.4 mm)”.
Mọi thứ tính từ t, không ngẫu nhiên. Chữ trong dải y 420-1250 (phụ đề ở y ~1330-1490).
"""

_CB_MM = 600 / 25.4                      # 600 px cho một inch (25,4 mm): mọi hình cùng một thước
_CB_AMBER, _CB_BLUE = (251, 191, 36), (56, 189, 248)


def _cb_nen(t):
    """Nền xanh than chuyển sắc, hai vệt sáng mềm trôi chậm (khung không đứng yên)."""
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W].astype('float32')
    top, bot = np.array([30, 41, 59], 'float32'), np.array([12, 18, 32], 'float32')
    base = top + (bot - top) * (yy / H)[..., None]
    for cx, cy, a in ((-100 + 260 * t / 3.8, 420, 26), (1180 - 240 * t / 3.8, 1450, 20)):
        base = base + (a * np.exp(-(((xx - cx) / 420.0) ** 2 + ((yy - cy) / 420.0) ** 2)))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype('uint8'))


def _cb_dash(d, x0, y0, x1, y1, col, w=4, dash=18, gap=12):
    L = math.hypot(x1 - x0, y1 - y0)
    n = int(L // (dash + gap)) + 1
    for i in range(n):
        a, b = i * (dash + gap) / L, min(1.0, (i * (dash + gap) + dash) / L)
        if a >= 1:
            break
        d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=col, width=w)


@scene('cb_khung', 3.8)
def cb_khung(t, dur):
    """Ô vuông 1 inch và khổ cảm biến 13,2 x 8,8 mm đúng tỉ lệ, chồng góc; đường chéo khoảng 16 mm; thanh so với một inch."""
    img = _cb_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Khổ "1 inch" thật to cỡ nào', 540, 440, 56, (255, 255, 255, 255), 'ExtraBold')
    x0, y0 = 240, 540
    s = 25.4 * _CB_MM                                       # 600 px
    a = ease(t / 0.45)
    if a > 0:
        _cb_dash(d, x0, y0, x0 + s, y0, (203, 213, 225, int(230 * a)))
        _cb_dash(d, x0 + s, y0, x0 + s, y0 + s, (203, 213, 225, int(230 * a)))
        _cb_dash(d, x0 + s, y0 + s, x0, y0 + s, (203, 213, 225, int(230 * a)))
        _cb_dash(d, x0, y0 + s, x0, y0, (203, 213, 225, int(230 * a)))
        text(d, 'ô vuông 1 inch = 25,4 mm', x0 + s, y0 - 30, 34, (203, 213, 225, int(255 * a)), 'SemiBold', 'rm')
    b = easeio((t - 0.45) / 0.7)
    rw, rh = 13.2 * _CB_MM, 8.8 * _CB_MM                    # 311,8 x 207,9 px: đúng tỉ lệ với ô vuông
    if b > 0:
        d.rectangle((x0, y0, x0 + rw * b, y0 + rh * b), fill=(56, 189, 248, int(70 * b)), outline=_CB_BLUE + (255,), width=6)
    c = ease((t - 1.0) / 0.4)
    if c > 0:
        text(d, '13,2 mm', x0 + rw / 2, y0 + rh + 34, 36, _CB_BLUE + (int(255 * c),), 'SemiBold')
        text(d, '8,8 mm', x0 + rw + 16, y0 + rh / 2, 36, _CB_BLUE + (int(255 * c),), 'SemiBold', 'lm')
    e = easeio((t - 1.3) / 0.6)
    if e > 0:
        d.line((x0, y0, x0 + rw * e, y0 + rh * e), fill=_CB_AMBER + (255,), width=9)
    f = ease((t - 1.8) / 0.4)
    if f > 0:
        text(d, 'chéo khoảng 16 mm', x0 + s / 2, y0 + rh + 150, 50, _CB_AMBER + (int(255 * f),), 'ExtraBold')
    g = ease((t - 2.2) / 0.5)
    if g > 0:                                               # thanh so: một inch (xám), hai phần ba (vạch), đường chéo 15,9 mm (vàng)
        by = 1212
        d.rounded_rectangle((x0, by, x0 + s, by + 26), 13, fill=(71, 85, 105, int(255 * g)))
        d.rounded_rectangle((x0, by, x0 + 15.86 * _CB_MM * g, by + 26), 13, fill=_CB_AMBER + (int(255 * g),))
        xm = x0 + s * 2 / 3
        d.line((xm, by - 16, xm, by + 42), fill=(255, 255, 255, int(255 * g)), width=5)
        text(d, '2/3 inch', xm, by - 40, 34, (255, 255, 255, int(255 * g)), 'SemiBold')
        text(d, '1 inch', x0 + s, by - 40, 34, (203, 213, 225, int(255 * g)), 'SemiBold')   # đầu mút thanh xám: thanh vàng ngắn hơn cái gì
    return img


@scene('cb_ong', 3.4)
def cb_ong(t, dur):
    """Đầu ống thu hình nhìn thẳng: vòng ngoài = đường kính ngoài 1 inch; khung thu hình nhỏ bên trong (chéo khoảng 16 mm) khoanh sáng."""
    img = _cb_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Đầu ống, nhìn thẳng', 540, 440, 56, (255, 255, 255, 255), 'ExtraBold')
    cx, cy = 540, 870
    sc = 560 / 25.4                                         # cảnh này: 560 px cho một inch (chừa chỗ cho nhãn)
    R = 25.4 * sc / 2                                       # bán kính ngoài = nửa đường kính 1 inch
    a = ease(t / 0.5)
    if a > 0:
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(148, 163, 184, int(40 * a)), outline=(226, 232, 240, int(255 * a)), width=10)
        r_in = 18.0 * sc / 2                            # thành kính: đường kính trong khoảng 18 mm (tài liệu Oxford)
        d.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), outline=(148, 163, 184, int(150 * a)), width=4)
        d.line((cx - R, cy - R - 40, cx + R, cy - R - 40), fill=(226, 232, 240, int(255 * a)), width=5)
        for xx in (cx - R, cx + R):
            d.line((xx, cy - R - 58, xx, cy - R - 22), fill=(226, 232, 240, int(255 * a)), width=5)
        text(d, 'đường kính ngoài = 1 inch', cx, cy - R - 82, 38, (226, 232, 240, int(255 * a)), 'SemiBold')
    b = ease((t - 0.8) / 0.5)
    if b > 0:
        diag = 16.0 * sc                                # khung 4:3, chéo 16 mm
        w, h = diag * 0.8, diag * 0.6
        k = 1 + 0.05 * math.sin(t * 5.0) * b                # vòng khoanh đập nhẹ để mắt bám vào và khung không đứng yên
        d.rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=_CB_AMBER + (int(90 * b),), outline=_CB_AMBER + (255,), width=6)
        rr = (w / 2 + 40) * k
        d.ellipse((cx - rr, cy - rr * 0.82, cx + rr, cy + rr * 0.82), outline=_CB_AMBER + (int(255 * b),), width=7)
    c = ease((t - 1.4) / 0.5)
    if c > 0:
        d.rounded_rectangle((540 - 380, 1178, 540 + 380, 1248), 35, fill=_CB_AMBER + (int(255 * c),))
        text(d, 'phần thu hình: chéo khoảng 2/3', 540, 1213, 44, (24, 18, 6, int(255 * c)), 'ExtraBold')
    return img

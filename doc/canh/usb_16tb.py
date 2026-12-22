# -*- coding: utf-8 -*-
"""Cảnh của reel usb-16tb (18/12/2026): HAI cảnh vẽ bằng code, dạng chung (không logo, không hãng).

  usb_cot_dung_luong  hai cột cùng thang: dung lượng ghi trên vỏ (16 TB) và dung lượng chép được thật (57,9 GB)
  usb_ghi_de          lưới 58 ô nhận tệp; chép quá 58 ô thì tệp mới đè lên tệp cũ, mà góc trên vẫn báo "Đã chép xong"

Số liệu: bài thử trên simfree-life (16/11/2024, sửa 24/8/2026): USB ghi 16 TB, H2testW cho thấy chỉ lưu đúng 57,9 GB; SlashGear 4/9/2026:
vượt dung lượng thật thì dữ liệu cũ nhất bị ghi đè. Cả hai cảnh có nhãn "Hình minh họa". mockup.py exec file này.
"""


def _ud_ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


@scene('usb_cot_dung_luong', 3.0)
def usb_cot_dung_luong(t, dur):
    """Hai cột cùng thang đo; cột "trên vỏ" kín khung, cột "chép được thật" chỉ còn một vệt mỏng (0,36%)."""
    img = Image.new('RGB', (W, H), (243, 246, 251))
    d = ImageDraw.Draw(img, 'RGBA')
    ink, mute = (15, 23, 42), (100, 116, 139)
    base, top = 1100, 500                      # đáy và đỉnh cột (cùng thang)
    full = base - top
    cols = ((290, 'Ghi trên vỏ', '16 TB', (37, 99, 235)), (790, 'Chép được thật', '57,9 GB', (220, 38, 38)))
    d.line((120, base, W - 120, base), fill=(148, 163, 184, 255), width=4)
    for i, (cx, name, val, col) in enumerate(cols):
        k = _ud_ease((t - 0.15 - i * 0.55) / 0.7)
        h = full * k if i == 0 else max(6, full * 0.0036) * k
        d.rounded_rectangle((cx - 150, base - h, cx + 150, base), 14 if i == 0 else 3, fill=col + (255,))
        text(d, name, cx, base + 60, 46, ink, 'ExtraBold')
        if k > 0.55:
            a = int(255 * _ud_ease((k - 0.55) / 0.45))
            if i == 0:
                text(d, val, cx, base - h + 90, 84, (255, 255, 255, a), 'ExtraBold')
            else:
                pop = 1.0 + 0.12 * math.sin(clamp((t - 1.5) / 0.4) * math.pi)
                text(d, val, cx, base - 120, int(84 * pop), col + (a,), 'ExtraBold')
    k = _ud_ease((t - 1.9) / 0.5)
    if k > 0:
        text(d, 'đo bằng H2testw', W / 2, 440, 44, mute + (int(255 * k),), 'SemiBold')
    return label(img)


@scene('usb_ghi_de', 3.0)
def usb_ghi_de(t, dur):
    """Lưới 58 ô: tệp xanh lấp đầy, rồi tệp cam đến sau vòng về ô đầu và đè lên tệp cũ; góc trên luôn báo xong."""
    img = Image.new('RGB', (W, H), (243, 246, 251))
    d = ImageDraw.Draw(img, 'RGBA')
    ink, mute, okg = (15, 23, 42), (100, 116, 139), (22, 163, 74)
    d.rounded_rectangle((270, 395, 810, 465), 35, fill=okg + (255,))
    text(d, '✓ Đã chép xong', 540, 430, 44, (255, 255, 255, 255), 'ExtraBold')
    cols, n, cell, gap = 6, 58, 104, 10
    x0 = (W - (cols * cell + (cols - 1) * gap)) / 2
    y0 = 500
    fill_t = 1.3                                # lúc lưới đầy
    for i in range(n):
        r, c = divmod(i, cols)
        x, y = x0 + c * (cell + gap), y0 + r * (cell * 0.52 + gap * 0.8)
        h = cell * 0.52
        d.rounded_rectangle((x, y, x + cell, y + h), 10, fill=(226, 232, 240, 255))
        a = _ud_ease((t - i / n * fill_t) / 0.12)                  # tệp cũ lần lượt lấp vào
        if a > 0:
            d.rounded_rectangle((x, y, x + cell, y + h), 10, fill=(37, 99, 235, int(255 * a)))
        b = _ud_ease((t - 1.7 - i * 0.022) / 0.1)                   # tệp mới vòng về ô đầu, đè lên
        if b > 0:
            d.rounded_rectangle((x, y, x + cell, y + h), 10, fill=(234, 88, 12, int(255 * b)))
    k = _ud_ease((t - 1.8) / 0.5)
    if k > 0:
        text(d, 'Tệp mới đè lên tệp cũ', W / 2, 1170, 54, (234, 88, 12, int(255 * k)), 'ExtraBold')
    return label(img)

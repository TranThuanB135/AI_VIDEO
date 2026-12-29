# -*- coding: utf-8 -*-
"""Cảnh của reel pin-silicon-carbon (29/12/2026): HAI sơ đồ vẽ bằng code, dạng chung (không logo, không vẽ pin của hãng nào).

  si_cucam  mặt cắt cực âm: lá đồng ở đáy, phía trên là nhiều hạt đen (than chì), khoảng một phần mười hạt xám (silicon) sáng lên
  si_phong  khi nạp điện: các hạt xám phồng to, hạt đen giữ nguyên; chữ "thể tích tăng khoảng 300 đến 400%"

Ý lấy từ: trang pin Honor ("swapping out graphite for silicon in the negative electrode", "up to 10% silicon", "expand up to 300%")
và bài tổng quan Nano-Micro Letters 2024 ("volume change (~ 400%) during lithiation"). mockup.py exec file này.
"""
import random as _si_rd


def _si_nen(t):
    """Nền chuyển sắc xám xanh, hai vệt sáng mềm trôi chậm (khung không đứng yên)."""
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W].astype('float32')
    base = np.array([58, 66, 84], 'float32') + (np.array([34, 40, 54], 'float32') - np.array([58, 66, 84], 'float32')) * (yy / H)[..., None]
    for cx, cy, a in ((-120 + 240 * t, 360, 28), (1200 - 230 * t, 1520, 22)):
        base = base + (a * np.exp(-(((xx - cx) / 430.0) ** 2 + ((yy - cy) / 430.0) ** 2)))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype('uint8'))


def _si_hat():
    """Lưới hạt cố định (cùng vị trí ở cả hai cảnh): 60 hạt, 6 hạt silicon (một phần mười)."""
    rd = _si_rd.Random(29122026)
    hat = []
    for hang in range(6):
        for cot in range(10):
            x = 170 + cot * 82 + (41 if hang % 2 else 0) + rd.uniform(-8, 8)
            y = 1060 - hang * 74 + rd.uniform(-6, 6)
            hat.append([x, y, False])
    for i in rd.sample(range(len(hat)), 6):
        hat[i][2] = True
    return hat


_SI_HAT = _si_hat()


def _si_ve(d, t, phong, a_si):
    """Vẽ lá đồng và các hạt; phong: 0..1 độ phồng của hạt silicon; a_si: độ sáng hạt silicon."""
    d.rounded_rectangle((130, 1110, 950, 1150), 14, fill=(205, 127, 50, 255))
    text(d, 'lá đồng', 540, 1180, 34, (226, 232, 240, 220), 'SemiBold')
    for x, y, si in _SI_HAT:
        if si:
            continue
        r = 33 + 1.5 * math.sin(t * 3 + x * 0.01)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(22, 22, 26, 255), outline=(70, 74, 84, 255), width=3)
    for x, y, si in _SI_HAT:
        if not si:
            continue
        r = 33 * (1 + 0.62 * phong) + 1.5 * math.sin(t * 3 + y * 0.01)     # 1,62 lần bán kính: thể tích khoảng gấp 4
        g = int(150 + 70 * a_si)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(g, g, g + 8, 255), outline=(251, 191, 36, int(255 * a_si)), width=6)


@scene('si_cucam', 3.6)
def si_cucam(t, dur):
    """Mặt cắt cực âm: nhiều hạt đen than chì, vài hạt xám silicon sáng lên."""
    img = _si_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Cực âm', 540, 450, 76, (255, 255, 255, 255), 'ExtraBold')
    a = ease((t - 0.6) / 0.6)
    _si_ve(d, t, 0.0, a)
    b = ease((t - 0.2) / 0.5)
    if b > 0:
        d.ellipse((150, 540, 194, 584), fill=(22, 22, 26, int(255 * b)), outline=(70, 74, 84, int(255 * b)), width=3)
        text(d, 'than chì', 214, 562, 44, (255, 255, 255, int(255 * b)), 'SemiBold', 'lm')
    if a > 0:
        d.ellipse((600, 540, 644, 584), fill=(220, 220, 228, int(255 * a)), outline=(251, 191, 36, int(255 * a)), width=5)
        text(d, 'silicon', 664, 562, 44, (251, 191, 36, int(255 * a)), 'SemiBold', 'lm')
    return img


@scene('si_phong', 3.6)
def si_phong(t, dur):
    """Khi nạp điện: hạt xám silicon phồng to, hạt đen giữ nguyên."""
    img = _si_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Khi nạp điện', 540, 470, 70, (255, 255, 255, 255), 'ExtraBold')
    p = easeio((t - 0.3) / 1.3)
    _si_ve(d, t, p, 1.0)
    a = ease((t - 1.0) / 0.5)
    if a > 0:
        w = 820
        d.rounded_rectangle((540 - w / 2, 1225, 540 + w / 2, 1315), 45, fill=(251, 191, 36, int(255 * a)))
        text(d, 'thể tích tăng khoảng 300 đến 400%', 540, 1270, 42, (24, 18, 6, int(255 * a)), 'ExtraBold')
    return img

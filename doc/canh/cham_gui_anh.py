# -*- coding: utf-8 -*-
"""Cảnh của reel cham-gui-anh-android (29/12/2026): HAI hình vẽ bằng code, dạng chung (không logo, không chép giao diện thật).

  cg_caidat  một màn cài đặt chung: ba dòng chữ thường "Bluetooth", "Wi-Fi", "NFC", công tắc lần lượt bật
  cg_noi     hai điện thoại vẽ nét: vòng sóng dò tìm (Bluetooth), rồi một đường sáng nối thẳng hai máy (Wi-Fi cục bộ),
             không qua cột sóng hay bộ phát; chữ "không cần dữ liệu di động"

Ý lấy từ: android.com/updates ("Bluetooth, Wi-Fi, and NFC must be enabled") và trang tiếng Việt Google "Chia sẻ nhanh"
(Bluetooth để tìm thiết bị ở gần, chuyển tệp trực tiếp qua Wi-Fi cục bộ, không cần dữ liệu di động). Không dùng biểu tượng
chữ B lồng của Bluetooth, dấu chữ N của NFC Forum, chữ hay biểu tượng Quick Share. mockup.py exec file này.
"""


def _cg_nen(t):
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W].astype('float32')
    base = np.array([56, 66, 88], 'float32') + (np.array([30, 36, 52], 'float32') - np.array([56, 66, 88], 'float32')) * (yy / H)[..., None]
    for cx, cy, a in ((-100 + 250 * t, 400, 28), (1180 - 220 * t, 1500, 22)):
        base = base + (a * np.exp(-(((xx - cx) / 430.0) ** 2 + ((yy - cy) / 430.0) ** 2)))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype('uint8'))


def _cg_may(d, cx, cy, w=230, h=440, sang=0.0):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 40, fill=(14, 20, 34, 255), outline=(148, 163, 184, 255), width=8)
    if sang > 0:
        d.rounded_rectangle((cx - w / 2 + 18, cy - h / 2 + 18, cx + w / 2 - 18, cy + h / 2 - 18), 26,
                            fill=(56, 189, 248, int(70 * sang)))


@scene('cg_caidat', 4.0)
def cg_caidat(t, dur):
    """Màn cài đặt chung: Bluetooth, Wi-Fi, NFC lần lượt bật."""
    img = _cg_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    x0, x1, y0 = 150, 930, 540
    d.rounded_rectangle((x0 - 30, y0 - 40, x1 + 30, y0 + 700), 48, fill=(15, 23, 42, 235), outline=(71, 85, 105, 255), width=4)
    text(d, 'Kết nối', 540, y0 + 40, 54, (226, 232, 240, 255), 'ExtraBold')
    for i, ten in enumerate(('Bluetooth', 'Wi-Fi', 'NFC')):
        y = y0 + 190 + i * 170
        text(d, ten, x0 + 30, y, 58, (255, 255, 255, 255), 'SemiBold', 'lm')
        b = ease((t - 1.0 - 0.7 * i) / 0.35)
        d.rounded_rectangle((x1 - 180, y - 46, x1 - 30, y + 46), 46,
                            fill=(int(71 + (34 - 71) * b), int(85 + (197 - 85) * b), int(105 + (94 - 105) * b), 255))
        kx = x1 - 134 + 58 * b
        d.ellipse((kx - 38, y - 38, kx + 38, y + 38), fill=(255, 255, 255, 255))
        if i < 2:
            d.line((x0, y + 85, x1, y + 85), fill=(51, 65, 85, 255), width=3)
    a = ease((t - 3.1) / 0.4)
    if a > 0:
        w = 640
        d.rounded_rectangle((540 - w / 2, 1300, 540 + w / 2, 1390), 45, fill=(251, 191, 36, int(255 * a)))
        text(d, 'bật cả ba', 540, 1345, 50, (24, 18, 6, int(255 * a)), 'ExtraBold')
    return img


@scene('cg_noi', 5.0)
def cg_noi(t, dur):
    """Bluetooth dò tìm máy ở gần, rồi Wi-Fi cục bộ nối thẳng hai máy."""
    img = _cg_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    ax, bx, cy = 290, 790, 860
    lien = ease((t - 2.1) / 0.5)
    _cg_may(d, ax, cy, sang=lien)
    _cg_may(d, bx, cy, sang=lien)
    if t < 2.6:                                  # vòng sóng dò tìm từ máy trái
        for k in range(3):
            u = (t * 0.9 + k / 3.0) % 1.0
            r = 140 + 420 * u
            al = int(200 * (1 - u) * (1 - ease((t - 2.1) / 0.5)))
            if al > 0:
                d.ellipse((ax - r, cy - r, ax + r, cy + r), outline=(148, 163, 184, al), width=6)
        a = ease((t - 0.1) / 0.3) * (1 - ease((t - 2.0) / 0.3))
        if a > 0:
            text(d, 'Bluetooth: tìm máy ở gần', 540, 520, 50, (255, 255, 255, int(255 * a)), 'ExtraBold')
    if lien > 0:
        d.line((ax + 115, cy, ax + 115 + (bx - ax - 230) * lien, cy), fill=(56, 189, 248, 255), width=14)
        for j in range(4):                          # các chấm chạy dọc đường nối: tấm ảnh đang đi
            u = (t * 1.1 + j / 4.0) % 1.0
            x = ax + 115 + (bx - ax - 230) * u
            if x < ax + 115 + (bx - ax - 230) * lien:
                d.rounded_rectangle((x - 20, cy - 26, x + 20, cy + 26), 8, fill=(251, 191, 36, 255))
        text(d, 'Wi-Fi cục bộ', 540, 520, 64, (56, 189, 248, int(255 * lien)), 'ExtraBold')
        text(d, 'nối thẳng hai máy', 540, 600, 46, (255, 255, 255, int(255 * lien)), 'SemiBold')
    b = ease((t - 3.3) / 0.4)
    if b > 0:
        w = 820
        d.rounded_rectangle((540 - w / 2, 1150, 540 + w / 2, 1240), 45, fill=(74, 222, 128, int(255 * b)))
        text(d, 'không cần dữ liệu di động', 540, 1195, 44, (6, 32, 16, int(255 * b)), 'ExtraBold')
    return img

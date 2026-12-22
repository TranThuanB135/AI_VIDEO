# -*- coding: utf-8 -*-
"""Cảnh của reel man-hinh-tv-soc (18/12/2026): HAI cảnh vẽ bằng code, dạng chung (không logo, không hãng, không chữ).

  tv_quet_hang  ô "màn hình" sáng tối đều đặn; lưới 12 hàng là khung hình camera đọc lần lượt từ trên xuống; hàng đọc trúng lúc
                màn tối thì tô tối; nhịp màn và nhịp máy lệch nhau nên dải tối dịch dần, thành vệt trôi (đã chậm lại để thấy)
  tv_hai_luoi   hai lưới chấm đều nhau chồng lên nhau hiện vân gợn; lưới trên xoay nhẹ và thu nhỏ (như lùi ra) thì vân đổi và mịn đi

Chỉ minh họa hiện tượng (nhịp, số hàng không phải số đo thật); không ghi số Hz. mockup.py exec file này trong không gian tên của nó.
"""


@scene('tv_quet_hang', 4.0)
def tv_quet_hang(t, dur):
    img = Image.new('RGB', (W, H), (14, 20, 36))
    d = ImageDraw.Draw(img, 'RGBA')
    TF, P, OFF, ROWS = 1.0, 1.12, 0.62, 12          # chu kỳ đọc một khung, chu kỳ màn, phần tối của chu kỳ màn, số hàng
    # ô "màn hình" bên trái: sáng rồi tối đều đặn
    on = ((t % P) / P) < OFF
    k = 1.0 if on else 0.1
    d.rounded_rectangle((70, 640, 400, 1080), 26, fill=(int(60 + 190 * k), int(70 + 180 * k), int(90 + 150 * k), 255),
                        outline=(120, 135, 165, 255), width=6)
    d.rounded_rectangle((200, 1100, 270, 1130), 8, fill=(90, 100, 125, 255))
    # lưới 12 hàng bên phải: khung hình camera
    gx0, gx1, gy0, gh = 500, 1010, 560, 46
    for i in range(ROWS):
        rt = None
        kk = int((t - i * TF / ROWS) // TF)           # khung gần nhất mà hàng i đã được đọc
        if t - i * TF / ROWS >= 0:
            rt = kk * TF + i * TF / ROWS
        y = gy0 + i * (gh + 8)
        if rt is None:
            col = (46, 56, 80, 255)
        else:
            dark = ((rt % P) / P) >= OFF
            col = (22, 30, 52, 255) if dark else (226, 232, 245, 255)
        d.rounded_rectangle((gx0, y, gx1, y + gh), 8, fill=col, outline=(70, 84, 120, 255), width=2)
    # con trỏ đọc: vạch sáng chạy từ trên xuống rồi lặp
    u = (t % TF) / TF
    cy = gy0 + u * (ROWS * (gh + 8))
    d.rectangle((gx0 - 14, cy - 3, gx1 + 14, cy + 3), fill=(250, 204, 21, 255))
    d.polygon([(gx0 - 40, cy - 14), (gx0 - 14, cy), (gx0 - 40, cy + 14)], fill=(250, 204, 21, 255))
    return label(img)


@scene('tv_hai_luoi', 4.0)
def tv_hai_luoi(t, dur):
    """Hai lưới chấm chồng nhau (lưới cảm biến cố định, lưới màn hình xoay nhẹ và thu nhỏ dần): vân gợn đổi rồi mịn đi."""
    import numpy as np
    x0, y0, w, h = 90, 420, 900, 730
    u = max(0.0, min(1.0, (t - 1.2) / 2.2))
    u = u * u * (3 - 2 * u)
    p1 = 20.0
    p2 = 21.5 - 10.5 * u                                    # lưới màn hình thu nhỏ dần (lùi ra)
    th = math.radians(5.0 * u)                              # và xoay nhẹ (nghiêng máy)
    ys, xs = np.mgrid[0:h, 0:w].astype('float32')
    a = (0.5 + 0.5 * np.cos(2 * np.pi * xs / p1)) * (0.5 + 0.5 * np.cos(2 * np.pi * ys / p1))
    xr = (xs - w / 2) * math.cos(th) + (ys - h / 2) * math.sin(th)
    yr = -(xs - w / 2) * math.sin(th) + (ys - h / 2) * math.cos(th)
    b = (0.5 + 0.5 * np.cos(2 * np.pi * xr / p2)) * (0.5 + 0.5 * np.cos(2 * np.pi * yr / p2))
    v = np.clip(a * b * 2.2, 0, 1) ** 0.7
    rgb = np.stack([30 + 200 * v, 36 + 190 * v, 60 + 180 * v], axis=-1).astype('uint8')
    img = Image.new('RGB', (W, H), (14, 20, 36))
    img.paste(Image.fromarray(rgb), (x0, y0))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((x0 - 4, y0 - 4, x0 + w + 4, y0 + h + 4), 10, outline=(120, 135, 165, 255), width=4)
    return label(img)

# -*- coding: utf-8 -*-
# ── Reel "iPhone Duo bị gập 1 triệu lần" (iphone-duo-gap-reel/, 13/12/2026) ──
# Không có ảnh hay clip iPhone Duo thật dùng được: máy gập ở đây là DÁNG CHUNG vẽ lại (không logo, không
# đúng thiết kế Apple), cỗ máy gập là sơ đồ. Bộ đếm và mốc 390–400 nghìn lấy từ research.md.


def _fold(d, cx, cy, ang, w=230, h=470, col=(51, 65, 85), scr=(56, 189, 248), th=34):
    """Máy gập nhìn nghiêng kiểu sách: ang 0 = gập kín, 180 = mở phẳng (độ). Hai nửa là hai tấm dày th."""
    a = math.pi - math.radians(ang)
    d.rounded_rectangle((cx - w, cy, cx, cy + th), 12, fill=col)
    d.line((cx - w + 16, cy + 3, cx - 12, cy + 3), fill=scr, width=7)
    ux, uy = math.cos(a), -math.sin(a)               # hướng nửa quay
    nx, ny = -uy, ux                                  # pháp tuyến (về phía mặt màn hình)
    p0, p1 = (cx, cy + th / 2), (cx + w * ux, cy + th / 2 + w * uy)
    pts = [(p0[0] + nx * th / 2, p0[1] + ny * th / 2), (p1[0] + nx * th / 2, p1[1] + ny * th / 2),
           (p1[0] - nx * th / 2, p1[1] - ny * th / 2), (p0[0] - nx * th / 2, p0[1] - ny * th / 2)]
    d.polygon(pts, fill=col)
    d.ellipse((cx - th * 0.8, cy + th / 2 - th * 0.8, cx + th * 0.8, cy + th / 2 + th * 0.8), fill=(148, 163, 184))


def _counter(d, n, cx, cy, size=120, col=(255, 255, 255)):
    s = '{:,}'.format(int(n)).replace(',', '.')
    text(d, s, cx, cy, size, col, 'ExtraBold')


@scene('dg_may_gap', 1.8)
def dg_may_gap(t, dur):
    """Sơ đồ cỗ máy kẹp chiếc máy gập, nửa trên mở ra gập vào liên tục, bộ đếm chạy."""
    img, d = canvas((15, 23, 42), True)
    d.rounded_rectangle((140, 980, W - 140, 1040), 20, fill=(71, 85, 105))
    for x in (260, W - 260):
        d.rectangle((x - 20, 1040, x + 20, 1140), fill=(71, 85, 105))
    ang = 92 + 84 * math.sin(t * 9)
    cx, cy, w = W / 2, 940, 340
    _fold(d, cx, cy, ang, w=w)
    a = math.pi - math.radians(ang)
    tx, ty = cx + w * math.cos(a), cy - w * math.sin(a)
    d.line((tx, ty, W - 150, 600), fill=(148, 163, 184), width=14)
    d.rounded_rectangle((W - 200, 540, W - 100, 660), 20, fill=(100, 116, 139))
    d.ellipse((tx - 18, ty - 18, tx + 18, ty + 18), fill=(250, 204, 21))
    text(d, 'Số lần gập', W / 2, 440, 40, (148, 163, 184), 'SemiBold')
    _counter(d, 12480 + int(t * 380), W / 2, 500, 72)
    return label(img)


@scene('dg_bay_tuan', 1.8)
def dg_bay_tuan(t, dur):
    """Lịch lật nhanh từ Tuần 1 tới Tuần 7, ngày đêm luân phiên."""
    k = clamp(t / (dur * 0.85))
    wk = 1 + int(6 * k)
    night = (int(t * 8) % 2) == 0
    img = Image.new('RGB', (W, H), (15, 23, 42) if night else (186, 230, 253))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, night)
    if night:
        d.ellipse((800, 430, 900, 530), fill=(226, 232, 240))
    else:
        d.ellipse((790, 420, 910, 540), fill=(253, 224, 71))
    d.rounded_rectangle((W / 2 - 260, 560, W / 2 + 260, 1100), 40, fill=(255, 255, 255))
    d.rounded_rectangle((W / 2 - 260, 560, W / 2 + 260, 700), 40, fill=REDC)
    d.rectangle((W / 2 - 260, 640, W / 2 + 260, 700), fill=REDC)
    text(d, 'TUẦN', W / 2, 630, 56, (255, 255, 255), 'ExtraBold')
    text(d, str(wk), W / 2, 900, 260, INK, 'ExtraBold')
    return label(img)


@scene('dg_nep_gap', 1.8)
def dg_nep_gap(t, dur):
    """Máy gập mở phẳng nhìn thẳng; kính lúp dò dọc nếp gấp giữa màn hình, dấu hỏi hiện ra."""
    img = Image.new('RGB', (W, H), (226, 232, 240))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, False)
    x0, y0, x1, y1 = 140, 430, W - 140, 1130
    d.rounded_rectangle((x0, y0, x1, y1), 50, fill=(30, 41, 59))
    sc = grad((99, 102, 241), (14, 165, 233)).resize((x1 - x0 - 40, y1 - y0 - 40))
    img.paste(sc, (x0 + 20, y0 + 20))
    d.line((W / 2, y0 + 20, W / 2, y1 - 20), fill=(255, 255, 255, 120), width=6)
    yy = mix(520, 1040, easeio(clamp(t / dur)))
    d.ellipse((W / 2 - 120, yy - 120, W / 2 + 120, yy + 120), outline=(15, 23, 42, 230), width=14)
    d.line((W / 2 + 85, yy + 85, W / 2 + 160, yy + 160), fill=(15, 23, 42, 230), width=30)
    k = seg(t, 1.1, 0.4)
    if k > 0:
        pill(d, W / 2, 1060, 'Nứt ở nếp gấp?', 46, fill=(220, 38, 38, int(235 * k)))
    return label(img)


@scene('dg_dem_trieu', 2.4)
def dg_dem_trieu(t, dur):
    """Bộ đếm lăn tới 1.000.000, thanh tiến độ chạy đầy."""
    img, d = canvas((15, 23, 42), True)
    k = easeio(clamp(t / (dur * 0.8)))
    n = 1000000 * (k ** 1.6)
    text(d, 'Số lần gập', W / 2, 560, 44, (148, 163, 184), 'SemiBold')
    _counter(d, n, W / 2, 720, 150 if k < 1 else 160, (255, 255, 255) if k < 1 else (74, 222, 128))
    d.rounded_rectangle((120, 880, W - 120, 920), 20, fill=(51, 65, 85))
    d.rounded_rectangle((120, 880, 120 + (W - 240) * k, 920), 20, fill=(56, 189, 248))
    ang = 90 + 88 * math.sin(t * 12)
    _fold(d, W / 2, 1060, ang, w=220)
    return label(img)


@scene('dg_man_van_sang', 2.0)
def dg_man_van_sang(t, dur):
    """Màn hình trong vẫn sáng: chạm vào thấy gợn sóng, dấu ✓ xanh."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    x0, y0, x1, y1 = 140, 430, W - 140, 1130
    d.rounded_rectangle((x0, y0, x1, y1), 50, fill=(30, 41, 59))
    sh = 0.5 + 0.5 * math.sin(t * 2)
    sc = grad(mixc((236, 72, 153), (99, 102, 241), sh), (14, 165, 233)).resize((x1 - x0 - 40, y1 - y0 - 40))
    img.paste(sc, (x0 + 20, y0 + 20))
    d = ImageDraw.Draw(img, 'RGBA')
    for k, (x, y, a) in enumerate(((380, 640, 0.2), (700, 820, 0.7), (480, 980, 1.1))):
        tap(img, x, y, clamp((t - a) / 0.6))
    check(d, W - 220, 520, 70, OKG, seg(t, 1.3, 0.4))
    return label(img)


@scene('dg_ban_le_400', 2.2)
def dg_ban_le_400(t, dur):
    """Thanh 0 → 1.000.000 lần; chỗ khoảng 400 nghìn chuyển đỏ, nhãn "Bản lề yếu đi"."""
    img, d = canvas((15, 23, 42), True)
    x0, x1, y = 100, W - 100, 760
    k = easeio(clamp(t / (dur * 0.7)))
    d.rounded_rectangle((x0, y - 26, x1, y + 26), 26, fill=(51, 65, 85))
    xm = x0 + (x1 - x0) * 0.395
    d.rounded_rectangle((x0, y - 26, x0 + (x1 - x0) * k, y + 26), 26, fill=(56, 189, 248))
    if k > 0.395:
        d.rounded_rectangle((xm, y - 26, x0 + (x1 - x0) * k, y + 26), 26, fill=(239, 68, 68))
    text(d, '0', x0, y + 80, 36, (148, 163, 184), 'SemiBold')
    text(d, '1 triệu', x1 - 40, y + 80, 36, (148, 163, 184), 'SemiBold')
    q = seg(t, 0.9, 0.4)
    if q > 0:
        d.line((xm, y - 120, xm, y + 40), fill=(255, 255, 255, int(255 * q)), width=6)
        text(d, '~400 nghìn', xm, y - 160, 50, (252, 165, 165), 'ExtraBold')
        pill(d, W / 2, 1010, 'Bản lề yếu đi', 52, fill=(220, 38, 38, int(235 * q)))
    return label(img)


@scene('dg_khong_khit', 2.0)
def dg_khong_khit(t, dur):
    """Nhìn nghiêng: máy gập đóng không khít (hở một khe), mở ra không phẳng hẳn (đường nét đứt)."""
    img, d = canvas((241, 245, 249))
    u = 0.5 - 0.5 * math.cos(t * 2.6)
    ang = mix(9, 168, u)
    cx, cy = W / 2 + 40, 820
    for i in range(0, 380, 30):                       # đường phẳng chuẩn 180 độ (nét đứt)
        d.line((cx + i, cy, cx + i + 16, cy), fill=(148, 163, 184), width=6)
    _fold(d, cx, cy, ang, w=380, col=(30, 41, 59), th=40)
    msg = 'Đóng không khít' if ang < 70 else ('Mở không phẳng' if ang > 130 else '')
    if msg:
        pill(d, W / 2, 470, msg, 46, fill=(220, 38, 38, 230))
    return label(img)


@scene('dg_khop_nho', 2.0)
def dg_khop_nho(t, dur):
    """Phóng sát vào bản lề: các bánh răng nhỏ xoay, viền sáng."""
    img, d = canvas((15, 23, 42), True)
    z = mix(0.85, 1.1, easeio(clamp(t / dur)))
    cx, cy = W / 2, 780
    d.rounded_rectangle((cx - 380 * z, cy - 120 * z, cx + 380 * z, cy + 120 * z), 120 * z, fill=(71, 85, 105),
                        outline=(56, 189, 248), width=8)
    for i, (ox, r) in enumerate(((-220, 80), (-60, 60), (90, 75), (240, 55))):
        x = cx + ox * z
        rr = r * z
        d.ellipse((x - rr, cy - rr, x + rr, cy + rr), fill=(148, 163, 184))
        a = t * (3 if i % 2 else -3)
        for j in range(8):
            th = a + j * math.pi / 4
            d.line((x + rr * 0.6 * math.cos(th), cy + rr * 0.6 * math.sin(th),
                    x + rr * 1.15 * math.cos(th), cy + rr * 1.15 * math.sin(th)), fill=(148, 163, 184), width=int(14 * z))
        d.ellipse((x - rr * 0.3, cy - rr * 0.3, x + rr * 0.3, cy + rr * 0.3), fill=(30, 41, 59))
    return label(img)


@scene('dg_hoi_may_gap', 2.6)
def dg_hoi_may_gap(t, dur):
    """Thẻ cuối: máy gập mở chậm ra, vòng sáng tỏa ra."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    rings(img, W / 2, 860, t, (56, 189, 248))
    d = ImageDraw.Draw(img, 'RGBA')
    _fold(d, W / 2, 900, mix(20, 175, easeio(clamp(t / dur))), w=320, col=(226, 232, 240), th=40)
    return label(img)

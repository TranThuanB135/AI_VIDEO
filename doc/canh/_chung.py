# -*- coding: utf-8 -*-
"""Phần dùng chung cho cảnh của các reel lô 13/12/2026 (goi-video-gia, iphone-duo-gap, chong-rung,
ma-xac-thuc-zalo, cham-mat-sau, android-cu). mockup.py exec file này trong không gian tên của nó.

Mọi giao diện là VẼ LẠI kiểu chung: không logo, không màu thương hiệu, không người vẽ.
Chữ quan trọng đặt trong dải y 400–1150 (reel.js để phụ đề ở đáy vùng an toàn).
"""
IOS_BG = (242, 242, 247)
CBLUE = (0, 104, 220)            # xanh chung của ứng dụng chat vẽ lại
SLATE, MUTED = (30, 41, 59), (100, 116, 139)
REDC, AMBER, OKG = (220, 38, 38), (245, 158, 11), (22, 163, 74)


def canvas(col=(248, 250, 252), dark=False):
    img = Image.new('RGB', (W, H), col)
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, dark)
    return img, d


def grad(top, bot):
    """Nền dọc chuyển màu từ top tới bot."""
    img = Image.new('RGB', (1, 256))
    for y in range(256):
        img.putpixel((0, y), mixc(top, bot, y / 255))
    return img.resize((W, H), Image.BILINEAR)


def chevron(d, x, y, col=(199, 199, 204), w=5):
    d.line([(x - 10, y - 16), (x + 4, y), (x - 10, y + 16)], fill=col, width=w)


def check(d, cx, cy, r, col=OKG, k=1.0):
    if k <= 0:
        return
    r = r * (0.6 + 0.4 * k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*col, int(255 * k)))
    d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.35), (cx + r * 0.5, cy - r * 0.35)],
           fill=(255, 255, 255, int(255 * k)), width=max(3, int(r / 4)))


def cross(d, cx, cy, r, col=REDC, k=1.0):
    if k <= 0:
        return
    r = r * (0.6 + 0.4 * k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*col, int(255 * k)))
    q = r * 0.42
    for a, b in (((cx - q, cy - q), (cx + q, cy + q)), ((cx - q, cy + q), (cx + q, cy - q))):
        d.line([a, b], fill=(255, 255, 255, int(255 * k)), width=max(3, int(r / 4)))


def rings(img, cx, cy, t, col, r0=200, spread=420, n=3, period=1.6):
    """Vòng sáng tỏa ra (thẻ cuối)."""
    glow = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(glow)
    for j in range(n):
        u = (t / period + j / float(n)) % 1.0
        r = r0 + spread * u
        gd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=int(130 * (1 - u)), width=10)
    img.paste(col, (0, 0), glow.filter(ImageFilter.GaussianBlur(6)))


def shield(d, cx, cy, s, col, crack=0.0):
    u = s / 100.0
    pts = [(cx, cy - 55 * u), (cx + 45 * u, cy - 38 * u), (cx + 42 * u, cy + 10 * u),
           (cx, cy + 58 * u), (cx - 42 * u, cy + 10 * u), (cx - 45 * u, cy - 38 * u)]
    d.polygon(pts, fill=col)
    if crack > 0:
        c = [(cx - 4 * u, cy - 55 * u), (cx + 8 * u, cy - 25 * u), (cx - 10 * u, cy - 2 * u),
             (cx + 6 * u, cy + 22 * u), (cx - 2 * u, cy + 58 * u)]
        n = 1 + int(crack * (len(c) - 1))
        d.line(c[:n + 1], fill=(15, 23, 42), width=max(3, int(5 * u)), joint='curve')


def padlock(d, cx, cy, s, col, open_=0.0):
    u = s / 100.0
    d.arc((cx - 30 * u, cy - 70 * u - 25 * u * open_, cx + 30 * u, cy - 10 * u - 25 * u * open_),
          180, 360, fill=col, width=max(4, int(12 * u)))
    d.line((cx - 30 * u, cy - 40 * u - 25 * u * open_, cx - 30 * u, cy - 15 * u), fill=col, width=max(4, int(12 * u)))
    if open_ < 0.5:
        d.line((cx + 30 * u, cy - 40 * u, cx + 30 * u, cy - 15 * u), fill=col, width=max(4, int(12 * u)))
    d.rounded_rectangle((cx - 48 * u, cy - 20 * u, cx + 48 * u, cy + 50 * u), 12 * u, fill=col)


def pill(d, cx, cy, s, size=36, fill=(15, 23, 42, 220), col=(255, 255, 255), weight='ExtraBold'):
    f = font(size, weight)
    w = f.getlength(s) + size * 1.3
    d.rounded_rectangle((cx - w / 2, cy - size * 0.95, cx + w / 2, cy + size * 0.95), size, fill=fill)
    d.text((cx, cy), s, font=f, fill=col, anchor='mm')


def cursor_blink(t):
    return int(t * 4) % 2 == 0


# ── Trang Cài đặt kiểu iOS (vẽ lại) ──
ROW_H = 112


def ios_page(title, rows, hl=-1, hk=0.0, back='', checkrow=-1, top=420, note=''):
    """rows: list chữ. hl: hàng đang chạm (hk 0..1 tô xám). checkrow: hàng có dấu ✓ xanh."""
    img, d = canvas(IOS_BG)
    if back:
        text(d, '‹ ' + back, 50, 190, 40, (0, 122, 255), 'Regular', 'lm')
    text(d, title, 60, top - 10, 60, (0, 0, 0), 'ExtraBold', 'lm')
    y0 = top + 60
    d.rounded_rectangle((40, y0, W - 40, y0 + ROW_H * len(rows)), 30, fill=(255, 255, 255))
    for i, r in enumerate(rows):
        y = y0 + i * ROW_H
        if i == hl and hk > 0:
            d.rectangle((40, y, W - 40, y + ROW_H), fill=(209, 209, 214, int(255 * hk)))
        if i:
            d.line((80, y, W - 40, y), fill=(220, 220, 224), width=2)
        text(d, r, 80, y + ROW_H / 2, 40, (0, 0, 0) if r != '…' else MUTED, 'Regular', 'lm')
        if i == checkrow:
            d.line([(W - 120, y + 56), (W - 104, y + 72), (W - 76, y + 40)], fill=(0, 122, 255), width=7)
        elif r != '…':
            chevron(d, W - 80, y + ROW_H / 2)
    if note:
        for k, line in enumerate(wrap(note, font(32, 'Regular'), W - 160)):
            text(d, line, 70, y0 + ROW_H * len(rows) + 50 + k * 44, 32, MUTED, 'Regular', 'lm')
    return img


def andr_page(title, rows, hl=-1, hk=0.0, top=420, vals=None, hl_val=0.0):
    """Trang Cài đặt kiểu Android chung (vẽ lại). rows: (tên, phụ). vals: giá trị bên dưới tên."""
    img, d = canvas((255, 255, 255))
    text(d, title, 60, top - 20, 62, (32, 33, 36), 'ExtraBold', 'lm')
    y0 = top + 50
    for i, (a, b) in enumerate(rows):
        y = y0 + i * 130
        if i == hl and hk > 0:
            d.rounded_rectangle((30, y + 6, W - 30, y + 124), 30, fill=(232, 240, 254, int(255 * hk)))
        d.ellipse((70, y + 35, 130, y + 95), fill=(210, 227, 252))
        text(d, a, 170, y + 48, 40, (32, 33, 36), 'SemiBold', 'lm')
        if b:
            col = (26, 115, 232) if (i == hl and hl_val > 0) else (95, 99, 104)
            text(d, b, 170, y + 96, 34, col, 'Regular', 'lm')
    return img


def nav(t, dur, pages):
    """Đi qua các trang: mỗi trang = hàm(hl, hk) -> Image và chỉ số hàng chạm (tap_xy).
    pages: list (fn, tap_xy hoặc None). Chạm ở 45–75% mỗi đoạn, trượt sang trang sau ở 80–100%."""
    n = len(pages)
    seg_d = dur / n
    i = min(n - 1, int(t / seg_d))
    u = (t - i * seg_d) / seg_d
    fn, xy = pages[i]
    hk = clamp((u - 0.45) / 0.15) * (1 - clamp((u - 0.85) / 0.15)) if xy else 0.0
    cur = fn(hk)
    if xy:
        tap(cur, xy[0], xy[1], clamp((u - 0.45) / 0.3))
    if i < n - 1 and u > 0.8:
        k = easeio((u - 0.8) / 0.2)
        nxt = pages[i + 1][0](0.0)
        out = Image.new('RGB', (W, H))
        out.paste(cur, (int(-W * 0.3 * k), 0))
        out.paste(nxt, (int(W * (1 - k)), 0))
        return out
    return cur


# ── Ứng dụng chat vẽ lại (không logo, không màu thương hiệu) ──
def chat_screen(name, msgs, sub='Vừa truy cập'):
    """msgs: list (bên 'l'|'r', chữ, k 0..1 hiện dần, kiểu 'text'|'link'). Trả về Image."""
    img, d = canvas((226, 232, 240), True)
    d.rectangle((0, 0, W, 300), fill=CBLUE)
    status(d, True)
    text(d, '‹', 60, 220, 70, (255, 255, 255), 'Regular', 'mm')
    d.ellipse((110, 175, 200, 265), fill=(191, 219, 254))
    text(d, name[:1], 155, 220, 44, CBLUE, 'ExtraBold')
    text(d, name, 230, 200, 44, (255, 255, 255), 'ExtraBold', 'lm')
    text(d, sub, 230, 250, 30, (219, 234, 254), 'Regular', 'lm')
    y = 430
    for side, s, k, kind in msgs:
        if k <= 0:
            continue
        f = font(38, 'Regular')
        lines = wrap(s, f, 620)
        h = 60 + 52 * len(lines) + (150 if kind == 'link' else 0)
        w = max(f.getlength(x) for x in lines) + 70
        if kind == 'link':
            w = 700
        x0 = 60 if side == 'l' else W - 60 - w
        dy = (1 - ease(k)) * 40
        fill = (255, 255, 255, int(255 * k)) if side == 'l' else (219, 234, 254, int(255 * k))
        d.rounded_rectangle((x0, y + dy, x0 + w, y + dy + h), 30, fill=fill)
        for j, line in enumerate(lines):
            d.text((x0 + 35, y + dy + 55 + j * 52), line, font=f, fill=(17, 24, 39, int(255 * k)), anchor='lm')
        if kind == 'link':
            ly = y + dy + 60 + 52 * len(lines)
            d.rounded_rectangle((x0 + 25, ly, x0 + w - 25, ly + 120), 18, fill=(241, 245, 249, int(255 * k)))
            d.rounded_rectangle((x0 + 45, ly + 20, x0 + 125, ly + 100), 14, fill=(251, 191, 36, int(255 * k)))
            d.text((x0 + 150, ly + 42), 'Bình chọn ảnh đẹp', font=font(34, 'SemiBold'), fill=(17, 24, 39, int(255 * k)), anchor='lm')
            d.text((x0 + 150, ly + 86), 'binhchon-…', font=font(30, 'Regular'), fill=(100, 116, 139, int(255 * k)), anchor='lm')
        y += h + 30
    d.rectangle((0, H - 230, W, H), fill=(255, 255, 255))
    d.rounded_rectangle((40, H - 200, W - 160, H - 110), 45, fill=(241, 245, 249))
    text(d, 'Tin nhắn', 90, H - 155, 36, (148, 163, 184), 'Regular', 'lm')
    return img


def handset(img, cx, cy, ang, col=(255, 255, 255)):
    """Ống nghe điện thoại (nút gọi/tắt), vẽ trên lớp riêng rồi xoay ang độ."""
    lay = Image.new('L', (140, 140), 0)
    d = ImageDraw.Draw(lay)
    d.arc((18, 48, 122, 128), 205, 335, fill=255, width=22)
    for x0 in (16, 90):
        d.rounded_rectangle((x0, 66, x0 + 34, 92), 9, fill=255)
    lay = lay.rotate(ang, resample=Image.BICUBIC, center=(70, 72))
    img.paste(col, (int(cx) - 70, int(cy) - 72), lay)


# ── Màn hình cuộc gọi (vẽ lại, không có người: chỉ ô chữ cái thay ảnh đại diện) ──
def call_screen(name, sub, t=0.0, letter=None, timer=None, ring=True, end_k=0.0, dark=(15, 23, 42)):
    img = grad(dark, (30, 64, 175))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    cx, cy = W / 2, 640
    if ring:
        for j in range(3):
            u = (t / 1.2 + j / 3.0) % 1.0
            r = 150 + 170 * u
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, int(110 * (1 - u))), width=6)
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=(191, 219, 254))
    text(d, letter or name[:1], cx, cy, 130, CBLUE, 'ExtraBold')
    text(d, name, cx, 880, 72, (255, 255, 255), 'ExtraBold')
    text(d, timer if timer is not None else sub, cx, 970, 42, (203, 213, 225), 'SemiBold')
    by = 1520
    d.ellipse((W / 2 - 330 - 85, by - 85, W / 2 - 330 + 85, by + 85), fill=(239, 68, 68))
    d.ellipse((W / 2 + 330 - 85, by - 85, W / 2 + 330 + 85, by + 85), fill=(34, 197, 94))
    handset(img, W / 2 - 330, by, 0)      # tắt: ống nghe nằm ngang
    handset(img, W / 2 + 330, by, -135)   # nghe: ống nghe nghiêng
    if end_k > 0:
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(170 * end_k)))
        pill(d, W / 2, 760, 'Cuộc gọi đã kết thúc', 46, fill=(255, 255, 255, int(235 * end_k)), col=SLATE)
    return img


# ── Điện thoại vẽ dáng chung (không logo) ──
def phone_back(img, cx, cy, wpx, col=(203, 213, 225), glow=0.0):
    hpx = wpx * 2.05
    d = ImageDraw.Draw(img, 'RGBA')
    if glow > 0:
        for k in range(6):
            g = 14 * k
            d.rounded_rectangle((cx - wpx / 2 - g, cy - hpx / 2 - g, cx + wpx / 2 + g, cy + hpx / 2 + g), 80 + g,
                                outline=(56, 189, 248, int(70 * glow * (1 - k / 6))), width=12)
    d.rounded_rectangle((cx - wpx / 2, cy - hpx / 2, cx + wpx / 2, cy + hpx / 2), 80, fill=col)
    bx, by = cx - wpx / 2 + 40, cy - hpx / 2 + 40
    d.rounded_rectangle((bx, by, bx + wpx * 0.42, by + wpx * 0.42), 50, fill=tuple(max(0, c - 40) for c in col))
    for (ox, oy) in ((0.12, 0.12), (0.12, 0.29), (0.29, 0.2)):
        r = wpx * 0.07
        d.ellipse((bx + wpx * ox - r, by + wpx * oy - r, bx + wpx * ox + r, by + wpx * oy + r), fill=(30, 41, 59))


def scenery(w, h, shift=(0, 0), t=0.0):
    """Phong cảnh vẽ (trời, mặt trời, đồi, đường) để minh họa khung hình camera. Không người."""
    img = Image.new('RGB', (w, h), (125, 211, 252))
    d = ImageDraw.Draw(img)
    sx, sy = shift
    for y in range(0, h, 8):
        d.rectangle((0, y, w, y + 8), fill=mixc((56, 189, 248), (186, 230, 253), y / h))
    d.ellipse((w * 0.68 + sx - 70, h * 0.18 + sy - 70, w * 0.68 + sx + 70, h * 0.18 + sy + 70), fill=(253, 224, 71))
    d.polygon([(-200 + sx, h * 0.62 + sy), (w * 0.3 + sx, h * 0.36 + sy), (w * 0.7 + sx, h * 0.6 + sy),
               (w + 200 + sx, h * 0.45 + sy), (w + 200 + sx, h + 400), (-200 + sx, h + 400)], fill=(74, 222, 128))
    d.polygon([(w * 0.42 + sx, h + 400), (w * 0.5 + sx, h * 0.6 + sy), (w * 0.56 + sx, h * 0.6 + sy),
               (w * 0.78 + sx, h + 400)], fill=(148, 163, 184))
    d.rectangle((w * 0.16 + sx, h * 0.5 + sy, w * 0.3 + sx, h * 0.64 + sy), fill=(254, 243, 199))
    d.polygon([(w * 0.14 + sx, h * 0.5 + sy), (w * 0.23 + sx, h * 0.42 + sy), (w * 0.32 + sx, h * 0.5 + sy)], fill=(239, 68, 68))
    return img

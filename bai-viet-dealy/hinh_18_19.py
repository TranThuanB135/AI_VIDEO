"""Motif cho bài và tin ngày 18/12 và 19/12/2026. Tự vẽ bằng Pillow.

lam_anh.py nạp file này và gắn sẵn: motif, font, wrap, wtext, draw_text, fit_font, MUTED, WHITE.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter


def _glow(img, pts, color, r=60, blur=28):
    """Vầng sáng mờ quanh các điểm (x, y)."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for x, y in pts:
        ld.ellipse([x - r, y - r, x + r, y + r], fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    img.paste(layer, (0, 0), layer)


def _dark(c, k=0.7):
    c = c.lstrip("#")
    return "#" + "".join("%02X" % int(int(c[i:i + 2], 16) * k) for i in (0, 2, 4))


def _center_text(d, cx, y, text, f, fill):
    d.text((cx - d.textlength(text, font=f) / 2, y), text, font=f, fill=fill)


def _arrow(d, x0, y, x1, color, w=14, head=30):
    d.line([x0, y, x1 - head, y], fill=color, width=w)
    d.polygon([(x1 - head, y - head * 0.9), (x1, y), (x1 - head, y + head * 0.9)], fill=color)


def _check(d, cx, cy, r=56, bg="#22C55E"):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    k = r / 70
    d.line([cx - 36 * k, cy, cx - 8 * k, cy + 30 * k, cx + 40 * k, cy - 30 * k], fill="#FFFFFF",
           width=max(6, int(18 * k)), joint="curve")


# ---------- 18/12 ----------
@motif("b_bong_bong")
def b_bubble(img, d, box, acc, chu="Chào Siri!", phu="Tiếng Việt"):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    bw, bh = 600, 250
    L, T = x0 + 30, cy - bh // 2 - 20
    d.rounded_rectangle([L, T, L + bw, T + bh], radius=60, fill="#FFFFFF")
    d.polygon([(L + 90, T + bh - 10), (L + 60, T + bh + 70), (L + 190, T + bh - 10)], fill="#FFFFFF")
    f = fit_font(d, chu, "x", 96, bw - 80, 1, 50)
    _center_text(d, L + bw / 2, T + bh / 2 - f.size * 0.62, chu, f, "#0B1630")
    # sóng âm
    bx = L + bw + 70
    for i, h in enumerate((90, 170, 250, 150, 210, 110, 60)):
        xx = bx + i * 40
        d.rounded_rectangle([xx, cy - h // 2 - 20, xx + 22, cy + h // 2 - 20], radius=11, fill=acc)
    f = font("x", 40)
    _center_text(d, bx + 130, cy + 130, phu, f, WHITE)


@motif("b_dong_ho_mat_sau")
def b_watch_back(img, d, box, acc, ghi="30–210 nhịp/phút"):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    cx = x0 + 230
    bw, bh = 330, 380
    # dây đeo
    d.rounded_rectangle([cx - 120, y0 - 10, cx + 120, cy], radius=30, fill="#24413A")
    d.rounded_rectangle([cx - 120, cy, cx + 120, y1 + 10], radius=30, fill="#24413A")
    # thân đồng hồ (mặt sau)
    d.rounded_rectangle([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], radius=80, fill="#1F2937",
                        outline="#9CA3AF", width=6)
    d.ellipse([cx - 125, cy - 125, cx + 125, cy + 125], fill="#111827", outline="#374151", width=6)
    leds = [(cx - 45, cy - 45), (cx + 45, cy - 45), (cx - 45, cy + 45), (cx + 45, cy + 45)]
    _glow(img, leds, (34, 255, 120, 170), r=46, blur=22)
    for x, y in leds:
        d.ellipse([x - 20, y - 20, x + 20, y + 20], fill="#4ADE80")
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill="#DCFCE7")
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill="#374151")
    # đường nhịp tim
    px = cx + bw // 2 + 50
    base = cy + 10
    pts, x = [], px
    seg = [(0, 0), (40, 0), (55, -30), (70, 0), (90, 0), (105, 40), (125, -140), (145, 70), (160, 0), (200, 0)]
    for rep in range(2):
        for dx, dy in seg:
            pts.append((x + dx, base + dy))
        x += 200
    d.line(pts, fill=acc, width=10, joint="curve")
    f = font("x", 42)
    d.text((px, base + 110), ghi, font=f, fill=WHITE)


@motif("b_ba_cham_led")
def b_leds(img, d, box, acc, lo=True):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2 - 20
    r = 92
    xs = [x0 + 110, x0 + 340, x0 + 570]
    cols = [("#EF4444", (239, 68, 68, 190), "ĐỎ"), ("#22C55E", (34, 197, 94, 190), "XANH LÁ"),
            (None, None, "?" if lo else "XANH DƯƠNG")]
    if not lo:
        cols[2] = ("#3B82F6", (59, 130, 246, 200), "XANH DƯƠNG")
    _glow(img, [(x, cy) for x, c in zip(xs, cols) if c[0]], (255, 255, 255, 40), r=r + 30, blur=30)
    for x, (c, gc, lab) in zip(xs, cols):
        if c:
            _glow(img, [(x, cy)], gc, r=r + 20, blur=30)
            d.ellipse([x - r, cy - r, x + r, cy + r], fill=c)
            d.ellipse([x - r + 26, cy - r + 22, x - r + 70, cy - r + 60], fill=(255, 255, 255))
        else:
            d.ellipse([x - r, cy - r, x + r, cy + r], outline=acc, width=10)
            f = font("x", 130)
            _center_text(d, x, cy - 82, "?", f, acc)
        f = font("x", 32)
        _center_text(d, x, cy + r + 24, lab if c else "MÀU NÀO?", f, WHITE)
    # = bóng trắng
    ex = x0 + 700
    f = font("x", 90)
    d.text((ex, cy - 60), "=", font=f, fill=WHITE)
    bx = x0 + 860
    _glow(img, [(bx, cy - 20)], (255, 255, 240, 200), r=80, blur=26)
    d.ellipse([bx - 66, cy - 86, bx + 66, cy + 46], fill="#FFFDF2")
    d.rectangle([bx - 30, cy + 40, bx + 30, cy + 90], fill="#9CA3AF")
    for k in range(3):
        d.line([bx - 30, cy + 52 + k * 13, bx + 30, cy + 52 + k * 13], fill="#6B7280", width=4)
    f = font("x", 32)
    _center_text(d, bx, cy + r + 24, "TRẮNG", f, WHITE)


@motif("b_sac_du_phong")
def b_powerbank(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # hai cục sạc
    for k, (dx, dy) in enumerate(((0, -40), (60, 30))):
        L, T = x0 + 30 + dx, cy - 150 + dy
        d.rounded_rectangle([L, T, L + 230, T + 330], radius=34, fill="#374151" if k == 0 else "#1F2937",
                            outline="#9CA3AF", width=5)
        for i in range(4):
            d.ellipse([L + 60 + i * 32, T + 40, L + 78 + i * 32, T + 58], fill="#4ADE80" if i < 3 else "#4B5563")
        if k == 1:
            f = font("x", 34)
            _center_text(d, L + 115, T + 140, "20.000", f, WHITE)
            f = font("s", 30)
            _center_text(d, L + 115, T + 182, "mAh", f, MUTED)
            _center_text(d, L + 115, T + 226, "3,7 V", f, MUTED)
    f = font("x", 70)
    d.text((x0 + 330, cy - 200), "x2", font=f, fill=acc)
    # mũi tên
    _arrow(d, x0 + 380, cy + 20, x0 + 520, acc)
    # vali xách tay
    L, T = x0 + 560, cy - 130
    w, h = 260, 300
    d.rounded_rectangle([L + 80, T - 70, L + w - 80, T + 10], radius=20, outline="#E5E7EB", width=14)
    d.rounded_rectangle([L, T, L + w, T + h], radius=36, fill=acc)
    for i in (1, 2):
        d.line([L + i * w // 3, T + 20, L + i * w // 3, T + h - 20], fill=_dark(acc), width=10)
    for wx in (L + 50, L + w - 50):
        d.ellipse([wx - 22, T + h - 4, wx + 22, T + h + 40], fill="#111827")
    f = font("x", 34)
    _center_text(d, L + w / 2, T + h + 60, "XÁCH TAY", f, WHITE)
    _check(d, L + w + 20, T + 20, r=48)


@motif("b_man_hinh_khoa")
def b_lockscreen(img, d, box, acc, gio="9:41"):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    pw, ph = 420, (y1 - y0)
    L, T = cx - pw // 2, y0
    d.rounded_rectangle([L, T, L + pw, T + ph], radius=64, fill="#000000", outline="#4B5563", width=8)
    d.rounded_rectangle([cx - 70, T + 28, cx + 70, T + 64], radius=18, fill="#1F2937")
    # ổ khóa nhỏ
    d.rounded_rectangle([cx - 20, T + 110, cx + 20, T + 142], radius=6, fill=WHITE)
    d.arc([cx - 14, T + 88, cx + 14, T + 122], 180, 360, fill=WHITE, width=6)
    f = font("x", 190)
    _center_text(d, cx, T + 170, gio, f, WHITE)
    d.rounded_rectangle([cx - 80, T + ph - 44, cx + 80, T + ph - 34], radius=5, fill="#9CA3AF")


@motif("b_nfc")
def b_nfc(img, d, box, acc, khoang="? cm"):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # máy POS bên phải
    R = x1 - 40
    L = R - 300
    d.rounded_rectangle([L, cy - 220, R, cy + 220], radius=36, fill="#E5E7EB")
    d.rounded_rectangle([L + 30, cy - 190, R - 30, cy - 40], radius=18, fill="#1F2937")
    f = font("x", 40)
    _center_text(d, (L + R) / 2, cy - 140, "THANH TOÁN", font("x", 32), "#4ADE80")
    for r in range(3):
        for c in range(3):
            xx, yy = L + 60 + c * 70, cy + r * 60
            d.rounded_rectangle([xx, yy, xx + 50, yy + 42], radius=10, fill="#9CA3AF")
    # điện thoại bên trái
    pw, ph = 230, 440
    PL = x0 + 40
    d.rounded_rectangle([PL, cy - ph // 2, PL + pw, cy + ph // 2], radius=40, fill="#111827", outline="#E5E7EB",
                        width=6)
    d.rounded_rectangle([PL + 16, cy - ph // 2 + 16, PL + pw - 16, cy + ph // 2 - 16], radius=28, fill="#1D4ED8")
    # sóng NFC
    sx = PL + pw + 20
    for i in range(3):
        rr = 40 + i * 40
        d.arc([sx - rr, cy - rr - 120, sx + rr, cy + rr - 120], -50, 50, fill=acc, width=10)
    # thước đo khoảng cách
    a, b = PL + pw + 20, L - 20
    yy = cy + 150
    d.line([a, yy, b, yy], fill=WHITE, width=6)
    for xx in (a, b):
        d.line([xx, yy - 26, xx, yy + 26], fill=WHITE, width=6)
    f = fit_font(d, khoang, "x", 72, b - a - 10, 1, 40)
    _center_text(d, (a + b) / 2, yy - f.size - 30, khoang, f, acc)


# ---------- 19/12 ----------
@motif("b_xe_khach")
def b_bus(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2 + 30
    L, R = x0 + 10, x0 + 600
    T, B = cy - 150, cy + 110
    d.rounded_rectangle([L, T, R, B], radius=40, fill="#E5E7EB")
    d.rectangle([L, B - 70, R, B - 50], fill=acc)
    for i in range(5):
        wx = L + 30 + i * 95
        d.rounded_rectangle([wx, T + 30, wx + 80, T + 120], radius=12, fill="#1E3A8A")
    d.rounded_rectangle([R - 90, T + 30, R - 25, B - 20], radius=12, fill="#1E3A8A")
    for wx in (L + 110, R - 150):
        d.ellipse([wx - 50, B - 40, wx + 50, B + 60], fill="#111827")
        d.ellipse([wx - 20, B - 10, wx + 20, B + 30], fill="#9CA3AF")
    # vé điện tử
    TL, TT = x0 + 650, cy - 250
    tw, th = 280, 400
    d.rounded_rectangle([TL, TT, TL + tw, TT + th], radius=30, fill=WHITE)
    d.rounded_rectangle([TL, TT, TL + tw, TT + 80], radius=30, fill=acc)
    d.rectangle([TL, TT + 50, TL + tw, TT + 80], fill=acc)
    f = font("x", 30)
    _center_text(d, TL + tw / 2, TT + 22, "VÉ ĐIỆN TỬ", f, "#111827")
    rnd = random.Random(19)
    q, qs = 9, 20
    QL, QT = TL + (tw - q * qs) // 2, TT + 120
    for r in range(q):
        for c in range(q):
            corner = (r < 3 and c < 3) or (r < 3 and c >= q - 3) or (r >= q - 3 and c < 3)
            if corner or rnd.random() < 0.45:
                d.rectangle([QL + c * qs, QT + r * qs, QL + c * qs + qs - 2, QT + r * qs + qs - 2], fill="#111827")
    for k in range(2):
        d.rounded_rectangle([TL + 40, TT + 320 + k * 34, TL + tw - 40 - k * 70, TT + 336 + k * 34], radius=8,
                            fill="#D1D5DB")


@motif("b_song_nguoc")
def b_waves(img, d, box, acc):
    x0, y0, x1, y1 = box
    h = (y1 - y0) // 3
    L, R = x0 + 270, x1 - 10
    rows = [("TIẾNG ỒN", "#38BDF8", 1, ""), ("SÓNG NGƯỢC", "#FB923C", -1, "+"), ("YÊN LẶNG", WHITE, 0, "=")]
    fl = font("x", 34)
    fs = font("x", 64)
    for i, (lab, col, sgn, sign) in enumerate(rows):
        cy = y0 + h * i + h // 2
        d.text((x0, cy - 20), lab, font=fl, fill=col)
        if sign:
            _center_text(d, L - 40, cy - h // 2 - fs.size * 0.62, sign, fs, acc)
        pts = [(x, cy - sgn * 55 * math.sin((x - L) / (R - L) * 4 * math.pi)) for x in range(L, R, 4)]
        d.line(pts, fill=col, width=10, joint="curve")


@motif("b_dong_ho_thach_anh")
def b_quartz(img, d, box, acc, so="? lần/giây"):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    r = min(165, (y1 - y0) // 2 - 30)
    cy -= 20
    cx = x0 + r + 20
    d.ellipse([cx - r - 18, cy - r - 18, cx + r + 18, cy + r + 18], fill="#9CA3AF")
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#F9FAFB")
    for k in range(60):
        a = k * math.pi / 30
        o, i = r - 14, r - (40 if k % 5 == 0 else 24)
        d.line([cx + o * math.sin(a), cy - o * math.cos(a), cx + i * math.sin(a), cy - i * math.cos(a)],
               fill="#111827", width=8 if k % 5 == 0 else 3)
    for ang, ln, w, col in ((300, 0.5, 14, "#111827"), (60, 0.72, 10, "#111827"), (150, 0.82, 5, "#E63946")):
        a = math.radians(ang)
        d.line([cx, cy, cx + r * ln * math.sin(a), cy - r * ln * math.cos(a)], fill=col, width=w)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill="#E63946")
    # tinh thể thạch anh (âm thoa nhỏ)
    qx = cx + r + 150
    _glow(img, [(qx + 70, cy - 20)], (200, 220, 255, 90), r=90, blur=30)
    d.rounded_rectangle([qx, cy - 130, qx + 40, cy + 60], radius=12, fill="#E0E7FF")
    d.rounded_rectangle([qx + 100, cy - 130, qx + 140, cy + 60], radius=12, fill="#E0E7FF")
    d.rounded_rectangle([qx, cy + 20, qx + 140, cy + 100], radius=14, fill="#C7D2FE")
    for side in (-1, 1):
        bx = qx + 70 + side * 120
        for k in range(3):
            d.arc([bx - 30 - k * 22, cy - 80 - k * 22, bx + 30 + k * 22, cy + k * 22 - 20],
                  -40 if side > 0 else 140, 40 if side > 0 else 220, fill=acc, width=6)
    f = fit_font(d, so, "x", 54, x1 - (qx - 60), 1, 36)
    _center_text(d, qx + 70, cy + 120, so, f, acc)


@motif("b_khong_lam_phien")
def b_dnd(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    pw, ph = 280, (y1 - y0) - 20
    PL, PT = x0 + 40, y0 + 10
    scr = "#1E1B4B"
    d.rounded_rectangle([PL, PT, PL + pw, PT + ph], radius=48, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([PL + 16, PT + 16, PL + pw - 16, PT + ph - 16], radius=34, fill=scr)
    mx, my, mr = PL + pw // 2 - 10, PT + ph // 2 - 10, 72
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill="#FDE68A")
    d.ellipse([mx - mr + 40, my - mr - 20, mx + mr + 40, my + mr - 20], fill=scr)
    # sóng chuông
    for i in range(3):
        rr = 40 + i * 38
        d.arc([PL + pw + 10 - rr, PT + 50 - rr, PL + pw + 10 + rr, PT + 50 + rr], -70, 10, fill=acc, width=9)
    # hai cuộc gọi
    RX = x0 + 460
    f = font("x", 36)
    fs = font("s", 32)
    d.rounded_rectangle([RX, cy - 170, x1, cy - 70], radius=50, fill="#374151")
    d.text((RX + 36, cy - 144), "Gọi lần 1: im lặng", font=f, fill=MUTED)
    d.rounded_rectangle([RX, cy + 30, x1, cy + 130], radius=50, fill=acc)
    d.text((RX + 36, cy + 56), "Gọi lần 2: đổ chuông", font=f, fill="#111827")
    # mũi tên dọc + 3 phút
    ax = RX + 60
    d.line([ax, cy - 62, ax, cy + 4], fill=WHITE, width=8)
    d.polygon([(ax - 18, cy + 4), (ax + 18, cy + 4), (ax, cy + 26)], fill=WHITE)
    d.text((ax + 34, cy - 44), "trong vòng 3 phút", font=fs, fill=WHITE)


@motif("b_binh_ca_phe")
def b_coffee(img, d, box, acc):
    x0, y0, x1, y1 = box
    B = y1 - 20
    # bình cà phê (bên phải)
    cx = x0 + 650
    w = 300
    d.rounded_rectangle([cx - w // 2 - 40, B - 50, cx + w // 2 + 40, B], radius=14, fill="#374151")
    top = B - 380
    body = [(cx - 70, top + 60), (cx + 70, top + 60), (cx + w // 2, B - 140), (cx + w // 2 - 20, B - 60),
            (cx - w // 2 + 20, B - 60), (cx - w // 2, B - 140)]
    d.polygon(body, fill="#DCEFF7")
    coffee = [(cx - w // 2 + 8, B - 160), (cx + w // 2 - 8, B - 160), (cx + w // 2 - 20, B - 60),
              (cx - w // 2 + 20, B - 60)]
    d.polygon(coffee, fill="#5B3A1E")
    d.polygon(body, outline="#E5E7EB", width=6)
    d.rounded_rectangle([cx - 80, top + 10, cx + 80, top + 64], radius=14, fill="#111827")
    d.rounded_rectangle([cx + w // 2 - 20, top + 110, cx + w // 2 + 60, top + 260], radius=24, outline="#111827",
                        width=22)
    # máy quay (bên trái) chĩa vào bình
    CL, CT = x0 + 10, y0 + 60
    d.rounded_rectangle([CL, CT, CL + 220, CT + 150], radius=18, fill="#9CA3AF")
    d.rectangle([CL + 220, CT + 40, CL + 280, CT + 110], fill="#6B7280")
    d.ellipse([CL + 40, CT + 30, CL + 130, CT + 120], fill="#1F2937")
    d.ellipse([CL + 62, CT + 52, CL + 108, CT + 98], fill="#60A5FA")
    d.rectangle([CL + 90, CT + 150, CL + 130, B], fill="#4B5563")
    d.rectangle([CL + 40, B - 20, CL + 180, B], fill="#4B5563")
    # tầm nhìn (nét đứt)
    sx, sy = CL + 280, CT + 75
    for tx, ty in ((cx - w // 2, top + 100), (cx - w // 2 + 10, B - 70)):
        n = 12
        for k in range(0, n, 2):
            a, b = k / n, (k + 1) / n
            d.line([sx + (tx - sx) * a, sy + (ty - sy) * a, sx + (tx - sx) * b, sy + (ty - sy) * b], fill=acc,
                   width=6)
    f = font("x", 64)
    d.text((CL, CT + 180), "1991", font=f, fill=acc)


@motif("b_dns")
def b_dns(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2 - 20
    # tên miền
    f = font("x", 36)
    t = "google.com"
    tw = d.textlength(t, font=f)
    d.rounded_rectangle([x0, cy - 50, x0 + tw + 50, cy + 50], radius=50, fill=WHITE)
    d.text((x0 + 25, cy - 22), t, font=f, fill="#111827")
    _center_text(d, x0 + (tw + 50) / 2, cy + 80, "tên dễ nhớ", font("s", 32), MUTED)
    a0 = x0 + tw + 70
    _arrow(d, a0, cy, a0 + 80, acc, w=12, head=26)
    # danh bạ
    BL = a0 + 100
    bw, bh = 180, 250
    d.rounded_rectangle([BL, cy - bh // 2, BL + bw, cy + bh // 2], radius=16, fill=acc)
    d.rectangle([BL, cy - bh // 2, BL + 30, cy + bh // 2], fill=_dark(acc, 0.6))
    d.rounded_rectangle([BL + 14, cy - bh // 2 + 8, BL + bw - 8, cy + bh // 2 - 8], radius=12, outline=_dark(acc, 0.8),
                        width=3)
    _center_text(d, BL + bw / 2 + 12, cy - 60, "DNS", font("x", 60), "#111827")
    for k in range(3):
        d.line([BL + 60, cy + 30 + k * 30, BL + bw - 30, cy + 30 + k * 30], fill=_dark(acc, 0.6), width=6)
    _center_text(d, BL + bw / 2, cy + bh // 2 + 24, "danh bạ", font("s", 32), MUTED)
    a1 = BL + bw + 20
    _arrow(d, a1, cy, a1 + 80, acc, w=12, head=26)
    # dãy số
    RL = a1 + 100
    RR = x1
    d.rounded_rectangle([RL, cy - 50, RR, cy + 50], radius=50, fill="#111827", outline=WHITE, width=4)
    fdots = fit_font(d, "•••.•••.•.•", "x", 44, RR - RL - 70, 1, 24)
    _center_text(d, (RL + RR) / 2, cy - fdots.size * 0.62, "•••.•••.•.•", fdots, WHITE)
    _center_text(d, (RL + RR) / 2, cy + 80, "địa chỉ IP", font("s", 32), MUTED)


@motif("b_sim_esim")
def b_sim(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # SIM thẻ
    L, T = x0 + 30, cy - 200
    w, h = 300, 400
    d.polygon([(L, T + 80), (L + 80, T), (L + w, T), (L + w, T + h), (L, T + h)], fill="#F3F4F6")
    d.rounded_rectangle([L + 70, T + 120, L + w - 70, T + 300], radius=20, fill="#E9B949")
    for k in (1, 2):
        d.line([L + 70, T + 120 + k * 60, L + w - 70, T + 120 + k * 60], fill="#A07818", width=5)
    d.line([L + w // 2, T + 120, L + w // 2, T + 300], fill="#A07818", width=5)
    _center_text(d, L + w / 2, T + h + 30, "SIM THẺ", font("x", 44), WHITE)
    # VS
    _center_text(d, (x0 + x1) / 2 - 10, cy - 70, "VS", font("x", 100), acc)
    # điện thoại có chip
    pw, ph = 260, 480
    PR = x1 - 40
    PL = PR - pw
    PT = cy - ph // 2 - 20
    d.rounded_rectangle([PL, PT, PR, PT + ph], radius=44, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([PL + 16, PT + 16, PR - 16, PT + ph - 16], radius=30, fill="#1F2937")
    ccx, ccy = (PL + PR) // 2, PT + ph // 2
    _glow(img, [(ccx, ccy)], (124, 240, 200, 110), r=70, blur=24)
    d.rounded_rectangle([ccx - 55, ccy - 55, ccx + 55, ccy + 55], radius=14, fill=acc)
    for k in range(4):
        for s in (-1, 1):
            d.line([ccx - 40 + k * 27, ccy + s * 55, ccx - 40 + k * 27, ccy + s * 80], fill=acc, width=6)
            d.line([ccx + s * 55, ccy - 40 + k * 27, ccx + s * 80, ccy - 40 + k * 27], fill=acc, width=6)
    _center_text(d, (PL + PR) / 2, T + h + 30, "eSIM", font("x", 44), WHITE)


@motif("b_404")
def b_404(img, d, box, acc, so="404"):
    x0, y0, x1, y1 = box
    f = font("x", 300)
    tw = d.textlength(so, font=f)
    cx = (x0 + x1) / 2
    ty = y0 + 40
    d.text((cx - tw / 2, ty), so, font=f, fill=acc)
    # kính lúp
    mx, my, mr = int(cx + 150), int(ty + 420), 100
    d.line([mx + 70, my + 70, mx + 190, my + 190], fill=WHITE, width=36)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], outline=WHITE, width=26)
    f2 = font("x", 110)
    _center_text(d, mx, my - 70, "?", f2, WHITE)

"""Motif cho ngày 20/12 (tự vẽ bằng Pillow). Tên bắt đầu bằng c_.
Loader nạp sẵn: motif, font, wrap, wtext, draw_text, fit_font, MUTED, WHITE.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

def _jp(size):
    for p in ("/usr/share/fonts/truetype/fonts-japanese-gothic.ttf",
              "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return None

def _ctext(d, cx, y, t, f, fill):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill)

def _wifi_off(d, cx, cy, r, col, slash="#E63946", bg=None):
    if bg:
        d.ellipse([cx - r - 18, cy - r - 18, cx + r + 18, cy + r + 18], fill=bg)
    by = cy + r * 0.55
    for k, rr in enumerate((r * 1.0, r * 0.68, r * 0.36)):
        d.arc([cx - rr, by - rr, cx + rr, by + rr], 225, 315, fill=col, width=max(6, int(r * 0.13)))
    d.ellipse([cx - r * 0.1, by - r * 0.1, cx + r * 0.1, by + r * 0.1], fill=col)
    d.line([cx - r * 0.8, cy - r * 0.75, cx + r * 0.8, cy + r * 0.75], fill=slash, width=max(8, int(r * 0.16)))

def _bubble(d, x, y, w, h, fill, tail="left"):
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2 if h < 120 else 36, fill=fill)
    if tail == "left":
        d.polygon([(x + 40, y + h - 6), (x + 20, y + h + 34), (x + 90, y + h - 6)], fill=fill)
    else:
        d.polygon([(x + w - 40, y + h - 6), (x + w - 20, y + h + 34), (x + w - 90, y + h - 6)], fill=fill)


# ---------- Bài 12: Google Dịch không cần mạng ----------
@motif("c_dich_offline")
def c_dich_offline(img, d, box, acc):
    x0, y0, x1, y1 = box
    # máy bay
    px, py = x0 + 150, y0 + 150
    s = 1.0
    body = [(-120, -18), (110, -18), (150, 0), (110, 18), (-120, 18)]
    def rot(pts, a, ox, oy):
        ca, sa = math.cos(a), math.sin(a)
        return [(ox + p[0] * ca - p[1] * sa, oy + p[0] * sa + p[1] * ca) for p in pts]
    a = -0.45
    d.polygon(rot([(-10, -10), (40, -10), (-40, -120), (-75, -120)], a, px, py), fill="#E5E7EB")
    d.polygon(rot([(-10, 10), (40, 10), (-40, 120), (-75, 120)], a, px, py), fill="#E5E7EB")
    d.polygon(rot([(-105, -5), (-80, -5), (-110, -55), (-128, -55)], a, px, py), fill="#E5E7EB")
    d.polygon(rot([(-105, 5), (-80, 5), (-110, 55), (-128, 55)], a, px, py), fill="#E5E7EB")
    d.polygon(rot(body, a, px, py), fill="#FFFFFF")
    for i in range(4):
        wx = -60 + i * 35
        d.ellipse([q - 6 for q in rot([(wx, 0)], a, px, py)[0]] + [q + 6 for q in rot([(wx, 0)], a, px, py)[0]], fill="#1F6FEB")
    # vệt bay chấm chấm
    for i in range(6):
        tx, ty = px - 170 - i * 4, py + 90 + i * 34
        d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill=(255, 255, 255, 90) if False else "#5B6B95")
    # wifi gạch
    _wifi_off(d, x0 + 150, y1 - 120, 80, "#C9D3E8", bg="#0E1D42")
    # bong bóng chữ
    bx = x0 + 360; bw = (x1 - 20) - bx
    f = font("x", 64)
    fj = _jp(64)
    items = [("Xin chào", f, acc, "#111827"), ("Hello", f, "#FFFFFF", "#111827"),
             ("こんにちは" if fj else "Bonjour", fj or f, "#7CF0C8", "#0B3B2E")]
    by = y0 + 10
    hh = 112
    gap = (y1 - y0 - 3 * hh - 30) // 2
    for i, (t, ff, bg, fg) in enumerate(items):
        w = int(d.textlength(t, font=ff)) + 100
        xx = bx + (0 if i % 2 == 0 else bw - w)
        _bubble(d, xx, by, w, hh, bg, "left" if i % 2 == 0 else "right")
        d.text((xx + 50, by + (hh - ff.size) // 2 - 6), t, font=ff, fill=fg)
        by += hh + gap


# ---------- Bài 13: máy chủ dưới đáy biển ----------
@motif("c_may_chu_bien")
def c_may_chu_bien(img, d, box, acc):
    x0, y0, x1, y1 = box
    real = img
    img = img.copy()
    d = ImageDraw.Draw(img)
    # khung nước
    sea = Image.new("RGB", (x1 - x0, y1 - y0))
    sd = ImageDraw.Draw(sea)
    a, b = (18, 92, 140), (6, 32, 60)
    for yy in range(y1 - y0):
        t = yy / (y1 - y0 - 1)
        sd.line([(0, yy), (x1 - x0, yy)], fill=tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    img.paste(sea, (x0, y0))
    W, H = x1 - x0, y1 - y0
    # tia sáng
    for k in range(4):
        sx = x0 + 120 + k * 230
        d.polygon([(sx, y0 + 4), (sx + 60, y0 + 4), (sx - 40, y0 + H * 0.55), (sx - 110, y0 + H * 0.55)], fill=(30, 110, 160))
    # đáy biển
    fy = y1 - 90
    pts = [(x0, y1)]
    for i in range(0, W + 41, 40):
        pts.append((x0 + i, fy + 14 * math.sin(i / 70)))
    pts.append((x1, y1))
    d.polygon(pts, fill="#C9A86A")
    d.rectangle([x0, y1 - 36, x1, y1], fill="#B8955A")
    # rong biển
    for sx in (x0 + 60, x0 + 95, x1 - 90, x1 - 55):
        pts = [(sx + 14 * math.sin(t / 18), fy + 10 - t) for t in range(0, 150, 6)]
        d.line(pts, fill="#2F9E62", width=12, joint="curve")
    # ống thép nằm ngang trên chân đế
    cx = (x0 + x1) // 2
    tl, tr = cx - 300, cx + 300
    ty, tb = fy - 200, fy - 40
    for lx in (tl + 80, tr - 80):
        d.polygon([(lx - 30, tb), (lx + 30, tb), (lx + 60, fy + 20), (lx - 60, fy + 20)], fill="#4B5563")
    d.rounded_rectangle([tl, ty, tr, tb], radius=(tb - ty) // 2, fill="#9CA3AF", outline="#E5E7EB", width=5)
    for i in range(1, 6):
        xx = tl + i * (tr - tl) // 6
        d.line([xx, ty + 4, xx, tb - 4], fill="#6B7280", width=4)
    # đèn máy chủ
    for i in range(6):
        xx = tl + 40 + i * (tr - tl) // 6
        for j in range(3):
            d.rectangle([xx, ty + 40 + j * 32, xx + 34, ty + 52 + j * 32], fill="#22C55E" if (i + j) % 3 else acc)
    d.ellipse([tr - 60, ty + 20, tr - 0, tb - 20], fill="#D1D5DB", outline="#6B7280", width=4)
    # nhãn
    f = font("x", 34)
    _ctext(d, cx, ty - 58, "864 MÁY CHỦ", f, "#FFFFFF")
    # bọt khí
    rnd = random.Random(7)
    for k in range(14):
        bx = rnd.randint(tl, tr); by = rnd.randint(y0 + 30, ty - 70); r = rnd.randint(6, 16)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline="#BFE3F5", width=3)
    # cá
    for fx, fy2, s in ((x0 + 120, y0 + 110, 1), (x1 - 300, y0 + 90, -1)):
        d.ellipse([fx - 40, fy2 - 20, fx + 40, fy2 + 20], fill=acc)
        d.polygon([(fx - 36 * s, fy2), (fx - 70 * s, fy2 - 24), (fx - 70 * s, fy2 + 24)], fill=acc)
        d.ellipse([fx + 18 * s - 5, fy2 - 9, fx + 18 * s + 5, fy2 + 1], fill="#111827")
    # thước độ sâu
    rx = x1 - 60
    d.line([rx, y0 + 30, rx, fy - 10], fill="#FFFFFF", width=4)
    for yy in (y0 + 30, fy - 10):
        d.line([rx - 16, yy, rx + 16, yy], fill="#FFFFFF", width=4)
    f2 = font("x", 34)
    t = "~36 m"
    tw = d.textlength(t, font=f2)
    d.rounded_rectangle([rx - tw - 46, (y0 + fy) // 2 - 30, rx - 14, (y0 + fy) // 2 + 30], radius=14, fill="#0B1630")
    d.text((rx - tw - 30, (y0 + fy) // 2 - 22), t, font=f2, fill="#FFFFFF")
    m = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], radius=36, fill=255)
    real.paste(img.crop((x0, y0, x1, y1)), (x0, y0), m)


# ---------- Bài 14: bếp từ ----------
@motif("c_bep_tu")
def c_bep_tu(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    # mặt bếp (phối cảnh)
    gt, gb = y1 - 150, y1 - 20
    d.polygon([(x0 + 110, gt), (x1 - 110, gt), (x1 - 20, gb), (x0 + 20, gb)], fill="#111827", outline="#4B5563")
    d.rectangle([x0 + 20, gb, x1 - 20, gb + 18], fill="#374151")
    # cuộn dây (elip đồng tâm) dưới kính
    for k in range(5):
        rx, ry = 230 - k * 40, 52 - k * 9
        d.ellipse([cx - rx, (gt + gb) // 2 - ry, cx + rx, (gt + gb) // 2 + ry], outline="#B87333", width=6)
    # nồi
    pl, pr = cx - 210, cx + 210
    pb = gt + 8
    pt = pb - 230
    d.rounded_rectangle([pl, pt, pr, pb], radius=26, fill="#D1D5DB")
    d.rectangle([pl, pt, pr, pt + 30], fill="#E5E7EB")
    d.rounded_rectangle([pl - 70, pt + 40, pl + 6, pt + 70], radius=14, fill="#4B5563")
    d.rounded_rectangle([pr - 6, pt + 40, pr + 70, pt + 70], radius=14, fill="#4B5563")
    d.rectangle([pl + 8, pb - 26, pr - 8, pb], fill="#9CA3AF")
    # hơi nước
    for k in (-110, 0, 110):
        pts = [(cx + k + 16 * math.sin(t / 14), pt - 20 - t) for t in range(0, 110, 5)]
        d.line(pts, fill="#E5E7EB", width=8, joint="curve")
    # đường từ trường uốn lượn hai bên
    for side in (-1, 1):
        for k in range(3):
            r = 90 + k * 55
            bx = cx + side * 240
            by = (gt + gb) // 2
            d.arc([bx - r, by - r * 1.15, bx + r, by + r * 0.4], 180 if side < 0 else 270, 270 if side < 0 else 360, fill=acc, width=6)
    # dấu hỏi
    f = font("x", 120)
    d.text((x0 + 30, y0 - 10), "?", font=f, fill=acc)
    d.text((x1 - 30 - d.textlength("?", font=f), y0 - 10), "?", font=f, fill=acc)


# ---------- Bài 15: máy báo khói ----------
def _trefoil(d, cx, cy, r, fg, bg):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    rr = r * 0.85
    for a in (90, 210, 330):
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], a - 30, a + 30, fill=fg)
    d.ellipse([cx - r * 0.24, cy - r * 0.24, cx + r * 0.24, cy + r * 0.24], fill=bg)
    d.ellipse([cx - r * 0.15, cy - r * 0.15, cx + r * 0.15, cy + r * 0.15], fill=fg)

@motif("c_bao_khoi")
def c_bao_khoi(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    # trần nhà
    d.rectangle([x0 - 70, y0, x1 + 70, y0 + 40], fill="#E9E4DA")
    d.line([x0 - 70, y0 + 40, x1 + 70, y0 + 40], fill="#BFB8AA", width=4)
    # máy báo khói nhìn nghiêng
    top = y0 + 40
    d.rounded_rectangle([cx - 230, top, cx + 230, top + 70], radius=20, fill="#F3F4F6")
    d.chord([cx - 230, top - 40, cx + 230, top + 200], 0, 180, fill="#FFFFFF", outline="#D1D5DB", width=4)
    for k in range(-4, 5):
        d.line([cx + k * 40, top + 110, cx + k * 40, top + 140], fill="#9CA3AF", width=6)
    d.ellipse([cx + 150, top + 100, cx + 170, top + 120], fill="#EF4444")
    # khói bốc lên từ góc dưới trái về phía máy
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    rnd = random.Random(3)
    for k in range(16):
        t = k / 15
        sx = x0 + 40 + t * 420 + 40 * math.sin(t * 7)
        sy = y1 - 40 - t * 300
        r = 34 + t * 46 + rnd.randint(-6, 6)
        od.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(190, 190, 200, 150))
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))
    # kính lúp soi vào trong: biểu tượng phóng xạ
    lx, ly, lr = x1 - 210, y1 - 150, 130
    d.line([lx + lr * 0.7, ly + lr * 0.7, lx + lr * 1.25, ly + lr * 1.25], fill="#9CA3AF", width=26)
    d.ellipse([lx - lr - 12, ly - lr - 12, lx + lr + 12, ly + lr + 12], fill="#E5E7EB")
    _trefoil(d, lx, ly, lr, "#111111", "#FFD43B")
    # đường nối từ máy xuống kính lúp
    d.line([cx + 120, top + 160, lx - 40, ly - lr - 10], fill="#E5E7EB", width=5)
    f = font("x", 30)
    t = "Am-241"
    d.text((lx - lr - d.textlength(t, font=f) - 30, ly - 18), t, font=f, fill=acc)


# ---------- Bài 16: iPhone nghe giúp bạn ----------
def _ear(d, cx, cy, s, skin="#FDE2C4", line="#B7794A"):
    # tai nhìn nghiêng: vành tai lớn + dái tai, đường xoắn bên trong
    d.ellipse([cx - 95 * s, cy - 135 * s, cx + 95 * s, cy + 85 * s], fill=skin)
    d.ellipse([cx - 70 * s, cy + 10 * s, cx + 40 * s, cy + 150 * s], fill=skin)
    d.rectangle([cx - 95 * s, cy - 20 * s, cx - 40 * s, cy + 60 * s], fill=skin)
    d.arc([cx - 60 * s, cy - 100 * s, cx + 65 * s, cy + 40 * s], 200, 60, fill=line, width=int(16 * s))
    d.arc([cx - 25 * s, cy - 45 * s, cx + 25 * s, cy + 20 * s], 150, 30, fill=line, width=int(14 * s))
    d.ellipse([cx - 16 * s, cy + 30 * s, cx + 10 * s, cy + 60 * s], fill=line)

@motif("c_tai_song_am")
def c_tai_song_am(img, d, box, acc):
    x0, y0, x1, y1 = box
    # tai + sóng âm (trên)
    ex, ey = x0 + 120, y0 + 115
    _ear(d, ex, ey, 0.82)
    for k in range(3):
        r = 115 + k * 45
        d.arc([ex - r, ey - 20 - r, ex + r, ey - 20 + r], -40, 40, fill=acc, width=10)
    # ba thẻ biểu tượng (dưới, bên phải)
    labels = [("Chuông cửa", "bell"), ("Em bé khóc", "baby"), ("Còi báo động", "siren")]
    cw, ch = 250, 270
    gx = x1 - 3 * cw - 2 * 24
    ty = y1 - ch
    f = font("s", 30)
    for i, (t, kind) in enumerate(labels):
        L = gx + i * (cw + 24)
        d.rounded_rectangle([L, ty, L + cw, ty + ch], radius=28, fill="#FFFFFF")
        cx, cy = L + cw // 2, ty + 100
        if kind == "bell":
            d.chord([cx - 60, cy - 70, cx + 60, cy + 70], 180, 360, fill="#F59E0B")
            d.rectangle([cx - 60, cy, cx + 60, cy + 30], fill="#F59E0B")
            d.rounded_rectangle([cx - 80, cy + 26, cx + 80, cy + 46], radius=10, fill="#D97706")
            d.ellipse([cx - 16, cy + 44, cx + 16, cy + 74], fill="#D97706")
            d.ellipse([cx - 10, cy - 84, cx + 10, cy - 64], fill="#D97706")
        elif kind == "baby":
            d.ellipse([cx - 66, cy - 66, cx + 66, cy + 66], fill="#FDE2C4")
            d.arc([cx - 40, cy - 22, cx - 10, cy - 2], 200, 340, fill="#111827", width=6)
            d.arc([cx + 10, cy - 22, cx + 40, cy - 2], 200, 340, fill="#111827", width=6)
            d.ellipse([cx - 20, cy + 14, cx + 20, cy + 46], fill="#B91C1C")
            d.ellipse([cx - 58, cy - 6, cx - 46, cy + 22], fill="#60A5FA")
            d.ellipse([cx + 46, cy - 6, cx + 58, cy + 22], fill="#60A5FA")
            d.arc([cx - 20, cy - 86, cx + 20, cy - 50], 180, 360, fill="#8B5E34", width=6)
        else:
            d.rounded_rectangle([cx - 80, cy + 30, cx + 80, cy + 56], radius=8, fill="#374151")
            d.chord([cx - 56, cy - 60, cx + 56, cy + 60], 180, 360, fill="#EF4444")
            d.rectangle([cx - 56, cy, cx + 56, cy + 32], fill="#EF4444")
            d.ellipse([cx - 18, cy - 34, cx + 4, cy - 12], fill="#FCA5A5")
            for a in (-150, -90, -30):
                ra = math.radians(a)
                d.line([cx + 80 * math.cos(ra), cy - 10 + 80 * math.sin(ra), cx + 104 * math.cos(ra), cy - 10 + 104 * math.sin(ra)], fill="#EF4444", width=8)
        _ctext(d, cx, ty + ch - 62, t, f, "#111827")
    # thông báo nhỏ (trên phải)
    nx0, ny0, nx1 = x1 - 470, y0 + 20, x1
    d.rounded_rectangle([nx0, ny0, nx1, ny0 + 120], radius=26, fill="#F3F4F6")
    d.rounded_rectangle([nx0 + 20, ny0 + 24, nx0 + 92, ny0 + 96], radius=18, fill="#1F6FEB")
    d.chord([nx0 + 36, ny0 + 36, nx0 + 76, ny0 + 76], 180, 360, fill="#FFFFFF")
    d.rectangle([nx0 + 36, ny0 + 56, nx0 + 76, ny0 + 70], fill="#FFFFFF")
    d.ellipse([nx0 + 50, ny0 + 68, nx0 + 62, ny0 + 80], fill="#FFFFFF")
    d.text((nx0 + 112, ny0 + 22), "Đã nhận ra âm thanh", font=font("s", 26), fill="#6B7280")
    d.text((nx0 + 112, ny0 + 58), "Chuông cửa", font=font("x", 34), fill="#111827")


# ---------- Bài 17: SOS ----------
@motif("c_sos")
def c_sos(img, d, box, acc):
    x0, y0, x1, y1 = box
    # chữ SOS đỏ cực lớn (trái)
    f = font("x", 250)
    d.text((x0, y0 + (y1 - y0) // 2 - 190), "SOS", font=f, fill="#FF3B3B")
    # điện thoại (phải) với nút được tô sáng
    pw, ph = 230, (y1 - y0) - 40
    R = x1 - 70
    L = R - pw
    T = y0 + 20
    d.rounded_rectangle([L, T, R, T + ph], radius=44, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([L + 16, T + 16, R - 16, T + ph - 16], radius=30, fill="#1F2937")
    # thanh trượt trên màn hình
    sy = T + 110
    d.rounded_rectangle([L + 30, sy, R - 30, sy + 62], radius=31, fill="#FFFFFF")
    d.ellipse([L + 34, sy + 4, L + 88, sy + 58], fill="#FF3B3B")
    d.text((L + 96, sy + 14), "SOS", font=font("x", 30), fill="#FF3B3B")
    # đếm ngược
    fc = font("x", 120)
    _ctext(d, (L + R) // 2, sy + 110, "3", fc, "#FFFFFF")
    # nút sườn (phải) và nút âm lượng (trái)
    d.rounded_rectangle([R + 2, T + 150, R + 22, T + 260], radius=8, fill=acc)
    d.rounded_rectangle([L - 22, T + 120, L - 2, T + 190], radius=8, fill=acc)
    d.rounded_rectangle([L - 22, T + 205, L - 2, T + 275], radius=8, fill="#6B7280")
    # mũi tên nhấn
    for (ax, ay, s) in ((R + 34, T + 205, 1), (L - 34, T + 155, -1)):
        d.line([ax, ay, ax + s * 50, ay], fill=acc, width=10)
        d.polygon([(ax, ay), (ax + s * 22, ay - 18), (ax + s * 22, ay + 18)], fill=acc)
    # nhãn bên dưới chữ SOS
    fs = font("s", 34)
    d.text((x0 + 10, y0 + (y1 - y0) // 2 + 90), "Nút sườn + nút âm lượng", font=fs, fill="#FFFFFF")
    d.text((x0 + 10, y0 + (y1 - y0) // 2 + 140), "hoặc 5 lần nút sườn", font=fs, fill=MUTED)


# ---------- Tin 5: mã QR rách ----------
@motif("c_qr_rach")
def c_qr_rach(img, d, box, acc):
    x0, y0, x1, y1 = box
    n = 25
    size = min(x1 - x0, y1 - y0) - 40
    cell = size // (n + 4)
    S = cell * (n + 4)
    L = (x0 + x1) // 2 - S // 2
    T = y0 + (y1 - y0 - S) // 2
    orig = img.copy()
    d.rounded_rectangle([L, T, L + S, T + S], radius=24, fill="#FFFFFF")
    ox, oy = L + 2 * cell, T + 2 * cell
    rnd = random.Random(2012)  # mẫu ngẫu nhiên, không mã hóa nội dung gì
    def finder(r, c):
        d.rectangle([ox + c * cell, oy + r * cell, ox + (c + 7) * cell - 1, oy + (r + 7) * cell - 1], fill="#111111")
        d.rectangle([ox + (c + 1) * cell, oy + (r + 1) * cell, ox + (c + 6) * cell - 1, oy + (r + 6) * cell - 1], fill="#FFFFFF")
        d.rectangle([ox + (c + 2) * cell, oy + (r + 2) * cell, ox + (c + 5) * cell - 1, oy + (r + 5) * cell - 1], fill="#111111")
    reserved = lambda r, c: (r < 8 and c < 8) or (r < 8 and c >= n - 8) or (r >= n - 8 and c < 8)
    for r in range(n):
        for c in range(n):
            if reserved(r, c):
                continue
            if r == 6 or c == 6:
                on = (r + c) % 2 == 0
            else:
                on = rnd.random() < 0.5
            if on:
                d.rectangle([ox + c * cell, oy + r * cell, ox + (c + 1) * cell - 1, oy + (r + 1) * cell - 1], fill="#111111")
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    # vết bẩn (cà phê) loang giữa bên phải
    bcx, bcy = ox + int(n * 0.68) * cell, oy + int(n * 0.55) * cell
    rr = int(cell * 4.2)
    blot = []
    for k in range(20):
        a = k * math.pi / 10
        rad = rr * (1.0 + 0.28 * math.sin(3 * a) + 0.12 * math.cos(5 * a))
        blot.append((bcx + rad * math.cos(a), bcy + rad * math.sin(a)))
    d.polygon(blot, fill="#8A5A2B")
    d.ellipse([bcx - rr * 0.5, bcy - rr * 0.5, bcx + rr * 0.2, bcy + rr * 0.2], fill="#9C6A36")
    for (dx, dy, r2) in ((-5.6, -3.2, 0.7), (4.6, -4.0, 0.5), (-3.8, 4.6, 0.6)):
        px, py = bcx + dx * cell, bcy + dy * cell
        d.ellipse([px - r2 * cell, py - r2 * cell, px + r2 * cell, py + r2 * cell], fill="#8A5A2B")
    # góc dưới phải bị rách mất (lộ nền)
    cxr, cyr = L + S, T + S
    tear = [(cxr + 10, cyr - int(S * 0.26)), (cxr - int(S * 0.05), cyr - int(S * 0.2)), (cxr - int(S * 0.09), cyr - int(S * 0.16)),
            (cxr - int(S * 0.13), cyr - int(S * 0.1)), (cxr - int(S * 0.17), cyr - int(S * 0.07)), (cxr - int(S * 0.2), cyr - int(S * 0.02)),
            (cxr - int(S * 0.25), cyr + 10), (cxr + 10, cyr + 10)]
    tm = Image.new("L", img.size, 0)
    ImageDraw.Draw(tm).polygon(tear, fill=255)
    img.paste(orig, (0, 0), tm)
    edge = [(min(x, cxr - 3), min(y, cyr - 3)) for x, y in tear[:-1]]
    d.line(edge, fill="#D9D2C3", width=5, joint="curve")
    # dấu tích
    tx, ty, tr = L + S - 20, T + 20, 80
    d.ellipse([tx - tr, ty - tr, tx + tr, ty + tr], fill="#22C55E", outline="#FFFFFF", width=8)
    d.line([tx - 40, ty, tx - 10, ty + 32, tx + 44, ty - 30], fill="#FFFFFF", width=18, joint="curve")


# ---------- Tin 6: phụ đề trực tiếp ----------
@motif("c_phu_de")
def c_phu_de(img, d, box, acc):
    x0, y0, x1, y1 = box
    # điện thoại nằm ngang
    pl, pr = x0 + 10, x1 - 10
    ph = int((pr - pl) * 0.56)
    pt = y0 + 40
    pb = pt + ph
    d.rounded_rectangle([pl, pt, pr, pb], radius=50, fill="#111827", outline="#E5E7EB", width=6)
    sl, st, sr, sb = pl + 26, pt + 26, pr - 26, pb - 26
    scr = Image.new("RGB", (sr - sl, sb - st))
    sd = ImageDraw.Draw(scr)
    a, b = (120, 190, 240), (255, 214, 160)
    for yy in range(scr.size[1]):
        t = yy / (scr.size[1] - 1)
        sd.line([(0, yy), (scr.size[0], yy)], fill=tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    w, h = scr.size
    sd.ellipse([w - 220, 40, w - 120, 140], fill="#FFE066")
    sd.polygon([(0, h), (0, h * 0.62), (w * 0.25, h * 0.38), (w * 0.5, h * 0.66), (w * 0.72, h * 0.42), (w, h * 0.7), (w, h)], fill="#3F7D58")
    sd.polygon([(0, h), (0, h * 0.8), (w * 0.4, h * 0.7), (w, h * 0.86), (w, h)], fill="#2F5D43")
    m = Image.new("L", scr.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=30, fill=255)
    img.paste(scr, (sl, st), m)
    # nút phát
    cx, cy = (sl + sr) // 2, st + int(h * 0.36)
    d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=(17, 24, 39))
    d.polygon([(cx - 18, cy - 32), (cx - 18, cy + 32), (cx + 34, cy)], fill="#FFFFFF")
    # khung phụ đề
    f = font("s", 36)
    lines = ["Xin chào các bạn, hôm nay", "mình sẽ chỉ cách bật phụ đề..."]
    bw = max(d.textlength(t, font=f) for t in lines) + 60
    by = sb - 30 - 2 * 50 - 30
    d.rounded_rectangle([cx - bw / 2, by, cx + bw / 2, by + 2 * 50 + 30], radius=16, fill="#000000")
    for i, t in enumerate(lines):
        d.text((cx - bw / 2 + 30, by + 14 + i * 50), t, font=f, fill="#FFFFFF")
    # huy hiệu không cần mạng
    _wifi_off(d, pr - 70, pb + 90, 62, "#FFFFFF", bg="#1E1E1E")
    fb = font("x", 34)
    t = "KHÔNG CẦN INTERNET"
    d.text((pr - 170 - d.textlength(t, font=fb), pb + 70), t, font=fb, fill=acc)

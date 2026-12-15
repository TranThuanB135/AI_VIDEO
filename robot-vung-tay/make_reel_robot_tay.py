# -*- coding: utf-8 -*-
"""Reel Dealy: Vì sao robot hình người vẫn vụng tay.

Hình tự vẽ bằng pycairo, chữ bằng Pillow (font Inter), nhạc nền tự tổng hợp bằng numpy.
  python make_reel_robot_tay.py OUT.mp4                 -> bản nháp: chưa có giọng, nhịp ước theo số chữ
  python make_reel_robot_tay.py OUT.mp4 giong.mp3 moc.json -> bản có giọng: nhịp cảnh theo mốc từng từ
moc.json: danh sách [bắt đầu, kết thúc] (giây) của từng dòng lời đọc, theo thứ tự trong lines.py.
"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lines import LINES, SOURCES

W, H, FPS = 1080, 1920, 30
FD = os.environ.get('REEL_FONTS') or next(p for p in (os.path.join(HERE, 'fonts'), os.path.join(HERE, '..', 'fonts')) if os.path.isdir(p))
SR = 44100

def font(w, s):
    return ImageFont.truetype(os.path.join(FD, {"r": "Inter-Regular.ttf", "s": "Inter-SemiBold.ttf",
                                                "b": "Inter-ExtraBold.ttf"}[w]), s)

# màu (0..1)
def C(r, g, b, a=1.0): return (r / 255, g / 255, b / 255, a)
BG1 = C(8, 13, 26); BG2 = C(16, 26, 48)
AMBER = C(251, 191, 36); CYAN = C(34, 211, 238); RED = C(244, 63, 94); GREEN = C(52, 199, 89)
WHITE = C(255, 255, 255); GREY = C(148, 163, 184); STEEL = C(120, 135, 160); DARK = C(30, 41, 59)
SKIN = C(240, 190, 150); BLUE = C(96, 165, 250); ORANGE = C(251, 146, 60)
P8 = lambda c: tuple(int(round(x * 255)) for x in c[:3])

def eo(p): p = max(0.0, min(1.0, p)); return 1 - (1 - p) ** 3
def eio(p): p = max(0.0, min(1.0, p)); return 3 * p * p - 2 * p * p * p
def cl(p): return max(0.0, min(1.0, p))
def lerp(a, b, t): return a + (b - a) * t
def back(p):  # vượt rồi về
    p = cl(p); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2

# ───────── chữ (Pillow -> cairo) ─────────
_tc = {}
_bufs = []
def pil_to_surface(img):
    a = np.array(img.convert('RGBA'), dtype=np.uint16)
    al = a[..., 3:4]
    pre = (a[..., :3] * al // 255).astype(np.uint8)
    bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], a[..., 3].astype(np.uint8)])
    bgra = np.ascontiguousarray(bgra)
    h, w = bgra.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride), dtype=np.uint8); buf[:, :w * 4] = bgra.reshape(h, w * 4)
    s = cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, w, h, stride)
    _bufs.append(buf)
    return s

def rich_lines(s):
    """'a [[b]]|c' -> [[(chữ, nổi)], ...]"""
    out = []; hl = False
    for ln in s.split('|'):
        segs = []; buf = ''
        i = 0
        while i < len(ln):
            if ln.startswith('[[', i):
                if buf: segs.append((buf, hl)); buf = ''
                hl = True; i += 2
            elif ln.startswith(']]', i):
                if buf: segs.append((buf, hl)); buf = ''
                hl = False; i += 2
            else:
                buf += ln[i]; i += 1
        if buf: segs.append((buf, hl))
        out.append(segs)
    return out

def text_surface(s, size=88, weight='b', color=WHITE, hl=AMBER, max_w=980, shadow=True, align='c', lh=1.12):
    key = (s, size, weight, color, hl, max_w, shadow, align)
    if key in _tc: return _tc[key]
    f = font(weight, size)
    lines = rich_lines(s)
    while True:
        widths = [sum(f.getlength(t) for t, _ in ln) for ln in lines]
        if max(widths) <= max_w or size < 30: break
        size -= 4; f = font(weight, size)
    asc, desc = f.getmetrics(); lhp = int(size * lh)
    Wt = int(max(widths)) + 40; Ht = lhp * len(lines) + desc + 30
    img = Image.new('RGBA', (Wt, Ht), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', (Wt, Ht), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        x = 20 + ((max(widths) - widths[i]) / 2 if align == 'c' else 0); y = 12 + i * lhp
        for t, h in ln:
            col = P8(hl if h else color) + (255,)
            if shadow: ds.text((x + 3, y + 5), t, font=f, fill=(0, 0, 0, 150))
            d.text((x, y), t, font=f, fill=col)
            x += f.getlength(t)
    if shadow:
        from PIL import ImageFilter
        sh = sh.filter(ImageFilter.GaussianBlur(5)); sh.alpha_composite(img); img = sh
    surf = pil_to_surface(img)
    _tc[key] = surf
    return surf

def draw_text(ctx, s, cx, cy, size=88, weight='b', color=WHITE, hl=AMBER, alpha=1.0, scale=1.0,
              max_w=980, shadow=True, anchor='c', rot=0.0):
    surf = text_surface(s, size, weight, color, hl, max_w, shadow)
    w, h = surf.get_width(), surf.get_height()
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(scale, scale)
    ox = -w / 2 if anchor == 'c' else (-20 if anchor == 'l' else -w + 20)
    ctx.set_source_surface(surf, ox, -h / 2); ctx.paint_with_alpha(cl(alpha)); ctx.restore()
    return w, h

# ───────── hình cơ bản ─────────
def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def fill(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], c[3] * a)

def seg(ctx, x1, y1, x2, y2, w, c, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(w); fill(ctx, c, a)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()

def circle(ctx, x, y, r, c, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); fill(ctx, c, a); ctx.fill()

def glow(ctx, x, y, r, c, a=0.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, c[0], c[1], c[2], a); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def background(ctx, t, tint=CYAN):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *BG1); g.add_color_stop_rgba(1, *BG2)
    ctx.set_source(g); ctx.paint()
    # lưới trôi chậm
    ctx.set_line_width(1.2); fill(ctx, tint, 0.06)
    off = (t * 30) % 90
    for x in range(-90, W + 90, 90):
        ctx.move_to(x + off, 0); ctx.line_to(x + off, H)
    for y in range(-90, H + 90, 90):
        ctx.move_to(0, y + off); ctx.line_to(W, y + off)
    ctx.stroke()
    glow(ctx, W * 0.5, 900, 700, tint, 0.10)

# ───────── robot hình người ─────────
def robot(ctx, x, y, s=1.0, pose=None, rot=0.0, pivot=None, col=None, eye=CYAN, a=1.0):
    """(x,y) = giữa hai bàn chân. Tư thế: góc (độ) các khớp."""
    p = dict(lsh=10, lel=10, rsh=-10, rel=-10, lhip=4, lkn=0, rhip=-4, rkn=0, lean=0, head=0)
    if pose: p.update(pose)
    col = col or C(203, 213, 225)
    ctx.save(); ctx.translate(x, y)
    if pivot is not None:
        ctx.translate(pivot[0] * s, pivot[1] * s); ctx.rotate(math.radians(rot)); ctx.translate(-pivot[0] * s, -pivot[1] * s)
    ctx.scale(s, s)
    # hông
    hip = (0, -250); leg1, leg2 = 125, 125
    def limb(ox, oy, a1, a2, l1, l2, w):
        r1 = math.radians(a1); x1 = ox + math.sin(r1) * l1; y1 = oy + math.cos(r1) * l1
        r2 = math.radians(a1 + a2); x2 = x1 + math.sin(r2) * l2; y2 = y1 + math.cos(r2) * l2
        seg(ctx, ox, oy, x1, y1, w, DARK, a); seg(ctx, x1, y1, x2, y2, w, DARK, a)
        seg(ctx, ox, oy, x1, y1, w - 10, col, a); seg(ctx, x1, y1, x2, y2, w - 10, col, a)
        circle(ctx, x1, y1, w * 0.36, STEEL, a)
        return x2, y2
    # chân sau
    fx, fy = limb(hip[0] - 22, hip[1], p['rhip'], p['rkn'], leg1, leg2, 46)
    rrect(ctx, fx - 30, fy - 8, 62, 22, 8); fill(ctx, STEEL, a); ctx.fill()
    fx, fy = limb(hip[0] + 22, hip[1], p['lhip'], p['lkn'], leg1, leg2, 46)
    rrect(ctx, fx - 30, fy - 8, 62, 22, 8); fill(ctx, STEEL, a); ctx.fill()
    # thân
    ctx.save(); ctx.translate(hip[0], hip[1]); ctx.rotate(math.radians(p['lean']))
    rrect(ctx, -62, -200, 124, 210, 38); fill(ctx, DARK, a); ctx.fill()
    rrect(ctx, -54, -192, 108, 194, 32); fill(ctx, col, a); ctx.fill()
    rrect(ctx, -30, -160, 60, 70, 14); fill(ctx, DARK, a * 0.85); ctx.fill()
    circle(ctx, 0, -125, 12, eye, a); glow(ctx, 0, -125, 40, eye, 0.5 * a)
    # tay
    def arm(side, a1, a2):
        ox = side * 70; oy = -175
        r1 = math.radians(a1); x1 = ox + math.sin(r1) * 95; y1 = oy + math.cos(r1) * 95
        r2 = math.radians(a1 + a2); x2 = x1 + math.sin(r2) * 90; y2 = y1 + math.cos(r2) * 90
        seg(ctx, ox, oy, x1, y1, 34, DARK, a); seg(ctx, x1, y1, x2, y2, 34, DARK, a)
        seg(ctx, ox, oy, x1, y1, 24, col, a); seg(ctx, x1, y1, x2, y2, 24, col, a)
        circle(ctx, x1, y1, 12, STEEL, a); circle(ctx, x2, y2, 17, STEEL, a)
    arm(-1, p['rsh'], p['rel']); arm(1, p['lsh'], p['lel'])
    # đầu
    ctx.save(); ctx.translate(0, -215); ctx.rotate(math.radians(p['head']))
    rrect(ctx, -52, -96, 104, 96, 34); fill(ctx, DARK, a); ctx.fill()
    rrect(ctx, -45, -89, 90, 82, 28); fill(ctx, col, a); ctx.fill()
    rrect(ctx, -36, -66, 72, 30, 14); fill(ctx, C(15, 23, 42), a); ctx.fill()
    rrect(ctx, -28, -58, 56, 14, 7); fill(ctx, eye, a); ctx.fill(); glow(ctx, 0, -51, 50, eye, 0.45 * a)
    ctx.restore()
    ctx.restore(); ctx.restore()

STAND = dict()
def pose_mix(p1, p2, t):
    keys = set(p1) | set(p2); out = {}
    base = dict(lsh=10, lel=10, rsh=-10, rel=-10, lhip=4, lkn=0, rhip=-4, rkn=0, lean=0, head=0)
    for k in keys | set(base):
        a = p1.get(k, base[k]); b = p2.get(k, base[k]); out[k] = lerp(a, b, t)
    return out

def floor(ctx, y, a=0.6):
    g = cairo.LinearGradient(80, 0, W - 80, 0)
    g.add_color_stop_rgba(0, *CYAN[:3], 0); g.add_color_stop_rgba(0.5, *CYAN[:3], 0.55 * a); g.add_color_stop_rgba(1, *CYAN[:3], 0)
    ctx.set_source(g); ctx.set_line_width(4); ctx.move_to(80, y); ctx.line_to(W - 80, y); ctx.stroke()

def impact(ctx, x, y, r, a, c=AMBER):
    if a <= 0: return
    glow(ctx, x, y, r * 1.6, c, 0.6 * a)
    ctx.save(); ctx.translate(x, y)
    for i in range(12):
        ang = i * math.pi / 6 + 0.2
        r1 = r * 0.35; r2 = r * (0.9 if i % 2 else 1.25)
        seg(ctx, math.cos(ang) * r1, math.sin(ang) * r1, math.cos(ang) * r2, math.sin(ang) * r2, 10, c, a)
    ctx.restore()

def leg_kick(ctx, x, y, ang, a=1.0):
    """chân người đá từ trái vào (tượng trưng)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang))
    seg(ctx, -420, 0, -120, 0, 70, C(51, 65, 85), a)
    rrect(ctx, -140, -40, 170, 78, 36); fill(ctx, ORANGE, a); ctx.fill()
    rrect(ctx, -140, 18, 170, 22, 10); fill(ctx, WHITE, a); ctx.fill()
    ctx.restore()

def speedlines(ctx, t, a, n=14, c=WHITE):
    rnd = random.Random(7)
    for i in range(n):
        y = rnd.uniform(500, 1300); L = rnd.uniform(120, 360); sp = rnd.uniform(1500, 2600)
        x = (rnd.uniform(0, W) + t * sp) % (W + L) - L
        seg(ctx, x, y, x + L, y, 4, c, 0.18 * a)

# ───────── cốc, tay ─────────
def cup(ctx, x, y, s=1.0, rot=0.0, a=1.0, steam_t=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot)); ctx.scale(s, s)
    ctx.move_to(-70, -150); ctx.line_to(70, -150); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path()
    fill(ctx, WHITE, a); ctx.fill_preserve(); ctx.set_line_width(6); fill(ctx, C(203, 213, 225), a); ctx.stroke()
    ctx.set_line_width(16); fill(ctx, WHITE, a); ctx.arc(78, -82, 38, -1.2, 1.3); ctx.stroke()
    rrect(ctx, -66, -112, 132, 26, 6); fill(ctx, AMBER, a); ctx.fill()
    if steam_t is not None:
        for k in (-30, 0, 30):
            ctx.set_line_width(7); fill(ctx, WHITE, 0.35 * a)
            ph = steam_t * 3 + k
            ctx.move_to(k, -170)
            for j in range(1, 8):
                ctx.line_to(k + math.sin(ph + j * 0.9) * 12, -170 - j * 16)
            ctx.stroke()
    ctx.restore()

def human_hand_path(ctx, s=1.0):
    """bàn tay người, lòng bàn tay hướng ra, gốc (0,0) ở cổ tay. Trả về danh sách đầu ngón."""
    tips = []
    ctx.new_path()
    rrect(ctx, -150 * s, -330 * s, 300 * s, 330 * s, 110 * s)
    fingers = [(-112, -300, 38, 230, -6), (-38, -320, 40, 290, -2), (38, -320, 40, 300, 1), (110, -300, 37, 250, 5)]
    for fx, fy, r, L, ang in fingers:
        ctx.save(); ctx.translate(fx * s, fy * s); ctx.rotate(math.radians(ang))
        rrect(ctx, -r * s, -L * s, 2 * r * s, (L + 40) * s, r * s); ctx.restore()
        tips.append((fx * s + math.sin(math.radians(ang)) * (L - r) * s, fy * s - (L - r) * s))
    ctx.save(); ctx.translate(-150 * s, -120 * s); ctx.rotate(math.radians(-48))
    rrect(ctx, -40 * s, -230 * s, 80 * s, 250 * s, 40 * s); ctx.restore()
    tips.append(((-150 - math.sin(math.radians(48)) * 190) * s, (-120 - math.cos(math.radians(48)) * 190) * s))
    return tips

_handpts = None
def hand_points(n=2600):
    """điểm rải trong bàn tay, dày ở đầu ngón (giống thật)."""
    global _handpts
    if _handpts is not None: return _handpts
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); ctx = cairo.Context(surf)
    tips = human_hand_path(ctx, 1.0)
    rnd = random.Random(3); pts = []
    while len(pts) < n:
        if rnd.random() < 0.45:
            tx, ty = rnd.choice(tips); x = tx + rnd.gauss(0, 30); y = ty + rnd.gauss(0, 34)
        else:
            x = rnd.uniform(-330, 170); y = rnd.uniform(-650, 0)
        if ctx.in_fill(x, y): pts.append((x, y, rnd.random()))
    _handpts = pts
    return pts

def draw_human_hand(ctx, x, y, s, a=1.0, col=SKIN, outline=True, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot))
    tips = human_hand_path(ctx, s)
    fill(ctx, col, a); ctx.fill_preserve()
    if outline: ctx.set_line_width(5); fill(ctx, C(120, 72, 50), 0.5 * a); ctx.stroke()
    else: ctx.new_path()
    ctx.restore(); return tips

def robot_hand(ctx, x, y, s=1.0, curl=0.0, a=1.0, sensors=True, sens_on=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot)); ctx.scale(s, s)
    rrect(ctx, -60, -10, 120, 120, 20); fill(ctx, DARK, a); ctx.fill()  # cổ tay
    rrect(ctx, -140, -260, 280, 260, 50); fill(ctx, DARK, a); ctx.fill()
    rrect(ctx, -130, -250, 260, 240, 44); fill(ctx, C(148, 163, 184), a); ctx.fill()
    tips = []
    for i, fx in enumerate((-96, -32, 32, 96)):
        L1, L2 = 110, 90
        ang1 = curl * 50; ang2 = curl * 70
        x0, y0 = fx, -250
        x1 = x0 + math.sin(math.radians(ang1)) * 0; y1 = y0 - math.cos(math.radians(ang1)) * L1
        x1 = x0; y1 = y0 - L1 * math.cos(math.radians(ang1)); z1 = L1 * math.sin(math.radians(ang1))
        y2 = y1 - L2 * math.cos(math.radians(ang1 + ang2))
        seg(ctx, x0, y0, x1, y1, 50, DARK, a); seg(ctx, x1, y1, x0, y2, 50, DARK, a)
        seg(ctx, x0, y0, x1, y1, 40, C(203, 213, 225), a); seg(ctx, x1, y1, x0, y2, 40, C(203, 213, 225), a)
        circle(ctx, x1, y1, 14, STEEL, a)
        tips.append((x0, y2))
    seg(ctx, -130, -90, -210, -190, 50, DARK, a); seg(ctx, -130, -90, -210, -190, 40, C(203, 213, 225), a)
    tips.append((-210, -190))
    if sensors:
        for tx, ty in tips:
            circle(ctx, tx, ty, 13, RED if sens_on <= 0 else GREEN, a)
            if sens_on > 0: glow(ctx, tx, ty, 60, GREEN, 0.6 * sens_on * a)
    ctx.restore(); return tips

# ───────── khung chung ─────────
def headline(ctx, s, t, dur):
    if not s: return
    p = eo(t / 0.35)
    draw_text(ctx, s, W / 2, 360 + (1 - p) * 30, size=92, alpha=p, scale=0.96 + 0.04 * p)

def subtitle(ctx, s, t, dur):
    if not s: return
    surf = text_surface(s, 46, 's', WHITE, AMBER, 900, False)
    w, h = surf.get_width(), surf.get_height()
    p = eo(t / 0.2)
    x = (W - w) / 2; y = 1455 - h / 2
    rrect(ctx, x - 18, y - 6, w + 36, h + 10, 26); fill(ctx, C(2, 6, 23), 0.72 * p); ctx.fill()
    ctx.set_source_surface(surf, x, y); ctx.paint_with_alpha(p)

def brand(ctx):
    draw_text(ctx, "Dealy", 92, 150, size=40, weight='b', color=WHITE, alpha=0.85, anchor='l', shadow=False)

def label(ctx, s, x, y, c=AMBER, size=40, a=1.0, tc=None):
    surf = text_surface(s, size, 'b', tc or C(15, 23, 42), AMBER, 900, False)
    w, h = surf.get_width(), surf.get_height()
    rrect(ctx, x - w / 2 - 6, y - h / 2 - 2, w + 12, h + 2, 20); fill(ctx, c, a); ctx.fill()
    ctx.set_source_surface(surf, x - w / 2, y - h / 2 + 2); ctx.paint_with_alpha(a)

# ───────── các cảnh ─────────
GROUND = 1240

def sh_kick(ctx, t, d):
    # khung 0: robot đã nghiêng vì cú đá, đang ngã
    hit = 0.25
    if t < hit:
        k = t / hit
        robot(ctx, 560, GROUND, 1.25, rot=-6 * k)
        leg_kick(ctx, lerp(260, 470, eo(k)), 880, -8)
    else:
        k = (t - hit) / (d - hit)
        fall = eio(k / 0.75)
        robot(ctx, 560, GROUND, 1.25, pose=dict(rsh=lerp(-10, -120, fall), lsh=lerp(10, 80, fall), lhip=lerp(4, 30, fall)),
              rot=lerp(-6, 82, fall), pivot=(60, 0))
        leg_kick(ctx, lerp(470, 300, eo(k * 3)), 880 + 0, -8, a=cl(1 - k * 3))
        impact(ctx, 500, 880, 130 * (1 + k), cl(1 - k * 2.5))
        if fall >= 1:
            impact(ctx, 820, GROUND - 40, 90, cl(1 - (k - 0.75) * 5), WHITE)
    floor(ctx, GROUND + 12)
    speedlines(ctx, t, cl(1 - t / d))

def sh_getup(ctx, t, d):
    k = t / d
    up = back(k / 0.6)
    robot(ctx, 560, GROUND, 1.25, pose=pose_mix(dict(rsh=-120, lsh=80, lhip=30), dict(rsh=-25, lsh=25, rel=-40, lel=40), cl(k / 0.6)),
          rot=lerp(82, 0, up), pivot=(60, 0))
    floor(ctx, GROUND + 12)
    if k > 0.55:
        label(ctx, "Tự đứng dậy", W / 2, 640, GREEN, 40, eo((k - 0.55) / 0.2))

def sh_cupq(ctx, t, d):
    k = t / d
    robot(ctx, 330, GROUND + 60, 1.05, pose=dict(lsh=lerp(10, 95, eo(k / 0.5)), lel=lerp(10, -20, eo(k / 0.5))))
    cup(ctx, 760, 1110, 1.2, steam_t=t)
    # bàn
    rrect(ctx, 560, 1110, 420, 26, 10); fill(ctx, C(71, 85, 105)); ctx.fill()
    q = eo((k - 0.35) / 0.25)
    draw_text(ctx, "?", 800, 760, size=220, color=AMBER, alpha=q, scale=0.6 + 0.4 * back((k - 0.35) / 0.3))
    floor(ctx, GROUND + 72)

def pin(ctx, x, y, r, c):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, 0); ctx.curve_to(-r * 1.2, -r * 1.1, -r, -r * 2.6, 0, -r * 2.6)
    ctx.curve_to(r, -r * 2.6, r * 1.2, -r * 1.1, 0, 0); fill(ctx, c); ctx.fill()
    circle(ctx, 0, -r * 1.75, r * 0.4, WHITE); ctx.restore()

def sh_map(ctx, t, d):
    k = t / d
    p = eo(k / 0.25)
    x0, y0, w, h = 150, 620, 780, 640
    ctx.save(); ctx.translate(540, 940); ctx.scale(0.9 + 0.1 * p, 0.9 + 0.1 * p); ctx.translate(-540, -940)
    rrect(ctx, x0 - 10, y0 - 10, w + 20, h + 20, 46); fill(ctx, C(51, 65, 85)); ctx.fill()
    rrect(ctx, x0, y0, w, h, 38); fill(ctx, C(15, 23, 42)); ctx.fill()
    ctx.save(); rrect(ctx, x0, y0, w, h, 38); ctx.clip()
    glow(ctx, 540, 1000, 400, CYAN, 0.18)
    robot(ctx, 470, y0 + h - 30, 0.75, pose=dict(rsh=-30, lsh=30), rot=-12 * abs(math.sin(t * 5)), pivot=(40, 0))
    leg_kick(ctx, lerp(330, 420, abs(math.sin(t * 5))), y0 + 330, -12)
    ctx.restore()
    on = int(t * 3) % 2 == 0
    rrect(ctx, x0 + 30, y0 + 30, 130, 56, 12); fill(ctx, RED, 1 if on else 0.75); ctx.fill()
    draw_text(ctx, "LIVE", x0 + 95, y0 + 58, size=36, weight='b', shadow=False)
    ctx.restore()
    pin(ctx, 200, 1345, 28, RED)
    draw_text(ctx, "Thâm Quyến, Trung Quốc", 250, 1305, size=50, weight='b', anchor='l', alpha=eo((k - 0.15) / 0.25))
    label(ctx, "10/12/2026 · livestream IShowSpeed", W / 2, 545, AMBER, 40, eo((k - 0.1) / 0.25))

def sh_flip(ctx, t, d):
    k = t / d
    ang = -360 * eio(k / 0.8)
    yjump = -260 * math.sin(math.pi * cl(k / 0.8))
    tuck = math.sin(math.pi * cl(k / 0.8))
    robot(ctx, 540, GROUND + yjump, 1.1, pose=dict(lhip=-60 * tuck, lkn=110 * tuck, rhip=-60 * tuck, rkn=110 * tuck,
                                                    lsh=150 * tuck, rsh=-150 * tuck), rot=ang, pivot=(0, -260))
    floor(ctx, GROUND + 12)
    # vệt cung
    ctx.set_line_width(6); fill(ctx, CYAN, 0.25)
    ctx.arc(540, GROUND - 400, 300, math.pi * 0.9, math.pi * (0.9 + 1.2 * cl(k / 0.8))); ctx.stroke()
    label(ctx, "Lộn ngược", W / 2, 640, CYAN, 44, eo((k - 0.3) / 0.2))

def sh_jump(ctx, t, d):
    k = t / d
    x0, x1 = 170, 860
    p = eio(k / 0.7)
    x = lerp(x0, x1, p); y = GROUND - 280 * math.sin(math.pi * p)
    tuck = math.sin(math.pi * p)
    robot(ctx, x, y, 0.8, pose=dict(lhip=-50 * tuck, lkn=70 * tuck, rhip=-30 * tuck, rkn=60 * tuck, lsh=-60 * tuck, rsh=-80 * tuck))
    floor(ctx, GROUND + 12)
    # thước
    ctx.set_line_width(4); fill(ctx, AMBER, 0.9)
    ctx.move_to(x0, GROUND + 60); ctx.line_to(lerp(x0, x1, p), GROUND + 60); ctx.stroke()
    for i in range(5):
        xx = lerp(x0, x1, i / 4)
        if xx <= lerp(x0, x1, p) + 1:
            seg(ctx, xx, GROUND + 45, xx, GROUND + 75, 4, AMBER)
            draw_text(ctx, f"{i} m", xx, GROUND + 110, size=34, weight='s', color=AMBER, shadow=False)
    if k > 0.7: label(ctx, "Nhảy xa gần 4 mét", W / 2, 640, AMBER, 44, eo((k - 0.7) / 0.15))

def sh_cupfail(ctx, t, d):
    k = t / d
    rrect(ctx, 120, 1150, 840, 26, 10); fill(ctx, C(71, 85, 105)); ctx.fill()
    reach = eo(k / 0.45)
    hx = lerp(1060, 800, reach)
    shake = math.sin(t * 38) * 9 * cl((k - 0.3) / 0.2)
    tilt = 0.0; cx = 430
    if k > 0.55: tilt = -lerp(0, 95, eio((k - 0.55) / 0.3)); cx = 430 - 40 * eo((k - 0.55) / 0.3)
    cup(ctx, cx + shake * 0.4, 1150, 1.25, rot=tilt, steam_t=t if k < 0.55 else None)
    robot_hand(ctx, hx, 1060 + shake, 0.78, curl=0.1 + 0.6 * cl((k - 0.35) / 0.25), rot=-90)
    if k > 0.8: impact(ctx, 270, 1110, 90, cl(1 - (k - 0.8) * 5), RED)
    if k > 0.75: label(ctx, "Đổ!", 300, 880, RED, 60, eo((k - 0.75) / 0.1), WHITE)

def sh_quote(ctx, t, d):
    k = t / d
    rrect(ctx, 90, 650, 900, 560, 40); fill(ctx, C(30, 41, 59), 0.95); ctx.fill()
    draw_text(ctx, "“", 170, 720, size=200, color=AMBER, alpha=eo(k / 0.2), shadow=False)
    draw_text(ctx, "Cầm một cái ly đòi hỏi|biết [[chính xác]] nó ở đâu.|Vẫn [[cực kỳ khó]].", W / 2, 900,
              size=56, weight='s', alpha=eo((k - 0.05) / 0.25), max_w=820)
    draw_text(ctx, "Ken Goldberg · UC Berkeley, 2025", W / 2, 1120, size=36, weight='s', color=GREY,
              alpha=eo((k - 0.25) / 0.25), shadow=False)

def scale_draw(ctx, k, swap):
    cx, cy = 540, 1000
    tiltv = lerp(0, 16, back(k / 0.6))
    ctx.save(); ctx.translate(cx, cy)
    ctx.move_to(-40, 260); ctx.line_to(40, 260); ctx.line_to(0, 0); ctx.close_path(); fill(ctx, STEEL); ctx.fill()
    ctx.rotate(math.radians(tiltv))
    seg(ctx, -380, 0, 380, 0, 14, C(203, 213, 225))
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * 330, 0); ctx.rotate(-math.radians(tiltv))
        seg(ctx, 0, 0, -90, 140, 4, GREY); seg(ctx, 0, 0, 90, 140, 4, GREY)
        rrect(ctx, -130, 140, 260, 26, 12); fill(ctx, GREY); ctx.fill()
        ctx.restore()
    ctx.restore()
    return tiltv

def sh_scale(ctx, t, d):
    k = t / d
    tl = scale_draw(ctx, k, False)
    cx, cy = 540, 1000
    def pan(side): return (cx + side * 330 * math.cos(math.radians(tl)), cy + side * 330 * math.sin(math.radians(tl)) + 110)
    lx, ly = pan(-1); rx, ry = pan(1)
    label(ctx, "Cờ vua", lx, ly - 30, CYAN, 42, eo(k / 0.25))
    label(ctx, "Tính toán", lx, ly - 100, CYAN, 42, eo((k - 0.1) / 0.25))
    label(ctx, "Cầm cốc", rx, ry - 30, RED, 42, eo((k - 0.2) / 0.25), WHITE)
    draw_text(ctx, "Máy thấy dễ", lx, 690, size=42, weight='s', color=CYAN, alpha=eo((k - 0.3) / 0.2), shadow=False)
    draw_text(ctx, "Máy thấy khó", rx, 690, size=42, weight='s', color=RED, alpha=eo((k - 0.3) / 0.2), shadow=False)

def sh_scale2(ctx, t, d):
    k = t / d
    # hai cột: người vs máy
    for i, (name, easy, hard, c) in enumerate((("Người", "Cầm cốc", "Cờ vua", AMBER), ("Máy", "Cờ vua", "Cầm cốc", CYAN))):
        x = 290 + i * 500; p = eo((k - i * 0.15) / 0.3)
        rrect(ctx, x - 210, 640, 420, 580, 36); fill(ctx, C(30, 41, 59), 0.95 * p); ctx.fill()
        draw_text(ctx, name, x, 720, size=64, color=c, alpha=p)
        draw_text(ctx, "DỄ", x, 840, size=40, weight='s', color=GREEN, alpha=p, shadow=False)
        draw_text(ctx, easy, x, 910, size=54, alpha=p)
        draw_text(ctx, "KHÓ", x, 1040, size=40, weight='s', color=RED, alpha=p, shadow=False)
        draw_text(ctx, hard, x, 1110, size=54, alpha=p)
    sw = eo((k - 0.45) / 0.2)
    if sw > 0:
        ctx.set_line_width(8); fill(ctx, AMBER, sw)
        ctx.arc(540, 980, 90, math.pi * 1.1, math.pi * (1.1 + 0.8 * sw)); ctx.stroke()
        ctx.arc(540, 980, 90, math.pi * 0.1, math.pi * (0.1 + 0.8 * sw)); ctx.stroke()

def sh_handdots(ctx, t, d):
    k = t / d
    s = 1.18; x, y = 600, 1290
    draw_human_hand(ctx, x, y, s, 0.9)
    pts = hand_points()
    n = int(len(pts) * eio(k / 0.85))
    for px, py, r in pts[:n]:
        circle(ctx, x + px * s, y + py * s, 3.2, C(190, 24, 93), 0.85)
    num = int(17000 * eio(k / 0.85))
    label(ctx, f"{num:,}".replace(',', '.') + " đầu dò", W / 2, 640, AMBER, 52)
    if k > 0.6:
        draw_text(ctx, "dày nhất ở đầu ngón", W / 2, 1360, size=40, weight='s', color=GREY, alpha=eo((k - 0.6) / 0.2), shadow=False)

def sh_robothand(ctx, t, d):
    k = t / d
    robot_hand(ctx, 540, 1300, 1.45, curl=0.1, sens_on=0)
    p = math.sin(t * 6) * 0.5 + 0.5
    label(ctx, "Vài cảm biến", W / 2, 640, RED, 52, eo(k / 0.3), WHITE)

def sh_binary(ctx, t, d):
    k = t / d
    on = (int(t * 2.5) % 2 == 1)
    robot_hand(ctx, 330, 1300, 1.0, curl=0.25 if on else 0.1, sens_on=1.0 if on else 0, sensors=True)
    rrect(ctx, 620, 760, 360, 420, 40); fill(ctx, C(30, 41, 59)); ctx.fill()
    draw_text(ctx, "Chạm?", 800, 840, size=52, weight='s', color=GREY, shadow=False)
    draw_text(ctx, "CÓ" if on else "CHƯA", 800, 980, size=110, color=GREEN if on else RED)
    draw_text(ctx, "chỉ 2 trạng thái", 800, 1110, size=36, weight='s', color=GREY, shadow=False)

def toothpick(ctx, x, y, ang, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang))
    seg(ctx, -130, 0, 130, 0, 14, C(253, 224, 71), a); seg(ctx, -130, -3, 130, -3, 4, WHITE, 0.6 * a); ctx.restore()

def glove_hand(ctx, x, y, s, curl, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(math.pi)
    rrect(ctx, -190, -280, 380, 300, 130); fill(ctx, C(220, 38, 38), a); ctx.fill()
    for i, fx in enumerate((-120, -40, 40, 120)):
        L = 200 * (1 - curl * 0.35)
        rrect(ctx, fx - 52, -280 - L, 104, L + 60, 52); fill(ctx, C(220, 38, 38), a); ctx.fill()
    ctx.save(); ctx.translate(-190, -100); ctx.rotate(math.radians(-50 + curl * 30))
    rrect(ctx, -55, -200, 110, 220, 55); fill(ctx, C(185, 28, 28), a); ctx.fill(); ctx.restore()
    rrect(ctx, -200, 0, 400, 90, 30); fill(ctx, C(254, 202, 202), a); ctx.fill()
    ctx.restore()

def sh_glove(ctx, t, d):
    k = t / d
    rrect(ctx, 120, 1200, 840, 26, 10); fill(ctx, C(71, 85, 105)); ctx.fill()
    toothpick(ctx, 560, 1185, 4)
    gy = lerp(650, 900, eo(k / 0.5)) + math.sin(t * 9) * 8
    glove_hand(ctx, 540, gy, 0.95, cl(k / 0.6))
    label(ctx, "Găng dày + cây tăm", W / 2, 1300, AMBER, 44, eo(k / 0.25))

def sh_glove2(ctx, t, d):
    k = t / d
    rrect(ctx, 120, 1200, 840, 26, 10); fill(ctx, C(71, 85, 105)); ctx.fill()
    slip = eo((k - 0.25) / 0.3)
    toothpick(ctx, 560 + 120 * slip, 1185 - 60 * math.sin(math.pi * cl((k - 0.25) / 0.3)), 4 + 160 * slip)
    glove_hand(ctx, 540 + math.sin(t * 7) * 12, 900, 0.95, 0.6 + 0.3 * math.sin(t * 5))
    if k > 0.5:
        draw_text(ctx, "Robot thấy thế giới|[[như vậy]]", W / 2, 1330, size=52, weight='b', alpha=eo((k - 0.5) / 0.2))

def finger_numb(ctx, x, y, s, a=1.0, ice=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -460, 140, 520, 70); fill(ctx, SKIN, a); ctx.fill()
    if ice > 0:
        g = cairo.LinearGradient(0, -460, 0, -200)
        g.add_color_stop_rgba(0, *BLUE[:3], 0.85 * ice); g.add_color_stop_rgba(1, *BLUE[:3], 0)
        ctx.set_source(g); rrect(ctx, -70, -460, 140, 520, 70); ctx.fill()
    rrect(ctx, -46, -440, 92, 80, 30); fill(ctx, C(254, 226, 226), a); ctx.fill()
    ctx.restore()

def snowflake(ctx, x, y, r, a):
    for i in range(6):
        ang = i * math.pi / 3
        seg(ctx, x, y, x + math.cos(ang) * r, y + math.sin(ang) * r, 8, WHITE, a)
        for sgn in (-1, 1):
            bx = x + math.cos(ang) * r * 0.6; by = y + math.sin(ang) * r * 0.6
            seg(ctx, bx, by, bx + math.cos(ang + sgn * 0.8) * r * 0.3, by + math.sin(ang + sgn * 0.8) * r * 0.3, 6, WHITE, a)

def sh_numb(ctx, t, d):
    k = t / d
    ice = eo(k / 0.5)
    finger_numb(ctx, 540, 1280, 1.3, ice=ice)
    snowflake(ctx, 760, 760, 70, ice)
    glow(ctx, 540, 700, 260, BLUE, 0.3 * ice)
    label(ctx, "Gây tê đầu ngón", W / 2, 640, BLUE, 48, eo(k / 0.25), WHITE)

def sh_gauge(ctx, t, d):
    k = t / d
    cx, cy, R = 540, 1100, 330
    ctx.set_line_width(46)
    for a0, a1, c in ((math.pi, math.pi * 1.33, BLUE), (math.pi * 1.33, math.pi * 1.67, GREEN), (math.pi * 1.67, math.pi * 2, RED)):
        fill(ctx, c, 0.9); ctx.arc(cx, cy, R, a0, a1); ctx.stroke()
    for txt, ang in (("Lỏng", math.pi * 1.16), ("Vừa", math.pi * 1.5), ("Chặt", math.pi * 1.84)):
        draw_text(ctx, txt, cx + math.cos(ang) * (R + 80), cy + math.sin(ang) * (R + 80), size=38, weight='s', color=GREY, shadow=False)
    sw = math.sin(t * 7) * 0.42 * cl(k / 0.3)
    ang = math.pi * 1.5 + sw * math.pi
    seg(ctx, cx, cy, cx + math.cos(ang) * (R - 50), cy + math.sin(ang) * (R - 50), 14, WHITE)
    circle(ctx, cx, cy, 26, WHITE)
    draw_text(ctx, "Lực bóp|[[không còn vừa]]", W / 2, 1260, size=56, alpha=eo((k - 0.25) / 0.2))

def book_stack(ctx, x, base, n, w=150, hh=26, a=1.0, seed=1):
    rnd = random.Random(seed)
    cols = (C(59, 130, 246), C(34, 197, 94), C(234, 179, 8), C(239, 68, 68), C(168, 85, 247), C(20, 184, 166))
    for i in range(n):
        off = rnd.uniform(-14, 14)
        rrect(ctx, x - w / 2 + off, base - (i + 1) * hh, w, hh - 3, 5); fill(ctx, rnd.choice(cols), a); ctx.fill()

def sh_books(ctx, t, d):
    k = t / d
    n = int(lerp(1, 70, eio(k / 0.9)))
    cam = max(0, n * 26 - 420)
    ctx.save(); ctx.rectangle(0, 790, W, 600); ctx.clip(); ctx.translate(0, cam)
    for j in range(3):
        book_stack(ctx, 300 + j * 240, GROUND + 20, n - j * 3, seed=j + 1)
    ctx.restore()
    yrs = int(100000 * eio(k / 0.9))
    label(ctx, f"{yrs:,}".replace(',', '.') + " năm đọc", W / 2, 610, AMBER, 56)
    draw_text(ctx, "lượng chữ dạy chatbot", W / 2, 700, size=40, weight='s', color=GREY, alpha=eo(k / 0.3))

def sh_books2(ctx, t, d):
    k = t / d
    # người đọc sách: đồng hồ quay
    cx, cy = 540, 1000
    circle(ctx, cx, cy, 250, C(30, 41, 59))
    ctx.set_line_width(10); fill(ctx, AMBER); ctx.arc(cx, cy, 250, -math.pi / 2, -math.pi / 2 + 2 * math.pi * cl(k)); ctx.stroke()
    a1 = t * 25; a2 = t * 2.5
    seg(ctx, cx, cy, cx + math.sin(a1) * 200, cy - math.cos(a1) * 200, 10, WHITE)
    seg(ctx, cx, cy, cx + math.sin(a2) * 130, cy - math.cos(a2) * 130, 16, AMBER)
    circle(ctx, cx, cy, 18, WHITE)
    draw_text(ctx, "1 người đọc liên tục", W / 2, 640, size=48, weight='s', color=WHITE, alpha=eo(k / 0.3))

def sh_compare(ctx, t, d):
    k = t / d
    p = eo(k / 0.5)
    hb = 600 * p
    rrect(ctx, 200, GROUND - hb, 260, hb, 20); fill(ctx, AMBER); ctx.fill()
    hs = 34 * eo((k - 0.3) / 0.3)
    rrect(ctx, 620, GROUND - hs, 260, hs, 10); fill(ctx, CYAN); ctx.fill()
    draw_text(ctx, "Chữ cho|chatbot", 330, GROUND + 80, size=40, weight='s', shadow=False)
    draw_text(ctx, "Dữ liệu|cầm nắm", 750, GROUND + 80, size=40, weight='s', color=CYAN, shadow=False)
    if k > 0.55:
        draw_text(ctx, "ít hơn|[[rất nhiều]]", 750, GROUND - 250, size=56, alpha=eo((k - 0.55) / 0.2))

def sh_vn(ctx, t, d):
    k = t / d
    robot(ctx, 540, GROUND, 1.0, pose=dict(lsh=lerp(10, 140, math.sin(t * 6) * 0.5 + 0.5), lel=-60, rsh=-40, rel=-90), col=C(226, 232, 240), eye=RED)
    floor(ctx, GROUND + 12)
    label(ctx, "Motion 2 · VinMotion · Việt Nam", W / 2, 540, RED, 44, eo(k / 0.25), WHITE)
    draw_text(ctx, "ra mắt CES 2026", W / 2, 615, size=38, weight='s', color=GREY, alpha=eo((k - 0.15) / 0.25), shadow=False)

def sh_dance(ctx, t, d):
    k = t / d
    w = math.sin(t * 7)
    robot(ctx, 540 + w * 30, GROUND, 1.05, pose=dict(lsh=90 + 60 * w, lel=-70, rsh=-90 + 60 * w, rel=70, lhip=10 + 12 * w, rhip=-10 + 12 * w,
                                                     lean=8 * w, head=-8 * w), col=C(226, 232, 240), eye=RED)
    floor(ctx, GROUND + 12)
    for i in range(6):
        ang = t * 2 + i; glow(ctx, 540 + math.cos(ang) * 380, 900 + math.sin(ang * 1.3) * 300, 90, [AMBER, CYAN, RED][i % 3], 0.35)

def sh_factory(ctx, t, d):
    k = t / d
    rrect(ctx, 60, 1080, 960, 60, 20); fill(ctx, C(51, 65, 85)); ctx.fill()
    for i in range(14):
        x = ((i * 90 + t * 160) % 1000) + 50
        circle(ctx, x, 1110, 16, C(100, 116, 139))
    for i in range(4):
        x = ((i * 260 + t * 160) % 1100) - 60
        rrect(ctx, x, 980, 130, 100, 12); fill(ctx, AMBER, 0.95); ctx.fill()
        rrect(ctx, x + 12, 1010, 106, 14, 6); fill(ctx, C(120, 53, 15)); ctx.fill()
    robot_hand(ctx, 540, 700 + 60 * math.sin(t * 3), 0.8, curl=0.3 + 0.3 * math.sin(t * 3), rot=180, sensors=False)
    label(ctx, "Nhà máy cần: nhấc, giữ linh kiện", W / 2, 1300, AMBER, 42, eo(k / 0.25))

def pan(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    seg(ctx, 170, 0, 380, -20, 34, C(41, 37, 36))
    ctx.move_to(-190, -30); ctx.line_to(190, -30); ctx.line_to(160, 40); ctx.line_to(-160, 40); ctx.close_path()
    fill(ctx, C(71, 85, 105)); ctx.fill()
    for k2 in (-70, 0, 70):
        ctx.set_line_width(7); fill(ctx, WHITE, 0.3)
        ctx.move_to(k2, -50)
        for j in range(1, 8): ctx.line_to(k2 + math.sin(t * 3 + k2 + j) * 14, -50 - j * 20)
        ctx.stroke()
    circle(ctx, -40, -40, 30, AMBER); circle(ctx, 50, -44, 24, GREEN)
    ctx.restore()

def sh_cook(ctx, t, d):
    k = t / d
    pan(ctx, 500, 1000, 1.3, t)
    label(ctx, "Nấu ăn", 330, 700, AMBER, 46, eo(k / 0.2))
    label(ctx, "Dọn nhà", 750, 700, CYAN, 46, eo((k - 0.15) / 0.2))
    draw_text(ctx, "Robot làm được|[[muộn nhất]]", W / 2, 1250, size=60, alpha=eo((k - 0.35) / 0.2))

def sh_end(ctx, t, d):
    k = t / d
    draw_human_hand(ctx, 540, 1280, 1.05, a=eo(k / 0.3))
    glow(ctx, 540, 950, 420, AMBER, 0.25 * eo(k / 0.3))
    draw_text(ctx, "Đôi tay bạn|vẫn [[khéo hơn máy]]", W / 2, 420, size=88, alpha=eo((k - 0.05) / 0.25))
    draw_text(ctx, SOURCES, W / 2, 1640, size=30, weight='r', color=GREY, alpha=eo((k - 0.2) / 0.3), max_w=960, shadow=False)


def sh_tipzoom(ctx, t, d):
    k = t / d
    s = 3.2; x, y = 560, 2520
    ctx.save(); z = 1 + 0.1 * eo(k)
    ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-540, -960)
    draw_human_hand(ctx, x, y, s, 0.9)
    for px, py, r in hand_points():
        X = x + px * s; Y = y + py * s
        if -50 < X < W + 50 and 400 < Y < 1600:
            circle(ctx, X, Y, 6.5, C(190, 24, 93), 0.85 * cl((k * 3) - r))
    ctx.restore()
    label(ctx, "Dày nhất ở đầu ngón tay", W / 2, 560, AMBER, 46, eo(k / 0.25))

def shirt(ctx, x, y, s, a=1.0, c=BLUE):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -90); ctx.line_to(-140, -50); ctx.line_to(-110, 10); ctx.line_to(-80, -5); ctx.line_to(-80, 110)
    ctx.line_to(80, 110); ctx.line_to(80, -5); ctx.line_to(110, 10); ctx.line_to(140, -50); ctx.line_to(60, -90)
    ctx.curve_to(30, -60, -30, -60, -60, -90); ctx.close_path(); fill(ctx, c, a); ctx.fill()
    ctx.restore()

def sh_clean(ctx, t, d):
    k = t / d
    fold = eio(k / 0.6)
    # áo được gấp: co chiều ngang
    ctx.save(); ctx.translate(540, 980); ctx.scale(lerp(1.6, 0.9, fold), lerp(1.6, 0.7, fold)); ctx.translate(-540, -980)
    shirt(ctx, 540, 980, 1.0, 1.0, CYAN)
    ctx.restore()
    for i in range(3):
        rrect(ctx, 380, 1230 - i * 46, 320, 40, 12); fill(ctx, [AMBER, GREEN, RED][i], 0.9 * eo((k - 0.3 - i * 0.1) / 0.2)); ctx.fill()
    label(ctx, "Gấp áo, dọn nhà", W / 2, 640, CYAN, 46, eo(k / 0.25))

SHOTS = {k[3:]: v for k, v in globals().items() if k.startswith('sh_')}

# ───────── dựng ─────────
def plan(spans):
    """spans: [(t0,t1)] lời đọc từng dòng. Cảnh của dòng i kéo tới khi dòng i+1 bắt đầu."""
    beats = []
    total = spans[-1][1] + 1.6
    for i, (vo, head, shots) in enumerate(LINES):
        a = spans[i][0] if i else 0.0
        b = spans[i + 1][0] if i + 1 < len(LINES) else total
        n = len(shots)
        for j, s in enumerate(shots):
            beats.append(dict(shot=s, t0=a + (b - a) * j / n, t1=a + (b - a) * (j + 1) / n, line=i))
    return beats, total

def est_spans():
    t = 0.15; out = []
    for vo, _, _ in LINES:
        n = len(vo.replace(':', ' ').replace(',', ' ').split())
        d = n / 4.6
        out.append((t, t + d)); t += d + 0.32
    return out

def sub_chunks(vo):
    words = vo.split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if w.endswith(('.', ',', ':', '?')):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    out = []
    for c in chunks:
        txt = ' '.join(c)
        if len(txt) > 34 and len(c) > 3:
            best = min(range(1, len(c)), key=lambda j: abs(len(' '.join(c[:j])) - len(txt) / 2))
            txt = ' '.join(c[:best]) + '|' + ' '.join(c[best:])
        out.append(txt)
    return out

def render_frame(beats, total, spans, t, surf):
    ctx = cairo.Context(surf)
    b = next((x for x in beats if x['t0'] <= t < x['t1']), beats[-1])
    i = b['line']
    tint = {0: CYAN, 8: BLUE, 10: RED}.get(i, CYAN)
    background(ctx, t, tint)
    lt = t - b['t0']; ld = b['t1'] - b['t0']
    # phóng nhẹ liên tục cho có chuyển động
    z = 1 + 0.025 * (lt / ld)
    ctx.save(); ctx.translate(W / 2, 960); ctx.scale(z, z); ctx.translate(-W / 2, -960)
    SHOTS[b['shot']](ctx, lt, ld)
    ctx.restore()
    # chuyển cảnh: chớp trắng rất nhẹ 3 khung đầu
    if lt < 3 / FPS and b['t0'] > 0:
        fill(ctx, WHITE, 0.10 * (1 - lt * FPS / 3)); ctx.paint()
    line_t0 = spans[i][0] if i else 0.0
    if b['shot'] != 'end': headline(ctx, LINES[i][1], t - line_t0, 1)
    brand(ctx)
    # phụ đề lời đọc: chia làm từng cụm ngắn theo thời gian đọc
    vs, ve = spans[i]
    if vs - 0.05 <= t:
        chunks = sub_chunks(LINES[i][0])
        tot = sum(len(c.replace('|', '')) for c in chunks); acc = 0; pick = chunks[-1]
        for c in chunks:
            acc += len(c.replace('|', ''))
            if t <= vs + (ve - vs) * acc / tot: pick = c; break
        if t <= ve + 0.35 or i == len(LINES) - 1:
            subtitle(ctx, pick.rstrip(',.').replace(',|', '|'), t - vs, 1)

# ───────── nhạc nền tự tổng hợp ─────────
def music(total, beats, ducked):
    n = int(total * SR) + SR
    t = np.arange(n) / SR
    out = np.zeros(n)
    bpm = 100; bt = 60 / bpm
    chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]  # Am F C G
    f = lambda m: 440 * 2 ** ((m - 69) / 12)
    bar = bt * 4
    for ci in range(int(total / bar) + 2):
        ch = chords[ci % 4]; s0 = int(ci * bar * SR); s1 = min(n, int((ci + 1) * bar * SR))
        if s0 >= n: break
        tt = t[s0:s1] - ci * bar
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.4)
        for m in ch:
            for det in (-0.08, 0.08):
                out[s0:s1] += 0.035 * env * np.sin(2 * np.pi * f(m + det) * tt)
        # bass
        out[s0:s1] += 0.09 * env * np.sin(2 * np.pi * f(ch[0] - 24) * tt)
        # arp
        for st in range(8):
            a0 = s0 + int(st * bt / 2 * SR); L = int(0.22 * SR)
            if a0 + L > n: break
            tt2 = np.arange(L) / SR
            out[a0:a0 + L] += 0.04 * np.exp(-tt2 * 14) * np.sin(2 * np.pi * f(ch[st % 3] + 12) * tt2)
    # kick + hat
    for b in range(int(total / bt) + 1):
        s0 = int(b * bt * SR); L = int(0.25 * SR)
        if s0 + L > n: break
        tt = np.arange(L) / SR
        fr = 50 + 90 * np.exp(-tt * 30)
        out[s0:s0 + L] += 0.30 * np.exp(-tt * 12) * np.sin(2 * np.pi * np.cumsum(fr) / SR)
        h0 = s0 + int(bt / 2 * SR); Lh = int(0.05 * SR)
        if h0 + Lh < n:
            rng = np.random.default_rng(b)
            out[h0:h0 + Lh] += 0.05 * np.exp(-np.arange(Lh) / SR * 80) * rng.standard_normal(Lh)
    # tiếng vút ở mỗi lần chuyển cảnh, tiếng đập ở cú đá
    rng = np.random.default_rng(1)
    for b in beats[1:]:
        s0 = int((b['t0'] - 0.18) * SR); L = int(0.3 * SR)
        if s0 < 0 or s0 + L > n: continue
        noise = rng.standard_normal(L)
        noise = np.convolve(noise, np.ones(12) / 12, 'same')
        env = np.sin(np.pi * np.arange(L) / L) ** 2
        out[s0:s0 + L] += 0.10 * env * noise
    hit = int(0.25 * SR); L = int(0.5 * SR); tt = np.arange(L) / SR
    out[hit:hit + L] += 0.45 * np.exp(-tt * 9) * np.sin(2 * np.pi * (40 + 60 * np.exp(-tt * 20)) * tt) + \
        0.12 * np.exp(-tt * 25) * rng.standard_normal(L)
    # nhỏ dần cuối
    fade = int(1.2 * SR); out[int(total * SR) - fade:int(total * SR)] *= np.linspace(1, 0, fade)
    out[int(total * SR):] = 0
    out *= 0.35 if ducked else 1.0
    out = np.tanh(out * 1.2) * 0.8
    return out[:int(total * SR)]

def write_wav(path, x):
    x = np.clip(x, -1, 1); st = np.repeat((x * 32000).astype(np.int16)[:, None], 2, axis=1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

def main():
    out = sys.argv[1]
    voice = sys.argv[2] if len(sys.argv) > 3 else None
    spans = [tuple(x) for x in json.load(open(sys.argv[3]))] if voice else est_spans()
    beats, total = plan(spans)
    wav = out + '.music.wav'
    write_wav(wav, music(total, beats, ducked=bool(voice)))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav]
    if voice:
        cmd += ['-i', voice, '-filter_complex', '[1:a][2:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]',
                '-map', '0:v', '-map', '[a]']
    else:
        cmd += ['-filter_complex', '[1:a]loudnorm=I=-16:TP=-1.5[a]', '-map', '0:v', '-map', '[a]']
    cmd += ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
            '-ar', '48000', '-movflags', '+faststart', '-shortest', out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(total * FPS)
    for fi in range(nf):
        t = fi / FPS
        ctx = cairo.Context(surf); ctx.set_operator(cairo.OPERATOR_SOURCE); ctx.set_source_rgba(0, 0, 0, 1); ctx.paint()
        render_frame(beats, total, spans, t, surf)
        surf.flush()
        pr.stdin.write(bytes(surf.get_data()))
    pr.stdin.close(); pr.wait()
    os.remove(wav)
    print('xong', out, round(total, 2), 's', len(beats), 'cảnh')

if __name__ == '__main__':
    main()

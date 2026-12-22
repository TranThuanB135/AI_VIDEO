# -*- coding: utf-8 -*-
# ── Reel "robot vụng tay" (robot-tay-reel/, 15/12/2026) ──
# Robot vẽ là hình khối đơn giản (đầu có kính, thân, tay chân là thanh), rõ là máy, không vẽ người.
# Sơ đồ cảm giác chạm vẽ theo nguồn trong robot-tay-reel/research.md: da tay người có khoảng 17.000
# đầu dò (Vallbo & Johansson 1984); tay robot thường ít cảm biến, hầu như chỉ để biết đã chạm chưa
# (Fabisch và cộng sự 2025); gây tê đầu ngón thì người cũng không chỉnh được lực bóp (Johansson & Flanagan 2009).
# Chấm trong bảng rải theo công thức, không phải vị trí thụ thể thật.

RT_BG0, RT_BG1 = (51, 65, 85), (30, 41, 59)
RT_STEEL, RT_JOINT, RT_VISOR = (226, 232, 240), (148, 163, 184), (56, 189, 248)
RT_AMBER, RT_RED, RT_GREEN = (250, 204, 21), (239, 68, 68), (34, 197, 94)
RT_FLOOR = 1080


def _rt_bg(light=False):
    if light:
        img, d = canvas((241, 245, 249))
        return img, d
    img = grad(RT_BG0, RT_BG1)
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    return img, d


def _rt_rot(p, c, ang):
    a = math.radians(ang)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def _rt_limb(base, a1, a2, L):
    """Hai đoạn thẳng từ base. Góc tính từ hướng thẳng xuống, dương là về phía trước (phải)."""
    r1, r2 = math.radians(a1), math.radians(a2)
    j = (base[0] + L * math.sin(r1), base[1] + L * math.cos(r1))
    e = (j[0] + L * math.sin(r2), j[1] + L * math.cos(r2))
    return j, e


def robot(d, hx, hy, s, rot=0.0, arms=((20, 40), (-20, -10)), legs=((10, 0), (-10, 0)),
          col=RT_STEEL, glove=None):
    """Robot hình khối. (hx, hy) là hông; s là chiều cao thân tính bằng px. rot quay cả thân quanh hông."""
    c = (hx, hy)
    P = lambda x, y: _rt_rot((hx + x * s, hy + y * s), c, rot)
    w = max(6, int(0.15 * s))
    # chân
    for i, (a1, a2) in enumerate(legs):
        hip = P(0.13 if i else -0.13, 0.0)
        j, e = _rt_limb(hip, a1 - rot, a2 - rot, 0.55 * s)
        d.line([hip, j, e], fill=RT_JOINT, width=w, joint='curve')
        d.ellipse((j[0] - w * 0.6, j[1] - w * 0.6, j[0] + w * 0.6, j[1] + w * 0.6), fill=col)
        d.ellipse((e[0] - w * 0.8, e[1] - w * 0.5, e[0] + w * 0.8, e[1] + w * 0.5), fill=col)
    # thân
    d.polygon([P(-0.26, -0.02), P(0.26, -0.02), P(0.3, -0.95), P(-0.3, -0.95)], fill=col)
    d.polygon([P(-0.18, -0.35), P(0.18, -0.35), P(0.18, -0.62), P(-0.18, -0.62)], fill=RT_JOINT)
    # đầu
    d.polygon([P(-0.2, -1.03), P(0.2, -1.03), P(0.2, -1.38), P(-0.2, -1.38)], fill=col)
    d.polygon([P(-0.14, -1.16), P(0.17, -1.16), P(0.17, -1.27), P(-0.14, -1.27)], fill=RT_VISOR)
    # tay
    for i, (a1, a2) in enumerate(arms):
        sh = P(0.32 if i else -0.32, -0.88)
        j, e = _rt_limb(sh, a1 - rot, a2 - rot, 0.42 * s)
        d.line([sh, j, e], fill=RT_JOINT, width=int(w * 0.85), joint='curve')
        d.ellipse((sh[0] - w * 0.6, sh[1] - w * 0.6, sh[0] + w * 0.6, sh[1] + w * 0.6), fill=col)
        r = w * (1.2 if glove else 0.6)
        d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=glove or col)


def _rt_floor(d, y=RT_FLOOR):
    d.rectangle((0, y, W, y + 10), fill=(100, 116, 139))
    for k in range(12):
        d.line((k * 100 - 20, y + 10, k * 100 - 60, y + 60), fill=(71, 85, 105), width=4)


def _rt_cup(d, cx, by, s=1.0, squeeze=0.0, col=(255, 255, 255), lid=(120, 53, 15)):
    """Cốc giấy: đáy ở by. squeeze 0..1 bóp méo hai thành."""
    u = s
    top_w, bot_w, h = 120 * u, 86 * u, 230 * u
    pinch = 38 * u * squeeze
    pts = [(cx - top_w, by - h), (cx + top_w, by - h),
           (cx + bot_w * 0.5 + top_w * 0.5 - pinch, by - h * 0.5),
           (cx + bot_w, by), (cx - bot_w, by),
           (cx - bot_w * 0.5 - top_w * 0.5 + pinch, by - h * 0.5)]
    d.polygon(pts, fill=col)
    d.rectangle((cx - top_w - 8 * u, by - h - 26 * u, cx + top_w + 8 * u, by - h + 4 * u), fill=lid)
    d.rectangle((cx - bot_w * 0.95 - 4, by - h * 0.62, cx + bot_w * 0.95 + 4, by - h * 0.38),
                fill=(180, 83, 9))
    if squeeze > 0.3:
        for k in (-1, 1):
            x = cx + k * (top_w * 0.5 + bot_w * 0.5 - pinch) * 0.75
            d.line([(x, by - h * 0.7), (x + k * 12, by - h * 0.55), (x - k * 6, by - h * 0.4)],
                   fill=(148, 163, 184), width=5)


@scene('rt_doan', 1.4)
def rt_doan(t, dur):
    """Hai thẻ "Lộn nhào" và "Cầm cốc", dấu hỏi giữa; khung sáng nhảy qua lại như đang đoán."""
    img, d = _rt_bg()
    pick = int(t / 0.33) % 2
    for i, (name, x) in enumerate((('Lộn nhào', W / 2 - 245), ('Cầm cốc', W / 2 + 245))):
        on = i == pick
        y0 = 520 - (18 if on else 0)
        d.rounded_rectangle((x - 210, y0, x + 210, y0 + 520), 40,
                            fill=(255, 255, 255) if on else (71, 85, 105),
                            outline=RT_AMBER if on else None, width=10)
        if i == 0:
            robot(d, x, y0 + 330, 150, rot=-120 * (t % 1.0) if on else 0,
                  arms=((150, 160), (-150, -160)), legs=((40, 80), (-10, 60)),
                  col=(71, 85, 105) if on else RT_STEEL)
        else:
            _rt_cup(d, x, y0 + 380, 1.0, col=(226, 232, 240) if not on else (241, 245, 249))
        text(d, name, x, y0 + 450, 50, (15, 23, 42) if on else (241, 245, 249), 'ExtraBold')
    k = 0.85 + 0.15 * math.sin(t * 9)
    text(d, '?', W / 2, 1230, int(170 * k), RT_AMBER, 'ExtraBold')
    return label(img)


@scene('rt_nhay_xa', 1.6)
def rt_nhay_xa(t, dur):
    """Robot lấy đà, bật lên theo đường cong, lộn một vòng giữa không rồi tiếp đất xa."""
    img, d = _rt_bg()
    _rt_floor(d)
    k = easeio(clamp((t - 0.15) / 1.15))
    x = mix(190, 850, k)
    hop = 380 * 4 * k * (1 - k)
    hy = RT_FLOOR - 120 - hop
    for j in range(1, 7):                      # vệt bay
        kk = clamp(k - j * 0.05)
        if kk <= 0:
            break
        tx, ty = mix(190, 850, kk), RT_FLOOR - 160 - 380 * 4 * kk * (1 - kk)
        r = 16 - j * 2
        d.ellipse((tx - r, ty - r, tx + r, ty + r), fill=(250, 204, 21, 160 - j * 22))
    crouch = 0 < k < 1
    robot(d, x, hy, 210, rot=-360 * k,
          arms=((150, 170), (-150, -170)) if crouch else ((20, 40), (-20, -10)),
          legs=((70, 140), (-20, 90)) if crouch else ((10, 0), (-10, 0)))
    if k >= 1:
        for j in range(5):
            a = math.radians(200 + j * 35)
            r = 60 + 90 * clamp((t - 1.3) / 0.3)
            d.line((x + 40 * math.cos(a), RT_FLOOR + 40 * math.sin(a) * 0.3,
                    x + r * math.cos(a), RT_FLOOR + r * math.sin(a) * 0.3), fill=RT_AMBER, width=6)
    return label(img)


@scene('rt_bi_da', 1.9)
def rt_bi_da(t, dur):
    """Robot đứng thì bị một cú đá vào hông, ngã ngửa, rồi tự bật dậy."""
    img, d = _rt_bg()
    _rt_floor(d)
    hit = 0.25
    fall = easeio(clamp((t - hit) / 0.35))
    up = easeio(clamp((t - 0.95) / 0.55))
    rot = -82 * fall * (1 - up)
    hy = RT_FLOOR - 120 * (1 - 0.75 * fall * (1 - up)) - 30 * math.sin(math.pi * up)
    if hit - 0.05 < t < hit + 0.3:                # chớp va chạm
        u = (t - hit + 0.05) / 0.35
        cx, cy = W / 2 + 150, RT_FLOOR - 330
        for j in range(9):
            a = math.radians(j * 40)
            d.line((cx + 30 * math.cos(a), cy + 30 * math.sin(a),
                    cx + (60 + 120 * u) * math.cos(a), cy + (60 + 120 * u) * math.sin(a)),
                   fill=(*RT_RED, int(255 * (1 - u))), width=10)
    robot(d, W / 2, hy, 230, rot=rot,
          arms=((40 + 60 * fall * (1 - up), 70), (-40 - 60 * fall * (1 - up), -60)),
          legs=((30 * fall * (1 - up), 0), (-20 * fall * (1 - up), 0)))
    return label(img)


@scene('rt_dam_boc', 1.6)
def rt_dam_boc(t, dur):
    """Robot đấm bốc: hai tay thay nhau đấm thẳng, chân nhún, bao cát lắc theo cú đấm."""
    img, d = _rt_bg()
    _rt_floor(d)
    ph = (t * 2.6) % 1.0
    jab = math.sin(math.pi * clamp(ph / 0.5)) if ph < 0.5 else 0.0
    jab2 = math.sin(math.pi * clamp((ph - 0.5) / 0.5)) if ph >= 0.5 else 0.0
    bob = 14 * math.sin(t * 16)
    bx = 820 + 30 * (jab + jab2)
    d.line((bx, 380, bx, 520), fill=(100, 116, 139), width=8)
    d.rounded_rectangle((bx - 90, 520, bx + 90, 900), 50, fill=(185, 28, 28))
    d.rounded_rectangle((bx - 90, 560, bx + 90, 590), 10, fill=(127, 29, 29))
    robot(d, 420, RT_FLOOR - 125 + bob, 230,
          arms=((95 + 0 * jab, 95 - 0 * jab + (0 if jab else -120)), (60 + 40 * jab2, 80 + 20 * jab2)),
          legs=((25, -5), (-25, 5)), glove=RT_RED)
    return label(img)


@scene('rt_kep_coc', 1.8)
def rt_kep_coc(t, dur):
    """Hai ngàm kẹp robot khép vào cốc giấy, khép quá tay: cốc móp, cà phê bắn lên."""
    img, d = _rt_bg()
    d.rectangle((0, 1010, W, 1060), fill=(120, 113, 108))
    close = easeio(clamp((t - 0.2) / 0.8))
    sq = clamp((close - 0.6) / 0.4)
    cx, by = W / 2, 1010
    _rt_cup(d, cx, by, 1.4, squeeze=sq)
    gap = mix(430, 170 - 60 * sq, close)
    for k in (-1, 1):
        x = cx + k * gap                         # mặt trong của ngàm
        box = lambda x0, y0, x1, y1: (min(x0, x1), y0, max(x0, x1), y1)
        d.rectangle(box(x, 640, x + k * 44, 900), fill=RT_STEEL)
        d.rectangle(box(x + k * 44, 700, x + k * 250, 760), fill=RT_JOINT)
        d.rounded_rectangle(box(x + k * 230, 620, x + k * 560, 840), 30, fill=(71, 85, 105))
    if sq > 0.2:
        for j in range(8):
            u = clamp((t - 1.15) / 0.6)
            a = math.radians(-150 + j * 17)
            r = 40 + 260 * u
            x, y = cx + r * math.cos(a), 640 - 30 + r * math.sin(a) + 300 * u * u
            rr = 16 - j % 3 * 3
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(146, 64, 14, int(255 * (1 - u * 0.6))))
    return label(img)


@scene('rt_moravec', 2.3)
def rt_moravec(t, dur):
    """Bảng hai cột "Với người / Với máy": cầm cốc dễ / khó, đánh cờ khó / dễ; từng ô bật ra."""
    img, d = _rt_bg(light=True)
    text(d, 'Với người', 600, 520, 46, (71, 85, 105), 'ExtraBold')
    text(d, 'Với máy', 880, 520, 46, (71, 85, 105), 'ExtraBold')
    rows = (('Cầm cốc', ('Dễ', RT_GREEN), ('Khó', RT_RED)),
            ('Đánh cờ', ('Khó', RT_RED), ('Dễ', RT_GREEN)))
    for i, (name, a, b) in enumerate(rows):
        y = 690 + i * 260
        d.rounded_rectangle((60, y - 100, W - 60, y + 100), 36, fill=(255, 255, 255))
        text(d, name, 100, y, 56, (15, 23, 42), 'ExtraBold', 'lm')
        for j, ((word, col), x) in enumerate(((a, 600), (b, 880))):
            k = ease(clamp((t - 0.25 - i * 0.55 - j * 0.25) / 0.3))
            if k <= 0:
                continue
            r = 92 * (0.6 + 0.4 * k)
            d.rounded_rectangle((x - 120, y - r * 0.8, x + 120, y + r * 0.8), 30, fill=(*col, int(255 * k)))
            text(d, word, x, y, int(54 * (0.7 + 0.3 * k)), (255, 255, 255), 'ExtraBold')
    return label(img)


def _rt_dots(n, box, seed=1.0):
    x0, y0, x1, y1 = box
    out = []
    for i in range(n):
        u = (math.sin(i * 12.9898 * seed + 78.233) * 43758.5453) % 1.0
        v = (math.sin(i * 39.3468 * seed + 11.135) * 24634.6345) % 1.0
        out.append((x0 + u * (x1 - x0), y0 + v * (y1 - y0)))
    return out


@scene('rt_tay_cham', 2.0)
def rt_tay_cham(t, dur):
    """Bảng "Tay người": chấm cảm giác dày dần lên kín khung, số đếm chạy tới khoảng 17.000."""
    img, d = _rt_bg(light=True)
    box = (110, 520, W - 110, 1110)
    d.rounded_rectangle((box[0] - 30, box[1] - 120, box[2] + 30, box[3] + 30), 44, fill=(255, 255, 255))
    text(d, 'Tay người', W / 2, box[1] - 60, 56, (15, 23, 42), 'ExtraBold')
    k = ease(clamp((t - 0.1) / 1.5))
    pts = _rt_dots(int(900 * k), box)
    for x, y in pts:
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(14, 165, 233))
    n = int(round(17000 * k / 100.0)) * 100
    s = '{:,}'.format(n).replace(',', '.')
    pill(d, W / 2, box[3] - 70, '~%s đầu dò' % s, 50, fill=(15, 23, 42, 235), col=RT_AMBER)
    return label(img)


@scene('rt_cham_chua', 2.0)
def rt_cham_chua(t, dur):
    """Bảng "Tay robot": vài chấm cảm biến; đèn chỉ bật/tắt giữa "Chạm" và "Chưa chạm"."""
    img, d = _rt_bg(light=True)
    box = (110, 520, W - 110, 1110)
    d.rounded_rectangle((box[0] - 30, box[1] - 120, box[2] + 30, box[3] + 30), 44, fill=(255, 255, 255))
    text(d, 'Tay robot', W / 2, box[1] - 60, 56, (15, 23, 42), 'ExtraBold')
    for x, y in ((330, 640), (W / 2, 700), (750, 640)):
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(14, 165, 233))
    on = int(t / 0.45) % 2 == 1
    cy = 930
    col = RT_GREEN if on else (148, 163, 184)
    d.ellipse((W / 2 - 330 - 60, cy - 60, W / 2 - 330 + 60, cy + 60), fill=col)
    if on:
        d.ellipse((W / 2 - 330 - 90, cy - 90, W / 2 - 330 + 90, cy + 90), outline=(*RT_GREEN, 120), width=10)
    text(d, 'Chạm' if on else 'Chưa chạm', W / 2 - 220, cy, 64, (15, 23, 42), 'ExtraBold', 'lm')
    return label(img)


@scene('rt_luc_bop', 1.9)
def rt_luc_bop(t, dur):
    """Đồng hồ "Lực bóp" có vùng xanh "vừa"; kim vọt qua vùng đỏ, quả trứng nứt."""
    img, d = _rt_bg(light=True)
    cx, cy, r = W / 2, 930, 360
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(226, 232, 240))
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 245, 290, fill=(*RT_GREEN, 255))
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 315, 360, fill=(*RT_RED, 255))
    d.pieslice((cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72), 180, 360, fill=(241, 245, 249))
    text(d, 'vừa', cx + r * 0.9 * math.cos(math.radians(267.5)), cy + r * 0.9 * math.sin(math.radians(267.5)) - 70,
         42, RT_GREEN, 'ExtraBold')
    text(d, 'Lực bóp', cx, cy - 120, 50, (15, 23, 42), 'ExtraBold')
    k = easeio(clamp((t - 0.2) / 1.0))
    ang = math.radians(mix(200, 345, k) + 4 * math.sin(t * 30) * k)
    d.line((cx, cy, cx + r * 0.8 * math.cos(ang), cy + r * 0.8 * math.sin(ang)), fill=(15, 23, 42), width=14)
    d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(15, 23, 42))
    ex, ey = cx, cy + 130
    d.ellipse((ex - 70, ey - 10, ex + 70, ey + 170), fill=(254, 243, 199), outline=(217, 119, 6), width=4)
    crack = clamp((t - 1.15) / 0.4)
    if crack > 0:
        pts = [(ex - 60, ey + 80), (ex - 30, ey + 60), (ex - 10, ey + 95), (ex + 20, ey + 55), (ex + 60, ey + 85)]
        n = 1 + int(crack * (len(pts) - 1))
        d.line(pts[:n + 1], fill=(120, 53, 15), width=6, joint='curve')
    return label(img)


@scene('rt_lon_nhao', 2.0)
def rt_lon_nhao(t, dur):
    """Robot lộn nhào tại chỗ rất gọn, cạnh đó là cái cốc trên bàn mà nó với tay tới thì run."""
    img, d = _rt_bg()
    _rt_floor(d)
    d.rectangle((640, 880, 980, 905), fill=(146, 64, 14))
    d.rectangle((665, 905, 690, RT_FLOOR), fill=(120, 53, 15))
    d.rectangle((930, 905, 955, RT_FLOOR), fill=(120, 53, 15))
    _rt_cup(d, 830, 880, 0.75)
    k = easeio(clamp((t - 0.1) / 0.9))
    hop = 300 * 4 * k * (1 - k)
    reach = clamp((t - 1.15) / 0.5)
    shake = 9 * math.sin(t * 40) * reach
    robot(d, 360, RT_FLOOR - 120 - hop, 210, rot=-360 * k,
          arms=((40 - 20 * reach, 60 - 70 * reach + shake), (-20, -10)) if k >= 1 or k == 0 else
          ((150, 170), (-150, -170)),
          legs=((10, 0), (-10, 0)) if k >= 1 or k == 0 else ((70, 140), (-20, 90)))
    return label(img)


@scene('rt_hoi_viec_nha', 2.6)
def rt_hoi_viec_nha(t, dur):
    """Thẻ cuối: cái cốc, cái chảo, chiếc áo gấp quanh một dấu hỏi, vòng sáng tỏa ra."""
    img = grad(RT_BG0, RT_BG1)
    rings(img, W / 2, 830, t, RT_AMBER)
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    for i, (x, y) in enumerate(((250, 620), (W - 250, 620), (W / 2, 1080))):
        bob = 10 * math.sin(t * 4 + i * 2)
        d.ellipse((x - 110, y - 110 + bob, x + 110, y + 110 + bob), fill=(255, 255, 255))
        if i == 0:
            _rt_cup(d, x, y + 70 + bob, 0.55)
        elif i == 1:
            d.ellipse((x - 70, y - 40 + bob, x + 50, y + 40 + bob), fill=(51, 65, 85))
            d.rectangle((x + 40, y - 12 + bob, x + 100, y + 12 + bob), fill=(51, 65, 85))
        else:
            d.polygon([(x - 70, y - 50 + bob), (x - 25, y - 70 + bob), (x + 25, y - 70 + bob),
                       (x + 70, y - 50 + bob), (x + 60, y + 60 + bob), (x - 60, y + 60 + bob)], fill=(59, 130, 246))
    text(d, '?', W / 2, 830, 200, RT_AMBER, 'ExtraBold')
    return label(img)

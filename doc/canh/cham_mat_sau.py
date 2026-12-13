# -*- coding: utf-8 -*-
# ── Reel "chạm vào mặt sau iPhone để chụp màn hình" (cham-mat-sau-reel/, 13/12/2026) ──
# Điện thoại vẽ dáng chung (không logo táo), trang Cài đặt vẽ lại theo tên mục tiếng Việt của iOS.


def _ripple(d, cx, cy, u, col=(56, 189, 248)):
    if 0 < u < 1:
        r = 40 + 160 * u
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*col, int(230 * (1 - u))), width=10)


@scene('cm_go_lung', 1.6)
def cm_go_lung(t, dur):
    """Mặt lưng điện thoại: hai cú gõ tỏa vòng sóng, mặt lưng sáng lên."""
    img, d = canvas((15, 23, 42), True)
    phone_back(img, W / 2, 900, 520, glow=seg(t, 0.9, 0.3))
    d = ImageDraw.Draw(img, 'RGBA')
    for j, t0 in enumerate((0.15, 0.55)):
        _ripple(d, W / 2, 1050, clamp((t - t0) / 0.5))
        k = seg(t, t0, 0.1)
        if k > 0:
            pill(d, W / 2 - 90 + j * 180, 1500, 'Cộc', 40, fill=(56, 189, 248, int(230 * k)))
    return label(img)


@scene('cm_chup_man_hinh', 1.6)
def cm_chup_man_hinh(t, dur):
    """Màn hình nháy trắng, ảnh chụp thu nhỏ trượt về góc dưới."""
    base, d = canvas((241, 245, 249))
    status(d, False)
    text(d, 'Tin nhắn', W / 2, 260, 56, INK, 'ExtraBold')
    for i in range(5):
        y = 400 + i * 220
        d.rounded_rectangle((60 if i % 2 == 0 else 360, y, 720 if i % 2 == 0 else W - 60, y + 170), 40,
                            fill=(255, 255, 255) if i % 2 == 0 else (191, 219, 254))
    u = easeio(clamp((t - 0.3) / 0.7))
    img = Image.new('RGB', (W, H), (40, 40, 40))
    s = mix(1.0, 0.3, u)
    sm = base.resize((int(W * s), int(H * s)))
    x = int(mix(0, 70, u)); y = int(mix(0, H - H * 0.3 - 180, u))
    img.paste(sm, (x, y))
    d2 = ImageDraw.Draw(img, 'RGBA')
    if u > 0:
        d2.rounded_rectangle((x - 6, y - 6, x + W * s + 6, y + H * s + 6), 20, outline=(255, 255, 255), width=8)
    f = 1 - clamp(abs(t - 0.25) / 0.15)
    if f > 0:
        d2.rectangle((0, 0, W, H), fill=(255, 255, 255, int(255 * f)))
    k = seg(t, 1.05, 0.3)
    if k > 0:
        pill(d2, W / 2 + 120, H - 400, 'Đã chụp màn hình', 44, fill=(22, 163, 74, int(235 * k)))
    return label(img)


@scene('cm_hai_nut', 1.8)
def cm_hai_nut(t, dur):
    """Cạnh điện thoại: hai ngón bấm hai nút cùng lúc, rồi cả cảnh bị gạch chéo."""
    img, d = canvas((241, 245, 249))
    d.rounded_rectangle((W / 2 - 70, 420, W / 2 + 70, 1420), 60, fill=SLATE)
    press = 14 * abs(math.sin(t * 6)) if t < 0.9 else 0
    d.rounded_rectangle((W / 2 - 92 + press, 620, W / 2 - 66, 760), 10, fill=(100, 116, 139))
    d.rounded_rectangle((W / 2 + 66, 700, W / 2 + 92 - press, 900), 10, fill=(100, 116, 139))
    for x, y in ((W / 2 - 190 + press, 690), (W / 2 + 190 - press, 800)):
        d.ellipse((x - 80, y - 60, x + 80, y + 60), fill=(253, 186, 116))
    text(d, 'Bấm cùng lúc', W / 2, 1530, 46, SLATE, 'ExtraBold')
    cross(d, W / 2 + 280, 480, 110, REDC, seg(t, 1.0, 0.4))
    return label(img)


@scene('cm_ios14', 1.8)
def cm_ios14(t, dur):
    """Hai thẻ điều kiện hiện dần, mỗi thẻ một dấu tích."""
    img, d = canvas((255, 255, 255))
    for i, (a, b) in enumerate((('iOS 14', 'trở lên'), ('iPhone 8', 'trở lên'))):
        k = seg(t, 0.1 + i * 0.5, 0.35)
        if k <= 0:
            continue
        y = 560 + i * 380 + (1 - ease(k)) * 60
        d.rounded_rectangle((90, y, W - 90, y + 300), 50, fill=(241, 245, 249, int(255 * k)))
        d.text((170, y + 120), a, font=font(96, 'ExtraBold'), fill=(17, 24, 39, int(255 * k)), anchor='lm')
        d.text((170, y + 220), b, font=font(44, 'SemiBold'), fill=(100, 116, 139, int(255 * k)), anchor='lm')
        check(d, W - 220, y + 150, 80, OKG, seg(t, 0.3 + i * 0.5, 0.3))
    return label(img)


def _tile(d, cx, cy, s, col, kind):
    d.rounded_rectangle((cx - s, cy - s, cx + s, cy + s), s * 0.45, fill=col)
    if kind == 'cam':
        d.rounded_rectangle((cx - s * 0.6, cy - s * 0.35, cx + s * 0.6, cy + s * 0.45), 20, fill=(255, 255, 255))
        d.ellipse((cx - s * 0.25, cy - s * 0.2, cx + s * 0.25, cy + s * 0.3), fill=col)
    else:
        d.ellipse((cx - s * 0.12, cy - s * 0.6, cx + s * 0.12, cy - s * 0.36), fill=(255, 255, 255))
        d.line([(cx - s * 0.5, cy - s * 0.2), (cx + s * 0.5, cy - s * 0.2)], fill=(255, 255, 255), width=int(s * 0.12))
        d.line([(cx, cy - s * 0.2), (cx, cy + s * 0.2)], fill=(255, 255, 255), width=int(s * 0.12))
        d.line([(cx, cy + s * 0.2), (cx - s * 0.3, cy + s * 0.6)], fill=(255, 255, 255), width=int(s * 0.12))
        d.line([(cx, cy + s * 0.2), (cx + s * 0.3, cy + s * 0.6)], fill=(255, 255, 255), width=int(s * 0.12))


@scene('cm_khong_camera', 2.0)
def cm_khong_camera(t, dur):
    """Ô Camera bị gạch, mũi tên chuyển sang ô Trợ năng sáng lên."""
    img, d = canvas((241, 245, 249))
    _tile(d, 300, 820, 150, (100, 116, 139), 'cam')
    text(d, 'Camera', 300, 1040, 44, SLATE, 'ExtraBold')
    cross(d, 420, 690, 80, REDC, seg(t, 0.2, 0.35))
    u = easeio(clamp((t - 0.7) / 0.5))
    if u > 0:
        d.line((440, 820, mix(440, 620, u), 820), fill=(0, 122, 255), width=14)
    k = seg(t, 1.1, 0.35)
    _tile(d, 780, 820, 150 * (0.85 + 0.15 * k), mixc((148, 163, 184), (0, 122, 255), k), 'tro')
    text(d, 'Trợ năng', 780, 1040, 44, mixc(SLATE, (0, 122, 255), k), 'ExtraBold')
    return label(img)


@scene('cm_duong_dan', 4.4)
def cm_duong_dan(t, dur):
    """Cài đặt → Trợ năng → Cảm ứng → kéo xuống → Chạm vào mặt sau."""
    p1 = lambda hk: ios_page('Cài đặt', ['Cài đặt chung', 'Trợ năng', 'Màn hình & Độ sáng', 'Pin', 'Camera'],
                             hl=1, hk=hk)
    p2 = lambda hk: ios_page('Trợ năng', ['VoiceOver', 'Thu phóng', 'Màn hình & Cỡ chữ', 'Cảm ứng', 'Face ID & Chú ý'],
                             hl=3, hk=hk, back='Cài đặt')
    p3 = lambda hk: ios_page('Cảm ứng', ['AssistiveTouch', 'Thời gian chạm', 'Rung', 'Lắc để hoàn tác',
                                         'Chạm vào mặt sau'], hl=4, hk=hk, back='Trợ năng', note='Kéo xuống cuối trang')
    img = nav(t, dur, [(p1, (W / 2, 480 + 112 + 56)), (p2, (W / 2, 480 + 3 * 112 + 56)),
                       (p3, (W / 2, 480 + 4 * 112 + 56))])
    return label(img)


@scene('cm_chon_chup', 2.6)
def cm_chon_chup(t, dur):
    """Chạm vào mặt sau → Chạm hai lần → dấu ✓ ở Chụp ảnh màn hình."""
    p1 = lambda hk: ios_page('Chạm vào mặt sau', ['Chạm hai lần', 'Chạm ba lần'], hl=0, hk=hk, back='Cảm ứng')
    if t < dur * 0.5:
        img = nav(t, dur * 0.5, [(p1, (W / 2, 480 + 56))])
    else:
        u = (t - dur * 0.5) / (dur * 0.5)
        img = ios_page('Chạm hai lần', ['Không có', 'Trung tâm điều khiển', 'Khóa màn hình', 'Chụp ảnh màn hình', 'Tắt tiếng'],
                       hl=3, hk=clamp((u - 0.2) / 0.2), back='Chạm vào mặt sau', checkrow=3 if u > 0.5 else 0)
        tap(img, W / 2, 480 + 3 * 112 + 56, clamp((u - 0.15) / 0.4))
    return label(img)


@scene('cm_lung_la_nut', 1.8)
def cm_lung_la_nut(t, dur):
    """Điện thoại úp trên bàn gỗ, mặt lưng hiện viền nút bấm sáng nhấp nháy."""
    img, d = canvas((120, 83, 52))
    for y in range(0, H, 90):
        d.line((0, y, W, y + 30), fill=(101, 67, 33), width=6)
    phone_back(img, W / 2, 960, 480, col=(226, 232, 240))
    d = ImageDraw.Draw(img, 'RGBA')
    k = seg(t, 0.4, 0.4)
    if k > 0:
        a = int(255 * k * (0.7 + 0.3 * math.sin(t * 8)))
        d.rounded_rectangle((W / 2 - 160, 1000, W / 2 + 160, 1200), 60, outline=(56, 189, 248, a), width=14)
        pill(d, W / 2, 1420, 'Cũng là một nút bấm', 44, fill=(14, 165, 233, int(235 * k)))
    return label(img)


@scene('cm_hoi_ba_lan', 2.6)
def cm_hoi_ba_lan(t, dur):
    """Thẻ cuối: ba vòng sóng gõ trên mặt lưng, dấu hỏi."""
    img, d = canvas((15, 23, 42), True)
    phone_back(img, W / 2, 900, 440)
    d = ImageDraw.Draw(img, 'RGBA')
    for j in range(3):
        _ripple(d, W / 2, 1020, ((t - j * 0.25) % 1.2) / 0.6)
    text(d, '?', W / 2, 1040, 200, (15, 23, 42), 'ExtraBold')
    return label(img)

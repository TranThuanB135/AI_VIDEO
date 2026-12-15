# -*- coding: utf-8 -*-
# ── Reel "gọi video giả người thân" (goi-video-gia-reel/, 13/12/2026) ──
# Màn hình gọi vẽ lại KHÔNG có người (chỉ ô chữ cái thay ảnh đại diện): người thật nằm ở clip Pixabay.
# Số tiền, tên trên hình là minh họa, không đọc thành lời.


@scene('gv_cuoc_goi_den', 1.4)
def gv_cuoc_goi_den(t, dur):
    """Cuộc gọi video đến từ "Mẹ": vòng sáng quanh ô chữ cái, nút nghe nhún lên xuống."""
    img = call_screen('Mẹ', 'Cuộc gọi video đến…', t)
    d = ImageDraw.Draw(img, 'RGBA')
    b = abs(math.sin(t * 7)) * 22
    d.ellipse((W / 2 + 330 - 95, 1520 - 95 - b, W / 2 + 330 + 95, 1520 + 95 - b), outline=(255, 255, 255, 160), width=6)
    return label(img)


@scene('gv_chuyen_nhanh', 1.8)
def gv_chuyen_nhanh(t, dur):
    """Màn hình chuyển tiền: số tiền gõ nhanh, người nhận là một tên lạ, nút Chuyển bị chạm."""
    img, d = canvas((248, 250, 252))
    d.rectangle((0, 0, W, 330), fill=GREEN)
    status(d, True)
    text(d, 'Chuyển tiền', W / 2, 240, 52, (255, 255, 255), 'ExtraBold')
    d.rounded_rectangle((60, 430, W - 60, 620), 30, fill=(255, 255, 255), outline=(226, 232, 240), width=3)
    text(d, 'Người nhận', 100, 480, 32, MUTED, 'Regular', 'lm')
    text(d, 'NGUYEN VAN H', 100, 560, 46, INK, 'ExtraBold', 'lm')
    d.rounded_rectangle((60, 660, W - 60, 880), 30, fill=(255, 255, 255), outline=(226, 232, 240), width=3)
    text(d, 'Số tiền', 100, 710, 32, MUTED, 'Regular', 'lm')
    full = '20.000.000'
    n = int(len(full) * clamp(t / 0.9))
    text(d, full[:n] + (' |' if cursor_blink(t) and n < len(full) else ''), 100, 800, 74, INK, 'ExtraBold', 'lm')
    text(d, 'VND', W - 110, 800, 40, MUTED, 'SemiBold', 'rm')
    k = seg(t, 1.0, 0.2)
    d.rounded_rectangle((60, 960, W - 60, 1090), 65, fill=mixc(GREEN, (21, 128, 61), k))
    text(d, 'Chuyển', W / 2, 1025, 50, (255, 255, 255), 'ExtraBold')
    tap(img, W / 2, 1025, clamp((t - 1.05) / 0.5))
    return label(img)


@scene('gv_khong_khop', 1.8)
def gv_khong_khop(t, dur):
    """Sơ đồ hai dải: tiếng nói và cử động miệng lệch nhau, chỗ lệch đỏ lên khi vạch chạy qua."""
    img, d = canvas((15, 23, 42), True)
    text(d, 'Giọng nói', 80, 470, 40, (148, 163, 184), 'SemiBold', 'lm')
    text(d, 'Khẩu hình', 80, 800, 40, (148, 163, 184), 'SemiBold', 'lm')
    px = mix(80, W - 80, clamp(t / dur))
    for i in range(30):
        x = 90 + i * 31
        a = 30 + 90 * abs(math.sin(i * 1.7))
        b = 30 + 90 * abs(math.sin((i - 3) * 1.7))
        bad = abs(a - b) > 45 and x < px
        d.rounded_rectangle((x, 620 - a, x + 18, 620 + a * 0.2), 8, fill=(56, 189, 248))
        d.rounded_rectangle((x, 950 - b, x + 18, 950 + b * 0.2), 8, fill=REDC if bad else (148, 163, 184))
    d.line((px, 520, px, 1000), fill=(255, 255, 255), width=5)
    k = seg(t, 1.1, 0.3)
    if k > 0:
        pill(d, W / 2, 1080, 'Lệch nhau', 44, fill=(220, 38, 38, int(230 * k)))
    return label(img)


@scene('gv_dong_ho', 2.2)
def gv_dong_ho(t, dur):
    """Đồng hồ cuộc gọi chạy rất nhanh từ 00:00 tới 00:24 rồi cuộc gọi kết thúc."""
    s = int(24 * clamp(t / 1.5))
    img = call_screen('Mẹ', '', t, timer='00:%02d' % s, ring=False, end_k=seg(t, 1.6, 0.3))
    return label(img)


@scene('gv_canh_bao', 1.8)
def gv_canh_bao(t, dur):
    """Ba thẻ cảnh báo trượt xuống lần lượt trên màn hình khóa."""
    img = grad((15, 23, 42), (51, 65, 85))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    text(d, '08:30', W / 2, 480, 120, (255, 255, 255), 'SemiBold')
    items = ['Cảnh giác cuộc gọi video nhờ chuyển tiền gấp',
             'Kẻ gian làm giả hình và giọng người thân',
             'Không chuyển tiền khi chưa gọi lại số quen']
    for i, s in enumerate(items):
        k = seg(t, 0.15 + i * 0.4, 0.35)
        if k <= 0:
            continue
        y = 590 + i * 175 - (1 - k) * 60
        d.rounded_rectangle((50, y, W - 50, y + 160), 40, fill=(255, 255, 255, int(235 * k)))
        d.ellipse((90, y + 45, 160, y + 115), fill=(*AMBER, int(255 * k)))
        text(d, '!', 125, y + 80, 50, (255, 255, 255), 'ExtraBold')
        for j, line in enumerate(wrap(s, font(36, 'SemiBold'), 760)):
            d.text((190, y + 60 + j * 50), line, font=font(36, 'SemiBold'), fill=(17, 24, 39, int(255 * k)), anchor='lm')
    return label(img)


@scene('gv_chiem_tk', 1.8)
def gv_chiem_tk(t, dur):
    """Tài khoản chat bay từ điện thoại người thân sang một máy lạ; máy lạ báo đã đăng nhập."""
    img, d = canvas((241, 245, 249))
    for cx, name, col in ((260, 'Người thân', (191, 219, 254)), (820, 'Máy lạ', (254, 202, 202))):
        d.rounded_rectangle((cx - 170, 560, cx + 170, 1060), 50, fill=SLATE)
        d.rounded_rectangle((cx - 150, 580, cx + 150, 1040), 36, fill=col)
        text(d, name, cx, 1105, 40, SLATE, 'ExtraBold')
    u = easeio(clamp((t - 0.2) / 1.0))
    x = mix(260, 820, u)
    y = 800 - math.sin(u * math.pi) * 140
    d.ellipse((x - 85, y - 85, x + 85, y + 85), fill=CBLUE)
    text(d, 'Tài khoản', x, y, 30, (255, 255, 255), 'ExtraBold')
    k = seg(t, 1.25, 0.3)
    if k > 0:
        pill(d, 820, 950, 'Đã đăng nhập', 32, fill=(220, 38, 38, int(235 * k)))
    return label(img)


@scene('gv_ghep_mat', 2.2)
def gv_ghep_mat(t, dur):
    """Ảnh, video, giọng nói đăng công khai bay vào một hộp "làm giả", thanh tiến độ chạy đầy."""
    img, d = canvas((15, 23, 42), True)
    bx = (W / 2 - 280, 780, W / 2 + 280, 1110)
    d.rounded_rectangle(bx, 40, fill=(30, 41, 59), outline=(248, 113, 113), width=6)
    text(d, 'Mặt giả', W / 2, 880, 64, (255, 255, 255), 'ExtraBold')
    text(d, 'Giọng giả', W / 2, 965, 52, (252, 165, 165), 'SemiBold')
    p = clamp((t - 0.6) / 1.4)
    d.rounded_rectangle((W / 2 - 220, 1040, W / 2 + 220, 1064), 10, fill=(51, 65, 85))
    d.rounded_rectangle((W / 2 - 220, 1040, W / 2 - 220 + 440 * p, 1064), 10, fill=(248, 113, 113))
    srcs = [(150, 600, 'anh'), (420, 565, 'video'), (680, 600, 'anh'), (930, 565, 'mic'), (260, 720, 'video'), (820, 720, 'anh')]
    for i, (x0, y0, kind) in enumerate(srcs):
        u = easeio(clamp((t - 0.1 * i) / 1.1))
        x, y = mix(x0, W / 2, u), mix(y0, 950, u)
        s = mix(1.0, 0.3, u)
        a = int(255 * (1 - clamp((u - 0.85) / 0.15)))
        if a <= 0:
            continue
        w2, h2 = 90 * s, 70 * s
        d.rounded_rectangle((x - w2, y - h2, x + w2, y + h2), 16 * s, fill=(226, 232, 240, a))
        if kind == 'anh':
            d.polygon([(x - w2 * 0.7, y + h2 * 0.6), (x - w2 * 0.1, y - h2 * 0.3), (x + w2 * 0.6, y + h2 * 0.6)], fill=(34, 197, 94, a))
            d.ellipse((x + w2 * 0.3, y - h2 * 0.7, x + w2 * 0.6, y - h2 * 0.3), fill=(250, 204, 21, a))
        elif kind == 'video':
            d.polygon([(x - 20 * s, y - 30 * s), (x - 20 * s, y + 30 * s), (x + 30 * s, y)], fill=(30, 41, 59, a))
        else:
            for j in range(7):
                hh = (20 + 40 * abs(math.sin(j * 1.3 + t * 8))) * s
                d.rounded_rectangle((x - 60 * s + j * 18 * s, y - hh / 2, x - 50 * s + j * 18 * s, y + hh / 2), 4, fill=(56, 189, 248, a))
    return label(img)


@scene('gv_tat_may', 1.4)
def gv_tat_may(t, dur):
    """Ngón chạm nút đỏ, cuộc gọi tắt."""
    img = call_screen('Mẹ', '00:09', t, ring=False, end_k=seg(t, 0.7, 0.3))
    tap(img, W / 2 - 330, 1520, clamp((t - 0.25) / 0.5))
    return label(img)


@scene('gv_goi_lai', 1.8)
def gv_goi_lai(t, dur):
    """Danh bạ: chạm số điện thoại thường đã lưu của "Mẹ", máy bắt đầu đổ chuông."""
    img, d = canvas((255, 255, 255))
    d.ellipse((W / 2 - 120, 400, W / 2 + 120, 640), fill=(191, 219, 254))
    text(d, 'M', W / 2, 520, 110, CBLUE, 'ExtraBold')
    text(d, 'Mẹ', W / 2, 720, 64, INK, 'ExtraBold')
    d.rounded_rectangle((60, 820, W - 60, 990), 30, fill=(241, 245, 249))
    text(d, 'Di động', 110, 865, 32, MUTED, 'Regular', 'lm')
    text(d, '09•• ••• •••', 110, 935, 48, INK, 'SemiBold', 'lm')
    d.ellipse((W - 200, 845, W - 90, 955), fill=OKG)
    d.rounded_rectangle((W - 170, 885, W - 120, 915), 12, fill=(255, 255, 255))
    tap(img, W - 145, 900, clamp((t - 0.2) / 0.5))
    k = seg(t, 0.75, 0.3)
    if k > 0:
        pill(d, W / 2, 1080, 'Đang gọi số đã lưu…', 40, fill=(22, 163, 74, int(235 * k)))
    return label(img)


@scene('gv_cau_rieng', 1.8)
def gv_cau_rieng(t, dur):
    """Tin nhắn gõ dần một câu hỏi chỉ người nhà biết, ổ khóa nhỏ khóa lại."""
    q = 'Hồi bé con sợ con vật gì nhất?'
    n = int(len(q) * clamp(t / 1.1))
    img = chat_screen('Mẹ', [('r', q[:max(1, n)], 1.0, 'text')], sub='Câu hỏi riêng')
    d = ImageDraw.Draw(img, 'RGBA')
    k = seg(t, 1.2, 0.3)
    if k > 0:
        padlock(d, W / 2, 900, 130 * (0.8 + 0.2 * k), (*AMBER, int(255 * k)))
    return label(img)


@scene('gv_hoi_cau_rieng', 2.6)
def gv_hoi_cau_rieng(t, dur):
    """Thẻ cuối: ổ khóa có dấu hỏi, vòng sáng tỏa ra."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    rings(img, W / 2, 860, t, AMBER)
    d = ImageDraw.Draw(img, 'RGBA')
    padlock(d, W / 2, 900, 300 + 8 * math.sin(t * 4), (255, 255, 255))
    text(d, '?', W / 2, 950, 150, (15, 23, 42), 'ExtraBold')
    return label(img)

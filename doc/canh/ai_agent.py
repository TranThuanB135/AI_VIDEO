# -*- coding: utf-8 -*-
# ── Reel "AI Agent là gì" (ai-agent-reel/, 15/12/2026) ──
# Chỉ là GIAO DIỆN ĐIỆN THOẠI VẼ LẠI kiểu chung (khung chat, cuộc gọi, trang web, hộp xác nhận, bảng chấm):
# không nhân vật, không robot, không đồ vật vẽ tay (chủ dự án chê kiểu đó 15/12/2026). Không logo,
# không màu thương hiệu Google hay Zalo. Tên quán, giờ, giá trên hình là minh họa, không đọc thành lời.

AG_BG = (241, 245, 249)
AG_BLUE = (37, 99, 235)


def _chat(msgs, typing='', caret=False, dots=0.0, sub='Trợ lý AI'):
    """Khung chat với chatbot. msgs như chat_screen; typing = chữ đang gõ trong ô nhập; dots = ba chấm đang trả lời."""
    img = chat_screen('Chatbot', msgs, sub=sub)
    d = ImageDraw.Draw(img, 'RGBA')
    if typing or caret:
        d.rounded_rectangle((40, H - 200, W - 160, H - 110), 45, fill=(241, 245, 249))
        s = typing + ('|' if caret and cursor_blink(dots) else '')
        text(d, s or ' ', 90, H - 155, 36, INK, 'Regular', 'lm')
    d.ellipse((W - 140, H - 200, W - 50, H - 110), fill=CBLUE)
    d.polygon([(W - 112, H - 175), (W - 72, H - 155), (W - 112, H - 135)], fill=(255, 255, 255))
    return img, d


def _typing_dots(d, x, y, t):
    d.rounded_rectangle((x, y, x + 180, y + 100), 30, fill=(255, 255, 255))
    for i in range(3):
        a = 0.35 + 0.65 * abs(math.sin(t * 5 + i * 0.8))
        d.ellipse((x + 40 + i * 45 - 12, y + 38, x + 40 + i * 45 + 12, y + 62), fill=(100, 116, 139, int(255 * a)))


ASK = 'Đặt giúp mình một bàn tối nay nhé'


@scene('ag_go_dat_ban', 1.6)
def ag_go_dat_ban(t, dur):
    """Ô chat: chữ "Đặt giúp mình một bàn tối nay nhé" hiện từng chữ, rồi gửi đi."""
    n = int(len(ASK) * clamp(t / 1.0))
    sent = seg(t, 1.15, 0.3)
    img, d = _chat([('r', ASK, sent, 'text')], typing='' if sent > 0 else ASK[:n], caret=sent <= 0, dots=t)
    if 1.0 < t < 1.4:
        tap(img, W - 95, H - 155, clamp((t - 1.0) / 0.4))
    return label(img)


@scene('ag_tra_so', 2.0)
def ag_tra_so(t, dur):
    """Chatbot ba chấm, rồi trả lời bằng một số điện thoại (che số)."""
    k = seg(t, 0.6, 0.35)
    img, d = _chat([('r', ASK, 1.0, 'text'),
                    ('l', 'Bạn có thể gọi nhà hàng theo số 0••• ••• ••• để đặt bàn nhé.', k, 'text')])
    if k <= 0:
        _typing_dots(d, 60, 590, t)
    return label(img)


@scene('ag_agent_goi', 1.6)
def ag_agent_goi(t, dur):
    """Màn hình cuộc gọi: trợ lý AI đang gọi một tiệm sửa xe thay người dùng."""
    img = call_screen('Tiệm sửa xe', 'Trợ lý AI đang gọi thay bạn…', t=t)
    d = ImageDraw.Draw(img, 'RGBA')
    pill(d, W / 2, 1110, 'Hỏi giá thay dầu', 40, fill=(255, 255, 255, 60))
    return label(img)


def _score_row(d, y, s, k, ok=True):
    if k <= 0:
        return
    d.rounded_rectangle((80, y, W - 80, y + 130), 30, fill=(255, 255, 255, int(255 * k)))
    d.text((130, y + 65), s, font=font(40, 'SemiBold'), fill=(17, 24, 39, int(255 * k)) if ok else (148, 163, 184, int(255 * k)), anchor='lm')
    if ok:
        check(d, W - 150, y + 65, 38, k=k)
    else:
        d.line((130, y + 67, 130 + font(40, 'SemiBold').getlength(s), y + 67), fill=(148, 163, 184, int(255 * k)), width=5)


@scene('ag_bang_cham', 2.4)
def ag_bang_cham(t, dur):
    """Bảng chấm bài thi agent: ba tiêu chí được tích lần lượt; "câu trả lời nghe tự nhiên" bị gạch."""
    img, d = canvas(AG_BG)
    text(d, 'Chấm điểm agent', 80, 470, 58, INK, 'ExtraBold', 'lm')
    text(d, 'Bảng AI tác nhân · cuộc thi', 80, 540, 34, MUTED, 'Regular', 'lm')
    _score_row(d, 620, 'Gọi đúng công cụ', seg(t, 0.1, 0.3))
    _score_row(d, 780, 'Truyền đúng tham số', seg(t, 0.6, 0.3))
    _score_row(d, 940, 'Hoàn thành mục tiêu', seg(t, 1.1, 0.3))
    _score_row(d, 1100, 'Chỉ trả lời nghe tự nhiên', seg(t, 1.7, 0.3), ok=False)
    return label(img)


def _shop(sel=-1, k=0.0, cur=None, wrong=0.0):
    """Trang bán áo vẽ lại: hai ô cỡ M và L; con trỏ của agent; ô bị chọn nhầm viền đỏ."""
    img, d = canvas((255, 255, 255))
    d.rounded_rectangle((40, 120, W - 40, 200), 40, fill=(241, 245, 249))
    text(d, 'cuahang-…/ao-thun', 90, 160, 32, MUTED, 'Regular', 'lm')
    text(d, 'Áo thun trơn', 80, 560, 60, INK, 'ExtraBold', 'lm')
    text(d, 'Chọn cỡ rồi thêm vào giỏ', 80, 640, 36, MUTED, 'Regular', 'lm')
    d.rounded_rectangle((80, 740, 560, 830), 45, fill=(219, 234, 254))
    text(d, 'Bạn dặn: cỡ M', 320, 785, 38, AG_BLUE, 'ExtraBold')
    for i, s in enumerate(('M', 'L')):
        x = 80 + i * 260
        on = (i == sel) and k > 0
        d.rounded_rectangle((x, 980, x + 220, 1120), 26, fill=(17, 24, 39) if on else (255, 255, 255),
                            outline=(203, 213, 225), width=4)
        text(d, s, x + 110, 1050, 56, (255, 255, 255) if on else INK, 'ExtraBold')
        if i == sel and wrong > 0:
            d.rounded_rectangle((x - 10, 970, x + 230, 1130), 32, outline=(220, 38, 38, int(255 * wrong)), width=10)
    if cur:
        x, y = cur
        d.polygon([(x, y), (x, y + 70), (x + 20, y + 52), (x + 36, y + 86), (x + 50, y + 80), (x + 34, y + 46), (x + 60, y + 46)],
                  fill=(17, 24, 39), outline=(255, 255, 255))
    return img, d


@scene('ag_bam_nham', 1.8)
def ag_bam_nham(t, dur):
    """Trang mua áo: con trỏ của trợ lý AI lướt qua cỡ M, bấm nhầm cỡ L, ô L viền đỏ."""
    u = easeio(clamp(t / 0.8))
    cx, cy = mix(700, 470, u), mix(600, 1040, u)
    sel_k = 1.0 if t > 0.9 else 0.0
    img, d = _shop(sel=1, k=sel_k, cur=(cx, cy), wrong=seg(t, 1.1, 0.3))
    if 0.85 < t < 1.25:
        tap(img, 450, 1050, clamp((t - 0.85) / 0.4))
    k = seg(t, 1.2, 0.3)
    if k > 0:
        pill(d, W / 2, 1230, 'Đã thêm cỡ L vào giỏ', 40, fill=(220, 38, 38, int(235 * k)))
    return label(img)


@scene('ag_chatbot_dung', 1.8)
def ag_chatbot_dung(t, dur):
    """Chatbot trả lời một đoạn chữ hướng dẫn rồi dừng: không làm gì thêm."""
    k = seg(t, 0.15, 0.35)
    img, d = _chat([('r', 'Mua giúp mình hai vé xem phim tối nay', 1.0, 'text'),
                    ('l', 'Bạn vào trang của rạp, chọn suất chiếu, chọn ghế rồi thanh toán nhé.', k, 'text')])
    s = seg(t, 0.9, 0.3)
    if s > 0:
        pill(d, W / 2, 1150, 'Trả lời xong, dừng', 40, fill=(100, 116, 139, int(230 * s)))
    return label(img)


STEPS = ('Nhìn', 'Bấm', 'Xem kết quả')


def _agent_bar(d, active, done=()):
    """Thanh trạng thái của trợ lý AI: ba bước, bước đang làm tô xanh."""
    d.rounded_rectangle((40, 390, W - 40, 520), 30, fill=(15, 23, 42))
    text(d, 'Trợ lý AI đang làm', 80, 425, 30, (148, 163, 184), 'SemiBold', 'lm')
    x = 80
    for i, s in enumerate(STEPS):
        f = font(34, 'ExtraBold')
        w = f.getlength(s) + 50
        on, ok = i == active, i in done
        d.rounded_rectangle((x, 450, x + w, 505), 28, fill=AG_BLUE if on else ((22, 163, 74) if ok else (51, 65, 85)))
        d.text((x + w / 2, 478), s, font=f, fill=(255, 255, 255), anchor='mm')
        x += w + 24


def _cinema(page=0, hl=None, k=1.0):
    """Trang đặt vé vẽ lại. page 0: các suất chiếu; page 1: chọn ghế."""
    img, d = canvas((255, 255, 255))
    d.rounded_rectangle((40, 120, W - 40, 200), 40, fill=(241, 245, 249))
    text(d, 'rapphim-…/dat-ve', 90, 160, 32, MUTED, 'Regular', 'lm')
    if page == 0:
        text(d, 'Suất chiếu tối nay', 80, 600, 52, INK, 'ExtraBold', 'lm')
        for i, s in enumerate(('18:00', '19:30', '21:15')):
            y = 680 + i * 160
            d.rounded_rectangle((80, y, W - 80, y + 130), 30, fill=(241, 245, 249))
            text(d, s, 130, y + 65, 46, INK, 'SemiBold', 'lm')
            text(d, 'Còn ghế', W - 130, y + 65, 34, (22, 163, 74), 'SemiBold', 'rm')
    else:
        text(d, 'Chọn ghế · 19:30', 80, 600, 52, INK, 'ExtraBold', 'lm')
        d.rounded_rectangle((200, 660, W - 200, 690), 15, fill=(203, 213, 225))
        for r in range(4):
            for c in range(8):
                x, y = 150 + c * 100, 740 + r * 100
                taken = (r * 8 + c) % 5 == 1
                pick = r == 2 and c in (3, 4) and k > 0
                col = (148, 163, 184) if taken else (AG_BLUE if pick else (226, 232, 240))
                d.rounded_rectangle((x, y, x + 74, y + 74), 14, fill=col)
    if hl:
        x0, y0, x1, y1 = hl
        d.rounded_rectangle((x0, y0, x1, y1), 30, outline=(*AG_BLUE, 255), width=8)
    return img, d


@scene('ag_vong_nhin', 1.6)
def ag_vong_nhin(t, dur):
    """Trợ lý AI "nhìn" trang đặt vé: khung xanh dò qua từng suất chiếu."""
    i = min(2, int(t / 0.5))
    y = 680 + mix(0, 160, easeio(clamp(t / 1.2))) if t < 1.2 else 840
    img, d = _cinema(0, hl=(70, y - 10, W - 70, y + 140))
    _agent_bar(d, 0)
    return label(img)


@scene('ag_vong_lap', 2.6)
def ag_vong_lap(t, dur):
    """Bấm suất 19:30, xem trang chọn ghế đã mở (dấu tích), rồi bấm tiếp hai ghế: vòng lặp."""
    if t < 0.9:
        img, d = _cinema(0, hl=(70, 830, W - 70, 980))
        _agent_bar(d, 1, done=(0,))
        if 0.3 < t < 0.8:
            tap(img, W / 2, 905, clamp((t - 0.3) / 0.5))
    elif t < 1.7:
        img, d = _cinema(1, k=0.0)
        _agent_bar(d, 2, done=(0, 1))
        check(d, W / 2, 1250, 60, k=seg(t, 1.1, 0.3))
    else:
        img, d = _cinema(1, k=1.0, hl=(440, 930, 640, 1024))
        _agent_bar(d, 1, done=(0, 2))
        if t < 2.3:
            tap(img, 540, 977, clamp((t - 1.8) / 0.5))
    return label(img)


@scene('ag_hoi_dong_y', 2.4)
def ag_hoi_dong_y(t, dur):
    """Hộp xác nhận trượt lên: trợ lý AI chờ người dùng đồng ý trước khi thanh toán."""
    img, d = _cinema(1, k=1.0)
    k = seg(t, 0.1, 0.45)
    d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(150 * k)))
    y = 640 + 300 * (1 - ease(k))
    d.rounded_rectangle((50, y, W - 50, y + 600), 44, fill=(255, 255, 255, int(255 * k)))
    d.text((W / 2, y + 90), 'Trợ lý AI muốn thanh toán', font=font(46, 'ExtraBold'), fill=(17, 24, 39, int(255 * k)), anchor='mm')
    d.text((W / 2, y + 170), '2 vé · suất 19:30', font=font(38, 'Regular'), fill=(71, 85, 105, int(255 * k)), anchor='mm')
    d.text((W / 2, y + 240), 'Cần bạn đồng ý', font=font(36, 'SemiBold'), fill=(*AG_BLUE, int(255 * k)), anchor='mm')
    pulse = 1 + 0.04 * math.sin(t * 6) if t > 0.8 else 1
    bw = 380 * pulse
    d.rounded_rectangle((W / 2 - bw / 2, y + 320, W / 2 + bw / 2, y + 430), 55, fill=(*AG_BLUE, int(255 * k)))
    d.text((W / 2, y + 375), 'Đồng ý', font=font(44, 'ExtraBold'), fill=(255, 255, 255, int(255 * k)), anchor='mm')
    d.text((W / 2, y + 510), 'Không', font=font(40, 'SemiBold'), fill=(100, 116, 139, int(255 * k)), anchor='mm')
    return label(img)


@scene('ag_duyet_cuoi', 1.8)
def ag_duyet_cuoi(t, dur):
    """Lại khung chat đầu video, nhưng lần này AI báo đã đặt xong và chờ bạn duyệt."""
    k = seg(t, 0.2, 0.35)
    img, d = _chat([('r', ASK, 1.0, 'text'),
                    ('l', 'Mình đã gọi và giữ bàn lúc 19:00. Bạn duyệt nhé?', k, 'text')])
    b = seg(t, 0.8, 0.3)
    if b > 0:
        d.rounded_rectangle((60, 860, 360, 960), 50, fill=(*CBLUE, int(255 * b)))
        d.text((210, 910), 'Duyệt', font=font(42, 'ExtraBold'), fill=(255, 255, 255, int(255 * b)), anchor='mm')
        d.rounded_rectangle((390, 860, 690, 960), 50, fill=(255, 255, 255, int(255 * b)))
        d.text((540, 910), 'Không', font=font(42, 'SemiBold'), fill=(71, 85, 105, int(255 * b)), anchor='mm')
    return label(img)

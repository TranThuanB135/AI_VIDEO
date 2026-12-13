# -*- coding: utf-8 -*-
# ── Reel "mã xác thực Zalo qua tin nhờ bình chọn" (ma-xac-thuc-zalo-reel/, 13/12/2026) ──
# Ứng dụng chat, trang bình chọn, trang cài đặt đều VẼ LẠI kiểu chung: không logo, không màu thương hiệu.
# Mã xác thực luôn che bằng chấm (bài báo không nói mã mấy số). Tên người trên hình là minh họa.


def _code_dots(d, cx, cy, n_fill, n=6, size=46, col=INK, box=True):
    """Ô mã: các chấm che, không hiện số thật."""
    gap = size * 2.1
    x0 = cx - gap * (n - 1) / 2
    for i in range(n):
        x = x0 + i * gap
        if box:
            d.rounded_rectangle((x - size * 0.9, cy - size * 1.1, x + size * 0.9, cy + size * 1.1), 18,
                                fill=(255, 255, 255), outline=(203, 213, 225), width=4)
        if i < n_fill:
            d.ellipse((x - size * 0.32, cy - size * 0.32, x + size * 0.32, cy + size * 0.32), fill=col)


@scene('zl_tin_binh_chon', 1.6)
def zl_tin_binh_chon(t, dur):
    """Tin nhắn bạn bè gửi kèm đường dẫn bình chọn ảnh đẹp."""
    img = chat_screen('Lan', [('l', 'Bình chọn giúp mình với, cảm ơn nha!', seg(t, 0.05, 0.3), 'text'),
                              ('l', 'Bấm vào đây nè', seg(t, 0.45, 0.3), 'link')], sub='Vừa truy cập')
    if t > 1.0:
        tap(img, 420, 840, clamp((t - 1.0) / 0.5))
    return label(img)


def _vote_page(k_box=0.0, tap_k=0.0):
    img, d = canvas((255, 247, 237))
    status(d, False)
    text(d, 'Bình chọn ảnh đẹp', W / 2, 250, 58, (154, 52, 18), 'ExtraBold')
    for i in range(4):
        x = 70 + (i % 2) * 480
        y = 360 + (i // 2) * 470
        d.rounded_rectangle((x, y, x + 460, y + 440), 30, fill=(255, 255, 255))
        d.rounded_rectangle((x + 20, y + 20, x + 440, y + 320), 22, fill=[(254, 215, 170), (191, 219, 254),
                                                                           (187, 247, 208), (233, 213, 255)][i])
        d.ellipse((x + 160, y + 80, x + 300, y + 220), fill=(255, 255, 255, 150))
        d.rounded_rectangle((x + 60, y + 350, x + 400, y + 415), 32, fill=(234, 88, 12) if i == 1 else (254, 215, 170))
        text(d, 'Bình chọn', x + 230, y + 382, 34, (255, 255, 255) if i == 1 else (154, 52, 18), 'ExtraBold')
    if tap_k > 0:
        tap(img, 70 + 480 + 230, 360 + 382, tap_k)
    if k_box > 0:
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(140 * k_box)))
        y = 1150 - 80 * (1 - ease(k_box))
        d.rounded_rectangle((60, y, W - 60, y + 520), 40, fill=(255, 255, 255, int(255 * k_box)))
        text(d, 'Nhập mã xác thực', W / 2, y + 90, 50, INK, 'ExtraBold')
        text(d, 'để hoàn tất bình chọn', W / 2, y + 160, 36, MUTED, 'Regular')
        _code_dots(d, W / 2, y + 300, 0, size=40)
        d.rounded_rectangle((120, y + 400, W - 120, y + 490), 45, fill=(234, 88, 12))
        text(d, 'Xác nhận', W / 2, y + 445, 40, (255, 255, 255), 'ExtraBold')
    return img, d


@scene('zl_trang_binh_chon', 1.8)
def zl_trang_binh_chon(t, dur):
    """Trang bình chọn: chạm Bình chọn, một ô "Nhập mã xác thực" bật lên."""
    img, d = _vote_page(seg(t, 0.75, 0.35), clamp((t - 0.15) / 0.5))
    return label(img)


@scene('zl_ma_den', 1.8)
def zl_ma_den(t, dur):
    """Màn hình khóa: thông báo mã xác thực đăng nhập trượt xuống, số bị che."""
    img = grad((30, 41, 59), (71, 85, 105))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    text(d, '20:14', W / 2, 330, 150, (255, 255, 255), 'SemiBold')
    k = seg(t, 0.15, 0.4)
    y = 560 - (1 - ease(k)) * 160
    d.rounded_rectangle((50, y, W - 50, y + 300), 44, fill=(255, 255, 255, int(235 * k)))
    d.rounded_rectangle((90, y + 40, 170, y + 120), 20, fill=(*CBLUE, int(255 * k)))
    text(d, 'Ứng dụng chat', 200, y + 80, 34, (71, 85, 105), 'SemiBold', 'lm')
    d.text((90, y + 170), 'Mã xác thực đăng nhập:', font=font(40, 'ExtraBold'), fill=(17, 24, 39, int(255 * k)), anchor='lm')
    d.text((90, y + 235), 'Không chia sẻ mã này cho ai', font=font(34, 'Regular'), fill=(71, 85, 105, int(255 * k)), anchor='lm')
    if k > 0.5:
        _code_dots(d, 760, y + 170, 4, n=4, size=22, box=False)
    pk = seg(t, 1.1, 0.35)
    if pk > 0:
        pill(d, W / 2, 1050, 'Đúng lúc trang bình chọn đòi mã', 38, fill=(234, 88, 12, int(235 * pk)))
    return label(img)


@scene('zl_nhap_ma', 1.8)
def zl_nhap_ma(t, dur):
    """Gõ từng chấm vào ô mã trên trang bình chọn rồi chạm Xác nhận."""
    img, d = _vote_page(1.0)
    y = 1150
    _code_dots(d, W / 2, y + 300, int(6 * clamp(t / 1.0)), size=40)
    tap(img, W / 2, y + 445, clamp((t - 1.1) / 0.5))
    return label(img)


@scene('zl_khong_phai', 1.9)
def zl_khong_phai(t, dur):
    """Thẻ "Mã bình chọn" bị gạch chéo, lật thành "Mã đăng nhập" màu đỏ."""
    img, d = canvas((15, 23, 42), True)
    flip = seg(t, 0.8, 0.4)
    sx = abs(math.cos(flip * math.pi))
    face_back = flip > 0.5
    w = 380 * sx
    col = (239, 68, 68) if face_back else (251, 146, 60)
    d.rounded_rectangle((W / 2 - w, 600, W / 2 + w, 1060), 44, fill=col)
    if sx > 0.25:
        title = 'Mã đăng nhập' if face_back else 'Mã bình chọn'
        text(d, title, W / 2, 760, int(64 * sx) + 1, (255, 255, 255), 'ExtraBold')
        _code_dots(d, W / 2, 900, 6, size=int(30 * sx) + 1, col=(255, 255, 255), box=False)
    if not face_back:
        cross(d, W / 2, 830, 300, REDC, seg(t, 0.2, 0.4))
    else:
        padlock(d, W / 2, 1250, 140, (255, 255, 255), open_=seg(t, 1.35, 0.35))
    return label(img)


@scene('zl_bao_canh_bao', 1.8)
def zl_bao_canh_bao(t, dur):
    """Trang tin vẽ lại (không tên báo): tiêu đề cảnh báo, hai dấu hiệu hiện dần."""
    img, d = canvas((255, 255, 255))
    status(d, False)
    d.rectangle((0, 120, W, 230), fill=(241, 245, 249))
    text(d, 'TIN CÔNG NGHỆ', 60, 175, 36, (185, 28, 28), 'ExtraBold', 'lm')
    k = seg(t, 0.05, 0.35)
    for j, line in enumerate(wrap('Người dùng ứng dụng chat cần chú ý 2 dấu hiệu khi nhận mã đăng nhập',
                                  font(58, 'ExtraBold'), W - 140)):
        d.text((70, 460 + j * 76), line, font=font(58, 'ExtraBold'), fill=(17, 24, 39, int(255 * k)), anchor='lm')
    items = ['Cảnh báo ghim trong khung chat', 'Hộp "Cảnh báo bảo mật" khi nhập mã']
    for i, s in enumerate(items):
        kk = seg(t, 0.6 + i * 0.4, 0.3)
        if kk <= 0:
            continue
        y = 760 + i * 190
        d.rounded_rectangle((60, y, W - 60, y + 160), 30, fill=(254, 243, 199, int(255 * kk)))
        d.ellipse((95, y + 45, 165, y + 115), fill=(*AMBER, int(255 * kk)))
        text(d, '!', 130, y + 80, 48, (255, 255, 255), 'ExtraBold')
        d.text((195, y + 80), s, font=font(38, 'SemiBold'), fill=(17, 24, 39, int(255 * kk)), anchor='lm')
    d.rounded_rectangle((60, 1180, W - 60, 1500), 30, fill=(226, 232, 240))
    return label(img)


@scene('zl_may_khac', 2.0)
def zl_may_khac(t, dur):
    """Mã bay từ điện thoại của bạn sang một máy tính lạ; máy lạ báo đã đăng nhập tài khoản của bạn."""
    img, d = canvas((241, 245, 249))
    d.rounded_rectangle((90, 520, 390, 1120), 46, fill=SLATE)
    d.rounded_rectangle((110, 540, 370, 1100), 32, fill=(191, 219, 254))
    text(d, 'Máy của bạn', 240, 1180, 38, SLATE, 'ExtraBold')
    d.rounded_rectangle((560, 640, 1010, 940), 24, fill=SLATE)
    d.rounded_rectangle((580, 660, 990, 920), 16, fill=(254, 202, 202))
    d.polygon([(520, 960), (1050, 960), (1010, 1000), (560, 1000)], fill=(100, 116, 139))
    text(d, 'Máy lạ', 785, 1080, 38, SLATE, 'ExtraBold')
    u = easeio(clamp((t - 0.15) / 0.9))
    x, y = mix(240, 785, u), 760 - math.sin(u * math.pi) * 200
    d.rounded_rectangle((x - 110, y - 50, x + 110, y + 50), 25, fill=(234, 88, 12))
    _code_dots(d, x, y, 4, n=4, size=16, col=(255, 255, 255), box=False)
    k = seg(t, 1.15, 0.3)
    if k > 0:
        d.ellipse((740, 745, 830, 835), fill=(*CBLUE, int(255 * k)))
        text(d, 'B', 785, 790, 46, (255, 255, 255), 'ExtraBold')
        pill(d, W / 2, 1300, 'Đã đăng nhập tài khoản của bạn', 34, fill=(220, 38, 38, int(235 * k)))
    return label(img)


@scene('zl_chia_khoa', 1.8)
def zl_chia_khoa(t, dur):
    """Chìa khóa mang dãy chấm mã xoay vào ổ, ổ khóa tài khoản bật mở."""
    img, d = canvas((15, 23, 42), True)
    u = easeio(clamp(t / 0.9))
    kx = mix(150, 470, u)
    d.ellipse((kx - 110, 820, kx + 10, 940), outline=(251, 191, 36), width=26)
    d.rectangle((kx + 5, 868, kx + 260, 892), fill=(251, 191, 36))
    for j in range(3):
        d.rectangle((kx + 150 + j * 40, 892, kx + 170 + j * 40, 930), fill=(251, 191, 36))
    padlock(d, 790, 880, 260, (226, 232, 240), open_=seg(t, 1.0, 0.4))
    text(d, 'Tài khoản của bạn', 790, 1130, 40, (203, 213, 225), 'SemiBold')
    _code_dots(d, 300, 700, 6, size=20, col=(251, 191, 36), box=False)
    return label(img)


def _dev_page(hk=0.0, out_k=0.0):
    img, d = canvas(IOS_BG)
    text(d, '‹ Tài khoản và bảo mật', 50, 190, 40, (0, 122, 255), 'Regular', 'lm')
    text(d, 'Thiết bị đăng nhập', 60, 410, 60, (0, 0, 0), 'ExtraBold', 'lm')
    rows = [('Điện thoại này', 'Đang dùng', False), ('Máy lạ', 'Vừa đăng nhập', True)]
    y0 = 480
    for i, (a, b, bad) in enumerate(rows):
        y = y0 + i * 170
        gone = bad and out_k > 0
        al = int(255 * (1 - out_k)) if gone else 255
        d.rounded_rectangle((40, y, W - 40, y + 150), 30, fill=(255, 255, 255, al))
        d.text((90, y + 52), a, font=font(42, 'SemiBold'), fill=(220, 38, 38, al) if bad else (0, 0, 0, al), anchor='lm')
        d.text((90, y + 104), b, font=font(32, 'Regular'), fill=(100, 116, 139, al), anchor='lm')
        if bad:
            d.rounded_rectangle((W - 330, y + 40, W - 80, y + 110), 35,
                                fill=(*mixc((254, 226, 226), (239, 68, 68), hk), al))
            d.text((W - 205, y + 75), 'Đăng xuất', font=font(34, 'ExtraBold'),
                   fill=(*mixc((220, 38, 38), (255, 255, 255), hk), al), anchor='mm')
    return img


@scene('zl_thiet_bi', 3.6)
def zl_thiet_bi(t, dur):
    """Cài đặt → Tài khoản và bảo mật → Thiết bị đăng nhập → chạm Đăng xuất ở máy lạ."""
    pages = [(lambda hk: ios_page('Cài đặt', ['Tài khoản và bảo mật', 'Quyền riêng tư', 'Thông báo', 'Tin nhắn'],
                                  hl=0, hk=hk), (W / 2, 480 + 56)),
             (lambda hk: ios_page('Tài khoản và bảo mật', ['Mật khẩu', 'Thiết bị đăng nhập', 'Khóa ứng dụng'],
                                  hl=1, hk=hk, back='Cài đặt'), (W / 2, 480 + 112 + 56)),
             (lambda hk: _dev_page(hk), (W - 205, 480 + 170 + 75))]
    if t > dur * 0.92:
        img = _dev_page(1.0, seg(t, dur * 0.92, 0.25))
    else:
        img = nav(t, dur * 0.92, pages)
    return label(img)


@scene('zl_doi_mat_khau', 1.8)
def zl_doi_mat_khau(t, dur):
    """Ô mật khẩu mới gõ dần, chạm Cập nhật, hiện dấu tích."""
    img, d = canvas(IOS_BG)
    text(d, '‹ Tài khoản và bảo mật', 50, 190, 40, (0, 122, 255), 'Regular', 'lm')
    text(d, 'Đổi mật khẩu', 60, 410, 60, (0, 0, 0), 'ExtraBold', 'lm')
    for i, lab in enumerate(['Mật khẩu hiện tại', 'Mật khẩu mới']):
        y = 500 + i * 190
        d.rounded_rectangle((40, y, W - 40, y + 150), 30, fill=(255, 255, 255))
        text(d, lab, 90, y + 45, 32, MUTED, 'Regular', 'lm')
        n = 10 if i == 0 else int(10 * clamp(t / 0.9))
        for j in range(n):
            d.ellipse((95 + j * 44, y + 90, 121 + j * 44, y + 116), fill=INK)
    d.rounded_rectangle((60, 940, W - 60, 1060), 60, fill=(0, 122, 255))
    text(d, 'Cập nhật', W / 2, 1000, 44, (255, 255, 255), 'ExtraBold')
    tap(img, W / 2, 1000, clamp((t - 0.95) / 0.4))
    check(d, W / 2, 1250, 110, OKG, seg(t, 1.3, 0.35))
    return label(img)


@scene('zl_tin_tu_ban', 2.0)
def zl_tin_tu_ban(t, dur):
    """Tin nhờ bình chọn bay ra từ một ô tài khoản (của bạn) tới nhiều người trong danh bạ."""
    img, d = canvas((241, 245, 249))
    d.ellipse((W / 2 - 110, 380, W / 2 + 110, 600), fill=CBLUE)
    text(d, 'B', W / 2, 490, 100, (255, 255, 255), 'ExtraBold')
    text(d, 'Tài khoản của bạn', W / 2, 660, 40, SLATE, 'ExtraBold')
    names = ['Mẹ', 'Anh Tú', 'Chị Hà', 'Nhóm lớp', 'Sếp', 'Minh']
    for i, nm in enumerate(names):
        x = 170 + (i % 3) * 370
        y = 1050 + (i // 3) * 330
        d.ellipse((x - 70, y - 70, x + 70, y + 70), fill=(203, 213, 225))
        text(d, nm[:1], x, y, 56, SLATE, 'ExtraBold')
        text(d, nm, x, y + 110, 32, SLATE, 'SemiBold')
        u = easeio(clamp((t - 0.15 - i * 0.12) / 0.7))
        if 0 < u < 1:
            bx, by = mix(W / 2, x, u), mix(620, y - 120, u)
            d.rounded_rectangle((bx - 130, by - 40, bx + 130, by + 40), 20, fill=(255, 255, 255), outline=CBLUE, width=4)
            text(d, 'Bình chọn giúp…', bx, by, 28, INK, 'SemiBold')
        elif u >= 1:
            d.ellipse((x + 40, y - 80, x + 90, y - 30), fill=REDC)
            text(d, '1', x + 65, y - 55, 30, (255, 255, 255), 'ExtraBold')
    return label(img)


@scene('zl_hoi_binh_chon', 2.6)
def zl_hoi_binh_chon(t, dur):
    """Thẻ cuối: phiếu bình chọn có dấu hỏi, vòng sáng tỏa ra."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    rings(img, W / 2, 880, t, (251, 146, 60))
    d = ImageDraw.Draw(img, 'RGBA')
    s = 1 + 0.03 * math.sin(t * 4)
    d.rounded_rectangle((W / 2 - 230 * s, 680 - 140 * s, W / 2 + 230 * s, 1080 + 0 * s), 36, fill=(255, 255, 255))
    d.rectangle((W / 2 - 150, 600, W / 2 + 150, 625), fill=(251, 146, 60))
    text(d, '?', W / 2, 860, 220, (15, 23, 42), 'ExtraBold')
    return label(img)

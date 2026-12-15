# -*- coding: utf-8 -*-
# ── Reel "Messenger kẹt ảnh, Microsoft sập 14/12" (meta-microsoft-sap-reel/, 15/12/2026) ──
# Chủ dự án chốt 15/12: không cảnh vẽ nhân vật, robot hay đồ vật vẽ tay. Cảnh ở đây CHỈ là màn hình điện thoại
# vẽ lại kiểu chung (khung chat, hộp báo lỗi, bảng trạng thái, danh sách chuyến bay, biểu đồ), không logo,
# không màu thương hiệu. Chữ trên màn hình theo research.md của reel; nội dung chính nằm trong dải y 400–1150.

MS_CHAT = [('l', 'Trưa nay ăn ở đâu đó?', 1.0, 'text'),
           ('r', 'Quán này nè, xem ảnh đi', 1.0, 'text')]
MS_BUBBLE = (W - 60 - 460, 760, W - 60, 1140)      # khung ảnh đang gửi, bên phải


def _ms_photo(w, h):
    """Ô ảnh mờ (ảnh đang tải lên chưa rõ nét): chỉ là dải màu ấm làm mờ, không vẽ đồ vật."""
    im = grad((253, 186, 116), (190, 92, 60)).resize((w, h), Image.BILINEAR)
    dd = ImageDraw.Draw(im, 'RGBA')
    dd.ellipse((w * 0.15, h * 0.35, w * 0.85, h * 0.95), fill=(255, 237, 213, 120))
    return im.filter(ImageFilter.GaussianBlur(28))


def _ms_spinner(d, cx, cy, t, r=54, col=(255, 255, 255)):
    a0 = (t * 360 * 1.1) % 360
    d.ellipse((cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16), fill=(0, 0, 0, 90))
    d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 270, fill=col, width=12)


def _ms_chat(t, photo_k=1.0, spin=True, fail_k=0.0, extra=None, sent_tick=1.0):
    """Màn hình chat vẽ lại: hai tin chữ đã gửi, rồi một tấm ảnh kẹt ở 'Đang gửi…'."""
    msgs = list(MS_CHAT) + (extra or [])
    img = chat_screen('Mai', msgs[:2])
    d = ImageDraw.Draw(img, 'RGBA')
    if sent_tick > 0:
        text(d, 'Đã gửi ✓', W - 70, 728, 28, (100, 116, 139, int(255 * sent_tick)), 'SemiBold', 'rm')
    if photo_k > 0:
        x0, y0, x1, y1 = MS_BUBBLE
        dy = (1 - ease(photo_k)) * 60
        ph = _ms_photo(int(x1 - x0), int(y1 - y0)).convert('RGBA')
        m = Image.new('L', ph.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width - 1, ph.height - 1), 34, fill=int(255 * clamp(photo_k * 1.5)))
        img.paste(ph, (int(x0), int(y0 + dy)), m)
        d = ImageDraw.Draw(img, 'RGBA')
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + dy
        if spin and fail_k < 1:
            _ms_spinner(d, cx, cy, t)
        if fail_k > 0:
            d.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), fill=(*REDC, int(255 * fail_k)))
            text(d, '!', cx, cy - 4, 80, (255, 255, 255, int(255 * fail_k)), 'ExtraBold')
        lab, col = ('Chưa gửi được. Chạm để thử lại', REDC) if fail_k > 0.5 else ('Đang gửi…', MUTED)
        text(d, lab, x1 - 10, y1 + dy + 40, 30, col, 'SemiBold', 'rm')
    for j, (side, s, k, kind) in enumerate(extra or []):
        if k <= 0:
            continue
        f = font(38, 'Regular')
        lines = wrap(s, f, 380)
        h = 60 + 52 * len(lines)
        w = max(f.getlength(x) for x in lines) + 70
        y = MS_BUBBLE[1] + 60 + (1 - ease(k)) * 40    # bên trái, ngang tấm ảnh, không đè ảnh
        d.rounded_rectangle((60, y, 60 + w, y + h), 30, fill=(255, 255, 255, int(255 * k)))
        for i, line in enumerate(lines):
            d.text((95, y + 55 + i * 52), line, font=f, fill=(17, 24, 39, int(255 * k)), anchor='lm')
    return img


@scene('ms_gui_anh', 1.2)
def ms_gui_anh(t, dur):
    """Khung chat vẽ lại: ảnh đã chọn nằm ở ô nhập, ngón tay chạm nút gửi."""
    img = _ms_chat(t, photo_k=0.0, sent_tick=0.0)
    d = ImageDraw.Draw(img, 'RGBA')
    ph = _ms_photo(150, 150).convert('RGBA')
    m = Image.new('L', ph.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 149, 149), 20, fill=255)
    img.paste(ph, (70, H - 400), m)
    text(d, '1 ảnh đã chọn', 250, H - 325, 34, MUTED, 'SemiBold', 'lm')
    bx, by = W - 95, H - 155
    d.ellipse((bx - 52, by - 52, bx + 52, by + 52), fill=CBLUE)
    d.polygon([(bx - 20, by - 26), (bx + 28, by), (bx - 20, by + 26), (bx - 10, by)], fill=(255, 255, 255))
    tap(img, bx, by, clamp((t - 0.35) / 0.5))
    return label(img)


@scene('ms_anh_quay', 1.6)
def ms_anh_quay(t, dur):
    """Ảnh hiện trong khung chat nhưng cứ quay vòng 'Đang gửi…'; hai tin chữ phía trên đã gửi."""
    return label(_ms_chat(t, photo_k=clamp(t / 0.35)))


@scene('ms_anh_quay_cuoi', 1.8)
def ms_anh_quay_cuoi(t, dur):
    """Lại khung chat, ảnh vẫn quay rồi báo 'Chưa gửi được' (gần giống hình đầu)."""
    base = _ms_chat(t, photo_k=1.0, fail_k=seg(t, 1.1, 0.4))
    z = mix(1.0, 1.08, easeio(t / dur))
    big = base.resize((int(W * z), int(H * z)), Image.BICUBIC)
    ox, oy = int((big.width - W) * 0.75), int((big.height - H) * 0.45)
    return label(big.crop((ox, oy, ox + W, oy + H)))


@scene('ms_hoi_ket', 2.6)
def ms_hoi_ket(t, dur):
    """Thẻ cuối: ảnh vẫn chưa gửi được, bạn bên kia hỏi lại."""
    k = seg(t, 0.5, 0.5)
    return label(_ms_chat(t, photo_k=1.0, fail_k=1.0, extra=[('l', 'Ủa, ảnh đâu? Mình cũng không gửi được nè', k, 'text')]))


@scene('ms_khong_tai_anh', 2.1)
def ms_khong_tai_anh(t, dur):
    """Màn hình đăng bài vẽ lại: hộp 'Không thể tải ảnh lên', chạm Thử lại, quay vòng, lại báo lỗi."""
    img, d = canvas((255, 255, 255))
    for a, b in (((70, 180), (110, 220)), ((70, 220), (110, 180))):
        d.line([a, b], fill=SLATE, width=6)
    text(d, 'Tạo bài viết', W / 2, 200, 46, SLATE, 'ExtraBold')
    d.line((0, 290, W, 290), fill=(226, 232, 240), width=3)
    text(d, 'Bữa trưa thứ Hai', 70, 420, 44, SLATE, 'Regular', 'lm')
    ph = _ms_photo(940, 640)
    img.paste(ph, (70, 480))
    d = ImageDraw.Draw(img, 'RGBA')
    retry = t > 0.75 and t < 1.35
    a = 1.0 if not retry else 0.0
    d.rectangle((0, 0, W, H), fill=(15, 23, 42, 120))
    if retry:
        _ms_spinner(d, W / 2, 790, t, r=70)
    else:
        k = 1.0 if t < 0.75 else seg(t, 1.35, 0.3)
        y = 600 + (1 - k) * 40
        d.rounded_rectangle((110, y, W - 110, y + 420), 40, fill=(255, 255, 255, int(255 * k)))
        cross(d, W / 2, y + 90, 46, REDC, k)
        text(d, 'Không thể tải ảnh lên', W / 2, y + 190, 48, (17, 24, 39, int(255 * k)), 'ExtraBold')
        text(d, 'Đã xảy ra lỗi. Vui lòng thử lại.', W / 2, y + 255, 34, (100, 116, 139, int(255 * k)), 'Regular')
        d.rounded_rectangle((W / 2 - 170, y + 310, W / 2 + 170, y + 390), 40, fill=(*CBLUE, int(255 * k)))
        text(d, 'Thử lại', W / 2, y + 350, 38, (255, 255, 255, int(255 * k)), 'ExtraBold')
        if t < 0.75:
            tap(img, W / 2, y + 350, clamp((t - 0.3) / 0.45))
    return label(img)


@scene('ms_loi_meta', 2.3)
def ms_loi_meta(t, dur):
    """Trang tin vẽ lại: lời người phát ngôn Meta (dịch sát), cụm 'không phải tấn công mạng' được tô."""
    img, d = canvas((248, 250, 252))
    text(d, 'Tin công nghệ · Thứ Hai', 70, 210, 34, MUTED, 'SemiBold', 'lm')
    d.line((0, 290, W, 290), fill=(226, 232, 240), width=3)
    d.rectangle((70, 430, 82, 1010), fill=CBLUE)
    lines = ['“Một sự cố kỹ thuật ở một', 'hệ thống nội bộ đã làm gián', 'đoạn một số dịch vụ.', 'Đây không phải', 'tấn công mạng.”']
    for i, s in enumerate(lines):
        k = seg(t, 0.12 * i, 0.35)
        y = 470 + i * 92 + (1 - k) * 20
        if i >= 3:
            hk = seg(t, 1.2, 0.5)
            f = font(56, 'ExtraBold')
            w = f.getlength(s)
            d.rectangle((120, y - 38, 120 + w * hk, y + 38), fill=(253, 224, 71, int(230 * k)))
        text(d, s, 120, y, 56, (17, 24, 39, int(255 * k)), 'ExtraBold', 'lm')
    text(d, 'Người phát ngôn Meta', 120, 960, 36, (100, 116, 139, int(255 * seg(t, 0.7, 0.4))), 'SemiBold', 'lm')
    return label(img)


@scene('ms_dong_thoi_gian', 1.7)
def ms_dong_thoi_gian(t, dur):
    """Trang trạng thái vẽ lại: thanh thời gian sự cố lưu trữ, đỏ dần từ 00:20 tới 11:30 thứ Hai (giờ VN)."""
    img, d = canvas((255, 255, 255))
    text(d, 'Trạng thái dịch vụ đám mây', 70, 210, 40, SLATE, 'ExtraBold', 'lm')
    d.line((0, 290, W, 290), fill=(226, 232, 240), width=3)
    d.rounded_rectangle((60, 420, W - 60, 1100), 36, fill=(254, 242, 242))
    d.ellipse((100, 475, 136, 511), fill=REDC)
    text(d, 'Sự cố lưu trữ · nhiều vùng', 160, 493, 40, (127, 29, 29), 'ExtraBold', 'lm')
    text(d, 'Thứ Hai, giờ Việt Nam', 100, 570, 32, MUTED, 'SemiBold', 'lm')
    X0, X1, Y = 110, W - 110, 760
    d.rounded_rectangle((X0, Y - 26, X1, Y + 26), 26, fill=(226, 232, 240))
    a, b = 20 / 720.0, 690 / 720.0                     # 00:20 và 11:30 trên trục 00:00–12:00
    k = easeio(clamp(t / (dur * 0.85)))
    xe = mix(X0 + (X1 - X0) * a, X0 + (X1 - X0) * b, k)
    d.rounded_rectangle((X0 + (X1 - X0) * a, Y - 26, xe, Y + 26), 26, fill=REDC)
    for hh in range(0, 13, 3):
        x = X0 + (X1 - X0) * hh / 12.0
        text(d, '%02d:00' % hh, x, Y + 70, 28, MUTED, 'SemiBold')
    text(d, '00:20 bắt đầu', X0, Y - 80, 32, (127, 29, 29), 'SemiBold', 'lm')
    hrs = mix(0, 11.2, k)
    text(d, 'Đã kéo dài %d giờ' % int(hrs), W / 2, 960, 52, (17, 24, 39), 'ExtraBold')
    if k > 0.98:
        text(d, '11:30 khắc phục', X1, Y - 80, 32, OKG, 'SemiBold', 'rm')
    return label(img)


@scene('ms_tac_tu_tat', 2.5)
def ms_tac_tu_tat(t, dur):
    """Bảng máy chủ vẽ lại: 'Trình quản lý máy chủ' chuyển từ Đang chạy sang Đã dừng từng dòng; khởi động lại thất bại."""
    img, d = canvas((255, 255, 255))
    text(d, 'Máy chủ lưu trữ', 70, 210, 44, SLATE, 'ExtraBold', 'lm')
    d.line((0, 290, W, 290), fill=(226, 232, 240), width=3)
    text(d, 'Trình quản lý máy chủ', W - 70, 420, 30, MUTED, 'SemiBold', 'rm')
    for i in range(6):
        y = 470 + i * 105
        d.rounded_rectangle((60, y, W - 60, y + 88), 22, fill=(248, 250, 252))
        text(d, 'Máy chủ %02d' % (i + 1), 100, y + 44, 38, SLATE, 'SemiBold', 'lm')
        k = seg(t, 0.15 + i * 0.18, 0.15)
        col = mixc(OKG, REDC, k)
        lab = 'Đã dừng' if k > 0.5 else 'Đang chạy'
        d.ellipse((W - 330, y + 30, W - 302, y + 58), fill=col)
        text(d, lab, W - 280, y + 44, 36, col, 'ExtraBold', 'lm')
    k2 = seg(t, 1.5, 0.3)
    if k2 > 0:
        spin = t < 2.0
        y = 1120
        d.rounded_rectangle((120, y - 50, W - 120, y + 50), 50, fill=(15, 23, 42, int(230 * k2)))
        if spin:
            _ms_spinner(d, 200, y, t, r=24)
            text(d, 'Đang khởi động lại…', 250, y, 36, (255, 255, 255, int(255 * k2)), 'SemiBold', 'lm')
        else:
            cross(d, 200, y, 30, REDC)
            text(d, 'Khởi động lại thất bại', 250, y, 36, (255, 255, 255), 'ExtraBold', 'lm')
    return label(img)


@scene('ms_chuyen_huy', 2.0)
def ms_chuyen_huy(t, dur):
    """Danh sách chuyến bay vẽ lại (không tên hãng): chữ 'Đúng giờ' xanh lần lượt đổi 'Đã hủy' đỏ."""
    img, d = canvas((248, 250, 252))
    text(d, 'Chuyến bay hôm nay', 70, 200, 46, SLATE, 'ExtraBold', 'lm')
    text(d, 'Thứ Hai', 70, 260, 32, MUTED, 'SemiBold', 'lm')
    rows = [('Delhi', 'Mumbai', '06:10'), ('Bengaluru', 'Delhi', '07:25'), ('Mumbai', 'Kolkata', '08:40'),
            ('Hyderabad', 'Delhi', '09:05'), ('Chennai', 'Pune', '10:30'), ('Delhi', 'Goa', '11:15')]
    for i, (a, b, hh) in enumerate(rows):
        y = 420 + i * 125
        d.rounded_rectangle((50, y, W - 50, y + 110), 26, fill=(255, 255, 255))
        text(d, hh, 90, y + 55, 38, SLATE, 'ExtraBold', 'lm')
        text(d, '%s → %s' % (a, b), 240, y + 55, 38, SLATE, 'SemiBold', 'lm')
        k = seg(t, 0.2 + i * 0.2, 0.15)
        if k > 0.5:
            pill(d, W - 190, y + 55, 'Đã hủy', 32, fill=(254, 226, 226), col=REDC)
        else:
            pill(d, W - 190, y + 55, 'Đúng giờ', 32, fill=(220, 252, 231), col=OKG)
    return label(img)


@scene('ms_du_phong', 1.8)
def ms_du_phong(t, dur):
    """Bảng hai vùng vẽ lại: vùng chính lỗi; chuyển sang vùng dự phòng thì vùng dự phòng cũng chuyển 'Lỗi lưu trữ'."""
    img, d = canvas((255, 255, 255))
    text(d, 'Vùng dữ liệu', 70, 210, 44, SLATE, 'ExtraBold', 'lm')
    d.line((0, 290, W, 290), fill=(226, 232, 240), width=3)

    def card(y, name, ok_k):
        col = mixc(OKG, REDC, ok_k)
        d.rounded_rectangle((70, y, W - 70, y + 200), 34, fill=mixc((240, 253, 244), (254, 242, 242), ok_k), outline=col, width=5)
        text(d, name, 120, y + 70, 44, SLATE, 'ExtraBold', 'lm')
        d.ellipse((120, y + 125, 150, y + 155), fill=col)
        text(d, 'Lỗi lưu trữ' if ok_k > 0.5 else 'Sẵn sàng', 170, y + 140, 38, col, 'ExtraBold', 'lm')

    card(620, 'Vùng chính', 1.0)
    ak = seg(t, 0.2, 0.4)
    if ak > 0:
        d.line((W / 2, 830, W / 2, 830 + 90 * ak), fill=MUTED, width=10)
        if ak > 0.9:
            d.polygon([(W / 2 - 26, 905), (W / 2 + 26, 905), (W / 2, 935)], fill=MUTED)
        text(d, 'Chuyển sang dự phòng…', W / 2 + 40, 880, 32, MUTED, 'SemiBold', 'lm')
    card(950, 'Vùng dự phòng', seg(t, 1.0, 0.25))
    return label(img)


@scene('ms_cap_nhat_lan', 2.0)
def ms_cap_nhat_lan(t, dur):
    """Bảng theo dõi vẽ lại: thay đổi phần mềm mới lan qua từng máy, ô đỏ phủ cả khu chính lẫn khu dự phòng."""
    img, d = canvas((255, 255, 255))
    text(d, 'Theo dõi máy chủ', 70, 210, 44, SLATE, 'ExtraBold', 'lm')
    d.line((0, 290, W, 290), fill=(226, 232, 240), width=3)
    pk = clamp(t / (dur * 0.8))
    text(d, 'Thay đổi phần mềm mới', 70, 420, 34, SLATE, 'SemiBold', 'lm')
    d.rounded_rectangle((70, 455, W - 70, 485), 15, fill=(226, 232, 240))
    d.rounded_rectangle((70, 455, mix(100, W - 70, pk), 485), 15, fill=AMBER)
    for bi, (name, y0, delay) in enumerate((('Khu chính', 540, 0.0), ('Khu dự phòng', 850, 0.35))):
        text(d, name, 70, y0, 34, MUTED, 'SemiBold', 'lm')
        for r in range(3):
            for c in range(8):
                x = 70 + c * 118
                y = y0 + 40 + r * 82
                u = (c + r * 0.6) / 9.5
                k = clamp((t - delay - u * 1.2) / 0.15)
                d.rounded_rectangle((x, y, x + 100, y + 64), 12, fill=mixc((134, 239, 172), (248, 113, 113), k))
    return label(img)


@scene('ms_bieu_do_vot', 2.0)
def ms_bieu_do_vot(t, dur):
    """Trang theo dõi sự cố vẽ lại (không logo): đường báo lỗi phẳng rồi vọt lên, hiện 'Nhiều người cùng báo lỗi'."""
    img, d = canvas((255, 255, 255))
    d.rounded_rectangle((40, 110, W - 40, 220), 55, fill=(241, 243, 244))
    text(d, 'Trang theo dõi sự cố', 100, 165, 36, (60, 64, 67), 'Regular', 'lm')
    text(d, 'Messenger: báo lỗi trong 24 giờ', 70, 420, 40, SLATE, 'ExtraBold', 'lm')
    X0, X1, Yb, Yt = 90, W - 90, 1020, 520
    d.line((X0, Yb, X1, Yb), fill=(203, 213, 225), width=4)
    n = 60
    vals = []
    for i in range(n):
        v = 0.06 + 0.03 * math.sin(i * 1.7)
        if i > 46:
            v = min(1.0, 0.06 + (i - 46) * 0.2)
        if i > 52:
            v = max(0.55, 1.0 - (i - 52) * 0.05)
        vals.append(v)
    m = max(2, int(n * clamp(t / (dur * 0.8))))
    pts = [(X0 + (X1 - X0) * i / (n - 1), Yb - (Yb - Yt) * vals[i]) for i in range(m)]
    poly = pts + [(pts[-1][0], Yb), (X0, Yb)]
    d.polygon(poly, fill=(254, 226, 226))
    d.line(pts, fill=REDC, width=8, joint='curve')
    text(d, '24 giờ trước', X0, Yb + 40, 28, MUTED, 'SemiBold', 'lm')
    text(d, 'Bây giờ', X1, Yb + 40, 28, MUTED, 'SemiBold', 'rm')
    k = seg(t, 1.5, 0.3)
    if k > 0:
        pill(d, W / 2, 1110, 'Nhiều người cùng báo lỗi', 40, fill=(*REDC, int(240 * k)), col=(255, 255, 255))
    return label(img)

# -*- coding: utf-8 -*-
"""Tự làm "cảnh quay màn hình" và sơ đồ động bằng Pillow, không cần người quay, không cần trình duyệt.

  python mockup.py --list                          # các cảnh có sẵn
  python mockup.py <canh> <ra.mp4> [giay]          # dựng một cảnh ra MP4 1080x1920, 24 khung/giây
  python mockup.py <canh> <ra.png> --at 1.2        # chụp một khung để xem

tai_nguyen.py gọi file này cho các mục "nguon": "mockup" trong tai-nguyen.json.
Mọi hình đều là GIAO DIỆN VẼ LẠI (góc trên có nhãn "Hình minh họa"), không phải ảnh chụp màn hình thật,
nên không dính bản quyền ảnh chụp. Chữ trên giao diện chỉ dùng câu đã kiểm ở research.md của chủ đề;
câu nào chưa chắc nguyên văn thì để dấu "…".
Mọi thứ tính từ t, không ngẫu nhiên: dựng lại ra y hệt.

Thêm cảnh mới: viết hàm draw(t, dur) -> Image RGB 1080x1920 rồi gắn @scene('ten', giay_mac_dinh).
"""
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', 'fonts')
W, H, FPS = 1080, 1920, 24

DARK, PANEL, GREY, LIGHT = (32, 33, 36), (48, 49, 52), (154, 160, 166), (232, 234, 237)
BLUE, RED, NAVY = (138, 180, 248), (255, 90, 68), (11, 18, 32)

SCENES = {}
_F = {}


def scene(name, dur):
    def reg(fn):
        SCENES[name] = (fn, dur)
        return fn
    return reg


def font(size, weight='SemiBold'):
    key = (int(size), weight)
    if key not in _F:
        _F[key] = ImageFont.truetype(os.path.join(FONTS, 'Inter-%s.ttf' % weight), int(size))
    return _F[key]


clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda x: 1 - (1 - clamp(x)) ** 3
easeio = lambda x: (lambda u: 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2)(clamp(x))
seg = lambda t, a, d: ease((t - a) / d)
mix = lambda a, b, k: a + (b - a) * k
mixc = lambda a, b, k: tuple(int(mix(x, y, k)) for x, y in zip(a, b))


def text(d, s, x, y, size, color, weight='SemiBold', anchor='mm'):
    d.text((x, y), s, font=font(size, weight), fill=color, anchor=anchor)


def wrap(s, f, maxw):
    lines, cur = [], ''
    for w in s.split():
        nxt = (cur + ' ' + w).strip()
        if f.getlength(nxt) <= maxw or not cur:
            cur = nxt
        else:
            lines.append(cur)
            cur = w
    return lines + ([cur] if cur else [])


def label(img):
    """Nhãn "Hình minh họa" ở vùng an toàn phía trên."""
    d = ImageDraw.Draw(img, 'RGBA')
    f = font(28, 'SemiBold')
    w = f.getlength('Hình minh họa') + 36
    d.rounded_rectangle((60, 328, 60 + w, 372), 22, fill=(0, 0, 0, 120))
    d.text((60 + w / 2, 350), 'Hình minh họa', font=f, fill=(255, 255, 255, 210), anchor='mm')
    return img


def incog(d, cx, cy, s, color):
    """Biểu tượng ẩn danh: mũ + kính. s = bề rộng."""
    u = s / 100.0
    d.polygon([(cx - 30 * u, cy - 10 * u), (cx - 20 * u, cy - 42 * u), (cx + 20 * u, cy - 42 * u),
               (cx + 30 * u, cy - 10 * u)], fill=color)
    d.rounded_rectangle((cx - 50 * u, cy - 14 * u, cx + 50 * u, cy - 4 * u), 5 * u, fill=color)
    r, lw = 17 * u, max(2, int(7 * u))
    for sx in (-1, 1):
        d.ellipse((cx + sx * 25 * u - r, cy + 20 * u - r, cx + sx * 25 * u + r, cy + 20 * u + r),
                  outline=color, width=lw)
    d.line((cx - 9 * u, cy + 18 * u, cx + 9 * u, cy + 18 * u), fill=color, width=lw)


def tap(img, x, y, k):
    """Vòng chạm ngón tay: k 0..1."""
    if not 0 < k < 1:
        return
    d = ImageDraw.Draw(img, 'RGBA')
    r = 40 + 50 * k
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(110 * (1 - k))))
    d.ellipse((x - 36, y - 36, x + 36, y + 36), fill=(255, 255, 255, int(160 * (1 - k))))


def status(d, dark):
    c = LIGHT if dark else (32, 33, 36)
    text(d, '21:14', 70, 48, 34, c, 'SemiBold', 'lm')
    d.rounded_rectangle((W - 130, 34, W - 72, 62), 6, outline=c, width=3)
    d.rectangle((W - 126, 38, W - 90, 58), fill=c)


def toolbar(img, dark, query='', caret=False, focus=False, tabs='1'):
    """Thanh địa chỉ Chrome Android (vẽ lại). Trả về khung ô địa chỉ."""
    d = ImageDraw.Draw(img, 'RGBA')
    bg = DARK if dark else (255, 255, 255)
    d.rectangle((0, 0, W, 250), fill=bg)
    status(d, dark)
    box = (40, 110, W - 200, 220)
    d.rounded_rectangle(box, 55, fill=PANEL if dark else (241, 243, 244))
    if dark:
        incog(d, 100, 160, 52, LIGHT)
    else:
        d.ellipse((78, 138, 118, 178), outline=(95, 99, 104), width=5)
        d.line((112, 172, 126, 186), fill=(95, 99, 104), width=5)
    s = query or 'Tìm kiếm hoặc nhập địa chỉ web'
    col = (LIGHT if dark else (32, 33, 36)) if query else GREY
    f = font(38, 'Regular')
    d.text((150, 165), s, font=f, fill=col, anchor='lm')
    if caret:
        x = 150 + (f.getlength(query) if query else 0) + 4
        d.rectangle((x, 140, x + 4, 190), fill=BLUE)
    d.rounded_rectangle((W - 170, 135, W - 118, 187), 10, outline=LIGHT if dark else (60, 64, 67), width=4)
    text(d, tabs, W - 144, 161, 26, LIGHT if dark else (60, 64, 67), 'ExtraBold')
    for k in range(3):
        d.ellipse((W - 76, 140 + k * 20, W - 66, 150 + k * 20), fill=LIGHT if dark else (60, 64, 67))
    if focus:
        d.rounded_rectangle(box, 55, outline=BLUE, width=4)
    return box


# ── trang mở đầu ẩn danh (vẽ lại). Chữ theo research.md: CH-VI, 9TO5. ──
NTP = [
    ('title', 'Bạn đang ở chế độ ẩn danh'),
    ('p', 'Những người khác dùng thiết bị này sẽ không thấy hoạt động của bạn.'),
    ('h', 'Chrome sẽ không lưu:'),
    ('li', 'Nhật ký duyệt web'),
    ('li', 'Cookie và dữ liệu trang web'),
    ('li', 'Thông tin nhập vào biểu mẫu'),
    ('small', 'Việc này sẽ không thay đổi cách các trang web mà bạn truy cập …'),
    ('small', '… thu thập dữ liệu, kể cả Google.'),
]


SMALL_W = 560        # bề rộng khối chữ nhỏ: hẹp để phóng to ~1,9 lần vẫn thấy trọn dòng


def ntp_page(k=1.0, top=330, height=H + 400):
    """Vẽ trang ẩn danh ở tỉ lệ k (k>1 để phóng to mà chữ vẫn nét).
    Trả về (ảnh, khung các dòng chữ nhỏ, khung các dòng "Chrome sẽ không lưu") theo tọa độ ảnh."""
    img = Image.new('RGB', (int(W * k), int(height * k)), DARK)
    d = ImageDraw.Draw(img, 'RGBA')
    incog(d, W * k / 2, (top + 190) * k, 180 * k, LIGHT)
    y, small, items = (top + 360) * k, [], []
    for kind, s in NTP:
        size = {'title': 60, 'p': 42, 'h': 42, 'li': 42, 'small': 31}[kind]
        weight = {'title': 'ExtraBold', 'h': 'SemiBold'}.get(kind, 'Regular')
        f = font(size * k, weight)
        col = {'small': GREY, 'title': LIGHT}.get(kind, (200, 203, 207))
        x0 = (130 if kind == 'li' else 90) * k
        if kind == 'small' and not small:
            y += 30 * k
        maxw = SMALL_W * k if kind == 'small' else (W - 180) * k - x0 + 90 * k
        for line in wrap(s, f, maxw):
            if kind == 'li':
                d.ellipse((90 * k, y + 17 * k, 106 * k, y + 33 * k), fill=col)
            d.text((x0, y), line, font=f, fill=col)
            if kind == 'small':
                small.append((x0, y, x0 + f.getlength(line), y + size * 1.25 * k))
            if kind in ('h', 'li'):
                items.append((x0, y, x0 + f.getlength(line), y + size * 1.25 * k))
            y += size * 1.45 * k
        y += {'title': 30, 'p': 30, 'h': 4, 'li': 4, 'small': 0}[kind] * k
    return img, small, items


# reel.js phóng đoạn video neo ở đáy; chữ trong cảnh phải nằm giữa tiêu đề (y≈420) và phụ đề (y≈1195).
BAND = (400, 1150)          # beat không có tiêu đề
BAND_HEAD = (590, 1150)     # beat có tiêu đề


def _veil(d, y0, y1, alpha):
    """Phủ nền mọi thứ ngoài dải [y0, y1], mép mềm 24 px."""
    if alpha <= 0:
        return
    for edge, step in ((y0, -1), (y1, 1)):
        for n in range(6):
            a, c = edge + step * n * 4, edge + step * (n + 1) * 4
            d.rectangle((0, min(a, c), W, max(a, c) - 1), fill=(*DARK, int(alpha * (n + 1) / 7)))
    d.rectangle((0, 0, W, y0 - 24), fill=(*DARK, int(alpha)))
    d.rectangle((0, y1 + 24, W, H), fill=(*DARK, int(alpha)))


def page_view(t, dur, z0, z1, f0, f1=None, band=BAND, keep=None, keep_k=(1, 1), hl=None, tick=None):
    """Trang ẩn danh: phóng từ z0 tới z1, điểm f0 -> f1 (tọa độ trang) luôn nằm giữa dải `band`.
    keep = (y0, y1) theo tọa độ trang: che phần còn lại, độ che đi từ keep_k[0] tới keep_k[1].
    hl = mức tô sáng dòng chữ nhỏ (0..1) hoặc None."""
    K = max(z0, z1, 1.0) * 1.05
    if K not in _PAGES:
        _PAGES[K] = ntp_page(K)
    big, small, items = _PAGES[K]
    u = easeio(t / dur)
    z = mix(z0, z1, u)
    f1 = f1 or f0
    fx, fy = mix(f0[0], f1[0], u), mix(f0[1], f1[1], u)
    mid = (band[0] + band[1]) / 2
    ox, oy = W / 2 - fx * z, mid - fy * z
    img = Image.new('RGB', (W, H), DARK)
    img.paste(big.resize((round(W * z), round(big.height / K * z)), Image.BILINEAR), (round(ox), round(oy)))
    d = ImageDraw.Draw(img, 'RGBA')
    sx = lambda v: v / K * z + ox
    sy = lambda v: v / K * z + oy
    if hl is not None:
        for n, (a, b, c, e) in enumerate(small):
            k = clamp(hl * len(small) - n)
            if k <= 0:
                continue
            d.rectangle((sx(a) - 6, sy(b) - 4, sx(a) + (sx(c) - sx(a)) * k + 6, sy(e) + 2),
                        fill=(255, 214, 0, 95))
    if tick is not None:                                  # dấu ✓ lần lượt cạnh "không lưu"
        for n, (a, b, c, e) in enumerate(items[1:]):
            k = clamp(tick * len(items[1:]) - n)
            if k <= 0:
                continue
            cx, cy, r = sx(c) + 70, (sy(b) + sy(e)) / 2, 34 * min(z, 1.6) * (0.6 + 0.4 * k)
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(52, 168, 83, int(255 * k)))
            d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.38)],
                   fill=(255, 255, 255, int(255 * k)), width=max(4, int(r / 4)))
    if keep:
        ka = 255 * mix(keep_k[0], keep_k[1], clamp(u * 3))
        _veil(d, int(clamp(oy + keep[0] * z, band[0], band[1])), int(clamp(oy + keep[1] * z, band[0], band[1])), ka)
    _veil(d, band[0], band[1], 255)
    if z < 1.15:
        toolbar(img, True)
    return label(img)


_PAGES = {}


@scene('mo_an_danh', 3.0)
def mo_an_danh(t, dur):
    """Thẻ thường -> mở menu ⋮ -> chạm "Thẻ ẩn danh mới" -> trang ẩn danh hiện ra."""
    light = Image.new('RGB', (W, H), (255, 255, 255))
    toolbar(light, False)
    d = ImageDraw.Draw(light, 'RGBA')
    for r in range(2):                                        # lối tắt trên thẻ mới
        for k in range(4):
            x, y = 170 + k * 247, 620 + r * 280
            d.ellipse((x - 72, y, x + 72, y + 144), fill=(241, 243, 244))
            d.rounded_rectangle((x - 80, y + 170, x + 80, y + 196), 12, fill=(241, 243, 244))
    m = seg(t, 0.35, 0.3)
    if m > 0:                                                 # menu ⋮
        items = ['Thẻ mới', 'Thẻ ẩn danh mới', 'Lịch sử', 'Dấu trang', 'Tệp đã tải xuống', 'Cài đặt']
        x1, y1 = W - 40, 120
        x0, y2 = x1 - 700 * mix(0.6, 1, m), y1 + (len(items) * 150 + 60) * mix(0.6, 1, m)
        d.rounded_rectangle((x0 + 8, y1 + 14, x1 + 8, y2 + 14), 30, fill=(0, 0, 0, int(40 * m)))
        d.rounded_rectangle((x0, y1, x1, y2), 30, fill=(255, 255, 255, int(255 * m)),
                            outline=(218, 220, 224, int(255 * m)), width=2)
        if m > 0.95:
            for k, s in enumerate(items):
                y = y1 + 105 + k * 150
                if k == 1:
                    on = seg(t, 1.05, 0.15)
                    d.rectangle((x0, y - 72, x1, y + 72), fill=(232, 240, 254, int(255 * on)))
                    incog(d, x0 + 80, y - 8, 66, (60, 64, 67))
                text(d, s, x0 + 150, y, 50, (32, 33, 36), 'Regular', 'lm')
            tap(light, x0 + 330, y1 + 255, clamp((t - 1.05) / 0.45))
    k = seg(t, 1.5, 0.45)
    if k <= 0:
        return label(light)
    dark = page_view(max(0, t - 1.5), dur - 1.5, 0.79, 0.79, (W / 2, 915))
    out = Image.composite(dark, light, _wipe(k))
    return out


def _wipe(k):
    """Mặt nạ: vòng tròn tối loang từ góc trên phải."""
    m = Image.new('L', (W, H), 0)
    r = 2300 * k
    ImageDraw.Draw(m).ellipse((W - 160 - r, 160 - r, W - 160 + r, 160 + r), fill=255)
    return m


@scene('go_qua', 2.6)
def go_qua(t, dur):
    """Gõ "quà sinh nhật bí mật" vào ô địa chỉ ẩn danh, gợi ý hiện dần."""
    q = 'quà sinh nhật bí mật'
    n = int(clamp((t - 0.15) / 1.5) * len(q))
    img = Image.new('RGB', (W, H), DARK)
    d = ImageDraw.Draw(img, 'RGBA')
    toolbar(img, True, q[:n], caret=int(t * 3) % 2 == 0 or n < len(q), focus=True)
    sug = ['quà sinh nhật bí mật cho người yêu', 'quà sinh nhật bí mật cho mẹ', 'quà sinh nhật bí mật giá rẻ',
           'quà sinh nhật bí mật tự làm']
    for k, s in enumerate(sug):
        a = seg(t, 0.5 + k * 0.22, 0.3) if n > 3 else 0
        if a <= 0:
            continue
        y = 440 + k * 105
        d.ellipse((70, y - 26, 118, y + 22), outline=(*GREY, int(255 * a)), width=6)
        d.line((112, y + 16, 130, y + 34), fill=(*GREY, int(255 * a)), width=6)
        d.text((170, y), s, font=font(44, 'Regular'), fill=(*LIGHT, int(255 * a)), anchor='lm')
    keyboard(img, q[n - 1] if 0 < n <= len(q) and t < 1.7 else '')
    return label(img)


KEYS = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm']


def keyboard(img, hot=''):
    """Bàn phím tối ở nửa dưới; phím vừa gõ sáng lên."""
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle((0, 830, W, H), fill=(41, 42, 45))
    base = {'à': 'a', 'á': 'a', 'ậ': 'a', 'ậ': 'a', 'í': 'i', 'ì': 'i', 'ê': 'e', 'ệ': 'e', 'ă': 'a', 'â': 'a'}
    hot = base.get(hot, hot)
    for r, row in enumerate(KEYS):
        kw = 96
        x0 = (W - len(row) * (kw + 8)) / 2
        for k, ch in enumerate(row):
            x, y = x0 + k * (kw + 8), 850 + r * 82
            on = ch == hot
            d.rounded_rectangle((x, y, x + kw, y + 72), 12, fill=(120, 124, 130) if on else (66, 68, 72))
            text(d, ch, x + kw / 2, y + 36, 46, (255, 255, 255), 'Regular')
    d.rounded_rectangle((250, 1096, W - 250, 1146), 12, fill=(255, 255, 255, 90) if hot == ' ' else (66, 68, 72))


@scene('dong_tab', 2.4)
def dong_tab(t, dur):
    """Màn chuyển thẻ ẩn danh: thẻ "quà sinh nhật" bị vuốt đi, còn trống."""
    img = Image.new('RGB', (W, H), (28, 29, 32))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    incog(d, 110, 170, 56, LIGHT)
    text(d, 'Thẻ ẩn danh', 160, 172, 40, LIGHT, 'SemiBold', 'lm')
    s = easeio((t - 0.7) / 0.6)
    x = 150 - 1200 * s
    a = int(255 * (1 - s))
    if a > 0:
        d.rounded_rectangle((x, 380, x + 780, 1160), 36, fill=(*PANEL, a))
        d.text((x + 40, 440), 'quà sinh nhật bí mật', font=font(42, 'SemiBold'), fill=(*LIGHT, a), anchor='lm')
        for dy in (-16, 16):                     # dấu đóng thẻ (font không có ký tự ✕)
            d.line((x + 714, 440 - dy, x + 746, 440 + dy), fill=(*LIGHT, a), width=5)
        d.rounded_rectangle((x + 24, 500, x + 756, 1136), 24, fill=(*DARK, a))
        for k in range(5):
            d.rounded_rectangle((x + 70, 570 + k * 110, x + 70 + (600 - k * 70), 612 + k * 110), 14,
                                fill=(70, 72, 76, a))
        tap(img, int(x + 520), 800, clamp((t - 0.45) / 0.4))
    e = seg(t, 1.35, 0.4)
    if e > 0:
        incog(d, W / 2, 800, 220, (*GREY, int(255 * e)))
        d.text((W / 2, 1000), 'Không còn thẻ ẩn danh nào', font=font(50, 'SemiBold'),
               fill=(*LIGHT, int(255 * e)), anchor='mm')
    return label(img)


@scene('lich_su', 2.2)
def lich_su(t, dur):
    """Trang Lịch sử của thẻ thường: không có mục nào của lần tìm ẩn danh."""
    img = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, False)
    text(d, 'Lịch sử', 90, 170, 52, (32, 33, 36), 'ExtraBold', 'lm')
    d.rounded_rectangle((60, 400, W - 60, 510), 55, fill=(241, 243, 244))
    text(d, 'Tìm trong lịch sử', 130, 455, 40, (95, 99, 104), 'Regular', 'lm')
    a = seg(t, 0.25, 0.4)
    y = 660 - 40 * a
    d.rounded_rectangle((W / 2 - 150, y, W / 2 + 150, y + 300), 30, outline=(*GREY, int(255 * a)), width=6)
    for k in range(3):
        d.rounded_rectangle((W / 2 - 100, y + 60 + k * 70, W / 2 + 100 - k * 40, y + 90 + k * 70), 12,
                            fill=(218, 220, 224, int(255 * a)))
    d.text((W / 2, y + 400), 'Không có mục nào', font=font(56, 'SemiBold'),
           fill=(32, 33, 36, int(255 * a)), anchor='mm')
    return label(img)


def _small_block():
    """Tâm và hai mép trên/dưới của khối chữ nhỏ (tọa độ trang)."""
    _, small, _ = ntp_page(1.0)
    top, bot = small[0][1] - 14, small[-1][3] + 10
    return (small[0][0] + SMALL_W / 2, (top + bot) / 2), (top, bot)


PAGE_MID = (W / 2, 1036)     # giữa đoạn tiêu đề trang -> dòng chữ nhỏ


@scene('trang_an_danh', 2.2)
def trang_an_danh(t, dur):
    """Trang mở đầu ẩn danh (từ dòng tiêu đề tới dòng chữ nhỏ), trượt nhẹ lên."""
    return page_view(t, dur, 0.78, 0.80, (W / 2, 1000), PAGE_MID, band=BAND_HEAD)


@scene('zoom_chu_nho', 2.4)
def zoom_chu_nho(t, dur):
    """Phóng to vào dòng chữ nhỏ cuối trang, phần còn lại mờ dần."""
    c, keep = _small_block()
    return page_view(t, dur, 0.80, 1.75, PAGE_MID, c, band=BAND_HEAD, keep=keep, keep_k=(0, 1))


@scene('khong_luu', 2.2)
def khong_luu(t, dur):
    """Phóng vào mục "Chrome sẽ không lưu": ba dấu ✓ hiện lần lượt (chỉ máy của bạn không lưu)."""
    _, _, items = ntp_page(1.0)
    top, bot = items[0][1] - 14, items[-1][3] + 10
    c = (455, (top + bot) / 2)
    return page_view(t, dur, 1.22, 1.34, c, keep=(top, bot), tick=clamp((t - 0.25) / (dur - 0.7)))


@scene('doc_chu', 2.6)
def doc_chu(t, dur):
    """Đang phóng to: bút dạ quang quét qua dòng chữ nhỏ, chữ "kể cả Google" sáng lên cuối cùng."""
    c, keep = _small_block()
    return page_view(t, dur, 1.75, 1.83, c, band=BAND_HEAD, keep=keep, hl=clamp((t - 0.2) / (dur - 0.6)))


@scene('so_do_du_lieu', 2.4)
def so_do_du_lieu(t, dur):
    """Sơ đồ: từ điện thoại ẩn danh, dữ liệu vẫn chạy tới trang web, Google và nhà mạng."""
    img = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(img, 'RGBA')
    px, py = W / 2, 960
    d.rounded_rectangle((px - 120, py - 190, px + 120, py + 190), 40, fill=DARK, outline=(90, 96, 110), width=6)
    incog(d, px, py - 10, 130, LIGHT)
    boxes = [('Trang web', 210, 620), ('Google', W / 2, 560), ('Nhà mạng', W - 210, 620)]
    for k, (name, bx, by) in enumerate(boxes):
        a = seg(t, 0.15 + k * 0.2, 0.35)
        hot = k == 1
        col = RED if hot else BLUE
        for j in range(6):                                    # gói dữ liệu chạy lên
            u = (t * 0.9 + j / 6.0 + k * 0.13) % 1.0
            if u * a < 0.05:
                continue
            x, y = mix(px, bx, u), mix(py - 200, by + 60, u)
            r = 11 if hot else 9
            d.ellipse((x - r, y - r, x + r, y + r), fill=(*col, int(230 * a)))
        d.line((px, py - 200, bx, by + 60), fill=(*col, int(70 * a)), width=4)
        f = font(40, 'ExtraBold')
        w = f.getlength(name) + 70
        d.rounded_rectangle((bx - w / 2, by - 50 + 30 * (1 - a), bx + w / 2, by + 50 + 30 * (1 - a)), 26,
                            fill=(*((90, 30, 24) if hot else (24, 44, 80)), int(255 * a)),
                            outline=(*col, int(255 * a)), width=4)
        d.text((bx, by + 30 * (1 - a)), name, font=f, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    return label(img)


@scene('xoa_du_lieu', 2.4)
def xoa_du_lieu(t, dur):
    """Hàng bản ghi duyệt web ẩn danh lần lượt bị gạch rồi biến mất."""
    img = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(img, 'RGBA')
    n = 6
    for k in range(n):
        y = 560 + k * 100
        s = clamp((t - 0.3 - k * 0.22) / 0.35)
        gone = clamp((t - 0.55 - k * 0.22) / 0.3)
        a = int(255 * (1 - gone))
        if a <= 0:
            continue
        dx = 60 * gone
        d.rounded_rectangle((90 + dx, y, W - 90 + dx, y + 88), 22, fill=(30, 40, 60, a))
        incog(d, 150 + dx, y + 40, 46, (*GREY, a))
        d.rounded_rectangle((210 + dx, y + 26, 210 + dx + 420 - (k % 3) * 70, y + 42), 8, fill=(*GREY, a))
        d.rounded_rectangle((210 + dx, y + 54, 210 + dx + 260 - (k % 2) * 60, y + 66), 6, fill=(80, 90, 110, a))
        if s > 0:
            d.line((110 + dx, y + 44, 110 + dx + (W - 220) * s, y + 44), fill=(*RED, a), width=10)
    return label(img)


@scene('bieu_tuong', 2.6)
def bieu_tuong(t, dur):
    """Biểu tượng ẩn danh cận cảnh, vòng sáng tỏa ra (thẻ cuối)."""
    img = Image.new('RGB', (W, H), (18, 19, 22))
    glow = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(glow)
    cx, cy = W / 2, 840
    for j in range(3):
        u = (t / 1.6 + j / 3.0) % 1.0
        r = 200 + 420 * u
        gd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=int(120 * (1 - u)), width=10)
    glow = glow.filter(ImageFilter.GaussianBlur(6))
    img.paste((138, 180, 248), (0, 0), glow)
    d = ImageDraw.Draw(img, 'RGBA')
    s = mix(300, 340, ease(t / dur))
    incog(d, cx, cy, s, LIGHT)
    return label(img)


def frame(name, t, dur=None):
    """Khung ở giây t của cảnh dài `dur`. Hoạt cảnh được co/giãn để chạy trọn trong `dur`."""
    fn, d0 = SCENES[name]
    dur = float(dur or d0)
    return fn(t * d0 / dur, d0).convert('RGB')


def render(name, out, dur=None, fps=FPS):
    """Dựng cảnh ra MP4 H.264 (yuv420p) để clips.py tách khung như mọi đoạn video khác."""
    from render import ff
    fn, d0 = SCENES[name]
    dur = float(dur or d0)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    p = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', '%dx%d' % (W, H), '-r', str(fps), '-i', '-', '-c:v', 'libx264',
                          '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', out],
                         stdin=subprocess.PIPE)
    for i in range(int(round(dur * fps))):
        p.stdin.write(frame(name, i / fps, dur).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('FFmpeg không ghi được %s' % out)
    return out


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.path.insert(0, HERE)
    a = sys.argv[1:]
    if not a or a[0] == '--list':
        for k, (fn, d) in SCENES.items():
            print('%-16s %.1fs  %s' % (k, d, (fn.__doc__ or '').strip().split('\n')[0]))
        return
    name, out = a[0], a[1]
    if '--at' in a:
        frame(name, float(a[a.index('--at') + 1])).save(out)
    else:
        render(name, out, float(a[2]) if len(a) > 2 and not a[2].startswith('-') else None)
    print(out)


if __name__ == '__main__':
    main()

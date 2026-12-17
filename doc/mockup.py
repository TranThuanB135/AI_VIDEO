# -*- coding: utf-8 -*-
"""Hình vẽ bằng code (Pillow + numpy), không cần người quay, không cần trình duyệt.

Từ 17/12/2026 (chọn đề tài theo hình) đây là một trong ba nguồn hình chính, chỉ cho bốn kiểu
(khai "ve" trong tai-nguyen.json, xem nguon_hinh.VE_KIEU): sơ đồ, chữ chạy, mô phỏng, biểu đồ.
KHÔNG vẽ người, KHÔNG vẽ lại giao diện của sản phẩm thật (chủ chê 15/12/2026). Các cảnh giao diện vẽ lại
cũ (mo_an_danh, bill_gia, doc/canh/goi_video_gia.py...) chỉ còn để đọc reel cũ.
Cảnh dùng chung có tham số (doc/canh/code_chung.py): so_do_buoc, chu_chay, bieu_do_cot — truyền
"tham_so" trong tai-nguyen.json, không phải viết cảnh mới cho mỗi reel.

(Mô tả cũ:) Tự làm "cảnh quay màn hình" và sơ đồ động bằng Pillow.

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


def _veil(d, y0, y1, alpha, col=DARK):
    """Phủ nền mọi thứ ngoài dải [y0, y1], mép mềm 24 px."""
    if alpha <= 0:
        return
    for edge, step in ((y0, -1), (y1, 1)):
        for n in range(6):
            a, c = edge + step * n * 4, edge + step * (n + 1) * 4
            d.rectangle((0, min(a, c), W, max(a, c) - 1), fill=(*col, int(alpha * (n + 1) / 7)))
    d.rectangle((0, 0, W, y0 - 24), fill=(*col, int(alpha)))
    d.rectangle((0, y1 + 24, W, H), fill=(*col, int(alpha)))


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


# ── Reel "ảnh chuyển khoản giả" (bill-gia-reel/, 13/12/2026) ──
# Ứng dụng ngân hàng VẼ LẠI kiểu chung, không logo, không tên ngân hàng thật nào. Số tiền và mã giao dịch
# trên hình là số minh họa, không đọc thành lời.
GREEN, MINT, INK = (22, 163, 74), (220, 252, 231), (17, 24, 39)
BILL_ROWS = [('Người nhận', 'NGUYEN THI LAN'), ('Số tiền', '2.450.000 VND'),
             ('Mã giao dịch', 'FT2634 7781 9902'), ('Thời gian', '21:14  13/12/2026')]


def _bank_logo(d, cx, cy, r, col=GREEN):
    """Logo ngân hàng chung (hai vòng lồng nhau), không giống ngân hàng thật nào."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.ellipse((cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55), outline=(255, 255, 255), width=max(3, int(r / 7)))


def bill(k=1.0, ticks=0.0):
    """Biên lai "Chuyển tiền thành công" (ảnh RGBA 800x1040 ở tỉ lệ k). ticks: dấu ✓ cạnh từng dòng, 0..1."""
    w, h = int(800 * k), int(1040 * k)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(46 * k), fill=(255, 255, 255, 255))
    d.rounded_rectangle((0, 0, w - 1, int(150 * k)), int(46 * k), fill=GREEN)
    d.rectangle((0, int(100 * k), w - 1, int(150 * k)), fill=GREEN)
    _bank_logo(d, 90 * k, 75 * k, 38 * k, (255, 255, 255))
    d.ellipse((90 * k - 12 * k, 75 * k - 12 * k, 90 * k + 12 * k, 75 * k + 12 * k), fill=GREEN)
    d.text((150 * k, 75 * k), 'Ngân hàng', font=font(44 * k, 'ExtraBold'), fill=(255, 255, 255), anchor='lm')
    cx, cy, r = w / 2, 290 * k, 78 * k
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=MINT)
    d.ellipse((cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72), fill=GREEN)
    d.line([(cx - 26 * k, cy + 2 * k), (cx - 6 * k, cy + 22 * k), (cx + 30 * k, cy - 20 * k)],
           fill=(255, 255, 255), width=int(13 * k), joint='curve')
    d.text((cx, 430 * k), 'Chuyển tiền thành công', font=font(50 * k, 'ExtraBold'), fill=INK, anchor='mm')
    d.text((cx, 515 * k), '2.450.000 VND', font=font(68 * k, 'ExtraBold'), fill=GREEN, anchor='mm')
    boxes = []
    for n, (a, b) in enumerate(BILL_ROWS):
        y = (640 + n * 95) * k
        d.line((60 * k, y - 40 * k, w - 60 * k, y - 40 * k), fill=(229, 231, 235), width=max(1, int(2 * k)))
        d.text((60 * k, y), a, font=font(32 * k, 'Regular'), fill=(107, 114, 128), anchor='lm')
        d.text((w - 60 * k, y), b, font=font(34 * k, 'SemiBold'), fill=INK, anchor='rm')
        boxes.append((60 * k, y - 30 * k, w - 60 * k, y + 30 * k))
        q = clamp(ticks * len(BILL_ROWS) - n)
        if q > 0:
            tx, tr = w - 25 * k, 17 * k * (0.6 + 0.4 * q)
            d.ellipse((tx - tr, y - tr, tx + tr, y + tr), fill=(*GREEN, int(255 * q)))
    return img, boxes


def _paste_card(img, card, cx, cy, scale=1.0, angle=0.0, shadow=True):
    c = card.resize((max(1, int(card.width * scale)), max(1, int(card.height * scale))), Image.BICUBIC)
    if angle:
        c = c.rotate(angle, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - c.width / 2), int(cy - c.height / 2)
    if shadow:
        sh = Image.new('RGBA', c.size, (0, 0, 0, 0))
        sh.putalpha(c.getchannel('A').point(lambda a: int(a * 0.45)))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        img.paste((0, 0, 0), (x + 10, y + 26), sh.getchannel('A'))
    img.paste(c, (x, y), c)


def _phone(img, cx, cy, wpx, screen=None, tilt=0.0):
    """Khung điện thoại cầm tay (viền đen bo góc) chứa ảnh `screen`."""
    hpx = int(wpx * 2.05)
    ph = Image.new('RGBA', (wpx + 40, hpx + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(ph)
    d.rounded_rectangle((0, 0, wpx + 39, hpx + 39), 70, fill=(20, 20, 22, 255))
    if screen is not None:
        sc = screen.convert('RGBA').resize((wpx, hpx), Image.BICUBIC)
        m = Image.new('L', (wpx, hpx), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, wpx - 1, hpx - 1), 52, fill=255)
        ph.paste(sc, (20, 20), m)
    _paste_card(img, ph, cx, cy, 1.0, tilt)


def _bill_screen(ticks=0.0):
    sc = Image.new('RGB', (900, 1845), (240, 253, 244))
    card, _ = bill(1.0, ticks)
    _paste_card(sc, card, 450, 764, 0.87, shadow=False)     # trên khung 1080x1920 nằm trong y 400–1140
    return sc


@scene('bill_gia', 2.0)
def bill_gia(t, dur):
    """Màn hình "Chuyển tiền thành công" giơ lên sát mắt, rung nhẹ như đang cầm tay."""
    img = Image.new('RGB', (W, H), (226, 232, 240))
    u = ease(t / 0.6)
    sx = 6 * math.sin(t * 7.0)
    _phone(img, W / 2 + sx, mix(1700, 900, u), 740, _bill_screen(), tilt=mix(9, 2, u) + math.sin(t * 5) * 0.8)
    return label(img)


def _zoom_bill(t, dur, row0, row1, ticks=None):
    """Phóng vào biên lai từ dòng row0 tới row1 (chỉ số BILL_ROWS; -1 = phần đầu có logo)."""
    K = 1.28
    card, boxes = bill(K, 1.0 if ticks is None else ticks)
    img = Image.new('RGB', (W, H), (240, 253, 244))
    ys = [75 * K] + [(b[1] + b[3]) / 2 for b in boxes]
    u = easeio(t / dur)
    fy = mix(ys[row0 + 1], ys[row1 + 1], u)
    z = mix(1.0, 1.12, u)
    c = card.resize((int(card.width * z), int(card.height * z)), Image.BICUBIC)
    img.paste(c, (int(W / 2 - c.width / 2), int(775 - fy * z)), c)
    d = ImageDraw.Draw(img, 'RGBA')
    _veil(d, BAND[0], BAND[1], 255, (240, 253, 244))
    r = 230 + 10 * math.sin(t * 6)
    d.ellipse((W / 2 - r, 775 - r, W / 2 + r, 775 + r), outline=(17, 24, 39, 200), width=14)
    d.line((W / 2 + r * 0.7, 775 + r * 0.7, W / 2 + r * 1.25, 775 + r * 1.25), fill=(17, 24, 39, 220), width=34)
    return label(img)


@scene('soi_logo', 1.6)
def soi_logo(t, dur):
    """Kính lúp lướt từ logo xuống mã giao dịch: đủ cả."""
    return _zoom_bill(t, dur, -1, 2, ticks=clamp(t / dur) * 0.75)


@scene('soi_gio', 1.6)
def soi_gio(t, dur):
    """Kính lúp dừng ở dòng giờ chuyển, dấu ✓ cuối cùng hiện lên."""
    return _zoom_bill(t, dur, 2, 3, ticks=0.75 + 0.25 * clamp(t / dur))


def _app_home(balance='18.320.000 VND', refresh=0.0, rows=None):
    img = Image.new('RGB', (W, H), (248, 250, 252))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle((0, 0, W, 640), fill=GREEN)
    status(d, True)
    _bank_logo(d, 110, 170, 44, (255, 255, 255))
    d.ellipse((96, 156, 124, 184), fill=GREEN)
    text(d, 'Ngân hàng', 180, 170, 46, (255, 255, 255), 'ExtraBold', 'lm')
    text(d, 'Số dư tài khoản', 90, 440, 38, (220, 252, 231), 'Regular', 'lm')
    text(d, balance, 90, 520, 78, (255, 255, 255), 'ExtraBold', 'lm')
    if refresh > 0:
        a = refresh * 720
        d.arc((W - 190, 470, W - 110, 550), a, a + 270, fill=(255, 255, 255), width=9)
    text(d, 'Lịch sử giao dịch', 90, 705, 44, INK, 'ExtraBold', 'lm')
    rows = rows or [('Chuyển đến TIEN DIEN', '-640.000', 'Hôm qua 19:02'),
                    ('Nhận từ TRAN VAN B', '+1.200.000', 'Hôm qua 11:40'),
                    ('Thanh toán QR', '-85.000', '12/12 08:15')]
    for n, (a, b, c) in enumerate(rows):
        y = 750 + n * 132
        d.rounded_rectangle((60, y, W - 60, y + 116), 28, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
        text(d, a, 100, y + 40, 36, INK, 'SemiBold', 'lm')
        text(d, c, 100, y + 84, 30, (107, 114, 128), 'Regular', 'lm')
        text(d, b, W - 100, y + 58, 40, GREEN if b.startswith('+') else (220, 38, 38), 'ExtraBold', 'rm')
    return img


@scene('mo_app', 1.8)
def mo_app(t, dur):
    """Màn hình khóa -> chạm biểu tượng ngân hàng -> ứng dụng mở ra."""
    img = Image.new('RGB', (W, H), (30, 41, 59))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    for k in range(8):
        x, y = 175 + (k % 4) * 243, 560 + (k // 4) * 260
        col = GREEN if k == 5 else (71, 85, 105)
        d.rounded_rectangle((x - 80, y - 80, x + 80, y + 80), 40, fill=col)
        if k == 5:
            _bank_logo(d, x, y, 44, (255, 255, 255))
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=GREEN)
    tap(img, 175 + 243, 820, clamp((t - 0.2) / 0.45))
    k = seg(t, 0.55, 0.5)
    if k > 0:
        app = _app_home()
        m = Image.new('L', (W, H), 0)
        r = 2300 * k
        ImageDraw.Draw(m).ellipse((418 - r, 820 - r, 418 + r, 820 + r), fill=255)
        img = Image.composite(app, img, m)
    return label(img)


@scene('so_du_cu', 2.0)
def so_du_cu(t, dur):
    """Kéo làm mới: vòng xoay chạy, số dư và giao dịch trên cùng vẫn y như cũ."""
    img = _app_home(refresh=clamp((t - 0.1) / 1.2) if t < 1.35 else 0.0)
    d = ImageDraw.Draw(img, 'RGBA')
    k = seg(t, 1.3, 0.4)
    if k > 0:                                   # trong dải chữ an toàn của reel.js (y 400–1150)
        d.rounded_rectangle((140, 640 - 60, W - 140, 640 + 10), 22, fill=(254, 226, 226, int(235 * k)))
        text(d, 'Không có giao dịch mới', W / 2, 615, 36, (185, 28, 28), 'ExtraBold')
    return label(img)


@scene('sua_anh', 2.2)
def sua_anh(t, dur):
    """Trình sửa ảnh: biên lai là một tấm ảnh có khung cắt; con trỏ xóa tên người nhận và gõ tên khác."""
    img = Image.new('RGB', (W, H), (23, 23, 23))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    text(d, 'Sửa ảnh', W / 2, 160, 44, LIGHT, 'ExtraBold')
    card, boxes = bill(1.0)
    cd = ImageDraw.Draw(card, 'RGBA')
    a0, b0, a1, b1 = boxes[0]
    old, new = 'NGUYEN THI LAN', 'TEN CUA BAN'
    u = clamp((t - 0.25) / 1.4)
    cd.rectangle((a1 - 420, b0 + 4, a1 + 2, b1 - 4), fill=(255, 255, 255))
    s = old[:int(len(old) * (1 - 2 * u))] if u < 0.5 else new[:int(len(new) * (2 * u - 1))]
    f = font(34, 'SemiBold')
    cd.text((a1, (b0 + b1) / 2), s, font=f, fill=INK, anchor='rm')
    if int(t * 4) % 2 == 0:
        cd.rectangle((a1 + 6, b0 + 8, a1 + 10, b1 - 8), fill=(37, 99, 235))
    cd.rectangle((a1 - 430, b0 - 2, a1 + 14, b1 + 2), outline=(37, 99, 235), width=4)
    _paste_card(img, card.crop((0, 380, 800, 880)), W / 2, 870, 0.95, shadow=False)
    x0, y0, x1, y1 = W / 2 - 380, 870 - 238, W / 2 + 380, 870 + 238
    for (x, y) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):           # khung cắt ảnh
        d.line((x, y, x + (40 if x == x0 else -40), y), fill=(255, 255, 255), width=10)
        d.line((x, y, x, y + (40 if y == y0 else -40)), fill=(255, 255, 255), width=10)
    for n, s2 in enumerate(['Cắt', 'Chữ', 'Bút', 'Lọc']):
        x = 180 + n * 240
        d.rounded_rectangle((x - 90, 1330, x + 90, 1410), 40, fill=(55, 55, 55) if n != 1 else (37, 99, 235))
        text(d, s2, x, 1370, 36, (255, 255, 255), 'SemiBold')
    return label(img)


@scene('bill_ra_lo', 1.8)
def bill_ra_lo(t, dur):
    """Biên lai bong ra như miếng dán: bên dưới chỉ là thư viện ảnh với tệp .jpg."""
    img = Image.new('RGB', (W, H), (250, 250, 250))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, False)
    text(d, 'Ảnh', 90, 170, 56, INK, 'ExtraBold', 'lm')
    for k in range(6):
        x, y = 70 + (k % 3) * 320, 560 + (k // 3) * 300
        d.rounded_rectangle((x, y, x + 300, y + 280), 18, fill=[(203, 213, 225), (148, 163, 184), (226, 232, 240)][k % 3])
    d.rounded_rectangle((70, 560, 370, 840), 18, outline=GREEN, width=8)
    text(d, 'IMG_2114.jpg', 220, 700, 30, (71, 85, 105), 'SemiBold')
    card, _ = bill(1.0)
    u = ease(t / (dur * 0.85))
    _paste_card(img, card, mix(W / 2, -260, u), mix(850, 920, u), mix(0.55, 0.4, u), angle=mix(0, 28, u))
    return label(img)


@scene('thong_bao_that', 2.0)
def thong_bao_that(t, dur):
    """Thông báo ngân hàng trượt xuống trên chính điện thoại của bạn: tiền đã vào."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    text(d, '21:16', W / 2, 530, 150, (255, 255, 255), 'SemiBold')
    u = ease(t / 0.5)
    y = mix(560, 720, u)
    d.rounded_rectangle((50, y, W - 50, y + 250), 44, fill=(255, 255, 255, int(240 * u)))
    _bank_logo(d, 130, y + 80, 34)
    d.ellipse((118, y + 68, 142, y + 92), fill=(255, 255, 255))
    text(d, 'Ngân hàng  •  vừa xong', 190, y + 80, 32, (71, 85, 105), 'SemiBold', 'lm')
    text(d, '+2.450.000 VND', 90, y + 150, 58, GREEN, 'ExtraBold', 'lm')
    text(d, 'Tài khoản của bạn vừa nhận tiền', 90, y + 210, 32, INK, 'Regular', 'lm')
    k = seg(t, 0.9, 0.4)
    if k > 0:
        r = 70 * k
        d.ellipse((W - 170 - r, y + 125 - r, W - 170 + r, y + 125 + r), fill=GREEN)
        d.line([(W - 200, y + 125), (W - 178, y + 148), (W - 138, y + 102)], fill=(255, 255, 255), width=12)
    return label(img)


@scene('bill_cuoi', 2.0)
def bill_cuoi(t, dur):
    """Lại là tấm biên lai đầu video, nhưng giờ có nhãn "ẢNH": thứ duy nhất được gửi cho bạn."""
    img = Image.new('RGB', (W, H), (226, 232, 240))
    _phone(img, W / 2 + 4 * math.sin(t * 6), 900, 740, _bill_screen(), tilt=2 + math.sin(t * 4) * 0.8)
    d = ImageDraw.Draw(img, 'RGBA')
    k = seg(t, 0.5, 0.4)
    if k > 0:
        s = mix(1.4, 1.0, k)
        w2, h2 = 260 * s, 110 * s
        cx, cy = W / 2 + 250, 470
        d.rounded_rectangle((cx - w2 / 2, cy - h2 / 2, cx + w2 / 2, cy + h2 / 2), 26, fill=(220, 38, 38, int(240 * k)))
        d.text((cx, cy), 'ẢNH', font=font(64 * s, 'ExtraBold'), fill=(255, 255, 255, int(255 * k)), anchor='mm')
    return label(img)


@scene('hoi_kiem_tien', 2.6)
def hoi_kiem_tien(t, dur):
    """Thẻ cuối: điện thoại có chuông thông báo rung nhẹ, vòng sáng tỏa ra."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    glow = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(glow)
    cx, cy = W / 2, 860
    for j in range(3):
        u = (t / 1.6 + j / 3.0) % 1.0
        r = 220 + 400 * u
        gd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=int(120 * (1 - u)), width=10)
    glow = glow.filter(ImageFilter.GaussianBlur(6))
    img.paste(GREEN, (0, 0), glow)
    d = ImageDraw.Draw(img, 'RGBA')
    a = math.sin(t * 18) * 8 * (1 - clamp(t / dur))
    bell = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bell)
    bd.pieslice((60, 40, 300, 280), 180, 360, fill=(255, 255, 255))
    bd.rectangle((60, 160, 300, 250), fill=(255, 255, 255))
    bd.rounded_rectangle((30, 240, 330, 280), 20, fill=(255, 255, 255))
    bd.ellipse((145, 280, 215, 340), fill=(255, 255, 255))
    bell = bell.rotate(a, resample=Image.BICUBIC)
    img.paste(bell, (int(cx - 180), int(cy - 190)), bell)
    return label(img)


# ── Cảnh của các reel sau (13/12/2026): mỗi reel một file trong doc/canh/, chạy trong không gian tên
# của file này nên dùng thẳng được scene, text, label, _phone... File _chung.py (helper dùng chung) chạy trước.
import glob as _glob
for _f in sorted(_glob.glob(os.path.join(HERE, 'canh', '*.py'))):
    exec(compile(open(_f, encoding='utf-8').read(), _f, 'exec'), globals())


def frame(name, t, dur=None, params=None):
    """Khung ở giây t của cảnh dài `dur`. Hoạt cảnh được co/giãn để chạy trọn trong `dur`.
    params: "tham_so" của mục trong tai-nguyen.json, truyền vào hàm vẽ (cảnh dùng chung như so_do_buoc, chu_chay)."""
    fn, d0 = SCENES[name]
    dur = float(dur or d0)
    return (fn(t * d0 / dur, d0, **params) if params else fn(t * d0 / dur, d0)).convert('RGB')


def render(name, out, dur=None, fps=FPS, params=None):
    """Dựng cảnh ra MP4 H.264 (yuv420p) để clips.py tách khung như mọi đoạn video khác."""
    from render import ff
    if name not in SCENES:
        raise SystemExit('chưa có cảnh "%s": viết vào doc/canh/<reel>.py (python mockup.py --list xem cảnh có sẵn)' % name)
    fn, d0 = SCENES[name]
    dur = float(dur or d0)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    p = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', '%dx%d' % (W, H), '-r', str(fps), '-i', '-', '-c:v', 'libx264',
                          '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', out],
                         stdin=subprocess.PIPE)
    for i in range(int(round(dur * fps))):
        p.stdin.write(frame(name, i / fps, dur, params).tobytes())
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

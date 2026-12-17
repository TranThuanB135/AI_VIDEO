# -*- coding: utf-8 -*-
"""Cảnh vẽ bằng code DÙNG CHUNG, có tham số (17/12/2026, chọn đề tài theo hình).

mockup.py exec file này trong không gian tên của nó. Mỗi cảnh nhận "tham_so" từ tai-nguyen.json:

  {"key": "cd_buoc", "loai": "clip", "nguon": "code", "ve": "so-do", "canh": "so_do_buoc", "giay": 3.2,
   "tham_so": {"buoc": ["Điện thoại", "Trạm phát", "Tổng đài"], "tieu_de": "Tin nhắn đi đâu"}}

Nền sáng (cổng độ sáng của check.py đòi trung bình > 45). Chữ đặt trong dải y 380–1250: phụ đề của reel.js
nằm ở y ~1330–1490. Không vẽ người, không vẽ lại giao diện sản phẩm thật. Chữ chỉ lấy câu đã kiểm ở research.md.
"""
CC_BG0, CC_BG1 = (246, 248, 252), (226, 232, 243)
CC_INK, CC_MUTE = (15, 23, 42), (100, 116, 139)
CC_BLUE, CC_AMBER, CC_LINE = (37, 99, 235), (245, 158, 11), (203, 213, 225)


def _cc_nen():
    img = Image.new('RGB', (1, 256))
    for y in range(256):
        img.putpixel((0, y), mixc(CC_BG0, CC_BG1, y / 255))
    img = img.resize((W, H), Image.BILINEAR)
    return img, ImageDraw.Draw(img, 'RGBA')


def _cc_tieu_de(d, s, y=430):
    if s:
        for i, ln in enumerate(wrap(s, font(64, 'ExtraBold'), W - 160)[:2]):
            text(d, ln, W / 2, y + i * 78, 64, CC_INK, 'ExtraBold')


@scene('so_do_buoc', 4.0)
def so_do_buoc(t, dur, buoc=('Bước một', 'Bước hai', 'Bước ba'), tieu_de=''):
    """Sơ đồ các bước nối bằng mũi tên, sáng lần lượt (tham_so: buoc=[...], tieu_de)."""
    img, d = _cc_nen()
    _cc_tieu_de(d, tieu_de)
    n = max(1, len(buoc))
    top = 600 if tieu_de else 480
    gap = min(230, (1240 - top) / n)
    bh = min(150, gap - 60)
    step = dur * 0.8 / n
    for i, b in enumerate(buoc):
        k = seg(t, i * step, 0.45)
        if k <= 0:
            continue
        y = top + i * gap
        on = i * step <= t < (i + 1) * step or (i == n - 1 and t >= i * step)
        x0, x1 = 140 + (1 - k) * 60, W - 140 - (1 - k) * 60
        d.rounded_rectangle((x0 + 8, y + 10, x1 + 8, y + bh + 10), 34, fill=(15, 23, 42, int(28 * k)))
        d.rounded_rectangle((x0, y, x1, y + bh), 34, fill=(255, 255, 255, int(255 * k)),
                            outline=CC_BLUE if on else CC_LINE, width=8 if on else 4)
        d.ellipse((x0 + 28, y + bh / 2 - 34, x0 + 96, y + bh / 2 + 34), fill=CC_BLUE if on else CC_MUTE)
        text(d, str(i + 1), x0 + 62, y + bh / 2, 40, (255, 255, 255), 'ExtraBold')
        f = font(52, 'ExtraBold')
        lines = wrap(str(b), f, W - 280 - 150)[:2]          # bề rộng hộp đã mở hết, chữ không nhảy dòng
        for j, ln in enumerate(lines):
            d.text((x0 + 120, y + bh / 2 + (j - (len(lines) - 1) / 2) * 60), ln, font=f,
                   fill=CC_INK + (int(255 * k),), anchor='lm')
        if i < n - 1:
            a = seg(t, (i + 1) * step - 0.25, 0.3)
            if a > 0:
                ya, yb = y + bh + 8, y + bh + 8 + (gap - bh - 16) * a
                d.line([(W / 2, ya), (W / 2, yb)], fill=CC_AMBER, width=12)
                if a >= 1:
                    d.polygon([(W / 2 - 26, yb - 24), (W / 2 + 26, yb - 24), (W / 2, yb + 4)], fill=CC_AMBER)
    return img


@scene('chu_chay', 3.0)
def chu_chay(t, dur, dong=('Chữ hiện dần',), co=92, nhan=''):
    """Chữ gõ dần từng ký tự, có con trỏ (tham_so: dong=[...], co=cỡ chữ, nhan=dòng nhỏ phía trên)."""
    img, d = _cc_nen()
    f = font(co, 'ExtraBold')
    lines = [ln for s in dong for ln in wrap(str(s), f, W - 180)]
    total = sum(len(x) for x in lines) or 1
    shown = int(total * clamp(t / max(0.1, dur * 0.75)))
    lh = co * 1.25
    y0 = 820 - (len(lines) - 1) * lh / 2
    if nhan:
        text(d, nhan, W / 2, y0 - lh, 40, CC_MUTE, 'SemiBold')
    left = shown
    cur = None
    for i, ln in enumerate(lines):
        part = ln[:max(0, left)]
        left -= len(ln)
        y = y0 + i * lh
        w = f.getlength(ln)
        d.text((W / 2 - w / 2, y), part, font=f, fill=CC_INK, anchor='lm')
        if part and (left <= 0 or i == len(lines) - 1):
            cur = cur or (W / 2 - w / 2 + f.getlength(part) + 10, y)
    if cur and int(t * 2.5) % 2 == 0:
        d.rectangle((cur[0], cur[1] - co * 0.45, cur[0] + 10, cur[1] + co * 0.45), fill=CC_BLUE)
    return img


@scene('bieu_do_cot', 4.0)
def bieu_do_cot(t, dur, cot=(('A', 30), ('B', 70)), don_vi='', tieu_de=''):
    """Biểu đồ cột mọc dần, số chạy theo (tham_so: cot=[[nhãn, số], ...], don_vi, tieu_de)."""
    img, d = _cc_nen()
    _cc_tieu_de(d, tieu_de)
    n = max(1, len(cot))
    vmax = max(float(v) for _, v in cot) or 1.0
    base, top = 1180, 640 if tieu_de else 520
    bw = min(220, (W - 200) / n - 40)
    for i, (lab, v) in enumerate(cot):
        k = easeio((t - 0.2 - i * 0.25) / max(0.3, dur * 0.55))
        cx = 100 + (W - 200) * (i + 0.5) / n
        h = (base - top) * float(v) / vmax * k
        col = CC_AMBER if float(v) == vmax else CC_BLUE
        d.rounded_rectangle((cx - bw / 2, base - max(h, 2), cx + bw / 2, base), 18, fill=col)
        val = float(v) * k
        so = '{:,.0f}'.format(val).replace(',', '.') if float(v) == int(float(v)) else ('%.1f' % val).replace('.', ',')
        s = so + (' ' + don_vi if don_vi else '')
        text(d, s, cx, base - h - 44, 50, CC_INK, 'ExtraBold')
        for j, ln in enumerate(wrap(str(lab), font(38), bw + 60)[:2]):
            text(d, ln, cx, base + 46 + j * 46, 38, CC_MUTE, 'SemiBold')
    d.line([(80, base), (W - 80, base)], fill=CC_LINE, width=4)
    return img


@scene('song_lan', 3.0)
def song_lan(t, dur, nhan='', vong=4, chu_ky=1.2):
    """Mô phỏng sóng lan ra từ một điểm (sóng vô tuyến, âm thanh...) (tham_so: nhan, vong, chu_ky)."""
    img, d = _cc_nen()
    cx, cy = W / 2, 820
    for j in range(int(vong)):
        ph = ((t / chu_ky) + j / vong) % 1.0
        r = 40 + 520 * ph
        a = int(220 * (1 - ph))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=CC_BLUE + (a,), width=10)
    d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=CC_AMBER)
    if nhan:
        text(d, nhan, W / 2, 1300 - 60, 54, CC_INK, 'ExtraBold')
    return img

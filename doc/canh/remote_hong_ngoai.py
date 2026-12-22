# -*- coding: utf-8 -*-
"""Cảnh của reel remote-camera-hong-ngoai (18/12/2026): HAI cảnh vẽ bằng code, dạng chung (không logo, không hãng).

  dom_sang_remote  khung ngắm camera tối, đầu remote vô danh, đốm sáng tím trắng nháy (điều người xem sẽ thấy khi thử)
  loc_hong_ngoai   hai hàng so sánh: camera sau có kính lọc chặn tia, camera trước cho tia qua

Chỉ minh họa hiện tượng; cả hai có nhãn "Hình minh họa". mockup.py exec file này trong không gian tên của nó.
"""


def _rh_glow(img, cx, cy, k):
    """Đốm sáng tím ở giữa, lõi trắng; k = cường độ 0..1."""
    if k <= 0.01:
        return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for r, a, c in ((260, 40, (150, 90, 255)), (190, 70, (170, 110, 255)), (120, 120, (200, 160, 255)),
                    (70, 190, (235, 215, 255)), (36, 255, (255, 255, 255))):
        r = r * (0.7 + 0.3 * k)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c + (int(a * k),))
    lay = lay.filter(ImageFilter.GaussianBlur(14))
    img.paste(lay, (0, 0), lay)


@scene('dom_sang_remote', 3.0)
def dom_sang_remote(t, dur):
    """Khung ngắm camera tối; đầu remote vô danh nằm trong khung, đèn nháy tím trắng theo nhịp bấm."""
    img = grad((52, 60, 82), (88, 98, 126))
    d = ImageDraw.Draw(img, 'RGBA')
    # mảng sáng mờ phía sau (đèn phòng) cho khung ngắm có chiều sâu
    for cx, cy, r, a in ((250, 520, 260, 34), (860, 700, 220, 26)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 235, 200, a))
    img = img.filter(ImageFilter.GaussianBlur(26))
    # thân remote đen vẽ thẳng đứng rồi nghiêng nhẹ quanh đầu
    bw, tipy = 300, 760
    lay = Image.new('RGBA', (W, H + 700), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((W / 2 - bw / 2, tipy, W / 2 + bw / 2, tipy + 1900), 70, fill=(26, 28, 34, 255))
    ld.rounded_rectangle((W / 2 - bw / 2 + 12, tipy + 10, W / 2 + bw / 2 - 12, tipy + 60), 40, fill=(44, 46, 54, 255))
    ld.rounded_rectangle((W / 2 - 70, tipy + 4, W / 2 + 70, tipy + 40), 14, fill=(60, 22, 38, 255))   # cửa sổ LED
    for i in range(5):                                                                              # vài nút tròn
        ld.ellipse((W / 2 - 52, tipy + 200 + i * 150 - 52, W / 2 + 52, tipy + 200 + i * 150 + 52), fill=(48, 50, 60, 255))
    lay = lay.rotate(-9 + 2.5 * math.sin(t * 2.2), center=(W / 2, tipy + 20), resample=Image.BICUBIC)
    sh = lay.filter(ImageFilter.GaussianBlur(30))
    img.paste((0, 0, 0), (26, 40), sh.split()[3].point(lambda v: int(v * 0.35)))
    img.paste(lay, (0, 0), lay)
    # đèn nháy: bấm giữ nút thì LED nháy theo gói xung, ở khung đầu đã sáng sẵn
    ph = (t * 4.2) % 1.0
    on = 1.0 if ph < 0.58 else 0.0
    _rh_glow(img, W / 2 + 10 + 6 * math.sin(t * 2.2), tipy + 22, on * (0.85 + 0.15 * math.sin(t * 40)))
    return label(img)


@scene('loc_hong_ngoai', 4.0)
def loc_hong_ngoai(t, dur):
    """Hai hàng: tia từ remote tới camera sau (bị kính lọc chặn, màn hình tối) và camera trước (qua được, màn hình có đốm)."""
    img, d = Image.new('RGB', (W, H), (243, 246, 251)), None
    d = ImageDraw.Draw(img, 'RGBA')
    ink, mute = (15, 23, 42), (100, 116, 139)
    rows = ((680, 'Camera sau', True), (1110, 'Camera trước', False))
    for ri, (cy, name, blocked) in enumerate(rows):
        a = seg(t, ri * 0.25, 0.4)
        if a <= 0:
            continue
        al = int(255 * a)
        text(d, name, W / 2, cy - 150, 62, ink + (al,), 'ExtraBold')
        # remote: đầu tròn bên trái
        d.rounded_rectangle((70, cy - 38, 250, cy + 38), 30, fill=(26, 28, 34, al))
        d.rounded_rectangle((226, cy - 14, 262, cy + 14), 8, fill=(124, 58, 237, al))
        # camera: ống kính bên phải kèm màn hình
        x_f = 560                                   # vị trí kính lọc (chỉ hàng "sau")
        d.rounded_rectangle((690, cy - 130, 1000, cy + 130), 40, fill=(30, 41, 59, al))
        if blocked:
            d.rounded_rectangle((x_f - 16, cy - 110, x_f + 16, cy + 110), 12, fill=(245, 158, 11, al))
            text(d, 'Kính lọc', x_f, cy + 150, 40, (180, 83, 9, al), 'ExtraBold')
        # tia: chấm tím chạy từ remote sang phải
        run = max(0.0, t - 0.5 - ri * 0.15)
        for i in range(6):
            x = 280 + ((run * 380 + i * 62) % 372)
            end = x_f - 24 if blocked else 690
            if x > end:
                continue
            fade = 1.0 if not blocked else clamp((end - x) / 90 + 0.2)
            r = 14
            d.ellipse((x - r, cy - r, x + r, cy + r), fill=(124, 58, 237, int(240 * fade * a)))
        # kết quả trên màn hình
        k = seg(t, 1.6 + ri * 0.2, 0.4)
        if blocked:
            text(d, 'Tối đen', 845, cy, 46, (148, 163, 184, int(255 * k)), 'ExtraBold')
        else:
            if k > 0:
                lay = img.copy()
                _rh_glow(lay, 845, cy, k * (1.0 if int(t * 5) % 2 == 0 else 0.55))
                img.paste(lay.crop((690, cy - 130, 1000, cy + 130)), (690, cy - 130))
                d = ImageDraw.Draw(img, 'RGBA')
    return label(img)

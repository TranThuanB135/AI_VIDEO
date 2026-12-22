# -*- coding: utf-8 -*-
# ── Reel "chống rung camera" (chong-rung-reel/, 13/12/2026) ──
# Sơ đồ cơ chế vẽ theo Android Authority (OIS: con quay đo rung, ống kính dịch ngược chiều tay;
# EIS: cảm biến chụp rộng hơn khung ra, phần mép làm vùng đệm). Phong cảnh là hình vẽ, không người.


def _shake(t, amp=38):
    return (amp * math.sin(t * 13.0) + amp * 0.5 * math.sin(t * 29.0),
            amp * 0.8 * math.cos(t * 11.0) + amp * 0.4 * math.sin(t * 23.0))


@scene('cr_man_hinh_im', 1.6)
def cr_man_hinh_im(t, dur):
    """Điện thoại rung lắc mạnh, nhưng phong cảnh trên màn hình đứng im."""
    img = Image.new('RGB', (W, H), (30, 41, 59))
    sx, sy = _shake(t)
    scr = Image.new('RGB', (900, 1845))
    land = scenery(1200, 2000)
    scr.paste(land.crop((150 + int(sx), 80 + int(sy), 1050 + int(sx), 1925 + int(sy))), (0, 0))
    _phone(img, W / 2 + sx, 880 + sy, 700, scr, tilt=sx / 12)
    return label(img)


@scene('cr_con_quay', 1.8)
def cr_con_quay(t, dur):
    """Con chip đo chuyển động với ba trục X, Y, Z; đồ thị rung chạy bên dưới."""
    img, d = canvas((15, 23, 42), True)
    cx, cy = W / 2, 640
    d.rounded_rectangle((cx - 150, cy - 150, cx + 150, cy + 150), 26, fill=(51, 65, 85))
    for k in range(6):
        for s in (-1, 1):
            y_a, y_b = sorted((cy + s * 150, cy + s * 180))
            d.rectangle((cx - 130 + k * 50, y_a, cx - 110 + k * 50, y_b), fill=(148, 163, 184))
    wob = 10 * math.sin(t * 12)
    for ang, col, nm in ((0 + wob, (248, 113, 113), 'X'), (90 + wob, (74, 222, 128), 'Y'), (225 + wob, (96, 165, 250), 'Z')):
        a = math.radians(ang)
        ex, ey = cx + 270 * math.cos(a), cy - 270 * math.sin(a)
        d.line((cx, cy, ex, ey), fill=col, width=10)
        text(d, nm, cx + 320 * math.cos(a), cy - 320 * math.sin(a), 50, col, 'ExtraBold')
    pts = [(80 + i * 10, 1000 + 60 * math.sin(i * 0.35 + t * 10) * (0.5 + 0.5 * math.sin(i * 0.08)))
           for i in range(int(93 * clamp(t / (dur * 0.7) + 0.2)))]
    if len(pts) > 1:
        d.line(pts, fill=(56, 189, 248), width=6)
    return label(img)


@scene('cr_ong_kinh_dich', 1.8)
def cr_ong_kinh_dich(t, dur):
    """Sơ đồ: khối camera lệch sang trái, ống kính bên trong dịch sang phải bù lại."""
    img, d = canvas((241, 245, 249))
    u = math.sin(t * 4.0)
    bx = W / 2 - 120 * u
    d.rounded_rectangle((bx - 300, 420, bx + 300, 1000), 60, fill=(30, 41, 59))
    lx = W / 2 + 0 * u                      # ống kính giữ gần như đứng yên so với cảnh: dịch ngược chiều khối
    d.ellipse((lx - 190, 520, lx + 190, 900), fill=(15, 23, 42), outline=(148, 163, 184), width=12)
    d.ellipse((lx - 110, 600, lx + 110, 820), fill=(30, 64, 175))
    d.ellipse((lx - 50, 640, lx - 10, 680), fill=(191, 219, 254))
    ay = 1115
    col_a, col_b = (220, 38, 38), (22, 163, 74)
    sgn = -1 if u < 0 else 1
    d.line((W / 2 - 230, ay, W / 2 - 230 + sgn * -150, ay), fill=col_a, width=16)
    d.polygon([(W / 2 - 230 + sgn * -170, ay), (W / 2 - 230 + sgn * -130, ay - 26), (W / 2 - 230 + sgn * -130, ay + 26)], fill=col_a)
    d.line((W / 2 + 230, ay, W / 2 + 230 + sgn * 150, ay), fill=col_b, width=16)
    d.polygon([(W / 2 + 230 + sgn * 170, ay), (W / 2 + 230 + sgn * 130, ay - 26), (W / 2 + 230 + sgn * 130, ay + 26)], fill=col_b)
    text(d, 'Tay', W / 2 - 230, ay - 70, 40, col_a, 'ExtraBold')
    text(d, 'Ống kính', W / 2 + 230, ay - 70, 40, col_b, 'ExtraBold')
    return label(img)


@scene('cr_xu_ly', 1.8)
def cr_xu_ly(t, dur):
    """Các khung hình lệch nhau bay vào con chip, ra phía sau thì thẳng hàng."""
    img, d = canvas((15, 23, 42), True)
    cx, cy = W / 2, 760
    d.rounded_rectangle((cx - 110, cy - 110, cx + 110, cy + 110), 24, fill=(56, 189, 248))
    text(d, 'Phần mềm', cx, cy, 34, (15, 23, 42), 'ExtraBold')
    for i in range(5):
        u = ((t / 1.2) + i / 5.0) % 1.0
        x = mix(-100, W + 100, u)
        inside = u > 0.5
        off = 0 if inside else 60 * math.sin(i * 2.3)
        rot = 0 if inside else 8 * math.sin(i * 1.7)
        fr = Image.new('RGBA', (220, 160), (0, 0, 0, 0))
        fr.paste(scenery(220, 160).convert('RGBA'), (0, 0))
        fr = fr.rotate(rot, expand=True)
        if abs(x - cx) > 150:
            img.paste(fr, (int(x - fr.width / 2), int(cy - fr.height / 2 + off - 260)), fr)
    d = ImageDraw.Draw(img, 'RGBA')
    text(d, 'Lệch', 200, 1000, 40, (248, 113, 113), 'ExtraBold')
    text(d, 'Thẳng', W - 200, 1000, 40, (74, 222, 128), 'ExtraBold')
    return label(img)


def _sensor(t, show_crop, shake_amp=0, dim=0.0, crop_follow=True, label_k=1.0):
    img, d = canvas((15, 23, 42), True)
    sx, sy = _shake(t, shake_amp) if shake_amp else (0, 0)
    X0, Y0, SW, SH = 90, 540, 900, 520      # chừa chỗ: head ở trên, phụ đề ở dưới
    land = scenery(SW, SH)
    img.paste(land, (int(X0 + sx), int(Y0 + sy)))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle((X0 + sx, Y0 + sy, X0 + SW + sx, Y0 + SH + sy), outline=(255, 255, 255), width=6)
    m = 120
    if show_crop > 0:
        cx0, cy0 = X0 + m, Y0 + m * 0.75            # khung ra đứng yên trên màn hình (ngược chiều rung)
        cx1, cy1 = X0 + SW - m, Y0 + SH - m * 0.75
        a = int(160 * dim * show_crop)
        if a:
            for box in ((0, 0, W, cy0), (0, cy1, W, H), (0, cy0, cx0, cy1), (cx1, cy0, W, cy1)):
                d.rectangle(box, fill=(15, 23, 42, a))
        d.rectangle((cx0, cy0, cx1, cy1), outline=(250, 204, 21, int(255 * show_crop)), width=8)
        if label_k > 0:
            pill(d, W / 2, Y0 + SH + 50, 'Khung bạn thấy', 42, fill=(15, 23, 42, int(230 * label_k)), col=(250, 204, 21))
    text(d, 'Cảm biến', X0 + 20 + sx, Y0 + SH + 50 + sy, 38, (203, 213, 225), 'SemiBold', 'lm')
    return img


@scene('cr_cam_bien_rong', 1.8)
def cr_cam_bien_rong(t, dur):
    """Cả cảm biến chụp một cảnh rộng; khung vàng "Khung bạn thấy" hiện ra nhỏ hơn, mép tối dần."""
    k = seg(t, 0.3, 0.6)
    return label(_sensor(t, k, dim=k))


@scene('cr_cat_mep', 2.2)
def cr_cat_mep(t, dur):
    """Cảnh trong cảm biến rung lắc, khung vàng giữ đúng một chỗ: phần mép bị cắt bỏ."""
    return label(_sensor(t, 1.0, shake_amp=40, dim=1.0, label_k=0))


@scene('cr_goc_hep', 1.8)
def cr_goc_hep(t, dur):
    """Ứng dụng camera vẽ lại: bật công tắc Chống rung, khung xem trước phóng hẹp lại."""
    img = Image.new('RGB', (W, H), (0, 0, 0))
    k = easeio(seg(t, 0.6, 0.6))
    z = mix(1.0, 1.22, k)
    land = scenery(int(W * z), int(1300 * z))
    img.paste(land.crop((int((W * z - W) / 2), int((1300 * z - 1300) / 2), int((W * z - W) / 2) + W, int((1300 * z - 1300) / 2) + 1300)), (0, 300))
    d = ImageDraw.Draw(img, 'RGBA')
    status(d, True)
    d.rounded_rectangle((W / 2 - 270, 420, W / 2 + 270, 520), 50, fill=(0, 0, 0, 170))
    text(d, 'Chống rung', W / 2 - 60, 470, 40, (255, 255, 255), 'SemiBold')
    on = seg(t, 0.3, 0.25)
    d.rounded_rectangle((W / 2 + 120, 440, W / 2 + 230, 500), 30, fill=mixc((100, 116, 139), (250, 204, 21), on))
    kx = mix(W / 2 + 150, W / 2 + 200, on)
    d.ellipse((kx - 26, 444, kx + 26, 496), fill=(255, 255, 255))
    tap(img, W / 2 + 175, 470, clamp((t - 0.15) / 0.4))
    d.ellipse((W / 2 - 80, 1680, W / 2 + 80, 1840), fill=(255, 255, 255))
    return label(img)


@scene('cr_phan_bi_cat', 2.0)
def cr_phan_bi_cat(t, dur):
    """Khung vàng đứng im giữa cảnh; phần mép ngoài hiện ra mờ rồi tối hẳn: phần máy giấu đi."""
    k = 0.5 + 0.5 * math.sin(t * 3.2 - 1.5)
    img = _sensor(t, 1.0, shake_amp=14, dim=k, label_k=0)
    d = ImageDraw.Draw(img, 'RGBA')
    pill(d, W / 2, 1110, 'Phần bạn không thấy', 42, fill=(15, 23, 42, int(220 * (1 - k * 0.4))), col=(250, 204, 21))
    return label(img)


@scene('cr_hoi_chong_rung', 2.6)
def cr_hoi_chong_rung(t, dur):
    """Thẻ cuối: biểu tượng camera với khung vàng, vòng sáng tỏa ra."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    rings(img, W / 2, 860, t, (250, 204, 21))
    d = ImageDraw.Draw(img, 'RGBA')
    sx, sy = _shake(t, 10)
    d.rounded_rectangle((W / 2 - 230 + sx, 720 + sy, W / 2 + 230 + sx, 1020 + sy), 50, fill=(255, 255, 255))
    d.rounded_rectangle((W / 2 - 110 + sx, 660 + sy, W / 2 + 10 + sx, 730 + sy), 20, fill=(255, 255, 255))
    d.ellipse((W / 2 - 100, 770, W / 2 + 100, 970), fill=(15, 23, 42))
    d.rectangle((W / 2 - 60, 820, W / 2 + 60, 920), outline=(250, 204, 21), width=8)
    return label(img)

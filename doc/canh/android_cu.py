# -*- coding: utf-8 -*-
# ── Reel "Android 12 trở xuống không còn trong bản tin bảo mật" (android-cu-reel/, 13/12/2026) ──
# Trang Cài đặt Android vẽ lại kiểu chung (không logo Google/Android, không hình robot xanh).


@scene('ad_doan_so', 1.8)
def ad_doan_so(t, dur):
    """Số phiên bản quay như máy xổ số rồi dừng ở dấu hỏi."""
    img, d = canvas((15, 23, 42), True)
    text(d, 'Android', W / 2, 620, 96, (255, 255, 255), 'ExtraBold')
    d.rounded_rectangle((W / 2 - 220, 760, W / 2 + 220, 1140), 50, fill=(30, 41, 59), outline=(74, 222, 128), width=6)
    nums = ['10', '11', '12', '13', '14', '15', '16']
    if t < 1.2:
        v = t * 14
        i = int(v) % len(nums)
        off = (v - int(v)) * 380
        box = Image.new('RGB', (428, 368), (30, 41, 59))
        bd = ImageDraw.Draw(box)
        for j, dy in ((i, -off), ((i + 1) % len(nums), 380 - off)):
            text(bd, nums[j], 214, 184 + dy, 180, (74, 222, 128), 'ExtraBold')
        img.paste(box, (int(W / 2 - 214), 766))
        d.rounded_rectangle((W / 2 - 220, 760, W / 2 + 220, 1140), 50, outline=(74, 222, 128), width=6)
    else:
        k = seg(t, 1.2, 0.2)
        text(d, '?', W / 2, 950, int(150 + 50 * k), (250, 204, 21), 'ExtraBold')
    return label(img)


def _ver_page(hk=0.0, hl_k=0.0):
    img = andr_page('Thông tin phần mềm', [('Phiên bản Android', '12'), ('Cấp bản vá bảo mật', 'Tháng 3'),
                                           ('Số hiệu bản tạo', '…')], top=520, hl=0, hk=max(hk, hl_k), hl_val=hl_k)
    return img


@scene('ad_mo_cai_dat', 3.4)
def ad_mo_cai_dat(t, dur):
    """Cài đặt → Thông tin điện thoại → Thông tin phần mềm → dòng Phiên bản Android sáng lên."""
    p1 = lambda hk: andr_page('Cài đặt', [('Mạng và Internet', ''), ('Ứng dụng', ''), ('Pin', ''),
                                          ('Bảo mật', ''), ('Thông tin điện thoại', '')], top=520, hl=4, hk=hk)
    p2 = lambda hk: andr_page('Thông tin điện thoại', [('Tên thiết bị', ''), ('Số điện thoại', ''),
                                                       ('Thông tin phần mềm', '')], top=520, hl=2, hk=hk)
    if t > dur * 0.75:
        img = _ver_page(0.0, seg(t, dur * 0.75, 0.3))
    else:
        img = nav(t, dur * 0.75, [(p1, (W / 2, 570 + 4 * 130 + 65)), (p2, (W / 2, 570 + 2 * 130 + 65)),
                                  (lambda hk: _ver_page(), None)])
    return label(img)


@scene('ad_hien_12', 1.8)
def ad_hien_12(t, dur):
    """Số 12 to, hai dấu tích "Gọi điện", "Lướt mạng" hiện dần."""
    img, d = canvas((255, 255, 255))
    text(d, 'Phiên bản Android', W / 2, 560, 48, MUTED, 'SemiBold')
    text(d, '12', W / 2, 760, 260, INK, 'ExtraBold')
    for i, s in enumerate(['Gọi điện', 'Lướt mạng']):
        k = seg(t, 0.4 + i * 0.4, 0.3)
        if k <= 0:
            continue
        y = 1040 + i * 170
        d.rounded_rectangle((180, y, W - 180, y + 130), 65, fill=(220, 252, 231, int(255 * k)))
        check(d, 270, y + 65, 40, OKG, k)
        d.text((340, y + 65), s, font=font(48, 'ExtraBold'), fill=(21, 128, 61, int(255 * k)), anchor='lm')
    return label(img)


@scene('ad_tin_an_toan', 1.8)
def ad_tin_an_toan(t, dur):
    """Điện thoại chạy mượt, khiên xanh hiện lên kèm dòng "Chạy tốt = an toàn?" có dấu hỏi."""
    img, d = canvas((241, 245, 249))
    d.rounded_rectangle((W / 2 - 230, 420, W / 2 + 230, 1360), 60, fill=SLATE)
    d.rounded_rectangle((W / 2 - 205, 450, W / 2 + 205, 1330), 44, fill=(255, 255, 255))
    for i in range(5):
        y = 470 + ((i * 180 - t * 400) % 900)
        if y + 40 > 1320:
            continue
        d.rounded_rectangle((W / 2 - 170, y, W / 2 + 170, min(y + 140, 1320)), 20, fill=(226, 232, 240))
    shield(d, W / 2, 900, 200 * seg(t, 0.4, 0.3) + 1, (*OKG, 230))
    k = seg(t, 1.0, 0.3)
    if k > 0:
        pill(d, W / 2, 1500, 'Chạy tốt là an toàn?', 46, fill=(15, 23, 42, int(230 * k)))
    return label(img)


@scene('ad_ban_tin', 2.0)
def ad_ban_tin(t, dur):
    """Tờ lịch lật qua từng tháng, mỗi tháng đóng một khiên vá."""
    img, d = canvas((255, 255, 255))
    text(d, 'Bản tin bảo mật', W / 2, 470, 64, INK, 'ExtraBold')
    m = int(clamp(t / 1.6) * 5)
    for i in range(6):
        x = 120 + (i % 3) * 300
        y = 640 + (i // 3) * 420
        d.rounded_rectangle((x, y, x + 240, y + 340), 30, fill=(241, 245, 249))
        d.rounded_rectangle((x, y, x + 240, y + 80), 30, fill=(56, 189, 248))
        text(d, 'Tháng', x + 120, y + 42, 32, (255, 255, 255), 'ExtraBold')
        if i <= m:
            shield(d, x + 120, y + 215, 110, (*OKG, 255))
            check(d, x + 120, y + 215, 30, (255, 255, 255))
    return label(img)


@scene('ad_bo_12', 2.2)
def ad_bo_12(t, dur):
    """Danh sách phiên bản được vá: dòng Android 12 bị gạch rồi trượt ra khỏi danh sách."""
    img, d = canvas((255, 255, 255))
    text(d, 'Được vá trong bản tin', W / 2, 470, 54, INK, 'ExtraBold')
    k = seg(t, 0.5, 0.4)
    out = seg(t, 1.2, 0.5)
    rows = ['Các bản mới hơn', 'Android 12']
    for i, s in enumerate(rows):
        y = 680 + i * 220
        dx = (W * out) if s == 'Android 12' else 0
        bad = s == 'Android 12'
        d.rounded_rectangle((90 + dx, y, W - 90 + dx, y + 150), 34,
                            fill=mixc((220, 252, 231), (254, 226, 226), k) if bad else (220, 252, 231))
        text(d, s, 160 + dx, y + 75, 52, INK, 'ExtraBold', 'lm')
        if bad:
            if k > 0:
                d.line((140 + dx, y + 75, 140 + dx + 480 * k, y + 75), fill=REDC, width=10)
        else:
            check(d, W - 170, y + 75, 40, OKG)
    pk = seg(t, 1.5, 0.3)
    if pk > 0:
        pill(d, W / 2, 1250, 'Từ tháng tư năm ngoái', 44, fill=(220, 38, 38, int(235 * pk)))
    return label(img)


@scene('ad_lo_hong', 2.0)
def ad_lo_hong(t, dur):
    """Khiên của máy nứt dần, các chấm đỏ (lỗ hổng mới) bay vào chỗ nứt, không có miếng vá nào."""
    img, d = canvas((15, 23, 42), True)
    shield(d, W / 2, 900, 360, (148, 163, 184), crack=seg(t, 0.2, 0.7))
    for i in range(5):
        u = clamp((t - 0.5 - i * 0.18) / 0.8)
        if u <= 0:
            continue
        a = i * 1.25
        x = mix(W / 2 + math.cos(a) * 520, W / 2 + 20 * math.cos(a), u)
        y = mix(900 + math.sin(a) * 620, 900 + 20 * math.sin(a), u)
        d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=REDC)
    k = seg(t, 1.4, 0.3)
    if k > 0:
        pill(d, W / 2, 1450, 'Lỗ hổng mới: không có trong bản vá', 40, fill=(220, 38, 38, int(235 * k)))
    return label(img)


@scene('ad_khoa_cu', 2.0)
def ad_khoa_cu(t, dur):
    """Ổ khóa cũ trên cánh cửa, tờ lịch lật qua bên cạnh mà ổ khóa vẫn vậy."""
    img, d = canvas((120, 83, 52))
    d.rectangle((140, 300, W - 140, H - 200), fill=(146, 100, 60))
    for x in (300, 540, 780):
        d.line((x, 300, x, H - 200), fill=(120, 83, 52), width=8)
    padlock(d, W / 2, 1000, 280, (161, 98, 7))
    for i in range(6):
        d.ellipse((W / 2 - 100 + i * 34, 1040 + (i % 2) * 40, W / 2 - 80 + i * 34, 1060 + (i % 2) * 40), fill=(120, 53, 15))
    p = int(t * 4)
    d.rounded_rectangle((W - 340, 420, W - 170, 610), 20, fill=(255, 255, 255))
    d.rounded_rectangle((W - 340, 420, W - 170, 470), 20, fill=(220, 38, 38))
    text(d, 'Tháng', W - 255, 446, 26, (255, 255, 255), 'ExtraBold')
    text(d, str(1 + p % 12), W - 255, 545, 70, INK, 'ExtraBold')
    return label(img)


@scene('ad_hoi_phien_ban', 2.6)
def ad_hoi_phien_ban(t, dur):
    """Thẻ cuối: điện thoại với dấu hỏi trên màn hình, vòng sáng tỏa ra."""
    img = Image.new('RGB', (W, H), (15, 23, 42))
    rings(img, W / 2, 880, t, (74, 222, 128))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((W / 2 - 200, 500, W / 2 + 200, 1300), 56, fill=(226, 232, 240))
    d.rounded_rectangle((W / 2 - 178, 524, W / 2 + 178, 1276), 40, fill=(255, 255, 255))
    text(d, '?', W / 2, 900, 240, (15, 23, 42), 'ExtraBold')
    return label(img)

# -*- coding: utf-8 -*-
"""Cảnh vẽ bằng code cho reel whatsapp-hau-luong-tu (30/12/2026). ĐỀ XUẤT: người viết không sửa thư mục dùng chung doc/canh/;
trên máy chủ chép tệp này thành doc/canh/whatsapp_hau_luong_tu.py (mockup.py exec mọi doc/canh/*.py trong không gian tên của nó).

Hai cảnh (tối đa 1-2 cảnh code mỗi reel):
  wa_chat_khoa  màn chat CHUNG (không chép WhatsApp: nền xám nhạt trơn, không hoa văn, bong bóng trắng và xám trung tính, không xanh lá,
                không thanh trên có tên, ảnh đại diện, nút gọi; không logo). Ổ khóa vẽ bằng code bật lên nổi trên bong bóng giữa,
                chữ nhỏ "đã mã hóa đầu cuối" (điều kiện 7, 8 của de-tai.md).
  wa_chep_tu    sơ đồ "ghi lại": lá thư có ổ khóa; một bản chép tách ra, bay theo đường chấm vào ngăn tủ lưu trữ; ngăn tủ đầy dần thư khóa;
                nhãn năm "Chép: 2026" và thẻ "Ngày mở: ?" chèn bằng code. Không người, không đầu lâu, không mã chạy (điều kiện 10).
Nền sáng (cổng độ sáng của check.py). Chữ trong dải y 420-1250 (phụ đề ở y ~1330-1490).
"""
WA_BG0, WA_BG1 = (241, 245, 249), (226, 232, 240)
WA_INK, WA_MUTE, WA_LINE = (15, 23, 42), (100, 116, 139), (203, 213, 225)
WA_TRANG, WA_XAM = (255, 255, 255), (226, 232, 240)
WA_KHOA, WA_VANG = (37, 99, 235), (245, 158, 11)


def _wa_nen():
    img = Image.new('RGB', (1, 256))
    for y in range(256):
        img.putpixel((0, y), mixc(WA_BG0, WA_BG1, y / 255))
    img = img.resize((W, H), Image.BILINEAR)
    return img, ImageDraw.Draw(img, 'RGBA')


def _wa_o_khoa(d, cx, cy, s, a=1.0, col=WA_KHOA):
    """Ổ khóa đơn giản: thân bo góc + quai cong + lỗ khóa. s = bề rộng thân."""
    if a <= 0:
        return
    al = int(255 * clamp(a))
    w, h = s, s * 0.78
    d.arc((cx - w * 0.32, cy - h * 0.95, cx + w * 0.32, cy - h * 0.05), 180, 360, fill=col + (al,), width=max(4, int(s * 0.12)))
    d.line((cx - w * 0.32, cy - h * 0.5, cx - w * 0.32, cy - h * 0.1), fill=col + (al,), width=max(4, int(s * 0.12)))
    d.line((cx + w * 0.32, cy - h * 0.5, cx + w * 0.32, cy - h * 0.1), fill=col + (al,), width=max(4, int(s * 0.12)))
    d.rounded_rectangle((cx - w / 2, cy - h * 0.15, cx + w / 2, cy + h * 0.75), int(s * 0.14), fill=col + (al,))
    r = s * 0.09
    d.ellipse((cx - r, cy + h * 0.12, cx + r, cy + h * 0.12 + 2 * r), fill=(255, 255, 255, al))
    d.rectangle((cx - r * 0.4, cy + h * 0.12 + r, cx + r * 0.4, cy + h * 0.5), fill=(255, 255, 255, al))


def _wa_bong(d, x0, y0, x1, y1, col, a=1.0, n=2):
    """Bong bóng chat trơn, chữ thay bằng vạch xám mờ (không chữ đọc được)."""
    al = int(255 * clamp(a))
    d.rounded_rectangle((x0 + 4, y0 + 6, x1 + 4, y1 + 6), 34, fill=(15, 23, 42, int(16 * clamp(a))))
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=col + (al,))
    for j in range(n):
        yy = y0 + 34 + j * 40
        xe = x1 - 40 - (j == n - 1) * (x1 - x0) * 0.3
        d.rounded_rectangle((x0 + 34, yy, xe, yy + 16), 8, fill=(148, 163, 184, int(150 * clamp(a))))


@scene('wa_chat_khoa', 3.0)
def wa_chat_khoa(t, dur):
    """Màn chat chung (bong bóng trung tính), ổ khóa vẽ bằng code bật lên nổi trên bong bóng giữa, chữ "đã mã hóa đầu cuối"."""
    img, d = _wa_nen()
    lift = 30 * ease(t / dur)                          # cả khung trôi lên nhẹ: không đứng yên
    rows = [(120, 640, WA_TRANG, 0), (380, 960, WA_XAM, 1), (120, 700, WA_TRANG, 2), (440, 960, WA_XAM, 3)]
    y = 470 - lift
    for x0, x1, col, i in rows:
        a = seg(t, 0.12 * i, 0.3)
        _wa_bong(d, x0, y + (1 - a) * 30, x1, y + 150 + (1 - a) * 30, col, a)
        y += 190
    k = seg(t, 0.7, 0.45)                              # ổ khóa bật lên trên bong bóng thứ hai
    if k > 0:
        pop = 1 + 0.18 * math.sin(clamp((t - 0.7) / 0.6) * math.pi)
        cx, cy = 670, 660 - lift
        rr = 120 * pop
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 255, 255, int(240 * k)), outline=WA_KHOA + (int(255 * k),), width=8)
        _wa_o_khoa(d, cx, cy + 6, 120 * pop * 0.8, k)
    c = seg(t, 1.2, 0.4)
    if c > 0:
        ph = (t % 1.6) / 1.6                           # vòng sáng tỏa nhẹ quanh ổ khóa
        rr = 130 + 90 * ph
        d.ellipse((670 - rr, 660 - lift - rr, 670 + rr, 660 - lift + rr), outline=WA_KHOA + (int(90 * (1 - ph) * c),), width=6)
        d.rounded_rectangle((W / 2 - 300, 1160 - lift, W / 2 + 300, 1250 - lift), 45, fill=(255, 255, 255, int(245 * c)),
                            outline=WA_LINE + (int(255 * c),), width=3)
        text(d, 'đã mã hóa đầu cuối', W / 2, 1205 - lift, 46, WA_INK + (int(255 * c),), 'ExtraBold')
    return img


def _wa_thu(d, cx, cy, s, a=1.0, khoa=True):
    """Phong bì trơn có ổ khóa nhỏ ở giữa nắp."""
    if a <= 0:
        return
    al = int(255 * clamp(a))
    w, h = s, s * 0.64
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(s * 0.05), fill=(255, 255, 255, al), outline=(148, 163, 184, al), width=4)
    d.line((cx - w / 2, cy - h / 2, cx, cy + h * 0.08, cx + w / 2, cy - h / 2), fill=(148, 163, 184, al), width=4)
    if khoa:
        _wa_o_khoa(d, cx, cy + h * 0.02, s * 0.22, a)


@scene('wa_chep_tu', 3.2)
def wa_chep_tu(t, dur):
    """Lá thư có ổ khóa; một bản chép tách ra bay theo đường chấm vào ngăn tủ; ngăn tủ đầy dần; nhãn "Chép: 2026", "Ngày mở: ?"."""
    img, d = _wa_nen()
    ax, ay = 300, 600                                  # lá thư gốc
    bx, by = 760, 1030                                 # miệng ngăn tủ
    # tủ lưu trữ: ba ngăn, ngăn giữa kéo ra
    d.rounded_rectangle((560, 760, 960, 1250), 18, fill=(148, 163, 184, 255), outline=(100, 116, 139, 255), width=4)
    for j, yy in enumerate((790, 950, 1110)):
        d.rounded_rectangle((585, yy, 935, yy + 130), 10, fill=(203, 213, 225, 255), outline=(100, 116, 139, 255), width=3)
        d.rounded_rectangle((720, yy + 52, 800, yy + 74), 8, fill=(100, 116, 139, 255))
    k_mo = seg(t, 0.2, 0.5)
    d.rounded_rectangle((585 - 70 * k_mo, 950 - 40 * k_mo, 935 + 0 * k_mo, 990), 10, fill=(226, 232, 240, 255), outline=(100, 116, 139, 255), width=3)
    # thư đã nằm trong ngăn: đầy dần
    n_trong = int(clamp((t - 0.9) / (dur - 1.2)) * 4)
    for i in range(n_trong + 1):
        _wa_thu(d, 645 + i * 60, 935, 110, 1.0, khoa=True)
    _wa_thu(d, ax, ay, 300, 1.0)                       # lá thư gốc luôn ở chỗ cũ
    # đường chấm
    for i in range(22):
        u = i / 21
        x = ax + (bx - ax) * u
        y = ay + (by - ay) * u - 240 * math.sin(math.pi * u)
        if seg(t, 0.15 + u * 0.4, 0.2) > 0:
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(148, 163, 184, 200))
    # bản chép bay (lặp hai lượt cho cảnh không đứng yên)
    for lan, t0 in enumerate((0.35, 1.6)):
        u = clamp((t - t0) / 0.9)
        if 0 < u < 1:
            ue = easeio(u)
            x = ax + (bx - ax) * ue
            y = ay + (by - ay) * ue - 240 * math.sin(math.pi * ue)
            _wa_thu(d, x, y, 300 - 160 * ue, 0.92)
            if lan == 0:
                d.rounded_rectangle((x - 90, y - 150 + 40 * ue, x + 90, y - 100 + 40 * ue), 25, fill=(255, 255, 255, int(230 * (1 - ue))))
                text(d, 'bản chép', x, y - 125 + 40 * ue, 34, WA_MUTE + (int(255 * (1 - ue)),), 'SemiBold')
    # nhãn năm và thẻ ngày mở (chèn bằng code)
    a1 = seg(t, 0.9, 0.35)
    if a1 > 0:
        d.rounded_rectangle((590, 690 - 20 * (1 - a1), 930, 760 - 20 * (1 - a1)), 30, fill=WA_INK + (int(240 * a1),))
        text(d, 'Chép: 2026', 760, 725 - 20 * (1 - a1), 44, (255, 255, 255, int(255 * a1)), 'ExtraBold')
    a2 = seg(t, 1.9, 0.35)
    if a2 > 0:
        pop = 1 + 0.12 * math.sin(clamp((t - 1.9) / 0.5) * math.pi)
        d.rounded_rectangle((110, 1110, 510, 1110 + 84 * pop), 38, fill=WA_VANG + (int(250 * a2),))
        text(d, 'Ngày mở: ?', 310, 1110 + 42 * pop, int(48 * pop), WA_INK + (int(255 * a2),), 'ExtraBold')
    return img

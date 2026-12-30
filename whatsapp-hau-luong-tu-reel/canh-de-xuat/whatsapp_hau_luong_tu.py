# -*- coding: utf-8 -*-
"""Cảnh vẽ bằng code cho reel whatsapp-hau-luong-tu (30/12/2026). ĐỀ XUẤT: người viết không sửa thư mục dùng chung doc/canh/;
trên máy chủ chép tệp này thành doc/canh/whatsapp_hau_luong_tu.py (mockup.py exec mọi doc/canh/*.py trong không gian tên của nó).

Hai cảnh (tối đa 1-2 cảnh code mỗi reel):
  wa_chat_khoa  màn chat CHUNG (không chép WhatsApp: nền xám nhạt trơn, không hoa văn, bong bóng trắng và xám trung tính, không xanh lá,
                không thanh trên có tên, ảnh đại diện, nút gọi; không logo). Ổ khóa vẽ bằng code bật lên nổi trên bong bóng giữa,
                chữ nhỏ "đã mã hóa đầu cuối" (điều kiện 7, 8 của de-tai.md).
  wa_chep_tu    sơ đồ "ghi lại": lá thư có ổ khóa; một bản chép tách ra, bay theo đường chấm vào ngăn tủ lưu trữ; ngăn tủ đầy dần thư khóa;
                nhãn năm "Chép: 2026" và thẻ "Ngày mở: ?" chèn bằng code. Không người, không đầu lâu, không mã chạy (điều kiện 10).
Nền sáng (cổng độ sáng của check.py). Hình và chữ trong dải y 540-1250: chữ to (head) của engine ở y 376 đến khoảng 470, phụ đề ở y ~1330-1490.
Sửa 30/12/2026 theo doi-chieu-truoc.md vòng 1 (gợi ý 3: nét vẽ wa_chep_tu) và theo khe ước mới (wa_chat_khoa 1,9 giây, wa_chep_tu 3,4 giây).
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


@scene('wa_chat_khoa', 1.9)
def wa_chat_khoa(t, dur):
    """Màn chat chung (bong bóng trung tính), ổ khóa vẽ bằng code bật lên nổi trên bong bóng giữa, chữ "đã mã hóa đầu cuối".
    Khe ước chỉ khoảng 1,5 giây (từ "tin nhắn đã mã hóa"), nên mọi thứ hiện trong 1,1 giây đầu.
    Bố cục bắt đầu từ y 540: chữ to (head) của engine nằm ở y 376 đến khoảng 470, không đè bong bóng."""
    img, d = _wa_nen()
    lift = 24 * ease(t / dur)                          # cả khung trôi lên nhẹ: không đứng yên
    rows = [(120, 640, WA_TRANG, 0), (380, 960, WA_XAM, 1), (120, 700, WA_TRANG, 2)]
    y = 560 - lift
    for x0, x1, col, i in rows:
        a = seg(t, 0.08 * i, 0.22)
        _wa_bong(d, x0, y + (1 - a) * 30, x1, y + 140 + (1 - a) * 30, col, a)
        y += 180
    cx, cy = 670, 810 - lift                           # tâm bong bóng thứ hai
    k = seg(t, 0.3, 0.3)                               # ổ khóa bật lên trên bong bóng thứ hai
    if k > 0:
        pop = 1 + 0.18 * math.sin(clamp((t - 0.3) / 0.45) * math.pi)
        rr = 110 * pop
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 255, 255, int(240 * k)), outline=WA_KHOA + (int(255 * k),), width=8)
        _wa_o_khoa(d, cx, cy + 6, 110 * pop * 0.8, k)
    c = seg(t, 0.6, 0.3)
    if c > 0:
        ph = (t % 1.2) / 1.2                           # vòng sáng tỏa nhẹ quanh ổ khóa
        rr = 120 + 80 * ph
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=WA_KHOA + (int(90 * (1 - ph) * c),), width=6)
        d.rounded_rectangle((W / 2 - 300, 1150 - lift, W / 2 + 300, 1240 - lift), 45, fill=(255, 255, 255, int(245 * c)),
                            outline=WA_LINE + (int(255 * c),), width=3)
        text(d, 'đã mã hóa đầu cuối', W / 2, 1195 - lift, 46, WA_INK + (int(255 * c),), 'ExtraBold')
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


@scene('wa_chep_tu', 3.4)
def wa_chep_tu(t, dur):
    """Lá thư có ổ khóa; một bản chép tách ra bay theo đường chấm vào ngăn tủ đang kéo ra; ngăn đầy dần; nhãn "Chép: 2026", "Ngày mở: ?".
    Khe ước khoảng 3 giây (từ "thư khóa kín vẫn có thể bị chép hôm nay").
    Bố cục (sửa nét vẽ theo doi-chieu-truoc.md vòng 1): mọi thứ nằm trong y 540 đến 1250 (chữ to của engine ở y 376 đến khoảng 470,
    phụ đề ở y khoảng 1330 đến 1490); đường chấm đi phía trên, dừng ở miệng ngăn đang kéo ra, không cắt qua nhãn hay mặt ngăn đóng;
    nhãn "Chép: 2026" ở dưới lá thư gốc bên trái; ngăn trên cùng kéo thẳng ra phía trước (to ra đều hai bên, hạ xuống), thư nằm trong
    lòng ngăn, bị mặt ngăn che nửa dưới; không thư nào tràn khỏi mép ngăn."""
    img, d = _wa_nen()
    ax, ay = 270, 700                                  # lá thư gốc (bên trái)
    # tủ lưu trữ bên phải: thân x 610-970, y 700-1250; ba ngăn
    d.rounded_rectangle((610, 700, 970, 1250), 18, fill=(148, 163, 184, 255), outline=(100, 116, 139, 255), width=4)
    for yy in (900, 1070):                             # hai ngăn dưới đóng
        d.rounded_rectangle((635, yy, 945, yy + 150), 10, fill=(203, 213, 225, 255), outline=(100, 116, 139, 255), width=3)
        d.rounded_rectangle((750, yy + 64, 830, yy + 86), 8, fill=(100, 116, 139, 255))
    k_mo = seg(t, 0.05, 0.4)                           # ngăn trên cùng kéo ra phía trước
    fx0, fx1 = 635 - 20 * k_mo, 945 + 20 * k_mo        # mặt ngăn to ra đều hai bên
    fy0 = 730 + 60 * k_mo                              # và hạ xuống (đi về phía người xem)
    d.polygon([(635, 730), (945, 730), (fx1, fy0), (fx0, fy0)], fill=(71, 85, 105, 255))   # lòng ngăn (tối)
    n_trong = 1 + sum(1 for t0 in (0.5, 1.6) if t > t0 + 0.9)   # thư đã nằm trong ngăn: 1, 2 rồi 3
    for i in range(n_trong):
        _wa_thu(d, 700 + i * 90, fy0 - 18, 84, 1.0, khoa=True)   # x 658 đến 922: trong lòng ngăn (615 đến 965)
    d.rounded_rectangle((fx0, fy0, fx1, fy0 + 150), 10, fill=(226, 232, 240, 255), outline=(100, 116, 139, 255), width=3)
    d.rounded_rectangle(((fx0 + fx1) / 2 - 40, fy0 + 64, (fx0 + fx1) / 2 + 40, fy0 + 86), 8, fill=(100, 116, 139, 255))
    _wa_thu(d, ax, ay, 260, 1.0)                       # lá thư gốc luôn ở chỗ cũ: chép không lấy mất thư
    # đường chấm: từ mép phải lá thư gốc, vòng lên (đỉnh y khoảng 580), dừng ở miệng ngăn đang mở (790, 760)
    sx, sy, ex, ey = 410, 690, 790, 760
    for i in range(20):
        u = i / 19
        x = sx + (ex - sx) * u
        y = sy + (ey - sy) * u - 140 * math.sin(math.pi * u)
        if seg(t, 0.15 + u * 0.35, 0.15) > 0:
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(148, 163, 184, 200))
    # nhãn năm (chèn bằng code), dưới lá thư gốc, không nằm trên đường chấm
    a1 = seg(t, 1.0, 0.3)
    if a1 > 0:
        d.rounded_rectangle((120, 830 + 20 * (1 - a1), 420, 900 + 20 * (1 - a1)), 35, fill=WA_INK + (int(240 * a1),))
        text(d, 'Chép: 2026', 270, 865 + 20 * (1 - a1), 44, (255, 255, 255, int(255 * a1)), 'ExtraBold')
    a2 = seg(t, 2.0, 0.3)
    if a2 > 0:
        pop = 1 + 0.12 * math.sin(clamp((t - 2.0) / 0.5) * math.pi)
        d.rounded_rectangle((70, 1100, 470, 1100 + 84 * pop), 38, fill=WA_VANG + (int(250 * a2),))
        text(d, 'Ngày mở: ?', 270, 1100 + 42 * pop, int(48 * pop), WA_INK + (int(255 * a2),), 'ExtraBold')
    # bản chép bay (hai lượt cho cảnh không đứng yên), nhỏ dần thành cỡ thư trong ngăn, rơi vào lòng ngăn
    for lan, t0 in enumerate((0.5, 1.6)):
        u = clamp((t - t0) / 0.9)
        if 0 < u < 1:
            ue = easeio(u)
            x = sx + (ex - sx) * ue
            y = sy + (ey - sy) * ue - 140 * math.sin(math.pi * ue)
            _wa_thu(d, x, y, 200 - 116 * ue, 0.92)
            if lan == 0 and ue < 0.6:                  # nhãn "bản chép" nằm DƯỚI bản chép, tắt trước khi lên đỉnh cung
                al = clamp(1 - ue / 0.6)
                d.rounded_rectangle((x - 90, y + 80, x + 90, y + 130), 25, fill=(255, 255, 255, int(230 * al)))
                text(d, 'bản chép', x, y + 105, 34, WA_MUTE + (int(255 * al),), 'SemiBold')
    return img

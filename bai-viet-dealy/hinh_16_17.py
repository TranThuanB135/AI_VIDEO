"""Hình minh họa cho bài và tin ngày 16/12 và 17/12/2026 (tự vẽ bằng Pillow).

Bộ nạp trong lam_anh.py tiêm sẵn: motif, font, wrap, wtext, draw_text, fit_font, MUTED, WHITE.
"""
import math
import random
from PIL import Image, ImageDraw


def _ct(d, cx, y, t, f, fill):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill)


def _phone(d, L, T, pw, ph, screen="#F3F4F6"):
    d.rounded_rectangle([L, T, L + pw, T + ph], radius=44, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([L + 16, T + 16, L + pw - 16, T + ph - 16], radius=32, fill=screen)
    d.rounded_rectangle([L + pw // 2 - 46, T + 28, L + pw // 2 + 46, T + 46], radius=9, fill="#111827")


def _hook(d, x, y, s, color="#D1D5DB", w=14):
    """Lưỡi câu: thân thẳng từ (x, y) xuống, cong chữ J, có ngạnh."""
    d.line([x, y, x, y + s], fill=color, width=w)
    r = s * 0.35
    d.arc([x - 2 * r, y + s - r, x, y + s + r], start=0, end=180, fill=color, width=w)
    tip = (x - 2 * r, y + s)
    d.polygon([(tip[0] - w / 2, tip[1] + 2), (tip[0] + w * 1.6, tip[1] - r * 0.7), (tip[0] + w / 2, tip[1] + 6)], fill=color)
    d.ellipse([x - w, y - 2 * w, x + w, y], outline=color, width=w // 2)


def _stamp(img, text, cx, cy, color="#E63946", size=72, angle=12):
    f = font("x", size)
    tw = int(ImageDraw.Draw(img).textlength(text, font=f))
    st = Image.new("RGBA", (tw + 80, size + 70), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([4, 4, tw + 76, size + 66], radius=18, outline=color, width=10, fill=(255, 255, 255, 235))
    sd.text((40, 22), text, font=f, fill=color)
    st = st.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), st)


def _fake_qr(d, L, T, size, seed):
    """Mã QR minh họa: ô ngẫu nhiên, chỉ 2 khối định vị, không quét được."""
    n = 21
    c = size / n
    rnd = random.Random(seed)
    d.rectangle([L - 16, T - 16, L + size + 16, T + size + 16], fill="#FFFFFF")
    finders = [(0, 0), (n - 7, 0)]

    def in_finder(r, k):
        return any(fr - 1 <= r <= fr + 7 and fc - 1 <= k <= fc + 7 for fc, fr in finders)
    for r in range(n):
        for k in range(n):
            if in_finder(r, k):
                continue
            if rnd.random() < 0.48:
                d.rectangle([L + k * c, T + r * c, L + (k + 1) * c, T + (r + 1) * c], fill="#111111")
    for fc, fr in finders:
        x, y = L + fc * c, T + fr * c
        d.rectangle([x, y, x + 7 * c, y + 7 * c], fill="#111111")
        d.rectangle([x + c, y + c, x + 6 * c, y + 6 * c], fill="#FFFFFF")
        d.rectangle([x + 2 * c, y + 2 * c, x + 5 * c, y + 5 * c], fill="#111111")


def _minh_hoa(d, x, y, anchor="l", text="ẢNH MINH HỌA"):
    """Nhãn nhỏ đỏ, đặt ở khung đầu của ảnh cảnh báo."""
    f = font("x", 26)
    tw = d.textlength(text, font=f)
    if anchor == "r":
        x = x - tw - 36
    d.rounded_rectangle([x, y, x + tw + 36, y + 48], radius=14, fill="#E63946")
    d.text((x + 18, y + 8), text, font=f, fill="#FFFFFF")


# ---------------- 16/12 ----------------

@motif("a_app_moc_cau")
def a_app_hook(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # biểu tượng app "AI Photo"
    s = 300
    L, T = x0 + 40, y0 + 10
    # lưỡi câu thò ra từ đáy app
    _hook(d, L + s // 2 + 50, T + s - 40, 150, color=acc, w=16)
    d.rounded_rectangle([L, T, L + s, T + s], radius=70, fill="#7C3AED")
    d.rounded_rectangle([L + 50, T + 60, L + s - 50, T + s - 90], radius=20, fill="#EDE9FE")
    d.polygon([(L + 60, T + s - 100), (L + 130, T + 130), (L + 185, T + s - 100)], fill="#7C3AED")
    d.polygon([(L + 150, T + s - 100), (L + 200, T + 160), (L + s - 60, T + s - 100)], fill="#A78BFA")
    d.ellipse([L + 175, T + 85, L + 215, T + 125], fill="#FBBF24")
    f = font("x", 40)
    _ct(d, L + s // 2, T + s - 78, "AI Photo", f, "#FFFFFF")
    # danh sách quyền app đòi
    gx = L + s + 70
    f = font("s", 30)
    T = T + 40
    d.text((gx, T - 30), "App xin quyền:", font=f, fill=MUTED)
    fb = font("x", 34)
    for i, t in enumerate(["Đọc tin nhắn", "Trợ năng", "Bộ nhớ"]):
        yy = T + 30 + i * 100
        d.rounded_rectangle([gx, yy, x1 - 10, yy + 78], radius=20, fill="#FFFFFF")
        cx, ccy = gx + 44, yy + 39
        d.ellipse([cx - 24, ccy - 24, cx + 24, ccy + 24], fill="#E63946")
        _ct(d, cx, ccy - 22, "!", font("x", 34), "#FFFFFF")
        d.text((gx + 86, yy + 18), t, font=fb, fill="#111827")
    _minh_hoa(d, x1 - 10, y0 - 10, "r")


@motif("a_toa_nha")
def a_building(img, d, box, acc):
    x0, y0, x1, y1 = box
    floors = 9
    bw = 330
    L = x0 + 40
    T, B = y0 + 10, y1 - 10
    fh = (B - T) / floors
    d.rectangle([L, T, L + bw, B], fill="#334155")
    hl = 7  # tầng 7 (đếm từ dưới lên)
    for i in range(floors):
        yy = B - (i + 1) * fh
        fl = i + 1
        if fl == hl:
            d.rectangle([L, yy, L + bw, yy + fh], fill="#475569")
        for k in range(4):
            wx = L + 24 + k * 78
            d.rectangle([wx, yy + fh * 0.25, wx + 52, yy + fh * 0.75], fill="#FDE68A" if fl == hl else "#1E293B")
        if fl == hl:
            px, py = L + 24 + 2 * 78 + 26, yy + fh / 2
            d.rounded_rectangle([px - 16, py - 26, px + 16, py + 26], radius=6, fill="#111827")
            d.rectangle([px - 11, py - 20, px + 11, py + 18], fill="#3B82F6")
        d.text((L + bw + 14, yy + fh * 0.2), str(fl), font=font("s", 24), fill=MUTED if fl != hl else acc)
    # bong bóng "Tầng 7?"
    yy = B - hl * fh
    bx = L + bw + 70
    d.rounded_rectangle([bx, yy - 30, bx + 230, yy + 70], radius=30, fill="#FFFFFF")
    d.polygon([(bx, yy + 10), (bx - 30, yy + 30), (bx + 10, yy + 40)], fill="#FFFFFF")
    _ct(d, bx + 115, yy - 12, "Tầng 7?", font("x", 46), "#111827")
    # đồng hồ phong vũ biểu
    gcx, gcy, r = x1 - 140, B - 150, 130
    d.ellipse([gcx - r, gcy - r, gcx + r, gcy + r], fill="#F8FAFC", outline=acc, width=10)
    for a in range(200, 341, 20):
        rad = math.radians(a)
        d.line([gcx + (r - 30) * math.cos(rad), gcy + (r - 30) * math.sin(rad),
                gcx + (r - 12) * math.cos(rad), gcy + (r - 12) * math.sin(rad)], fill="#334155", width=5)
    rad = math.radians(235)
    d.line([gcx, gcy, gcx + (r - 40) * math.cos(rad), gcy + (r - 40) * math.sin(rad)], fill="#E63946", width=10)
    d.ellipse([gcx - 14, gcy - 14, gcx + 14, gcy + 14], fill="#334155")
    _ct(d, gcx, gcy + 30, "áp suất", font("s", 28), "#334155")


@motif("a_qr_tem")
def a_qr(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # giá đỡ mã QR trên quầy
    sw, sh = 340, 440
    L, T = x0 + 40, cy - sh // 2
    d.rounded_rectangle([L, T, L + sw, T + sh], radius=26, fill="#F59E0B")
    _ct(d, L + sw // 2, T + 18, "QUÉT ĐỂ TRẢ", font("x", 32), "#111827")
    _fake_qr(d, L + 50, T + 90, 240, seed=7)
    # mã QR khác bị đặt chồng lệch góc
    q = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    qd = ImageDraw.Draw(q)
    _fake_qr(qd, 30, 30, 240, seed=99)
    q = q.rotate(-9, expand=True, resample=Image.BICUBIC)
    sh_ = Image.new("RGBA", q.size, (0, 0, 0, 0))
    sh_.paste((0, 0, 0, 110), (0, 0), q)
    img.paste(sh_, (L + 120, T + 150), sh_)
    img.paste(q, (L + 105, T + 135), q)
    # điện thoại: màn hình chuyển tiền
    pw, ph = 330, 470
    PL, PT = x1 - pw - 70, cy - ph // 2
    _phone(d, PL, PT, pw, ph, screen="#FFFFFF")
    f = font("s", 26)
    d.text((PL + 46, PT + 80), "Chuyển tiền", font=font("x", 32), fill="#111827")
    d.text((PL + 46, PT + 132), "Người nhận", font=f, fill="#6B7280")
    d.rounded_rectangle([PL + 40, PT + 186, PL + pw - 40, PT + 246], radius=14, fill="#FEE2E2")
    _ct(d, PL + pw // 2, PT + 196, "NGUYEN VAN ?", font("x", 30), "#B91C1C")
    d.text((PL + 46, PT + 274), "Số tiền", font=f, fill="#6B7280")
    d.text((PL + 46, PT + 306), "350.000 đ", font=font("x", 34), fill="#111827")
    d.rounded_rectangle([PL + 40, PT + ph - 110, PL + pw - 40, PT + ph - 50], radius=30, fill="#9CA3AF")
    _ct(d, PL + pw // 2, PT + ph - 98, "Xác nhận", font("x", 30), "#FFFFFF")
    # kính lúp soi tên người nhận
    d.rounded_rectangle([PL + 26, PT + 172, PL + pw - 26, PT + 260], radius=24, outline=acc, width=10)
    d.line([PL + pw - 40, PT + 255, PL + pw + 50, PT + 345], fill="#E5E7EB", width=24)
    _minh_hoa(d, x1 - 10, y0, "r")


@motif("a_noi_com")
def a_rice(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx = x0 + 300
    B = y1 - 30
    # nồi ngoài (mặt cắt)
    oL, oR, oT = cx - 230, cx + 230, y0 + 90
    d.rounded_rectangle([oL, oT, oR, B], radius=40, fill="#E5E7EB")
    d.rounded_rectangle([oL + 20, oT + 20, oR - 20, B - 20], radius=28, fill="#93C5FD")
    # nắp
    d.rounded_rectangle([oL - 20, oT - 50, oR + 20, oT + 4], radius=26, fill="#F3F4F6")
    d.rounded_rectangle([cx - 50, oT - 90, cx + 50, oT - 46], radius=18, fill="#D1D5DB")
    # nồi trong chứa gạo
    iL, iR, iT, iB = cx - 140, cx + 140, oT + 40, B - 80
    d.rectangle([iL, iT, iR, iB], fill="#9CA3AF")
    d.rectangle([iL + 14, iT + 50, iR - 14, iB - 14], fill="#FFFBEB")
    rnd = random.Random(3)
    for _ in range(70):
        gx = rnd.randint(iL + 26, iR - 40)
        gy = rnd.randint(iT + 60, iB - 40)
        d.ellipse([gx, gy, gx + 16, gy + 9], fill="#E7DCC0")
    # bọt nước sôi
    for bx, by in ((oL + 50, B - 120), (oR - 70, B - 160), (oL + 60, oT + 120), (oR - 55, oT + 90)):
        d.ellipse([bx, by, bx + 22, by + 22], outline="#FFFFFF", width=4)
    # công tắc lưỡng kim dưới đáy
    d.rectangle([cx - 90, B + 4, cx + 90, B + 22], fill="#EF4444")
    # nhãn
    f = font("s", 30)
    gx = oR + 60
    items = [("Nồi trong: gạo", iT + 120, (iR, iT + 140)),
             ("Nồi ngoài: nước", B - 150, (oR - 20, B - 130)),
             ("Nước cạn, nóng quá 100°C", B - 40, (cx + 90, B + 12)),
             ("→ công tắc tự ngắt", B, None)]
    for t, ty, pt in items:
        d.text((gx, ty), t, font=f, fill=WHITE if pt else acc)
        if pt:
            d.line([gx - 12, ty + 18, pt[0] + 6, pt[1]], fill=acc, width=4)
    _ct(d, gx + 170, y0 + 10, "1955", font("x", 110), acc)


def _press_body(d, L, B):
    d.rectangle([L + 20, B - 60, L + 60, B], fill="#1F2937")
    d.rectangle([L + 420, B - 60, L + 460, B], fill="#1F2937")
    d.rectangle([L, B - 200, L + 480, B - 60], fill="#4B5563")
    d.rectangle([L, B - 200, L + 480, B - 180], fill="#6B7280")
    # bánh đà có nan hoa
    wx, wy, R = L + 110, B - 290, 120
    d.ellipse([wx - R, wy - R, wx + R, wy + R], outline="#9CA3AF", width=18)
    for a in range(0, 360, 45):
        rad = math.radians(a)
        d.line([wx, wy, wx + (R - 10) * math.cos(rad), wy + (R - 10) * math.sin(rad)], fill="#9CA3AF", width=8)
    d.ellipse([wx - 20, wy - 20, wx + 20, wy + 20], fill="#D1D5DB")
    # các trục lăn mực nằm ngang
    for k, col in enumerate(("#06B6D4", "#EC4899", "#FACC15")):
        ry = B - 380 + k * 60
        d.rounded_rectangle([L + 250, ry, L + 470, ry + 44], radius=22, fill="#374151", outline=col, width=6)
    d.rectangle([L + 250, B - 380, L + 262, B - 200], fill="#1F2937")
    # tờ giấy in ra: màu lệch, mép gợn
    sx, sy = L + 320, B - 170
    d.rectangle([sx, sy, sx + 260, sy + 130], fill="#FFFFFF")
    for k, col in enumerate(("#06B6D4", "#EC4899", "#FACC15")):
        off = k * 12
        d.ellipse([sx + 30 + off, sy + 20 + off // 2, sx + 120 + off, sy + 100 + off // 2], outline=col, width=9)
        d.rectangle([sx + 160 + off, sy + 30 - off // 3, sx + 230 + off, sy + 56 - off // 3], fill=col)
    pts = [(sx + i * 26, sy + 130 + (12 if i % 2 else 0)) for i in range(11)]
    d.line(pts, fill="#FFFFFF", width=8)


@motif("a_may_in_tuyet")
def a_press(img, d, box, acc, an=False):
    x0, y0, x1, y1 = box
    L, B = x0 + 30, y1 - 20
    if an:
        # bản đố: giấu máy in để không lộ đáp án
        cx, cy, r = L + 240, (y0 + y1) // 2, min(200, (y1 - y0) // 2 - 10)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#FFFFFF", outline=acc, width=12)
        f = font("x", int(r * 1.5))
        _ct(d, cx, cy - r * 0.95, "?", f, "#4C1D95")
    if not an:
        _press_body(d, L, B)
    # bông tuyết
    fx, fy, R = x1 - 150, y0 + 170, 120
    for a in range(0, 360, 60):
        rad = math.radians(a)
        ex, ey = fx + R * math.cos(rad), fy + R * math.sin(rad)
        d.line([fx, fy, ex, ey], fill="#BAE6FD", width=14)
        for t in (0.55,):
            mx, my = fx + R * t * math.cos(rad), fy + R * t * math.sin(rad)
            for da in (-40, 40):
                r2 = math.radians(a + da)
                d.line([mx, my, mx + 45 * math.cos(r2), my + 45 * math.sin(r2)], fill="#BAE6FD", width=10)
    d.ellipse([fx - 18, fy - 18, fx + 18, fy + 18], fill="#BAE6FD")
    _ct(d, fx, fy + R + 30, "1902", font("x", 64), acc)


@motif("a_5g")
def a_5g(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    # sóng
    for k, r in enumerate((230, 310, 390)):
        for side in (-1, 1):
            a0, a1 = (150, 210) if side < 0 else (-30, 30)
            d.arc([cx - r, cy - 40 - r, cx + r, cy - 40 + r], a0, a1, fill=acc if k == 0 else "#60A5FA", width=18)
    f = font("x", 260)
    _ct(d, cx, cy - 40 - 175, "5G", f, WHITE)
    # huy hiệu hạng 8
    bw = 420
    d.rounded_rectangle([cx - bw // 2, y1 - 150, cx + bw // 2, y1 - 30], radius=60, fill=acc)
    _ct(d, cx, y1 - 140, "HẠNG 8", font("x", 84), "#0B1630")


@motif("a_tv_day")
def a_tv(img, d, box, acc, day=False):
    x0, y0, x1, y1 = box
    # TV cổ
    tw, th = 460, 380
    L, T = x0 + 20, y0 + 40
    d.rounded_rectangle([L, T, L + tw, T + th], radius=36, fill="#8B5E34")
    d.rounded_rectangle([L + 34, T + 34, L + tw - 130, T + th - 34], radius=50, fill="#1F2937")
    d.rounded_rectangle([L + 54, T + 54, L + tw - 150, T + th - 54], radius=40, fill="#4B5563")
    for k in range(2):
        d.ellipse([L + tw - 100, T + 70 + k * 110, L + tw - 40, T + 130 + k * 110], fill="#D6B98C", outline="#5C3B1E", width=4)
    d.rectangle([L + 60, T + th, L + 90, T + th + 70], fill="#5C3B1E")
    d.rectangle([L + tw - 90, T + th, L + tw - 60, T + th + 70], fill="#5C3B1E")
    d.line([L + tw // 2 - 20, T, L + tw // 2 - 120, T - 30], fill="#9CA3AF", width=6)
    d.line([L + tw // 2 + 20, T, L + tw // 2 + 120, T - 30], fill="#9CA3AF", width=6)
    # điều khiển
    rw, rh = 120, 220
    RL, RT = x1 - rw - 60, y1 - rh - 30
    d.rounded_rectangle([RL, RT, RL + rw, RT + rh], radius=24, fill="#E5E7EB", outline="#111827", width=5)
    for k in range(2):
        d.ellipse([RL + 30, RT + 40 + k * 80, RL + 90, RT + 100 + k * 80], fill="#111827")
    if day:
        pts = []
        sx, sy = L + tw - 60, T + th - 20
        ex, ey = RL + rw // 2, RT
        for i in range(41):
            t = i / 40
            px = sx + (ex - sx) * t
            py = sy + (ey - sy) * t + 140 * math.sin(t * math.pi) + 50 * math.sin(t * math.pi * 4)
            pts.append((px, py))
        d.line(pts, fill="#111827", width=14, joint="curve")
        d.line(pts, fill=acc, width=8, joint="curve")
    else:
        qx, qy = (L + tw + RL) // 2 + 30, (T + th // 2 + RT) // 2 + 40
        _ct(d, qx, qy - 110, "?", font("x", 200), acc)


@motif("a_evn_otp")
def a_evn(img, d, box, acc, dau=False):
    x0, y0, x1, y1 = box
    pw, ph = 420, (y1 - y0) - 10
    L, T = x1 - pw - 30, y0
    _phone(d, L, T, pw, ph)
    d.text((L + 46, T + 80), "EVN CSKH", font=font("x", 30), fill="#111827")
    by = T + 140
    fb = font("s", 28)
    lines = ["Ma OTP cua ban la", "48xxxx. Xac thuc", "tai link:"]
    bh = len(lines) * 38 + 120
    d.rounded_rectangle([L + 36, by, L + pw - 36, by + bh], radius=22, fill="#E5E7EB")
    yy = by + 16
    for ln in lines:
        d.text((L + 60, yy), ln, font=fb, fill="#111827")
        yy += 38
    lt = "http://evn-xxxx..."
    d.text((L + 60, yy + 24), lt, font=fb, fill="#2563EB")
    lw = d.textlength(lt, font=fb)
    d.ellipse([L + 40, yy + 4, L + 80 + lw, yy + 82], outline="#E63946", width=8)
    # bóng đèn
    bx, bcy, r = x0 + 170, y0 + 230, 130
    d.ellipse([bx - r, bcy - r, bx + r, bcy + r], fill="#FDE047")
    d.polygon([(bx - 70, bcy + 90), (bx + 70, bcy + 90), (bx + 55, bcy + 170), (bx - 55, bcy + 170)], fill="#FDE047")
    for k in range(3):
        d.rounded_rectangle([bx - 60, bcy + 175 + k * 34, bx + 60, bcy + 200 + k * 34], radius=10, fill="#9CA3AF")
    d.line([bx - 40, bcy + 20, bx - 15, bcy - 30, bx + 15, bcy + 20, bx + 40, bcy - 30], fill="#CA8A04", width=8)
    for a in (200, 240, 280, 320, 340):
        rad = math.radians(a)
        d.line([bx + (r + 20) * math.cos(rad), bcy + (r + 20) * math.sin(rad),
                bx + (r + 60) * math.cos(rad), bcy + (r + 60) * math.sin(rad)], fill="#FDE047", width=10)
    if dau:
        _stamp(img, "GIẢ", L + pw // 2 + 20, T + ph - 170, size=110, angle=12)
    _minh_hoa(d, x0 + 20, y1 - 60)


# ---------------- 17/12 ----------------

@motif("a_ve_xe_gia")
def a_ticket(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = 760, 360
    L, T = cx - w // 2, cy - h // 2
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    td = ImageDraw.Draw(t)
    td.rounded_rectangle([0, 0, w, h], radius=30, fill="#FFF7ED")
    td.rectangle([0, 0, w, 90], fill="#F97316")
    td.rounded_rectangle([0, 0, w, 90], radius=30, fill="#F97316")
    td.rectangle([0, 50, w, 90], fill="#F97316")
    td.text((40, 18), "VÉ XE TẾT", font=font("x", 52), fill="#FFFFFF")
    sx = w - 220
    for yy in range(100, h - 10, 28):
        td.line([sx, yy, sx, yy + 14], fill="#FDBA74", width=5)
    td.text((40, 120), "Chuyến về quê", font=font("s", 34), fill="#7C2D12")
    td.text((40, 175), "Ghế: 01   Giờ: 06:00", font=font("s", 34), fill="#7C2D12")
    td.text((40, 250), "GIÁ RẺ!", font=font("x", 64), fill="#DC2626")
    # biểu tượng xe khách
    bx, by = sx + 40, 150
    td.rounded_rectangle([bx, by, bx + 140, by + 90], radius=16, fill="#F97316")
    td.rectangle([bx + 14, by + 14, bx + 126, by + 46], fill="#FFF7ED")
    for wx in (bx + 30, bx + 110):
        td.ellipse([wx - 18, by + 76, wx + 18, by + 112], fill="#1F2937")
    for side in (0, w):
        td.ellipse([side - 26, h // 2 - 26, side + 26, h // 2 + 26], fill=(0, 0, 0, 0))
    t = t.rotate(-4, expand=True, resample=Image.BICUBIC)
    img.paste(t, (cx - t.width // 2, cy - t.height // 2), t)
    _stamp(img, "GIẢ", cx + 150, cy + 40, size=120, angle=14)
    _minh_hoa(d, x0 + 20, y0 + 10)


@motif("a_cuc_gach")
def a_brick(img, d, box, acc):
    x0, y0, x1, y1 = box
    B = y1 - 40
    # điện thoại "cục gạch"
    bw, bh = 170, 380
    L = x0 + 190
    T = B - bh
    d.rounded_rectangle([L + bw // 2 - 14, T - 120, L + bw // 2 + 14, T + 10], radius=12, fill="#4B5563")
    d.rounded_rectangle([L, T, L + bw, B], radius=26, fill="#D6D3D1", outline="#57534E", width=6)
    d.rectangle([L + 30, T + 40, L + bw - 30, T + 80], fill="#1F2937")
    for r in range(4):
        for k in range(3):
            bx = L + 26 + k * 42
            by_ = T + 120 + r * 50
            d.rounded_rectangle([bx, by_, bx + 32, by_ + 34], radius=8, fill="#57534E")
    # smartphone mỏng
    sw, sh = 150, 300
    SL = L + bw + 100
    d.rounded_rectangle([SL, B - sh, SL + sw, B], radius=28, fill="#111827", outline="#E5E7EB", width=5)
    d.rounded_rectangle([SL + 12, B - sh + 12, SL + sw - 12, B - 12], radius=20, fill="#3B82F6")
    f = font("x", 40)
    _ct(d, L + bw // 2, B + 6, "1973", f, acc)
    _ct(d, SL + sw // 2, B + 6, "nay", f, MUTED)
    d.text((x0, T + 150), "~1,1 kg", font=font("x", 34), fill=WHITE)
    # bóng thoại gọi đối thủ
    gx = SL + sw + 50
    d.rounded_rectangle([gx, y0 + 30, x1 - 10, y0 + 230], radius=30, fill="#FFFFFF")
    d.polygon([(gx + 40, y0 + 228), (gx + 10, y0 + 300), (gx + 100, y0 + 228)], fill="#FFFFFF")
    fb = font("x", 30)
    d.text((gx + 26, y0 + 60), "Joel, Marty đây.", font=fb, fill="#111827")
    d.text((gx + 26, y0 + 120), "Gọi từ di động!", font=fb, fill="#B45309")


@motif("a_hop_hang_chuong")
def a_parcel(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2 + 20
    # hộp hàng
    s = 320
    L, T = x0 + 30, cy - s // 2 + 20
    d.polygon([(L, T), (L + s, T), (L + s + 60, T - 60), (L + 60, T - 60)], fill="#D6A05B")
    d.polygon([(L + s, T), (L + s + 60, T - 60), (L + s + 60, T + s - 60), (L + s, T + s)], fill="#A9743A")
    d.rectangle([L, T, L + s, T + s], fill="#C68A47")
    d.rectangle([L + s // 2 - 25, T, L + s // 2 + 25, T + s], fill="#E5C38F")
    d.rounded_rectangle([L + 40, T + 110, L + s - 40, T + 220], radius=14, fill="#FFFFFF")
    _ct(d, L + s // 2, T + 125, "LỖI?", font("x", 72), "#DC2626")
    # điện thoại đổ chuông
    pw, ph = 300, 470
    PL, PT = x1 - pw - 40, y0 + 10
    _phone(d, PL, PT, pw, ph, screen="#0F172A")
    _ct(d, PL + pw // 2, PT + 90, "Cuộc gọi đến", font("s", 26), "#94A3B8")
    _ct(d, PL + pw // 2, PT + 135, "\"Nhân viên sàn\"", font("x", 30), "#FFFFFF")
    _ct(d, PL + pw // 2, PT + 185, "Hoàn tiền đơn hàng", font("s", 24), "#FCA5A5")
    for k, col in ((-1, "#EF4444"), (1, "#22C55E")):
        bx = PL + pw // 2 + k * 70
        d.ellipse([bx - 40, PT + ph - 130, bx + 40, PT + ph - 50], fill=col)
    for r in (60, 95):
        d.arc([PL - r, PT + 40 - r, PL + r, PT + 40 + r], 200, 250, fill=acc, width=10)
        d.arc([PL + pw - r, PT + 40 - r, PL + pw + r, PT + 40 + r], 290, 340, fill=acc, width=10)
    _minh_hoa(d, x0 + 20, y0 + 10)


@motif("a_to_rao_vat")
def a_poster(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2 - 90
    w, h = 470, (y1 - y0) - 20
    L, T = cx - w // 2, y0 + 10
    d.rectangle([L, T, L + w, T + h], fill="#FEF9C3")
    d.ellipse([cx - 14, T + 12, cx + 14, T + 40], fill="#DC2626")
    _ct(d, cx, T + 50, "TUYỂN GẤP", font("x", 66), "#B91C1C")
    _ct(d, cx, T + 130, "LƯƠNG CAO", font("x", 66), "#111827")
    f = font("s", 32)
    for i, t in enumerate(["Việc nhẹ, tại nhà", "Không cần kinh nghiệm", "Nhận tiền ngay"]):
        d.text((L + 50, T + 230 + i * 52), "• " + t, font=f, fill="#374151")
    # tua giấy xé dưới
    for k in range(6):
        tx = L + 20 + k * 75
        d.rectangle([tx, T + h - 70, tx + 55, T + h], outline="#CA8A04", width=3)
    # lưỡi câu móc đồng xu
    hx = L + w + 130
    d.line([hx, y0, hx, y0 + 120], fill="#D1D5DB", width=5)
    _hook(d, hx, y0 + 120, 170, color="#E5E7EB", w=14)
    ccx, ccy, r = hx - 60, y0 + 380, 70
    d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill="#FACC15", outline="#CA8A04", width=8)
    _ct(d, ccx, ccy - 44, "đ", font("x", 70), "#92400E")
    _minh_hoa(d, x1 - 10, y1 - 40, "r")


@motif("a_walkman")
def a_walkman(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # thân máy
    w, h = 300, 420
    L, T = x0 + 60, cy - h // 2
    d.rounded_rectangle([L, T, L + w, T + h], radius=26, fill="#60A5FA", outline="#1E3A8A", width=6)
    d.rounded_rectangle([L + 30, T + 40, L + w - 30, T + 220], radius=14, fill="#1E293B")
    d.rounded_rectangle([L + 50, T + 70, L + w - 50, T + 190], radius=10, fill="#F8FAFC")
    for k in (-1, 1):
        ex = L + w // 2 + k * 60
        d.ellipse([ex - 32, T + 98, ex + 32, T + 162], fill="#1E293B")
        d.ellipse([ex - 12, T + 118, ex + 12, T + 142], fill="#F8FAFC")
    for k in range(4):
        d.rounded_rectangle([L + 30 + k * 62, T + 250, L + 80 + k * 62, T + 290], radius=8, fill="#E5E7EB")
    # micro nhỏ
    mx, my = L + w // 2, T + 360
    d.ellipse([mx - 30, my - 30, mx + 30, my + 30], fill="#1E293B")
    for dx in (-12, 0, 12):
        for dy in (-12, 0, 12):
            d.ellipse([mx + dx - 3, my + dy - 3, mx + dx + 3, my + dy + 3], fill="#94A3B8")
    d.line([mx + 40, my, L + w + 60, my + 40], fill=acc, width=5)
    d.text((L + w + 70, my + 20), "micro", font=font("x", 40), fill=acc)
    # một bộ tai nghe + một bộ "?" vẽ nét đứt
    def headphones(hx, hy, solid):
        col = "#F97316" if solid else "#94A3B8"
        R = 85
        if solid:
            d.arc([hx - R, hy - R, hx + R, hy + R], 180, 360, fill=col, width=16)
            for k in (-1, 1):
                d.rounded_rectangle([hx + k * R - 28, hy - 16, hx + k * R + 28, hy + 76], radius=22, fill=col)
        else:
            for a in range(180, 360, 18):
                d.arc([hx - R, hy - R, hx + R, hy + R], a, a + 10, fill=col, width=10)
            for k in (-1, 1):
                d.rounded_rectangle([hx + k * R - 28, hy - 16, hx + k * R + 28, hy + 76], radius=22, outline=col, width=6)
            _ct(d, hx, hy - 50, "?", font("x", 100), acc)
    h1x, h1y = L + w + 170, y0 + 130
    h2x, h2y = x1 - 120, y0 + 130
    headphones(h1x, h1y, True)
    headphones(h2x, h2y, False)
    d.line([L + w, T + 60, h1x - 85, h1y + 76], fill="#F97316", width=5)


@motif("a_thanh_dia_chi")
def a_addr(img, d, box, acc):
    x0, y0, x1, y1 = box
    # giấy tờ mờ phía sau
    for k in range(3):
        px = x0 + 80 + k * 50
        py = y0 + 230 + k * 30
        d.rectangle([px, py, px + 520, py + 380], fill=(40 + k * 12, 40 + k * 12, 40 + k * 12))
        for r in range(6):
            d.line([px + 40, py + 60 + r * 50, px + 460, py + 60 + r * 50], fill="#555555", width=6)
    # thanh địa chỉ
    T = y0 + 40
    d.rounded_rectangle([x0, T, x1, T + 140], radius=70, fill="#F3F4F6")
    lx, ly = x0 + 60, T + 70
    d.rounded_rectangle([lx - 18, ly - 6, lx + 18, ly + 26], radius=6, fill="#6B7280")
    d.arc([lx - 13, ly - 30, lx + 13, ly + 4], 180, 360, fill="#6B7280", width=6)
    f = font("x", 56)
    t1, t2 = "https://www.", "gdt.gov.vn"
    tx = x0 + 110
    d.text((tx, T + 36), t1, font=f, fill="#6B7280")
    hx = tx + d.textlength(t1, font=f) + 16
    hw = d.textlength(t2, font=f)
    d.rounded_rectangle([hx - 10, T + 26, hx + hw + 10, T + 114], radius=16, fill="#22C55E")
    d.text((hx, T + 36), t2, font=f, fill="#FFFFFF")
    # danh sách không xin
    fb = font("x", 44)
    yy = y0 + 280
    for t in ["OTP", "Mật khẩu", "Số tài khoản"]:
        bx = x1 - 440
        d.rounded_rectangle([bx, yy, x1 - 20, yy + 90], radius=22, fill="#FFFFFF")
        d.text((bx + 30, yy + 18), t, font=fb, fill="#111827")
        cx_, cy_ = x1 - 70, yy + 45
        d.line([cx_ - 20, cy_ - 20, cx_ + 20, cy_ + 20], fill="#E63946", width=10)
        d.line([cx_ - 20, cy_ + 20, cx_ + 20, cy_ - 20], fill="#E63946", width=10)
        yy += 115


@motif("a_fanpage_soi")
def a_fanpage(img, d, box, acc, dap_an=False):
    x0, y0, x1, y1 = box
    L, R = x0 + 40, x1 - 40
    T, B = y0, y1 - 10
    d.rounded_rectangle([L, T, R, B], radius=30, fill="#FFFFFF")
    # ảnh bìa: homestay cách điệu
    d.rounded_rectangle([L, T, R, T + 220], radius=30, fill="#BFDBFE")
    d.rectangle([L, T + 190, R, T + 220], fill="#BFDBFE")
    hx = R - 220
    d.polygon([(hx - 110, T + 110), (hx, T + 40), (hx + 110, T + 110)], fill="#B45309")
    d.rectangle([hx - 85, T + 110, hx + 85, T + 210], fill="#FEF3C7")
    d.rectangle([hx - 20, T + 150, hx + 20, T + 210], fill="#92400E")
    d.ellipse([L + 50, T + 150, L + 190, T + 290], fill="#2563EB", outline="#FFFFFF", width=8)
    d.text((L + 210, T + 236), "Homestay Tết", font=font("x", 40), fill="#111827")
    rows = [("12.000 lượt thích", False), ("Giới thiệu", False),
            ("Tính minh bạch của trang" if dap_an else "? ? ? ? ?", True)]
    yy = T + 320
    for t, key in rows:
        hi = key and dap_an
        d.rounded_rectangle([L + 30, yy, R - 30, yy + 80], radius=18, fill="#DCFCE7" if hi else "#F3F4F6",
                            outline="#16A34A" if hi else None, width=4)
        d.text((L + 60, yy + 18), t, font=font("x" if key else "s", 34), fill="#065F46" if hi else "#374151")
        yy += 100
    # kính lúp
    mx, my, r = R - 150, yy - 70, 80
    d.ellipse([mx - r, my - r, mx + r, my + r], outline="#111827", width=14)
    d.line([mx + 56, my + 56, mx + 130, my + 130], fill="#111827", width=24)
    _minh_hoa(d, x1 - 60, y0 + 20, "r")

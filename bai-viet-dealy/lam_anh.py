"""Dựng ảnh bài viết (1080x1350) và tin (1080x1920) cho trang Dealy.

Chạy:  python lam_anh.py tuan-15-20-12/15-12/anh.json
Mỗi file anh.json là danh sách thẻ; ảnh PNG ghi cạnh file json.
Hình minh họa (motif) vẽ bằng Pillow, không dùng ảnh của người khác.
Thêm motif mới: viết hàm trong file hinh_*.py cùng thư mục, gắn @motif("ten").
"""
import glob, importlib.util, json, math, os, re, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")

def font(weight, size):
    name = {"x": "Inter-ExtraBold.ttf", "s": "Inter-SemiBold.ttf", "r": "Inter-Regular.ttf"}[weight]
    return ImageFont.truetype(os.path.join(FONTS, name), size)

THEMES = {  # nền trên, nền dưới, màu nhấn
    "xanh":  ("#0B1630", "#16295A", "#FFC83D"),
    "do":    ("#2A0B12", "#5A1424", "#FFD166"),
    "tim":   ("#1B0F3A", "#3A1F78", "#7CF0C8"),
    "xanhla":("#062A22", "#0E4A3B", "#FFE066"),
    "cam":   ("#2B1506", "#5C2E0C", "#FFB347"),
    "den":   ("#0A0A0A", "#1E1E1E", "#FF8A1F"),
}
WHITE, MUTED = "#FFFFFF", "#C9D3E8"
MOTIFS = {}

def motif(name):
    def reg(fn):
        MOTIFS[name] = fn
        return fn
    return reg

def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def gradient(w, h, top, bot):
    a, b = hexrgb(top), hexrgb(bot)
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return img

def tokens(text):
    """'Chữ [[nhấn]]. thường' -> [[(đoạn, có_nhấn), ...] mỗi từ]; dấu câu dính liền không cách."""
    words, prev_space = [], True
    for part in re.split(r"(\[\[.*?\]\])", text):
        hl = part.startswith("[[")
        part = part[2:-2] if hl else part
        if not part: continue
        glue = words and not prev_space and not part[0].isspace()
        prev_space = part[-1].isspace()
        for i, w in enumerate(part.split()):
            if i == 0 and glue: words[-1].append((w, hl))
            else: words.append([(w, hl)])
    return words

def wtext(word): return "".join(t for t, _ in word)

def wrap(d, text, f, maxw):
    lines, cur = [], []
    for w in tokens(text):
        trial = " ".join(wtext(x) for x in cur + [w])
        if cur and d.textlength(trial, font=f) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur: lines.append(cur)
    return lines

def draw_text(d, text, f, x, y, maxw, color, accent, gap=1.18, align="left", W=1080):
    lh = int(f.size * gap)
    for line in wrap(d, text, f, maxw):
        full = " ".join(wtext(w) for w in line)
        lx = x if align == "left" else (W - d.textlength(full, font=f)) / 2
        for i, word in enumerate(line):
            for j, (t, hl) in enumerate(word):
                s = t + (" " if i < len(line) - 1 and j == len(word) - 1 else "")
                d.text((lx, y), s, font=f, fill=accent if hl else color)
                lx += d.textlength(s, font=f)
        y += lh
    return y

def fit_font(d, text, weight, size, maxw, maxlines, minsize=40):
    while size > minsize:
        f = font(weight, size)
        if len(wrap(d, text, f, maxw)) <= maxlines: return f
        size -= 4
    return font(weight, minsize)

def pill(d, x, y, text, f, fg, bg, padx=26, pady=12):
    w = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + w + 2 * padx, y + f.size + 2 * pady], radius=(f.size + 2 * pady) // 2, fill=bg)
    d.text((x + padx, y + pady - 2), text, font=f, fill=fg)
    return x + w + 2 * padx

def render(card, outdir):
    story = card.get("loai") == "tin"
    W, H = 1080, 1920 if story else 1350
    top, bot, acc = THEMES[card.get("mau", "xanh")]
    acc = card.get("nhan", acc)
    img = gradient(W, H, top, bot)
    d = ImageDraw.Draw(img)
    M = 70
    y = 300 if story else 64
    if card.get("nhan_de"):
        pill(d, M, y, card["nhan_de"].upper(), font("x", 30), top, acc)
    y += 90
    box_h = card.get("cao_hinh", 620 if story else 520)
    if card.get("motif"):
        MOTIFS[card["motif"]](img, d, (M, y, W - M, y + box_h), acc, **card.get("tham_so", {}))
        y += box_h + 40
    f = fit_font(d, card["tieu_de"], "x", card.get("co_chu", 80), W - 2 * M, card.get("so_dong", 4))
    y = draw_text(d, card["tieu_de"], f, M, y, W - 2 * M, WHITE, acc)
    if card.get("phu"):
        y += 18
        y = draw_text(d, card["phu"], font("s", 38), M, y, W - 2 * M, MUTED, acc, gap=1.3)
    if card.get("lua_chon"):
        y += 30
        fo = font("x", 40)
        for opt in card["lua_chon"]:
            d.rounded_rectangle([M, y, W - M, y + 86], radius=24, outline=acc, width=4)
            d.text((M + 30, y + 20), opt, font=fo, fill=WHITE)
            y += 106
    bottom = H - (330 if story else 70)
    fs = font("s", 26)
    d.text((M, bottom), "DEALY", font=font("x", 34), fill=acc)
    if card.get("nguon"):
        t = "Nguồn: " + card["nguon"]
        d.text((W - M - d.textlength(t, font=fs), bottom + 6), t, font=fs, fill=MUTED)
    path = os.path.join(outdir, card["file"])
    img.save(path, optimize=True)
    return path, y, bottom

# ---------- motif dùng chung ----------
@motif("lich")
def m_lich(img, d, box, acc, ngay="31", thang="THÁNG 12", ghi=""):
    x0, y0, x1, y1 = box
    cw, ch = 420, 420
    cx = (x0 + x1) // 2
    L, T = cx - cw // 2, y0 + (y1 - y0 - ch) // 2
    d.rounded_rectangle([L, T, L + cw, T + ch], radius=36, fill="#FFFFFF")
    d.rounded_rectangle([L, T, L + cw, T + 120], radius=36, fill="#E63946")
    d.rectangle([L, T + 80, L + cw, T + 120], fill="#E63946")
    f = font("x", 52); d.text((cx - d.textlength(thang, font=f) / 2, T + 30), thang, font=f, fill="#FFFFFF")
    f = font("x", 210); tw = d.textlength(ngay, font=f)
    d.text((cx - tw / 2, T + 140), ngay, font=f, fill="#111827")
    d.ellipse([cx - 175, T + 140, cx + 175, T + 410], outline="#E63946", width=12)
    for dx in (-110, 110):
        d.rounded_rectangle([cx + dx - 14, T - 30, cx + dx + 14, T + 40], radius=12, fill="#9CA3AF")
    if ghi:
        f = font("x", 44); d.text((L + cw + 40, T + 180), ghi, font=f, fill=acc)

@motif("dien_thoai_tin_nhan")
def m_phone_sms(img, d, box, acc, tin="Thuê bao sẽ bị khóa sau 2 giờ", gach=True, nguoi_gui="+84 xxx"):
    x0, y0, x1, y1 = box
    pw, ph = 330, (y1 - y0) - 10
    L, T = (x0 + x1) // 2 - pw // 2, y0
    d.rounded_rectangle([L, T, L + pw, T + ph], radius=48, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([L + 18, T + 18, L + pw - 18, T + ph - 18], radius=34, fill="#F3F4F6")
    d.rounded_rectangle([L + pw // 2 - 50, T + 30, L + pw // 2 + 50, T + 50], radius=10, fill="#111827")
    f = font("s", 22); d.text((L + 44, T + 80), nguoi_gui, font=f, fill="#6B7280")
    by = T + 130
    fb = font("s", 28)
    lines = wrap(d, tin, fb, pw - 110)
    bh = len(lines) * 36 + 36
    d.rounded_rectangle([L + 36, by, L + pw - 36, by + bh], radius=22, fill="#E5E7EB")
    yy = by + 16
    for ln in lines:
        d.text((L + 56, yy), " ".join(wtext(w) for w in ln), font=fb, fill="#111827"); yy += 36
    if gach:
        st = Image.new("RGBA", (420, 130), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([4, 4, 416, 126], radius=20, outline="#E63946", width=10, fill=(255, 255, 255, 235))
        fs = font("x", 64); t = "LỪA ĐẢO"
        sd.text((210 - sd.textlength(t, font=fs) / 2, 26), t, font=fs, fill="#E63946")
        st = st.rotate(14, expand=True, resample=Image.BICUBIC)
        img.paste(st, (L + pw - 170, T + ph - 300), st)

@motif("luoi_diem_anh")
def m_pixel(img, d, box, acc, mau="#FFD43B", ghi="12 x 12 = 144 ô"):
    pat = ["....XXXX....", "..XX....XX..", ".X........X.", ".X..X..X..X.",
           "X...X..X...X", "X..........X", "X..........X", "X.X......X.X",
           "X..XXXXXX..X", ".X........X.", "..XX....XX..", "....XXXX...."]
    x0, y0, x1, y1 = box
    n = 12; cell = min((x1 - x0) - 260, (y1 - y0)) // n
    L = x0 + 10; T = y0 + ((y1 - y0) - cell * n) // 2
    for r in range(n):
        xs = [c for c in range(n) if pat[r][c] == "X"]
        for c in range(n):
            inside = xs and min(xs) <= c <= max(xs)
            fill = "#111827" if pat[r][c] == "X" else (mau if inside else None)
            box_ = [L + c * cell, T + r * cell, L + (c + 1) * cell - 3, T + (r + 1) * cell - 3]
            if fill: d.rectangle(box_, fill=fill)
            else: d.rectangle(box_, outline="#3A4A7A", width=2)
    gx = L + cell * n + 40
    f = font("x", 64); d.text((gx, T + cell * n // 2 - 90), "12 x 12", font=f, fill=acc)
    f = font("s", 40); d.text((gx, T + cell * n // 2), "= 144 ô", font=f, fill=WHITE)

@motif("keo_lo_vi_song")
def m_candy(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # thanh kẹo
    L, T = x0 + 20, cy - 120
    d.rounded_rectangle([L, T, L + 260, T + 170], radius=18, fill="#6B3E26")
    for i in range(1, 4):
        d.line([L + i * 65, T, L + i * 65, T + 170], fill="#4A2A19", width=6)
    d.line([L, T + 85, L + 260, T + 85], fill="#4A2A19", width=6)
    for dx, h in ((40, 120), (110, 80), (190, 150)):
        d.rounded_rectangle([L + dx, T + 150, L + dx + 34, T + 150 + h], radius=17, fill="#6B3E26")
    # mũi tên
    ax = L + 300
    d.line([ax, cy, ax + 120, cy], fill=acc, width=16)
    d.polygon([(ax + 120, cy - 34), (ax + 170, cy), (ax + 120, cy + 34)], fill=acc)
    # lò vi sóng
    R = x1 - 20; ML = R - 400
    d.rounded_rectangle([ML, cy - 160, R, cy + 160], radius=26, fill="#E5E7EB")
    d.rounded_rectangle([ML + 30, cy - 120, R - 120, cy + 120], radius=16, fill="#1F2937")
    d.rounded_rectangle([ML + 50, cy - 100, R - 140, cy + 100], radius=12, fill="#374151")
    for k in range(3):
        d.ellipse([R - 90, cy - 110 + k * 80, R - 40, cy - 60 + k * 80], fill="#9CA3AF")

@motif("thung_va_dien_thoai")
def m_crate(img, d, box, acc):
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    # thùng hàng (nhập khẩu) có dấu X
    L = x0 + 60; s = 300
    d.rectangle([L, cy - s // 2, L + s, cy + s // 2], fill="#C08A4B", outline="#8B5E2B", width=8)
    d.line([L, cy - s // 2 + 60, L + s, cy - s // 2 + 60], fill="#8B5E2B", width=8)
    f = font("x", 34); d.text((L + 40, cy - s // 2 + 12), "NHẬP KHẨU", font=f, fill="#3B2A14")
    d.line([L - 20, cy - s // 2 - 20, L + s + 20, cy + s // 2 + 20], fill="#E63946", width=24)
    d.line([L - 20, cy + s // 2 + 20, L + s + 20, cy - s // 2 - 20], fill="#E63946", width=24)
    # điện thoại đang dùng có dấu tích
    R = x1 - 120; pw, ph = 200, 360
    d.rounded_rectangle([R - pw, cy - ph // 2, R, cy + ph // 2], radius=32, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([R - pw + 16, cy - ph // 2 + 16, R - 16, cy + ph // 2 - 16], radius=22, fill="#1F6FEB")
    cx = R + 20; ccy = cy + ph // 2 - 20
    d.ellipse([cx - 70, ccy - 70, cx + 70, ccy + 70], fill="#22C55E")
    d.line([cx - 36, ccy, cx - 8, ccy + 30, cx + 40, ccy - 30], fill="#FFFFFF", width=18, joint="curve")
    f = font("x", 34); d.text((R - pw - 10, cy + ph // 2 + 24), "ĐANG DÙNG", font=f, fill=acc)

@motif("hop_cam")
def m_box(img, d, box, acc):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = 520, 380
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], radius=30, fill="#FF7A00")
    for k in (-1, 1):
        yy = cy + k * 110
        d.rectangle([cx - w // 2, yy - 22, cx + w // 2, yy + 22], fill="#F5F5F5")
        for i in range(0, w, 60):
            d.polygon([(cx - w // 2 + i, yy - 22), (cx - w // 2 + i + 30, yy - 22), (cx - w // 2 + i, yy + 22)], fill="#E63946")
    f = font("x", 64); t = "HỘP ĐEN"
    d.text((cx - d.textlength(t, font=f) / 2, cy - 38), t, font=f, fill="#111111")

@motif("khien_dien_thoai")
def m_shield(img, d, box, acc, chu="Kiểm tra số này"):
    x0, y0, x1, y1 = box
    pw, ph = 330, (y1 - y0) - 10
    L, T = (x0 + x1) // 2 - pw // 2, y0
    d.rounded_rectangle([L, T, L + pw, T + ph], radius=48, fill="#111827", outline="#E5E7EB", width=6)
    d.rounded_rectangle([L + 18, T + 18, L + pw - 18, T + ph - 18], radius=34, fill="#ECFDF5")
    cx = L + pw // 2; sy = T + 120
    d.polygon([(cx, sy), (cx + 110, sy + 40), (cx + 100, sy + 170), (cx, sy + 250), (cx - 100, sy + 170), (cx - 110, sy + 40)], fill="#16A34A")
    d.line([cx - 45, sy + 125, cx - 10, sy + 160, cx + 55, sy + 90], fill="#FFFFFF", width=20, joint="curve")
    f = font("s", 28); d.rounded_rectangle([L + 40, sy + 300, L + pw - 40, sy + 370], radius=20, fill="#FFFFFF", outline="#16A34A", width=3)
    d.text((cx - d.textlength(chu, font=f) / 2, sy + 318), chu, font=f, fill="#065F46")

@motif("so_tay_buom")
def m_moth(img, d, box, acc):
    x0, y0, x1, y1 = box
    L, T, R, B = x0 + 20, y0, x1 - 20, y1
    d.rounded_rectangle([L, T, R, B], radius=16, fill="#F5ECD7")
    for yy in range(T + 60, B - 20, 56):
        d.line([L + 30, yy, R - 30, yy], fill="#D9C9A3", width=3)
    d.line([L + 90, T, L + 90, B], fill="#E8A0A0", width=3)
    cx, cy = (L + R) // 2, T + (B - T) // 2 - 40
    for sx in (-1, 1):
        d.ellipse([cx + sx * 10 - (150 if sx < 0 else 0), cy - 90, cx + sx * 10 + (0 if sx < 0 else 150), cy + 30], fill="#8B7355")
        d.ellipse([cx + sx * 10 - (110 if sx < 0 else 0), cy + 10, cx + sx * 10 + (0 if sx < 0 else 110), cy + 100], fill="#6F5B42")
    d.ellipse([cx - 14, cy - 80, cx + 14, cy + 110], fill="#3E3226")
    d.rectangle([cx - 200, cy - 20, cx - 120, cy + 20], fill="#E8E2C8")
    d.rectangle([cx + 120, cy - 20, cx + 200, cy + 20], fill="#E8E2C8")
    f = font("s", 32)
    t = "first actual case of bug being found"
    d.text((cx - d.textlength(t, font=f) / 2, cy + 140), t, font=f, fill="#3E3226")

@motif("so_lon")
def m_bignum(img, d, box, acc, so="?", nhan=""):
    x0, y0, x1, y1 = box
    f = fit_font(d, so, "x", 300, x1 - x0, 1, 80)
    tw = d.textlength(so, font=f)
    d.text(((x0 + x1) / 2 - tw / 2, y0 + (y1 - y0) / 2 - f.size * 0.7), so, font=f, fill=acc)
    if nhan:
        f2 = font("s", 40); d.text(((x0 + x1) / 2 - d.textlength(nhan, font=f2) / 2, y1 - 60), nhan, font=f2, fill=MUTED)

def load_plugins():
    for p in sorted(glob.glob(os.path.join(HERE, "hinh_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(spec)
        mod.__dict__.update(motif=motif, font=font, wrap=wrap, wtext=wtext, draw_text=draw_text, fit_font=fit_font, MUTED=MUTED, WHITE=WHITE)
        spec.loader.exec_module(mod)

if __name__ == "__main__":
    load_plugins()
    for spec_path in sys.argv[1:]:
        cards = json.load(open(spec_path, encoding="utf-8"))
        outdir = os.path.dirname(os.path.abspath(spec_path))
        for c in cards:
            path, y, bottom = render(c, outdir)
            warn = "  !! CHỮ CHẠM CHÂN TRANG" if y > bottom - 20 else ""
            print(os.path.relpath(path, HERE), warn)

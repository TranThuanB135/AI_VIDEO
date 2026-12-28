# -*- coding: utf-8 -*-
"""Đồ họa CHỒNG LÊN clip AI (chủ chê 21/12/2026: "video chả thể hiện việc ăn khớp với nội dung gì cả", "chi tiết trên máy tính không có,
chỗ này máy tính phải rõ ràng"). Clip AI để người xem biết đang nói chuyện gì; con số, so sánh, mốc thời gian, sơ đồ thì VẼ BẰNG CODE
(chữ AI vẽ không đọc được) rồi chồng lên clip.

Khai trong tai-nguyen.json, khóa cấp cao "phu":
  {"tep": "v_dinh.mp4",                                   # tệp ra, đặt ở assets/phu/
   "nen": {"tep": "g_tram.mp4", "nguon": "gemini", "tu": 1.2},   # video AI làm nền (cắt khung bỏ logo Gemini, tối và nhòe nhẹ)
   "canh": "thanh",                                       # cảnh đồ họa: thanh | moc | hai_cot | ve_tinh
   "cat": ["v_dinh0", "v_dinh1", "v_dinh2"],              # các hình (khóa trong "muc") nối liền nhau lấy từ tệp này, theo thứ tự
   "tham_so": {...}}                                      # riêng từng cảnh, xem các hàm cảnh bên dưới
Mỗi hình trong "cat" là một mục "muc" có "nguon": ["gemini","phu"] và "video": {"tep": "v_dinh.mp4", ...}. Chạy
  python phu_hinh.py <chu-de> [thu-muc-lam-viec]
đọc timeline.json (đã có giọng) để biết mỗi hình bắt đầu lúc nào, dựng tệp assets/phu/<tep> đúng độ dài, rồi GHI LẠI tu/den của các hình
trong "cat" (liền nhau, đúng khe). Đồ họa chạy từ khung đầu của hình đầu tiên; chữ chỉ lấy câu đã kiểm ở research.md.
Vùng an toàn: chữ trong dải y 420-1230 (phụ đề reel.js ở y ~1330-1490, tiêu đề beat ở trên cùng).
"""
import io
import json
import math
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mockup                                    # font(), text(), W, H, FPS (chỉ dùng phần vẽ chữ)

W, H, FPS = 1080, 1920, 24
INK, MUTE = (15, 23, 42), (148, 163, 184)
CARD = (10, 16, 30, 238)
AMBER, BLUE, GREEN, RED, GREY = (251, 191, 36), (56, 189, 248), (74, 222, 128), (248, 113, 113), (100, 116, 139)
GEMINI_CAT = (0.07, 0.0, 0.93, 0.86)

clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda x: 1 - (1 - clamp(x)) ** 3
font = mockup.font


def tx(d, s, x, y, size, col, weight='SemiBold', anchor='mm'):
    d.text((x, y), s, font=font(size, weight), fill=col, anchor=anchor)


def khung(title, sub='', t=0.0, y0=410, y1=1250):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, 'RGBA')
    k = ease(t / 0.35)
    off = int((1 - k) * 40)
    d.rounded_rectangle((48, y0 + off, W - 48, y1 + off), 40, fill=CARD[:3] + (int(CARD[3] * k),),
                        outline=(71, 85, 105, int(255 * k)), width=3)
    if k >= 1:                                      # vệt sáng mờ quét chậm qua thẻ: thẻ không đứng yên hoàn toàn (máy quét đứng hình, và mắt thấy hình còn sống)
        ph = (t % 2.6) / 2.6
        yy = y0 + 30 + ph * (y1 - y0 - 60 - 260)
        lop = Image.new('RGBA', (W, H), (0, 0, 0, 0))            # vẽ riêng một lớp rồi trộn: ImageDraw trên RGBA GHI ĐÈ điểm ảnh (làm thủng thẻ), không trộn
        dl = ImageDraw.Draw(lop, 'RGBA')
        for j in range(26):
            dl.rectangle((70, yy + j * 10, W - 70, yy + j * 10 + 10), fill=(255, 255, 255, int(24 * math.sin(math.pi * (j + 0.5) / 26) ** 2)))
        img.alpha_composite(lop)
    if title:
        tx(d, title, W / 2, y0 + 84 + off, 58, (255, 255, 255, int(255 * k)), 'ExtraBold')
    if sub:
        tx(d, sub, W / 2, y0 + 150 + off, 36, MUTE + (int(255 * k),), 'SemiBold')
    return img, d, off


def pill(d, cx, cy, s, size, col, fg=INK):
    f = font(size, 'ExtraBold')
    w = f.getlength(s) + 70
    d.rounded_rectangle((cx - w / 2, cy - size * 0.95, cx + w / 2, cy + size * 0.95), size, fill=col + (255,))
    d.text((cx, cy), s, font=f, fill=fg + (255,), anchor='mm')


# ── cảnh: thanh so sánh ───────────────────────────────────────────────────────────────────────────────────────────

def canh_thanh(t, ev, p):
    """p: tieu_de, phu, dong=[{nhan, gia_tri, frac, frac2?, mau}], huy_hieu, huy_hieu_cut (chỉ số hình bật huy hiệu), ghi_chu,
    y1 (đáy thẻ, mặc định 1250: hạ xuống cho thẻ thấp, để lộ cảnh AI phía dưới), co_gia_tri (cỡ số lớn bên phải, mặc định 54)."""
    img, d, off = khung(p.get('tieu_de', ''), p.get('phu', ''), t, y1=p.get('y1', 1250))
    rows = p['dong']
    top = 650 + off
    gap = min(235, 470 / max(1, len(rows)))
    x0, x1 = 100, W - 100
    for i, r in enumerate(rows):
        t0 = ev[r['hien_cut']] if r.get('hien_cut') is not None and r['hien_cut'] < len(ev) else 0.25 + 0.45 * i
        a = ease((t - t0) / 0.4)
        if a <= 0:
            continue
        y = top + i * gap
        col = tuple(r.get('mau', BLUE))
        tx(d, r['nhan'], x0, y, 56, (255, 255, 255, int(255 * a)), 'ExtraBold', 'lm')
        by = y + 62
        d.rounded_rectangle((x0, by, x1, by + 78), 39, fill=(30, 41, 59, int(255 * a)))
        g = ease((t - t0 - 0.1) / 0.9)
        wfull = (x1 - x0)
        w2 = max(0.0, wfull * r.get('frac2', r['frac']) * g)
        w1 = max(0.0, wfull * r['frac'] * g)
        if r.get('frac2') and w2 > w1:
            d.rounded_rectangle((x0, by, x0 + max(78, w2), by + 78), 39, fill=col + (110,))
        d.rounded_rectangle((x0, by, x0 + max(78, w1), by + 78), 39, fill=col + (255,))
        tx(d, r['gia_tri'], x1, y, p.get('co_gia_tri', 54), col + (int(255 * a),), 'ExtraBold', 'rm')
    hh = p.get('huy_hieu')
    if hh:
        ci = p.get('huy_hieu_cut', 0)
        tt = t - (ev[ci] if ci < len(ev) else 0)
        a = ease(tt / 0.35)
        if a > 0:
            pop = 1 + 0.12 * math.sin(clamp(tt / 0.5) * math.pi)
            sz = int((78 if len(rows) < 3 else 58) * pop)
            pill(d, W / 2, top + len(rows) * gap + (40 if len(rows) < 3 else 74), hh, sz, AMBER)
    if p.get('ghi_chu'):
        gc = p.get('ghi_chu_cut')                      # ghi chú hiện từ hình ghi_chu_cut, tắt khi sang hình ghi_chu_het
        g0 = ev[gc] if gc is not None and gc < len(ev) else 0.0
        gh = p.get('ghi_chu_het')
        g1 = ev[gh] if gh is not None and gh < len(ev) else 1e9
        ag = ease((t - g0) / 0.4) if t < g1 else 0.0
        if ag > 0:
            tx(d, p['ghi_chu'], W / 2, 1210 + off, 34, MUTE + (int(255 * ag),), 'SemiBold')
    return img


# ── cảnh: dòng mốc thời gian ─────────────────────────────────────────────────────────────────────────────────────

def canh_moc(t, ev, p):
    """p: tieu_de, phu, moc=[{ngay, noi_dung, mau}], hien_cut=[chỉ số hình lúc mốc i hiện], huy_hieu, huy_hieu_cut, y1 (đáy thẻ, mặc định 1250)."""
    img, d, off = khung(p.get('tieu_de', ''), p.get('phu', ''), t, y1=p.get('y1', 1250))
    ms = p['moc']
    hc = p.get('hien_cut') or list(range(len(ms)))
    top = 690 + off
    gap = min(215, 480 / max(1, len(ms)))
    lx = 190
    d.line((lx, top, lx, top + gap * (len(ms) - 1)), fill=(51, 65, 85, 255), width=8)
    for i, m in enumerate(ms):
        t0 = ev[hc[i]] if hc[i] < len(ev) else 0
        a = ease((t - t0) / 0.4)
        if a <= 0:
            continue
        y = top + i * gap
        col = tuple(m.get('mau', AMBER))
        r = 26 + 8 * math.sin(clamp((t - t0) / 0.5) * math.pi)
        d.ellipse((lx - r, y - r, lx + r, y + r), fill=col + (255,))
        tx(d, m['ngay'], lx + 70, y - 30, 66, col + (int(255 * a),), 'ExtraBold', 'lm')
        for j, ln in enumerate(m['noi_dung'].split('\n')):
            tx(d, ln, lx + 70, y + 30 + 46 * j, 42, (255, 255, 255, int(235 * a)), 'SemiBold', 'lm')
    hh = p.get('huy_hieu')                          # điều không phải một mốc thời gian thì để riêng thành huy hiệu dưới đường mốc
    if hh:
        ci = p.get('huy_hieu_cut', 0)
        tt = t - (ev[ci] if ci < len(ev) else 0)
        a = ease(tt / 0.35)
        if a > 0:
            pop = 1 + 0.12 * math.sin(clamp(tt / 0.5) * math.pi)
            pill(d, W / 2, top + gap * len(ms) - 10, hh, int(54 * pop), AMBER)
    return img


# ── cảnh: hai cột ─────────────────────────────────────────────────────────────────────────────────────────────────

def canh_hai_cot(t, ev, p):
    """p: tieu_de, cot=[{tieu, dong=[...], mau}] (2 cột), hien_cut=[chỉ số hình lúc cột i hiện]."""
    img, d, off = khung(p.get('tieu_de', ''), p.get('phu', ''), t)
    hc = p.get('hien_cut') or [0, 1]
    cw = (W - 96 - 60) / 2
    for i, c in enumerate(p['cot']):
        t0 = ev[hc[i]] if hc[i] < len(ev) else 0
        a = ease((t - t0) / 0.45)
        if a <= 0:
            continue
        x = 48 + 20 + i * (cw + 20)
        y = 600 + off + int((1 - a) * 30)
        col = tuple(c.get('mau', AMBER))
        d.rounded_rectangle((x, y, x + cw, y + 560), 28, fill=(23, 32, 51, int(255 * a)), outline=col + (int(255 * a),), width=5)
        tx(d, c['tieu'], x + cw / 2, y + 66, 50, col + (int(255 * a),), 'ExtraBold')
        for j, ln in enumerate(c['dong']):
            tx(d, ln, x + cw / 2, y + 160 + 64 * j, 40, (255, 255, 255, int(240 * a)), 'SemiBold')
    return img


# ── cảnh: vệ tinh và người dùng ──────────────────────────────────────────────────────────────────────────────────

def _ve_tinh_hinh(d, cx, cy, a):
    col = (226, 232, 240, int(255 * a))
    d.rounded_rectangle((cx - 40, cy - 34, cx + 40, cy + 34), 10, fill=col)
    for s in (-1, 1):
        for k in range(2):
            x = cx + s * (60 + k * 62)
            d.rectangle((min(x, x + s * 56), cy - 28, max(x, x + s * 56), cy + 28), fill=(56, 189, 248, int(255 * a)), outline=(14, 116, 144, int(255 * a)), width=3)
    d.line((cx, cy - 34, cx, cy - 66), fill=col, width=5)
    d.ellipse((cx - 8, cy - 76, cx + 8, cy - 60), fill=(250, 204, 21, int(255 * a)))


def canh_ve_tinh(t, ev, p):
    """p: tieu_de, nhan_tong, nhan_chia, nhan_khong (chữ phủ định ở người dùng thứ nhất), hien_cut=[tia, chia, khong]."""
    img, d, off = khung(p.get('tieu_de', ''), p.get('phu', ''), t)
    hc = p.get('hien_cut') or [0, 1, 2]
    cx, cy = W / 2, 640 + off
    a0 = ease((t - 0.2) / 0.5)
    n = 8
    ux = [110 + i * (W - 220) / (n - 1) for i in range(n)]
    uy = 1010 + off
    t_tia = ev[hc[0]] if hc[0] < len(ev) else 0
    for i, x in enumerate(ux):                                   # tia xuống từng nhà
        a = ease((t - t_tia - 0.08 * i) / 0.35)
        if a > 0:
            d.polygon([(cx - 6, cy + 40), (cx + 6, cy + 40), (x + 18, uy - 30 * a), (x - 18, uy - 30 * a)], fill=(56, 189, 248, int(70 * a)))
    _ve_tinh_hinh(d, cx, cy, a0)
    for i, x in enumerate(ux):                                   # người dùng: ngôi nhà đơn giản
        a = ease((t - 0.4 - 0.05 * i) / 0.3)
        if a <= 0:
            continue
        c = (148, 163, 184, int(255 * a))
        d.polygon([(x - 28, uy), (x - 28, uy - 30), (x, uy - 56), (x + 28, uy - 30), (x + 28, uy)], fill=c)
    d.rounded_rectangle((W / 2 - 200, cy + 130, W / 2 + 200, cy + 230), 40, fill=(10, 16, 30, int(235 * a0)))
    tx(d, p['nhan_tong'], W / 2, cy + 180, 72, AMBER + (int(255 * a0),), 'ExtraBold')
    t_chia = ev[hc[1]] if hc[1] < len(ev) else 0
    a1 = ease((t - t_chia) / 0.4)
    if a1 > 0:
        tx(d, p['nhan_chia'], W / 2, 1180 + off, 40, (255, 255, 255, int(255 * a1)), 'SemiBold')
    t_k = ev[hc[2]] if hc[2] < len(ev) else 0
    a2 = ease((t - t_k) / 0.4)
    if a2 > 0:
        x = ux[0]
        d.line((x - 44, uy - 70, x + 44, uy + 14), fill=RED + (int(255 * a2),), width=10)
        d.line((x - 44, uy + 14, x + 44, uy - 70), fill=RED + (int(255 * a2),), width=10)
        pill(d, W / 2, 1100 + off, p['nhan_khong'], 46, RED, (255, 255, 255))
    return img


def canh_chu(t, ev, p):
    """p: tieu_de, phu, dong=[{text, mau?, co?, hien_cut}] (chữ lớn hiện lần lượt), huy_hieu, huy_hieu_cut, y1 (đáy thẻ, mặc định 1250)."""
    img, d, off = khung(p.get('tieu_de', ''), p.get('phu', ''), t, y1=p.get('y1', 1250))
    y = 690 + off
    for r in p['dong']:
        hc = r.get('hien_cut', 0)
        a = ease((t - (ev[hc] if hc < len(ev) else 0)) / 0.4)
        co = r.get('co', 62)
        if a > 0:
            col = tuple(r.get('mau', (255, 255, 255)))
            tx(d, r['text'], W / 2, y + int((1 - a) * 24), co, col + (int(255 * a),), 'ExtraBold')
        y += int(co * 1.7)
    hh = p.get('huy_hieu')
    if hh:
        ci = p.get('huy_hieu_cut', 0)
        tt = t - (ev[ci] if ci < len(ev) else 0)
        a = ease(tt / 0.35)
        if a > 0:
            pop = 1 + 0.12 * math.sin(clamp(tt / 0.5) * math.pi)
            pill(d, W / 2, 1195 + off, hh, int(54 * pop), AMBER)
    return img


# ── cảnh: chip phụ rất nhỏ cạnh chip chính trong điện thoại (hình vẽ minh họa, không phải hình chip thật) ───────

def canh_chip_phu(t, ev, p):
    """p: tieu_de, phu, nhan_chinh, nhan_phu, huy_hieu (hiện từ hình thứ 2), y1. Điện thoại vẽ nét, chip chính to, chip phụ bé sáng lên."""
    img, d, off = khung(p.get('tieu_de', ''), p.get('phu', ''), t, y1=p.get('y1', 1250))
    cx, top = W // 2, 615 + off
    d.rounded_rectangle((cx - 170, top, cx + 170, top + 500), 52, outline=(148, 163, 184, 255), width=9)
    d.rounded_rectangle((cx - 50, top + 22, cx + 50, top + 44), 11, fill=(51, 65, 85, 255))
    d.rounded_rectangle((cx - 105, top + 90, cx + 105, top + 290), 24, fill=(51, 65, 85, 255), outline=(100, 116, 139, 255), width=4)
    tx(d, p.get('nhan_chinh', 'chip chính'), cx, top + 190, 36, (226, 232, 240, 255), 'SemiBold')
    a = ease((t - 0.45) / 0.45)
    if a > 0:
        k = 1 + 0.16 * math.sin(t * 5.2)                      # chip phụ đập nhẹ để mắt bám vào và thẻ không đứng yên
        r = 34 * a * k
        cy = top + 370
        d.line((cx, top + 290, cx, cy - r), fill=AMBER + (int(255 * a),), width=6)
        d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), 10, fill=AMBER + (int(255 * a),))
        tx(d, p.get('nhan_phu', 'chip phụ'), cx, top + 448, 42, AMBER + (int(255 * a),), 'ExtraBold')
    hh = p.get('huy_hieu')
    if hh and len(ev) > 1:
        tt = t - ev[1]
        b = ease(tt / 0.35)
        if b > 0:
            pop = 1 + 0.12 * math.sin(clamp(tt / 0.5) * math.pi)
            pill(d, W / 2, 1182 + off, hh, int(48 * pop), BLUE)
    return img


CANH = dict(thanh=canh_thanh, moc=canh_moc, hai_cot=canh_hai_cot, ve_tinh=canh_ve_tinh, chu=canh_chu, chip_phu=canh_chip_phu)


# ── dựng ─────────────────────────────────────────────────────────────────────────────────────────────────────────

def _ff(name):
    from render import ff
    return ff(name)


def dung(topic, spec, ev, total):
    out = os.path.join(topic, 'assets', 'phu', spec['tep'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    nen = spec['nen']
    src = os.path.join(topic, 'assets', 'flow' if nen.get('nguon') == 'flow' else 'gemini', nen['tep'])
    x0, y0, x1, y1 = GEMINI_CAT
    vf = ('crop=trunc(iw*%.4f/2)*2:trunc(ih*%.4f/2)*2:round(iw*%.4f):round(ih*%.4f),scale=%d:%d:flags=lanczos,setsar=1,fps=%d,'
          'eq=brightness=%.2f:saturation=0.9,gblur=sigma=%.1f,format=yuv420p') % (x1 - x0, y1 - y0, x0, y0, W, H, FPS, spec.get('sang', -0.10), spec.get('nhoe', 3.5))
    if spec.get('lia'):                                  # nền gần đứng yên (vd. bầu trời sao): phóng chậm để khỏi bị quét đứng hình
        vf = vf.replace(',eq=', ",zoompan=z='1+%.5f*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=%dx%d:fps=%d,eq=" % (spec['lia'], W, H, FPS), 1)
    cham = float(spec.get('cham') or 1.0)                # >1: chiếu nền chậm lại (nền chỉ có 10 giây mà thẻ dài hơn)
    if cham != 1.0:
        # 24/12/2026: làm chậm PHẢI nội suy khung. Trước đây chỉ setpts rồi fps=24 nên mỗi khung gốc bị lặp cham lần: nền chậm 2,4 đến 3 lần
        # chỉ còn 8 đến 10 khung thật mỗi giây, người xem thấy "dựt, không mượt" suốt các thẻ chữ (reel Auracast: giây 5 đến 14 và 31 đến 52).
        # Nội suy chạy ở độ phân giải video gốc (trước crop/scale) cho nhanh; nền vốn đã tối và nhòe nên vệt nội suy không lộ.
        vf = ('setpts=%.4f*PTS,minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' % (cham, FPS)) + vf
    cmd = [_ff('ffmpeg'), '-v', 'error', '-y', '-ss', '%.3f' % nen.get('tu', 0), '-t', '%.3f' % (total / cham + 0.1), '-i', src,
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-filter_complex', '[0:v]%s[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[o]' % vf,
           '-map', '[o]', '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'veryfast', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    fn = CANH[spec['canh']]
    n = int(math.ceil(total * FPS))
    try:
        for i in range(n):
            im = fn(i / FPS, ev, spec.get('tham_so') or {})
            p.stdin.write(im.tobytes())
        p.stdin.close()
    except BrokenPipeError:          # ffmpeg đã đủ khung của video nền thì thôi đọc: không phải lỗi nếu mã thoát 0
        pass
    if p.wait() != 0:
        raise SystemExit('ffmpeg không dựng được %s' % out)
    return out


def chay(topic, work=None):
    import kiem_chuyen_dong as kd
    import docfilm
    topic = os.path.abspath(topic)
    _, _, conf = docfilm.load(topic)
    if not work:
        work = os.path.join(tempfile.gettempdir(), 'doc_' + (conf.get('slug') or os.path.basename(topic)))
    tl = json.load(io.open(os.path.join(work, 'timeline.json'), encoding='utf-8'))
    cat = {k: (f, t) for k, f, t, _ in kd.danh_sach_cat(tl)}
    pj = os.path.join(topic, 'tai-nguyen.json')
    data = json.load(io.open(pj, encoding='utf-8'))
    muc = {m['key']: m for m in data['muc']}
    for spec in data.get('phu', []):
        ks = spec['cat']
        miss = [k for k in ks if k not in cat]
        if miss:
            raise SystemExit('phu %s: hình %s chưa có trong kịch bản/timeline (chạy run.py --only audio sau khi sửa script.py)' % (spec['tep'], miss))
        t0 = cat[ks[0]][0]
        ev = [cat[k][0] - t0 for k in ks]
        total = cat[ks[-1]][1] - t0 + 0.4
        nen = spec['nen']
        if nen.get('tu', 0) + total / float(spec.get('cham') or 1.0) > 10.0:
            print('LƯU Ý: nền %s %.1f + %.1f giây vượt 10 giây của video gốc; đoạn cuối sẽ đứng khung' % (nen['tep'], nen.get('tu', 0), total))
        dung(topic, spec, ev, total)
        for i, k in enumerate(ks):
            tu = ev[i]
            den = (ev[i + 1] if i + 1 < len(ks) else cat[k][1] - t0) - 0.05
            muc[k]['video'] = dict(tep=spec['tep'], tu=round(tu, 2), den=round(den, 2))
        print('  phủ     : %-14s %.1f giây (%d hình) nền %s từ %.1f' % (spec['tep'], total, len(ks), nen['tep'], nen.get('tu', 0)))
    io.open(pj, 'w', encoding='utf-8', newline='').write(json.dumps(data, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    chay(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

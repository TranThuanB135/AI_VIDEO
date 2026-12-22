# -*- coding: utf-8 -*-
"""Cảnh của reel modem-quay-so (19/12/2026): HAI cảnh vẽ bằng code, dạng chung (không logo, không hãng).

  modem_song_am       phổ âm (tần số × thời gian) của CHÍNH tiếng modem tự tạo (modem-quay-so-reel/am_thanh_modem.py),
                      4 đoạn màu: quay số, âm trả lời, trao đổi dữ liệu, tiếng xì; vạch quét chạy theo đúng âm thanh
  modem_dong_ho_cuoc  đồng hồ online 0:00 → 60:00 chạy nhanh, tiền 0 → 17.400 đồng (290 đồng/phút nhân 60)

Số liệu: Quyết định 56/2000/QĐ-TCBĐ (12/1/2000, hiệu lực 1/2/2000): thuê bao đối tượng khác, 7–19 giờ ngày thường,
290 đồng/phút, chưa gồm 10% VAT và cước điện thoại. Cả hai cảnh có nhãn "Hình minh họa". mockup.py exec file này.
"""
import wave as _wave

import numpy as _np

_MD_WAV = os.path.join(HERE, '..', 'modem-quay-so-reel', 'assets', 'am_thanh', 'modem_ngan.wav')
_MD_SEG = ((0.00, 0.50, (251, 191, 36)),      # quay số (DTMF)
           (0.50, 1.06, (56, 189, 248)),      # âm trả lời 2100 Hz
           (1.06, 1.66, (74, 222, 128)),      # trao đổi dữ liệu và thử đường dây
           (1.66, 2.41, (192, 132, 252)))     # tiếng xì (huấn luyện bộ cân bằng)
_MD_T0, _MD_T1 = 1.40, 3.43                  # giây trong cảnh 3,6 s (cut dài khoảng 4,27 s): tiếng modem bắt đầu và kết thúc, đo theo lời đọc thật 19/12/2026
_MD_CACHE = {}


def _md_ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _md_spec():
    """Ảnh phổ âm RGBA (cao × rộng) của tệp modem_ngan.wav, mỗi cột tô màu theo đoạn."""
    if 'img' in _MD_CACHE:
        return _MD_CACHE['img']
    with _wave.open(_MD_WAV) as w:
        sr = w.getframerate()
        x = _np.frombuffer(w.readframes(w.getnframes()), dtype=_np.int16).astype(_np.float32) / 32768
    n, hop = 1024, 128
    win = _np.hanning(n)
    frames = [_np.abs(_np.fft.rfft(win * x[i:i + n])) for i in range(0, len(x) - n, hop)]
    S = _np.array(frames).T                                      # (tần số, thời gian)
    fr = _np.fft.rfftfreq(n, 1 / sr)
    S = S[fr <= 4000]
    S = _np.log1p(S * 40)
    S = S / (S.max() + 1e-9)
    S = S[::-1]                                                  # tần số cao ở trên
    dur = len(x) / sr
    cols = S.shape[1]
    rgba = _np.zeros((S.shape[0], cols, 4), dtype=_np.uint8)
    for c in range(cols):
        tt = c * hop / sr
        col = next((cc for a, b, cc in _MD_SEG if a <= tt < b), _MD_SEG[-1][2])
        v = _np.clip(S[:, c] * 1.25, 0, 1) ** 1.4
        rgba[:, c, 0], rgba[:, c, 1], rgba[:, c, 2] = col[0], col[1], col[2]
        rgba[:, c, 3] = (v * 255).astype(_np.uint8)
    _MD_CACHE['img'] = (Image.fromarray(rgba, 'RGBA'), dur)
    return _MD_CACHE['img']


@scene('modem_song_am', 3.6)
def modem_song_am(t, dur):
    """Phổ âm hiện dần từ trái sang phải đúng lúc tiếng modem phát; trước đó khung trống, vạch quét chờ."""
    img = Image.new('RGB', (W, H), (11, 18, 32))
    d = ImageDraw.Draw(img, 'RGBA')
    x0, x1, y0, y1 = 70, W - 70, 470, 1150
    d.rounded_rectangle((x0 - 14, y0 - 14, x1 + 14, y1 + 14), 22, fill=(17, 26, 46, 255), outline=(51, 65, 85, 255), width=3)
    for k in range(1, 4):                                         # vạch tần số mờ
        yy = y0 + (y1 - y0) * k / 4
        d.line((x0, yy, x1, yy), fill=(51, 65, 85, 140), width=2)
    spec, sdur = _md_spec()
    prog = (t - _MD_T0) / (_MD_T1 - _MD_T0)
    k = max(0.0, min(1.0, prog))
    sw, sh = x1 - x0, y1 - y0
    full = spec.resize((sw, sh), Image.BILINEAR)
    shown = int(sw * k)
    if shown > 2:
        img.paste(full.crop((0, 0, shown, sh)), (x0, y0), full.crop((0, 0, shown, sh)))
    xc = x0 + sw * k
    if 0 < prog < 1.02 or t < _MD_T0:
        d.line((xc, y0 - 6, xc, y1 + 6), fill=(255, 255, 255, 230 if prog > 0 else int(120 + 100 * math.sin(t * 9))), width=4)
    # dải màu bốn đoạn dưới khung (không chữ)
    bar_y = y1 + 46
    for a, b, col in _MD_SEG:
        xa, xb = x0 + sw * a / sdur, x0 + sw * b / sdur
        on = _md_ease((k * sdur - a) / 0.25)
        d.rounded_rectangle((xa + 3, bar_y, xb - 3, bar_y + 20), 10, fill=(51, 65, 85, 255))
        if on > 0:
            d.rounded_rectangle((xa + 3, bar_y, xa + 3 + (xb - xa - 6) * on, bar_y + 20), 10, fill=col + (255,))
    return label(img)


@scene('modem_dong_ho_cuoc', 3.0)
def modem_dong_ho_cuoc(t, dur):
    """Đồng hồ online chạy nhanh 0:00 → 60:00, tiền nhảy từng 290 đồng mỗi phút tới 17.400 đồng."""
    img = Image.new('RGB', (W, H), (243, 246, 251))
    d = ImageDraw.Draw(img, 'RGBA')
    ink, mute, red = (15, 23, 42), (100, 116, 139), (220, 38, 38)
    k = _md_ease((t - 0.2) / 2.0)
    minute = int(round(60 * k))
    money = 290 * minute
    d.rounded_rectangle((110, 520, W - 110, 800), 36, fill=(15, 23, 42, 255))
    text(d, 'Đang online', W / 2, 575, 38, (148, 163, 184, 255), 'SemiBold')
    text(d, '%d:00' % minute, W / 2, 690, 150, (74, 222, 128, 255), 'ExtraBold')
    d.rounded_rectangle((110, 850, W - 110, 1110), 36, fill=(255, 255, 255, 255), outline=(203, 213, 225, 255), width=4)
    text(d, 'Tiền mạng', W / 2, 905, 38, mute + (255,), 'SemiBold')
    pop = 1.0 + 0.08 * math.sin(_md_ease((t - 2.2) / 0.5) * math.pi)
    text(d, ('{:,}'.format(money)).replace(',', '.') + ' đồng', W / 2, 1010, int(100 * pop), red + (255,), 'ExtraBold')
    text(d, 'đầu năm 2000', W / 2, 1180, 40, mute + (255,), 'SemiBold')
    return label(img)

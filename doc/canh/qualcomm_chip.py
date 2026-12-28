# -*- coding: utf-8 -*-
"""Cảnh của reel qualcomm-chip-ai-phu (28/12/2026): HAI sơ đồ vẽ bằng code, dạng chung (không logo, không vẽ chip thật).

  qc_xa     bộ nhớ nằm xa con chip tính toán: dữ liệu (các chấm) chạy liên tục trên đường dài
  qc_chong  các lớp bộ nhớ hạ xuống, chồng thẳng lên con chip: đường đi của dữ liệu ngắn lại

Ý lấy từ lời CEO Qualcomm (bản ghi UBS 1/12/2026): “stacking LPDDR, low-power DDR, with a specially built logic die” và
“reduces the data movement between the accelerator engine and the memory”. mockup.py exec file này.
"""


def _qc_nen(t):
    """Nền chuyển sắc xám xanh, có hai vệt sáng mềm trôi chậm (khung không đứng yên)."""
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W].astype('float32')
    base = np.array([62, 72, 92], 'float32') + (np.array([42, 48, 62], 'float32') - np.array([62, 72, 92], 'float32')) * (yy / H)[..., None]
    for cx, cy, a in ((-100 + 260 * t, 380, 30), (1180 - 240 * t, 1500, 24)):
        base = base + (a * np.exp(-(((xx - cx) / 430.0) ** 2 + ((yy - cy) / 430.0) ** 2)))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype('uint8'))


def _qc_hop(d, box, ten, phu, mau, a=1.0):
    d.rounded_rectangle(box, 30, fill=(12, 19, 36, int(245 * a)), outline=mau + (int(255 * a),), width=7)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    text(d, ten, cx, cy - (26 if phu else 0), 58, (255, 255, 255, int(255 * a)), 'ExtraBold')
    if phu:
        text(d, phu, cx, cy + 40, 38, (170, 186, 210, int(255 * a)), 'SemiBold')


@scene('qc_xa', 4.0)
def qc_xa(t, dur):
    """Bộ nhớ ở xa chip tính toán, dữ liệu chạy qua lại liên tục."""
    img = _qc_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    vang, xanh = (251, 191, 36), (56, 189, 248)
    _qc_hop(d, (190, 470, 890, 650), 'Bộ nhớ', 'nơi cất dữ liệu', xanh)
    _qc_hop(d, (190, 1070, 890, 1250), 'Chip tính toán', 'nơi xử lý', vang)
    y0, y1 = 650, 1070
    for x in (240, 840):
        d.line((x, y0, x, y1), fill=(148, 163, 184, 170), width=6)
    for k in range(5):
        u = (t * 0.55 + k / 5.0) % 1.0
        y = y0 + (y1 - y0) * u
        d.ellipse((240 - 22, y - 22, 240 + 22, y + 22), fill=xanh + (255,))
        y = y1 - (y1 - y0) * u
        d.ellipse((840 - 22, y - 22, 840 + 22, y + 22), fill=vang + (255,))
    text(d, 'dữ liệu đi lại liên tục', 540, 860, 44, (255, 255, 255, 235), 'ExtraBold')
    return img


@scene('qc_chong', 5.0)
def qc_chong(t, dur):
    """Ba lớp bộ nhớ hạ xuống, chồng lên chip tính toán; dữ liệu chỉ còn đi một đoạn ngắn."""
    img = _qc_nen(t)
    d = ImageDraw.Draw(img, 'RGBA')
    vang, xanh = (251, 191, 36), (56, 189, 248)
    _qc_hop(d, (170, 1040, 910, 1230), 'Chip tính toán', '', vang)
    cao, khe = 104, 14
    for k in range(3):
        a = ease((t - 0.15 - 0.45 * k) / 0.55)
        if a <= 0:
            continue
        dich = 1040 - khe - (k + 1) * cao - k * khe
        y = dich - (1 - a) * 260
        d.rounded_rectangle((220, y, 860, y + cao), 24, fill=(14, 40, 66, int(245 * a)), outline=xanh + (int(255 * a),), width=6)
        text(d, 'Bộ nhớ', 540, y + cao / 2, 46, (255, 255, 255, int(255 * a)), 'ExtraBold')
    xong = ease((t - 1.6) / 0.4)
    if xong > 0:
        for j, x in enumerate((300, 420, 660, 780)):
            u = (t * 1.6 + j * 0.27) % 1.0
            y = 1010 + 56 * u
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 255, 255, int(255 * xong)))
        w = 560
        d.rounded_rectangle((540 - w / 2, 520, 540 + w / 2, 616), 48, fill=(74, 222, 128, int(255 * xong)))
        text(d, 'đường đi ngắn lại', 540, 568, 48, (6, 32, 16, int(255 * xong)), 'ExtraBold')
    return img

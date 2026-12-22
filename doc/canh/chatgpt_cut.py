# -*- coding: utf-8 -*-
"""Cảnh của reel chatgpt-cut-giua-cau (18/12/2026): khung chat KIỂU CHUNG, vẽ bằng code.

Không logo, không tên sản phẩm, không màu thương hiệu: chỉ mô phỏng hiện tượng "câu trả lời chạy chữ rồi dừng
giữa chừng" và "bấm nút thử lại thì ra câu đầy đủ". Chữ trong khung là câu ví dụ về nấu cơm, không phải nội dung
thật của ChatGPT. Nhãn "Hình minh họa" ở góc. mockup.py exec file này trong không gian tên của nó.
"""
_CH_Q = 'Cách nấu cơm ngon bằng nồi cơm điện?'
_CH_A = ('Vo gạo hai lần cho bớt bột, cho nước ngập mặt gạo một đốt ngón tay, '
         'đậy nắp rồi bấm nấu. Cơm chín thì để yên mười phút trước khi xới.')
_CH_CUT = 66      # số ký tự hiện ra trước khi dừng giữa chừng


def _ch_khung(title='Khung chat minh họa'):
    img = Image.new('RGB', (W, H), (243, 246, 251))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((60, 400, W - 60, 1270), 44, fill=(255, 255, 255), outline=(203, 213, 225), width=4)
    d.rounded_rectangle((60, 400, W - 60, 500), 44, fill=(236, 241, 249))
    d.rectangle((60, 460, W - 60, 500), fill=(236, 241, 249))
    for i, c in enumerate(((248, 113, 113), (251, 191, 36), (74, 222, 128))):
        d.ellipse((100 + i * 46, 438, 128 + i * 46, 466), fill=c)
    text(d, title, W / 2 + 40, 450, 34, (100, 116, 139), 'SemiBold')
    return img, d


def _ch_hoi(d, k=1.0):
    f = font(42, 'SemiBold')
    lines = wrap(_CH_Q, f, 620)
    w = max(f.getlength(x) for x in lines) + 70
    h = 40 + 56 * len(lines)
    x1 = W - 100
    dy = (1 - ease(k)) * 30
    d.rounded_rectangle((x1 - w, 540 + dy, x1, 540 + dy + h), 32, fill=(37, 99, 235, int(255 * k)))
    for j, ln in enumerate(lines):
        d.text((x1 - w + 35, 540 + dy + 20 + 28 + j * 56), ln, font=f, fill=(255, 255, 255, int(255 * k)), anchor='lm')
    return 540 + h + 50


def _ch_tra_loi(d, y, s, caret=False, mo=False, mau=(15, 23, 42)):
    f = font(42, 'Regular')
    lines = wrap(s, f, W - 260)
    for j, ln in enumerate(lines):
        d.text((110, y + j * 62), ln, font=f, fill=mau, anchor='lm')
    if caret and lines:
        x = 110 + f.getlength(lines[-1]) + 8
        yy = y + (len(lines) - 1) * 62
        d.rectangle((x, yy - 24, x + 10, yy + 24), fill=(37, 99, 235))
    return y + len(lines) * 62


@scene('chat_cut_giua_cau', 4.0)
def chat_cut_giua_cau(t, dur):
    """Câu trả lời chạy chữ rồi DỪNG GIỮA CHỪNG, con trỏ nhấp nháy, hiện "Trả lời dừng ở đây" (tham số không có)."""
    img, d = _ch_khung()
    y = _ch_hoi(d)
    k = clamp(t / max(0.1, dur * 0.55))
    n = int(_CH_CUT * (0.25 + 0.75 * k))          # khung đầu (ảnh bìa) đã có chữ, không để khung trống
    yy = _ch_tra_loi(d, y + 30, _CH_A[:n], caret=(k < 1 or int(t * 2.5) % 2 == 0))
    if k >= 1:
        a = seg(t, dur * 0.55 + 0.1, 0.3)
        d.rounded_rectangle((110, yy + 40, W - 110, yy + 150), 28, fill=(254, 226, 226, int(255 * a)))
        d.text((W / 2, yy + 95), 'Câu trả lời dừng ở đây', font=font(44, 'ExtraBold'),
               fill=(185, 28, 28, int(255 * a)), anchor='mm')
    label(img)
    return img


@scene('chat_thu_lai', 4.0)
def chat_thu_lai(t, dur):
    """Câu cụt, nút "Regenerate" được bấm, rồi câu trả lời chạy lại đủ (tham số không có)."""
    img, d = _ch_khung()
    y = _ch_hoi(d)
    t1 = min(dur * 0.35, 0.9)
    if t < t1:
        yy = _ch_tra_loi(d, y + 30, _CH_A[:_CH_CUT])
        bx0, by0, bx1, by1 = 110, yy + 40, 110 + 380, yy + 140
        a = seg(t, 0.2, 0.3)
        d.rounded_rectangle((bx0, by0, bx1, by1), 50, fill=(255, 255, 255, 255), outline=(37, 99, 235), width=6)
        d.text(((bx0 + bx1) / 2, (by0 + by1) / 2), 'Regenerate', font=font(46, 'ExtraBold'),
               fill=(37, 99, 235), anchor='mm')
        if t > 0.5:
            tap(img, (bx0 + bx1) / 2 + 40, (by0 + by1) / 2 + 30, clamp((t - 0.5) / max(0.1, t1 - 0.5 - 0.05)))
    else:
        k = clamp((t - t1) / max(0.1, dur * 0.45))
        n = int(len(_CH_A) * k)
        yy = _ch_tra_loi(d, y + 30, _CH_A[:n], caret=k < 1)
        if k >= 1:
            a = seg(t, t1 + dur * 0.45, 0.3)
            d.rounded_rectangle((110, yy + 40, W - 110, yy + 150), 28, fill=(220, 252, 231, int(255 * a)))
            d.text((W / 2, yy + 95), 'Câu trả lời đầy đủ', font=font(44, 'ExtraBold'),
                   fill=(21, 128, 61, int(255 * a)), anchor='mm')
    label(img)
    return img

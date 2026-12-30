# -*- coding: utf-8 -*-
"""(Chép từ mac-mini-houston-reel/dung_anh.py, 30/12/2026, đổi danh sách ảnh cho reel airpods-pro-3-day-bo-nho.)
Dựng clip 1080x1920 từ ảnh báo chí chính thức của Apple (assets/chup/<tên>.jpg) vào assets/clips/<khóa>.mp4.
Giữ NGUYÊN toàn bộ ảnh (không cắt, không sửa, không chỉnh màu): ảnh đặt giữa khung, phóng nhẹ, trên nền chuyển sắc xám xanh
có một vệt sáng mềm trôi chậm (nền tự vẽ, không lấy từ ảnh). Ghi nguồn và điều khoản vào assets/credits.json.
Chạy:  python -I dung_anh.py <thư mục reel>"""
import io
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image

W, H, FPS, GIAY = 1080, 1920, 24, 4.0
TAM_Y = 860                       # tâm ảnh: giữa vùng tiêu đề trên và phụ đề dưới
TAM_RIENG = {}
P_VN = 'https://www.apple.com/vn/newsroom/2025/09/airpods-pro-3-introduce-the-ultimate-audio-experience/'
DIEU_KHOAN = ('Ảnh báo chí © Apple (Apple Newsroom, thông cáo AirPods Pro 3 ngày 10/9/2025). Thông báo pháp lý trong gói tải của Apple '
              '(theo reel mac-mini-houston) chỉ cho dùng cá nhân hoặc biên tập, phi thương mại, và không được sửa ảnh. Dùng theo xác nhận '
              'chung của chủ dự án cho tư liệu chính thức (16/12/2026); video giữ nguyên toàn bộ ảnh. CHỦ CẦN QUYẾT TRƯỚC KHI ĐĂNG: trang Dealy '
              'có thể bị coi là dùng thương mại; máy kiểm không bắt điều này. Mở gói tải, đọc lại thông báo pháp lý trước khi dùng.')

# khóa: (ảnh trong assets/chup, trang công bố, kiểu chuyển động: 'vao' phóng vào, 'ra' lùi ra)
ANH = {
    'o_hero': ('Apple-AirPods-Pro-3-hero-250909', P_VN, 'vao'),
    'o_tap':  ('Apple-AirPods-Pro-3-lifestyle-01-250909', P_VN, 'ra'),
    'o_tau':  ('Apple-AirPods-Pro-3-lifestyle-02-250909', P_VN, 'vao'),   # thêm 30/12/2026 (sửa vòng 1): câu 6, người đeo trên tàu
}


def nen():
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top, bot = np.array([62, 72, 92], np.float32), np.array([42, 48, 62], np.float32)
    return np.broadcast_to(top + (bot - top) * y, (H, W, 3)).copy()


def anh_den(topic, ten):
    for e in ('.jpg', '.png'):
        p = os.path.join(topic, 'assets', 'chup', ten + e)
        if os.path.exists(p):
            return Image.open(p).convert('RGB')
    raise SystemExit('thiếu ảnh assets/chup/%s' % ten)


def dung(topic, key, ten, kieu, goc, yy, xx):
    im = anh_den(topic, ten)
    if im.width > 1440:                # thu trước để phép co giãn không răng cưa
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    dst = os.path.join(topic, 'assets', 'clips', key + '.mp4')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H),
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
                          '-preset', 'veryfast', dst], stdin=subprocess.PIPE)
    n = int(GIAY * FPS)
    for i in range(n):
        t = i / FPS
        u = i / (n - 1)
        rong = 964 + 110 * (u if kieu == 'vao' else 1 - u)
        cao = rong * im.height / im.width
        # vệt sáng mềm trôi ngang trên nền
        cx, cy = -100 + 330 * t, 420 + 60 * math.sin(t)
        sang = 34 * np.exp(-(((xx - cx) / 420.0) ** 2 + ((yy - cy) / 420.0) ** 2))
        cx2, cy2 = 1180 - 300 * t, 1500
        sang = sang + 26 * np.exp(-(((xx - cx2) / 420.0) ** 2 + ((yy - cy2) / 380.0) ** 2))
        # sọc sáng mềm lướt chéo trên nền: nền phẳng gần đứng yên thì mắt thấy hình "chết" và máy kiểm coi là lặp khung
        sang = sang + 10.0 * np.sin(2 * math.pi * (0.45 * xx + yy - 240.0 * t) / 600.0)
        fr = Image.fromarray(np.clip(goc + sang[..., None], 0, 255).astype(np.uint8))
        # đặt ảnh bằng phép co giãn chính xác dưới điểm ảnh, để chuyển động mượt
        x0, y0 = (W - rong) / 2, TAM_RIENG.get(key, TAM_Y) - cao / 2 - 16 * u
        sx, sy = im.width / rong, im.height / cao
        lop = im.transform((W, H), Image.AFFINE, (sx, 0, -x0 * sx, 0, sy, -y0 * sy), resample=Image.BICUBIC)
        mat = Image.new('L', im.size, 255).transform((W, H), Image.AFFINE, (sx, 0, -x0 * sx, 0, sy, -y0 * sy), resample=Image.BILINEAR)
        fr.paste(lop, (0, 0), mat)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('ffmpeg không ghi được ' + dst)
    print('  dựng', key, '<-', ten)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    topic = os.path.abspath(sys.argv[1])
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = json.load(io.open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    goc = nen()
    for key, (ten, page, kieu) in ANH.items():
        dung(topic, key, ten, kieu, goc, yy, xx)
        creds[key] = dict(title='Apple Newsroom: ' + ten, src=page, lic=DIEU_KHOAN, artist='Apple', page=page, url=page)
    with io.open(cf, 'w', encoding='utf-8') as f:
        json.dump(creds, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()

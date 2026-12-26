# -*- coding: utf-8 -*-
"""Làm mờ một vùng bám theo vật chuyển động trong clip AI (25/12/2026, reel Gigabyte: màn hình game của g_choi hiện giao diện game thật).

Dùng khi clip Gemini có chữ/giao diện không được phép (bản đồ nhỏ, chữ, thanh máu) trên một vùng nhỏ như màn hình laptop. Vùng là đa giác khai theo
khung hình khóa (giây, các đỉnh) trong tệp JSON; giữa hai khóa các đỉnh được nội suy tuyến tính, nên cùng số đỉnh ở mọi khóa. Trong đa giác ảnh bị làm mờ
mạnh (Gaussian), mép đa giác được làm mềm. Phần còn lại giữ nguyên từng điểm ảnh.

  python che_vung_clip.py <vao.mp4> <ra.mp4> <khoa.json> [--ban-kinh 16] [--mep 3] [--toi 0.0] [--got-vien 0]
  python che_vung_clip.py <vao.mp4> --xem <khoa.json> <thu_muc>      # chỉ ghi vài khung vẽ viền đa giác để kiểm, không dựng

khoa.json: {"khoa": [{"t": 0.0, "da_giac": [[x, y], ...], "giu": [[x, y], ...]}, ...]}  (tọa độ theo khung gốc, ví dụ 720x1280).
"giu" (không bắt buộc, 26/12/2026) là đa giác GIỮ NGUYÊN nằm đè lên vùng mờ, ví dụ đầu người che một phần màn hình: phần trong "giu" không bị mờ và
cũng không bị lấy màu để tạo vệt mờ (khỏi có quầng tối quanh đầu). Clip có chỗ cắt cảnh thì đặt hai khóa sát hai bên chỗ cắt, đừng để nội suy qua cảnh.
--got-vien N: trong dải N điểm ảnh dọc mép "giu", điểm nào ngả xanh hoặc chói (màn hình lọt vào) thì vẫn làm mờ; chỉ dùng khi vật giữ lại ngả ấm
hoặc tối (tóc, da) và nền phía sau ngả lạnh.
Bản gốc giữ nguyên (đặt <ra> khác <vao>; cất bản trước sửa ở assets/goc_truoc_che/). Không đụng đến tiếng (sao chép nguyên).
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from render import ff  # noqa: E402


def _probe(path):
    p = subprocess.run([ff('ffprobe'), '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    w, h, r = p.stdout.strip().split(',')
    a, b = r.split('/')
    return int(w), int(h), float(a) / float(b)


def da_giac_tai(khoa, t, ten='da_giac'):
    """Đa giác `ten` tại giây t; None khi khóa ở đó (hoặc một trong hai khóa kề) không khai `ten`."""
    ks = sorted(khoa, key=lambda k: k['t'])
    if t <= ks[0]['t']:
        return ks[0].get(ten)
    if t >= ks[-1]['t']:
        return ks[-1].get(ten)
    for a, b in zip(ks, ks[1:]):
        if a['t'] <= t <= b['t']:
            if a.get(ten) is None or b.get(ten) is None:
                return None
            u = (t - a['t']) / max(1e-9, b['t'] - a['t'])
            return [[pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u] for pa, pb in zip(a[ten], b[ten])]


def che(frame, poly, ban_kinh, mep, toi, giu=None, got=0):
    im = Image.fromarray(frame)
    if giu:
        g = Image.new('L', im.size, 0)
        ImageDraw.Draw(g).polygon([tuple(p) for p in giu], fill=255)
        if got:
            loi = np.asarray(g.filter(ImageFilter.MinFilter(2 * got + 1)))          # phần lõi: luôn giữ
            r, b = frame[..., 0].astype(np.int16), frame[..., 2].astype(np.int16)
            lum = frame.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)
            man = (b - r > 4) | ((lum > 110) & (r - b < 18))
            ga = np.where((loi == 0) & man, 0, np.asarray(g)).astype(np.uint8)
            g = Image.fromarray(ga).filter(ImageFilter.MedianFilter(3))
        con = 255 - np.asarray(g)                                   # 255 ở chỗ được lấy màu để làm mờ
        so = np.asarray(Image.fromarray(frame * (con > 0)[..., None].astype(np.uint8)).filter(ImageFilter.GaussianBlur(ban_kinh))).astype(np.float32)
        mau = np.asarray(Image.fromarray(con.astype(np.uint8)).filter(ImageFilter.GaussianBlur(ban_kinh))).astype(np.float32)
        mo = Image.fromarray(np.clip(so * 255.0 / np.maximum(mau, 1.0)[..., None], 0, 255).astype(np.uint8))
    else:
        mo = im.filter(ImageFilter.GaussianBlur(ban_kinh))
    if toi:
        mo = Image.fromarray((np.asarray(mo).astype(np.float32) * (1.0 - toi)).astype(np.uint8))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in poly], fill=255)
    if mep:
        m = m.filter(ImageFilter.GaussianBlur(mep))
    if giu:
        m = Image.fromarray((np.asarray(m).astype(np.float32) * (1.0 - np.asarray(g.filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32) / 255.0)).astype(np.uint8))
    return np.asarray(Image.composite(mo, im, m))


def doc_khung(path, W, H):
    p = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def main(a):
    if '--xem' in a:
        i = a.index('--xem')
        vao, khoa_p, out = a[0], a[i + 1], a[i + 2]
        khoa = json.load(open(khoa_p, encoding='utf-8'))['khoa']
        W, H, fps = _probe(vao)
        os.makedirs(out, exist_ok=True)
        for n, fr in enumerate(doc_khung(vao, W, H)):
            t = n / fps
            if n % int(round(fps / 2)) == 0:
                im = Image.fromarray(fr.copy())
                d = ImageDraw.Draw(im)
                d.polygon([tuple(p) for p in da_giac_tai(khoa, t)], outline=(255, 0, 0))
                if da_giac_tai(khoa, t, 'giu'):
                    d.polygon([tuple(p) for p in da_giac_tai(khoa, t, 'giu')], outline=(0, 255, 0))
                d.text((10, 10), '%.2fs' % t, fill=(255, 255, 0))
                im.save(os.path.join(out, 'k%05.2f.png' % t))
        return
    vao, ra, khoa_p = a[0], a[1], a[2]
    ban_kinh = float(a[a.index('--ban-kinh') + 1]) if '--ban-kinh' in a else 16.0
    mep = float(a[a.index('--mep') + 1]) if '--mep' in a else 3.0
    toi = float(a[a.index('--toi') + 1]) if '--toi' in a else 0.0
    got = int(a[a.index('--got-vien') + 1]) if '--got-vien' in a else 0
    khoa = json.load(open(khoa_p, encoding='utf-8'))['khoa']
    W, H, fps = _probe(vao)
    enc = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', '%g' % fps, '-i', '-',
                            '-i', vao, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                            '-c:a', 'copy', '-shortest', ra], stdin=subprocess.PIPE)
    n = 0
    for fr in doc_khung(vao, W, H):
        enc.stdin.write(che(fr, da_giac_tai(khoa, n / fps), ban_kinh, mep, toi, da_giac_tai(khoa, n / fps, 'giu'), got).tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    print('đã ghi %s (%d khung, %dx%d, %g fps)' % (ra, n, W, H, fps))


if __name__ == '__main__':
    main(sys.argv[1:])

# -*- coding: utf-8 -*-
"""Làm mượt clip AI bị "rớt khung theo chu kỳ" (24/12/2026, reel Auracast, chủ chê "khung hình dựt, khoảng 2 giây đã dựt").

Lỗi: video do Gemini/Veo sinh có khung bị rớt (kiểu đổi 25 khung/giây sang 24: mỗi giây rớt một khung): ở đúng khung đó chuyển động nhảy gấp
1,6 đến 2,1 lần bước thường (clip g_san: giây 1,5 / 2,5 / 3,5), người xem thấy "tích" mỗi giây. check.py không bắt vì không có khung lặp, không đứng hình.

Cách sửa: tìm khung nhảy (chênh khung của cặp khung đó gấp 1,45 đến 2,6 lần mức quanh nó, hai cặp bên cạnh bình thường), chèn vào giữa cặp khung
đó MỘT khung nội suy chuyển động (ffmpeg minterpolate, mci) cho bước đều trở lại, rồi bỏ bớt khung cuối clip để giữ nguyên số khung (độ dài clip, 24 fps).
Từ chỗ chèn trở đi hình trễ 1 khung (1/24 giây), không đổi tốc độ.

  python lam_muot_clip.py <vao.mp4> <ra.mp4>            # sửa; in các chỗ đã chèn
  python lam_muot_clip.py <vao.mp4> --do                # chỉ đo, không ghi
Bản gốc giữ nguyên (đặt <ra> khác <vao>; nên cất bản trước sửa ở assets/goc_truoc_che/).
"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from render import ff  # noqa: E402

TI_LE_MIN, TI_LE_MAX = 1.45, 2.6      # khung nhảy: chênh khung gấp bao nhiêu lần mức quanh nó
TI_LE_CANH = 1.25                      # hai cặp bên cạnh phải dưới mức này (khung nhảy đơn lẻ, không phải đoạn chuyển động mạnh dần)
CHENH_MIN = 1.0                        # chênh khung tuyệt đối tối thiểu (bỏ nhiễu hình tĩnh)


def _probe(path):
    p = subprocess.run([ff('ffprobe'), '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    w, h, r = p.stdout.strip().split(',')
    a, b = r.split('/')
    return int(w), int(h), float(a) / float(b)


def tim_khung_nhay(path):
    """Trả về (danh sách chỉ số i: cặp khung i,i+1 bị nhảy, tỉ lệ, số khung)."""
    W, H = 216, 384
    d = subprocess.run([ff('ffmpeg'), '-v', 'error', '-i', path, '-vf', 'scale=%d:%d,format=gray' % (W, H), '-f', 'rawvideo', '-'],
                       capture_output=True).stdout
    a = np.frombuffer(d, np.uint8).reshape(-1, H, W).astype(np.float32)
    b = a[:, int(H * 0.2):int(H * 0.8), :]
    dd = np.abs(np.diff(b, axis=0)).mean(axis=(1, 2))
    loc = np.array([np.median(dd[max(0, i - 4):i + 5]) for i in range(len(dd))])
    r = dd / np.maximum(loc, 0.05)
    out = []
    for i in range(1, len(dd) - 1):
        if TI_LE_MIN <= r[i] <= TI_LE_MAX and dd[i] >= CHENH_MIN and r[i - 1] < TI_LE_CANH and r[i + 1] < TI_LE_CANH:
            out.append((i, float(r[i])))
    return out, len(a)


def _noi_suy_giua(f0, f1, f2, f3, w, h):
    """4 khung liên tiếp (rgb24) -> khung nội suy nằm giữa f1 và f2."""
    src = np.stack([f0, f1, f2, f3]).tobytes()
    p = subprocess.run([ff('ffmpeg'), '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', '24', '-i', '-',
                        '-vf', 'minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       input=src, capture_output=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, h, w, 3)
    if len(fr) < 5:
        raise SystemExit('minterpolate không ra đủ khung (%d)' % len(fr))
    return fr[3]


def lam_muot(vao, ra):
    w, h, fps = _probe(vao)
    nhay, n = tim_khung_nhay(vao)
    print('%s: %d khung, %d khung nhảy: %s' % (os.path.basename(vao), n, len(nhay), ', '.join('%d (%.1fx, giây %.2f)' % (i, r, (i + 1) / fps) for i, r in nhay) or 'không'))
    if ra is None or not nhay:
        return nhay
    d = subprocess.run([ff('ffmpeg'), '-v', 'error', '-i', vao, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    frames = np.frombuffer(d, np.uint8).reshape(-1, h, w, 3)
    out = []
    chen = {i for i, _ in nhay}
    for i in range(len(frames)):
        out.append(frames[i])
        if i in chen and 1 <= i < len(frames) - 2:
            out.append(_noi_suy_giua(frames[i - 1], frames[i], frames[i + 1], frames[i + 2], w, h))
    out = out[:len(frames)]                                  # giữ nguyên số khung: bỏ phần thừa ở cuối clip
    enc = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', '%g' % fps, '-i', '-',
                            '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-an', ra], stdin=subprocess.PIPE)
    for f in out:
        enc.stdin.write(np.ascontiguousarray(f).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit('ffmpeg không ghi được ' + ra)
    print('đã chèn %d khung nội suy, ghi %s (%d khung, không đổi độ dài)' % (len(nhay), ra, len(out)))
    return nhay


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    lam_muot(sys.argv[1], None if sys.argv[2] == '--do' else sys.argv[2])

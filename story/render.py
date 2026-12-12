# -*- coding: utf-8 -*-
"""
Bước 2: dựng khung hình bằng Chrome ngầm (Playwright) rồi ghép với âm thanh bằng FFmpeg.
  python render.py <work> --preview 5,20,60       chụp vài khung để xem bố cục (ra <work>/preview/*.png)
  python render.py <work> --fake --preview ...     như trên nhưng dùng dòng thời gian giả (chưa cần giọng đọc)
  python render.py <work>                          dựng đủ video, ra <work>/redmi-note-15-cau-chuyen.mp4
"""
import glob
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import threading
from concurrent.futures import ProcessPoolExecutor

from PIL import Image

import redmi_note_15 as story

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..'))
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
FPS = 24


def ff(name):
    hits = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\\' + name + '.exe'))
    return hits[0] if hits else name


def prepare_site(work):
    site = os.path.join(work, 'site')
    os.makedirs(site, exist_ok=True)
    for f in ('player.html', 'player.js', 'modules.js'):
        shutil.copy(os.path.join(HERE, f), site)
    fonts = os.path.join(site, 'fonts')
    os.makedirs(fonts, exist_ok=True)
    for f in ('Inter-Regular.ttf', 'Inter-SemiBold.ttf', 'Inter-ExtraBold.ttf'):
        shutil.copy(os.path.join(REPO, 'fonts', f), fonts)
    # player.html tìm font ở ../fonts: sửa lại cho trang tĩnh trong thư mục site
    html = open(os.path.join(site, 'player.html'), encoding='utf-8').read().replace('../fonts/', 'fonts/')
    open(os.path.join(site, 'player.html'), 'w', encoding='utf-8').write(html)
    # ảnh sản phẩm: chỉ mặt lưng máy (cắt hẳn phần có hình người trong ảnh quảng cáo của hãng)
    src = glob.glob(os.path.join(work, '..', 'vid_proto', '21e104e9*.png'))
    if src:
        im = Image.open(src[0]).convert('RGB').crop((172, 70, 553, 1130))
        im.save(os.path.join(site, 'back.png'))
    return site


def cfg():
    return dict(prices=story.PRICES, budget=story.BUDGET, chapters=story.CHAPTERS, backImage='back.png')


def fake_timeline():
    items, t = [dict(type='title', start=0.0, dur=3.2, ch=0)], 3.2
    cs = {}
    for i, sc in enumerate(story.S):
        dur = 2.9 if sc['type'] == 'chapter' else 8.0
        if sc['type'] == 'chapter':
            cs.setdefault(sc['ch'], t)
        words = sc['show'].split()
        step = (dur - 1.5) / max(1, len(words))
        ws = [(round(k * step, 3), round(k * step + step * .9, 3), w) for k, w in enumerate(words)]
        items.append(dict(sc, idx=i, start=t, dur=dur, vo_start=.55, vo_dur=dur - 1.0, words=ws))
        t += dur
    chs = sorted(cs)
    ends = {c: (cs[chs[k + 1]] if k + 1 < len(chs) else t) for k, c in enumerate(chs)}
    for it in items:
        if it['type'] == 'chapter':
            it['range'] = [round(cs[it['ch']], 1), round(ends[it['ch']], 1)]
    return dict(total=t, items=items, chapter_starts={str(k): v for k, v in cs.items()}, chapter_ends={str(k): v for k, v in ends.items()})


def serve(site):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=site, **k)

        def log_message(self, *a):
            pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def worker(args):
    port, tl, frames, outdir, fmt = args
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--disable-gpu', '--font-render-hinting=none', '--hide-scrollbars'])
        pg = br.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=1)
        for attempt in range(4):   # đôi khi một trang không tải kịp: thử lại
            try:
                pg.goto(f'http://127.0.0.1:{port}/player.html', timeout=60000)
                pg.wait_for_function('typeof window.setup === "function"', timeout=60000)
                break
            except Exception:
                if attempt == 3:
                    raise
        pg.evaluate('([tl, c]) => window.setup(tl, c)', [tl, cfg()])
        for name, t in frames:
            pg.evaluate('t => window.draw(t)', t)
            path = os.path.join(outdir, name)
            if fmt == 'png':
                pg.screenshot(path=path, type='png')
            else:
                pg.screenshot(path=path, type='jpeg', quality=90)
        br.close()
    return len(frames)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    work = os.path.abspath(sys.argv[1])
    flags = sys.argv[2:]
    fake = '--fake' in flags
    prev = next((f.split('=', 1)[1] if '=' in f else flags[flags.index(f) + 1] for f in flags if f.startswith('--preview')), None)
    site = prepare_site(work)
    tl = fake_timeline() if fake else json.load(open(os.path.join(work, 'timeline.json'), encoding='utf-8'))
    srv, port = serve(site)
    if prev:
        out = os.path.join(work, 'preview'); os.makedirs(out, exist_ok=True)
        times = [float(x) for x in prev.split(',')]
        worker((port, tl, [(f'p_{int(t * 10):05d}.png', t) for t in times], out, 'png'))
        print('đã chụp', len(times), 'khung vào', out)
        return
    total = tl['total']
    n = int(total * FPS) + 1
    fr = os.path.join(work, 'frames'); os.makedirs(fr, exist_ok=True)
    allf = [(f'f_{i:05d}.jpg', i / FPS) for i in range(n)]
    allf_todo = [x for x in allf if not (os.path.exists(os.path.join(fr, x[0])) and os.path.getsize(os.path.join(fr, x[0])) > 1000)]
    W = 4
    chunks = [allf_todo[k::W] for k in range(W)]
    done = 0
    with ProcessPoolExecutor(max_workers=W) as ex:
        futs = [ex.submit(worker, (port, tl, c, fr, 'jpg')) for c in chunks]
        for f in futs:
            try:
                done += f.result()
            except Exception as e:
                print('một tiến trình lỗi, sẽ dựng bù:', type(e).__name__)
    # dựng bù các khung còn thiếu (kể cả khi một tiến trình chết giữa chừng)
    for rnd in range(3):
        missing = [x for x in allf if not os.path.exists(os.path.join(fr, x[0])) or os.path.getsize(os.path.join(fr, x[0])) < 1000]
        if not missing:
            break
        print('dựng bù', len(missing), 'khung')
        try:
            worker((port, tl, missing, fr, 'jpg'))
        except Exception as e:
            print('lỗi khi dựng bù:', type(e).__name__)
    print('đã dựng', len([x for x in allf if os.path.exists(os.path.join(fr, x[0]))]), '/', n, 'khung')
    out = os.path.join(work, 'redmi-note-15-cau-chuyen.mp4')
    subprocess.check_call([ff('ffmpeg'), '-y', '-v', 'error', '-framerate', str(FPS), '-i', os.path.join(fr, 'f_%05d.jpg'), '-i', os.path.join(work, 'audio_mix.wav'),
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out])
    print('xong', out, round(os.path.getsize(out) / 1e6, 1), 'MB')


if __name__ == '__main__':
    main()

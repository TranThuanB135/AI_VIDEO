# -*- coding: utf-8 -*-
"""
Bước 3: dựng khung hình bằng Chrome ngầm (Playwright) rồi ghép với âm thanh bằng FFmpeg.

  python render.py <chu-de> <lam-viec>                      # khổ ngang 1920x1080
  python render.py <chu-de> <lam-viec> --vert               # khổ dọc 1080x1920
  python render.py <chu-de> <lam-viec> --preview 10,60,120  # chỉ chụp vài khung để xem

Dựng lại được: chỉ khung nào thiếu mới dựng, nên dừng giữa chừng rồi chạy tiếp vẫn ổn.
"""
import glob
import io
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import threading
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..'))


def find_chrome():
    """Đường dẫn Chrome/Chromium/Edge. Đặt DOC_CHROME để chọn tay.
    Không thấy thì trả None: Playwright dùng Chromium của chính nó (`playwright install chromium`)."""
    env = os.environ.get('DOC_CHROME')
    if env:
        return env
    if os.name == 'nt':
        for p in (r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                  r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
                  r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'):
            if os.path.exists(p):
                return p
        return None
    if sys.platform == 'darwin':
        p = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
        if os.path.exists(p):
            return p
    for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        p = shutil.which(name)
        if p:
            return p
    return None


CHROME = find_chrome()
W, H = 1920, 1080
NW = int(os.environ.get('DOC_WORKERS', '2'))   # số trình duyệt song song (2 để máy đỡ nóng)


def ff(name):
    """FFmpeg cài qua winget trên Windows nằm ngoài PATH; Linux/macOS thì lấy trong PATH."""
    if os.name == 'nt':
        hits = glob.glob(os.path.expandvars(
            r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\\' + name + '.exe'))
        if hits:
            return hits[0]
    return shutil.which(name) or name


def prepare_site(topic, work):
    site = os.path.join(work, 'site')
    os.makedirs(site, exist_ok=True)
    for f in ('player.html', 'player.js', 'reel.js'):
        shutil.copy(os.path.join(HERE, f), site)
    own = os.path.join(topic, 'scene.js')              # biên đạo riêng của chủ đề (không có thì để trống)
    scene = io.open(own, encoding='utf-8').read() if os.path.exists(own) else ''
    out = os.path.join(site, 'scene.js')
    if not os.path.exists(out) or io.open(out, encoding='utf-8').read() != scene:
        io.open(out, 'w', encoding='utf-8').write(scene)
    fonts = os.path.join(site, 'fonts')
    os.makedirs(fonts, exist_ok=True)
    for f in ('Inter-Regular.ttf', 'Inter-SemiBold.ttf', 'Inter-ExtraBold.ttf'):
        shutil.copy(os.path.join(REPO, 'fonts', f), fonts)
    dst = os.path.join(site, 'assets')
    os.makedirs(dst, exist_ok=True)
    for pat in ('*.jpg', '*.png', '*.svg'):
        for p in glob.glob(os.path.join(topic, 'assets', pat)):
            if os.path.basename(p).startswith('_'):
                continue                      # bỏ qua bảng ảnh _sheet.jpg
            d = os.path.join(dst, os.path.basename(p))
            if not os.path.exists(d) or os.path.getmtime(p) > os.path.getmtime(d):
                shutil.copy(p, d)
    return site


def serve(site):
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=site, **k)

        def log_message(self, *a):
            pass

    # 4 trình duyệt cùng tải ảnh sẽ làm nghẽn hàng đợi mặc định (5) -> ảnh hỏng âm thầm
    socketserver.ThreadingTCPServer.request_queue_size = 256
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), Handler)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]


def worker(args):
    port, tl, cfg, frames, outdir, fmt, vert = args
    w, h = (1080, 1920) if vert else (W, H)
    qs = '?v=9' if vert else ''
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path=CHROME,   # None = Chromium của Playwright
                                args=['--disable-gpu', '--font-render-hinting=none', '--hide-scrollbars'])
        pg = br.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
        for attempt in range(4):
            try:
                pg.goto('http://127.0.0.1:%d/player.html%s' % (port, qs), timeout=60000)
                pg.wait_for_function('typeof window.setup === "function"', timeout=60000)
                break
            except Exception:
                if attempt == 3:
                    raise
        pg.evaluate('([tl, c]) => window.setup(tl, c)', [tl, cfg])
        bad = pg.evaluate('window.__loadError || []')
        if bad:
            raise RuntimeError('không nạp được ảnh: ' + ', '.join(bad))
        for name, t in frames:
            # drawAsync nạp trước khung của đoạn video (nếu có) rồi mới vẽ
            pg.evaluate('async t => { if (window.drawAsync) await window.drawAsync(t); else window.draw(t); }', t)
            path = os.path.join(outdir, name)
            if fmt == 'png':
                pg.screenshot(path=path, type='png')
            else:
                pg.screenshot(path=path, type='jpeg', quality=86)
        br.close()
    return len(frames)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    topic = os.path.abspath(sys.argv[1])
    work = os.path.abspath(sys.argv[2])
    flags = sys.argv[3:]
    vert = '--vert' in flags
    suffix = '-doc' if vert else ''
    prev = flags[flags.index('--preview') + 1] if '--preview' in flags else None

    site = prepare_site(topic, work)
    tl = json.load(open(os.path.join(work, 'timeline.json'), encoding='utf-8'))
    cfg = json.load(open(os.path.join(work, 'cfg.json'), encoding='utf-8'))
    fps = cfg.get('fps', 24)
    if any(it.get('clips') for it in tl['items']):
        import clips                                   # đoạn video -> khung JPG cho reel.js
        cfg['clipn'] = clips.extract(topic, site, tl['items'], fps)
    port = serve(site)

    if prev:
        out = os.path.join(work, 'preview')
        os.makedirs(out, exist_ok=True)
        times = [float(x) for x in prev.split(',')]
        worker((port, tl, cfg, [('p_%06d.png' % int(t * 10), t) for t in times], out, 'png', vert))
        print('đã chụp', len(times), 'khung vào', out)
        return

    n = int(tl['total'] * fps) + 1
    fr = os.path.join(work, 'frames' + suffix)
    os.makedirs(fr, exist_ok=True)
    allf = [('f_%06d.jpg' % i, i / fps) for i in range(n)]

    # Khung hình CŨ HƠN đầu vào phải dựng lại. Trước đây chỉ kiểm tra khung có tồn tại không,
    # nên sửa ảnh rồi dựng lại vẫn ra phim y hệt — mà cổng kiểm tra không bắt được, vì nó đo
    # chính những khung cũ đó. Gặp thật 2026-12-07 khi hạ sáng 10 ảnh nền trắng.
    newest = 0.0
    for pat in ('*.js', '*.html', '*.json', 'assets/*', 'assets/clips/*', 'fonts/*'):
        for p in glob.glob(os.path.join(site, pat)):
            newest = max(newest, os.path.getmtime(p))
    for p in (os.path.join(work, 'cfg.json'), os.path.join(work, 'timeline.json')):
        if os.path.exists(p):
            newest = max(newest, os.path.getmtime(p))

    def ok(name):
        p = os.path.join(fr, name)
        return (os.path.exists(p) and os.path.getsize(p) > 1000
                and os.path.getmtime(p) >= newest)

    todo = [x for x in allf if not ok(x[0])]
    stale = len(todo) - sum(1 for x in allf if not os.path.exists(os.path.join(fr, x[0])))
    if stale > 0:
        print('bỏ %d khung cũ hơn ảnh/bố cục, dựng lại' % stale)
    print('cần dựng', len(todo), '/', n, 'khung')
    chunks = [todo[k::NW] for k in range(NW)]
    with ProcessPoolExecutor(max_workers=NW) as ex:
        futs = [ex.submit(worker, (port, tl, cfg, c, fr, 'jpg', vert)) for c in chunks if c]
        for f in futs:
            try:
                f.result()
            except Exception as e:
                print('một tiến trình lỗi, sẽ dựng bù:', type(e).__name__, e)
    for _ in range(3):
        missing = [x for x in allf if not ok(x[0])]
        if not missing:
            break
        print('dựng bù', len(missing), 'khung')
        try:
            worker((port, tl, cfg, missing, fr, 'jpg', vert))
        except Exception as e:
            print('lỗi khi dựng bù:', type(e).__name__, e)
    have = sum(1 for x in allf if ok(x[0]))
    print('đã dựng', have, '/', n, 'khung')
    if have < n:
        raise SystemExit('thiếu %d khung — KHÔNG ghép phim' % (n - have))

    name = (cfg.get('slug') or os.path.basename(topic)) + suffix + '.mp4'
    out = os.path.join(work, name)
    subprocess.check_call([ff('ffmpeg'), '-y', '-v', 'error',
                           '-framerate', str(fps), '-i', os.path.join(fr, 'f_%06d.jpg'),
                           '-i', os.path.join(work, 'audio_mix.wav'),
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart',
                           # chỉ lấy n khung: khung sót của bản dựng cũ dài hơn không được lọt vào phim
                           '-frames:v', str(n), out])
    print('xong', out, round(os.path.getsize(out) / 1e6, 1), 'MB')


if __name__ == '__main__':
    main()

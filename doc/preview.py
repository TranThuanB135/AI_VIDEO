# -*- coding: utf-8 -*-
"""
Xem thử hình của một chủ đề **TRƯỚC KHI** tạo giọng đọc — không gửi gì lên 11max, không tốn credit.

  python preview.py ../intro                 # 9 khung rải đều cả phim, ghép thành một bảng
  python preview.py ../intro --n 16          # nhiều khung hơn
  python preview.py ../intro --at 1,5,9.5    # khung tại đúng các giây này
  python preview.py ../intro --video         # BẢN NHÁP CHUYỂN ĐỘNG không tiếng -> output/_nhap/intro/nhap.mp4

Ra: output/_nhap/<chu-de>/xem-thu.jpg — MỞ RA XEM BẰNG MẮT, đừng tin mỗi con số.
Nháp mới đè nháp cũ (nháp không phải bản giao). Bản dựng xong có tiếng thì chạy run.py.

Công cụ tự dựng `timeline.json` + `cfg.json` GIẢ từ `script.py` (ước thời lượng theo số từ),
nên mốc phụ đề chỉ gần đúng. Bố cục, màu, hình động thì đúng y như bản thật.

Ngoài ra nó đo trước hai thứ hay làm hỏng bản dựng thật:
  - độ sáng trung bình phải trên 45, không thì `check.py` coi như khung hình không có hình;
  - mép trên và mép dưới phải sáng hơn 24, không thì `fbcheck.py` báo video có đường viền đen.
"""
import glob
import io
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paths  # noqa: E402
SPW = 0.296      # giây mỗi từ của giọng 11max, đo trên các phim đã dựng
PAD = 1.2        # khoảng lặng trước + sau mỗi mục
MIN_LUM = 45     # ngưỡng của check.py
EDGE_LUM = 24    # ngưỡng dò viền của fbcheck.py (cropdetect limit=24)
BEATS = []       # mốc gần cuối mỗi beat (video ngắn dạng reel.js)


def fake_timeline(topic, work):
    sys.path.insert(0, HERE)
    import docfilm
    S, _, C = docfilm.load(topic)
    items, t = [], 0.0
    for i, s in enumerate(S):
        ws = s['show'].split()
        d = len(ws) * SPW
        items.append(dict(s, idx=i, start=round(t, 3), dur=round(d + PAD, 3), vo_start=PAD / 2,
                          vo_dur=round(d, 3), mp3='',
                          words=[(round(k * SPW, 3), round((k + 1) * SPW - 0.03, 3), w)
                                 for k, w in enumerate(ws)]))
        t += d + PAD
    json.dump(dict(total=round(t, 3), items=items),
              io.open(os.path.join(work, 'timeline.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = json.load(io.open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    json.dump(dict(credits=creds, era=list(C['era']), marks=C['marks'],
                   slug=C['slug'] or os.path.basename(os.path.abspath(topic.rstrip('\\/'))),
                   brand=C['brand'], site=C['site'], logo=C['logo'], cta=C['cta'],
                   follow=C['follow'], fps=C['fps'], kind=C['kind'], holdcap=True),
              io.open(os.path.join(work, 'cfg.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    chars = sum(len(x['say']) for x in S)
    BEATS[:] = []
    for it in items:
        if it.get('beats'):
            first = 0
            for k, w in enumerate(it['words']):
                if w[2][-1] in '.?!' or k == len(it['words']) - 1:
                    a, b = it['words'][first][0], w[1]
                    BEATS.append(round(it['start'] + it['vo_start'] + a + (b - a) * 0.86, 2))
                    first = k + 1
    print('%d mục, %.1f giây (ước), lời đọc %d ký tự ≈ %d credit 11max'
          % (len(S), t, chars, round(chars * 1.15)))
    return t


def sheet(src, path, times):
    from PIL import Image, ImageDraw
    cw, chh, cols = 300, 533, 5
    rows = (len(src) + cols - 1) // cols
    sh = Image.new('RGB', (cols * cw, rows * (chh + 20)), (24, 24, 28))
    d = ImageDraw.Draw(sh)
    for n, p in enumerate(src):
        im = Image.open(p).convert('RGB').resize((cw - 6, chh - 6))
        x, y = (n % cols) * cw, (n // cols) * (chh + 20)
        sh.paste(im, (x + 3, y + 3))
        d.text((x + 6, y + chh + 3), 't=%.1fs' % times[n], fill=(240, 230, 200))
    sh.save(path, quality=92)


def measure(src, times):
    import numpy as np
    from PIL import Image
    print('\n== ĐO TRƯỚC ==')
    lum, tops, bots = [], [], []
    for p in src:
        a = np.asarray(Image.open(p).convert('L'), dtype=np.float32)
        lum.append(a.mean())
        rows = a.mean(axis=1)
        tops.append(rows[:8].mean())
        bots.append(rows[-8:].mean())
    mean = sum(lum) / len(lum)
    print('  độ sáng từng khung:', ' '.join('%.0f' % x for x in lum))
    ok = mean > MIN_LUM
    print('  %s độ sáng trung bình %.1f (check.py cần > %d)'
          % ('ĐẠT  ' if ok else 'HỎNG ', mean, MIN_LUM))

    # cropdetect của fbcheck chạy với reset=0: nó GỘP vùng sáng của mọi khung lấy mẫu,
    # nên chỉ báo viền khi mép tối ở TẤT CẢ các khung. Đo từng khung sẽ báo nhầm.
    top, bot = max(tops), max(bots)
    edge_ok = min(top, bot) >= EDGE_LUM
    # fbcheck lấy mẫu 5 giây một khung. Lấy thưa hơn nhiều thì phép gộp này không so sánh được.
    spacing = (times[-1] - times[0]) / max(1, len(times) - 1)
    if spacing > 6:
        print('  (bỏ qua) mép sáng nhất: trên %.0f, dưới %.0f — lấy mẫu %.0f giây một khung,'
              ' quá thưa để đoán fbcheck. Chạy lại với --n lớn hơn nếu cần biết.' % (top, bot, spacing))
        return ok
    print('  %s mép sáng nhất: trên %.0f, dưới %.0f (fbcheck cần ≥ %d ở ít nhất một khung)'
          % ('ĐẠT  ' if edge_ok else 'HỎNG ', top, bot, EDGE_LUM))
    if not edge_ok:
        print('          làm sáng nền ở mép, hoặc giảm độ đậm của #btm / #ovsh trong player.html')
    return ok and edge_ok


def draft(topic, work, total):
    """Dựng cả video với giọng GIẢ (im lặng) để xem chuyển cảnh trước khi tốn credit."""
    import shutil
    import wave
    import run
    run.limit_cpu()
    with wave.open(os.path.join(work, 'audio_mix.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(bytes(2 * int(total * 44100 + 44100)))
    if subprocess.call([sys.executable, 'render.py', topic, work, '--vert'], cwd=HERE) != 0:
        raise SystemExit('dựng bản nháp hỏng')
    mp4 = sorted(glob.glob(os.path.join(work, '*-doc.mp4')), key=os.path.getmtime)[-1]
    os.makedirs(paths.draft_dir(topic), exist_ok=True)
    path = os.path.join(paths.draft_dir(topic), 'nhap.mp4')
    shutil.copy(mp4, path)
    print('\nbản nháp không tiếng:', path)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')     # thông báo SystemExit đi qua stderr
    if len(sys.argv) < 2:
        print(__doc__)
        return
    topic = os.path.abspath(sys.argv[1].rstrip('\\/'))
    flags = sys.argv[2:]
    work = os.path.join(tempfile.gettempdir(), 'prev_' + os.path.basename(topic))
    os.makedirs(work, exist_ok=True)
    import tai_nguyen                            # mockup tự dựng + clip/ảnh tự tải (miễn phí)
    left = tai_nguyen.ensure(topic)
    if left:
        raise SystemExit('thiếu hình %s (xem: python tai_nguyen.py %s)' % (', '.join(left), topic))
    total = fake_timeline(topic, work)

    if '--at' in flags:
        times = [float(x) for x in flags[flags.index('--at') + 1].split(',')]
    else:
        n = int(flags[flags.index('--n') + 1]) if '--n' in flags else 9
        times = [round(i * total / max(1, n - 1) * 0.985, 2) for i in range(n)]
        if BEATS and '--n' not in flags:
            times = [0.0] + BEATS          # khung đầu (ảnh bìa) + mỗi beat một khung

    if '--video' in flags:
        return draft(topic, work, total)

    out = os.path.join(work, 'preview')
    for f in glob.glob(os.path.join(out, 'p_*.png')):
        os.remove(f)
    r = subprocess.call([sys.executable, 'render.py', topic, work, '--vert',
                         '--preview', ','.join(str(t) for t in times)], cwd=HERE)
    if r != 0:
        raise SystemExit('dựng khung xem thử hỏng (mã %d)' % r)

    src = sorted(glob.glob(os.path.join(out, 'p_*.png')))
    if len(src) != len(times):
        raise SystemExit('chụp được %d / %d khung' % (len(src), len(times)))
    os.makedirs(paths.draft_dir(topic), exist_ok=True)
    path = os.path.join(paths.draft_dir(topic), 'xem-thu.jpg')
    sheet(src, path, times)
    good = measure(src, times)
    print('\nbảng khung hình:', path)
    print('MỞ RA XEM BẰNG MẮT — máy đo được độ sáng, không đọc được chữ bị đè lên nhau.')
    if not good:
        raise SystemExit('\nSửa hình trước khi tạo giọng đọc, đừng tốn credit rồi mới phát hiện.')


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
"""Tách khung hình các đoạn video của một chủ đề để reel.js vẽ từng khung.

  python clips.py <chu-de> <thu-muc-site>      # render.py tự gọi, thường không cần chạy tay

Đầu vào : <chu-de>/assets/clips/<khóa>.mp4 (hoặc .mov/.webm), khai trong script.py bằng
          beat clip='khóa' hoặc cuts=[dict(clip='khóa', ss=giây)].
Đầu ra  : <site>/assets/clips/<khóa>/00001.jpg ... (1080x1920, cắt kín khung dọc, đúng fps của phim)
          <site>/assets/clips/index.json  {khóa: số khung}
Chỉ tách lại khi file video hoặc ss/fps đổi, nên dựng lại không tốn thời gian.
Mỗi đoạn lấy tối đa MAX_SEC giây kể từ ss: luật video ngắn cho một cảnh động tối đa 6 giây.
"""
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_SEC = 7.0
EXTS = ('.mp4', '.mov', '.webm', '.mkv', '.m4v', '.ogv')


def find_clip(topic, key):
    for e in EXTS:
        p = os.path.join(topic, 'assets', 'clips', key + e)
        if os.path.exists(p):
            return p
    return None


def wanted(S):
    """{khóa: (ss, cx)} cho mọi clip trong kịch bản. Một khóa chỉ được dùng một lần (luật không lặp hình).
    cx 0..1 = chỗ đặt khung cắt theo chiều ngang (0 mép trái, 0.5 giữa) cho clip quay ngang."""
    out = {}
    for x in S:
        for b in x.get('beats') or []:
            for c in [b] + list(b.get('cuts') or []):
                if c.get('clip'):
                    out.setdefault(c['clip'], (float(c.get('ss') or 0), float(c.get('cx', 0.5))))
    return out


def extract(topic, site, S, fps):
    from render import ff
    dst = os.path.join(site, 'assets', 'clips')
    os.makedirs(dst, exist_ok=True)
    idx_path = os.path.join(dst, 'index.json')
    index = json.load(open(idx_path, encoding='utf-8')) if os.path.exists(idx_path) else {}
    missing = []
    for key, (ss, cx) in wanted(S).items():
        src = find_clip(topic, key)
        if not src:
            missing.append(key)
            continue
        out = os.path.join(dst, key)
        stamp = '%s|%s|%s|%s|%s' % (os.path.getsize(src), int(os.path.getmtime(src)), ss, fps, cx)
        old = index.get(key) or {}
        if old.get('stamp') == stamp and len(glob.glob(os.path.join(out, '*.jpg'))) == old.get('n'):
            continue
        os.makedirs(out, exist_ok=True)
        for f in glob.glob(os.path.join(out, '*.jpg')):
            os.remove(f)
        vf = ('fps=%s,scale=1080:1920:force_original_aspect_ratio=increase,'
              'crop=1080:1920:(iw-1080)*%s:(ih-1920)/2,setsar=1' % (fps, cx))
        cmd = [ff('ffmpeg'), '-v', 'error', '-y', '-ss', str(ss), '-t', str(MAX_SEC), '-i', src,
               '-an', '-vf', vf, '-q:v', '3', os.path.join(out, '%05d.jpg')]
        if subprocess.call(cmd) != 0:
            raise SystemExit('FFmpeg không tách được khung của %s' % src)
        n = len(glob.glob(os.path.join(out, '*.jpg')))
        if not n:
            raise SystemExit('%s không ra khung nào (ss=%s có vượt quá độ dài video?)' % (src, ss))
        index[key] = dict(n=n, stamp=stamp)
        print('clip     : %s -> %d khung' % (key, n))
    if missing:
        raise SystemExit('thiếu đoạn video: ' + ', '.join('assets/clips/%s.mp4' % k for k in missing) +
                         '\n  (xem tai-nguyen.json của chủ đề: đoạn nào bạn tự quay, đoạn nào tải về)')
    json.dump(index, open(idx_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return {k: v['n'] for k, v in index.items()}


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.path.insert(0, HERE)
    import docfilm
    topic, site = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    S, _, C = docfilm.load(topic)
    extract(topic, site, S, C['fps'])


if __name__ == '__main__':
    main()

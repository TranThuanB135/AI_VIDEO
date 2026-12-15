# -*- coding: utf-8 -*-
"""Tạo giọng đọc 11max cho reel robot vụng tay. TỐN CREDIT (khoảng 970).

Chạy trên máy có khóa 11max (AI_VIDEO\\Keys\\key.txt):
  1. Chép thư mục robot-vung-tay vào AI_VIDEO (cạnh thư mục doc).
  2. cd AI_VIDEO\\robot-vung-tay
  3. python giong.py              -> tạo giong.mp3 và moc.json
  4. python make_reel_robot_tay.py robot-vung-tay.mp4 giong.mp3 moc.json
     (cần: pip install pycairo numpy pillow, và ffmpeg)
Chạy lại giong.py không tốn thêm credit: bản đọc được nhớ trong build/tts11max.
"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'doc')); sys.path.insert(0, HERE)
import tts_11max as T
from lines import LINES

CONF = dict(voice='11max:minimax:4a8dd237-7f2d-4419-a48a-cfd6bfd1f914', tts_model='speech-2.8-hd', tts_speed=1.0)
GAP = 0.3
ff = shutil.which('ffmpeg'); fp = shutil.which('ffprobe')
if not ff or not fp: sys.exit('Không thấy ffmpeg/ffprobe trong PATH')

texts = [l[0] for l in LINES]
T.preflight(texts, CONF, HERE)
build = os.path.join(HERE, 'build'); os.makedirs(build, exist_ok=True)
wavs = []
for i, t in enumerate(texts):
    mp3 = os.path.join(build, 'dong%02d.mp3' % (i + 1))
    T.synth(t, mp3, CONF, HERE)
    wav = mp3[:-4] + '.wav'
    subprocess.check_call([ff, '-y', '-loglevel', 'error', '-i', mp3, '-ar', '44100', '-ac', '2', wav])
    wavs.append(wav)
sil = os.path.join(build, 'lang.wav')
subprocess.check_call([ff, '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(GAP), sil])
lst = os.path.join(build, 'ds.txt'); spans = []; t0 = 0.15
lead = os.path.join(build, 'dau.wav')
subprocess.check_call([ff, '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', '0.15', lead])
with open(lst, 'w', encoding='utf-8') as f:
    f.write("file '%s'\n" % lead.replace('\\', '/'))
    for w in wavs:
        d = float(subprocess.check_output([fp, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', w]))
        spans.append([round(t0, 3), round(t0 + d, 3)]); t0 += d + GAP
        f.write("file '%s'\n" % w.replace('\\', '/')); f.write("file '%s'\n" % sil.replace('\\', '/'))
subprocess.check_call([ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'libmp3lame', '-q:a', '2',
                       os.path.join(HERE, 'giong.mp3')])
json.dump(spans, open(os.path.join(HERE, 'moc.json'), 'w'))
print('xong: giong.mp3 (%.1f giây), moc.json' % t0)

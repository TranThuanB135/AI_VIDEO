# -*- coding: utf-8 -*-
"""Tạo trước giọng đọc theo từng phần, chạy nhiều tiến trình song song cho nhanh.
edge-tts hay trả rỗng ngẫu nhiên nên chạy 3 tiến trình sẽ nhanh hơn hẳn.

  python prefill.py <chu-de> <lam-viec> <k> <n>    # tiến trình thứ k trong n
"""
import asyncio
import json
import os
import sys
import time

import build_audio as ba
import docfilm

sys.stdout.reconfigure(encoding='utf-8')
topic, work, k, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
S, MEDIA, CONF = docfilm.load(topic)
if ba.tts_11max.is_11max(CONF['voice']):
    # chạy song song một dịch vụ tính tiền dễ gửi trùng đoạn
    raise SystemExit('giọng 11max không dùng prefill; chạy thẳng build_audio.py')
os.makedirs(work, exist_ok=True)
for i in range(len(S) - 1 - k, -1, -n):   # đi từ cuối lên, tránh giẫm tiến trình chính
    s = S[i]
    mp3 = os.path.join(work, 'vo_%02d.mp3' % i)
    cache = mp3 + '.json'
    if os.path.exists(cache) and os.path.exists(mp3):
        continue
    try:
        words = asyncio.run(ba.synth(s['say'], mp3, CONF['voice'], CONF['rate']))
        json.dump(words, open(cache, 'w', encoding='utf-8'), ensure_ascii=False)
        print('ok', i, flush=True)
    except Exception as e:
        print('lỗi', i, type(e).__name__, flush=True)
    time.sleep(0.8)

import asyncio, json, os, sys, time
import build_audio as ba
import redmi_note_15 as story
work, k, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for i in range(len(story.S) - 1 - k, -1, -n):   # từ cuối lên, để không giẫm lên tiến trình chính (đi từ đầu xuống)
    sc = story.S[i]; mp3 = os.path.join(work, f'vo_{i:02d}.mp3'); cache = mp3 + '.json'
    if os.path.exists(cache) and os.path.exists(mp3): continue
    try:
        words = asyncio.run(ba.synth(sc['say'], mp3))
        json.dump(words, open(cache, 'w', encoding='utf-8'), ensure_ascii=False); print('ok', i, flush=True)
    except Exception as e:
        print('lỗi', i, e, flush=True)
    time.sleep(1)

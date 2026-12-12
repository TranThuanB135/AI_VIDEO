# -*- coding: utf-8 -*-
"""
Bước 1 của dựng video: giọng đọc từng cảnh (edge-tts, CHỈ ĐỂ THỬ), mốc thời gian từng từ cho phụ đề karaoke, dòng thời gian,
rồi trộn âm thanh: lời đọc + tiếng hiệu ứng + nhạc nền (hai thứ sau do mã tự tổng hợp nên không vướng bản quyền).
  python build_audio.py <thư-mục-làm-việc>
Ra: <work>/timeline.json, <work>/audio_mix.wav
"""
import asyncio
import glob
import json
import os
import subprocess
import sys
import time
import wave

import numpy as np

import edge_tts
import redmi_note_15 as story

SR = 44100
VOICE = 'vi-VN-HoaiMyNeural'


def ff(name):
    hits = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\\' + name + '.exe'))
    return hits[0] if hits else name


FFMPEG, FFPROBE = ff('ffmpeg'), ff('ffprobe')


async def synth(text, mp3):
    for attempt in range(40):
        try:
            words = []
            comm = edge_tts.Communicate(text, VOICE, rate='+2%', boundary='WordBoundary')
            with open(mp3, 'wb') as f:
                async for ch in comm.stream():
                    if ch['type'] == 'audio':
                        f.write(ch['data'])
                    elif ch['type'] == 'WordBoundary':
                        words.append((ch['offset'] / 1e7, ch['duration'] / 1e7, ch['text']))
            if os.path.getsize(mp3) > 2000 and words:
                return words
        except Exception:
            pass
        await asyncio.sleep(1.0 + min(attempt, 8) * 0.7)
    raise RuntimeError('Không lấy được giọng đọc: ' + text[:50])


def duration(path):
    return float(subprocess.check_output([FFPROBE, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode().strip())


def load_mono(path):
    raw = subprocess.check_output([FFMPEG, '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'])
    return np.frombuffer(raw, dtype=np.float32).copy()


def map_display(spoken, show):
    """Gán mốc thời gian của các từ ĐỌC cho các từ HIỆN: bằng nhau thì 1-1, khác thì chia theo độ dài ký tự."""
    disp = show.split()
    if len(spoken) == len(disp):
        return [(s[0], s[0] + s[1], d) for s, d in zip(spoken, disp)]
    t0, t1 = spoken[0][0], spoken[-1][0] + spoken[-1][1]
    total = sum(len(d) + 1 for d in disp)
    out, acc = [], 0
    for d in disp:
        a = t0 + (t1 - t0) * acc / total
        acc += len(d) + 1
        b = t0 + (t1 - t0) * acc / total
        out.append((a, b, d))
    return out


# ---- âm thanh tổng hợp ----
def env(n, a=0.01, r=0.2):
    e = np.ones(n, dtype=np.float32)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] = np.linspace(1, 0, nr)
    return e


def whoosh(dur=0.55, vol=0.16):
    n = int(dur * SR)
    rng = np.random.default_rng(7)
    x = rng.standard_normal(n).astype(np.float32)
    # bộ lọc thông dải quét: nhân hai sóng để mô phỏng quét tần số
    k = np.cumsum(x) / 120.0
    k -= np.convolve(k, np.ones(900) / 900, mode='same')
    k *= np.sin(np.linspace(0, np.pi, n)) ** 2
    return (k / (np.max(np.abs(k)) + 1e-6) * vol).astype(np.float32)


def chime(vol=0.18):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((880, 3.0), (1318.5, 3.6), (1760, 4.5)))
    return (y / 3 * vol).astype(np.float32)


def click(vol=0.07):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * np.exp(-t * 90) * vol).astype(np.float32)


def music(total_s, vol=0.085):
    n = int(total_s * SR)
    t = np.arange(n) / SR
    bpm = 84
    beat = 60 / bpm
    prog = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66), (164.81, 207.65, 246.94)]  # Am, F, G, E
    out = np.zeros(n, dtype=np.float32)
    bar = beat * 4
    for i in range(int(total_s / bar) + 1):
        a, b = int(i * bar * SR), min(n, int((i + 1) * bar * SR))
        if a >= n:
            break
        seg_t = t[a:b] - t[a]
        ch = prog[i % 4]
        pad = sum(np.sin(2 * np.pi * f * seg_t) + 0.4 * np.sin(2 * np.pi * f * 2 * seg_t + 0.3) for f in ch) / 6
        pad *= np.minimum(1, seg_t / 0.6) * np.minimum(1, (bar - seg_t) / 0.6)
        out[a:b] += pad.astype(np.float32) * 0.9
        for k in range(8):   # nốt gảy nhẹ, thang năm âm
            f = ch[k % 3] * (2 if k % 2 else 1)
            s0 = int((i * bar + k * beat / 2) * SR)
            nn = int(0.45 * SR)
            if s0 + nn > n:
                continue
            tt = np.arange(nn) / SR
            out[s0:s0 + nn] += (np.sin(2 * np.pi * f * 2 * tt) * np.exp(-tt * 7) * 0.25).astype(np.float32)
        kb = int(i * bar * SR)
        for q in range(4):   # nhịp trống rất nhẹ
            s0 = kb + int(q * beat * SR)
            nn = int(0.18 * SR)
            if s0 + nn > n:
                continue
            tt = np.arange(nn) / SR
            out[s0:s0 + nn] += (np.sin(2 * np.pi * (90 - 40 * tt / 0.18) * tt) * np.exp(-tt * 20) * 0.5).astype(np.float32)
    fade = np.minimum(1, t / 3) * np.minimum(1, (total_s - t) / 4)
    return (out / (np.max(np.abs(out)) + 1e-6) * vol * fade).astype(np.float32)


def main(work):
    os.makedirs(work, exist_ok=True)
    scenes = story.S
    items, t = [], 0.0
    # thẻ mở đầu
    items.append(dict(type='title', start=0.0, dur=3.2, ch=0))
    t = 3.2
    chapter_starts = {}
    for i, sc in enumerate(scenes):
        mp3 = os.path.join(work, f'vo_{i:02d}.mp3')
        cache = mp3 + '.json'
        if os.path.exists(cache) and os.path.exists(mp3):
            words = [tuple(w) for w in json.load(open(cache, encoding='utf-8'))]
        else:
            words = asyncio.run(synth(sc['say'], mp3))
            json.dump(words, open(cache, 'w', encoding='utf-8'), ensure_ascii=False)
            time.sleep(1.0)
        d = duration(mp3)
        vo_start = 0.55
        if sc['type'] == 'chapter':
            dur = max(2.9, d + vo_start + 0.9)
            chapter_starts.setdefault(sc['ch'], t)
        elif sc['module'][0] == 'end':
            dur = d + vo_start + 3.0
        else:
            dur = max(7.0, d + vo_start + 1.1)
        items.append(dict(sc, idx=i, start=round(t, 3), dur=round(dur, 3), vo_start=vo_start, vo_dur=d, mp3=mp3,
                          words=[(round(a, 3), round(b, 3), w) for a, b, w in map_display(words, sc['show'])]))
        t += dur
        print(f'cảnh {i + 1}/{len(scenes)} {d:.1f}s', flush=True)
    total = t
    # mốc chương
    ends = {}
    chs = sorted(chapter_starts)
    for k, c in enumerate(chs):
        ends[c] = chapter_starts[chs[k + 1]] if k + 1 < len(chs) else total
    for it in items:
        if it['type'] == 'chapter':
            it['range'] = [round(chapter_starts[it['ch']], 1), round(ends[it['ch']], 1)]
    json.dump(dict(total=round(total, 3), items=items, chapter_starts={str(k): v for k, v in chapter_starts.items()}, chapter_ends={str(k): v for k, v in ends.items()}),
              open(os.path.join(work, 'timeline.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    # trộn âm thanh
    n = int((total + 1) * SR)
    vo = np.zeros(n, dtype=np.float32)
    sfx = np.zeros(n, dtype=np.float32)
    wh, ch, ck = whoosh(), chime(), click()

    def put(buf, arr, at):
        a = int(at * SR)
        buf[a:a + len(arr)] += arr[:max(0, n - a)]

    put(sfx, ch, 0.15)
    for it in items[1:]:
        if it['type'] == 'chapter':
            put(sfx, ch, it['start'] + 0.05)
        else:
            put(sfx, wh, it['start'] + 0.02)
            for k in (0.20, 0.45, 0.70):   # tiếng click khi mỗi ý "Trọng tâm" hiện
                put(sfx, ck, it['start'] + it['dur'] * k)
        a = load_mono(it['mp3'])
        put(vo, a, it['start'] + it['vo_start'])
    vo *= 0.95 / (np.max(np.abs(vo)) + 1e-6)
    mus = music(total + 1)
    # nhạc nhỏ đi khi có lời đọc
    duck = np.ones(n, dtype=np.float32)
    for it in items[1:]:
        a = int((it['start'] + it['vo_start']) * SR)
        b = int((it['start'] + it['vo_start'] + it['vo_dur']) * SR)
        duck[a:b] = 0.55
    k = int(0.25 * SR)   # làm mượt đường nhỏ nhạc bằng trung bình trượt (cộng dồn, O(n))
    cs = np.cumsum(np.concatenate([[0], duck]), dtype=np.float64)
    lo = np.maximum(np.arange(n) - k // 2, 0); hi = np.minimum(np.arange(n) + k // 2, n)
    duck = ((cs[hi] - cs[lo]) / np.maximum(hi - lo, 1)).astype(np.float32)
    mix = vo + sfx + mus[:n] * duck
    mix *= 0.89 / (np.max(np.abs(mix)) + 1e-6)
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(work, 'audio_mix.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('xong âm thanh', round(total, 1), 'giây')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1])

# -*- coding: utf-8 -*-
"""
Bước 2: giọng thuyết minh + mốc từng từ cho phụ đề + nhạc nền + tiếng chuyển cảnh, rồi trộn lại.
Nhạc và tiếng hiệu ứng do mã TỰ TỔNG HỢP nên không vướng bản quyền.

  python build_audio.py <chu-de> <thu-muc-lam-viec>

Ra: <lam-viec>/timeline.json, <lam-viec>/cfg.json, <lam-viec>/audio_mix.wav
Bản đọc từng đoạn được nhớ ở <lam-viec>/vo_NN.mp3 — ĐỔI `rate` HOẶC `voice` thì phải xóa chúng đi.
Giọng 11max (voice='11max:...') nhớ riêng ở <chu-de>/build/tts11max theo nội dung và thiết lập, xem tts_11max.py.
"""
import asyncio
import glob
import json
import os
import shutil
import subprocess
import sys
import time
import wave

import numpy as np

import edge_tts
import docfilm
import tts_11max

SR = 44100


def ff(name):
    """FFmpeg cài qua winget trên Windows nằm ngoài PATH; Linux/macOS thì lấy trong PATH."""
    if os.name == 'nt':
        hits = glob.glob(os.path.expandvars(
            r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\\' + name + '.exe'))
        if hits:
            return hits[0]
    return shutil.which(name) or name


FFMPEG, FFPROBE = ff('ffmpeg'), ff('ffprobe')


async def synth(text, mp3, voice, rate):
    """edge-tts hay trả rỗng ngẫu nhiên: thử lại có giãn cách."""
    for attempt in range(40):
        try:
            words = []
            comm = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary')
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
    raise RuntimeError('không lấy được giọng đọc: ' + text[:60])


def duration(path):
    return float(subprocess.check_output(
        [FFPROBE, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode().strip())


def load_mono(path):
    raw = subprocess.check_output([FFMPEG, '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1',
                                   '-ar', str(SR), '-'])
    return np.frombuffer(raw, dtype=np.float32).copy()


def map_display(spoken, show):
    """Gán mốc thời gian của từ ĐỌC cho từ HIỆN (số đọc bằng chữ -> hiện bằng chữ số)."""
    disp = show.split()
    if len(spoken) == len(disp):
        return [(s[0], s[0] + s[1], d) for s, d in zip(spoken, disp)]
    t0, t1 = spoken[0][0], spoken[-1][0] + spoken[-1][1]
    total = sum(len(d) + 1 for d in disp)
    out, acc = [], 0
    for d in disp:
        a = t0 + (t1 - t0) * acc / total
        acc += len(d) + 1
        out.append((a, t0 + (t1 - t0) * acc / total, d))
    return out


# ── âm thanh tổng hợp: nhạc thưa, KHÔNG có bè trầm kéo dài ──
# Bản đầu dùng hợp âm sine kéo dài + trống trầm đều nhịp -> nghe như tiếng "o o o o" suốt phim.
# Nay là những nốt gảy tắt dần, có khoảng lặng giữa các nốt.
def pluck(f, vol=1.0, dur_s=2.6, decay=2.3):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    y = np.zeros(n, dtype=np.float32)
    for h, a, d in ((1, 1.00, decay), (2, 0.26, decay * 1.6), (3, 0.10, decay * 2.3), (4.01, 0.04, decay * 3.0)):
        y += (np.sin(2 * np.pi * f * h * t) * np.exp(-t * d) * a).astype(np.float32)
    y *= np.minimum(1, t / 0.010)          # vào nốt mềm, tránh tiếng cộp
    return (y / (np.max(np.abs(y)) + 1e-6) * vol).astype(np.float32)


def music(total_s, vol=0.055):
    """Nốt gảy thưa trên vòng hợp âm Dm - Bb - F - C. Không bè trầm, không nhịp trống."""
    n = int(total_s * SR) + SR
    out = np.zeros(n, dtype=np.float32)
    prog = [(146.83, 174.61, 220.00, 293.66), (116.54, 174.61, 233.08, 293.66),
            (174.61, 220.00, 261.63, 349.23), (130.81, 196.00, 261.63, 329.63)]
    offs = [(0.00, 0, 1.00), (1.70, 2, 0.62), (3.10, 1, 0.74), (5.40, 3, 0.52),
            (7.00, 0, 0.80), (9.20, 2, 0.46), (10.60, 1, 0.58)]
    bar = 12.8
    for i in range(int(total_s / bar) + 2):
        ch = prog[i % 4]
        for off, k, amp in offs:
            a = int((i * bar + off) * SR)
            if a >= n:
                break
            seg = pluck(ch[k], amp)
            end = min(n, a + len(seg))
            out[a:end] += seg[:end - a]
    t = np.arange(n) / SR
    fade = np.minimum(1, t / 4.0) * np.minimum(1, (total_s - t) / 5.0)
    return (out / (np.max(np.abs(out)) + 1e-6) * vol * np.clip(fade, 0, 1)).astype(np.float32)


def riser(dur=1.5, vol=0.10):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 150 + 420 * (t / dur) ** 2
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / dur) ** 2
    rng = np.random.default_rng(3)
    y += rng.standard_normal(n) * 0.25 * (t / dur) ** 3
    return (y / (np.max(np.abs(y)) + 1e-6) * vol).astype(np.float32)


def impact(vol=0.16):
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * 52 * t) + 0.5 * np.sin(2 * np.pi * 78 * t)) * np.exp(-t * 2.4)
    y += np.sin(2 * np.pi * 196 * t) * np.exp(-t * 7) * 0.3
    return (y / (np.max(np.abs(y)) + 1e-6) * vol).astype(np.float32)


def page(vol=0.05):
    n = int(0.42 * SR)
    rng = np.random.default_rng(11)
    x = rng.standard_normal(n).astype(np.float32)
    k = np.cumsum(x) / 90.0
    k -= np.convolve(k, np.ones(700) / 700, mode='same')
    k *= np.sin(np.linspace(0, np.pi, n)) ** 3
    return (k / (np.max(np.abs(k)) + 1e-6) * vol).astype(np.float32)


def whoosh(vol=0.06):
    n = int(0.32 * SR)
    x = np.random.default_rng(7).standard_normal(n).astype(np.float32)
    k = np.convolve(x, np.ones(14) / 14, mode='same') - np.convolve(x, np.ones(120) / 120, mode='same')
    k *= np.linspace(0, 1, n) ** 2 * np.clip((1 - np.linspace(0, 1, n)) * 7, 0, 1)
    return (k / (np.max(np.abs(k)) + 1e-6) * vol).astype(np.float32)


CARDS = ('chapter', 'title', 'outro')


def _giong(conf, item):
    """Thiết lập giọng của một mục: thêm cảm xúc nếu mục có shot(cam=...) (17/12/2026)."""
    return dict(conf, tts_emotion=item.get('cam') or '')


def main(topic, work):
    sys.stdout.reconfigure(encoding='utf-8')
    S, MEDIA, CONF = docfilm.load(topic)
    os.makedirs(work, exist_ok=True)
    items, t = [], 0.0
    paid = tts_11max.is_11max(CONF['voice'])
    if paid:
        tts_11max.preflight([s['say'] for s in S], CONF, topic, [_giong(CONF, s) for s in S])
    to_display = tts_11max.map_display if paid else map_display
    for i, s in enumerate(S):
        mp3 = os.path.join(work, 'vo_%02d.mp3' % i)
        cache = mp3 + '.json'
        if paid:
            # Không tin bộ nhớ theo số thứ tự: bộ nhớ của 11max tính theo chữ + thiết lập.
            if os.path.exists(cache):
                os.remove(cache)       # để lần sau đổi về edge-tts không dùng nhầm bản 11max
            words = tts_11max.synth(s['say'], mp3, _giong(CONF, s), topic)
        elif os.path.exists(cache) and os.path.exists(mp3):
            words = [tuple(w) for w in json.load(open(cache, encoding='utf-8'))]
        else:
            words = asyncio.run(synth(s['say'], mp3, CONF['voice'], CONF['rate']))
            json.dump(words, open(cache, 'w', encoding='utf-8'), ensure_ascii=False)
            time.sleep(0.8)
        d = duration(mp3)
        # nhịp phim tài liệu: chừa khoảng lặng trước và sau lời đọc
        card_like = s['type'] in CARDS
        vo_start = 0.70 if card_like else 0.40
        tail = 0.90 if card_like else 0.60
        if s['type'] == 'outro':
            tail = 2.80            # để người xem kịp đọc lời kêu gọi
        if i == len(S) - 1:
            tail += 1.40           # cảnh kết: để hình mờ dần về đen cho gọn
        if CONF['kind'] == 'short':
            # video ngắn: khoảng lặng thừa ở cuối là chỗ người xem lướt đi
            tail = (1.20 if s['type'] == 'outro' else 0.45)
            if s.get('beats') and s['type'] == 'outro':
                vo_start = 0.15    # thẻ cuối dạng beat không có chữ phải chờ: hỏi luôn, đừng bỏ trống 1 giây
        dur = d + vo_start + tail
        items.append(dict(s, idx=i, start=round(t, 3), dur=round(dur, 3), vo_start=vo_start,
                          vo_dur=d, mp3=mp3,
                          words=[(round(a, 3), round(b, 3), w) for a, b, w in to_display(words, s['show'])]))
        t += dur
        print('%d/%d  %5.1fs  %s' % (i + 1, len(S), d, s['type']), flush=True)
    total = t

    creds = {}
    cf = os.path.join(docfilm.assets_dir(topic), 'credits.json')
    if os.path.exists(cf):
        for k, v in json.load(open(cf, encoding='utf-8')).items():
            # Ảnh AI (tao_hinh.py, hinh_ai.py) tự ghi dòng nguồn riêng ('short'); còn lại ghi tên file + giấy phép + nguồn.
            src = v.get('src') or 'Wikimedia Commons'          # Pexels, Pixabay, AI...
            name = (v.get('title') or k).replace('File:', '')
            creds[k] = dict(v, short=v.get('short') or '%s · %s · %s' % (name, v.get('lic', ''), src))

    json.dump(dict(total=round(total, 3), items=items),
              open(os.path.join(work, 'timeline.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    cfg = dict(credits=creds, era=list(CONF['era']), marks=CONF['marks'],
               slug=CONF['slug'] or os.path.basename(os.path.abspath(topic).rstrip('/').rstrip('\\')),
               brand=CONF['brand'], site=CONF['site'], logo=CONF['logo'],
               cta=CONF['cta'], follow=CONF['follow'], fps=CONF['fps'], kind=CONF['kind'],
               the_cuoi=bool(CONF['the_cuoi']) and CONF['kind'] == 'short', the_cuoi_chu=CONF['the_cuoi_chu'],
               the_cuoi_giay=CONF['the_cuoi_giay'])
    if paid:
        cfg['holdcap'] = True      # 11max ngắt câu dài: giữ dòng phụ đề vừa đọc trong khoảng nghỉ
    json.dump(cfg, open(os.path.join(work, 'cfg.json'), 'w', encoding='utf-8'), ensure_ascii=False)

    # ── trộn ──
    n = int((total + 2) * SR)
    vo = np.zeros(n, dtype=np.float32)
    sfx = np.zeros(n, dtype=np.float32)
    ris, imp, pg = riser(), impact(), page()

    def put(buf, arr, at_s):
        a = int(at_s * SR)
        if a < 0 or a >= n:
            return
        end = min(n, a + len(arr))
        buf[a:end] += arr[:end - a]

    wh = whoosh()
    am = np.zeros(n, dtype=np.float32)       # âm thanh tự tạo chèn vào lời (conf am_thanh), không bị nhạc nền làm nhỏ
    for spec in CONF.get('am_thanh') or []:
        wav = load_mono(os.path.join(docfilm.assets_dir(topic), 'am_thanh', spec['tep']))
        for it in items:
            if not it.get('beats') or not it.get('words'):
                continue
            ws, at = it['words'], None
            if spec.get('tu'):
                at = next((a for a, _, w in ws if w == spec['tu']), None)
            elif spec.get('sau_cau'):
                dem = 0
                for a, e, w in ws:
                    if w[-1] in '.?!':
                        dem += 1
                        if dem == spec['sau_cau']:
                            at = e
                            break
            if at is not None:
                put(am, wav * float(spec.get('vol', 1.0)), it['start'] + it['vo_start'] + at + float(spec.get('tre', 0.0)))
                break
        else:
            print('CẢNH BÁO: không tìm được chỗ chèn âm thanh %s' % spec['tep'])
    for it in items:
        if it.get('beats'):
            head = True
            for a, _, w in it['words']:
                if head:
                    put(sfx, wh, it['start'] + it['vo_start'] + a - 0.35)
                head = w[-1] in '.?!'
        elif it['type'] in CARDS:
            put(sfx, ris, max(0, it['start'] - 1.2))
            put(sfx, imp, it['start'] + 0.05)
        else:
            ms = it.get('media') or [None]
            for k, _ in enumerate(ms):
                put(sfx, pg, it['start'] + it['dur'] * (k / max(1, len(ms))) + 0.05)
        put(vo, load_mono(it['mp3']), it['start'] + it['vo_start'])

    vo *= 0.97 / (np.max(np.abs(vo)) + 1e-6)
    mus = music(total + 2)[:n]
    # nhạc nhỏ lại khi có lời: yêu cầu bắt buộc — nhạc phải thấp hơn giọng đọc
    duck = np.ones(n, dtype=np.float32)
    for it in items:
        a = int((it['start'] + it['vo_start'] - 0.35) * SR)
        b = int((it['start'] + it['vo_start'] + it['vo_dur'] + 0.35) * SR)
        duck[max(0, a):min(n, b)] = 0.34
    k = int(0.5 * SR)
    cs = np.cumsum(np.concatenate([[0], duck]), dtype=np.float64)
    lo = np.maximum(np.arange(n) - k // 2, 0)
    hi = np.minimum(np.arange(n) + k // 2, n)
    duck = ((cs[hi] - cs[lo]) / np.maximum(hi - lo, 1)).astype(np.float32)

    mix = vo + sfx + am + mus * duck
    mix *= 0.88 / (np.max(np.abs(mix)) + 1e-6)
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(work, 'audio_mix.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('xong âm thanh %.1f giây = %d phút %02d' % (total, total // 60, total % 60))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

# -*- coding: utf-8 -*-
"""
Cổng kiểm chứng. KHÔNG báo "xong" khi chưa chạy cái này và mọi mục đều ĐẠT.

  python check.py <chu-de>                    # chỉ soát kịch bản và ảnh (chạy được trước khi dựng)
  python check.py <chu-de> <lam-viec>         # soát thêm âm thanh, phụ đề và khung hình đã dựng
  python check.py <chu-de> <lam-viec> --vert  # soát khung hình khổ dọc

Các ngưỡng dưới đây đến từ lỗi đã gặp thật, đừng hạ xuống cho dễ qua.
"""
import glob
import io
import json
import os
import re
import sys

OK, BAD, WARN = [], [], []


def ck(cond, label, detail=''):
    (OK if cond else BAD).append('%-46s %s' % (label, detail))
    print(('  ĐẠT   ' if cond else '  HỎNG  ') + '%-46s %s' % (label, detail))


def warn(cond, label, detail=''):
    """Nên sửa nhưng không chặn: in ra để người làm tự quyết."""
    if cond:
        OK.append('%-46s %s' % (label, detail))
        print('  ĐẠT   %-46s %s' % (label, detail))
    else:
        WARN.append('%-46s %s' % (label, detail))
        print('  LƯU Ý %-46s %s' % (label, detail))


def check_script(topic):
    import docfilm
    S, MEDIA, CONF = docfilm.load(topic)
    short = CONF['kind'] == 'short'
    print('\n== KỊCH BẢN ==')
    n_say = sum(len(x['say'].split()) for x in S)
    wpm = 165 * (1 + int(str(CONF['rate']).rstrip('%')) / 100.0)
    if short:
        # Video ngắn không thể có 8 mục. Thay bằng cổng về thời lượng, vì đó mới là
        # điều kiện thật: dưới 10 giây Facebook không tính tiền, quá 90 giây thì không còn là video ngắn.
        secs = n_say / wpm * 60
        ck(len(S) >= 2, 'số mục', '%d mục, %d từ đọc (~%.0f giây)' % (len(S), n_say, secs))
        ck(10 <= secs <= 90, 'thời lượng video ngắn (ước từ số từ)',
           '~%.0f giây (cần 10-90)' % secs)
    else:
        ck(len(S) >= 8, 'số mục', '%d mục, %d từ đọc (~%.1f phút ở nhịp %s)'
           % (len(S), n_say, n_say / wpm, CONF['rate']))

    # Số trong lời đọc phải viết bằng chữ, không thì máy đọc sai
    digits = [i for i, x in enumerate(S) if re.search(r'\d', x['say'])]
    ck(not digits, 'lời đọc không còn chữ số',
       '' if not digits else 'mục %s còn chữ số trong say=' % digits)

    # Mỗi cảnh nên có từ 2 ảnh để có chuyển cảnh, nếu không hình sẽ ì.
    # Cảnh có fx tự vẽ hình động nên không cần ảnh.
    thin = [i for i, x in enumerate(S)
            if x['type'] == 'scene' and not x.get('fx') and len(x.get('media') or []) < 2]
    warn(not thin, 'mỗi cảnh có ít nhất 2 ảnh',
         '' if not thin else 'mục %s chỉ có 1 ảnh — hình sẽ ì hơn' % thin)

    if short:
        # Khối dữ kiện bị ẩn trong chế độ video ngắn. Đổi thành: cảnh nào cũng phải có hình,
        # bằng ảnh tư liệu hoặc bằng fx tự vẽ — không được để khung trống.
        blank = [i for i, x in enumerate(S)
                 if x['type'] == 'scene' and not x.get('fx') and not (x.get('media') or [])]
        ck(not blank, 'cảnh nào cũng có hình (ảnh hoặc fx)', '' if not blank else 'mục %s' % blank)
    else:
        nofact = [i for i, x in enumerate(S) if x['type'] == 'scene' and not (x.get('facts') or [])]
        ck(not nofact, 'cảnh nào cũng có khối dữ kiện', '' if not nofact else 'mục %s' % nofact)

    wrong = []
    for i, x in enumerate(S):
        if x.get('beats'):
            n = len([w for k, w in enumerate(x['show'].split())
                     if w[-1] in '.?!' or k == len(x['show'].split()) - 1])
            if n != len(x['beats']):
                wrong.append('mục %d: %d beat, %d câu' % (i, len(x['beats']), n))
    if any(x.get('beats') for x in S):
        ck(not wrong, 'mỗi câu đúng một beat', '; '.join(wrong))

    has_outro = any(x['type'] == 'outro' for x in S)
    ck(has_outro, 'có thẻ kêu gọi tương tác ở cuối', '' if has_outro else 'thiếu outro()')

    era = CONF['era']
    out_of_range = [i for i, x in enumerate(S) if not (era[0] <= x['year_pos'] <= era[1])]
    ck(not out_of_range, 'year_pos nằm trong khoảng era', '' if not out_of_range else 'mục %s' % out_of_range)

    # Chú thích đăng Facebook: cùng ngưỡng với run.py và fbcheck.py (dưới 380, tính cả nguồn,
    # hashtag, emoji). Soát ở đây để biết sớm, trước khi xem thử hay tốn credit giọng đọc.
    from run import CAPTION_MIN, CAPTION_MAX, caption_length
    tpath = os.path.join(topic, 'title.txt')
    title = ''
    if os.path.exists(tpath):
        with io.open(tpath, encoding='utf-8-sig') as f:
            title = f.read().strip()
    n = caption_length(title)
    ck(bool(title) and CAPTION_MIN <= n <= CAPTION_MAX,
       'title.txt dài %d-%d ký tự' % (CAPTION_MIN, CAPTION_MAX),
       ('%d ký tự' % n) if title else 'thiếu title.txt')

    print('\n== ẢNH TƯ LIỆU ==')
    used = sorted({k for it in S for k in (it.get('media') or [])})
    adir = docfilm.assets_dir(topic)
    cf = os.path.join(adir, 'credits.json')
    creds = json.load(open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    miss = [k for k in used if not os.path.exists(os.path.join(adir, k + '.jpg'))]
    ck(not miss, 'ảnh nào cũng có file', '' if not miss else 'thiếu: ' + ', '.join(miss))
    nolic = [k for k in used if k not in creds]
    ck(not nolic, 'ảnh nào cũng có nguồn + giấy phép',
       '' if not nolic else 'không rõ nguồn: ' + ', '.join(nolic) + ' (phải ghi tay vào credits.json)')
    bad = [k for k in used if k in creds and
           any(b in (creds[k].get('lic') or '').lower()
               for b in ('non-commercial', 'nc-', 'nd-', 'fair use', 'non-free'))]
    ck(not bad, 'không dùng giấy phép cấm dùng lại', '' if not bad else ', '.join(bad))
    # Bảng ảnh chỉ có nghĩa khi phim có dùng ảnh tư liệu; phim toàn hình động thì không có gì để xem.
    if used:
        sheet = os.path.join(adir, '_sheet.jpg')
        ck(os.path.exists(sheet), 'đã ghép bảng ảnh để xem bằng mắt',
           sheet if os.path.exists(sheet) else 'chạy fetch_media.py <chu-de> --sheet rồi XEM')
    else:
        print('  (không dùng ảnh tư liệu — bỏ qua bảng ảnh)')
    return S, CONF


def check_audio(work, short=False):
    import numpy as np
    import wave
    print('\n== ÂM THANH ==')
    wav = os.path.join(work, 'audio_mix.wav')
    if not os.path.exists(wav):
        ck(False, 'có audio_mix.wav', wav)
        return
    w = wave.open(wav, 'rb')
    SR = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    tl = json.load(io.open(os.path.join(work, 'timeline.json'), encoding='utf-8'))

    vs = []
    for it in tl['items']:
        a = int((it['start'] + it['vo_start'] + 0.5) * SR)
        b = int((it['start'] + it['vo_start'] + it['vo_dur'] - 0.5) * SR)
        if b > a:
            vs.append(x[a:b])
    v = np.concatenate(vs)

    # Nhạc đo trên MỌI đoạn không có lời, trừ quanh thẻ chương (ở đó có tiếng dâng và tiếng trầm).
    # Đừng chỉ lấy đuôi mỗi cảnh: đuôi chỉ dài 0,6 giây, mà nhạc thì thưa nên hay rơi trúng khoảng lặng,
    # đo ra mức gần như bằng không và cho một con số chênh lệch vô nghĩa.
    mask = np.ones(len(x), dtype=bool)
    for it in tl['items']:
        a = int((it['start'] + it['vo_start'] - 0.5) * SR)
        b = int((it['start'] + it['vo_start'] + it['vo_dur'] + 0.5) * SR)
        mask[max(0, a):min(len(x), b)] = False
        if it['type'] != 'scene':
            c = int((it['start'] - 1.6) * SR)
            d = int((it['start'] + 2.8) * SR)
            mask[max(0, c):min(len(x), d)] = False
    mask[-int(2 * SR):] = False               # đuôi phim đang mờ dần
    m = x[mask]

    gap = 20 * np.log10(v.std() / (m.std() + 1e-9))
    ck(gap >= 8, 'lời đọc cao hơn nhạc nền',
       '%.1f dB (cần ≥ 8), đo trên %.0f giây không lời' % (gap, len(m) / SR))

    # Phổ của nhạc đo trên CHÍNH bản nhạc engine sinh ra, không đo trên bản trộn:
    # phim gần như kín lời nên chỉ còn vài giây không lời, đo phổ trên đó rất nhiễu.
    import build_audio
    mus = build_audio.music(min(120.0, tl['total']))
    sp = np.abs(np.fft.rfft(mus * np.hanning(len(mus))))
    fr = np.fft.rfftfreq(len(mus), 1 / build_audio.SR)
    low = 100 * sp[fr < 100].sum() / (sp.sum() + 1e-9)
    ck(low < 3, 'nhạc nền không có bè trầm kéo dài',
       '%.1f%% năng lượng dưới 100 Hz (cần < 3%%) — cao là nghe thành tiếng "o o o o"' % low)
    env = np.sqrt(np.convolve(mus.astype(np.float64) ** 2,
                              np.ones(build_audio.SR // 10) / (build_audio.SR // 10), 'same'))
    e = env[build_audio.SR * 5:-build_audio.SR * 5]
    quiet = 100 * (e < 0.2 * e.max()).mean()
    ck(quiet > 40, 'nhạc nền có khoảng lặng giữa các nốt',
       '%.0f%% thời lượng dưới 20%% biên độ đỉnh (cần > 40%%)' % quiet)

    # Đỉnh: không được chạm 0 dBFS (vỡ tiếng) nhưng cũng không nên để phí quỹ âm lượng.
    peak = 20 * np.log10(np.max(np.abs(x)) + 1e-9)
    ck(-0.3 >= peak >= -6, 'đỉnh âm lượng không vỡ tiếng', '%.1f dBFS (cần -6..-0,3)' % peak)
    vrms = 20 * np.log10(v.std() + 1e-9)
    ck(-24 <= vrms <= -12, 'giọng đọc đủ to', '%.1f dBFS (cần -24..-12)' % vrms)
    print('    thời lượng %.1f giây = %d phút %02d' % (tl['total'], tl['total'] // 60, tl['total'] % 60))
    if short:
        # Đo trên bản đã dựng, không phải ước từ số từ. Dưới 10 giây Facebook không tính tiền.
        ck(10 <= tl['total'] <= 90, 'thời lượng thật của video ngắn',
           '%.1f giây (cần 10-90)' % tl['total'])


def check_srt(path):
    print('\n== PHỤ ĐỀ ==')
    if not os.path.exists(path):
        ck(False, 'có file .srt', path)
        return
    txt = io.open(path, encoding='utf-8-sig').read().strip().split('\n\n')

    def sec(s):
        h, m, rest = s.split(':')
        ss, ms = rest.split(',')
        return int(h) * 3600 + int(m) * 60 + int(ss) + int(ms) / 1000

    times = []
    for block in txt:
        lines = block.strip().split('\n')
        if len(lines) >= 2 and '-->' in lines[1]:
            a, b = lines[1].split(' --> ')
            times.append((sec(a), sec(b)))
    ov = [i for i in range(len(times) - 1) if times[i][1] > times[i + 1][0]]
    ck(not ov, 'không có dòng phụ đề chồng nhau', '%d dòng, %d chỗ chồng' % (len(times), len(ov)))
    short = [i for i, (a, b) in enumerate(times) if b - a < 0.3]
    ck(not short, 'không có dòng hiện dưới 0,3 giây', '%d dòng quá ngắn' % len(short))


def check_frames(work, vert, short=False):
    import numpy as np
    from PIL import Image
    fr = os.path.join(work, 'frames' + ('-doc' if vert else ''))
    print('\n== KHUNG HÌNH %s ==' % ('DỌC' if vert else 'NGANG'))
    files = sorted(glob.glob(os.path.join(fr, 'f_*.jpg')))
    if not files:
        ck(False, 'có khung hình đã dựng', fr)
        return
    tl = json.load(io.open(os.path.join(work, 'timeline.json'), encoding='utf-8'))
    cfg = json.load(io.open(os.path.join(work, 'cfg.json'), encoding='utf-8'))
    fps = cfg.get('fps', 24)
    n = int(tl['total'] * fps) + 1
    ck(len(files) >= n, 'dựng đủ khung', '%d / %d' % (len(files), n))

    def lum(p):
        return np.asarray(Image.open(p).convert('L'), dtype=np.float32)

    vals = [lum(files[i]).mean() for i in range(0, len(files), max(1, len(files) // 240))]
    a = np.array(vals)
    # Ảnh không nạp được thì khung chỉ còn chữ trên nền tối: độ sáng tụt hẳn.
    # Với video ngắn toàn hình động thì cũng là cổng đó: nền trống sẽ tối hệt như vậy.
    ck(a.mean() > 45, 'khung hình có hình' if short else 'ảnh tư liệu nạp được',
       'độ sáng trung bình %.0f (cần > 45)' % a.mean())

    mot = []
    for it in tl['items']:
        for f in (0.25, 0.5, 0.75):
            i = int((it['start'] + it['dur'] * f) * fps)
            if i + 6 < len(files):
                mot.append(np.abs(lum(files[i]) - lum(files[i + 6])).mean())
    ck(min(mot) > 0.8, 'không có đoạn đứng hình',
       'chuyển động thấp nhất %.2f, trung bình %.2f (cần > 0,8)' % (min(mot), sum(mot) / len(mot)))

    w, h = Image.open(files[0]).size
    want = (1080, 1920) if vert else (1920, 1080)
    ck((w, h) == want, 'đúng kích thước khung', '%dx%d' % (w, h))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    topic = os.path.abspath(sys.argv[1])
    args = sys.argv[2:]
    vert = '--vert' in args
    work = next((os.path.abspath(a) for a in args if not a.startswith('--')), None)

    _, CONF = check_script(topic)
    short = CONF['kind'] == 'short'
    if work:
        check_audio(work, short)
        # Soát đúng file của bản đang dựng: out/ có thể còn giữ phụ đề bản cũ (ví dụ <slug>-edge.srt)
        named = os.path.join(topic, 'out', (CONF['slug'] or os.path.basename(topic)) + '.srt')
        srt = [named] if os.path.exists(named) else glob.glob(os.path.join(topic, 'out', '*.srt'))
        if srt:
            check_srt(srt[0])
        else:
            print('\n== PHỤ ĐỀ ==')
            ck(False, 'có file .srt trong <chu-de>/out', 'chạy make_srt.py')
        check_frames(work, vert, short)

    print('\n' + '=' * 62)
    print('ĐẠT %d mục, LƯU Ý %d mục, HỎNG %d mục' % (len(OK), len(WARN), len(BAD)))
    if WARN:
        print('\nNên xem lại (không chặn):')
        for x in WARN:
            print('  - ' + x)
    if BAD:
        print('\nPhải sửa trước khi báo xong:')
        for b in BAD:
            print('  - ' + b)
        sys.exit(1)
    print('Tất cả đều đạt.')


if __name__ == '__main__':
    main()

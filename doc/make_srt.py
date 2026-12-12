# -*- coding: utf-8 -*-
"""Xuất phụ đề rời .srt từ timeline (khớp đúng mốc của giọng đọc).
  python make_srt.py <work> <duong-dan-ra.srt>
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')


def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = int(x % 60); ms = int(round((x - int(x)) * 1000))
    if ms == 1000:
        s, ms = s + 1, 0
    return '%02d:%02d:%02d,%03d' % (h, m, s, ms)


def main(work, out):
    tl = json.load(open(os.path.join(work, 'timeline.json'), encoding='utf-8'))
    cues = []
    for it in tl['items']:
        base = it['start'] + it['vo_start']
        g = []
        for w in (it.get('words') or []):
            g.append(w)
            if len(g) >= 9 or w[2].endswith(('.', '?', '!', ':')):
                cues.append([base + g[0][0], base + g[-1][1], ' '.join(x[2] for x in g)])
                g = []
        if g:
            cues.append([base + g[0][0], base + g[-1][1], ' '.join(x[2] for x in g)])
    cues.sort(key=lambda c: c[0])
    # Hai dòng sát nhau quá thì gộp lại: ép hiện tối thiểu nửa giây sẽ làm dòng trước lấn dòng sau.
    merged = []
    for c in cues:
        if merged and c[0] - merged[-1][0] < 0.32:
            merged[-1][1] = max(merged[-1][1], c[1])
            merged[-1][2] = (merged[-1][2] + ' ' + c[2]).strip()
        else:
            merged.append(list(c))
    cues = merged
    out_lines = []
    for i, c in enumerate(cues):
        end = max(c[1] + 0.25, c[0] + 0.5)          # hiện ít nhất nửa giây cho kịp đọc
        if i + 1 < len(cues):
            # Không chồng lên dòng sau. Mức tối thiểu nửa giây phải nhường chỗ cho luật này,
            # nếu không dòng dài tối thiểu sẽ lấn sang dòng kế tiếp.
            end = min(end, cues[i + 1][0] - 0.02)
        end = max(end, c[0] + 0.12)                 # vẫn phải dương
        out_lines.append('\n'.join([str(i + 1), ts(c[0]) + ' --> ' + ts(end), c[2], '']))
    open(out, 'w', encoding='utf-8-sig').write('\n'.join(out_lines))
    print('da ghi', len(out_lines), 'dong phu de vao', out)


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]), sys.argv[2])

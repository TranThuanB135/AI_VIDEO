# -*- coding: utf-8 -*-
"""
Kiểm trước khi đăng Facebook Reels, theo "Danh sách kiểm tra chất lượng" 9 mục trong app (ảnh chụp 10/12/2026).

  python fbcheck.py <thu-muc-giao-hang>      # thư mục có 1 file .mp4 và title.txt (chú thích sẽ dán lên FB)
  python fbcheck.py ../output/an-danh-reel-20261213

Sau khi đăng, đổi tên thư mục thêm đuôi -done (an-danh-reel-20261213-done) để lần sau bị chặn đăng lại.

HỎNG  = đừng đăng, sửa trước.   LƯU Ý = xem lại.   TỰ XEM = máy không kiểm được.
Thoát mã 1 nếu có mục HỎNG. Đạt ở đây không bảo đảm Facebook chấm đạt, và không phải xét duyệt kiếm tiền.
"""
import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from run import BAIT, LINK, CAPTION_MIN, CAPTION_MAX, caption_length  # noqa: E402  (cùng một luật với cổng dựng phim)
from quydinh import MAX_HASHTAGS, SHORT_MIN_SEC, SHORT_MAX_SEC, title_length_rules  # noqa: E402  (ngưỡng dùng chung)
import paths  # noqa: E402

bad = []


def line(state, label, detail=''):
    print('  %-7s %-34s %s' % (state, label, detail))
    if state == 'HỎNG':
        bad.append(label)


def ck(ok, label, detail=''):
    line('ĐẠT' if ok else 'HỎNG', label, detail)


def probe(video):
    r = subprocess.run(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_streams', '-show_format', video],
                       capture_output=True, text=True, encoding='utf-8', check=True)
    return json.loads(r.stdout)


def ffmpeg_log(args):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + args + ['-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stderr


def digest(path):
    h = hashlib.sha1()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def posted_copy(video, folder):
    """Thư mục đuôi -done là video đã đăng. Trả về tên thư mục nếu video này trùng."""
    if folder.rstrip('\\/').endswith('-done'):
        return os.path.basename(folder.rstrip('\\/'))
    size, mine = os.path.getsize(video), None
    for other in [m for d in paths.posted_folders() for m in glob.glob(os.path.join(d, '*.mp4'))]:
        if os.path.getsize(other) != size:
            continue
        mine = mine or digest(video)
        if digest(other) == mine:
            return os.path.basename(os.path.dirname(other))
    return None


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = os.path.abspath(sys.argv[1])
    videos = glob.glob(os.path.join(folder, '*.mp4'))
    if len(videos) != 1:
        raise SystemExit('cần đúng 1 file .mp4 trong %s, thấy %d' % (folder, len(videos)))
    video = videos[0]
    caption_file = os.path.join(folder, 'title.txt')
    caption = ''
    if os.path.exists(caption_file):
        with open(caption_file, encoding='utf-8-sig') as f:
            caption = f.read().strip().replace('\r\n', '\n')

    info = probe(video)
    streams = info['streams']
    v = next((s for s in streams if s['codec_type'] == 'video'), None)
    has_audio = any(s['codec_type'] == 'audio' for s in streams)
    seconds = float(info['format']['duration'])
    w, h = (v['width'], v['height']) if v else (0, 0)

    print('Kiểm trước khi đăng: ' + video)
    print('\n== 9 mục chất lượng của Facebook ==')
    n = caption_length(caption)
    ck(CAPTION_MIN <= n <= CAPTION_MAX, 'chú thích dài %d-%d ký tự' % (CAPTION_MIN, CAPTION_MAX), '%d ký tự' % n)
    ck(min(w, h) >= 720, 'độ phân giải từ 720p', '%dx%d' % (w, h))
    # cropdetect gộp vùng sáng của mọi khung lấy mẫu: chỉ báo viền khi viền đen ở TẤT CẢ các khung
    found = re.findall(r'crop=(\d+):(\d+):', ffmpeg_log(['-i', video, '-an', '-vf',
                                                         'fps=1/5,cropdetect=limit=24:round=2:reset=0']))
    cw, ch = (int(found[-1][0]), int(found[-1][1])) if found else (0, 0)
    if not found:
        line('LƯU Ý', 'không có đường viền', 'không đo được, tự xem')
    else:
        ck(cw >= w - 8 and ch >= h - 8, 'không có đường viền', 'vùng hình %dx%d' % (cw, ch))
    ck(bool(w) and abs(w / h - 9 / 16) < 0.01, 'khung hình dọc 9:16', '%.3f' % (w / h if h else 0))
    loud = re.search(r'mean_volume: (-?[\d.]+) dB', ffmpeg_log(['-i', video, '-vn', '-af', 'volumedetect'])) \
        if has_audio else None
    ck(bool(loud) and float(loud.group(1)) > -50, 'có âm thanh',
       'trung bình %s dB' % loud.group(1) if loud else 'không có tiếng')
    ck(seconds >= SHORT_MIN_SEC, 'dài từ %d giây trở lên' % SHORT_MIN_SEC, '%.1f giây' % seconds)
    dup = posted_copy(video, folder)
    ck(not dup, 'không phải bài đăng lại', ('trùng ' + dup) if dup else 'chỉ so với các thư mục -done')
    line('TỰ XEM', 'không có hình mờ', 'mở video trên điện thoại')
    ck(bool(v) and seconds > 1, 'là một video', v['codec_name'] if v else '')

    print('\n== Chú thích (luật của dự án) ==')
    tags = re.findall(r'#\w+', caption)
    ck(len(tags) <= MAX_HASHTAGS, 'tối đa %d hashtag' % MAX_HASHTAGS, '%d' % len(tags))
    if seconds <= SHORT_MAX_SEC:        # reel: dòng đầu phải là tiêu đề ngắn (cùng ngưỡng với check.py, skill tieu-de)
        t_hong, t_luu = title_length_rules(caption)
        for label, detail in t_hong:
            ck(False, label, detail)
        for label, detail in t_luu:
            line('LƯU Ý', label, detail)
    ck(not LINK.search(caption), 'không có link', '')
    hit = BAIT.search(caption)
    ck(not hit, 'không xin thích/chia sẻ', hit.group(0) if hit else '')
    twice = re.search(r'\b(\w+) \1\b', unicodedata.normalize('NFC', caption), re.IGNORECASE)
    line('LƯU Ý' if twice else 'ĐẠT', 'không lặp chữ', '"%s" - lỗi gõ hay cố ý?' % twice.group(0) if twice else '')
    from check import engage_hits, ends_with_question
    eh = engage_hits(caption)
    ck(not eh, 'không xin tương tác (bình luận, thả tim, chia sẻ, tag, hỏi có/không)', ', '.join(eh))
    body = [ln for ln in caption.split('\n') if ln.strip() and not re.fullmatch(r'(\s*#\w+)+\s*', ln)]
    ck(not (body and ends_with_question(body[-1])), 'chú thích kết bằng câu chốt, không kết bằng câu hỏi', '')

    print('\n== Làm trên điện thoại khi đăng ==')
    info_file = os.path.join(folder, 'info.txt')
    info = io.open(info_file, encoding='utf-8').read() if os.path.exists(info_file) else ''
    if 'trông như ảnh thật' in info:
        line('TỰ XEM', 'nhãn "Thông tin về AI": BẬT cho bài này', 'có hình AI trông như ảnh thật (info.txt); '
             'chủ chốt 17/12/2026: bật khi đăng; luật Meta 12/2026: bài thiếu nhãn bị hạn chế đề xuất tới người chưa theo dõi')
    else:
        line('TỰ XEM', 'nhãn "Thông tin về AI": không cần bật', 'không có hình AI giống ảnh thật (chủ chốt 17/12/2026: có thì BẬT); Meta vẫn có thể tự gắn')
    line('TỰ XEM', 'muốn kiếm tiền: không phải slideshow', 'ảnh tĩnh nối tiếp nhau không được tính')

    print('\n' + ('CHƯA NÊN ĐĂNG: %d mục HỎNG' % len(bad) if bad else 'Không có mục HỎNG.'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

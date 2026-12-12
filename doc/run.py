# -*- coding: utf-8 -*-
"""
Chạy cả dây chuyền cho một chủ đề. Mặc định CHỈ dựng bản dọc 1080x1920 cho điện thoại.

  python run.py <chu-de>                  # ảnh -> âm thanh -> phụ đề -> dựng dọc -> kiểm chứng -> giao hàng
  python run.py <chu-de> --only audio     # một bước: media|audio|srt|video|check|deliver
  python run.py <chu-de> --ngang          # dựng THÊM khổ ngang (chỉ khi chủ dự án yêu cầu)
  python run.py <chu-de> --work D:\\tmp\\x  # chỉ định thư mục làm việc (mặc định %TEMP%\\doc_<tên>)

Giao hàng: story/out/<slug>_<yyyymmdd>/ gồm <slug>.mp4, <slug>.srt, title.txt.
`title.txt` do người viết kịch bản soạn sẵn ở <chu-de>/title.txt.

CPU: tiến trình này và mọi tiến trình con chỉ dùng 2/3 số luồng, ở mức ưu tiên thấp.
Vì vậy luôn dựng qua run.py, đừng gọi thẳng render.py.

Thư mục làm việc giữ giọng đọc đã tạo (vo_NN.mp3) nên chạy lại rất nhanh.
Giọng 11max tự nhận ra thay đổi (xem tts_11max.py). Giọng edge-tts đổi `rate`/`voice` thì phải xóa vo_*.mp3.
"""
import filecmp
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.abspath(os.path.join(HERE, '..', 'story', 'out'))
STEPS = ('media', 'audio', 'srt', 'video', 'check', 'deliver')

# Meta coi việc xin thích/chia sẻ là câu tương tác và giảm phân phối video.
BAIT = re.compile(r'(thích (và|nếu|video|bộ phim)|(hãy|nhớ) (thích|like|chia sẻ|share)|'
                  r'like (và|nếu)|chia sẻ (cho|nếu|video|bộ phim)|tag (bạn|người))', re.IGNORECASE)
LINK = re.compile(r'https?://|www\.|\b[\w-]+\.(com|vn|net)\b', re.IGNORECASE)


def limit_cpu():
    """Giữ máy mát: tiến trình con thừa hưởng cả số luồng được dùng lẫn mức ưu tiên."""
    total = os.cpu_count() or 1
    use = max(1, total * 2 // 3)
    if os.name != 'nt':
        # Linux: ghim vào 2/3 số luồng + hạ ưu tiên. macOS không có sched_setaffinity, chỉ hạ ưu tiên.
        pin = hasattr(os, 'sched_setaffinity')
        if pin:
            os.sched_setaffinity(0, set(sorted(os.sched_getaffinity(0))[:use]))
        try:
            os.nice(5)
        except OSError:
            pass
        print('CPU      : dùng %d/%d luồng, ưu tiên thấp' % (use if pin else total, total))
        return
    import ctypes
    from ctypes import wintypes
    k = ctypes.WinDLL('kernel32', use_last_error=True)
    k.GetCurrentProcess.restype = wintypes.HANDLE
    k.SetProcessAffinityMask.argtypes = (wintypes.HANDLE, ctypes.c_size_t)
    k.SetPriorityClass.argtypes = (wintypes.HANDLE, wintypes.DWORD)
    me = k.GetCurrentProcess()
    ok = k.SetProcessAffinityMask(me, (1 << use) - 1)
    ok = k.SetPriorityClass(me, 0x4000) and ok      # BELOW_NORMAL_PRIORITY_CLASS
    if not ok:
        raise SystemExit('không giới hạn được CPU (mã %d)' % ctypes.get_last_error())
    print('CPU      : dùng %d/%d luồng, ưu tiên thấp' % (use, total))


def preflight(topic, scenes, conf):
    """Chặn lỗi TRƯỚC khi tốn credit giọng đọc và giờ máy."""
    errors = []
    path = os.path.join(topic, 'title.txt')
    title = ''
    if os.path.exists(path):
        with open(path, encoding='utf-8-sig') as f:
            title = f.read().strip()
    if not title:
        errors.append('thiếu title.txt trong thư mục chủ đề (tiêu đề + mô tả + hashtag để đăng)')
    # Facebook chấm "chú thích chất lượng cao" khi dài 10-400 ký tự (emoji tính 2)
    length = len(unicodedata.normalize('NFC', title.replace('\r\n', '\n')).encode('utf-16-le')) // 2
    if title and not 10 <= length <= 400:
        errors.append('title.txt dài %d ký tự, Facebook cần 10-400' % length)
    tags = re.findall(r'#\w+', title)
    if len(tags) > 5:
        errors.append('title.txt có %d hashtag, tối đa 5' % len(tags))
    if LINK.search(title):
        errors.append('title.txt có link — để link ở bình luận, không đặt trong mô tả')
    spoken = [x['say'] for x in scenes if x['type'] == 'outro']
    for where, text in [('title.txt', title), ('lời đọc thẻ cuối', ' '.join(spoken)),
                        ('cta', ' / '.join(conf['cta']))]:
        hit = BAIT.search(text)
        if hit:
            errors.append('%s xin thích/chia sẻ: "%s"' % (where, hit.group(0)))
    if conf['kind'] == 'short':
        from check import short_rules
        errors += ['%s: %s' % (label, detail) for good, label, detail in short_rules(scenes, conf) if not good]
    if errors:
        raise SystemExit('CHƯA CHẠY ĐƯỢC:\n  - ' + '\n  - '.join(errors))


def deliver(topic, name):
    video = os.path.join(topic, 'out', name + '-DOC-1080x1920.mp4')
    files = [(video, name + '.mp4'),
             (os.path.join(topic, 'out', name + '.srt'), name + '.srt'),
             (os.path.join(topic, 'title.txt'), 'title.txt')]
    missing = [src for src, _ in files if not os.path.exists(src)]
    if missing:
        raise SystemExit('chưa giao được, thiếu: ' + ', '.join(missing))
    target = os.path.join(DELIVERY, '%s_%s' % (name, time.strftime('%Y%m%d')))
    os.makedirs(target, exist_ok=True)
    for src, dst_name in files:
        dst = os.path.join(target, dst_name)
        if os.path.exists(dst):
            if filecmp.cmp(src, dst, shallow=False):
                continue
            # không đè mất bản đã giao: cất sang _cu
            old = os.path.join(DELIVERY, '_cu')
            os.makedirs(old, exist_ok=True)
            stem, ext = os.path.splitext(dst_name)
            shutil.move(dst, os.path.join(old, '%s_%s_%s%s' % (name, stem, time.strftime('%Y%m%d-%H%M%S'), ext)))
        shutil.copy2(src, dst)
    print('\nĐã giao vào:', target)
    for f in sorted(os.listdir(target)):
        print('  %-44s %8.1f MB' % (f, os.path.getsize(os.path.join(target, f)) / 1e6))
    return target


def run(args, label):
    print('\n\u25b6 ' + label, flush=True)
    r = subprocess.call([sys.executable] + args, cwd=HERE)
    if r != 0:
        raise SystemExit('BƯỚC HỎNG: %s (mã %d)' % (label, r))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')         # thông báo SystemExit đi qua stderr
    if len(sys.argv) < 2:
        print(__doc__)
        return
    topic = os.path.abspath(sys.argv[1].rstrip('\\/'))
    flags = sys.argv[2:]
    sys.path.insert(0, HERE)
    import docfilm
    scenes, _, conf = docfilm.load(topic)
    name = conf['slug'] or os.path.basename(topic)   # tên file xuất ra
    wide = '--ngang' in flags
    only = flags[flags.index('--only') + 1] if '--only' in flags else None
    if only == 'vert':                               # tên cũ của bước dựng dọc
        only = 'video'
    if only and only not in STEPS:
        raise SystemExit('--only phải là một trong: ' + ', '.join(STEPS))
    work = (os.path.abspath(flags[flags.index('--work') + 1]) if '--work' in flags
            else os.path.join(tempfile.gettempdir(), 'doc_' + name))
    os.makedirs(work, exist_ok=True)
    out = os.path.join(topic, 'out')
    os.makedirs(out, exist_ok=True)
    print('chủ đề   :', topic)
    print('làm việc :', work)

    def want(step):
        return only is None or only == step

    if only in (None, 'audio', 'video', 'deliver'):
        preflight(topic, scenes, conf)
    limit_cpu()

    if want('media'):
        run(['fetch_media.py', topic], 'tải ảnh tư liệu từ Wikimedia Commons')
    if want('audio'):
        run(['build_audio.py', topic, work], 'giọng đọc + nhạc nền + trộn')
    if want('srt'):
        run(['make_srt.py', work, os.path.join(out, name + '.srt')], 'phụ đề .srt')
    if want('video'):
        run(['render.py', topic, work, '--vert'], 'dựng khung hình khổ dọc 1080x1920')
        shutil.copy(os.path.join(work, name + '-doc.mp4'), os.path.join(out, name + '-DOC-1080x1920.mp4'))
        if wide:
            run(['render.py', topic, work], 'dựng khung hình khổ ngang 1920x1080')
            shutil.copy(os.path.join(work, name + '.mp4'), os.path.join(out, name + '-FullHD.mp4'))
    # giao hàng luôn đi qua cổng kiểm chứng: check hỏng thì không giao
    if only in (None, 'check', 'deliver'):
        run(['check.py', topic, work, '--vert'], 'cổng kiểm chứng (khổ dọc)')
        if wide:
            run(['check.py', topic, work], 'cổng kiểm chứng (khổ ngang)')
    if want('deliver'):
        target = deliver(topic, name)
        run(['fbcheck.py', target], 'kiểm trước khi đăng Facebook')


if __name__ == '__main__':
    main()

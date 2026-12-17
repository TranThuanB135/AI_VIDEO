# -*- coding: utf-8 -*-
"""
Chạy cả dây chuyền cho một chủ đề. Mặc định CHỈ dựng bản dọc 1080x1920 cho điện thoại.

  python run.py <chu-de>                  # ảnh -> âm thanh -> phụ đề -> dựng dọc -> kiểm chứng -> giao hàng
  python run.py <chu-de> --only audio     # một bước: media|audio|srt|video|check|deliver
  python run.py <chu-de> --ngang          # dựng THÊM khổ ngang (chỉ khi chủ dự án yêu cầu)
  python run.py <chu-de> --work D:\\tmp\\x  # chỉ định thư mục làm việc (mặc định %TEMP%\\doc_<tên>)

Giao hàng: output/<chu-de>-<yyyymmdd>/ gồm <slug>.mp4, <slug>.srt, title.txt, info.txt.
Dựng lại trong cùng ngày thì ra output/<chu-de>-<yyyymmdd>-2/, không đè bản trước.
`title.txt` do người viết kịch bản soạn sẵn ở <chu-de>/title.txt.
File tạm (.srt, .mp4 vừa dựng) nằm ở <chu-de>/build/ban-dung/. Xem doc/paths.py.

CPU: tiến trình này và mọi tiến trình con chỉ dùng 2/3 số luồng, ở mức ưu tiên thấp.
Vì vậy luôn dựng qua run.py, đừng gọi thẳng render.py.

Thư mục làm việc giữ giọng đọc đã tạo (vo_NN.mp3) nên chạy lại rất nhanh.
Giọng 11max tự nhận ra thay đổi (xem tts_11max.py). Giọng edge-tts đổi `rate`/`voice` thì phải xóa vo_*.mp3.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paths  # noqa: E402
STEPS = ('media', 'audio', 'srt', 'video', 'check', 'deliver')

# Meta coi việc xin thích/chia sẻ là câu tương tác và giảm phân phối video.
BAIT = re.compile(r'(thích (và|nếu|video|bộ phim)|(hãy|nhớ) (thích|like|chia sẻ|share)|'
                  r'like (và|nếu)|chia sẻ (cho|nếu|video|bộ phim)|tag (bạn|người))', re.IGNORECASE)
# Ngưỡng chú thích, tiêu đề, thời lượng và cách đếm UTF-16 nằm ở MỘT chỗ: doc/quydinh.py
# (check.py, fbcheck.py và skill tieu-de cũng nhập từ đó; tên cũ vẫn dùng được qua run.py).
from quydinh import (LINK, CAPTION_MIN, CAPTION_MAX, MAX_HASHTAGS, caption_length,  # noqa: E402,F401
                     title_length_rules)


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
    length = caption_length(title)
    if title and not CAPTION_MIN <= length <= CAPTION_MAX:
        errors.append('title.txt dài %d ký tự, cần %d-%d (tính cả hashtag, emoji)'
                      % (length, CAPTION_MIN, CAPTION_MAX))
    tags = re.findall(r'#\w+', title)
    if len(tags) > MAX_HASHTAGS:
        errors.append('title.txt có %d hashtag, tối đa %d' % (len(tags), MAX_HASHTAGS))
    if LINK.search(title):
        errors.append('title.txt có link — để link ở bình luận, không đặt trong mô tả')
    spoken = [x['say'] for x in scenes if x['type'] == 'outro']
    for where, text in [('title.txt', title), ('lời đọc thẻ cuối', ' '.join(spoken)),
                        ('cta', ' / '.join(conf['cta']))]:
        hit = BAIT.search(text)
        if hit:
            errors.append('%s xin thích/chia sẻ: "%s"' % (where, hit.group(0)))
    from check import voice_rule
    good, label, detail = voice_rule(conf)
    if not good:
        errors.append(detail)
    from check import bait_rules
    # câu mồi tương tác bị chặn cho MỌI loại phim (chốt 16/12/2026), cả phim tài liệu dài
    errors += ['%s: %s' % (label, detail) for good, label, detail in bait_rules(scenes, conf, title) if not good]
    if conf['kind'] == 'short':
        from check import short_rules, nguon_rules
        errors += ['%s: %s' % (label, detail) for label, detail in title_length_rules(title)[0]]
        errors += ['%s: %s' % (label, detail) for good, label, detail in short_rules(scenes, conf) if not good]
        # luật 11: còn câu D/S thì dừng TRƯỚC khi tốn credit giọng đọc
        errors += ['%s: %s' % (label, detail) for good, label, detail in nguon_rules(topic, scenes) if not good]
        # luật hình chứng minh (16/12/2026): mỗi câu phải ghi hình cho thấy điều gì, trước khi tốn credit
        from check import hinh_rules
        errors += ['%s: %s' % x for x in hinh_rules(topic, scenes)[0]]
        # 17/12/2026: ghi chú giọng từng câu, rồi duyệt tổng thể (Claude mây duyệt ĐẠT, đúng mã kịch bản; chủ không duyệt nội dung hay credit)
        # TRƯỚC khi gen giọng và dựng bản chính. Xem skill duyet-kich-ban.
        from check import giong_rules, duyet_rules, de_tai_rules
        errors += ['%s: %s' % (label, detail) for good, label, detail in de_tai_rules(topic) if not good]
        from check import ai_rules
        errors += ['%s: %s' % x for x in ai_rules(topic, scenes)[0]]
        errors += ['%s: %s' % (label, detail) for good, label, detail in giong_rules(topic, scenes, conf) if not good]
        errors += ['%s: %s' % (label, detail) for good, label, detail in duyet_rules(topic, scenes) if not good]
        # chọn đề tài theo hình (17/12/2026): kế hoạch hình đủ, clip kho chỉ phụ, ảnh AI chỉ minh họa
        import nguon_hinh
        errors += ['kế hoạch hình: ' + d for d in nguon_hinh.ke_hoach_rules(topic)[0]]
        errors += ['nguồn hình: ' + d for d in nguon_hinh.kich_ban_rules(topic, scenes)[0]]
    if errors:
        raise SystemExit('CHƯA CHẠY ĐƯỢC:\n  - ' + '\n  - '.join(errors))


def info_lines(topic, name, conf, video):
    """Vài dòng để sau này biết bản này dựng từ đâu, lúc nào, giọng gì."""
    lines = ['chủ đề   : ' + paths.topic_name(topic),
             'tên file : ' + name,
             'dựng lúc : ' + time.strftime('%Y-%m-%d %H:%M'),
             'giọng    : ' + str(conf.get('voice') or 'mặc định')]
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                           capture_output=True, text=True, check=True)
        lines.append('dài      : %.1f giây' % float(r.stdout.strip()))
    except (OSError, ValueError, subprocess.CalledProcessError):
        pass
    try:
        r = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=HERE,
                           capture_output=True, text=True, check=True)
        b = subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], cwd=HERE,
                           capture_output=True, text=True, check=True)
        lines.append('mã nguồn : %s (nhánh %s)' % (r.stdout.strip(), b.stdout.strip()))
    except (OSError, subprocess.CalledProcessError):
        pass
    try:
        import check as _ck
        import docfilm
        S_, _, _ = docfilm.load(topic)
        for label, detail in _ck.ai_rules(topic, S_)[1]:
            lines.append('hình AI  : %s (%s)' % (label, detail))
    except Exception as e:      # info.txt không được làm hỏng bước giao
        lines.append('hình AI  : không đọc được (%s)' % e)
    lines.append('kiểm     : check.py đạt (không đạt thì đã không giao)')
    lines.append('đăng xong: đổi tên thư mục thêm -done, fbcheck.py dựa vào đó để chặn đăng lại')
    return lines


def deliver(topic, name, conf):
    build = paths.build_dir(topic)
    old = os.path.join(topic, 'out')                 # bản dựng trước 13/12/2026 nằm ở đây
    if not os.path.exists(os.path.join(build, name + '-DOC-1080x1920.mp4')) and \
            os.path.exists(os.path.join(old, name + '-DOC-1080x1920.mp4')):
        build = old
    video = os.path.join(build, name + '-DOC-1080x1920.mp4')
    files = [(video, name + '.mp4'),
             (os.path.join(build, name + '.srt'), name + '.srt'),
             (os.path.join(topic, 'title.txt'), 'title.txt')]
    missing = [src for src, _ in files if not os.path.exists(src)]
    if missing:
        raise SystemExit('chưa giao được, thiếu: ' + ', '.join(missing))
    target, same = paths.delivery_dir(topic, files)
    if same:
        print('\nBản này đã giao rồi, giống hệt từng byte, không tạo thư mục mới:', target)
        return target
    os.makedirs(target)
    for src, dst_name in files:
        shutil.copy2(src, os.path.join(target, dst_name))
    with open(os.path.join(target, 'info.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(info_lines(topic, name, conf, video)) + '\n')
    print('\nĐã giao vào:', target)
    nhan = [ln for ln in info_lines(topic, name, conf, video) if ln.startswith('nhãn AI') and 'BẬT' in ln]
    if nhan:
        print('  ' + nhan[0])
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
    out = paths.build_dir(topic)                     # file tạm: .srt, .mp4 vừa dựng
    os.makedirs(out, exist_ok=True)
    print('chủ đề   :', topic)
    print('làm việc :', work)
    print('giao vào :', os.path.join(paths.output_root(), paths.topic_name(topic) + '-<ngày>'))

    def want(step):
        return only is None or only == step

    if only in (None, 'audio', 'video', 'deliver'):
        preflight(topic, scenes, conf)
    limit_cpu()

    if want('media'):
        import tai_nguyen                        # tai-nguyen.json: mockup tự dựng + clip/ảnh tự tải
        left = tai_nguyen.ensure(topic)
        if left:                                 # dừng TRƯỚC khi tốn credit giọng đọc
            raise SystemExit('CHƯA CHẠY ĐƯỢC: thiếu hình %s (xem: python tai_nguyen.py %s)'
                             % (', '.join(left), topic))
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
        target = deliver(topic, name, conf)
        run(['fbcheck.py', target], 'kiểm trước khi đăng Facebook')


if __name__ == '__main__':
    main()

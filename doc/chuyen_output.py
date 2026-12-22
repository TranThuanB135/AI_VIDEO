# -*- coding: utf-8 -*-
"""
Chuyển các video đã giao theo cách cũ (story/out/<slug>_<yyyymmdd>/) sang cách mới (output/<chu-de>-<yyyymmdd>/).

  python chuyen_output.py             # CHỈ IN ra sẽ chuyển gì, không đụng vào file nào
  python chuyen_output.py --chuyen    # chuyển thật

- Tên mới lấy theo thư mục chủ đề có `slug=` trùng (ví dụ cau-chuyen-con-chip_20261207 -> chip-20261207).
  Không tìm thấy chủ đề nào (như bản Redmi Note 15 của engine cũ) thì giữ tên slug.
- Đuôi -done (đã đăng) được giữ: ..._20261207-done -> chip-20261207-done.
- story/out/_cu/ chuyển nguyên khối sang output/_cu/.
- KHÔNG BAO GIỜ ĐÈ: tên đích đã có thì lấy -2, -3... Cùng ổ đĩa thì chỉ đổi tên thư mục (tức thì).
  Khác ổ (đặt DOC_OUTPUT sang ổ khác) thì chép, so đủ số file và dung lượng từng file, rồi mới xóa bản ở story/out.
- Thư mục nào không đọc được tên thì để nguyên và in ra.
- Khi chuyển thật: ghi bảng đối chiếu vào output/_chuyen-tu-story-out.txt và sửa đường dẫn trong VIDEOS.md.
"""
import io
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paths  # noqa: E402

OLD = re.compile(r'^(?P<slug>.+?)_(?P<day>\d{8})(?P<rest>.*?)(?P<done>-done)?$')


def slug_to_topic():
    """slug -> tên thư mục chủ đề, đọc thẳng dòng slug='...' trong script.py (không chạy kịch bản)."""
    found = {}
    for d in sorted(os.listdir(paths.ROOT)):
        sp = os.path.join(paths.ROOT, d, 'script.py')
        if not os.path.isfile(sp):
            continue
        with io.open(sp, encoding='utf-8-sig') as f:
            m = re.search(r"""\bslug\s*=\s*['"]([^'"]+)['"]""", f.read())
        found.setdefault(m.group(1) if m else d, []).append(d)
    return {s: ds[0] for s, ds in found.items() if len(ds) == 1}


def free_name(root, base, done, planned):
    """Tên chưa ai dùng: base, base-2, base-3... (tính cả bản -done và các tên đã định trong lần chạy này)."""
    n = 1
    while True:
        name = base if n == 1 else '%s-%d' % (base, n)
        taken = [name, name + '-done']
        if not any(os.path.exists(os.path.join(root, t)) or t in planned for t in taken):
            return name + done
        n += 1


def plan():
    src_root, dst_root = paths.OLD_DELIVERY, paths.output_root()
    if not os.path.isdir(src_root):
        return [], []
    topics = slug_to_topic()
    moves, skipped, planned = [], [], set()
    for d in sorted(os.listdir(src_root)):
        src = os.path.join(src_root, d)
        if not os.path.isdir(src):
            skipped.append((d, 'không phải thư mục'))
            continue
        if d == '_cu':
            name = free_name(dst_root, '_cu', '', planned)
        else:
            m = OLD.match(d)
            if not m:
                skipped.append((d, 'tên không theo mẫu <slug>_<yyyymmdd>'))
                continue
            topic = topics.get(m.group('slug'), m.group('slug'))
            name = free_name(dst_root, '%s-%s%s' % (topic, m.group('day'), m.group('rest')),
                             m.group('done') or '', planned)
        planned.add(name)
        moves.append((src, os.path.join(dst_root, name)))
    return moves, skipped


def tree(folder):
    out = {}
    for base, _, files in os.walk(folder):
        for f in files:
            p = os.path.join(base, f)
            out[os.path.relpath(p, folder)] = os.path.getsize(p)
    return out


def same_drive(a, b):
    return os.path.splitdrive(os.path.abspath(a))[0].lower() == os.path.splitdrive(os.path.abspath(b))[0].lower()


def move(src, dst):
    if os.path.exists(dst):
        raise SystemExit('dừng: %s đã có, không đè' % dst)
    if same_drive(src, os.path.dirname(dst)):
        os.rename(src, dst)          # cùng ổ: chỉ đổi tên, không chép dữ liệu
        return
    before = tree(src)
    shutil.copytree(src, dst)
    if tree(dst) != before:
        raise SystemExit('dừng: bản chép ở %s không khớp bản gốc, chưa xóa gì ở %s' % (dst, src))
    shutil.rmtree(src)


def fix_videos_md(moves):
    p = os.path.join(paths.ROOT, 'VIDEOS.md')
    if not os.path.exists(p) or paths.output_root() != os.path.join(paths.ROOT, 'output'):
        return 0
    with io.open(p, encoding='utf-8', newline='') as f:     # giữ nguyên kiểu xuống dòng (CRLF trên Windows)
        s = f.read()
    n = 0
    for src, dst in moves:
        old, new = 'story/out/%s/' % os.path.basename(src), 'output/%s/' % os.path.basename(dst)
        n += s.count(old)
        s = s.replace(old, new)
    if n:
        with io.open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(s)
    return n


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    do = '--chuyen' in sys.argv[1:]
    moves, skipped = plan()
    print('từ  :', paths.OLD_DELIVERY)
    print('sang:', paths.output_root())
    if not moves and not skipped:
        print('\nKhông có gì để chuyển.')
        return
    print('\n%s %d thư mục:' % ('CHUYỂN' if do else 'SẼ CHUYỂN', len(moves)))
    for src, dst in moves:
        print('  %-52s -> %s' % (os.path.basename(src), os.path.basename(dst)))
    for d, why in skipped:
        print('  %-52s    để nguyên (%s)' % (d, why))
    if not do:
        print('\nChưa đụng vào file nào. Xem danh sách trên, đúng thì chạy:  python chuyen_output.py --chuyen')
        return
    os.makedirs(paths.output_root(), exist_ok=True)
    log = os.path.join(paths.output_root(), '_chuyen-tu-story-out.txt')
    with io.open(log, 'a', encoding='utf-8') as f:
        for src, dst in moves:
            move(src, dst)
            f.write('%s -> %s\n' % (src, dst))
            f.flush()
    n = fix_videos_md(moves)
    print('\nXong. Bảng đối chiếu: %s' % log)
    if n:
        print('Đã sửa %d đường dẫn trong VIDEOS.md (nhớ commit).' % n)


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
"""
Mọi đường dẫn đầu ra của bộ dựng nằm ở đây, để run.py, preview.py, check.py, fbcheck.py dùng chung.

  AI_VIDEO/
    output/                          <- MỌI THỨ BẠN CẦN MỞ (không theo git)
      an-danh-reel-20261213/         <- một lần dựng xong: video, phụ đề, caption, info.txt
      an-danh-reel-20261213-2/       <- dựng lại trong cùng ngày, KHÔNG đè bản trước
      an-danh-reel-20261213-done/    <- đổi tên thêm -done sau khi đăng
      _nhap/an-danh-reel/            <- bản nháp không tiếng + bảng xem thử của preview.py
    an-danh-reel/                    <- chủ đề: chỉ kịch bản, ảnh, nguồn (theo git)
      build/                         <- file tạm, không cần mở (không theo git)
        ban-dung/                    <- .srt và .mp4 vừa dựng, trước khi giao
        tts11max/                    <- giọng 11max đã trả tiền, ĐỪNG XÓA

Đổi chỗ thư mục output bằng biến môi trường DOC_OUTPUT (ví dụ D:\\Video\\output).
"""
import filecmp
import os
import re
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OLD_DELIVERY = os.path.join(ROOT, 'story', 'out')     # chỗ giao cũ, trước 13/12/2026


def output_root():
    return os.path.abspath(os.environ.get('DOC_OUTPUT') or os.path.join(ROOT, 'output'))


def topic_name(topic):
    """Tên thư mục chủ đề, ví dụ 'an-danh-reel'."""
    return os.path.basename(os.path.abspath(topic).rstrip('\\/'))


def build_dir(topic):
    """File tạm của một chủ đề: phụ đề và video vừa dựng, trước khi giao."""
    return os.path.join(os.path.abspath(topic), 'build', 'ban-dung')


def draft_dir(topic):
    """Bản nháp và bảng xem thử của preview.py."""
    return os.path.join(output_root(), '_nhap', topic_name(topic))


def find_srt(topic, slug):
    """Phụ đề của bản đang dựng. Đọc chỗ mới trước, rồi <chu-de>/out/ của cách cũ."""
    for folder in (build_dir(topic), os.path.join(os.path.abspath(topic), 'out')):
        named = os.path.join(folder, slug + '.srt')
        if os.path.exists(named):
            return named
    return None


def delivery_dir(topic, files, day=None):
    """
    Chọn thư mục giao cho lần dựng này: output/<chu-de>-<yyyymmdd>[-2, -3...].
    Không bao giờ đè: nếu thư mục trong ngày đã có bản KHÁC thì mở thư mục số kế tiếp.
    Nếu bản mới nhất trong ngày giống hệt từng byte thì dùng lại nó (chạy --only deliver hai lần
    không sinh thư mục thừa). Trả về (đường dẫn, đã_có_sẵn).
    files: [(đường dẫn nguồn, tên trong thư mục giao), ...]
    """
    day = day or time.strftime('%Y%m%d')
    base = '%s-%s' % (topic_name(topic), day)
    root = output_root()
    taken = []
    if os.path.isdir(root):
        pat = re.compile(r'^%s(?:-(\d+))?(?:-done)?$' % re.escape(base))
        for d in os.listdir(root):
            m = pat.match(d)
            if m and os.path.isdir(os.path.join(root, d)):
                taken.append((int(m.group(1) or 1), d))
    if taken:
        n, last = max(taken)
        last_path = os.path.join(root, last)
        same = all(os.path.exists(os.path.join(last_path, name)) and
                   filecmp.cmp(src, os.path.join(last_path, name), shallow=False)
                   for src, name in files)
        if same:
            return last_path, True
        return os.path.join(root, '%s-%d' % (base, n + 1)), False
    return os.path.join(root, base), False


def posted_folders():
    """Các thư mục đuôi -done (video đã đăng), ở cả chỗ mới lẫn chỗ cũ."""
    out = []
    for root in (output_root(), OLD_DELIVERY):
        if os.path.isdir(root):
            out += [os.path.join(root, d) for d in os.listdir(root) if d.endswith('-done')]
    return out

# -*- coding: utf-8 -*-
"""
MỘT nguồn hằng số và cách đo cho chú thích (`title.txt`), tiêu đề (dòng đầu) và thời lượng reel.

Ai cần ngưỡng thì nhập từ đây, không chép số ra chỗ khác:
  - doc/run.py       (cổng chặn trước khi tốn credit)
  - doc/check.py     (cổng kiểm chứng)
  - doc/fbcheck.py   (kiểm trước khi đăng; lấy qua run.py)
  - .claude/skills/tieu-de/kiem_tieu_de.py   (kiểm tiêu đề đề xuất)

Khuôn `title.txt` của reel (khớp skill `tieu-de` mục 4):
  dòng 1   : TIÊU ĐỀ ngắn + 0-1 emoji + 2-3 hashtag
  dòng trắng
  mô tả    : 2-3 câu, chi tiết THỨ HAI, không lặp tiêu đề
  dòng trắng
  câu chốt : khẳng định, không hỏi, không emoji chỉ tay
  (hashtag còn lại, tổng cả tệp tối đa 5)

Chỉ dùng thư viện chuẩn. Không import module nào khác của doc/ (tránh vòng nhập).
"""
import re
import unicodedata

# ── Chú thích cả tệp title.txt (UTF-16, emoji tính 2) ──
# Facebook chấm "chú thích chất lượng cao" ở 10-400 ký tự nhưng chưa rõ cách đếm emoji:
# một reel 15/12/2026 dưới 400 theo cách mình đếm vẫn trượt. Dealy giữ dưới 380.
CAPTION_MIN, CAPTION_MAX = 10, 380
MAX_HASHTAGS = 5

# ── Tiêu đề = dòng đầu title.txt, chưa tính hashtag (UTF-16) ──
# Mô tả Reels trên điện thoại chỉ hiện vài dòng đầu rồi "Xem thêm". Repo CHƯA đo số ký tự hiện trọn:
# 90 và 100 là ước tính thận trọng. Chủ dự án chụp một lần màn hình Reels thật rồi sửa ĐÚNG MỘT CHỖ NÀY.
TITLE_LEN_HARD_MIN, TITLE_LEN_SOFT_MIN, TITLE_LEN_SOFT_MAX, TITLE_LEN_HARD_MAX = 25, 45, 90, 100

# ── Thời lượng reel (giây) ──
# Dưới 10 giây Facebook không tính tiền; trên 140 giây thì không còn là video ngắn (chủ chốt 16/12/2026).
# Riêng đăng qua API Graph chỉ nhận 3-90 giây (xem dang-lich/HUONG-DAN.md): đó là giới hạn của kênh đăng,
# không phải luật dựng, nên không nằm ở đây.
SHORT_MIN_SEC, SHORT_MAX_SEC = 10, 140

LINK = re.compile(r'https?://|www\.|\b[\w-]+\.(com|vn|net)\b', re.IGNORECASE)
HASHTAG = re.compile(r'#\w+')


def caption_length(text):
    """Đếm theo đơn vị UTF-16 (emoji tính 2) để không bao giờ đếm thiếu so với app."""
    return len(unicodedata.normalize('NFC', text.replace('\r\n', '\n')).encode('utf-16-le')) // 2


def title_line(text):
    """Dòng đầu (không trống) của title.txt."""
    for ln in (text or '').replace('\r\n', '\n').split('\n'):
        if ln.strip():
            return ln.strip()
    return ''


def title_core(line):
    """Phần chữ của tiêu đề, không hashtag (hashtag thuộc dòng đầu title.txt, không thuộc tiêu đề)."""
    return re.sub(r'\s+', ' ', HASHTAG.sub('', line or '')).strip()


def title_length_rules(text):
    """Luật độ dài dòng đầu title.txt.

    Trả về (hong, luu_y): hong = [(nhãn, chi tiết)] chặn; luu_y = [(nhãn, chi tiết)] chỉ nhắc.
    """
    core = title_core(title_line(text))
    n = caption_length(core)
    hong, luu_y = [], []
    if not core:
        return hong, luu_y
    if n > TITLE_LEN_HARD_MAX:
        hong.append(('dòng đầu title.txt là một tiêu đề ngắn (tối đa %d ký tự)' % TITLE_LEN_HARD_MAX,
                     '%d ký tự: đây là đoạn mô tả, cắt còn một câu rồi để phần còn lại xuống dòng dưới' % n))
    elif n < TITLE_LEN_HARD_MIN:
        hong.append(('dòng đầu title.txt đủ chủ thể (tối thiểu %d ký tự)' % TITLE_LEN_HARD_MIN,
                     '%d ký tự: quá cụt, thiếu chủ thể' % n))
    elif not TITLE_LEN_SOFT_MIN <= n <= TITLE_LEN_SOFT_MAX:
        luu_y.append(('tiêu đề nên dài %d-%d ký tự' % (TITLE_LEN_SOFT_MIN, TITLE_LEN_SOFT_MAX),
                      '%d ký tự (ngưỡng là ước tính, chưa đo trên Reels thật)' % n))
    return hong, luu_y

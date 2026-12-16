# -*- coding: utf-8 -*-
"""
Kiểm tiêu đề đề xuất cho reel Dealy (skill `tieu-de`). Chỉ kiểm bằng máy những gì máy kiểm được;
"có tự nhiên không" thì người viết phải đọc to lên và tự nghe.

  python -X utf8 kiem_tieu_de.py <chu-de>/tieu-de-de-xuat.md       # một tệp đề xuất (đúng 3 phương án)
  python -X utf8 kiem_tieu_de.py <chu-de>                          # thư mục chủ đề: lấy tieu-de-de-xuat.md bên trong
  python -X utf8 kiem_tieu_de.py "Tiêu đề 1" "Tiêu đề 2" ...       # chuỗi tiêu đề rời
  python -X utf8 kiem_tieu_de.py "Tiêu đề" --research <chu-de>/research.md   # kèm kiểm số/tên riêng có trong research.md
  python -X utf8 kiem_tieu_de.py <tieu-de-de-xuat.md> --title-txt <chu-de>/title.txt   # kiểm tiếp title.txt đã ghi

HỎNG = không được đưa vào title.txt, sửa trước.   LƯU Ý = xem lại.   Thoát mã 1 nếu có mục HỎNG.
Cùng một bộ luật với cổng dựng phim: độ dài đếm theo UTF-16 (doc/run.py caption_length), câu mồi tương tác
(doc/check.py engage_hits, bait_rules), link (doc/run.py LINK). Không sửa gì trong doc/.
"""
import os
import re
import sys
import unicodedata

sys.dont_write_bytecode = True          # không để lại __pycache__ trong doc/

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DOC = os.path.join(ROOT, 'doc')

try:
    sys.path.insert(0, DOC)
    from run import caption_length, LINK, BAIT, CAPTION_MIN, CAPTION_MAX      # noqa: E402
    from check import engage_hits, ends_with_question, bait_rules             # noqa: E402
    LUAT_TU = 'doc/run.py + doc/check.py'
except Exception as e:                  # doc/ đổi chỗ hoặc lỗi nhập: dùng bản sao cùng luật
    LUAT_TU = 'bản sao trong công cụ (không nhập được doc/: %s)' % e
    CAPTION_MIN, CAPTION_MAX = 10, 380
    LINK = re.compile(r'https?://|www\.|\b[\w-]+\.(com|vn|net)\b', re.IGNORECASE)
    BAIT = re.compile(r'(thích (và|nếu|video|bộ phim)|(hãy|nhớ) (thích|like|chia sẻ|share)|'
                      r'like (và|nếu)|chia sẻ (cho|nếu|video|bộ phim)|tag (bạn|người))', re.IGNORECASE)
    _ENGAGE = re.compile(
        r'(bình luận|\bcomment\b|thả (?:tim|cảm xúc|like)|(?:bấm|nhấn) (?:like|tim)|'
        r'chia sẻ (?:cho|với|video|bài|reel|nếu)|\bshare\b|\btag\b|gắn thẻ|bỏ phiếu|\bvote\b|'
        r'bạn có (?:dám|muốn)[^.?!\n]*|chọn [^.?!\n]{1,40} hay [^.?!\n]{1,40})', re.IGNORECASE)

    def caption_length(text):
        return len(unicodedata.normalize('NFC', text.replace('\r\n', '\n')).encode('utf-16-le')) // 2

    def engage_hits(text):
        return sorted({m.group(0).strip() for m in _ENGAGE.finditer(unicodedata.normalize('NFC', text or ''))})

    def ends_with_question(text):
        t = re.sub(r'[\s\U0001F300-\U0001FAFF☀-➿️]+$', '', (text or '').strip())
        return t.endswith('?')

    def bait_rules(S, CONF, title=''):
        body = [ln for ln in title.split('\n') if ln.strip() and not re.fullmatch(r'(\s*#\w+)+\s*', ln)]
        last = body[-1] if body else ''
        th = engage_hits(title)
        return [(not ends_with_question(last), 'title.txt kết bằng câu chốt, không kết bằng câu hỏi', last),
                (not th, 'title.txt không xin tương tác', ', '.join(th))]

# ── Ngưỡng độ dài của TIÊU ĐỀ (chưa tính hashtag) ──
# Mô tả Reels trên điện thoại chỉ hiện vài dòng đầu rồi "Xem thêm". Repo chưa đo số ký tự hiện trọn, nên
# 90 là ước tính thận trọng (khoảng hai dòng); chủ dự án chụp màn hình một lần rồi sửa ngưỡng ở đây.
LEN_MIN_HARD, LEN_MIN_SOFT, LEN_MAX_SOFT, LEN_MAX_HARD = 25, 45, 90, 100

# Chữ chung chung / giật gân: HỎNG (chủ dự án đã chê tiêu đề kiểu này)
CHUNG_CHUNG = [
    'bí mật', 'sốc', 'cực sốc', 'bạn không ngờ', 'không ngờ', 'không thể tin', 'kinh hoàng', 'chấn động',
    'gây bão', 'bất ngờ', 'điều không ai nói', 'không ai nói', 'sự thật đằng sau', 'sự thật về', 'hóa ra',
    'đừng bỏ lỡ', 'xem ngay', 'rùng mình', 'nổ tung', 'cả thế giới', 'bạn có biết', 'bạn đã biết',
    'ít ai biết', 'ít người biết', 'ai cũng', 'không phải ai cũng', 'hơn bao giờ hết', 'khiến bạn',
]
# Hay làm tiêu đề nghe kì hoặc nói mạnh hơn dữ kiện: LƯU Ý
HAY_KI = [
    'nhất', 'luôn', 'mọi', 'không bao giờ', 'chắc chắn', 'hoàn toàn', 'lén', 'học cách', 'tiết lộ', 'vạch trần',
    'bóc phốt', 'mẹo', 'chiêu', 'đỉnh', 'khủng', 'siêu', 'cực kỳ', 'thảm họa', 'cuối cùng cũng', 'gây tranh cãi',
    'bùng nổ', 'cách mạng', 'đột phá',
]
SENSATIONAL_EMOJI = '🤯😱💥🚨🔥😳🤬⚠'
POINTING_EMOJI = '👇👆☝👉'
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿️]')
HASHTAG = re.compile(r'#\w+')

OK, WARN, BAD = 'ĐẠT', 'LƯU Ý', 'HỎNG'
KIEU_TU_KHOA = {'su-viec': ('sự việc', 'su viec'), 'con-so': ('con số', 'hậu quả', 'con so'),
                'can-biet': ('cần biết', 'can biet', 'người xem')}


def nfc(s):
    return unicodedata.normalize('NFC', s or '')


def has_word(text, phrase):
    return re.search(r'(?<!\w)' + re.escape(phrase) + r'(?!\w)', nfc(text), re.IGNORECASE) is not None


def norm_research(text):
    """Chuẩn hóa research.md để tìm câu trích: bỏ ký hiệu markdown, gom khoảng trắng, không phân biệt hoa thường."""
    t = nfc(text).lower()
    t = re.sub(r'[*`|>]', ' ', t)
    t = t.replace('“', '"').replace('”', '"').replace('’', "'")
    return re.sub(r'\s+', ' ', t)


def load_research(path):
    if path and os.path.isfile(path):
        with open(path, encoding='utf-8-sig') as f:
            return f.read()
    return None


def strip_title(raw):
    """Bỏ hashtag cuối dòng và dấu bao quanh để chỉ còn chữ của tiêu đề."""
    t = nfc(raw).strip().strip('`').strip()
    if len(t) > 1 and t[0] in '“"«' and t[-1] in '”"»':
        t = t[1:-1].strip()
    return t


def title_core(title):
    """Phần chữ của tiêu đề, không hashtag (hashtag thuộc dòng đầu title.txt, không thuộc tiêu đề)."""
    return re.sub(r'\s+', ' ', HASHTAG.sub('', title)).strip()


def check_title(title, research_text=None):
    """Trả về danh sách (mức, nhãn, chi tiết) cho MỘT tiêu đề."""
    res = []

    def add(level, label, detail=''):
        res.append((level, label, detail))

    core = title_core(title)
    n = caption_length(core)
    if n < LEN_MIN_HARD:
        add(BAD, 'độ dài', '%d ký tự: quá ngắn, chưa đủ chỗ cho chủ thể và việc đã xảy ra (từ %d)' % (n, LEN_MIN_HARD))
    elif n > LEN_MAX_HARD:
        add(BAD, 'độ dài', '%d ký tự: dài quá %d, Facebook sẽ cắt và dễ thành cả đoạn mô tả' % (n, LEN_MAX_HARD))
    elif n > LEN_MAX_SOFT:
        add(WARN, 'độ dài', '%d ký tự: qua %d, có thể bị cắt trước "Xem thêm"; tối đa %d' % (n, LEN_MAX_SOFT, LEN_MAX_HARD))
    elif n < LEN_MIN_SOFT:
        add(WARN, 'độ dài', '%d ký tự: hơi ngắn, kiểm tra đã có chủ thể cụ thể chưa (nên %d-%d)' % (n, LEN_MIN_SOFT, LEN_MAX_SOFT))
    else:
        add(OK, 'độ dài', '%d ký tự (nên %d-%d)' % (n, LEN_MIN_SOFT, LEN_MAX_SOFT))

    words = core.split()
    add(OK if len(words) <= 20 else WARN, 'số từ', '%d từ%s' % (len(words), '' if len(words) <= 20 else ' (quá 20, khó đọc một hơi)'))

    # ── Không hỏi ──
    if '?' in core:
        add(BAD, 'không có dấu hỏi', 'có "?": tiêu đề phải là câu kể')
    else:
        soft = []
        if re.search(r'(?<!\w)(không|chưa|sao|gì|nào|ai|đâu)\s*$', core, re.IGNORECASE):
            soft.append('kết bằng từ để hỏi')
        if re.match(r'(?i)(vì sao|tại sao|làm sao|liệu|có phải|bao giờ|ai |cái gì)', core):
            soft.append('mở bằng từ để hỏi')
        if re.search(r'(?i)(phải không|hay không|được không|có .{1,30} không\b)', core):
            soft.append('có khuôn "có ... không"')
        add(WARN if soft else OK, 'không có dấu hỏi', ('; '.join(soft) + ' (câu hỏi không dấu cũng là hỏi)') if soft else 'không "?"')

    # ── Câu mồi tương tác, link, hashtag, emoji ──
    hits = engage_hits(core)
    bait = BAIT.search(core)
    if hits or bait:
        add(BAD, 'không câu mồi tương tác', ', '.join('"%s"' % h for h in hits) or '"%s"' % bait.group(0))
    else:
        add(OK, 'không câu mồi tương tác', '')
    if any(c in core for c in POINTING_EMOJI):
        add(BAD, 'không emoji chỉ tay mời tương tác', 'có 👇/👆: thường đi kèm lời mời bình luận')
    if LINK.search(core):
        add(BAD, 'không link', '"%s" (kể cả dạng dealy.com.vn)' % LINK.search(core).group(0))
    else:
        add(OK, 'không link', '')
    tags = HASHTAG.findall(title)
    if len(tags) > 5:
        add(BAD, 'hashtag', '%d hashtag, tối đa 5 cho cả title.txt' % len(tags))
    elif tags:
        add(WARN, 'hashtag', '%d hashtag trong tiêu đề: hashtag nằm cuối dòng đầu title.txt, không viết vào tiêu đề' % len(tags))
    else:
        add(OK, 'hashtag', 'không có (thêm 2-3 hashtag ở title.txt)')
    emojis = EMOJI.findall(title)
    if any(e in SENSATIONAL_EMOJI for e in emojis):
        add(BAD, 'emoji', 'có emoji giật gân (%s)' % ''.join(e for e in emojis if e in SENSATIONAL_EMOJI))
    elif len(emojis) > 1:
        add(WARN, 'emoji', '%d emoji: tối đa 1, đặt cuối và hợp nghĩa' % len(emojis))
    else:
        add(OK, 'emoji', '%d' % len(emojis))

    # ── Chữ chung chung, nói quá, dẫn nguồn ──
    bad_words = [p for p in CHUNG_CHUNG if has_word(core, p)]
    add(BAD if bad_words else OK, 'không chữ chung chung/giật gân', ', '.join('"%s"' % p for p in bad_words))
    odd = [p for p in HAY_KI if has_word(core, p)]
    add(WARN if odd else OK, 'không nói quá/nhân hóa/chữ mẹo', ('xem lại: ' + ', '.join('"%s"' % p for p in odd)) if odd else '')
    cite_bad = re.search(r'(?<!\w)(?i:theo|nguồn|source|via)\s*:?\s+[A-ZĐ]', core) or re.search(r'\(\s*nguồn', core, re.IGNORECASE)
    cite_soft = [p for p in ('cho biết', 'đưa tin', 'thông tin từ') if has_word(core, p)]
    if re.search(r'(?i)(?<!\w)theo\s+(báo|nguồn|tin|hãng|giới|các|một|thông|nhà|chuyên|[A-ZĐ])', core) or re.match(r'(?i)theo\b', core):
        cite_soft.insert(0, 'theo ...')
    if cite_bad:
        add(BAD, 'không dẫn nguồn', '"%s"' % cite_bad.group(0))
    elif cite_soft:
        add(WARN, 'không dẫn nguồn', 'có "%s": chỉ giữ nếu đó là chính người làm ra sự việc, không phải dẫn nguồn' % '", "'.join(cite_soft))
    else:
        add(OK, 'không dẫn nguồn', '')
    caps = list(dict.fromkeys(re.findall(r'(?<!\w)[A-ZĐ]{3,}(?!\w)', core)))
    in_research = lambda w: bool(research_text) and re.search(r'(?<!\w)' + re.escape(w) + r'(?!\w)', nfc(research_text)) is not None
    shout = [w for w in caps if not in_research(w)] if research_text else []
    if re.search(r'(?<!\w)[A-ZĐ]{3,}\s+[A-ZĐ]{3,}(?!\w)', core):
        shout = caps
    if shout:
        add(WARN, 'không viết hoa cả chữ', ', '.join(shout) + ' (viết hoa để gây chú ý; tên viết tắt có thật trong research.md thì không sao)')
    bang = core.count('!')
    if bang >= 2:
        add(BAD, 'dấu chấm than', '%d dấu "!"' % bang)
    elif bang == 1 or '...' in core or '…' in core:
        add(WARN, 'dấu chấm than/chấm lửng', 'có "!" hoặc "..." (câu lửng giữ chân là câu mồi)')

    # ── Tự nhiên (máy chỉ bắt được dấu hiệu, còn lại là việc đọc to) ──
    nat = []
    if re.match(r'^[^.:?!]{2,32}:\s', core):
        nat.append('mở bằng nhãn "Chủ đề: ..." (người Việt không nói thế)')
    if len(re.findall(r'[,:;—–]', core)) >= 3:
        nat.append('nhiều vế (%d dấu phẩy/hai chấm)' % len(re.findall(r'[,:;—–]', core)))
    if len(re.findall(r'[.!]\s+[A-ZĐ]', core)) >= 2:
        nat.append('hơn hai câu')
    low = re.findall(r'\w+', core.lower())
    stop = {'và', 'của', 'là', 'có', 'không', 'trong', 'trên', 'cho', 'một', 'những', 'các', 'được', 'vẫn', 'đã', 'ở', 'từ', 'để',
            'nhưng', 'cũng', 'với', 'khi', 'thì', 'mà', 'bị', 'ra', 'lại', 'cả', 'đến', 'sau', 'tháng', 'ngày', 'lần', 'máy', 'điện',
            'thoại', 'người', 'việc', 'chưa', 'như', 'nên', 'hơn', 'rất', 'khoảng', 'còn', 'đều', 'cùng', 'gần'}
    dup_adj = [a for a, b in zip(low, low[1:]) if a == b]
    many = [w for w in dict.fromkeys(low) if low.count(w) >= 3 and w not in stop and not w.isdigit()]
    if dup_adj or many:
        nat.append('lặp chữ "%s"' % '", "'.join(dup_adj + many))
    add(WARN if nat else OK, 'nghe tự nhiên (dấu hiệu máy bắt được)', '; '.join(nat) if nat else 'chưa thấy dấu hiệu, vẫn phải đọc to lên')

    # ── Chủ thể cụ thể ──
    raw = core.split()
    proper = []
    for i, w in enumerate(raw):
        clean = w.strip('.,:;!?()“”"\'')
        starts_sentence = i == 0 or re.search(r'[.!?:]$', raw[i - 1]) is not None
        if re.match(r'[A-ZĐ]', clean) and not starts_sentence:
            proper.append(clean)
        elif re.match(r'^(i[A-Z]|[a-z]+[A-Z])', clean):
            proper.append(clean)
    nums = re.findall(r'\d+(?:[.,/]\d+)*', core)
    first = raw[0].strip('.,:;!?()“”"\'') if raw else ''
    # từ đầu câu viết hoa chỉ tính là tên riêng khi nó không phải từ thường (Bạn, Vì, Máy...): tên hãng, kiểu máy hay viết liền
    first_proper = bool(re.match(r'^(?:i[A-Z]|[A-Z]{2,}|[A-Z][a-z]*[A-Z])', first)) or first in ('Siri', 'Apple', 'Google', 'Meta', 'Microsoft', 'Zalo', 'Gemini')
    if not first_proper and research_text and first:
        first_proper = re.search(r'(?<=[^.!?\s]\s)' + re.escape(first) + r'(?!\w)', nfc(research_text)) is not None
    if not (proper or nums or first_proper):
        add(WARN, 'có chủ thể cụ thể', 'không thấy tên riêng hay con số: tiêu đề nghe chung chung')
    else:
        add(OK, 'có chủ thể cụ thể', 'tên/số: ' + ', '.join(dict.fromkeys(proper + nums)))

    # ── Dữ kiện có trong research.md ──
    if research_text:
        rt = norm_research(research_text)
        miss = []
        for num in nums:
            variants = {num, num.replace('.', ','), num.replace(',', '.')}
            if not any(re.search(r'(?<![\d])' + re.escape(v) + r'(?![\d])', rt) for v in variants):
                miss.append(num)
        add(BAD if miss else OK, 'con số có trong research.md', ('không thấy: ' + ', '.join(miss)) if miss else ('%d số' % len(nums)))
        names = []
        for w in dict.fromkeys(proper):
            wl = nfc(w).lower().strip('.,')
            if wl and re.search(r'(?<!\w)' + re.escape(wl) + r'(?!\w)', rt) is None:
                names.append(w)
        add(WARN if names else OK, 'tên riêng có trong research.md', ('không thấy: ' + ', '.join(names)) if names else '')
    return res


# ── Đọc tệp tieu-de-de-xuat.md ──
FIELD = re.compile(r'^[\s>*\-]*\*{0,2}\s*([^:*\n]{2,40}?)\s*:\s*\*{0,2}\s*(.*)$')
FIELD_NAMES = {'tiêu đề': 'tieu_de', 'kiểu': 'kieu', 'căn cứ': 'can_cu', 'vì sao': 'vi_sao',
               'khuyến nghị': 'khuyen_nghi', 'chủ dự án chọn': 'chon'}


def parse_md(text):
    """Trả về (danh sách phương án, khuyến nghị, chọn). Mỗi phương án là dict các trường."""
    options, cur, chon, khuyen = [], None, '', ''
    lines = nfc(text).replace('\r\n', '\n').split('\n')
    for i, line in enumerate(lines):
        head = re.match(r'^#{2,4}\s*(?:phương án\s*)?([ABC])\b(.*)$', line.strip(), re.IGNORECASE)
        if head:
            cur = {'ma': head.group(1).upper(), 'tieu_de': '', 'kieu': head.group(2).strip(' —-:'), 'can_cu': '', 'vi_sao': ''}
            options.append(cur)
            continue
        if re.match(r'^#{1,4}\s*(khuyến nghị|chủ dự án chọn)', line.strip(), re.IGNORECASE):
            cur = None
            if re.match(r'^#{1,4}\s*khuyến nghị', line.strip(), re.IGNORECASE):
                khuyen = ' '.join(lines[i:i + 3])
            else:
                nxt = next((x.strip() for x in lines[i + 1:] if x.strip()), '')
                chon = '' if nxt.startswith('(') or nxt.startswith('#') else nxt
            continue
        m = FIELD.match(line)
        if not m:
            continue
        key = FIELD_NAMES.get(m.group(1).strip().lower())
        if not key:
            continue
        val = m.group(2).strip()
        if key == 'khuyen_nghi':
            khuyen = line + ' ' + (lines[i + 1] if i + 1 < len(lines) else '')
        elif key == 'chon':
            chon = val
        elif cur is not None:
            cur[key] = (cur[key] + ' ' + val).strip() if cur.get(key) and key != 'tieu_de' else val
    return options, khuyen, chon


def quotes_of(text):
    """Các đoạn trích trong “ ”, " " hoặc dấu nháy ngược."""
    found = re.findall(r'“([^”]+)”|"([^"]+)"|`([^`]+)`', text)
    return [next(x for x in g if x) for g in found]


def check_file(path, research_path=None):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    folder = os.path.dirname(os.path.abspath(path))
    rpath = research_path or os.path.join(folder, 'research.md')
    research = load_research(rpath)
    options, khuyen, chon = parse_md(text)
    bad = 0
    print('Tệp: %s' % path)
    print('research.md: %s' % (rpath if research else 'KHÔNG THẤY (%s): không kiểm được số, tên riêng, câu căn cứ' % rpath))
    print('Luật lấy từ: %s' % LUAT_TU)
    summary = []

    def line(level, label, detail=''):
        nonlocal bad
        print('    %-6s %-40s %s' % (level, label, detail))
        if level == BAD:
            bad += 1

    print('\n== Cả tệp ==')
    line(OK if len(options) == 3 else BAD, 'đúng 3 phương án (A, B, C)', 'thấy %d' % len(options))
    line(OK if [o['ma'] for o in options] == ['A', 'B', 'C'][:len(options)] and len(options) == 3 else WARN,
         'đặt tên A, B, C theo thứ tự', ', '.join(o['ma'] for o in options))
    line(OK if research else WARN, 'có research.md để đối chiếu', '')
    m = re.search(r'\b([ABC])\b', khuyen.split(':', 1)[-1]) if khuyen else None
    line(OK if m else BAD, 'có khuyến nghị đúng 1 phương án', ('khuyến nghị %s' % m.group(1)) if m else 'thiếu mục "Khuyến nghị"')
    kinds = []
    for o in options:
        k = nfc(o.get('kieu', '')).lower()
        kinds.append(next((name for name, kws in KIEU_TU_KHOA.items() if any(w in k for w in kws)), None))
    line(OK if len(options) == 3 and None not in kinds and len(set(kinds)) == 3 else BAD,
         'ba kiểu khác nhau (sự việc / con số / cần biết)', ', '.join(str(k) for k in kinds))
    titles = [title_core(strip_title(o.get('tieu_de', ''))) for o in options]
    firsts = [' '.join(t.lower().split()[:3]) for t in titles]
    line(OK if len(set(titles)) == len(titles) and len(set(firsts)) == len(firsts) else WARN,
         'ba tiêu đề không cùng mở đầu', '; '.join(firsts))

    for idx, o in enumerate(options):
        t = strip_title(o.get('tieu_de', ''))
        print('\n== Phương án %s: %s ==' % (o['ma'], t or '(thiếu dòng "Tiêu đề:")'))
        if not t:
            line(BAD, 'có dòng Tiêu đề', '')
            continue
        for level, label, detail in check_title(t, research):
            line(level, label, detail)
        if kinds[idx] == 'con-so' and not re.search(r'\d', t):
            line(WARN, 'kiểu "con số" mà tiêu đề không có số', '')
        cc = o.get('can_cu', '')
        qs = quotes_of(cc)
        if not cc.strip():
            line(BAD, 'có "Căn cứ" trích từ research.md', 'thiếu')
        elif not qs:
            line(WARN, 'căn cứ là câu trích nguyên văn', 'đặt câu trích trong “ ” để máy đối chiếu')
        elif research:
            rt = norm_research(research)
            lost = []
            for q in qs:
                for piece in re.split(r'…|\.\.\.', q):
                    p = norm_research(piece).strip(' .,;:')
                    if len(p) >= 8 and p not in rt:
                        lost.append(piece.strip())
            line(BAD if lost else OK, 'câu căn cứ có nguyên văn trong research.md',
                 ('không thấy: "%s"' % '", "'.join(lost)) if lost else '%d câu trích' % len(qs))
        if not o.get('vi_sao', '').strip():
            line(WARN, 'có "Vì sao" chọn kiểu này', 'thiếu')
        summary.append((o['ma'], t, caption_length(title_core(t))))

    if chon.strip():
        c = re.search(r'\b([ABC])\b', chon)
        print('\nChủ dự án chọn: %s' % chon.strip())
        line(OK if c else WARN, 'đọc được phương án đã chọn', c.group(1) if c else 'viết A, B hoặc C')
    else:
        print('\nChủ dự án chọn: (chưa chọn) -> CHƯA được ghi vào title.txt')
    return bad, summary


def check_title_txt(path, chosen=None, candidates=()):
    """Kiểm title.txt đã ghi: dòng đầu có phải tiêu đề đã chọn, và cả tệp đạt luật chú thích."""
    with open(path, encoding='utf-8-sig') as f:
        cap = f.read().strip().replace('\r\n', '\n')
    bad = 0
    print('\n== title.txt: %s ==' % path)

    def line(level, label, detail=''):
        nonlocal bad
        print('    %-6s %-40s %s' % (level, label, detail))
        if level == BAD:
            bad += 1

    n = caption_length(cap)
    line(OK if CAPTION_MIN <= n <= CAPTION_MAX else BAD, 'chú thích %d-%d ký tự (UTF-16)' % (CAPTION_MIN, CAPTION_MAX), '%d ký tự' % n)
    tags = HASHTAG.findall(cap)
    line(OK if len(tags) <= 5 else BAD, 'tối đa 5 hashtag', '%d' % len(tags))
    line(OK if not LINK.search(cap) else BAD, 'không link', '')
    for good, label, detail in bait_rules([], {'cta': []}, cap):
        line(OK if good else BAD, label, detail)
    first = title_core(cap.split('\n')[0])
    line(OK if first else BAD, 'dòng đầu có chữ', '"%s"' % first)
    pool = [title_core(strip_title(c)) for c in candidates]
    if chosen:
        want = title_core(strip_title(chosen))
        line(OK if first == want else BAD, 'dòng đầu đúng tiêu đề chủ dự án đã chọn',
             'khớp' if first == want else 'dòng đầu "%s" khác "%s"' % (first, want))
    elif pool:
        line(OK if first in pool else WARN, 'dòng đầu là một trong ba phương án', 'chưa ghi "Chủ dự án chọn" nên chưa đối chiếu được')
    for level, label, detail in check_title(first):
        if level != OK:
            line(level, 'dòng đầu: ' + label, detail)
    desc = [ln for ln in cap.split('\n')[1:] if ln.strip() and not re.fullmatch(r'(\s*#\w+)+\s*', ln)]
    if desc and first and any(first.lower() in ln.lower() for ln in desc):
        line(WARN, 'mô tả không lặp nguyên tiêu đề', 'có dòng mô tả chứa lại nguyên tiêu đề')
    return bad


def main(argv):
    sys.stdout.reconfigure(encoding='utf-8')
    args, research, title_txt, strings = list(argv), None, None, []
    for flag in ('--research', '--title-txt'):
        if flag in args:
            i = args.index(flag)
            val = args[i + 1] if i + 1 < len(args) else ''
            args[i:i + 2] = []
            if flag == '--research':
                research = val
            else:
                title_txt = val
    if not args:
        print(__doc__)
        return 2
    total_bad, summary, candidates, chosen = 0, [], [], None
    for a in args:
        path = os.path.join(a, 'tieu-de-de-xuat.md') if os.path.isdir(a) else a
        if os.path.isfile(path):
            bad, summary = check_file(path, research)
            total_bad += bad
            with open(path, encoding='utf-8-sig') as f:
                options, _, chon = parse_md(f.read())
            candidates = [o['tieu_de'] for o in options]
            c = re.search(r'\b([ABC])\b', chon or '')
            if c:
                chosen = next((o['tieu_de'] for o in options if o['ma'] == c.group(1)), None)
            if title_txt is None and os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(path)), 'title.txt')) and chosen:
                title_txt = os.path.join(os.path.dirname(os.path.abspath(path)), 'title.txt')
        else:
            strings.append(a)
    if strings:
        rt = load_research(research)
        for s in strings:
            t = strip_title(s)
            print('\n== %s ==' % t)
            for level, label, detail in check_title(t, rt):
                print('    %-6s %-40s %s' % (level, label, detail))
                total_bad += level == BAD
    if title_txt:
        total_bad += check_title_txt(title_txt, chosen, candidates)
    if summary:
        print('\nTóm tắt độ dài tiêu đề (UTF-16, chưa tính hashtag): ' + '; '.join('%s=%d' % (m, n) for m, _, n in summary))
    print('\n' + ('CHƯA ĐƯỢC DÙNG: %d mục HỎNG' % total_bad if total_bad else 'Không có mục HỎNG (LƯU Ý vẫn phải đọc và tự quyết; "tự nhiên" phải đọc to).'))
    return 1 if total_bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

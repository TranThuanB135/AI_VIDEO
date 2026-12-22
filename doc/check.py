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
import unicodedata
import sys

OK, BAD, WARN = [], [], []
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quydinh import SHORT_MIN_SEC, SHORT_MAX_SEC, title_length_rules  # noqa: E402  (ngưỡng dùng chung, xem quydinh.py)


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


# ── Luật video ngắn (12/12/2026): móc câu, dữ kiện, hình tự làm, đề tài ──
# Mỗi luật đến từ lỗi có thật: reel cáp quang và reel máy bay nói đáp án ngay câu 1; reel máy bay
# dồn ba mốc năm vào 55 giây; reel sạc pin toàn ảnh kho phủ chữ; đề tài chạy theo phim dài.
HOOK_MAX_WORDS = 12      # câu 1 phải DƯỚI số này (khoảng 3 giây)
MAX_NUMBERS = 2          # cả video tối đa 2 con số (một khoảng "3–5" tính là một)
MAX_YEARS = 1            # và 1 mốc năm
NUM = re.compile(r'(?<![\w.,])(\d+(?:[.,]\d+)?)(?:\s*[–-]\s*\d+(?:[.,]\d+)?)?(?!\w)')

# ── Công thức video viral (13/12/2026): xem tận mắt 5 short công nghệ 3,6–17 triệu lượt xem ──
# Khung đầu là hành động; câu đầu là câu KỂ; (19/12/2026: khung đầu ĐƯỢC có chữ to ngắn chứa kết quả, xem viral_rules); 2–3 giây một cảnh; đáp án ở khoảng
# hai phần ba; sau đó chỉ một cảnh hậu quả và câu kết; chữ trên hình rất ít; số lớn quy ra vật quen.
HOOK_KINDS = {                         # ĐÃ BỎ 17/12/2026 (không còn kiểm); giữ để đọc reel cũ
    'cam': r'\b(đừng|không nên|cấm|khuyên|không muốn|không cho|bảo)\b',   # lời cấm, rồi làm ngược
    'dau-tien': r'\bđầu tiên\b',                                         # lời hứa "đầu tiên"
    'ban': r'\bbạn\b',                                                    # đặt người xem vào tình huống
}
GREETING = re.compile(r'\b(xin chào|chào các bạn|chào mừng|hôm nay mình|mình là|kênh)\b', re.I)
# 18/12/2026 (chủ đặt): câu 1 luôn BẮT ĐẦU bằng lời chào người xem ("Chào các bạn, ..."), rồi vào ngay câu hỏi gây tò mò.
OPEN_GREET = re.compile(r'^\W*(xin\s+)?chào\b', re.I)
# 18/12/2026 (chủ đặt): câu chữ phải rõ khi chỉ nghe hoặc đọc riêng. Từ chỉ trỏ mơ hồ chưa nói rõ là gì thì nhắc người duyệt.
# Máy chỉ nhắc (LƯU Ý); người duyệt đọc từng câu như người chỉ nghe, câu nào phải nhìn hình mới hiểu thì HỎNG.
POINTING = re.compile(r'\b(thế này|như thế này|như vậy|cái này|cái đó|cái kia|thế kia|như thế|vậy đó|ở đây|ở đó|việc này|chuyện này)\b', re.I)
SEC_PER_WORD = 0.296     # đo từ giọng 11max (references/kich-ban-ngan.md)
# Luật số hình 13/12/2026, đo trên 5 video viral (Phone Repair Guru, Zack, FactTechz):
# 11–45 cảnh, 1,4–2,4 giây một cảnh, không hình nào đứng yên quá 3 giây, không lặp hình.
SHOT_AVG = (1.5, 2.0)    # giây trung bình mỗi hình
SEC_PER_VISUAL = 2.3     # số hình khác nhau >= thời lượng / 2,3 (reel 35 giây: 15 hình)
SEC_PER_VISUAL_AIM = 1.75  # nên nhắm thời lượng / 1,75 (reel 35 giây: 20 hình)
MOVE_MAX = 6.0           # cảnh có chuyển động (đoạn video, hình động tự vẽ) dài nhất
STATIC_MAX = 3.0         # hình đứng yên hẳn (static=True) dài nhất
STILL_MAX = 1.5          # ảnh tĩnh (img, không tự vẽ) dài nhất, luôn có zoom/lia
STILL_SHARE = 0.25       # tổng thời gian ảnh tĩnh tối đa 1/4 phim
ANSWER_SPAN = (0.5, 0.8) # ĐÃ BỎ 17/12/2026, không còn kiểm. Cũ: đáp án bắt đầu trong khoảng này của lời đọc (tính theo số từ)
AFTER_ANSWER_MAX = 3     # sau câu đáp án tối đa 3 câu (không tính thẻ cuối outro)
HEAD_MAX_WORDS = 4       # tiêu đề beat tối đa 4 tiếng
PAST = re.compile(r'\b(1\d{3}|20[01]\d|ngày xưa|năm xưa|đời đầu|đời cũ|thập niên|thế kỷ)\b', re.I)
BIG = re.compile(r'(\d[\d.,]*)\s*(nghìn|ngàn|triệu|tỷ)?(\s+đồng)?', re.I)
COMPARE = re.compile(r'\b(bằng|như|gấp|cỡ|tương đương|ngang|nặng hơn|dài hơn|to hơn)\b', re.I)


# ── 3 giây đầu (13/12/2026): xem từng giây 0–3 của 15 short công nghệ mới (Mrwhosetheboss, Phone Repair
# Guru, kênh Việt trên YouTube và Facebook) và 2 reel Dealy. Người xem dừng lướt vì trên hình ĐANG CÓ
# CHUYỆN XẢY RA và chuyện đó dính tới họ, không phải vì chữ to. 12/13 video viral có mặt hoặc tay người
# ngay giây đầu; hình ở giây 0,5 khác hẳn hình ở giây 3. Hai video ít view nhất trong mẫu và cả hai reel
# Dealy cùng mở kiểu: câu hỏi sách giáo khoa trên hình gần như đứng yên, không người.
OPEN_SEC = 3.0           # cửa sổ "3 giây đầu"
OPEN_SWITCH_MAX = 2.0    # hình thứ hai phải bắt đầu trước giây này
OPEN_KINDS = {           # conf(mo_dau=...): năm lý do người xem dừng lướt
    'dang-xay-ra': 'việc đang diễn ra trên hình, chưa biết kết cục',
    'chuyen-cua-ban': 'chuyện của chính người xem, sợ bị thiệt',
    'canh-la': 'cảnh lạ ngay trước mắt',
    'doan': 'người xem được đoán hoặc tự xếp hạng',
    'loi-ich': 'thấy lợi ích ngay trong 3 giây',
}
YOU = re.compile(r'\bbạn\b', re.I)


def sentences(S):
    """Mọi câu của phụ đề theo thứ tự, kèm beat của câu đó (None nếu mục không dùng beat)."""
    out = []
    for x in S:
        words = x['show'].split()
        cur, beats = [], x.get('beats') or []
        for k, w in enumerate(words):
            cur.append(w)
            if w[-1] in '.?!' or k == len(words) - 1:
                n = sum(1 for _ in out if _[2] is x)
                out.append((' '.join(cur), beats[n] if n < len(beats) else None, x))
                cur = []
    return [(a, b) for a, b, _ in out]


def sentences_full(S):
    """Như sentences() nhưng thêm cờ: câu này thuộc thẻ cuối (outro) không."""
    out = []
    for x in S:
        words = x['show'].split()
        cur, beats, n = [], x.get('beats') or [], 0
        for k, w in enumerate(words):
            cur.append(w)
            if w[-1] in '.?!' or k == len(words) - 1:
                out.append((' '.join(cur), beats[n] if n < len(beats) else None, x.get('type') == 'outro'))
                n += 1
                cur = []
    return out


# ── Chặn câu mồi tương tác (chủ chốt 16/12/2026) ──
# Facebook hạ phân phối bài xin tương tác, kể cả lời nói trong video. Không hỏi có/không để người xem trả lời,
# không đòi bình luận, thả tim, chia sẻ, gắn thẻ, bỏ phiếu. Kết bằng câu chốt. Câu hỏi tu từ trong thân bài vẫn được.
ENGAGE = re.compile(
    r'(bình luận|\bcomment\b|thả (?:tim|cảm xúc|like)|(?:bấm|nhấn) (?:like|tim)|'
    r'chia sẻ (?:cho|với|video|bài|reel|nếu)|\bshare\b|\btag\b|gắn thẻ|bỏ phiếu|\bvote\b|'
    r'bạn có (?:dám|muốn)[^.?!\n]*|chọn [^.?!\n]{1,40} hay [^.?!\n]{1,40})', re.IGNORECASE)




def engage_hits(text):
    """Các cụm xin tương tác tìm thấy trong text (rỗng nếu sạch)."""
    return sorted({m.group(0).strip() for m in ENGAGE.finditer(unicodedata.normalize('NFC', text or ''))})


def ends_with_question(text):
    t = re.sub(r'[\s\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]+$', '', (text or '').strip())
    return t.endswith('?')


def bait_rules(S, CONF, title=''):
    """Trả về danh sách (đạt?, nhãn, chi tiết). Dùng chung cho check.py và run.py (chặn trước khi tốn credit)."""
    res = []
    sens = sentences_full(S)
    if sens:
        last = sens[-1][0]
        res.append((not ends_with_question(last), 'lời đọc kết bằng câu chốt, không kết bằng câu hỏi',
                    ('"%s"' % last) if ends_with_question(last) else 'câu cuối: "%s"' % last))
    spoken = ' '.join(x['show'] for x in S) + ' ' + ' / '.join(CONF.get('cta') or [])
    hits = engage_hits(spoken)
    # Chủ chốt 17/12/2026: bỏ ngoại lệ "thử rồi bình luận" (hơn 10 video kết bằng câu hỏi mở để ăn bình luận không hiệu quả).
    # Không xin bình luận ở bất kỳ đâu; kết theo tình huống, xem ket_rules().
    res.append((not hits, 'lời đọc và thẻ cuối không xin tương tác (bình luận, thả tim, chia sẻ, tag, hỏi có/không)',
                ', '.join('"%s"' % h for h in hits)))
    if title:
        body = [ln for ln in title.replace('\r\n', '\n').split('\n') if ln.strip() and not re.fullmatch(r'(\s*#\w+)+\s*', ln)]
        lastline = body[-1] if body else ''
        res.append((not ends_with_question(lastline), 'title.txt kết bằng câu chốt, không kết bằng câu hỏi',
                    ('"%s"' % lastline.strip()) if ends_with_question(lastline) else ''))
        th = engage_hits(title)
        res.append((not th, 'title.txt không xin tương tác', ', '.join('"%s"' % h for h in th)))
    return res


# ── Luật 11 (16/12/2026): mỗi câu lời đọc có mức nguồn T / D / S / K trong research.md ──
# T = đã tự đọc nguồn chính; D = nguồn người khác chuyển lại, chưa đọc lại; S = kết luận suy ra, không nguồn nào nói;
# K = câu không nêu dữ kiện (dẫn, chốt). Chỉ T và K được qua cổng: D và S phải được nâng lên T (đọc nguồn gốc, hoặc viết lại
# câu đúng điều nguồn nói) TRƯỚC khi tốn credit giọng đọc. Định dạng và ví dụ: video-ngan/references/luat-chu-chot.md luật 11.
LEVEL_OK = ('T', 'K')
K_MAX_SHARE = 1 / 3      # K không phải kẽ hở: tối đa một phần ba số câu
GENERIC_PHRASES = ('sự cố lớn', 'ảnh hưởng nghiêm trọng', 'gây sốc', 'gây chấn động', 'sự thật bất ngờ', 'vấn đề nghiêm trọng',
                   'hậu quả khôn lường', 'thiệt hại nặng nề', 'chấn động')


def research_levels(text):
    """Đọc bảng có cột "Mức" trong research.md. Trả về [(ô đầu của dòng, mức hoặc '?')]."""
    rows, col = [], None
    for ln in (text or '').splitlines():
        if not ln.lstrip().startswith('|'):
            col = None
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        plain = [re.sub(r'[*`]', '', c).strip().lower() for c in cells]
        if col is None:
            if 'mức' in plain:
                col = plain.index('mức')
            continue
        if re.fullmatch(r'[-: ]*', ''.join(cells)):
            continue
        if col < len(cells):
            m = re.match(r'[*`\s]*([TDSK])(?![A-Za-zÀ-ỹ])', cells[col])
            rows.append((cells[0][:40], m.group(1) if m else '?'))
    return rows


def nguon_rules(topic, S):
    """Trả về danh sách (đạt?, nhãn, chi tiết). Dùng chung cho check.py và run.py (chặn trước khi tốn credit)."""
    label = 'research.md: mọi câu lời đọc ở mức T (đã tự đọc nguồn chính), không còn D/S (luật 11)'
    path = os.path.join(topic, 'research.md')
    if not os.path.exists(path):
        return [(False, label, 'thiếu research.md')]
    with io.open(path, encoding='utf-8-sig') as f:
        rows = research_levels(f.read())
    need = sum(1 for _, _, outro in sentences_full(S) if not outro)
    if not rows:
        return [(False, label, 'research.md chưa có bảng có cột "Mức" (T/D/S/K) cho từng câu: xem video-ngan/references/luat-chu-chot.md luật 11')]
    res = []
    bad = [(c, m) for c, m in rows if m not in 'TDSK' or m == '?']
    if bad:
        res.append((False, label, 'mức không hợp lệ (chỉ T, D, S, K): ' + '; '.join('%s → %s' % b for b in bad[:6])))
    ds = [(c, m) for c, m in rows if m in ('D', 'S')]
    if ds:
        res.append((False, label, 'còn câu chưa đọc lại nguồn gốc hoặc suy luận: ' + '; '.join('%s [%s]' % x for x in ds[:12])
                    + ' (đọc nguồn gốc rồi nâng lên T, hoặc viết lại câu đúng điều nguồn nói, hoặc bỏ câu)'))
    res.append((len(rows) >= need, 'research.md: bảng Mức có đủ dòng cho mọi câu lời đọc', '%d dòng / %d câu' % (len(rows), need)))
    k = sum(1 for _, m in rows if m == 'K')
    res.append((k <= max(1, K_MAX_SHARE * len(rows)), 'mức K (câu không nêu dữ kiện) tối đa một phần ba số câu', '%d / %d' % (k, len(rows))))
    if not (bad or ds):
        res.append((True, label, '%d dòng, 0 câu D/S' % len(rows)))
    return res


# ── Luật hình chứng minh (chủ chốt 16/12/2026: "hình ảnh phải xác nghĩa, làm dẫn chứng cho đúng câu đang đọc") ──
# research.md phải có hai cột ngoài "Mức": "Hình chứng minh điều gì" (mỗi hình cho thấy điều gì) và "Kết luận hình"
# (chứng minh / một phần / chung). Câu nào chỉ có hình chung thì phải sửa lời hoặc tìm hình TRƯỚC khi gen giọng.
# Máy kiểm được: cột có đủ, mỗi câu có mô tả và kết luận hợp lệ, mỗi cut trong script.py được nhắc tên trong ô của câu đó,
# số câu "chung" (không phải câu K). Máy KHÔNG kiểm được hình có thật sự cho thấy điều đó: người viết phải mở hình xem.
HINH_COL, KETLUAN_COL = 'hình chứng minh', 'kết luận hình'
KETLUAN_OK = ('chứng minh', 'một phần', 'chung')


def research_hinh(text):
    """Đọc bảng "từng câu" trong research.md: bảng có cột "Mức" và cột "Hình chứng minh...".
    Trả về [(ô đầu, mức, ô hình hoặc None nếu thiếu cột, kết luận hoặc None nếu thiếu cột)]; bảng không có cột hình bị bỏ qua."""
    tables, cur, cols = [], None, None
    for ln in (text or '').splitlines():
        if not ln.lstrip().startswith('|'):
            cols, cur = None, None
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        plain = [re.sub(r'[*`]', '', c).strip().lower() for c in cells]
        if cols is None:
            if 'mức' in plain:
                h = [i for i, c in enumerate(plain) if c.startswith(HINH_COL)]
                k = [i for i, c in enumerate(plain) if c.startswith(KETLUAN_COL)]
                cols = (plain.index('mức'), h[0] if h else None, k[0] if k else None)
                cur = []
                tables.append((cols, cur))
            continue
        if re.fullmatch(r'[-: ]*', ''.join(cells)):
            continue
        lv, h, k = cols
        m = re.match(r'[*`\s]*([TDSK])(?![A-Za-zÀ-ỹ])', cells[lv]) if lv < len(cells) else None
        cur.append((cells[0][:40], m.group(1) if m else '?',
                    cells[h] if h is not None and h < len(cells) else None,
                    re.sub(r'[*`]', '', cells[k]).strip().lower() if k is not None and k < len(cells) else None))
    for cols, rows in tables:
        if cols[1] is not None:
            return rows
    return []


def _nhac_ten(key, cell):
    """Khóa hình có được nhắc trong ô không: đủ khóa, hoặc phần sau tiền tố (ly_hero_a -> hero_a)."""
    c = cell.lower()
    k = key.lower()
    return k in c or ('_' in k and k.split('_', 1)[1] in c)


def hinh_rules(topic, S):
    """Trả về (hong, luu): hai danh sách (nhãn, chi tiết). HỎNG chặn run.py trước khi tốn credit; LƯU Ý chỉ nhắc."""
    label = 'research.md: cột "Hình chứng minh điều gì" và "Kết luận hình" cho từng câu (luật hình chứng minh)'
    path = os.path.join(topic, 'research.md')
    if not os.path.exists(path):
        return [(label, 'thiếu research.md')], []
    with io.open(path, encoding='utf-8-sig') as f:
        rows = research_hinh(f.read())
    sens = [(a, b) for a, b, outro in sentences_full(S) if not outro]
    if not rows or all(r[2] is None for r in rows):
        return [(label, 'bảng chưa có cột "Hình chứng minh điều gì": mỗi câu ghi từng hình cho thấy điều gì (video-ngan/references/dung-hinh.md, hình chứng minh)')], []
    if all(r[3] is None for r in rows):
        return [(label, 'bảng chưa có cột "Kết luận hình" (chứng minh / một phần / chung)')], []
    hong, luu = [], []
    rows = rows[:len(sens)]
    for i, (cell0, lv, hinh, kl) in enumerate(rows, 1):
        if not hinh or len(hinh) < 8:
            hong.append((label, 'câu %d chưa ghi hình chứng minh điều gì' % i))
        if not kl or not any(kl.startswith(x) for x in KETLUAN_OK):
            hong.append((label, 'câu %d: "Kết luận hình" phải bắt đầu bằng chứng minh / một phần / chung (đang là "%s")' % (i, (kl or '')[:30])))
        elif kl.startswith('chung') and lv != 'K':
            luu.append(('câu %d chỉ có hình chung (không phải câu K)' % i,
                        'sửa lời hoặc tìm hình chứng minh trước khi gen giọng; không có hình trong nguồn thì ghi lý do và chủ quyết'))
        b = sens[i - 1][1] if i - 1 < len(sens) else None
        if b and hinh:
            keys = [c.get('clip') or c.get('img') for c in (b.get('cuts') or []) if (c.get('clip') or c.get('img'))]
            keys += [x for x in (b.get('clip'), b.get('img')) if x]
            miss = [k for k in dict.fromkeys(keys) if not _nhac_ten(k, hinh)]
            if miss:
                luu.append(('câu %d: hình chưa được mô tả trong cột chứng minh' % i, ', '.join(miss)))
    if len(rows) < len(sens):
        hong.append((label, '%d dòng / %d câu' % (len(rows), len(sens))))
    return hong, luu


def generic_phrases(S):
    """Cụm chung chung trong lời đọc (chiều sâu: nói con số, tên, cơ chế cụ thể thay vào)."""
    text = unicodedata.normalize('NFC', ' '.join(x['show'] for x in S)).lower()
    return [g for g in GENERIC_PHRASES if g in text]


def spoken_words(sent):
    """Số tiếng ước khi đọc: chữ số đọc thành khoảng hai tiếng."""
    return sum(2 if re.search(r'\d', w) else 1 for w in sent.split())


def _cue_pos(sent, cue):
    """Vị trí (0..1, theo số tiếng) của cụm `cue` trong câu, giống rlCue của reel.js."""
    norm = lambda w: re.sub(r'[.,:;?!]', '', w.lower())
    words, want = [norm(w) for w in sent.split()], [norm(w) for w in (cue or '').split() if norm(w)]
    for i in range(len(words) - len(want) + 1):
        if want and words[i:i + len(want)] == want:
            return i / max(1, len(words))
    return None


def visuals(S):
    """Danh sách hình theo thứ tự chiếu, ước thời lượng từ số tiếng.
    Mỗi hình: key (None = hình scene.js tự cắt, không trùng), kind ('clip' | 'own' | 'still'),
    sec, own, static, zoom, archive, sent (số câu, từ 1)."""
    out = []
    for i, (a, b, _) in enumerate(sentences_full(S)):
        if b is None:
            continue
        sec = spoken_words(a) * SEC_PER_WORD
        cuts = b.get('cuts') or []
        if cuts:
            starts = [0.0]
            for k, c in enumerate(cuts[1:], 1):
                pos = _cue_pos(a, c.get('at'))
                if pos is None or pos <= starts[-1]:
                    pos = max(starts[-1] + 0.05, k / len(cuts))
                starts.append(pos)
            starts.append(1.0)
            items = [(c, sec * (starts[k + 1] - starts[k]), c.get('own')) for k, c in enumerate(cuts)]
        else:
            n = max(1, int(b.get('shots') or 1))
            items = [(b, sec / n, b.get('own')) for _ in range(n)]
            if n > 1:
                items = [(dict(b, img=None, clip=None), d, o) for c, d, o in items]
        for c, d, own in items:
            # hình tự vẽ (scene.js) trên nền ảnh là hình riêng, không tính là dùng lại ảnh nền
            key = c.get('clip') or (None if own else c.get('img'))
            kind = 'clip' if c.get('clip') else ('own' if own or not key else 'still')
            frm, to = c.get('frm'), c.get('to')
            out.append(dict(key=key, kind=kind, sec=d, own=bool(own), static=bool(c.get('static')),
                            zoom=not (frm and to and list(frm) == list(to)),
                            archive=bool(c.get('archive') and (c.get('img') or c.get('clip'))), sent=i + 1))
    return out


def open_rules(S, CONF):
    """Luật 3 giây đầu (13/12/2026). Trả về danh sách (đạt?, nhãn, chi tiết)."""
    res = []
    full, V = sentences_full(S), visuals(S)
    if not full or not V:
        return res
    first = full[0][0]
    kind = (CONF.get('mo_dau') or '').strip()
    res.append((kind in OPEN_KINDS, '3 giây đầu theo một trong năm lý do dừng lướt',
                ('mo_dau=%r: %s' % (kind, OPEN_KINDS[kind])) if kind in OPEN_KINDS
                else "thiếu conf(mo_dau='%s')" % "'|'".join(OPEN_KINDS)))
    canh = (CONF.get('mo_dau_canh') or '').strip()
    res.append((len(canh.split()) >= 6, 'đã tả người xem THẤY gì ở giây 0–3',
                canh or "thiếu conf(mo_dau_canh='giây 0: …; giây 1,5: …; tới giây 3: …')"))
    if kind in ('chuyen-cua-ban', 'doan'):
        res.append((bool(YOU.search(first)), 'câu 1 nói thẳng với người xem ("bạn")', '"%s"' % first))
    v0 = V[0]
    # 17/12/2026: chủ không quay gì, mọi hình tự tạo (ưu tiên AI). Ảnh (kể cả ảnh AI) có zoom/lia cũng tính là chuyển động.
    moving = not v0['static'] and (v0['kind'] in ('clip', 'own') or v0['zoom'])
    res.append((moving, 'giây 0 có chuyển động (đoạn video, hình vẽ động, hoặc ảnh có zoom/lia), không đứng yên',
                '%s (%s)' % (v0['key'] or 'scene.js', 'đứng yên' if v0['static'] else v0['kind'])))
    # 17/12/2026: "giây 0 có tay/mặt người thật" chuyển thành gợi ý (goi_y_rules): luật cứng này đẩy reel mở bằng
    # clip kho người lạ thay vì chính vật của câu 1 (reel Bluetooth mở bằng tay cầm điện thoại, không thấy biểu tượng).
    starts, t = [], 0.0
    for v in V:
        starts.append(t)
        t += v['sec']
    n_open = len([x for x in starts if x < OPEN_SEC])
    sw = starts[1] if len(starts) > 1 else None
    res.append((n_open >= 2 and sw is not None and sw <= OPEN_SWITCH_MAX,
                'hình đổi trước giây %.0f (giây 0,5 khác giây 3)' % OPEN_SWITCH_MAX,
                '%d hình trong 3 giây đầu, hình 2 bắt đầu ở ~%s giây'
                % (n_open, ('%.1f' % sw) if sw is not None else '?')))
    return res


def payoff_rules(S, CONF):
    """Luật payoff 2 giây đầu và luật mời thử (16/12/2026). Chỉ cảnh báo (LƯU Ý), không chặn: máy không biết hình nào là
    đáng xem nhất, chỉ kiểm được người viết đã khai và hình đầu có chuyển động. Trả về danh sách (đạt?, nhãn, chi tiết)."""
    res = []
    full, V = sentences_full(S), visuals(S)
    if not full or not V:
        return res
    pay = (CONF.get('payoff_2s') or '').strip()
    res.append((len(pay.split()) >= 6, 'kết quả/hình đáng xem nhất đã khai nằm trong 2 giây đầu',
                pay or "thiếu conf(payoff_2s='hình hoặc kết quả nào hiện ở giây 0-2')"))
    res.append(((V[0]['kind'] in ('clip', 'own') or V[0]['zoom']) and not V[0]['static'],
                'hình giây 0-2 là cảnh chuyển động (nơi payoff hiện)', '%s' % (V[0]['key'] or 'scene.js')))
    # 17/12/2026: bỏ luật mời thử rồi bình luận; kết theo tình huống ở ket_rules().
    return res


def shot_rules(S):
    """Luật số hình, nhịp cắt, ảnh tĩnh, lặp hình (13/12/2026). Trả về danh sách (đạt?, nhãn, chi tiết)."""
    V = visuals(S)
    if not V:
        return []
    res = []
    total = sum(v['sec'] for v in V)
    keys = [v['key'] for v in V if v['key']]
    distinct = len(set(keys)) + len([v for v in V if not v['key']])
    need = int(-(-total // SEC_PER_VISUAL))
    res.append((distinct >= need, 'đủ hình khác nhau (≥ thời lượng / %.1f giây)' % SEC_PER_VISUAL,
                '%d hình trong ~%.0f giây (cần ≥ %d, nên ~%d)'
                % (distinct, total, need, round(total / SEC_PER_VISUAL_AIM))))
    avg = total / len(V)
    res.append((SHOT_AVG[0] <= avg <= SHOT_AVG[1], 'nhịp cắt %.1f–%.1f giây một hình' % SHOT_AVG,
                'TB %.2f giây / %d hình (tách câu bằng beat cuts=[...])' % (avg, len(V))))
    long_ = ['câu %d %s %.1fs' % (v['sent'], v['key'] or 'scene.js', v['sec']) for v in V
             if v['sec'] > (STATIC_MAX if v['static'] else MOVE_MAX)]
    res.append((not long_, 'cảnh động ≤ %.0f giây, hình đứng yên ≤ %.0f giây' % (MOVE_MAX, STATIC_MAX),
                ', '.join(long_) or 'đạt'))
    still = [v for v in V if v['kind'] == 'still']
    bad = ['%s %.1fs' % (v['key'], v['sec']) for v in still if v['sec'] > STILL_MAX]
    bad += ['%s không zoom/lia (frm = to)' % v['key'] for v in still if not v['zoom']]
    st = sum(v['sec'] for v in still)
    res.append((not bad and st <= STILL_SHARE * total,
                'ảnh tĩnh ≤ %.1f giây mỗi ảnh, có zoom/lia, tổng ≤ 1/2' % STILL_MAX,
                '; '.join(bad) or '%d ảnh, %.0f%% thời lượng' % (len(still), 100 * st / max(total, 1e-6))))
    dup = sorted({k for k in keys if keys.count(k) > 1})
    res.append((not dup, 'không dùng lại cùng một hình', ', '.join(dup) or 'đạt'))
    return res


def viral_rules(S, CONF):
    """Luật 13/12/2026. Trả về danh sách (đạt?, nhãn, chi tiết)."""
    res = []
    full = sentences_full(S)
    if not full:
        return res
    b0 = full[0][1]
    first_txt = full[0][0]
    res.append((bool(OPEN_GREET.search(first_txt)),
                'câu 1 bắt đầu bằng lời chào người xem ("Chào các bạn, ..."), rồi vào ngay câu hỏi (luật 18/12/2026)',
                '"%s"' % first_txt))
    # 17/12/2026: bỏ luật "câu 1 theo một trong ba kiểu" (cam / dau-tien / ban): công thức ép câu mở thành câu đố.
    # Câu hỏi đầu và lời chào chuyển thành gợi ý (goi_y_rules). Xem video-ngan/references/kich-ban-ngan.md.
    # 19/12/2026 (chủ: "Sửa luật", sau đánh giá Facebook 19/12: reel USB 16 TB 38% qua 3 giây hơn nhóm 22–27%; khung đầu để trống và phụ đề
    # chạy muộn; Meta AI khuyên mở bằng kết quả, chữ to cho người tắt tiếng): BỎ luật "beat 1 không head/kick/label" (luật 13/12/2026).
    # Beat 1 được có chữ to; vẫn chịu luật tiêu đề beat tối đa HEAD_MAX_WORDS tiếng (ngay dưới). Không bắt buộc: goi_y_rules chỉ nhắc.
    longh = []
    for a, b, _ in full:
        if b and b.get('head'):
            n = len([w for w in re.sub(r'\[\[|\]\]', ' ', b['head']).split() if re.search(r'\w', w)])
            if n > HEAD_MAX_WORDS:
                longh.append('%s (%d tiếng)' % (b.get('k'), n))
    res.append((not longh, 'tiêu đề beat tối đa %d tiếng' % HEAD_MAX_WORDS, ', '.join(longh) or 'đạt'))
    # 19/12/2026 (chủ: "sao lại có chữ đó vậy, loại bỏ ra khỏi video"): không chèn nhãn "Ảnh minh họa" / "Hình minh họa" lên video.
    # Báo hình AI bằng nhãn "Thông tin về AI" của Facebook khi đăng, không bằng chữ trên hình.
    nhan = []
    for a, b, _ in full:
        for ten in ('head', 'kick', 'label'):
            if b and re.search(r'minh\s*h[oọ]a', str(b.get(ten) or ''), re.I):
                nhan.append('%s.%s' % (b.get('k'), ten))
    res.append((not nhan, 'không có nhãn "Ảnh minh họa" trên video (chủ 19/12/2026)', ', '.join(nhan) or 'đạt'))

    res += open_rules(S, CONF)
    res += shot_rules(S)

    # 17/12/2026: bỏ luật "đáp án ở 50–80% lời đọc" và "sau đáp án 1–3 câu": giấu đáp án làm video mơ hồ.
    # Cách mới: nói câu hỏi của người xem, gỡ lo ngay, rồi đào sâu vì sao (references/kich-ban-ngan.md).

    noarch = []
    for i, (a, b, _) in enumerate(full):
        bb = b or {}
        arch = (bb.get('img') and bb.get('archive')) or any(
            (c.get('img') or c.get('clip')) and c.get('archive') for c in (b or {}).get('cuts') or [])
        if b is not None and PAST.search(a) and not arch:
            noarch.append('câu %d' % (i + 1))
    res.append((not noarch, 'nhắc chuyện cũ thì ảnh tư liệu kín khung (archive=True)',
                ', '.join(noarch) or 'đạt'))

    return res


def so_lon_chua_quy(S):
    """Số lớn chưa quy ra vật quen thuộc (gợi ý, không chặn)."""
    full = sentences_full(S)
    nocmp = []
    for i, (a, _, _) in enumerate(full):
        for m in BIG.finditer(a):
            raw, unit, dong = m.group(1).rstrip('.,'), m.group(2), m.group(3)
            try:
                val = float(raw.replace('.', '').replace(',', '.'))
            except ValueError:
                continue
            big = unit or val >= 1000
            if re.fullmatch(r'1\d{3}|20\d{2}', raw):
                big = False                       # mốc năm, không phải số lớn
            if big and not dong and not COMPARE.search(a):
                nocmp.append('câu %d: %s' % (i + 1, m.group(0).strip()))
    return nocmp


def short_rules(S, CONF):
    """Trả về danh sách (đạt?, nhãn, chi tiết). Dùng chung cho check.py và run.py (chặn trước khi tốn credit)."""
    res = []
    sens = sentences(S)
    if not sens:
        return res
    why = {k: v for k, v in (CONF.get('topic_why') or {}).items() if k in ('sai', 'tin', 'vn') and str(v).strip()}
    res.append((bool(why), 'đề tài qua luật chọn đề tài',
                ', '.join(sorted(why)) if why else "thiếu conf(topic_why={'sai'|'tin'|'vn': '...'})"))
    q = (CONF.get('hook_q') or '').strip()
    res.append((bool(q), 'đã ghi câu hỏi của người xem mà video trả lời', q or "thiếu conf(hook_q='...')"))
    # 17/12/2026: bỏ luật "không hình tự vẽ (own=True)". Chủ không quay gì, mọi hình tự tạo: hình AI là nguồn chính cho
    # minh họa, cảnh giao diện app vẽ bằng code (mockup) để chữ đúng. Hình vẽ được liệt kê ở mục GỢI Ý để người duyệt xem.
    return res + viral_rules(S, CONF) + ket_rules(S, CONF)


# ── Kết theo tình huống (chủ chốt 17/12/2026) ──
# "Kết thúc nên tùy theo tình huống: lưu video về máy nếu thấy hữu ích, hẹn và gặp lại... chứ không phải lúc nào
# cũng hỏi mở để ăn bình luận. Hơn 10 video rồi có hiệu quả đâu." Máy chỉ kiểm được kiểu đã khai và chữ khóa ở câu cuối.
CHAO_KET = re.compile(r'hẹn\s+gặp\s+lại|tạm\s+biệt|hẹn\s+bạn')     # lời chào kết chuẩn (kich-ban-ngan.md, "Kết chuẩn")

KET_KINDS = {
    'chot': ('nhắc lại kết luận bằng một câu', None),
    'luu': ('video mẹo, hướng dẫn: mời lưu video lại để làm theo', r'\blưu\b'),
    'viec': ('một việc người xem làm được ngay', None),
    'hen': ('hẹn gặp lại hoặc hẹn phần sau (chỉ khi phần sau có thật)', r'(hẹn|gặp lại|phần sau|video sau|tập sau|kỳ sau)'),
}


def ket_rules(S, CONF):
    """Trả về danh sách (đạt?, nhãn, chi tiết). Dùng chung cho check.py và run.py."""
    full = sentences_full(S)
    if not full:
        return []
    kind = (CONF.get('ket') or '').strip()
    res = [(kind in KET_KINDS, 'đã chọn kiểu kết theo tình huống',
            ('ket=%r: %s' % (kind, KET_KINDS[kind][0])) if kind in KET_KINDS
            else "thiếu conf(ket='%s')" % "'|'".join(KET_KINDS))]
    pat = KET_KINDS.get(kind, (None, None))[1]
    if pat:
        last = full[-1][0]
        # 21/12/2026: câu chào kết chuẩn ("Hẹn gặp lại các bạn nhé.") đứng sau câu kết; kiểu kết xét câu liền trước nó
        if kind != 'hen' and len(full) > 1 and CHAO_KET.search(last.lower()):
            last = full[-2][0]
        res.append((bool(re.search(pat, last.lower())), 'câu cuối đúng kiểu kết %r' % kind, '"%s"' % last))
    return res


def phat_am_rules(S, CONF, topic):
    """21/12/2026: 11max đọc "AI" thành "ai". Chữ viết tắt trong say phải có trong doc/phat_am.json."""
    import phat_am
    res = []
    says = ' '.join(s['say'] for s in S)
    thieu = phat_am.chua_co(says)
    res.append((not thieu, 'chữ viết tắt trong say đều có trong phat_am.json',
                'chưa có: %s (thêm vào doc/phat_am.json, kèm cách đọc theo âm tiếng Việt)' % ', '.join(thieu) if thieu else ''))
    co = phat_am.da_co(says)
    if co:
        bat = phat_am.bat(CONF, topic)
        res.append((bat, 'từ điển phát âm đang BẬT cho reel có chữ viết tắt (%s)' % ', '.join(co),
                    'reel đã có bản đọc trong build/tts11max nên phat_am tự TẮT: 11max sẽ đọc "AI" thành "ai". '
                    'Chỉ đặt conf(phat_am=True) khi chấp nhận thu lại (tốn credit)'))
    return res


def khop_hinh_rules(topic, CONF):
    """21/12/2026 (chủ chê hình không ăn khớp lời): reel có conf(khop_hinh=True) phải có khop-hinh.md do người duyệt hình
    (subagent riêng, đã xem từng khung giữa mỗi hình) ghi, đúng mã dựng hiện tại, kết luận ĐẠT. Người dựng không tự viết."""
    import khop_hinh
    co, ma_t, kl = khop_hinh.doc_khop(topic)
    ma = khop_hinh.ma_dung(topic)
    return [
        (co, 'có khop-hinh.md (duyệt hình khớp lời từng câu)', '' if co else 'thiếu: chạy khop_hinh.py rồi cho người duyệt hình xem từng ảnh trong khop-hinh/'),
        (co and ma_t == ma, 'khop-hinh.md đúng với lời và hình hiện tại (mã dựng)', 'trong tệp: %s, hiện tại: %s' % (ma_t or 'không có mã', ma)),
        (co and kl == 'ĐẠT', 'duyệt hình khớp lời kết luận ĐẠT', 'kết luận: %s' % (kl or 'chưa có')),
    ]


def ke_hoach_rules(topic, CONF):
    """21/12/2026 (luật hình ảnh 5 và 'không bỏ phí video AI'): kế hoạch hình phải được người duyệt (subagent riêng) so từng prompt với từng câu
    đọc TRƯỚC khi tạo clip; mỗi clip tạo ra phải được dùng đủ 10 giây; không cảnh màn hình đen/trống. Trả về [(chặn?, đạt?, nhãn, chi tiết)].
    Clip chưa có file: chặn (HỎNG). Clip đã có file (reel làm trước luật này): chỉ LƯU Ý."""
    import khop_hinh
    res = []
    try:
        d = json.load(io.open(os.path.join(topic, 'tai-nguyen.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return res
    def co_file(tep):
        return any(os.path.exists(os.path.join(topic, 'assets', f, tep)) for f in ('gemini', 'flow'))
    muc = d.get('muc', [])
    chua = sorted({m['video']['tep'] for m in muc if m.get('video') and 'phu' not in (m['nguon'] if isinstance(m.get('nguon'), list) else [m.get('nguon')])
                   and not co_file(m['video']['tep'])})
    chan = bool(chua)                      # còn clip chưa tạo: đây là cổng trước khi tạo
    co, ma_t, kl = khop_hinh.doc_ke_hoach(topic)
    ma = khop_hinh.ma_ke_hoach(topic)
    ok = co and ma_t == ma and kl == 'ĐẠT'
    res.append((chan, ok, 'kế hoạch hình đã qua duyệt TRƯỚC khi tạo clip (doi-chieu-truoc.md: mã kế hoạch khớp, kết luận ĐẠT)',
                ('chưa có doi-chieu-truoc.md' if not co else 'mã trong tệp %s, hiện tại %s, kết luận %s' % (ma_t or '?', ma, kl or '?'))
                + ('; clip chưa tạo: %s' % ', '.join(chua) if chua else '; (clip đã có sẵn, làm trước luật này)')))
    ts = []
    for tep, ws in khop_hinh.dung_goc(topic).items():
        g = khop_hinh._gop(ws)
        if g < 9.5:
            ts.append('%s dùng %.1f/10 giây' % (tep, g))
    res.append((chan, not ts, 'mỗi clip AI được dùng đủ 10 giây (không bỏ phí)', '; '.join(ts)))
    dk = khop_hinh.dieu_kien_hinh(topic)      # chủ 22/12/2026: điều kiện hình của de-tai.md phải có trong prompt trước khi tạo
    if dk:
        kq = khop_hinh.doc_dk_hinh(topic)
        thieu = [str(n) for n, _ in dk if n not in kq]
        lech = [str(n) for n, _ in dk if kq.get(n) == 'LỆCH']
        res.append((chan, not thieu and not lech,
                    'mọi điều kiện hình của de-tai.md đã viết rõ trong prompt (doi-chieu-truoc.md, mục "Điều kiện hình của de-tai.md")',
                    '; '.join(x for x in ('chưa ghi điều kiện ' + ', '.join(thieu) if thieu else '',
                                          'LỆCH điều kiện ' + ', '.join(lech) if lech else '') if x)))
    den = []
    for m in muc:
        pr = m.get('prompt', '')
        if re.search(r'screen[^.;]{0,40}(dark|not visible|unreadable|blank|black)|(dark|blank|black)[^.;]{0,20}screen', pr, re.I):
            den.append(m['key'])
    res.append((bool(den) and any(not co_file(m['video']['tep']) for m in muc if m['key'] in den and m.get('video')), not den,
                'prompt không để màn hình điện thoại/máy tính tối, trống (màn hình đang dùng phải có nội dung hợp câu; chữ/số chèn khi dựng)',
                ', '.join(den)))
    return res


def goi_y_rules(S, CONF):
    """Gợi ý (LƯU Ý), KHÔNG chặn, kể cả trong run.py. 17/12/2026: các luật cũ dưới đây là công thức máy móc;
    giữ để người viết tự cân nhắc, người duyệt (skill duyet-kich-ban) mới là người quyết."""
    res = []
    full = sentences_full(S)
    if not full:
        return res
    first = full[0][0]
    n1 = len(first.split())
    res.append((n1 < HOOK_MAX_WORDS + 4, 'câu 1 gọn (dưới %d từ)' % (HOOK_MAX_WORDS + 4), '%d từ: "%s"' % (n1, first)))
    ask = first.rstrip().endswith('?')
    res.append((not ask or bool(YOU.search(first)), 'câu 1 nếu là câu hỏi thì là câu người xem hay tự hỏi',
                ('"%s"' % first) if ask else 'câu kể'))
    point = [(a, POINTING.search(a).group(0)) for a, _, _ in full if POINTING.search(a)]
    res.append((not point, 'không có từ chỉ trỏ mơ hồ ("thế này", "cái này", "như vậy"...): câu phải rõ khi chỉ nghe (luật 18/12/2026)',
                '; '.join('"%s" trong "%s"' % (w, a) for a, w in point) or 'đạt'))
    text = ' '.join(a for a, _, _ in full)
    toks = [m.group(0) for m in NUM.finditer(text)]
    years = [t for t in toks if re.fullmatch(r'1\d{3}|20\d{2}', t)]
    nums = [t for t in toks if t not in years]
    res.append((len(nums) <= MAX_NUMBERS + 2, 'không quá %d con số (mỗi số có lý do ở lại)' % (MAX_NUMBERS + 2),
                ', '.join(nums) or 'không có'))
    res.append((len(years) <= MAX_YEARS + 1, 'không quá %d mốc năm' % (MAX_YEARS + 1), ', '.join(years) or 'không có'))
    nocmp = so_lon_chua_quy(S)
    res.append((not nocmp, 'số lớn quy ra vật quen thuộc (bằng, gấp, cỡ...)', '; '.join(nocmp) or 'đạt'))
    V = visuals(S)
    b0 = full[0][1] or {}
    # 21/12/2026 (chủ: reel kết mà không có lời chào "hẹn gặp lại"): câu cuối của thẻ cuối nên là lời chào kết chuẩn.
    # Chỉ nhắc (LƯU Ý) để các reel cũ vẫn chạy; reel mới theo kich-ban-ngan.md mục "Kết chuẩn".
    if full:
        res.append((bool(CHAO_KET.search(full[-1][0].lower())),
                    'câu cuối là lời chào kết chuẩn ("Hẹn gặp lại các bạn nhé.")', '"%s"' % full[-1][0]))
    # 19/12/2026: khung đầu nên có chữ to ngắn (một dòng, tối đa HEAD_MAX_WORDS tiếng) chứa kết quả hay con số, cho người tắt tiếng.
    res.append((bool(b0.get('head')), 'khung đầu (beat 1) có chữ to ngắn chứa kết quả/con số (gợi ý 19/12/2026, không bắt buộc)',
                (b0.get('head') or 'không có head').replace('\n', ' / ')))
    c0 = (b0.get('cuts') or [b0])[0]
    if V:
        res.append((bool(c0.get('nguoi')) or bool(c0.get('vat')),
                    'giây 0 cho thấy chính điều câu 1 nói (ảnh thật, hình AI hay mockup; cut vat=True)',
                    c0.get('clip') or c0.get('img') or 'scene.js'))
        own = sorted({v['key'] or '(cảnh vẽ bằng code)' for v in V if v['own']})
        if own:
            res.append((False, 'có cảnh vẽ bằng code (own=True): người duyệt xem chữ trên giao diện đúng từng bước',
                        ', '.join(own)))
    return res


# ── Ghi chú giọng từng câu (chủ chốt 17/12/2026: "cách đọc phải có ngữ cảnh") ──
# kich-ban.md có bảng với cột "Giọng": mỗi câu một dòng, ghi cảm xúc, chỗ ngắt, chữ nhấn. Ghi chú nào truyền được
# vào 11max thì đã viết vào script.py (dấu ngắt <#0.4#> trong say, shot(cam=...)); phần còn lại là ghi chú cho người nghe duyệt.
def giong_rows(text):
    """Đọc bảng có cột "Giọng" trong kich-ban.md. Trả về [(ô đầu, ô giọng)]."""
    rows, col = [], None
    for ln in (text or '').splitlines():
        if not ln.lstrip().startswith('|'):
            col = None
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        plain = [re.sub(r'[*`]', '', c).strip().lower() for c in cells]
        if col is None:
            if 'giọng' in plain:
                col = plain.index('giọng')
            continue
        if re.fullmatch(r'[-: ]*', ''.join(cells)):
            continue
        rows.append((cells[0][:40], cells[col] if col < len(cells) else ''))
    return rows


def giong_rules(topic, S, CONF):
    """Trả về danh sách (đạt?, nhãn, chi tiết). Dùng chung cho check.py và run.py (chặn trước khi tốn credit)."""
    label = 'kich-ban.md: mỗi câu có ghi chú giọng (cảm xúc, ngắt, nhấn)'
    path = os.path.join(topic, 'kich-ban.md')
    if not os.path.exists(path):
        return [(False, label, 'thiếu kich-ban.md (skill duyet-kich-ban, mục "Khuôn kich-ban.md")')]
    with io.open(path, encoding='utf-8-sig') as f:
        rows = giong_rows(f.read())
    need = len(sentences_full(S))
    if not rows:
        return [(False, label, 'kich-ban.md chưa có bảng có cột "Giọng"')]
    empty = [c for c, g in rows if len(re.findall(r'\w+', g)) < 2]
    res = [(len(rows) >= need, 'kich-ban.md: đủ dòng cho mọi câu (cả thẻ cuối)', '%d dòng / %d câu' % (len(rows), need)),
           (not empty, label, ('câu thiếu ghi chú: ' + '; '.join(empty[:8])) if empty else '%d câu' % len(rows))]
    bad = sorted({x.get('cam') for x in S if x.get('cam')} - set(__import__('docfilm').GIONG_CAM))
    res.append((not bad, 'cảm xúc giọng hợp lệ (shot cam=...)', ', '.join(bad) or 'đạt'))
    return res


# ── Duyệt tổng thể trước khi gen giọng (chủ chốt 17/12/2026: "review tổng thể trước khi gen giọng và gen video chính") ──
# duyet.md do skill duyet-kich-ban viết. Gen giọng chỉ chạy khi: người duyệt kết luận ĐẠT và ghi "Người duyệt: Claude mây"
# (chủ chốt 17/12/2026: chủ không duyệt nội dung, Claude mây duyệt thay; chủ cũng bỏ bước xác nhận credit), và mã kịch bản trong duyet.md khớp lời đọc hiện tại (sửa một chữ sau khi duyệt là phải duyệt lại).
def kich_ban_ma(S):
    import hashlib
    raw = '\n'.join(x['say'] for x in S)
    return hashlib.sha256(raw.encode('utf-8')).hexdigest()[:10]


def ai_rules(topic, S):
    """Hình AI (chủ chốt 17/12/2026): nguồn chính cho minh họa, được dùng cả ở 3 giây đầu; không làm bằng chứng cho
    sản phẩm hay sự kiện có thật. Trả về (hong, luu): hai danh sách (nhãn, chi tiết). hong hiện luôn rỗng."""
    import docfilm
    cf = os.path.join(docfilm.assets_dir(topic), 'credits.json')
    creds = json.load(io.open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    hong, luu = [], []
    dung = [v['key'] for v in visuals(S) if v['key'] and (creds.get(v['key']) or {}).get('ai')]
    if dung:
        luu.append(('có hình AI: người duyệt xác nhận không hình nào làm bằng chứng cho sản phẩm, sự kiện, giao diện thật',
                    ', '.join(sorted(set(dung)))))
        # 18/12/2026 (chủ đặt): hình và clip tạo bằng Gemini phải bỏ logo ngôi sao (chỉ bằng cắt khung); credits.json ghi cat_logo=true
        chua_cat = sorted({k for k in dung if 'gemini' in (creds[k].get('src') or '').lower() and not creds[k].get('cat_logo')})
        if chua_cat:
            hong.append(('hình Gemini phải được cắt bỏ logo (x 0,07 đến 0,93, y 0 đến 0,86, rồi phóng lại 9:16), credits.json ghi cat_logo',
                         'chưa ghi đã cắt: ' + ', '.join(chua_cat)))
        that = sorted({k for k in dung if creds[k].get('trong_nhu_that')})
        if that:
            luu.append(('hình AI trông như ảnh thật: khi đăng bật nhãn "Thông tin về AI" (luật Meta 12/2026)', ', '.join(that)))
    return hong, luu


def de_tai_rules(topic):
    """Duyệt đề tài trước khi viết (skill duyet-kich-ban mục 0). check.py và run.py chặn nếu chưa đạt."""
    path = os.path.join(topic, 'de-tai.md')
    label = 'đề tài đã duyệt trước khi viết (de-tai.md: "Kết luận đề tài: ĐẠT")'
    if not os.path.exists(path):
        return [(False, label, 'thiếu de-tai.md (skill duyet-kich-ban, mục 0)')]
    with io.open(path, encoding='utf-8-sig') as f:
        t = f.read()
    ok = bool(re.search(r'Kết luận đề tài:\s*\**\s*ĐẠT', t))
    return [(ok, label, '' if ok else 'chưa có dòng "Kết luận đề tài: ĐẠT"')]


def duyet_rules(topic, S):
    """Trả về danh sách (đạt?, nhãn, chi tiết). run.py chặn bước giọng nếu chưa đạt; check.py chỉ nhắc."""
    path = os.path.join(topic, 'duyet.md')
    ma = kich_ban_ma(S)
    if not os.path.exists(path):
        return [(False, 'đã duyệt tổng thể kịch bản (duyet.md)', 'thiếu duyet.md; mã kịch bản hiện tại: %s' % ma)]
    with io.open(path, encoding='utf-8-sig') as f:
        t = f.read()
    m = re.search(r'Mã kịch bản:\s*`?([0-9a-f]{6,})', t)
    ok_review = bool(re.search(r'^Kết luận:\s*\**\s*ĐẠT', t, re.M))
    thieu = [h for h in ('3 giây đầu', 'So với số liệu') if not re.search(r'^#+\s*' + h, t, re.M)]
    ng = re.search(r'^Người duyệt:\s*(.+)', t, re.M)
    ng_ok = bool(ng) and bool(re.search(r'claude\s+mây', ng.group(1), re.I))
    return [
        (bool(m) and m.group(1) == ma, 'duyet.md đúng với lời đọc hiện tại (mã kịch bản)',
         'duyet.md: %s, hiện tại: %s' % (m.group(1) if m else 'không có mã', ma)),
        (ok_review, 'người duyệt kết luận ĐẠT (duyet.md)', '' if ok_review else 'chưa có dòng "Kết luận: ĐẠT"'),
        (not thieu, 'duyet.md có mục "3 giây đầu" và "So với số liệu"', ('thiếu mục: ' + ', '.join(thieu)) if thieu else ''),
        (ng_ok, 'duyệt nội dung bởi Claude mây (dòng "Người duyệt: Claude mây")', ng.group(1).strip() if ng else 'thiếu dòng "Người duyệt:"'),
    ]


def voice_rule(CONF):
    """Giọng mặc định là 11max (Cừu Ngộ Đạo). edge-tts chỉ khi chủ dự án yêu cầu rõ."""
    voice = str(CONF.get('voice', ''))
    from tts_11max import is_11max
    good = is_11max(voice) or bool(CONF.get('giong_mien_phi'))
    detail = voice if good else ('voice=%r không phải 11max; xóa dòng voice để về giọng '
                                  'Cừu Ngộ Đạo, hoặc thêm giong_mien_phi=True nếu chủ đã yêu cầu edge-tts' % voice)
    return good, 'giọng đọc là 11max (edge-tts chỉ khi được yêu cầu)', detail


def check_script(topic):
    import docfilm
    S, MEDIA, CONF = docfilm.load(topic)
    short = CONF['kind'] == 'short'
    print('\n== KỊCH BẢN ==')
    ck(*voice_rule(CONF))
    n_say = sum(len(x['say'].split()) for x in S)
    wpm = 165 * (1 + int(str(CONF['rate']).rstrip('%')) / 100.0)
    if short:
        # Video ngắn không thể có 8 mục. Thay bằng cổng về thời lượng, vì đó mới là
        # điều kiện thật: dưới 10 giây Facebook không tính tiền, quá 140 giây thì không còn là video ngắn.
        secs = n_say / wpm * 60
        ck(len(S) >= 2, 'số mục', '%d mục, %d từ đọc (~%.0f giây)' % (len(S), n_say, secs))
        ck(SHORT_MIN_SEC <= secs <= SHORT_MAX_SEC, 'thời lượng video ngắn (ước từ số từ)',
           '~%.0f giây (cần %d-%d)' % (secs, SHORT_MIN_SEC, SHORT_MAX_SEC))
    else:
        ck(len(S) >= 8, 'số mục', '%d mục, %d từ đọc (~%.1f phút ở nhịp %s)'
           % (len(S), n_say, n_say / wpm, CONF['rate']))

    # Số trong lời đọc phải viết bằng chữ, không thì máy đọc sai
    digits = [i for i, x in enumerate(S) if re.search(r'\d', docfilm.bo_ngat(x['say']))]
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

    if short:
        print('\n== LUẬT VIDEO NGẮN ==')
        for good, label, detail in short_rules(S, CONF):
            ck(good, label, detail)
        print('\n== GỢI Ý (không chặn; người duyệt quyết) ==')
        for good, label, detail in goi_y_rules(S, CONF):
            warn(good, label, detail)
        for good, label, detail in phat_am_rules(S, CONF, topic):
            warn(good, label, detail)
        if CONF.get('khop_hinh'):
            print('\n== KẾ HOẠCH HÌNH (21/12/2026) ==')
            for chan, good, label, detail in ke_hoach_rules(topic, CONF):
                (ck if chan else warn)(good, label, detail)
        print('\n== GIỌNG VÀ DUYỆT (17/12/2026) ==')
        for good, label, detail in de_tai_rules(topic):
            ck(good, label, detail)
        a_hong, a_luu = ai_rules(topic, S)
        for label, detail in a_hong:
            ck(False, label, detail)
        for label, detail in a_luu:
            warn(False, label, detail)
        for good, label, detail in giong_rules(topic, S, CONF):
            ck(good, label, detail)
        for good, label, detail in duyet_rules(topic, S):
            warn(good, label, detail + ' (run.py chặn bước giọng nếu chưa đạt)')
        print('  mã kịch bản hiện tại: %s' % kich_ban_ma(S))

    has_outro = any(x['type'] == 'outro' for x in S)
    ck(has_outro, 'có thẻ cuối (câu chốt)', '' if has_outro else 'thiếu outro()')

    era = CONF['era']
    out_of_range = [i for i, x in enumerate(S) if not (era[0] <= x['year_pos'] <= era[1])]
    ck(not out_of_range, 'year_pos nằm trong khoảng era', '' if not out_of_range else 'mục %s' % out_of_range)

    # Chú thích đăng Facebook: cùng ngưỡng với run.py và fbcheck.py (dưới 380, tính cả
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
    for good, label, detail in bait_rules(S, CONF, title):      # mọi loại phim, cả phim tài liệu dài (16/12/2026)
        ck(good, label, detail)
    if short:
        for good, label, detail in nguon_rules(topic, S):
            ck(good, label, detail)
        h_hong, h_luu = hinh_rules(topic, S)
        for label, detail in h_hong:
            ck(False, label, detail)
        for label, detail in h_luu:
            warn(False, label, detail)
        if not h_hong:
            ck(True, 'research.md: mỗi câu có hình chứng minh điều gì (luật hình chứng minh)', '%d lưu ý' % len(h_luu))
        for good, label, detail in payoff_rules(S, CONF):
            warn(good, label, detail)
        # 21/12/2026 (reel RAM "dựt dựt"): đoạn nguồn phải phủ hết khe, không chồng, hình liền kề cùng video gốc phải liền nhau và không zoom riêng
        import kiem_chuyen_dong
        cuts_seq = []
        for _a, _b, _o in sentences_full(S):
            if _b is not None:
                cuts_seq += list(_b.get('cuts') or [_b])
        import tempfile
        da_giong = os.path.exists(os.path.join(tempfile.gettempdir(), 'doc_' + (CONF.get('slug') or os.path.basename(topic)),
                                               'timeline.json'))
        m_hong, m_luu = kiem_chuyen_dong.rules_truoc_giong(topic, visuals(S), cuts_seq, da_giong)
        for label, detail in m_hong:
            ck(False, label, detail)
        for label, detail in m_luu:
            warn(False, label, detail)
        if not m_hong and kiem_chuyen_dong.cua_so(topic):
            ck(True, 'đoạn nguồn phủ khe, không chồng, chỗ nối cùng video liền nhau (kiểm trước giọng)', '%d lưu ý' % len(m_luu))
        print('\n== HÌNH: CHỌN ĐỀ TÀI THEO HÌNH (17/12/2026) ==')
        import nguon_hinh
        k_hong, k_luu, k_tom = nguon_hinh.ke_hoach_rules(topic)
        for d in k_hong:
            ck(False, 'kế hoạch hình (tai-nguyen.json "cau")', d)
        for d in k_luu:
            warn(False, 'kế hoạch hình', d)
        if not k_hong:
            ck(True, 'kế hoạch hình đủ: mỗi câu có hình chính, clip kho ≤ 1/3', k_tom)
        s_hong, s_luu, s_tom = nguon_hinh.kich_ban_rules(topic, S)
        for d in s_hong:
            ck(False, 'nguồn hình trong kịch bản', d)
        for d in s_luu:
            warn(False, 'nguồn hình trong kịch bản', d)
        if not s_hong:
            ck(True, 'nguồn hình trong kịch bản: clip kho chỉ phụ, ảnh AI chỉ minh họa', s_tom)
        gp = generic_phrases(S)
        warn(not gp, 'lời đọc không dùng chữ chung chung (chiều sâu: nói tên, số, cơ chế cụ thể)', ', '.join('"%s"' % g for g in gp))
        # Dòng đầu title.txt phải là một tiêu đề ngắn (cùng ngưỡng với skill tieu-de, nguồn: quydinh.py)
        t_hong, t_luu = title_length_rules(title)
        for label, detail in t_hong:
            ck(False, label, detail)
        for label, detail in t_luu:
            warn(False, label, detail)
        if title and not (t_hong or t_luu):
            ck(True, 'dòng đầu title.txt là tiêu đề ngắn', '')

    print('\n== ẢNH TƯ LIỆU ==')
    used = sorted({k for it in S for k in (it.get('media') or [])})
    vids = sorted({k for it in S for k in (it.get('clips') or [])})
    adir = docfilm.assets_dir(topic)
    cf = os.path.join(adir, 'credits.json')
    creds = json.load(open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    hint = ' (chạy: python tai_nguyen.py %s --tat-ca)' % topic if os.path.exists(
        os.path.join(topic, 'tai-nguyen.json')) else ''
    miss = [k for k in used if not os.path.exists(os.path.join(adir, k + '.jpg'))]
    ck(not miss, 'ảnh nào cũng có file', '' if not miss else 'thiếu: ' + ', '.join(miss) + hint)
    if vids:
        import clips
        vmiss = [k for k in vids if not clips.find_clip(topic, k)]
        ck(not vmiss, 'đoạn video nào cũng có file (assets/clips/)',
           '%d đoạn' % len(vids) if not vmiss else 'thiếu: ' + ', '.join(vmiss) + hint)
    used = used + vids
    nolic = [k for k in used if k not in creds]
    ck(not nolic, 'ảnh nào cũng có nguồn + giấy phép',
       '' if not nolic else 'không rõ nguồn: ' + ', '.join(nolic) + (hint or ' (phải ghi tay vào credits.json)'))
    bad = [k for k in used if k in creds and
           any(b in (creds[k].get('lic') or '').lower()
               for b in ('non-commercial', 'nc-', 'nd-', 'fair use', 'non-free'))]
    ck(not bad, 'không dùng giấy phép cấm dùng lại', '' if not bad else ', '.join(bad))
    # Ảnh bắt buộc ghi tên: chỉ CC BY (không SA) và chỉ khi credits.json có "hien" (dòng tên tác giả hiện trên hình
    # khi ảnh đó lên màn hình, chủ cho phép 18/12/2026). BY-SA vẫn chặn (chủ chưa cho phép).
    needby = [k for k in used if k in creds and re.search(
        r'(?<![a-z])cc(?![a-z0-9])[^a-z]*by(?![a-z])', (creds[k].get('lic') or '').lower())
        and not (re.search(r'by[\s-]*nc|sa\b|share', (creds[k].get('lic') or '').lower()) is None
                 and (creds[k].get('hien') or '').strip())]
    ck(not needby, 'ảnh bắt buộc ghi tên chỉ dùng khi là CC BY và có dòng tên tác giả hiện trên hình (BY-SA không dùng)',
       '' if not needby else ', '.join(needby) + ' (CC BY thì thêm "hien" vào credits.json; BY-SA thì đổi ảnh khác)')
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
        ck(SHORT_MIN_SEC <= tl['total'] <= SHORT_MAX_SEC, 'thời lượng thật của video ngắn',
           '%.1f giây (cần %d-%d)' % (tl['total'], SHORT_MIN_SEC, SHORT_MAX_SEC))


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
        # Soát đúng file của bản đang dựng (<chu-de>/build/ban-dung/<slug>.srt, cách cũ: <chu-de>/out/),
        # đừng vớ phụ đề bản cũ như <slug>-edge.srt
        import paths
        srt = paths.find_srt(topic, CONF['slug'] or os.path.basename(topic))
        if srt:
            check_srt(srt)
        else:
            print('\n== PHỤ ĐỀ ==')
            ck(False, 'có file <slug>.srt trong <chu-de>/build/ban-dung', 'chạy run.py --only srt')
        check_frames(work, vert, short)
        if short:
            import kiem_chuyen_dong
            kiem_chuyen_dong.check_motion(topic, work, vert, ck, warn)
            if CONF.get('khop_hinh'):
                print('\n== HÌNH KHỚP LỜI (21/12/2026) ==')
                for good, label, detail in khop_hinh_rules(topic, CONF):
                    ck(good, label, detail)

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

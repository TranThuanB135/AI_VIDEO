# -*- coding: utf-8 -*-
"""
Tải ảnh tư liệu THẬT từ Wikimedia Commons cho một chủ đề, kèm giấy phép và nguồn.
Chỉ nhận giấy phép cho phép dùng lại; loại thẳng ảnh phi thương mại / không phái sinh / fair use.

  python fetch_media.py <chu-de>                 # tải những ảnh còn thiếu
  python fetch_media.py <chu-de> --sheet         # ghép bảng ảnh để XEM LẠI BẰNG MẮT
  python fetch_media.py <chu-de> --redo khoa1,khoa2   # tải lại mấy khóa này (ảnh lạc đề)
  python fetch_media.py <chu-de> --search "từ khóa"   # tìm thử, in kết quả

Ra: <chu-de>/assets/<khóa>.jpg và <chu-de>/assets/credits.json
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

import docfilm

API = 'https://commons.wikimedia.org/w/api.php'
UA = 'DealyDocResearch/1.0 (educational documentary; contact via site owner)'

# Giấy phép chấp nhận được (dùng lại có ghi nguồn)
OK_LIC = ('public domain', 'pd-', 'cc0', 'cc by', 'cc-by', 'cc-zero', 'attribution')
BAD_LIC = ('non-commercial', 'nc-', 'nd-', 'fair use', 'non-free')


_last = [0.0]


def api(params):
    """Commons trả 429 nếu gọi dồn dập, và khi bị chặn thì nó treo rất lâu. Giãn nhịp + thử lại."""
    params = dict(params, format='json', formatversion='2')
    url = API + '?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        wait = 0.45 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            return json.load(urllib.request.urlopen(req, timeout=30))
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 3:
                raise
            time.sleep(3 + attempt * 4)
    raise RuntimeError('Commons chặn (429) sau 4 lần thử')


def search(term, limit=10):
    r = api({'action': 'query', 'list': 'search', 'srsearch': term + ' filetype:bitmap',
             'srnamespace': '6', 'srlimit': str(limit)})
    return [x['title'] for x in r.get('query', {}).get('search', [])]


def info(title):
    r = api({'action': 'query', 'titles': title, 'prop': 'imageinfo',
             'iiprop': 'url|extmetadata|size', 'iiurlwidth': '1920'})
    pages = r.get('query', {}).get('pages', [])
    if not pages or 'imageinfo' not in pages[0]:
        return None
    ii = pages[0]['imageinfo'][0]
    md = ii.get('extmetadata', {})

    def g(k):
        return (md.get(k, {}) or {}).get('value', '') or ''

    def strip(s):
        return re.sub(r'<[^>]+>', '', s).strip()

    # w/h phải là kích thước ẢNH GỐC, không phải của bản thu nhỏ: MediaWiki vẫn trả thumbwidth
    # bằng đúng cỡ mình xin (1920) kể cả khi ảnh gốc chỉ rộng 280 px, nên lọc theo thumbwidth
    # sẽ cho lọt ảnh bé tí rồi phóng to lên — vỡ hạt khi dựng Full HD.
    return dict(title=pages[0]['title'], url=ii.get('thumburl') or ii['url'],
                full=ii['url'], w=ii['width'], h=ii['height'],
                tw=ii.get('thumbwidth', ii['width']),
                lic=strip(g('LicenseShortName')), licurl=g('LicenseUrl'),
                artist=strip(g('Artist'))[:120], credit=strip(g('Credit'))[:160],
                desc=strip(g('ImageDescription'))[:200], date=strip(g('DateTimeOriginal'))[:40],
                page='https://commons.wikimedia.org/wiki/' +
                     urllib.parse.quote(pages[0]['title'].replace(' ', '_')))


def usable(lic):
    low = (lic or '').lower()
    if any(b in low for b in BAD_LIC):
        return False
    return any(o in low for o in OK_LIC)


# Thang cỡ để xin bản thu nhỏ. Wikimedia chỉ phục vụ cỡ ĐÃ DỰNG SẴN cho đúng file đó,
# và danh sách cỡ khác nhau tùy file, nên phải thử lần lượt chứ không đoán được.
THUMB_SIZES = (1920, 1600, 1280, 1024, 960, 900)


def real_thumb(title, orig_w, minw):
    """Tìm link bản thu nhỏ THẬT (có '/thumb/') rộng nhất mà vẫn >= minw.

    Bẫy: khi xin một cỡ chưa dựng, API vẫn trả về thumbwidth đúng bằng cỡ mình xin nhưng
    thumburl lại là link FILE GỐC — và Wikimedia chặn (429/400) việc tải file gốc dồn dập,
    thông báo lỗi nói thẳng là phải dùng bản thu nhỏ. Vì vậy chỉ được tin link có '/thumb/'.
    """
    for w in THUMB_SIZES:
        if w >= orig_w or w < minw:
            continue
        try:
            r = api({'action': 'query', 'titles': title, 'prop': 'imageinfo',
                     'iiprop': 'url|size', 'iiurlwidth': str(w)})
            ii = r['query']['pages'][0]['imageinfo'][0]
        except Exception:
            continue
        u = ii.get('thumburl') or ''
        if '/thumb/' in u:
            return u, ii.get('thumbwidth', w)
    return None, 0


def download(url, path):
    """Tải một link ảnh, có giãn nhịp và thử lại khi bị chặn tạm (429)."""
    last = None
    for retry in range(3):
        wait = 0.45 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            data = urllib.request.urlopen(req, timeout=90).read()
            open(path, 'wb').write(data)
            return len(data)
        except urllib.error.HTTPError as e:
            last = e
            if e.code != 429:
                break
            time.sleep(2 + retry * 3)
        except Exception as e:
            last = e
            break
    raise last or RuntimeError('không tải được ảnh')


TONE_MAX = 150        # trên mức này thì ảnh làm trôi hết chữ đè lên
TONE_TARGET = 128     # kéo về mức này
TONE_FLOOR = 0.50     # không bao giờ tối hơn một nửa


def tone_down(path):
    """Hạ sáng ảnh quá chói để chữ đè lên còn đọc được.

    Bố cục của phim là nền tối, chữ sáng. Ảnh nền trắng (biểu đồ, sơ đồ, quảng cáo cũ) làm
    nhãn chương, thanh thời gian và phụ đề biến mất. Đo thật trên bộ ảnh phim con chip:
    độ sáng trung bình chạy từ 18 tới 247, và khung hình có biểu đồ Zen 2/Zen 3 nền trắng
    đọc không nổi một chữ nào. Lớp phủ mờ sẵn có trong player không đủ cho những ảnh này.
    Trả về hệ số đã dùng (1.0 nghĩa là không đụng tới).
    """
    try:
        from PIL import Image, ImageEnhance, ImageStat
    except ImportError:
        return 1.0
    im = Image.open(path).convert('RGB')
    mean = ImageStat.Stat(im.convert('L')).mean[0]
    if mean <= TONE_MAX:
        return 1.0
    f = max(TONE_FLOOR, TONE_TARGET / mean)
    ImageEnhance.Brightness(im).enhance(f).save(path, quality=92)
    return f


def grab(key, terms, out, minw):
    """Thử lần lượt từng cách tìm cho tới khi được một ảnh dùng được. Trả về dict nguồn hoặc None."""
    for term in terms:
        titles = [term] if term.startswith('File:') else None
        if titles is None:
            try:
                titles = search(term)
            except Exception as e:
                print('  tìm lỗi (%s): %s' % (type(e).__name__, term))
                continue
        for t in titles:
            try:
                i = info(t)
            except Exception:
                continue
            if not i or not usable(i['lic']) or i['w'] < minw:
                continue
            try:
                url = i['url']
                if '/thumb/' not in url:       # ảnh gốc hẹp hơn 1920 -> API không dựng thumb
                    u2, w2 = real_thumb(t, i['w'], minw)
                    if u2:
                        url = u2
                path = os.path.join(out, key + '.jpg')
                n = download(url, path)
                f = tone_down(path)
            except Exception as e:
                print('  tải lỗi (%s): %s' % (type(e).__name__, t[:60]))
                continue
            print('  OK  %-18s gốc %5dx%-5d %-24s %6.0f KB%s  %s'
                  % (key, i['w'], i['h'], i['lic'][:24], n / 1024,
                     '' if f >= 1 else ' hạ sáng x%.2f' % f, i['title'][:50]))
            return i
        time.sleep(0.3)
    return None


def sheet(out, keys, path):
    """Ghép bảng ảnh có nhãn để xem lại bằng mắt — bước BẮT BUỘC trước khi dựng."""
    from PIL import Image, ImageDraw
    keys = [k for k in keys if os.path.exists(os.path.join(out, k + '.jpg'))]
    if not keys:
        print('không có ảnh nào để ghép bảng (phim toàn hình động?)')
        return
    cols, cw, chh = 5, 384, 240
    rows = (len(keys) + cols - 1) // cols
    sh = Image.new('RGB', (cols * cw, rows * (chh + 26)), (16, 16, 18))
    d = ImageDraw.Draw(sh)
    for n, k in enumerate(keys):
        im = Image.open(os.path.join(out, k + '.jpg')).convert('RGB')
        im.thumbnail((cw - 8, chh - 8))
        x, y = (n % cols) * cw, (n // cols) * (chh + 26)
        sh.paste(im, (x + 4, y + 4))
        d.text((x + 6, y + chh + 4), k, fill=(230, 220, 190))
    sh.save(path, quality=88)
    print('bảng ảnh:', path, '-', len(keys), 'ảnh. XEM LẠI BẰNG MẮT trước khi dựng.')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    # --search tra cứu thuần tuý, dùng được khi chủ đề chưa có script.py:
    #   python fetch_media.py --search "từ khóa"
    if sys.argv[1] == '--search':
        minw = int(sys.argv[3]) if len(sys.argv) > 3 else 900
        for t in search(sys.argv[2]):
            try:
                i = info(t)
            except Exception as e:
                print('-- %s | lỗi tra cứu: %s' % (t, type(e).__name__))
                continue
            ok = i and usable(i['lic']) and i['w'] >= minw
            print('%s %s | %s | gốc %dx%d' % ('OK ' if ok else '-- ', t,
                                              i['lic'] if i else '?',
                                              i['w'] if i else 0, i['h'] if i else 0))
        return

    topic = os.path.abspath(sys.argv[1])
    flags = sys.argv[2:]
    S, MEDIA, CONF = docfilm.load(topic)
    out = docfilm.assets_dir(topic)
    os.makedirs(out, exist_ok=True)

    if '--search' in flags:
        term = flags[flags.index('--search') + 1]
        for t in search(term):
            i = info(t)
            ok = i and usable(i['lic']) and i['w'] >= CONF['min_width']
            print('%s %s | %s | gốc %dx%d' % ('OK ' if ok else '-- ', t,
                                              i['lic'] if i else '?',
                                              i['w'] if i else 0, i['h'] if i else 0))
        return

    cf = os.path.join(out, 'credits.json')
    credits = json.load(open(cf, encoding='utf-8')) if os.path.exists(cf) else {}

    used = sorted({k for it in S for k in (it.get('media') or [])})
    missing_spec = [k for k in used if k not in MEDIA]
    if missing_spec:
        print('CẢNH BÁO: các khóa ảnh dùng trong kịch bản nhưng chưa khai trong media():',
              ', '.join(missing_spec))

    if '--sheet' in flags:
        sheet(out, used, os.path.join(out, '_sheet.jpg'))
        return

    redo = []
    if '--redo' in flags:
        redo = [x.strip() for x in flags[flags.index('--redo') + 1].split(',') if x.strip()]

    todo = [k for k in used if k in MEDIA and
            (k in redo or k not in credits or not os.path.exists(os.path.join(out, k + '.jpg')))]
    print('cần tải %d / %d ảnh' % (len(todo), len(used)))
    for k in todo:
        i = grab(k, MEDIA[k], out, CONF['min_width'])
        if i:
            credits[k] = i
            json.dump(credits, open(cf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        else:
            print('  THIẾU %s — thử đổi từ khóa trong media() của script.py' % k)

    have = [k for k in used if k in credits and os.path.exists(os.path.join(out, k + '.jpg'))]
    print('\ncó %d / %d ảnh' % (len(have), len(used)))
    miss = [k for k in used if k not in have]
    if miss:
        print('còn thiếu:', ', '.join(miss))
    else:
        sheet(out, used, os.path.join(out, '_sheet.jpg'))


if __name__ == '__main__':
    main()

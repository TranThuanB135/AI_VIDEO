# -*- coding: utf-8 -*-
"""Chuẩn bị mọi hình của một reel TỰ ĐỘNG, không cần người quay: đọc <chu-de>/tai-nguyen.json.

  python tai_nguyen.py <chu-de>                # xem mục nào đã có, mục nào thiếu
  python tai_nguyen.py <chu-de> --lam          # tự dựng các cảnh "mockup" (giao diện vẽ lại, sơ đồ động)
  python tai_nguyen.py <chu-de> --tai          # tự tải clip/ảnh miễn phí còn thiếu (Pexels, Pixabay, Commons)
  python tai_nguyen.py <chu-de> --doi <khoa>   # bỏ clip/ảnh vừa tải của <khoa>, lấy ứng viên kế tiếp
  python tai_nguyen.py <chu-de> --bang         # ghép assets/_sheet.jpg: một khung mỗi hình, để XEM BẰNG MẮT
  python tai_nguyen.py <chu-de> --tat-ca       # --lam + --tai + --bang (run.py và preview.py tự gọi --lam --tai)

Mỗi mục trong tai-nguyen.json:
  key      khóa dùng trong script.py (clip='key' hoặc img='key')
  loai     "clip" -> assets/clips/<key>.mp4  |  "anh" -> assets/<key>.jpg
  nguon    "mockup" (kèm "canh": tên cảnh trong mockup.py, "giay")
           hoặc danh sách nguồn tải theo thứ tự thử: ["pexels", "pixabay", "commons"]
  tim      các cụm tìm kiếm tiếng Anh, thử lần lượt
  giay_toi_thieu  clip phải dài ít nhất chừng này (mặc định 3)
  can      hình phải cho thấy gì (để người/AI xem bảng ảnh mà duyệt)
  tranh    điều phải tránh (logo lạ, chữ nước ngoài to, mặt người quá rõ...)

Khóa API (miễn phí, đăng ký một lần, KHÔNG đưa vào git):
  Keys/pexels.txt   khóa Pexels  (https://www.pexels.com/api/)
  Keys/pixabay.txt  khóa Pixabay (https://pixabay.com/api/docs/)
Thiếu khóa thì bỏ qua nguồn đó; Wikimedia Commons không cần khóa.
Nguồn + giấy phép từng hình ghi vào assets/credits.json; danh sách ứng viên ở assets/_ung_vien.json.
Giấy phép không cho dùng thương mại (NC) hoặc cấm sửa (ND) bị loại ngay khi tìm.
"""
import glob
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = os.path.join(HERE, '..', 'Keys')
UA = 'AiVideoAssets/1.0 (short educational videos)'
BAD_LIC = ('non-commercial', 'noncommercial', 'nc-', '-nc', 'nd-', '-nd', 'fair use', 'non-free')
LIC_INFO = {
    'pexels': ('Pexels', 'Pexels License', 'https://www.pexels.com/license/'),
    'pixabay': ('Pixabay', 'Pixabay Content License', 'https://pixabay.com/service/license-summary/'),
}


def load(topic):
    p = os.path.join(topic, 'tai-nguyen.json')
    if not os.path.exists(p):
        return []
    return json.load(open(p, encoding='utf-8'))['muc']


def path_of(topic, m):
    if m['loai'] == 'clip':
        import clips
        return clips.find_clip(topic, m['key']) or os.path.join(topic, 'assets', 'clips', m['key'] + '.mp4')
    return os.path.join(topic, 'assets', m['key'] + '.jpg')


def _json(path):
    return json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}


def _save(path, data):
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def _key(name):
    p = os.path.join(KEYS, name + '.txt')
    if not os.path.exists(p):
        return ''
    txt = open(p, encoding='utf-8-sig').read().strip()
    return txt.split(':', 1)[1].strip() if txt.lower().startswith('key:') else txt


def _get(url, headers=None, raw=False, timeout=60):
    req = urllib.request.Request(url, headers=dict({'User-Agent': UA}, **(headers or {})))
    data = urllib.request.urlopen(req, timeout=timeout).read()
    return data if raw else json.loads(data.decode('utf-8'))


# ── tìm ứng viên ở từng nguồn. Mỗi ứng viên: url, w, h, dur, src, lic, licurl, artist, page, title ──

def find_pexels(q, clip, need):
    k = _key('pexels')
    if not k:
        return []
    out = []
    for orient in ('portrait', ''):
        base = 'https://api.pexels.com/videos/search?' if clip else 'https://api.pexels.com/v1/search?'
        qs = dict(query=q, per_page=15, **({'orientation': orient} if orient else {}))
        data = _get(base + urllib.parse.urlencode(qs), {'Authorization': k})
        for v in data.get('videos' if clip else 'photos', []):
            if clip:
                if v.get('duration', 0) < need:
                    continue
                files = [f for f in v.get('video_files', []) if f.get('file_type') == 'video/mp4'
                         and min(f.get('width') or 0, f.get('height') or 0) >= 720]
                if not files:
                    continue
                f = min(files, key=lambda f: abs(max(f['width'], f['height']) - 1920))
                out.append(dict(url=f['link'], w=f['width'], h=f['height'], dur=v['duration'],
                                artist=v.get('user', {}).get('name', ''), page=v.get('url', ''),
                                title='Pexels video %s' % v.get('id')))
            else:
                out.append(dict(url=v['src'].get('large2x') or v['src']['original'], w=v.get('width'),
                                h=v.get('height'), dur=0, artist=v.get('photographer', ''),
                                page=v.get('url', ''), title=v.get('alt') or 'Pexels photo %s' % v.get('id')))
        if out:
            break
    src, lic, licurl = LIC_INFO['pexels']
    return [dict(c, src=src, lic=lic, licurl=licurl) for c in out]


def find_pixabay(q, clip, need):
    k = _key('pixabay')
    if not k:
        return []
    out = []
    if clip:
        url = 'https://pixabay.com/api/videos/?' + urllib.parse.urlencode(
            dict(key=k, q=q, per_page=20, safesearch='true'))
        for v in _get(url).get('hits', []):
            if v.get('duration', 0) < need:
                continue
            f = v['videos'].get('large') or {}
            if not f.get('url'):
                f = v['videos'].get('medium') or {}
            if not f.get('url') or min(f.get('width') or 0, f.get('height') or 0) < 720:
                continue
            out.append(dict(url=f['url'], w=f['width'], h=f['height'], dur=v['duration'],
                            artist=v.get('user', ''), page=v.get('pageURL', ''), title=v.get('tags', '')))
    else:
        url = 'https://pixabay.com/api/?' + urllib.parse.urlencode(
            dict(key=k, q=q, per_page=20, image_type='photo', orientation='vertical', safesearch='true'))
        for v in _get(url).get('hits', []):
            out.append(dict(url=v['largeImageURL'], w=v.get('imageWidth'), h=v.get('imageHeight'), dur=0,
                            artist=v.get('user', ''), page=v.get('pageURL', ''), title=v.get('tags', '')))
    src, lic, licurl = LIC_INFO['pixabay']
    return [dict(c, src=src, lic=lic, licurl=licurl) for c in out]


def find_commons(q, clip, need):
    qs = dict(action='query', format='json', generator='search', gsrnamespace=6, gsrlimit=20,
              gsrsearch=q + (' filetype:video' if clip else ' filetype:bitmap'),
              prop='imageinfo', iiprop='url|size|mime|extmetadata', iiurlwidth=1920)
    data = _get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(qs))
    out = []
    pages = sorted((data.get('query') or {}).get('pages', {}).values(), key=lambda p: p.get('index', 0))
    for p in pages:
        ii = (p.get('imageinfo') or [{}])[0]
        meta = ii.get('extmetadata') or {}
        val = lambda k: re.sub(r'<[^>]+>', '', html.unescape((meta.get(k) or {}).get('value', ''))).strip()
        if clip and float(ii.get('duration') or 0) and float(ii['duration']) < need:
            continue
        if min(ii.get('width') or 0, ii.get('height') or 0) < 720:
            continue
        out.append(dict(url=ii['url'] if clip else ii.get('thumburl') or ii['url'], w=ii.get('width'),
                        h=ii.get('height'), dur=float(ii.get('duration') or 0), src='Wikimedia Commons',
                        lic=val('LicenseShortName'), licurl=val('LicenseUrl'), artist=val('Artist')[:120],
                        page=ii.get('descriptionurl', ''), title=p.get('title', '')))
    return out


FINDERS = dict(pexels=find_pexels, pixabay=find_pixabay, commons=find_commons)


def candidates(m):
    clip = m['loai'] == 'clip'
    need = float(m.get('giay_toi_thieu') or (3 if clip else 0))
    seen, out = set(), []
    for src in m['nguon']:
        for q in m.get('tim') or []:
            try:
                found = FINDERS[src](q, clip, need)
            except Exception as e:                       # mạng lỗi, khóa sai: thử nguồn khác
                print('  %s "%s": %s' % (src, q, e))
                continue
            for c in found:
                if c['url'] in seen or any(b in (c.get('lic') or '').lower() for b in BAD_LIC):
                    continue
                seen.add(c['url'])
                out.append(dict(c, tim=q))
    return out


def download(topic, m, c):
    dst = path_of(topic, m)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    data = _get(c['url'], raw=True, timeout=180)
    if m['loai'] == 'clip':
        ext = os.path.splitext(urllib.parse.urlparse(c['url']).path)[1].lower() or '.mp4'
        import clips
        ext = ext if ext in clips.EXTS else '.mp4'
        for old in glob.glob(os.path.join(topic, 'assets', 'clips', m['key'] + '.*')):
            os.remove(old)
        dst = os.path.join(topic, 'assets', 'clips', m['key'] + ext)
        open(dst, 'wb').write(data)
    else:
        import io
        from PIL import Image
        im = Image.open(io.BytesIO(data)).convert('RGB')
        if max(im.size) > 2400:
            im.thumbnail((2400, 2400))
        im.save(dst, quality=90)
    return dst


def credit(topic, m, c):
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    creds[m['key']] = {k: c.get(k, '') for k in ('title', 'src', 'lic', 'licurl', 'artist', 'page', 'url')}
    creds[m['key']]['full'] = c.get('url', '')
    _save(cf, creds)


def fetch(topic, m, step=0):
    """Tải ứng viên số `chon` (+step) của mục m. Trả về đường dẫn hoặc '' nếu hết ứng viên."""
    uf = os.path.join(topic, 'assets', '_ung_vien.json')
    uv = _json(uf)
    ent = uv.get(m['key'])
    if not ent or ent.get('tim') != m.get('tim') or ent.get('nguon') != m['nguon']:
        ent = dict(tim=m.get('tim'), nguon=m['nguon'], chon=-1, ds=candidates(m))
    idx = ent['chon'] + 1 if (step or ent['chon'] < 0) else ent['chon']
    while idx < len(ent['ds']):
        c = ent['ds'][idx]
        try:
            dst = download(topic, m, c)
        except Exception as e:
            print('  %s: tải hỏng (%s), thử ứng viên kế' % (m['key'], e))
            idx += 1
            continue
        ent['chon'] = idx
        uv[m['key']] = ent
        _save(uf, uv)
        credit(topic, m, c)
        print('  tải     : %-16s <- %s · %s · %s' % (m['key'], c['src'], c.get('artist', '')[:30], c['tim']))
        return dst
    ent['chon'] = idx
    uv[m['key']] = ent
    _save(uf, uv)
    return ''


def make(topic, m, again=False):
    import mockup
    dst = os.path.join(topic, 'assets', 'clips', m['key'] + '.mp4')
    if os.path.exists(dst) and not again:
        return dst
    mockup.render(m['canh'], dst, m.get('giay'))
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    creds[m['key']] = dict(title='mockup.py: ' + m['canh'], src='tự làm', lic='Tự làm (giao diện vẽ lại)',
                           artist='', page='', url='')
    _save(cf, creds)
    print('  dựng    : %-16s <- mockup %s' % (m['key'], m['canh']))
    return dst


def sheet(topic, items):
    """Một khung mỗi hình (khung ở 40% thời lượng clip), có ghi khóa, để duyệt bằng mắt."""
    from PIL import Image, ImageDraw, ImageFont
    from render import ff
    tw, th, cols = 270, 480, 6
    tiles = []
    for m in items:
        p = path_of(topic, m)
        if not os.path.exists(p):
            continue
        if m['loai'] == 'clip':
            tmp = os.path.join(topic, 'build', '_khung_%s.jpg' % m['key'])
            os.makedirs(os.path.dirname(tmp), exist_ok=True)
            subprocess.call([ff('ffmpeg'), '-v', 'error', '-y', '-ss', str(float(m.get('ss') or 0) + 1.0),
                             '-i', p, '-frames:v', '1', tmp])
            if not os.path.exists(tmp):
                continue
            im = Image.open(tmp).convert('RGB')
        else:
            im = Image.open(p).convert('RGB')
        s = max(tw / im.width, th / im.height)
        im = im.resize((max(tw, int(im.width * s)), max(th, int(im.height * s))))
        im = im.crop(((im.width - tw) // 2, (im.height - th) // 2, (im.width - tw) // 2 + tw,
                      (im.height - th) // 2 + th))
        d = ImageDraw.Draw(im)
        f = ImageFont.truetype(os.path.join(HERE, '..', 'fonts', 'Inter-SemiBold.ttf'), 20)
        d.rectangle((0, th - 34, tw, th), fill=(0, 0, 0))
        d.text((8, th - 30), m['key'], font=f, fill=(255, 255, 255))
        tiles.append(im)
    if not tiles:
        return ''
    rows = (len(tiles) + cols - 1) // cols
    out = Image.new('RGB', (cols * tw, rows * th), (255, 255, 255))
    for i, t in enumerate(tiles):
        out.paste(t, ((i % cols) * tw, (i // cols) * th))
    path = os.path.join(topic, 'assets', '_sheet.jpg')
    out.save(path, quality=85)
    return path


def status(topic, items):
    miss = []
    for m in items:
        p = path_of(topic, m)
        ok = os.path.exists(p)
        how = 'mockup ' + m['canh'] if m['nguon'] == 'mockup' else '/'.join(m['nguon'])
        print('  %s %-16s %-5s %-22s %s' % ('có  ' if ok else 'THIẾU', m['key'], m['loai'], how[:22],
                                            m.get('can', '')[:60]))
        if not ok:
            miss.append(m)
    return miss


def ensure(topic, verbose=True):
    """run.py và preview.py gọi trước khi dựng: tự làm mockup, tự tải phần còn thiếu.
    Trả về danh sách khóa vẫn thiếu."""
    items = load(topic)
    left = []
    for m in items:
        if os.path.exists(path_of(topic, m)):
            continue
        if m['nguon'] == 'mockup':
            make(topic, m)
        elif not fetch(topic, m):
            left.append(m['key'])
    if left and verbose:
        print('chưa có hình cho: %s\n  (thiếu khóa Keys/pexels.txt, Keys/pixabay.txt, hoặc tìm không ra: '
              'sửa "tim" trong tai-nguyen.json rồi chạy lại)' % ', '.join(left))
    return left


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.path.insert(0, HERE)
    if len(sys.argv) < 2:
        print(__doc__)
        return
    topic = os.path.abspath(sys.argv[1].rstrip('\\/'))
    flags = sys.argv[2:]
    items = load(topic)
    if not items:
        raise SystemExit('không thấy %s' % os.path.join(topic, 'tai-nguyen.json'))
    if '--doi' in flags:
        key = flags[flags.index('--doi') + 1]
        m = next((m for m in items if m['key'] == key), None)
        if not m or m['nguon'] == 'mockup':
            raise SystemExit('%s không phải mục tải về' % key)
        print(fetch(topic, m, step=1) or 'hết ứng viên cho %s: đổi "tim" trong tai-nguyen.json' % key)
        return
    allf = '--tat-ca' in flags
    if '--lam' in flags or allf:
        for m in items:
            if m['nguon'] == 'mockup':
                make(topic, m, again='--lam' in flags)
    if '--tai' in flags or allf:
        for m in items:
            if m['nguon'] != 'mockup' and not os.path.exists(path_of(topic, m)):
                fetch(topic, m) or print('  KHÔNG TÌM RA: %s' % m['key'])
    if '--bang' in flags or allf:
        print('bảng ảnh:', sheet(topic, items) or '(chưa có hình nào)')
    print('\n== TÀI NGUYÊN %s ==' % os.path.basename(topic))
    miss = status(topic, items)
    print('\n%d / %d mục đã có' % (len(items) - len(miss), len(items)))


if __name__ == '__main__':
    main()

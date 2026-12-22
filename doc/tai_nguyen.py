# -*- coding: utf-8 -*-
"""Chuẩn bị mọi hình của một reel TỰ ĐỘNG, không cần người quay: đọc <chu-de>/tai-nguyen.json.

Từ 17/12/2026 chỉ còn MỘT hướng: chọn đề tài theo hình (xem nguon_hinh.py và SKILL.md video-ngan).
Lập "cau" (kế hoạch hình từng câu) và "muc" TRƯỚC khi viết lời, rồi:

  python tai_nguyen.py <chu-de> --du-hinh      # ĐỦ HÌNH thì viết lời; THIẾU thì đổi đề tài
  python tai_nguyen.py <chu-de> --gemini       # danh sách ảnh cần tạo bằng app Gemini (Claude Code tự làm qua Claude in Chrome, câu lệnh + tên tệp)

Ba nguồn hình chính, đều miễn phí:
  "nguon": "commons", "file": "File:Tên tệp.jpg"   ảnh/clip thật, tải đúng tệp đó; giấy phép CC0/phạm vi công cộng
  "nguon": "code", "canh": ..., "ve": ...            hình vẽ bằng code (doc/canh/*.py), "tham_so" cho cảnh dùng chung
  "nguon": "gemini", "prompt": ..., "minh_hoa": ...  ảnh Gemini app miễn phí (Claude Code tạo qua Chrome), đặt ở
                                                     assets/gemini/<khóa>.png (hoặc .jpg, .webp); chỉ minh họa
Clip kho ["pixabay"] / ["pexels"] chỉ là phần PHỤ, phải ghi "can".

  python tai_nguyen.py <chu-de>                # xem mục nào đã có, mục nào thiếu
  python tai_nguyen.py <chu-de> --lam          # dựng lại các hình vẽ bằng code ("code", tên cũ "mockup")
  python tai_nguyen.py <chu-de> --tai          # tự tải clip/ảnh miễn phí còn thiếu (Pexels, Pixabay, Commons)
  python tai_nguyen.py <chu-de> --doi <khoa>   # bỏ clip/ảnh vừa tải của <khoa>, lấy ứng viên kế tiếp
  python tai_nguyen.py <chu-de> --xem <khoa>   # ghép ảnh thu nhỏ các ứng viên để CHỌN, chưa tải clip nào
  python tai_nguyen.py <chu-de> --chon <khoa> <so>   # tải đúng ứng viên số <so> trong bảng đó
  python tai_nguyen.py <chu-de> --bang         # ghép assets/_sheet.jpg: một khung mỗi hình, để XEM BẰNG MẮT
  python tai_nguyen.py <chu-de> --tat-ca       # --lam + --tai + --bang (run.py và preview.py tự gọi --lam --tai)

Mỗi mục trong tai-nguyen.json ("muc"):
  key      khóa dùng trong script.py (clip='key' hoặc img='key')
  loai     "clip" -> assets/clips/<key>.mp4  |  "anh" -> assets/<key>.jpg
  nguon    "commons" + "file" | "code" + "canh", "ve", "giay", "tham_so" | "gemini" + "prompt", "minh_hoa"
           hoặc clip kho (phụ): danh sách nguồn tải theo thứ tự thử ["pixabay", "pexels"] + "tim"
  tim      các cụm tìm kiếm tiếng Anh, thử lần lượt
  giay_toi_thieu  clip phải dài ít nhất chừng này (mặc định 3)
  can      hình phải cho thấy gì (để người/AI xem bảng ảnh mà duyệt)
  tranh    điều phải tránh (logo lạ, chữ nước ngoài to, mặt người quá rõ...)

Khóa API (miễn phí, đăng ký một lần, KHÔNG đưa vào git):
  Keys/pexels.txt   khóa Pexels  (https://www.pexels.com/api/)
  Keys/pixabay.txt  khóa Pixabay (https://pixabay.com/api/docs/)
Thiếu khóa thì bỏ qua nguồn đó; Wikimedia Commons không cần khóa.
Giữ giới hạn của nguồn (Pixabay: 100 lượt / 60 giây, lưu kết quả 24 giờ, không tải hàng loạt):
mọi lượt gọi đi qua _cho() (cách nhau ≥ 2 giây, tối đa 40 lượt / 60 giây, tính chung mọi reel),
kết quả tìm lưu ở .cache/ 24 giờ, mỗi mục chỉ tải một clip về máy.
Nguồn + giấy phép từng hình ghi vào assets/credits.json; danh sách ứng viên ở assets/_ung_vien.json.
Giấy phép không cho dùng thương mại (NC) hoặc cấm sửa (ND) bị loại ngay khi tìm.
"""
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = os.path.join(HERE, '..', 'Keys')
UA = 'AiVideoAssets/1.0 (short educational videos)'
CACHE = os.path.join(HERE, '..', '.cache', 'tai-nguyen')   # không đưa vào git
TTL = 24 * 3600            # Pixabay yêu cầu lưu kết quả tìm 24 giờ
GIAN = 2.0                 # giây tối thiểu giữa hai lượt gọi
TOI_DA_PHUT = 40           # lượt trong 60 giây (Pixabay cho 100)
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


def _sach(s):
    """Xóa khóa API khỏi mọi chuỗi trước khi in."""
    s = str(s)
    for name in ('pixabay', 'pexels'):
        k = _key(name)
        if k:
            s = s.replace(k, '***')
    return s


def _cho():
    """Chờ tới khi được gọi tiếp. Mốc các lượt gọi ghi ra file nên tính chung cả các lần chạy."""
    os.makedirs(CACHE, exist_ok=True)
    log = os.path.join(CACHE, '_luot_goi.json')
    try:
        moc = [t for t in json.load(open(log)) if time.time() - t < 60]
    except Exception:
        moc = []
    wait = 0.0
    if moc:
        wait = moc[-1] + GIAN - time.time()
    if len(moc) >= TOI_DA_PHUT:
        wait = max(wait, moc[-TOI_DA_PHUT] + 60 - time.time())
    if wait > 0:
        time.sleep(wait)
    json.dump(moc + [time.time()], open(log, 'w'))


def _get(url, headers=None, raw=False, timeout=60):
    """Mọi lượt ra mạng đi qua đây. JSON tìm kiếm được lưu 24 giờ."""
    bo_khoa = re.sub(r'([?&])key=[^&]*', r'\1key=', url)
    cf = os.path.join(CACHE, hashlib.sha1(bo_khoa.encode()).hexdigest() + '.json')
    if not raw and os.path.exists(cf) and time.time() - os.path.getmtime(cf) < TTL:
        return json.load(open(cf, encoding='utf-8'))
    req = urllib.request.Request(url, headers=dict({'User-Agent': UA}, **(headers or {})))
    for lan in (1, 2):
        _cho()
        try:
            data = urllib.request.urlopen(req, timeout=timeout).read()
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or lan == 2:
                raise
            h = e.headers or {}
            doi = h.get('X-RateLimit-Reset') or h.get('Retry-After') or '60'
            time.sleep(min(120, int(float(doi)) if doi.replace('.', '').isdigit() else 60) + 1)
    if raw:
        return data
    out = json.loads(data.decode('utf-8'))
    json.dump(out, open(cf, 'w', encoding='utf-8'), ensure_ascii=False)
    return out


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


# clip vẽ, phông xanh, ảnh AI: không phải cảnh người/vật thật
KHONG_THAT = re.compile(r'\b(3d|cartoon|animation|animated|illustration|green ?screen|chroma|render|ai[ -]?generated|subscribe)\b', re.I)


def _hop(q, c):
    """Số tiếng của câu tìm có trong nhãn của clip (so 4 chữ đầu để 'hands' khớp 'hand')."""
    tags = (c.get('title') or '').lower()
    return sum(1 for w in q.lower().split() if len(w) > 2 and w[:4] in tags)


def find_pixabay(q, clip, need):
    k = _key('pixabay')
    if not k:
        return []
    out = []
    if clip:
        url = 'https://pixabay.com/api/videos/?' + urllib.parse.urlencode(
            dict(key=k, q=q, per_page=20, safesearch='true', video_type='film'))   # 'film': bỏ clip hoạt hình
        for v in _get(url).get('hits', []):
            if v.get('isAiGenerated') or KHONG_THAT.search(v.get('tags', '')):
                continue
            if v.get('duration', 0) < need:
                continue
            f = v['videos'].get('large') or {}
            if not f.get('url'):
                f = v['videos'].get('medium') or {}
            if not f.get('url') or min(f.get('width') or 0, f.get('height') or 0) < 720:
                continue
            thumb = f.get('thumbnail') or (v['videos'].get('tiny') or {}).get('thumbnail', '')
            out.append(dict(url=f['url'], w=f['width'], h=f['height'], dur=v['duration'], thumb=thumb,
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
CAN_TEN = re.compile(r'(?<![a-z])cc(?![a-z0-9])[^a-z]*by(?![a-z])')     # CC BY, CC BY-SA: bắt buộc ghi tên


def lic_ok(lic, hien=False):
    """Giấy phép dùng được cho reel: không NC/ND/fair use, và không bắt ghi tên. Ngoại lệ (chủ cho phép 18/12/2026):
    CC BY (không SA) khi mục khai "hien" = dòng tên tác giả sẽ hiện trên hình lúc ảnh đó lên màn hình."""
    lo = (lic or '').lower()
    if not lo or any(b in lo for b in BAD_LIC):
        return False
    if CAN_TEN.search(lo):
        return bool(hien) and not re.search(r'sa\b|share', lo)
    return True


def find_commons_file(title):
    """Đúng một tệp Commons theo tên ("File:..."): [ứng viên] hoặc []."""
    qs = dict(action='query', format='json', titles=title, prop='imageinfo',
              iiprop='url|size|mime|extmetadata', iiurlwidth=1920)
    data = _get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(qs))
    out = []
    for p in (data.get('query') or {}).get('pages', {}).values():
        ii = (p.get('imageinfo') or [{}])[0]
        if not ii.get('url'):
            continue
        meta = ii.get('extmetadata') or {}
        val = lambda k: re.sub(r'<[^>]+>', '', html.unescape((meta.get(k) or {}).get('value', ''))).strip()
        video = (ii.get('mime') or '').startswith('video/')
        out.append(dict(url=ii['url'] if video else ii.get('thumburl') or ii['url'], w=ii.get('width'),
                        h=ii.get('height'), dur=float(ii.get('duration') or 0), src='Wikimedia Commons',
                        lic=val('LicenseShortName'), licurl=val('LicenseUrl'), artist=val('Artist')[:120],
                        page=ii.get('descriptionurl', ''), title=p.get('title', ''), tim=title,
                        thumb=ii.get('thumburl', '')))
    return out


def candidates(m, loi=None):
    clip = m['loai'] == 'clip'
    if m.get('file'):                              # Commons đúng tệp đã chọn (hướng 17/12/2026)
        try:
            return [dict(c, tim=m['file']) for c in find_commons_file(m['file']) if lic_ok(c.get('lic'), m.get('hien'))]
        except Exception as e:
            print('  commons "%s": %s' % (m['file'], _sach(e)))
            if loi is not None:
                loi.append('commons')
            return []
    need = float(m.get('giay_toi_thieu') or (3 if clip else 0))
    seen, out = set(), []
    for src in m['nguon']:
        for q in m.get('tim') or []:
            try:
                found = FINDERS[src](q, clip, need)
            except Exception as e:                       # mạng lỗi, khóa sai: thử nguồn khác
                print('  %s "%s": %s' % (src, q, _sach(e)))
                if loi is not None:
                    loi.append(src)
                continue
            # đúng đề tài trước; cùng mức đúng thì clip quay dọc lên trước (clip ngang bị cắt còn 1/3 bề rộng).
            # Xếp dọc trước vô điều kiện từng đưa thánh giá, phông xanh lên đầu (13/12/2026).
            found = sorted(found, key=lambda c: (-_hop(q, c), (c.get('w') or 0) >= (c.get('h') or 0)))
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
    if m.get('hien'):        # dòng tên tác giả hiện trên hình khi ảnh này lên màn hình (CC BY, chủ cho phép 18/12/2026)
        creds[m['key']]['hien'] = m['hien']
    _save(cf, creds)


def _ung_vien(topic, m):
    """(đường dẫn _ung_vien.json, nội dung, mục của m). Tìm lại nếu từ khóa/nguồn đổi hoặc lần trước rỗng."""
    uf = os.path.join(topic, 'assets', '_ung_vien.json')
    os.makedirs(os.path.dirname(uf), exist_ok=True)
    uv = _json(uf)
    ent = uv.get(m['key'])
    if not ent or not ent.get('ds') or ent.get('tim') != m.get('tim') or ent.get('nguon') != m['nguon']:
        loi = []
        ent = dict(tim=m.get('tim'), nguon=m['nguon'], chon=-1, ds=candidates(m, loi))
        if ent['ds'] or not loi:                     # lỗi mạng/429 thì không ghi nhớ kết quả rỗng
            uv[m['key']] = ent
            _save(uf, uv)
    return uf, uv, ent


def xem(topic, m, toi_da=12):
    """Bảng ảnh thu nhỏ của các ứng viên đầu, có đánh số, để chọn trước khi tải clip."""
    import io
    from PIL import Image, ImageDraw, ImageFont
    _, _, ent = _ung_vien(topic, m)
    f = ImageFont.truetype(os.path.join(HERE, '..', 'fonts', 'Inter-SemiBold.ttf'), 18)
    tiles = []
    for n, c in enumerate(ent['ds'][:toi_da]):
        url = c.get('thumb')
        if not url:
            continue
        try:
            im = Image.open(io.BytesIO(_get(url, raw=True))).convert('RGB')
        except Exception as e:
            print('  ảnh thu nhỏ %d hỏng: %s' % (n, _sach(e)))
            continue
        im.thumbnail((480, 480))
        t = Image.new('RGB', (480, 310), (0, 0, 0))
        im.thumbnail((480, 280))
        x0 = (480 - im.width) // 2
        t.paste(im, (x0, 0))
        cw = im.height * 9 / 16
        if ent['ds'][n]['dur'] and cw < im.width - 4:     # clip ngang: khung dọc giữa là phần còn lại khi dựng
            a = x0 + (im.width - cw) / 2
            ImageDraw.Draw(t).rectangle((a, 0, a + cw, im.height - 1), outline=(255, 255, 0), width=3)
        ImageDraw.Draw(t).text((8, 284), '%d  %sx%s  %.0fs  %s' % (n, c['w'], c['h'], c['dur'],
                                                                  c.get('title', '')[:28]), font=f,
                               fill=(255, 255, 255))
        tiles.append(t)
    if not tiles:
        print('  không có ứng viên nào cho %s' % m['key'])
        return ''
    out = Image.new('RGB', (4 * 484, ((len(tiles) + 3) // 4) * 314), (255, 0, 255))
    for i, t in enumerate(tiles):
        out.paste(t, ((i % 4) * 484, (i // 4) * 314))
    path = os.path.join(topic, 'build', '_xem_%s.jpg' % m['key'])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    out.save(path, quality=85)
    return path


def fetch(topic, m, step=0, chon=None):
    """Tải ứng viên số `chon` (mặc định: cái đang chọn, +step) của mục m. '' nếu hết ứng viên."""
    uf, uv, ent = _ung_vien(topic, m)
    if chon is not None:
        idx = chon
    else:
        idx = ent['chon'] + 1 if (step or ent['chon'] < 0) else ent['chon']
    while idx < len(ent['ds']):
        c = ent['ds'][idx]
        try:
            dst = download(topic, m, c)
        except Exception as e:
            print('  %s: tải hỏng (%s), thử ứng viên kế' % (m['key'], _sach(e)))
            idx += 1
            continue
        ent['chon'] = idx
        uv[m['key']] = ent
        _save(uf, uv)
        credit(topic, m, c)
        print('  tải     : %-16s <- %s · %s · %s' % (m['key'], c['src'], c.get('artist', '')[:30], c['tim']))
        return dst
    if ent['ds']:
        ent['chon'] = idx
        uv[m['key']] = ent
        _save(uf, uv)
    return ''


def make(topic, m, again=False):
    """Hình vẽ bằng code ("nguon": "code", tên cũ "mockup"): dựng cảnh trong doc/canh/*.py ra MP4."""
    import mockup
    dst = os.path.join(topic, 'assets', 'clips', m['key'] + '.mp4')
    if os.path.exists(dst) and not again:
        return dst
    mockup.render(m['canh'], dst, m.get('giay'), params=m.get('tham_so'))
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    creds[m['key']] = dict(title='mockup.py: ' + m['canh'], src='tự làm', lic='Tự làm (vẽ bằng code)',
                           ve=m.get('ve', ''), artist='', page='', url='')
    _save(cf, creds)
    print('  dựng    : %-16s <- code %s' % (m['key'], m['canh']))
    return dst


def chup_anh(topic, m):
    """Ảnh chụp trang công khai ("nguon": "chup", "url", "anh"): chụp ở khổ điện thoại (430 px, x2,5) nếu chưa có
    assets/chup/<anh>.png. Chụp lúc làm hình, không phải của chủ; chỉ trang công khai, không đăng nhập. Trả về đường dẫn."""
    dst = os.path.join(topic, 'assets', 'chup', m['anh'] + '.png')
    if os.path.exists(dst):
        return dst
    from render import CHROME
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path=CHROME, args=['--disable-gpu', '--hide-scrollbars'])
        pg = br.new_page(viewport={'width': 430, 'height': 932}, device_scale_factor=2.5, locale=m.get('ngon_ngu', 'en-US'))
        pg.goto(m['url'], timeout=60000, wait_until='networkidle')
        pg.wait_for_timeout(2500)
        pg.screenshot(path=dst, full_page=True)
        br.close()
    print('  chụp    : %-16s <- %s' % (m['key'], m['url']))
    return dst


def make_chup(topic, m, again=False):
    """Clip zoom/lia từ ảnh chụp trang: "khung": [x, y, rộng] lúc đầu, "khung_den": [x, y, rộng] lúc cuối (px của ảnh chụp,
    khung tự cao theo tỉ lệ 9:16), "giay". Ra assets/clips/<khóa>.mp4 1080x1920."""
    from PIL import Image
    from render import ff
    dst = os.path.join(topic, 'assets', 'clips', m['key'] + '.mp4')
    if os.path.exists(dst) and not again:
        return dst
    im = Image.open(chup_anh(topic, m)).convert('RGB')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    k0 = m.get('khung') or [0, 0, im.width]
    k1 = m.get('khung_den') or k0
    giay, fps = float(m.get('giay') or 2.5), 24
    n = max(2, int(round(giay * fps)))
    p = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                          '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
                          '-preset', 'veryfast', dst], stdin=subprocess.PIPE)
    for i in range(n):
        u = i / (n - 1)
        u = u * u * (3 - 2 * u)
        x, y, w = [a + (b - a) * u for a, b in zip(k0, k1)]
        w = min(w, im.width)
        h = w * 1920 / 1080
        if h > im.height:
            h, w = im.height, im.height * 1080 / 1920
        x = max(0, min(x, im.width - w))
        y = max(0, min(y, im.height - h))
        p.stdin.write(im.crop((int(x), int(y), int(x + w), int(y + h))).resize((1080, 1920), Image.LANCZOS).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('FFmpeg không ghi được %s' % dst)
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    creds[m['key']] = dict(title='Ảnh chụp trang công khai: ' + m['url'], src=m['url'],
                           lic='Ảnh chụp màn hình trang công khai chính thức, dùng làm bằng chứng sự kiện (không logo thêm vào)',
                           artist='', page=m['url'], url=m['url'])
    _save(cf, creds)
    print('  dựng    : %-16s <- chụp %s' % (m['key'], m['anh']))
    return dst


def make_ai_dong(topic, m, again=False):
    """Ảnh AI -> clip chuyển động thật (chủ chốt 18/12/2026, hướng 1): lấy ảnh assets/<khóa>.jpg do hinh_ai.py tạo, dựng clip 1080x1920
    có zoom/lia (có rung tay nhẹ) và, nếu khai, đốm sáng nhấp nháy phủ lên một điểm của ảnh (đầu remote, màn hình điện thoại).
    Mục tai-nguyen.json: "loai": "clip", "nguon": "cloudflare", "prompt", "minh_hoa", và
      "dong": {"khung": [x, y, rộng], "khung_den": [x, y, rộng], "giay": 3.0,
               "chop": {"x": .., "y": .., "r": bán kính, "mau": [r, g, b], "nhip": giây một nhịp}, "rung": px}
    (tọa độ theo ảnh nguồn; khung tự cao theo tỉ lệ 9:16). Vẫn là hình AI: credits.json giữ ai=true, phải bật nhãn AI khi đăng."""
    import numpy as np
    from PIL import Image
    from render import ff
    import math
    dst = os.path.join(topic, 'assets', 'clips', m['key'] + '.mp4')
    if os.path.exists(dst) and not again:
        return dst
    src = os.path.join(topic, 'assets', m['key'] + '.jpg')
    if not os.path.exists(src) or os.path.getsize(src) < 1000:
        print('  CHỜ ẢNH AI: %s (chạy hinh_ai.py trước)' % m['key'])
        return ''
    d = m.get('dong') or {}
    im = Image.open(src).convert('RGB')
    k0 = d.get('khung') or [0, 0, min(im.size) * 9 / 16]
    k1 = d.get('khung_den') or k0
    giay, fps = float(d.get('giay') or 3.0), 24
    n = max(2, int(round(giay * fps)))
    rung = float(d.get('rung', 2.0))
    chop = d.get('chop')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    p = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                          '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
                          '-preset', 'veryfast', dst], stdin=subprocess.PIPE)
    if chop:
        yy, xx = np.mgrid[0:1920, 0:1080].astype('float32')
    for i in range(n):
        t = i / fps
        u = i / (n - 1)
        u = u * u * (3 - 2 * u)
        x, y, w = [a + (b - a) * u for a, b in zip(k0, k1)]
        x += rung * math.sin(t * 5.3) + 0.6 * rung * math.sin(t * 11.7)
        y += rung * math.cos(t * 4.1) + 0.6 * rung * math.sin(t * 9.1)
        w = min(w, im.width, im.height * 9 / 16)
        h = w * 1920 / 1080
        x = max(0, min(x, im.width - w))
        y = max(0, min(y, im.height - h))
        fr = im.crop((int(x), int(y), int(x + w), int(y + h))).resize((1080, 1920), Image.LANCZOS)
        if chop:
            nhip = float(chop.get('nhip', 0.3))
            on = 1.0 if int(t / (nhip / 2)) % 2 == 0 else 0.0
            if on:
                s = 1080 / w
                gx, gy = (chop['x'] - x) * s, (chop['y'] - y) * s
                r = chop.get('r', 30) * s
                dd = np.sqrt((xx - gx) ** 2 + (yy - gy) ** 2)
                halo = np.exp(-(dd / r) ** 2)[..., None]
                core = np.exp(-(dd / (r * 0.25)) ** 2)[..., None]
                col = np.array(chop.get('mau', [190, 120, 255]), dtype='float32')
                arr = np.asarray(fr).astype('float32') + halo * col * 0.9 + core * 255 * 0.8
                fr = Image.fromarray(np.clip(arr, 0, 255).astype('uint8'))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('FFmpeg không ghi được %s' % dst)
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    c = creds.get(m['key']) or dict(title='AI: ' + m.get('minh_hoa', ''), src='AI', lic='Ảnh AI tự tạo', ai=True, trong_nhu_that=True)
    c['dong'] = True
    creds[m['key']] = c
    _save(cf, creds)
    print('  dựng    : %-16s <- ảnh AI chuyển động%s' % (m['key'], ' + đốm sáng nháy' if chop else ''))
    return dst


def ai_co_san(topic, m):
    """Ảnh AI đã có sẵn ở assets/<khóa>.jpg do hinh_ai.py (Cloudflare) tạo, credits.json ghi ai=true: dùng luôn.
    Trả về đường dẫn hoặc ''."""
    dst = path_of(topic, m)
    if os.path.exists(dst) and _json(os.path.join(topic, 'assets', 'credits.json')).get(m['key'], {}).get('ai'):
        return dst
    return ''


# Gemini gắn logo ngôi sao 4 cánh ở góc dưới bên phải mỗi hình. Luật chủ 18/12/2026: bỏ logo CHỈ bằng cách cắt khung, không tô đè,
# không dùng AI xóa. Giữ x 0,07 đến 0,93 và y 0 đến 0,86 (đúng 9:16 với ảnh dọc 9:16), rồi phóng lại về cỡ gốc.
GEMINI_CAT = (0.07, 0.0, 0.93, 0.86)


def cat_logo_gemini(im):
    """Cắt khung bỏ logo Gemini rồi phóng lại cỡ cũ (LANCZOS). Chỉ dùng cho ảnh dọc 9:16 của Gemini."""
    from PIL import Image
    w, h = im.size
    x0, y0, x1, y1 = GEMINI_CAT
    return im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h))).resize((w, h), Image.LANCZOS)


def gemini(topic, m):
    """Ảnh Gemini app: assets/gemini/<khóa>.png|jpg|webp -> assets/<khóa>.jpg, ghi là ảnh AI.
    TỰ CẮT KHUNG BỎ LOGO GEMINI (GEMINI_CAT) rồi phóng lại cỡ gốc, ghi cat_logo=True vào credits.json (check.py chặn nếu thiếu).
    '' nếu chưa có ảnh trong assets/gemini/. PHẢI MỞ XEM từng ảnh đã cắt (assets/<khóa>.jpg) trước khi dựng: chân người, mép vật có bị cụt không."""
    import nguon_hinh
    src = nguon_hinh.gemini_goc(topic, m['key'])
    if not src:
        return ai_co_san(topic, m)
    from PIL import Image
    dst = path_of(topic, m)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = cat_logo_gemini(Image.open(src).convert('RGB'))
        if max(im.size) > 2400:
            im.thumbnail((2400, 2400))
        im.save(dst, quality=92)
        print('  ảnh AI  : %-16s <- %s (đã cắt bỏ logo Gemini)' % (m['key'], os.path.relpath(src, topic)))
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    creds[m['key']] = dict(title='Gemini: ' + m.get('minh_hoa', ''), src='Gemini app',
                           lic='Ảnh AI tự tạo', ai=True, cat_logo=True, prompt=m.get('prompt', ''), artist='', page='', url='')
    _save(cf, creds)
    return dst


def gemini_video(topic, m, again=False):
    """Video Gemini -> clip dọc 1080x1920 trong assets/clips/<khóa>.mp4, theo luật bỏ logo 18/12/2026:
    CHỈ cắt khung (GEMINI_CAT: x 0,07-0,93, y 0-0,86, đúng 9:16) rồi phóng lại 1080x1920; TẮT TIẾNG; không tô đè, không dùng AI xóa.
    Mục tai-nguyen.json: "loai": "clip", "nguon": "gemini", "video": {"tep": "gv1.mp4", "tu": 0, "den": 4}
    (tệp đặt ở assets/gemini/; tu-den là đoạn dùng, tính bằng giây). Ghi cat_logo=True vào credits.json.
    Phải MỞ XEM clip đã cắt (khung giữa và cuối) trước khi dựng: còn logo không, có mất nội dung chính không."""
    from render import ff
    v = m.get('video') or {}
    import nguon_hinh
    flow = 'flow' in nguon_hinh.nguon_ds(m)       # clip Google Flow: tệp ở assets/flow/ (cắt khung giống clip Gemini)
    phu = 'phu' in nguon_hinh.nguon_ds(m)         # đồ họa chồng lên clip AI (phu_hinh.py): tệp ở assets/phu/, ĐÃ cắt khung, không cắt lại
    src = os.path.join(topic, 'assets', 'phu' if phu else 'flow' if flow else 'gemini', v.get('tep', ''))
    dst = os.path.join(topic, 'assets', 'clips', m['key'] + '.mp4')
    if not v.get('tep') or not os.path.exists(src):
        print('  CHỜ VIDEO %s: %s (cần assets/%s/%s)' % ('PHỦ' if phu else 'FLOW' if flow else 'GEMINI', m['key'],
                                                          'phu' if phu else 'flow' if flow else 'gemini', v.get('tep', '?')))
        return ''
    if os.path.exists(dst) and not again and os.path.getmtime(dst) >= os.path.getmtime(src):
        return dst
    x0, y0, x1, y1 = GEMINI_CAT
    vf = ('crop=trunc(iw*%.4f/2)*2:trunc(ih*%.4f/2)*2:round(iw*%.4f):round(ih*%.4f),'
          'scale=1080:1920:flags=lanczos,setsar=1,fps=24') % (x1 - x0, y1 - y0, x0, y0)
    if phu:
        vf = 'scale=1080:1920:flags=lanczos,setsar=1,fps=24'
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    tu, den = float(v.get('tu', 0)), float(v.get('den', 0))
    if den > tu:
        # đuôi 0,3 giây (bằng thời gian chồng mờ của engine): chỗ nối với đoạn liền kề của CÙNG video gốc, hình cũ vẫn chạy
        # tiếp đúng khung hình mà đoạn mới bắt đầu, nên không đứng khung rồi nhảy. Không vượt hết video gốc.
        try:
            r = subprocess.run([ff('ffprobe'), '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                               capture_output=True, text=True)
            den = min(den + float(v.get('duoi', 0.3)), float(r.stdout.strip() or den))
        except Exception:
            pass
    cmd = [ff('ffmpeg'), '-v', 'error', '-y', '-ss', '%.3f' % tu] + (['-to', '%.3f' % den] if den > tu else []) + \
          ['-i', src, '-an', '-vf', vf, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', dst]
    if subprocess.call(cmd) != 0:
        raise SystemExit('FFmpeg không cắt được %s' % src)
    cf = os.path.join(topic, 'assets', 'credits.json')
    creds = _json(cf)
    creds[m['key']] = dict(title=('Đồ họa tự làm chồng lên clip AI: ' if phu else 'Google Flow (video): ' if flow else 'Gemini (video): ') + m.get('minh_hoa', ''),
                           src='Tự làm (phu_hinh.py) trên clip AI' if phu else 'Google Flow (Omni Flash 1.2)' if flow else 'Gemini app',
                           lic='Ảnh AI tự tạo', ai=True, cat_logo=True, trong_nhu_that=True, prompt=m.get('prompt', ''),
                           artist='', page='', url='')
    _save(cf, creds)
    print('  clip AI : %-16s <- %s %.0f-%.0f s (đã cắt bỏ logo Gemini, tắt tiếng)' % (m['key'], v['tep'], tu, den))
    return dst


def gemini_can_tao(topic, items):
    """Danh sách ảnh Gemini còn phải tạo: [(mục, đường dẫn cần đặt)]."""
    import nguon_hinh
    return [(m, os.path.join(topic, nguon_hinh.GEMINI_DIR, m['key'] + '.png')) for m in items
            if nguon_hinh.loai(m) == 'ai' and not nguon_hinh.gemini_goc(topic, m['key']) and not ai_co_san(topic, m)]


def in_gemini(topic, items):
    can = gemini_can_tao(topic, items)
    if not can:
        print('Không còn ảnh Gemini nào phải tạo.')
        return can
    print('\n== ẢNH GEMINI CẦN TẠO (%d) ==' % len(can))
    print('Claude Code TỰ LÀM, không nhờ chủ: dùng Claude in Chrome mở https://gemini.google.com/app (Chrome của chủ đã đăng nhập Google), '
          'gõ từng câu lệnh, tải ảnh về và lưu đúng tên tệp. Chỉ tạo ảnh, không làm gì khác trong tài khoản; hết lượt hoặc đòi đăng nhập thì dừng và báo. '
          'Ảnh chỉ để MINH HỌA; --tat-ca tự cắt bỏ logo ngôi sao Gemini (x 0,07-0,93, y 0-0,86, phóng lại 9:16): MỞ XEM từng ảnh đã cắt trước khi dựng. '
          'Hình AI trông như ảnh thật thì khi đăng bật nhãn AI.')
    for m, p in can:
        print('\n- %s  (minh họa: %s)' % (m['key'], m.get('minh_hoa', '')))
        print('  câu lệnh : %s' % m.get('prompt', ''))
        print('  lưu vào  : %s' % os.path.relpath(p, os.path.dirname(topic)))
    return can


def du_hinh(topic, items):
    """Kiểm đủ hình TRƯỚC khi viết lời: kế hoạch (không mạng) + từng tệp Commons có thật và giấy phép dùng được.
    Trả về True nếu đủ."""
    import nguon_hinh
    hong, luu, tom = nguon_hinh.ke_hoach_rules(topic)
    print('\n== KIỂM ĐỦ HÌNH: %s ==' % os.path.basename(topic))
    if tom:
        print('  ' + tom)
    for m in items:
        if nguon_hinh.loai(m) != 'that' or not str(m.get('file', '')).startswith('File:'):
            continue
        try:
            found = find_commons_file(m['file'])
        except Exception as e:
            luu.append('%s: không mở được Commons (%s), kiểm lại trên máy có mạng' % (m['key'], _sach(e)))
            continue
        if not found:
            hong.append('%s: không có tệp %s trên Commons' % (m['key'], m['file']))
            continue
        c = found[0]
        if not lic_ok(c.get('lic'), m.get('hien')):
            hong.append('%s: giấy phép "%s" không dùng được (cần CC0/phạm vi công cộng; CC BY phải ghi tên mà video'
                        ' không ghi nguồn)' % (m['key'], c.get('lic') or '?'))
        elif m['loai'] == 'anh' and min(c.get('w') or 0, c.get('h') or 0) < 720:
            luu.append('%s: ảnh nhỏ (%sx%s), lên khổ dọc sẽ mờ' % (m['key'], c.get('w'), c.get('h')))
        else:
            print('  có      : %-16s %s · %s' % (m['key'], c.get('lic'), (c.get('artist') or '')[:40]))
    for m, p in gemini_can_tao(topic, items):
        luu.append('%s: chờ bạn tạo ảnh Gemini (python tai_nguyen.py %s --gemini)' % (m['key'], topic))
    for s in luu:
        print('  LƯU Ý   : ' + s)
    for s in hong:
        print('  THIẾU   : ' + s)
    if hong:
        print('\nKẾT LUẬN: THIẾU HÌNH. Đổi đề tài (hoặc tìm thêm ảnh Commons, hình vẽ bằng code) trước khi viết lời.'
              ' Không ghép clip kho chung chung cho đủ.')
        return False
    print('\nKẾT LUẬN: ĐỦ HÌNH. Viết lời đọc theo kế hoạch "cau".')
    return True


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
        import nguon_hinh
        lo = nguon_hinh.loai(m)
        how = ('code ' + m.get('canh', '') if lo == 'code' else 'gemini app' if lo == 'ai'
               else 'commons ' + m['file'][5:] if m.get('file') else '/'.join(nguon_hinh.nguon_ds(m)) + ' (phụ)'
               if lo == 'kho' else '/'.join(nguon_hinh.nguon_ds(m)))
        print('  %s %-16s %-5s %-22s %s' % ('có  ' if ok else 'THIẾU', m['key'], m['loai'], how[:22],
                                            m.get('can', '')[:60]))
        if not ok:
            miss.append(m)
    return miss


def ensure(topic, verbose=True):
    """run.py và preview.py gọi trước khi dựng: tự làm mockup, tự tải phần còn thiếu.
    Trả về danh sách khóa vẫn thiếu."""
    import nguon_hinh
    items = load(topic)
    left, ai_thieu = [], []
    for m in items:
        lo = nguon_hinh.loai(m)
        if lo == 'ai' and m.get('video'):    # video Gemini: cắt khung bỏ logo, tắt tiếng
            if not gemini_video(topic, m):
                ai_thieu.append(m['key'])
            continue
        if lo == 'ai':                       # luôn gọi: ảnh Gemini có thể vừa được thay mới
            if not gemini(topic, m):
                ai_thieu.append(m['key'])
            continue
        if os.path.exists(path_of(topic, m)):
            continue
        if 'chup' in nguon_hinh.nguon_ds(m):
            make_chup(topic, m)
        elif lo == 'code':
            make(topic, m)
        elif not fetch(topic, m):
            left.append(m['key'])
    if left and verbose:
        print('chưa có hình cho: %s\n  (tệp Commons sai tên/giấy phép, thiếu khóa Keys/pixabay.txt, hoặc tìm không ra: '
              'sửa tai-nguyen.json rồi chạy lại)' % ', '.join(left))
    if ai_thieu and verbose:
        print('chưa có ảnh Gemini: %s\n  (python tai_nguyen.py %s --gemini để xem câu lệnh và tên tệp)'
              % (', '.join(ai_thieu), topic))
    return left + ai_thieu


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
    import nguon_hinh
    if '--du-hinh' in flags:
        ok = du_hinh(topic, items)
        in_gemini(topic, items)
        raise SystemExit(0 if ok else 1)
    if '--gemini' in flags:
        in_gemini(topic, items)
        return
    tai_ve = lambda m: nguon_hinh.loai(m) in ('that', 'kho') and 'chup' not in nguon_hinh.nguon_ds(m)
    if '--doi' in flags:
        key = flags[flags.index('--doi') + 1]
        m = next((m for m in items if m['key'] == key), None)
        if not m or not tai_ve(m):
            raise SystemExit('%s không phải mục tải về' % key)
        print(fetch(topic, m, step=1) or 'hết ứng viên cho %s: đổi "tim" trong tai-nguyen.json' % key)
        return
    for flag in ('--xem', '--chon'):
        if flag in flags:
            key = flags[flags.index(flag) + 1]
            m = next((m for m in items if m['key'] == key), None)
            if not m or not tai_ve(m):
                raise SystemExit('%s không phải mục tải về' % key)
            if flag == '--xem':
                print(xem(topic, m))
            else:
                print(fetch(topic, m, chon=int(flags[flags.index(flag) + 2])) or 'không tải được')
            return
    allf = '--tat-ca' in flags
    if '--lam' in flags or allf:
        for m in items:
            if 'chup' in nguon_hinh.nguon_ds(m):
                make_chup(topic, m, again='--lam' in flags)
            elif nguon_hinh.loai(m) == 'code':
                make(topic, m, again='--lam' in flags)
            elif nguon_hinh.loai(m) == 'ai' and m.get('video'):
                gemini_video(topic, m, again='--lam' in flags)
            elif nguon_hinh.loai(m) == 'ai' and m.get('dong'):
                make_ai_dong(topic, m, again='--lam' in flags)
            elif nguon_hinh.loai(m) == 'ai':
                gemini(topic, m) or print('  CHỜ ẢNH GEMINI: %s (xem --gemini)' % m['key'])
    if '--tai' in flags or allf:
        for m in items:
            if tai_ve(m) and not os.path.exists(path_of(topic, m)):
                fetch(topic, m) or print('  KHÔNG TÌM RA: %s' % m['key'])
    if '--bang' in flags or allf:
        print('bảng ảnh:', sheet(topic, items) or '(chưa có hình nào)')
    print('\n== TÀI NGUYÊN %s ==' % os.path.basename(topic))
    miss = status(topic, items)
    print('\n%d / %d mục đã có' % (len(items) - len(miss), len(items)))


if __name__ == '__main__':
    main()

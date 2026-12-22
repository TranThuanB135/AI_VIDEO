# -*- coding: utf-8 -*-
"""
Hàng đợi đăng Reels theo lịch cho trang Facebook "Dealy" (BẢN THỬ: chỉ dry-run, không gửi gì lên mạng).

  python -X utf8 dang_lich.py them <thu-muc-giao>       # thêm vào hàng đợi (duyet=false), chạy doc/fbcheck.py
  python -X utf8 dang_lich.py xem                       # in hàng đợi
  python -X utf8 dang_lich.py xep [--chi-xem]           # xếp giờ cho mục duyet=true chưa có giờ
  python -X utf8 dang_lich.py dang --dry-run [--id ID]  # in đúng các lời gọi API sẽ gửi; KHÔNG gửi, KHÔNG cần token
  python -X utf8 dang_lich.py danh-dau-da-dang <id>     # đổi thư mục giao thêm -done (quy ước của doc/fbcheck.py)

Tùy chọn chung (đặt trước tên lệnh): --hang-doi <tệp>  --gio-vang <tệp>   (để thử trên bản sao)

Bản này KHÔNG import thư viện mạng, KHÔNG đọc biến môi trường chứa token, KHÔNG mở thư mục Keys.
Công cụ không bao giờ tự đặt duyet=true: chỉ chủ dự án sửa tay trong hang-doi.json.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOC = os.path.join(ROOT, 'doc')
QUEUE = os.path.join(HERE, 'hang-doi.json')
SLOTS = os.path.join(HERE, 'gio-vang.json')

VN = dt.timezone(dt.timedelta(hours=7), 'Asia/Ho_Chi_Minh')   # Việt Nam không có giờ mùa hè
STATES = ('cho-xep', 'da-xep', 'da-hen', 'da-dang', 'loi')
WEEK = ('thu_2', 'thu_3', 'thu_4', 'thu_5', 'thu_6', 'thu_7', 'chu_nhat')   # date.weekday(): thứ hai = 0
GRAPH_HOST = 'https://graph.facebook.com'
UPLOAD_HOST = 'https://rupload.facebook.com'
# Số phiên bản Graph API: chưa xác nhận bản nào là mới nhất, nên không tự điền.
GRAPH_VERSION = 'v<PHIEN_BAN_GRAPH_API>'
API_MIN_SEC, API_MAX_SEC = 3, 90          # developers.facebook.com/docs/video-api/guides/reels-publishing (16/12/2026)
API_MIN_LEAD_MIN, API_MAX_DAYS = 10, 29


class Loi(Exception):
    """Lỗi người dùng: in một dòng tiếng Việt rồi thoát mã 1."""


# ---------------------------------------------------------------- tệp JSON

def doc_json(path, what):
    if not os.path.exists(path):
        raise Loi('không thấy %s: %s' % (what, path))
    try:
        with open(path, encoding='utf-8-sig') as f:
            return json.load(f)
    except ValueError as e:
        raise Loi('%s hỏng cú pháp JSON (%s): %s' % (what, e, path))


def ghi_json(path, data):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(tmp, path)


def nap_hang_doi(path):
    data = doc_json(path, 'hàng đợi')
    if not isinstance(data, dict) or not isinstance(data.get('muc'), list):
        raise Loi('hàng đợi phải có khóa "muc" là một danh sách: ' + path)
    seen = set()
    for i, m in enumerate(data['muc'], 1):
        for k in ('id', 'thu_muc_giao', 'mp4', 'title_file', 'duyet', 'gio_dang', 'trang_thai'):
            if k not in m:
                raise Loi('mục số %d thiếu khóa "%s"' % (i, k))
        if not isinstance(m['duyet'], bool):
            raise Loi('mục "%s": duyet phải là true hoặc false (không có dấu nháy)' % m['id'])
        if m['trang_thai'] not in STATES:
            raise Loi('mục "%s": trang_thai "%s" không hợp lệ, chỉ có %s' % (m['id'], m['trang_thai'], '|'.join(STATES)))
        if m['id'] in seen:
            raise Loi('id trùng trong hàng đợi: ' + m['id'])
        seen.add(m['id'])
        if m['gio_dang']:
            gio(m['gio_dang'], 'mục "%s"' % m['id'])
    return data


def nap_gio_vang(path):
    g = doc_json(path, 'bảng giờ vàng')
    try:
        per_day = g['khung_gio_theo_thu']
        for d in WEEK:
            for hhmm in per_day.get(d, []):
                dt.datetime.strptime(hhmm, '%H:%M')
        int(g['toi_da_moi_ngay'])
        int(g['khoang_cach_toi_thieu_phut'])
        g['gioi_han_api']['can_toi_thieu_phut_tu_bay_gio']
        g['gioi_han_api']['can_toi_da_ngay']
    except (KeyError, ValueError, TypeError) as e:
        raise Loi('gio-vang.json thiếu hoặc sai định dạng (%s: %s)' % (type(e).__name__, e))
    return g


# ---------------------------------------------------------------- giờ giấc

def gio(text, ctx=''):
    """Đọc ISO có múi giờ, đổi sang giờ Việt Nam."""
    try:
        t = dt.datetime.fromisoformat(text.strip().replace('Z', '+00:00'))
    except ValueError:
        raise Loi('%s: gio_dang "%s" không phải ISO (ví dụ 2026-12-17T19:30:00+07:00)' % (ctx, text))
    if t.tzinfo is None:
        raise Loi('%s: gio_dang "%s" thiếu múi giờ; thêm +07:00' % (ctx, text))
    return t.astimezone(VN)


def bay_gio():
    return dt.datetime.now(VN)


def hien(t):
    return t.astimezone(VN).strftime('%d/%m/%Y %H:%M') + ' (UTC+7)'


# ---------------------------------------------------------------- đường dẫn

def tuyet_doi(p):
    return p if os.path.isabs(p) else os.path.normpath(os.path.join(ROOT, p))


def rut_gon(p):
    """Lưu đường dẫn tương đối so với D:\\AI_VIDEO nếu nằm trong đó."""
    p = os.path.abspath(p)
    try:
        rel = os.path.relpath(p, ROOT)
    except ValueError:
        return p
    return p if rel.startswith('..') else rel.replace('\\', '/')


def doc_title(path):
    with open(path, encoding='utf-8-sig') as f:
        return f.read().strip().replace('\r\n', '\n')


# ---------------------------------------------------------------- ffprobe

def probe(video):
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_streams', '-show_format', video],
                           capture_output=True, text=True, encoding='utf-8', check=True)
        info = json.loads(r.stdout)
    except (OSError, subprocess.CalledProcessError, ValueError):
        return None
    v = next((s for s in info['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in info['streams'] if s['codec_type'] == 'audio'), None)
    if not v:
        return None
    num, _, den = v.get('avg_frame_rate', '0/1').partition('/')
    fps = float(num) / float(den or 1) if float(den or 1) else 0.0
    return {'sec': float(info['format']['duration']), 'w': v['width'], 'h': v['height'], 'fps': fps,
            'vcodec': v['codec_name'], 'acodec': a['codec_name'] if a else None,
            'arate': int(a.get('sample_rate', 0)) if a else 0, 'achan': a.get('channels') if a else 0}


# ---------------------------------------------------------------- them

def tim_bia(folder):
    for pat in ('bia-1.*', 'bia.*', 'bia-*.*', 'cover*.*'):
        for f in sorted(glob.glob(os.path.join(folder, pat))):
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                return f
    return None


def lenh_them(a, data):
    cwd_try = os.path.abspath(a.thu_muc)
    folder = cwd_try if os.path.isdir(cwd_try) else os.path.abspath(tuyet_doi(a.thu_muc))
    base = os.path.basename(folder.rstrip('\\/'))
    if not os.path.isdir(folder):
        raise Loi('không thấy thư mục giao: %s' % folder)
    if base.endswith('-done'):
        raise Loi('thư mục "%s" đã có hậu tố -done (đã đăng), không thêm vào hàng đợi' % base)
    if not re.search(r'-\d{8}(-\d+)?$', base):
        raise Loi('tên thư mục phải dạng <chu-de>-<yyyymmdd>[-n], ví dụ meta-microsoft-sap-v5-reel-20261216; gặp "%s"' % base)
    mp4s = glob.glob(os.path.join(folder, '*.mp4'))
    if len(mp4s) != 1:
        raise Loi('cần đúng 1 tệp .mp4 trong %s, thấy %d' % (folder, len(mp4s)))
    srts = glob.glob(os.path.join(folder, '*.srt'))
    if not srts:
        raise Loi('thiếu tệp phụ đề .srt trong %s' % folder)
    title = os.path.join(folder, 'title.txt')
    if not os.path.exists(title):
        raise Loi('thiếu title.txt trong %s' % folder)
    caption = doc_title(title)
    if not caption:
        raise Loi('title.txt rỗng')
    rel = rut_gon(folder)
    if any(tuyet_doi(m['thu_muc_giao']) == folder for m in data['muc']):
        raise Loi('"%s" đã có trong hàng đợi' % base)
    if os.path.basename(os.path.dirname(folder)) == 'done':
        print('LƯU Ý: thư mục nằm trong output\\done (kho lưu trữ), chưa có hậu tố -done; chắc chứ?')

    if not a.bo_qua_fbcheck:
        print('Chạy doc\\fbcheck.py (cần ffprobe/ffmpeg, mất vài chục giây)...')
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(DOC, 'fbcheck.py'), folder],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=DOC)
        out = (r.stdout or '') + (r.stderr or '')
        for ln in out.splitlines():
            if re.match(r'\s+(HỎNG|LƯU Ý|TỰ XEM)\b', ln) or ln.startswith(('CHƯA NÊN', 'Không có mục')):
                print(ln)
        if r.returncode != 0:
            tail = [ln for ln in out.splitlines() if ln.strip()][-3:]
            raise Loi('fbcheck.py báo lỗi (mã %d), không thêm vào hàng đợi. Sửa rồi chạy lại.\n  %s'
                      % (r.returncode, '\n  '.join(tail)))

    data['muc'].append({
        'id': base,
        'thu_muc_giao': rel,
        'mp4': rut_gon(mp4s[0]),
        'title_file': rut_gon(title),
        'bia': rut_gon(tim_bia(folder)) if tim_bia(folder) else '',
        'duyet': False,
        'gio_dang': '',
        'trang_thai': 'cho-xep',
        'ghi_chu': ''
    })
    return 'Đã thêm "%s" (duyet=false). Chú thích %d ký tự. Chủ dự án tự sửa duyet thành true khi đã xem video.' \
           % (base, len(caption))


# ---------------------------------------------------------------- xem

def lenh_xem(data):
    rows = [('id', 'duyệt', 'trạng thái', 'giờ đăng', 'ghi chú')]
    for m in data['muc']:
        g = hien(gio(m['gio_dang'])) if m['gio_dang'] else '-'
        rows.append((m['id'], 'CÓ' if m['duyet'] else 'chưa', m['trang_thai'], g, m.get('ghi_chu', '')))
    if len(rows) == 1:
        return 'Hàng đợi trống.'
    w = [max(len(r[i]) for r in rows) for i in range(5)]
    out = ['  '.join(c.ljust(w[i]) for i, c in enumerate(r)).rstrip() for r in rows]
    out.insert(1, '  '.join('-' * x for x in w))
    return '\n'.join(out)


# ---------------------------------------------------------------- xep

def lenh_xep(a, data, gv):
    now = bay_gio()
    lo = now + dt.timedelta(minutes=int(gv['gioi_han_api']['can_toi_thieu_phut_tu_bay_gio']))
    hi = now + dt.timedelta(days=int(gv['gioi_han_api']['can_toi_da_ngay']))
    gap = dt.timedelta(minutes=int(gv['khoang_cach_toi_thieu_phut']))
    per_day = int(gv['toi_da_moi_ngay'])
    taken = [gio(m['gio_dang']) for m in data['muc'] if m['gio_dang'] and m['trang_thai'] != 'loi']
    todo = [m for m in data['muc'] if m['duyet'] and not m['gio_dang'] and m['trang_thai'] in ('cho-xep',)]
    skipped = [m['id'] for m in data['muc'] if not m['duyet'] and not m['gio_dang'] and m['trang_thai'] == 'cho-xep']
    if gv.get('la_gia_tri_giu_cho'):
        print('LƯU Ý: gio-vang.json đang là GIÁ TRỊ GIỮ CHỖ, giờ xếp ra chưa dựa trên số liệu thật.')
    for sid in skipped:
        print('  bỏ qua (duyet=false): ' + sid)
    if not todo:
        return 'Không có mục nào duyet=true đang chờ xếp giờ.'
    n_ok = 0
    for m in todo:
        pick = None
        day = lo.date()
        while pick is None and day <= hi.date():
            same_day = sum(1 for t in taken if t.date() == day)
            if same_day < per_day:
                for hhmm in sorted(gv['khung_gio_theo_thu'].get(WEEK[day.weekday()], [])):
                    h, mi = map(int, hhmm.split(':'))
                    t = dt.datetime(day.year, day.month, day.day, h, mi, tzinfo=VN)
                    if t < lo or t > hi:
                        continue
                    if all(abs(t - x) >= gap for x in taken):
                        pick = t
                        break
            day += dt.timedelta(days=1)
        if pick is None:
            print('  KHÔNG XẾP ĐƯỢC "%s": hết khung trong %d ngày tới' % (m['id'], int(gv['gioi_han_api']['can_toi_da_ngay'])))
            continue
        taken.append(pick)
        print('  %s -> %s' % (m['id'], hien(pick)))
        if not a.chi_xem:
            m['gio_dang'] = pick.isoformat(timespec='seconds')
            m['trang_thai'] = 'da-xep'
        n_ok += 1
    return ('(chỉ xem, chưa ghi) ' if a.chi_xem else '') + 'Đã xếp giờ cho %d/%d mục.' % (n_ok, len(todo))


# ---------------------------------------------------------------- dang (dry-run)

def kich_thuoc(n):
    return '%d byte (%.1f MB)' % (n, n / 1048576)


def kiem_mot_muc(m, gv, now):
    """Trả về (lỗi, lưu_ý, probe_info). Lỗi = không đăng được."""
    err, warn = [], []
    folder = tuyet_doi(m['thu_muc_giao'])
    if os.path.basename(folder.rstrip('\\/')).endswith('-done'):
        err.append('thư mục đã có -done (đã đăng)')
    for k, label in (('thu_muc_giao', 'thư mục giao'), ('mp4', 'tệp mp4'), ('title_file', 'title.txt')):
        if not os.path.exists(tuyet_doi(m[k])):
            err.append('không thấy %s: %s' % (label, m[k]))
    if not m['gio_dang']:
        err.append('chưa có gio_dang (chạy lệnh xep)')
    else:
        t = gio(m['gio_dang'], m['id'])
        lead = (t - now).total_seconds() / 60
        if lead <= API_MIN_LEAD_MIN:
            err.append('giờ hẹn %s chỉ còn %.0f phút nữa hoặc đã qua; API đòi hơn %d phút, cần xếp lại'
                       % (hien(t), lead, API_MIN_LEAD_MIN))
        elif t > now + dt.timedelta(days=API_MAX_DAYS):
            err.append('giờ hẹn quá %d ngày kể từ bây giờ (giới hạn API)' % API_MAX_DAYS)
    info = None
    if os.path.exists(tuyet_doi(m['mp4'])):
        info = probe(tuyet_doi(m['mp4']))
        if not info:
            warn.append('không đọc được ffprobe, bỏ qua kiểm thông số video')
        else:
            if info['sec'] > API_MAX_SEC or info['sec'] < API_MIN_SEC:
                err.append('video dài %.1f giây, ngoài khoảng %d-%d giây của API Reels (skill cho phép tới 140 giây; '
                           'video dài hơn 90 giây phải hẹn tay bằng Meta Business Suite hoặc cắt ngắn)'
                           % (info['sec'], API_MIN_SEC, API_MAX_SEC))
            if abs(info['w'] / info['h'] - 9 / 16) > 0.01 or min(info['w'], info['h']) < 540:
                err.append('khung %dx%d không phải 9:16 từ 540x960 trở lên' % (info['w'], info['h']))
            if not 24 <= info['fps'] <= 60:
                warn.append('tốc độ khung %.2f ngoài 24-60 fps (tài liệu đòi cố định trong khoảng này)' % info['fps'])
            if info['acodec'] != 'aac':
                warn.append('âm thanh %s, tài liệu đề nghị AAC-LC stereo 48 kHz' % info['acodec'])
    return err, warn, info


def lenh_dang(a, data, gv):
    if not a.dry_run:
        print('TỪ CHỐI: chế độ đăng thật chưa bật ở bản này. Chỉ chạy được "dang --dry-run" (không gửi gì, không cần token).')
        return None, 2
    now = bay_gio()
    page_id = (gv.get('trang') or {}).get('page_id') or '<PAGE_ID chưa điền trong gio-vang.json>'
    ver = GRAPH_VERSION
    todo = [m for m in data['muc'] if (not a.id or m['id'] == a.id)]
    if a.id and not todo:
        raise Loi('không có id "%s" trong hàng đợi' % a.id)
    print('=== DRY-RUN: KHÔNG gửi gì, KHÔNG đọc token. Chỉ in các lời gọi sẽ gửi. (%s) ===' % hien(now))
    done_n = 0
    for m in todo:
        print('\n--- %s [duyet=%s, %s] ---' % (m['id'], 'true' if m['duyet'] else 'false', m['trang_thai']))
        if not m['duyet']:
            print('  BỎ QUA: duyet=false (chỉ chủ dự án đặt true).')
            continue
        if m['trang_thai'] != 'da-xep':
            print('  BỎ QUA: trang_thai=%s, chỉ đăng mục da-xep.' % m['trang_thai'])
            continue
        err, warn, info = kiem_mot_muc(m, gv, now)
        for w in warn:
            print('  LƯU Ý: ' + w)
        if err:
            for e in err:
                print('  LỖI: ' + e)
            print('  => mục này sẽ KHÔNG được gửi.')
            continue
        t = gio(m['gio_dang'])
        mp4 = tuyet_doi(m['mp4'])
        size = os.path.getsize(mp4)
        caption = doc_title(tuyet_doi(m['title_file']))
        unix = int(t.timestamp())
        print('  video : %s' % mp4)
        print('          %s%s' % (kich_thuoc(size),
                                  ', %.1f giây, %dx%d, %.2f fps' % (info['sec'], info['w'], info['h'], info['fps']) if info else ''))
        print('  hẹn   : %s  (unix %d, còn %.0f phút nữa)' % (hien(t), unix, (t - now).total_seconds() / 60))
        print('  bìa   : %s' % (m.get('bia') or '(không có)') +
              ('  [KHÔNG gửi: tham số ảnh bìa của /video_reels chưa xác nhận; chọn bìa tay sau khi hẹn]' if m.get('bia') else ''))
        print('  [1] POST %s/%s/%s/video_reels' % (GRAPH_HOST, ver, page_id))
        print('        upload_phase=start')
        print('        Authorization: OAuth <PAGE_ACCESS_TOKEN: không đọc ở dry-run>')
        print('        -> trả về video_id và upload_url (rupload.facebook.com)')
        print('  [2] POST %s/video-upload/<video_id>   (có thể là upload_url trả về ở bước 1)' % UPLOAD_HOST)
        print('        Authorization: OAuth <PAGE_ACCESS_TOKEN: không đọc ở dry-run>')
        print('        offset: 0')
        print('        file_size: %d' % size)
        print('        thân yêu cầu: nhị phân của %s (%s)' % (os.path.basename(mp4), kich_thuoc(size)))
        print('  [3] POST %s/%s/%s/video_reels' % (GRAPH_HOST, ver, page_id))
        print('        upload_phase=finish   (tài liệu mâu thuẫn: ví dụ ghi "finish", bảng tham số nói "complete"; chưa xác nhận)')
        print('        video_id=<video_id ở bước 1>')
        print('        video_state=SCHEDULED')
        print('        scheduled_publish_time=%d' % unix)
        print('        (không gửi tham số nhãn AI: chủ chốt 10/12/2026 là KHÔNG bật, ghi trong SKILL.md video-ngan mục 0)')
        print('        description=%r  (%d ký tự)' % (caption if len(caption) <= 70 else caption[:67] + '...', len(caption)))
        print('  [4] GET  %s/%s/<video_id>?fields=status   (hỏi lại tới khi processing_phase xong; không đăng lại khi lỗi mạng)'
              % (GRAPH_HOST, ver))
        print('  => khi đăng thật thành công: trang_thai=da-hen, rồi sau giờ hẹn: danh-dau-da-dang %s' % m['id'])
        done_n += 1
    print('\nTổng: %d/%d mục đủ điều kiện (chưa gửi gì).' % (done_n, len(todo)))
    return None, 0


# ---------------------------------------------------------------- danh dau da dang

def lenh_da_dang(a, data):
    m = next((x for x in data['muc'] if x['id'] == a.id), None)
    if not m:
        raise Loi('không có id "%s" trong hàng đợi' % a.id)
    if m['trang_thai'] == 'da-dang':
        raise Loi('"%s" đã đánh dấu da-dang rồi' % a.id)
    if not m['duyet']:
        raise Loi('"%s" có duyet=false: chưa được duyệt thì không thể đã đăng' % a.id)
    folder = tuyet_doi(m['thu_muc_giao'])
    if folder.rstrip('\\/').endswith('-done'):
        raise Loi('thư mục đã có -done: ' + folder)
    if not os.path.isdir(folder):
        raise Loi('không thấy thư mục giao: ' + folder)
    new = folder.rstrip('\\/') + '-done'
    if os.path.exists(new):
        raise Loi('đã tồn tại %s, không đè' % new)
    if a.chi_xem:
        return '(chỉ xem) sẽ đổi tên %s -> %s' % (folder, new)
    try:
        os.rename(folder, new)
    except OSError as e:
        raise Loi('không đổi tên được (thư mục đang mở ở chương trình khác?): %s' % e)
    for k in ('thu_muc_giao', 'mp4', 'title_file', 'bia'):
        if m.get(k):
            m[k] = rut_gon(os.path.join(new, os.path.relpath(tuyet_doi(m[k]), folder)))
    m['thu_muc_giao'] = rut_gon(new)
    m['trang_thai'] = 'da-dang'
    return 'Đã đổi thư mục thành %s và đánh dấu da-dang. Nhớ ghi số liệu 48 giờ vào VIDEOS.md.' % os.path.basename(new)


# ---------------------------------------------------------------- main

def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description='Hàng đợi đăng Reels theo lịch (bản thử, dry-run).')
    p.add_argument('--hang-doi', default=QUEUE)
    p.add_argument('--gio-vang', default=SLOTS)
    sub = p.add_subparsers(dest='lenh', required=True)
    s = sub.add_parser('them'); s.add_argument('thu_muc'); s.add_argument('--bo-qua-fbcheck', action='store_true')
    sub.add_parser('xem')
    s = sub.add_parser('xep'); s.add_argument('--chi-xem', action='store_true')
    s = sub.add_parser('dang'); s.add_argument('--dry-run', action='store_true'); s.add_argument('--id')
    s = sub.add_parser('danh-dau-da-dang'); s.add_argument('id'); s.add_argument('--chi-xem', action='store_true')
    a = p.parse_args(argv)
    try:
        data = nap_hang_doi(a.hang_doi)
        save = False
        if a.lenh == 'them':
            msg = lenh_them(a, data); save = True
        elif a.lenh == 'xem':
            msg = lenh_xem(data)
        elif a.lenh == 'xep':
            gv = nap_gio_vang(a.gio_vang)
            msg = lenh_xep(a, data, gv); save = not a.chi_xem
        elif a.lenh == 'dang':
            gv = nap_gio_vang(a.gio_vang)
            msg, code = lenh_dang(a, data, gv)
            if msg:
                print(msg)
            return code
        else:
            msg = lenh_da_dang(a, data); save = not a.chi_xem
        if save:
            ghi_json(a.hang_doi, data)
        print(msg)
        return 0
    except Loi as e:
        print('LỖI: %s' % e, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())

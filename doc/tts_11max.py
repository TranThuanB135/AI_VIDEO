# -*- coding: utf-8 -*-
"""
Giọng đọc qua dịch vụ 11max (https://api.11max.id.vn). TÍNH TIỀN theo ký tự (x 1,15 credit).

Bật cho một chủ đề bằng conf(voice='11max:<provider>:<voice_id>') trong script.py.

Không trả tiền hai lần cho cùng một đoạn:
  - Bản đọc được nhớ ở <chu-de>/build/tts11max/<băm>.mp3 + .srt, băm theo CHỮ và MỌI thiết lập giọng.
  - Task đã được máy chủ nhận thì ghi mã task ngay; chạy lại chỉ hỏi lại task đó, không gửi mới.
  - Gửi mà không rõ máy chủ có nhận không (đứt mạng, lỗi 5xx) thì dò lịch sử trước rồi mới gửi lại.

Khóa đọc từ Keys/key.txt (dòng "Key: ..."). Khóa chỉ gửi tới đúng máy chủ ở BASE,
không bao giờ được in ra hay ghi vào file khác.
"""
import difflib
import hashlib
import http.client
import io
import json
import os
import re
import shutil
import socket
import time
import unicodedata
import phat_am
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEYFILE = os.path.join(HERE, '..', 'Keys', 'key.txt')
BASE = 'https://api.11max.id.vn'
PREFIX = '11max:'
CREDIT_PER_CHAR = 1.15
POLL_LIMIT = 600                     # giây chờ tối đa cho một task
# Trần credit được phép GỬI MỚI trong một lần chạy. Đổi bằng biến môi trường TTS11MAX_BUDGET.
BUDGET = float(os.environ.get('TTS11MAX_BUDGET', '13000'))
_spent = 0.0


class TtsError(RuntimeError):
    pass


def is_11max(voice):
    return str(voice).startswith(PREFIX)


def cache_dir(topic):
    return os.path.join(os.path.abspath(topic), 'build', 'tts11max')


def _body(text, conf):
    parts = conf['voice'].split(':')
    if len(parts) != 3 or not parts[1] or not re.fullmatch(r'[0-9A-Za-z_\-]+', parts[2]):
        raise TtsError("voice phải có dạng '11max:<provider>:<voice_id>'")
    vs = dict(speed=conf['tts_speed'], pitch=0, vol=1.0)
    # Cảm xúc giọng (17/12/2026, shot(cam=...)): chỉ thêm khi có, để bộ nhớ của các mục cũ không đổi băm.
    # MiniMax gọi trường này là voice_setting.emotion; CHƯA biết 11max có chuyển tiếp không.
    if conf.get('tts_emotion'):
        vs['emotion'] = conf['tts_emotion']
    return parts[2], dict(
        text=text, provider=parts[1], model_id=conf['tts_model'], language_code='Vietnamese',
        export_transcript=True,
        voice_settings=vs)


def _hash(voice_id, body):
    raw = json.dumps([voice_id, body], ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(raw.encode('utf-8')).hexdigest()[:24]


# ── gọi mạng ──
def _key():
    if not os.path.exists(KEYFILE):
        raise TtsError('không thấy file khóa Keys/key.txt')
    for line in io.open(KEYFILE, encoding='utf-8-sig'):
        name, _, val = line.partition(':')
        if name.strip().lower() == 'key' and val.strip():
            return val.strip()
    raise TtsError('file khóa không có dòng "Key: ..."')


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Không đi theo chuyển hướng: tránh mang khóa sang máy chủ khác."""

    def redirect_request(self, *a, **k):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def _open(method, url, body=None, timeout=60):
    if not url.startswith(BASE + '/'):
        raise TtsError('địa chỉ lạ, không gửi khóa: ' + url[:60])
    data = json.dumps(body).encode('utf-8') if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        'Content-Type': 'application/json', 'User-Agent': 'doc-film-engine/1.0'})
    req.add_unredirected_header('xi-api-key', _key())
    with _opener.open(req, timeout=timeout) as r:
        return r.read()


NET_ERRORS = (urllib.error.URLError, http.client.HTTPException, socket.timeout, ConnectionError)


def _detail(e):
    if isinstance(e, urllib.error.HTTPError):
        try:
            return 'HTTP %d %s' % (e.code, e.read().decode('utf-8', 'replace')[:300])
        except Exception:
            return 'HTTP %d' % e.code
    return '%s %s' % (type(e).__name__, getattr(e, 'reason', e))


def _get(url, tries=6):
    """GET không tốn tiền nên thử lại thoải mái khi lỗi tạm thời."""
    for attempt in range(tries):
        try:
            return _open('GET', url)
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise TtsError('11max từ chối: ' + _detail(e))
            last = _detail(e)
        except NET_ERRORS as e:
            last = _detail(e)
        time.sleep(2 + attempt * 3)
    raise TtsError('không gọi được 11max sau %d lần: %s' % (tries, last))


def _get_json(path):
    return json.loads(_get(BASE + path).decode('utf-8'))


def balance():
    return _get_json('/v1/auth/me')['credit_balance']


def _find_in_history(voice_id, body):
    """Tìm task cùng chữ, cùng giọng, cùng thiết lập đã được nhận trước đó."""
    for t in _get_json('/v1/history?page_size=50&page=0').get('tasks', []):
        vs = (t.get('metadata') or {}).get('voice_settings') or {}
        if (t.get('text') == body['text'] and t.get('voice_id') == voice_id
                and t.get('model_id') == body['model_id'] and t.get('status') != 'failed'
                and all(float(vs.get(k, v)) == float(v) for k, v in body['voice_settings'].items())):
            return t.get('id')
    return None


def _save(path, state):
    with io.open(path + '.part', 'w', encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False)
    os.replace(path + '.part', path)


def _submit(voice_id, body, state_path):
    """Gửi một task. Trả về mã task. Không gửi lại task máy chủ đã nhận."""
    global _spent
    cost = len(body['text']) * CREDIT_PER_CHAR
    if _spent + cost > BUDGET:
        raise TtsError('vượt trần %.0f credit của lần chạy (đã gửi %.0f, đoạn này cần %.0f). '
                       'Muốn nới thì đặt TTS11MAX_BUDGET.' % (BUDGET, _spent, cost))
    _save(state_path, dict(status='submitting', chars=len(body['text'])))
    last = ''
    for attempt in range(5):
        unsure = False
        try:
            r = json.loads(_open('POST', BASE + '/v1/text-to-speech/' + voice_id, body).decode('utf-8'))
            if not r.get('id'):
                raise TtsError('11max không trả mã task: ' + json.dumps(r)[:300])
            _spent += cost
            return r['id']
        except urllib.error.HTTPError as e:
            last = _detail(e)
            if e.code >= 500 or e.code == 408:
                unsure = True
            elif e.code != 429:
                os.remove(state_path)           # bị từ chối hẳn: chưa nhận, chưa trừ tiền
                raise TtsError('11max từ chối đoạn đọc: ' + last)
        except NET_ERRORS + (ValueError,) as e:
            last = _detail(e)
            # Không phân giải được tên hay bị từ chối kết nối thì chắc chắn chưa gửi đi.
            unsure = not isinstance(getattr(e, 'reason', None), (socket.gaierror, ConnectionRefusedError))
        time.sleep(5 + attempt * 5)
        if unsure:
            tid = _find_in_history(voice_id, body)
            if tid:
                _spent += cost
                return tid
    raise TtsError('không gửi được đoạn đọc sau 5 lần: ' + last)


def _wait(task_id, state_path, state):
    t0 = time.time()
    while True:
        d = _get_json('/v1/history/' + task_id)
        if d.get('status') == 'completed':
            return d
        if d.get('status') == 'failed':
            state.update(status='failed', error=str(d.get('error'))[:300])
            _save(state_path, state)
            raise TtsError('task %s thất bại: %s (chạy lại lệnh sẽ gửi task mới)'
                           % (task_id, state['error']))
        if time.time() - t0 > POLL_LIMIT:
            raise TtsError('task %s chưa xong sau %d giây; chạy lại lệnh sẽ hỏi tiếp task này, '
                           'không trả tiền lần nữa' % (task_id, POLL_LIMIT))
        time.sleep(3)


def _download(url, path):
    data = _get(url)
    if not data:
        raise TtsError('tải về rỗng: ' + url)
    with open(path + '.part', 'wb') as f:
        f.write(data)
    os.replace(path + '.part', path)


def _paths(topic, voice_id, body):
    base = os.path.join(cache_dir(topic), _hash(voice_id, body))
    return base + '.mp3', base + '.srt', base + '.json'


def preflight(texts, conf, topic, confs=None):
    """Tính trước số credit cần cho những đoạn CHƯA có, để không dừng giữa chừng vì thiếu tiền.
    confs: thiết lập riêng của từng đoạn (ví dụ có cảm xúc giọng), cùng thứ tự với texts."""
    need = 0.0
    for i, text in enumerate(texts):
        text = phat_am.ap_dung(text, confs[i] if confs else conf, topic)   # 21/12/2026: viết lại chữ viết tắt cho dễ đọc
        voice_id, body = _body(text, confs[i] if confs else conf)
        mp3, srt, st = _paths(topic, voice_id, body)
        if not (os.path.exists(mp3) and os.path.exists(srt)) and not os.path.exists(st):
            need += len(text) * CREDIT_PER_CHAR
    if need:
        have = balance()
        print('11max: cần thêm khoảng %.0f credit, số dư %s, trần lần chạy %.0f' % (need, have, BUDGET),
              flush=True)
        if need > BUDGET:
            raise TtsError('cần %.0f credit, vượt trần %.0f (đặt TTS11MAX_BUDGET nếu chấp nhận)'
                           % (need, BUDGET))
        if need > have:
            raise TtsError('số dư 11max không đủ')
    else:
        print('11max: mọi đoạn đã có sẵn, không tốn thêm credit', flush=True)


# ── phụ đề ──
def _sec(s):
    h, m, rest = s.strip().split(':')
    ss, ms = rest.replace('.', ',').split(',')
    return int(h) * 3600 + int(m) * 60 + int(ss) + int(ms) / 1000.0


def parse_srt(path):
    cues = []
    txt = io.open(path, encoding='utf-8-sig').read().replace('\r\n', '\n').strip()
    for block in re.split(r'\n\s*\n', txt):
        lines = [x for x in block.split('\n') if x.strip()]
        at = next((i for i, x in enumerate(lines) if '-->' in x), None)
        if at is None:
            continue
        a, b = lines[at].split('-->')
        text = re.sub(r'<#[\d.]+#>', ' ', ' '.join(lines[at + 1:])).strip()
        if text:
            cues.append((_sec(a), _sec(b), text))
    return cues


def _spread(t0, t1, words):
    """Chia khoảng [t0, t1] cho các từ theo tỉ lệ độ dài."""
    total = float(sum(len(w) + 1 for w in words))
    out, acc = [], 0
    for w in words:
        a = t0 + (t1 - t0) * acc / total
        acc += len(w) + 1
        out.append((a, t0 + (t1 - t0) * acc / total, w))
    return out


def cue_words(cues):
    """Cùng cấu trúc với edge-tts: (mốc bắt đầu, độ dài, từ). 11max chỉ cho mốc từng CÂU."""
    out = []
    for a, b, text in cues:
        out += [(x, y - x, w) for x, y, w in _spread(a, b, text.split())]
    return out


def _norm(w):
    return re.sub(r'\W', '', unicodedata.normalize('NFC', w).lower())


def map_display(spoken, show):
    """Gán mốc của từ ĐỌC cho từ HIỆN, neo theo những từ giống nhau ở hai bên.

    Khác bản dùng cho edge-tts: số từ lệch nhau (số đọc bằng chữ) chỉ làm xê dịch đúng đoạn lệch,
    không dàn đều lại cả cảnh, nên mốc câu của 11max được giữ nguyên.
    """
    disp = show.split()
    ops = difflib.SequenceMatcher(None, [_norm(w[2]) for w in spoken], [_norm(w) for w in disp],
                                  autojunk=False).get_opcodes()
    units = []                                   # [i1, i2, j1, j2]
    for tag, i1, i2, j1, j2 in ops:
        if tag == 'equal':
            units += [[i1 + k, i1 + k + 1, j1 + k, j1 + k + 1] for k in range(i2 - i1)]
        else:
            units.append([i1, i2, j1, j2])
    # Chữ chỉ có trên phụ đề (ví dụ "Năm 1974," không đọc): mượn thời gian của vài từ kế bên.
    k = 0
    while k < len(units):
        u = units[k]
        if u[0] == u[1]:                         # có chữ hiện, không có chữ đọc
            take = units[k + 1:k + 4] or units[max(0, k - 3):k]
            group = [u] + take
        elif u[2] == u[3]:                       # có chữ đọc, không có chữ hiện
            group = [u] + (units[k - 1:k] or units[k + 1:k + 2])
        else:
            k += 1
            continue
        lo = min(units.index(g) for g in group)
        hi = max(units.index(g) for g in group)
        units[lo:hi + 1] = [[units[lo][0], units[hi][1], units[lo][2], units[hi][3]]]
        k = max(0, lo - 1)
    out = []
    for i1, i2, j1, j2 in units:
        if i2 - i1 == 1 and j2 - j1 == 1:
            s = spoken[i1]
            out.append((s[0], s[0] + s[1], disp[j1]))
        else:
            out += _spread(spoken[i1][0], spoken[i2 - 1][0] + spoken[i2 - 1][1], disp[j1:j2])
    return out


def synth(text, mp3_out, conf, topic):
    """Tạo (hoặc lấy từ bộ nhớ) bản đọc của `text`, chép ra mp3_out, trả về mốc từng từ."""
    text = phat_am.ap_dung(text, conf, topic)   # 21/12/2026: chỉ lời đọc gửi 11max; phụ đề giữ chữ gốc (map_display)
    voice_id, body = _body(text, conf)
    mp3, srt, state_path = _paths(topic, voice_id, body)
    os.makedirs(cache_dir(topic), exist_ok=True)
    if not (os.path.exists(mp3) and os.path.exists(srt)):
        state = {}
        if os.path.exists(state_path):
            state = json.load(io.open(state_path, encoding='utf-8'))
        task_id = state.get('task_id') if state.get('status') != 'failed' else None
        if not task_id and state.get('status') == 'submitting':
            task_id = _find_in_history(voice_id, body)      # lần trước đứt giữa lúc gửi
        if not task_id:
            task_id = _submit(voice_id, body, state_path)
        state = dict(status='accepted', task_id=task_id, chars=len(text))
        _save(state_path, state)
        d = _wait(task_id, state_path, state)
        res = d.get('result') or {}
        if not res.get('audio_url') or not res.get('srt_url'):
            raise TtsError('task %s xong nhưng thiếu audio_url hoặc srt_url' % task_id)
        try:
            _download(res['audio_url'], mp3)
            _download(res['srt_url'], srt)
        except TtsError as e:
            raise TtsError('không tải được kết quả của task %s: %s. Nếu task đã quá 24 giờ (máy chủ đã xóa) '
                           'thì xóa %s rồi chạy lại, sẽ tính tiền lại đoạn này.' % (task_id, e, state_path))
        state.update(status='done', credits=d.get('credits_deducted'))
        _save(state_path, state)

    cues = parse_srt(srt)
    words = cue_words(cues)
    said = [_norm(w) for w in re.sub(r'<#[\d.]+#>', ' ', text).split()]
    got = [_norm(w[2]) for w in words]
    ratio = difflib.SequenceMatcher(None, said, got, autojunk=False).ratio() if got else 0.0
    if ratio < 0.9:
        raise TtsError('phụ đề 11max không khớp lời đọc (giống %.0f%%): %s' % (ratio * 100, srt))
    shutil.copyfile(mp3, mp3_out)
    return words

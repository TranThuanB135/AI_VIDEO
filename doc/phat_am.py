# -*- coding: utf-8 -*-
"""Từ điển phát âm cho giọng 11max (chủ 21/12/2026: 11max đọc "AI" thành "ai" thay vì "ây ai").

Chỉ đổi LỜI ĐỌC gửi lên 11max (`say`). Phụ đề (`show`) và chữ trên hình giữ chữ gốc: build_audio.py so khớp mốc từ đọc với chữ hiện
bằng tts_11max.map_display, vốn chịu được số từ lệch nhau.

Bật/tắt: conf(phat_am=True/False). Mặc định (None): quyết một lần cho reel (bật nếu chưa có bản đọc nào, tắt nếu đã có) rồi nhớ trong
build/phat_am.json; reel đã thu thì tắt để không đổi chữ (đổi băm, thu lại tốn credit). Reel đã thu mà cần bật: conf(phat_am=True).

Giá trị trong phat_am.json chưa nghe thử bằng giọng thật; sửa ở đó, không sửa script.py.
"""
import io, json, os, re

_HERE = os.path.dirname(os.path.abspath(__file__))
_DICT = None
# viết hoa liền (AI, IDC, DRAM), cho phép có chữ thường lẫn (iOS, eSIM) hoặc gạch nối (Wi-Fi)
ACRO = re.compile(r'(?<![\w])(?:[A-ZĐ]{2,}[0-9]*|[a-z]{1,2}[A-Z]{2,}|Wi-Fi|WiFi|eSIM)(?![\w])')


def _load():
    global _DICT
    if _DICT is None:
        _DICT = json.load(io.open(os.path.join(_HERE, 'phat_am.json'), encoding='utf-8'))
    return _DICT


def tu_dien():
    return _load()['tu']


def bat(conf, topic):
    """True nếu áp từ điển cho reel này.
    Tự động (conf phat_am=None): quyết MỘT LẦN ở lần gọi đầu của reel rồi ghi vào build/phat_am.json, để lần gọi sau
    (cùng lần chạy hay chạy lại) không đổi ý. Nếu để tự đổi theo việc đã có bản đọc hay chưa, lần thu đầu sẽ viết lại
    câu đầu nhưng các câu sau bị bỏ, và lần dựng sau thu lại bằng chữ khác (bài học 21/12/2026: tốn 671 credit)."""
    v = (conf or {}).get('phat_am')
    if v is not None:
        return bool(v)
    base = os.path.join(os.path.abspath(topic), 'build')
    flag = os.path.join(base, 'phat_am.json')
    try:
        return bool(json.load(io.open(flag, encoding='utf-8'))['bat'])
    except (OSError, ValueError, KeyError):
        pass
    d = os.path.join(base, 'tts11max')
    try:
        bat_ = not any(f.endswith('.mp3') for f in os.listdir(d))
    except OSError:
        bat_ = True
    os.makedirs(base, exist_ok=True)
    json.dump(dict(bat=bat_), io.open(flag, 'w', encoding='utf-8'))
    return bat_


def viet_lai(text):
    """Đổi cách viết sang cách đọc. Dấu ngắt <#..#> và dấu câu được giữ nguyên."""
    d = _load()
    tu = d['tu']
    # 1) 'năm G' -> 'năm Gờ' (chủ 21/12/2026)
    g = d['so_G']
    pat = r'\b(%s)\s+G\b' % '|'.join(g['dung_sau'])
    text = re.sub(pat, lambda m: '%s %s' % (m.group(1), g['G']), text, flags=re.I)
    # 2) từ viết hoa trong từ điển, dài trước ngắn sau
    for k in sorted(tu, key=len, reverse=True):
        text = re.sub(r'(?<![\w-])%s(?![\w-])' % re.escape(k), tu[k], text)
    return text


def ap_dung(text, conf, topic):
    return viet_lai(text) if bat(conf, topic) else text


def chua_co(text):
    """Chữ viết hoa kiểu viết tắt trong `text` mà từ điển chưa có (để check.py nhắc)."""
    tu = tu_dien()
    plain = re.sub(r'<#[\d.]+#>', ' ', text)
    found = []
    for m in ACRO.finditer(plain):
        w = m.group(0)
        if w not in tu and w not in found:
            found.append(w)
    return found


def da_co(text):
    tu = tu_dien()
    plain = re.sub(r'<#[\d.]+#>', ' ', text)
    return sorted({m.group(0) for m in ACRO.finditer(plain) if m.group(0) in tu} |
                  {m.group(0) for m in re.finditer(r'\b(?:hai|ba|bốn|năm|sáu|bảy|tám)\s+G\b', plain, flags=re.I)})

# -*- coding: utf-8 -*-
"""Hướng làm nội dung DUY NHẤT từ 17/12/2026: chọn đề tài theo hình có sẵn.

Trước khi viết lời đọc, lập kế hoạch hình cho từng câu trong <chu-de>/tai-nguyen.json (khóa "cau"), rồi chạy
    python tai_nguyen.py ../<chu-de> --du-hinh
Đủ hình thì mới viết lời; thiếu thì ĐỔI ĐỀ TÀI, không ghép clip kho chung chung cho đủ.

Bốn loại hình (suy từ "nguon" của mỗi mục trong tai-nguyen.json):
  that  ảnh/clip thật từ Wikimedia Commons, chỉ đúng tệp ("file": "File:..."), hoặc ảnh sản phẩm của hãng cắt từ trang chính thức
        ("nguon": "chup" kèm "co_chu": false). Ảnh chụp trang chủ yếu là chữ KHÔNG được làm hình chính (chủ chốt 18/12/2026)
  code  hình vẽ bằng code: sơ đồ, chữ chạy, mô phỏng, biểu đồ ("nguon": "code", "canh", "ve"). -> hình chính
  ai    ảnh AI tạo bằng doc/hinh_ai.py (Cloudflare) hoặc app Gemini ("nguon": "ai" hoặc "gemini", "prompt", "minh_hoa").
        -> nguồn chính cho minh họa, được dùng cả ở 3 giây đầu (chủ chốt 17/12/2026); KHÔNG làm bằng chứng cho sản phẩm,
        logo hay sự kiện thật, không dùng cho giao diện app (dùng mockup); có ảnh AI thì BẬT nhãn AI khi đăng
  kho   clip kho Pixabay/Pexels. -> CHỈ PHỤ, khi khớp đúng câu: không đứng giây 0, không đứng một mình trong câu, ≤ 1/3 thời lượng

Mọi ngưỡng ở đầu tệp này; check.py, run.py và tai_nguyen.py đều nhập từ đây.
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

TEN = {'that': 'ảnh/clip thật (Commons, ảnh chụp trang chính thức)', 'code': 'hình vẽ bằng code',
       'ai': 'ảnh AI Gemini (minh họa)', 'kho': 'clip kho (phụ)', '?': 'không rõ nguồn'}
CHINH = ('that', 'code', 'ai')           # hình chính (không phải clip kho)
BANG_CHUNG = ('that', 'code')            # làm được hình cho câu nêu dữ kiện
VE_KIEU = {                              # "ve" của mục code: chỉ những kiểu này, không giả giao diện thật, không vẽ người
    'so-do': 'sơ đồ, mũi tên, các bước nối nhau',
    'chu-chay': 'chữ chạy, chữ gõ dần, con số nhảy',
    'mo-phong': 'mô phỏng hiện tượng (sóng, hạt, dòng điện...)',
    'bieu-do': 'biểu đồ cột, đường, tỉ lệ',
}
KHO_NGUON = ('pixabay', 'pexels')
KHO_MAX = 1 / 3          # clip kho: tối đa 1/3 thời lượng (kịch bản) và 1/3 số hình (kế hoạch)
KE_HOACH_MIN = 15        # kế hoạch phải có ít nhất chừng này hình khác nhau (reel ~35 giây, khớp luật nhịp cắt)
KE_HOACH_NEN = 18
GEMINI_DIR = os.path.join('assets', 'gemini')      # ảnh tải từ app Gemini (Claude Code tạo qua Chrome) đặt vào đây, tên = khóa
GEMINI_EXT = ('.png', '.jpg', '.jpeg', '.webp')


def nguon_ds(m):
    n = m.get('nguon')
    return [n] if isinstance(n, str) else list(n or [])


def loai(m):
    """Loại hình của một mục tai-nguyen.json: that | code | ai | kho | ?"""
    ns = nguon_ds(m)
    if any(x in ('code', 'mockup') for x in ns):
        return 'code'
    if any(x in ('gemini', 'ai', 'cloudflare') for x in ns):
        return 'ai'
    if any(x in KHO_NGUON for x in ns):
        return 'kho'
    if 'commons' in ns or 'chup' in ns:
        return 'that'
    return '?'


def doc(topic):
    """Toàn bộ tai-nguyen.json ({} nếu chưa có)."""
    p = os.path.join(topic, 'tai-nguyen.json')
    if not os.path.exists(p):
        return {}
    with io.open(p, encoding='utf-8-sig') as f:
        return json.load(f)


def loai_khoa(topic):
    """{khóa: loại} từ tai-nguyen.json; khóa chỉ có trong credits.json (reel cũ) thì đoán từ nguồn đã ghi."""
    out = {}
    cf = os.path.join(topic, 'assets', 'credits.json')
    if os.path.exists(cf):
        with io.open(cf, encoding='utf-8-sig') as f:
            for k, c in json.load(f).items():
                src = (c.get('src') or '').lower()
                out[k] = ('ai' if c.get('ai') else 'code' if src.startswith('tự làm') else
                          'kho' if any(x in src for x in KHO_NGUON) else 'that' if ('commons' in src or 'ảnh chụp' in (c.get('lic') or '').lower()) else '?')
    for m in doc(topic).get('muc', []):
        out[m['key']] = loai(m)
    return out


def gemini_goc(topic, key):
    """Ảnh gốc tải từ app Gemini (assets/gemini/<khóa>.png|jpg|webp), hoặc ''."""
    for e in GEMINI_EXT:
        p = os.path.join(topic, GEMINI_DIR, key + e)
        if os.path.exists(p):
            return p
    return ''


def _canh_co(name):
    try:
        import mockup
        return name in mockup.SCENES
    except Exception:              # thiếu Pillow...: không kết luận được, coi như có
        return True


# ── kế hoạch hình (trước khi viết lời) ─────────────────────────────────────────────────────────────────────

def muc_rules(m):
    """Lỗi khai báo của một mục: [(HỎNG?, chi tiết)]."""
    k, lo, out = m.get('key', '?'), loai(m), []
    if lo == '?':
        out.append((True, '%s: "nguon" phải là "commons", "code", "ai", "gemini" hoặc clip kho ["pixabay"...]' % k))
    if lo == 'that' and 'chup' in nguon_ds(m):
        if not str(m.get('url', '')).startswith('https://') or not m.get('anh'):
            out.append((True, '%s: ảnh chụp trang công khai phải có "url" (https) và "anh" (tên tệp trong assets/chup/)' % k))
        if m.get('co_chu') is not False:
            # 18/12/2026 (chủ chốt): trang web, tài liệu chủ yếu là chữ không làm hình chính. Chỉ cho khung cắt vào ẢNH sản phẩm
            # của hãng, không có đoạn chữ nào trong khung; khai "co_chu": false để xác nhận đã xem khung.
            out.append((True, '%s: ảnh chụp trang chủ yếu là chữ không được làm hình chính (chủ chốt 18/12/2026): dùng clip kho, ảnh thật '
                              'của hãng về sản phẩm hoặc ảnh AI giống thật; nguồn kiểm chứng ghi ở research.md và chú thích, không đưa lên hình. '
                              'Khung cắt chỉ chứa ảnh sản phẩm, không có chữ thì khai "co_chu": false' % k))
    elif lo == 'that':
        if not str(m.get('file', '')).startswith('File:'):
            out.append((True, '%s: ảnh Commons phải chỉ đúng tệp ("file": "File:...") đã mở xem, không tìm theo từ khóa' % k))
    if lo == 'code':
        if m.get('ve') not in VE_KIEU:
            out.append((True, '%s: hình vẽ bằng code phải khai "ve": %s (không vẽ người, không giả giao diện thật)'
                        % (k, ' | '.join(VE_KIEU))))
        if not m.get('canh'):
            out.append((True, '%s: thiếu "canh" (tên cảnh trong doc/canh/*.py)' % k))
        elif not _canh_co(m['canh']):
            out.append((False, '%s: cảnh "%s" chưa có, cần viết vào doc/canh/<reel>.py trước khi dựng' % (k, m['canh'])))
    if lo == 'ai':
        if m.get('dong') or m.get('video'):
            if m.get('loai') != 'clip':
                out.append((True, '%s: ảnh AI chuyển động (có "dong" hoặc "video") phải khai "loai": "clip"' % k))
        elif m.get('loai') != 'anh':
            out.append((True, '%s: ảnh Gemini là ảnh tĩnh, "loai" phải là "anh" (hoặc thêm "dong" để dựng clip chuyển động)' % k))
        for f in ('prompt', 'minh_hoa'):
            if len(str(m.get(f, '')).split()) < 3:
                out.append((True, '%s: ảnh Gemini thiếu "%s" (%s)' % (
                    k, f, 'câu lệnh gõ vào app Gemini' if f == 'prompt' else 'ảnh minh họa cho ý gì')))
    if lo == 'kho' and len(str(m.get('can', '')).split()) < 3:
        out.append((True, '%s: clip kho phải ghi "can" (clip cho thấy đúng điều gì của câu nào)' % k))
    return out


# ── quy định AI hình và video (chủ ban hành 19/12/2026): chỉ nhắc LƯU Ý, không chặn ───────────────────────────
FLOW_MOI_NGAY = 90          # credit Google Flow tối đa mỗi ngày (chủ đặt 19/12/2026)
_THAT = ('photoreal', 'live-action', 'live action', 'real camera', 'real footage', 'real photo')


def quy_dinh_ai_rules(muc):
    """LƯU Ý theo references/quy-dinh-ai-hinh-video.md: mục AI phải ghi "tim_co_san", prompt phải nói rõ ảnh/quay thật,
    clip Flow ghi "credit_flow", tổng trong ngày không quá 90. Trả về list câu LƯU Ý (không có HỎNG)."""
    luu, tong, thieu_p, thieu_t, thieu_c = [], 0, [], [], []
    for m in muc:
        if loai(m) != 'ai':
            continue
        k, p = m.get('key', '?'), str(m.get('prompt', '')).lower()
        if not m.get('tim_co_san'):
            thieu_t.append(k)
        if not any(x in p for x in _THAT) or any(x in p for x in ('3d render', 'cartoon style', 'illustration style')):
            thieu_p.append(k)
        if m.get('loai') == 'clip':
            if 'credit_flow' not in m:
                thieu_c.append(k)
            elif not m.get('nguon_du_phong'):
                tong += float(m.get('credit_flow') or 0)
    if thieu_t:
        luu.append('mục AI chưa ghi "tim_co_san" (đã tìm hình có sẵn ở đâu, vì sao không dùng được; quy định AI 19/12/2026 mục 1.1-1.2): ' + ', '.join(thieu_t))
    if thieu_p:
        luu.append('prompt chưa nói rõ ảnh chụp thật, quay thật (photorealistic live-action, không 3D, không hoạt hình, không tranh vẽ; quy định AI 19/12/2026): ' + ', '.join(thieu_p))
    if thieu_c:
        luu.append('clip AI chưa ghi "credit_flow" (ước tính credit Google Flow, mục 2.1): ' + ', '.join(thieu_c))
    if tong > FLOW_MOI_NGAY:
        luu.append('tổng credit Google Flow dự kiến %.0f vượt trần %d mỗi ngày: phần vượt đặt "nguon_du_phong": "gemini-pro" '
                   'hoặc dùng hình có sẵn (quy định AI 19/12/2026, mục 2.2)' % (tong, FLOW_MOI_NGAY))
    return luu


def ke_hoach_rules(topic):
    """(hong, luu, tom_tat). Kiểm kế hoạch hình trong tai-nguyen.json, không cần mạng."""
    d = doc(topic)
    if not d:
        return ['thiếu tai-nguyen.json: lập kế hoạch hình từng câu TRƯỚC khi viết lời (SKILL.md mục "Chọn đề tài theo hình")'], [], ''
    hong, luu = [], []
    muc = {m['key']: m for m in d.get('muc', [])}
    for m in muc.values():
        for bad, s in muc_rules(m):
            (hong if bad else luu).append(s)
    luu += quy_dinh_ai_rules(list(muc.values()))
    cau = d.get('cau') or []
    if not cau:
        hong.append('tai-nguyen.json chưa có "cau": kế hoạch hình cho từng câu, lập TRƯỚC khi viết lời')
        return hong, luu, ''
    dung, minh_hoa = [], []
    for i, c in enumerate(cau, 1):
        ks = list(c.get('hinh') or [])
        if len(str(c.get('y', '')).split()) < 3:
            hong.append('câu %d: thiếu "y" (ý của câu, viết trước khi có lời)' % i)
        if not ks:
            hong.append('câu %d: chưa có hình nào' % i)
            continue
        miss = [k for k in ks if k not in muc]
        if miss:
            hong.append('câu %d: khóa %s không có trong "muc"' % (i, ', '.join(miss)))
        lo = [loai(muc[k]) for k in ks if k in muc]
        if lo and not any(x in CHINH for x in lo):
            hong.append('câu %d chỉ có clip kho: cần ít nhất một hình chính (Commons, vẽ bằng code hoặc ảnh Gemini)' % i)
        elif lo and not c.get('k') and not any(x in BANG_CHUNG for x in lo):
            minh_hoa.append(i)
        dung += ks
    if minh_hoa:
        luu.append('câu %s chỉ có ảnh AI/clip kho: đúng luật 18/12/2026 (hình chỉ minh họa, nguồn kiểm chứng ghi ở research.md); '
                   'người duyệt xem hình không được giả làm vật, sự kiện, giao diện thật' % ', '.join(map(str, minh_hoa)))
    if cau and cau[0].get('hinh') and cau[0]['hinh'][0] in muc and loai(muc[cau[0]['hinh'][0]]) == 'kho':
        hong.append('hình mở đầu (giây 0) là clip kho: giây 0 phải là chính vật hoặc chính hiện tượng của câu 1')
    khac = list(dict.fromkeys(k for k in dung if k in muc))
    n = len(khac)
    dem = {x: sum(1 for k in khac if loai(muc[k]) == x) for x in TEN}
    if n < KE_HOACH_MIN:
        hong.append('kế hoạch có %d hình khác nhau, cần ≥ %d (nên ~%d) cho reel ~35 giây' % (n, KE_HOACH_MIN, KE_HOACH_NEN))
    elif n < KE_HOACH_NEN:
        luu.append('kế hoạch có %d hình khác nhau, nên ~%d để đủ nhịp cắt 1,5–2 giây' % (n, KE_HOACH_NEN))
    if n and dem['kho'] > KHO_MAX * n:
        hong.append('clip kho %d / %d hình (tối đa 1/3): đề tài chưa đủ hình riêng của nó' % (dem['kho'], n))
    if n and not dem['that']:
        luu.append('không có ảnh thật nào từ Commons: kiểm lại xem đề tài có vật/người/sự kiện thật để cho xem không')
    if dem['code'] > 2:
        luu.append('hình vẽ bằng code %d hình: chỉ là đường cuối, tối đa 1–2 cảnh mỗi video (chủ chốt 17/12/2026 chiều); '
                   'ưu tiên ảnh chụp trang chính thức, clip kho, ảnh AI giống thật' % dem['code'])
    thua = [k for k in muc if k not in khac]
    if thua:
        luu.append('mục chưa dùng trong kế hoạch: ' + ', '.join(thua))
    tom = '%d câu, %d hình: %s' % (len(cau), n, ', '.join('%d %s' % (dem[x], TEN[x]) for x in TEN if dem[x]))
    return hong, luu, tom


# ── sau khi có kịch bản (check.py, run.py) ────────────────────────────────────────────────────────────────

def kich_ban_rules(topic, S):
    """(hong, luu, tom_tat) theo hình thật sự dùng trong script.py. Thời lượng ước như check.visuals()."""
    from check import visuals, sentences_full, research_hinh
    V = visuals(S)
    if not V:
        return [], [], ''
    hong, luu = [], []
    d = doc(topic)
    lk = loai_khoa(topic)
    if not d:
        hong.append('thiếu tai-nguyen.json: mọi hình của reel phải khai ở đó, kèm kế hoạch hình "cau"')
    else:
        thieu = sorted({v['key'] for v in V if v['key'] and v['key'] not in lk})
        if thieu:
            hong.append('hình dùng trong script.py mà chưa khai trong tai-nguyen.json: ' + ', '.join(thieu))

    def lo(v):
        if not v['key']:
            return 'code' if v['own'] else '?'
        return lk.get(v['key'], 'code' if v['own'] else '?')

    tot = sum(v['sec'] for v in V) or 1e-6
    t = {x: sum(v['sec'] for v in V if lo(v) == x) for x in TEN}
    if lo(V[0]) == 'kho':
        hong.append('giây 0 là clip kho (%s): mở bằng chính vật/hiện tượng của câu 1 (Commons hoặc hình vẽ bằng code)' % V[0]['key'])
    if t['kho'] > KHO_MAX * tot:
        hong.append('clip kho chiếm %.0f%% thời lượng (tối đa %.0f%%): clip kho chỉ là phần phụ'
                    % (100 * t['kho'] / tot, 100 * KHO_MAX))
    muc_tot = {}
    for m in d.get('muc', []):
        for bad, s in muc_rules(m):
            if bad:
                muc_tot.setdefault(s, None)
    hong += list(muc_tot)
    rows = []
    p = os.path.join(topic, 'research.md')
    if os.path.exists(p):
        with io.open(p, encoding='utf-8-sig') as f:
            rows = research_hinh(f.read())
    minh_hoa = []
    for i, _ in enumerate([x for x in sentences_full(S) if not x[2]], 1):
        ls = [lo(v) for v in V if v['sent'] == i]
        if not ls:
            continue
        if not any(x in CHINH for x in ls):
            hong.append('câu %d chỉ có clip kho: thêm hình chính (Commons, vẽ bằng code, ảnh Gemini) hoặc đổi câu' % i)
        elif not any(x in BANG_CHUNG for x in ls):
            lv = rows[i - 1][1] if i - 1 < len(rows) else '?'
            if lv != 'K':
                minh_hoa.append(i)
    if minh_hoa:
        luu.append('câu %s chỉ có ảnh AI/clip kho: hình chỉ minh họa (luật 18/12/2026), nguồn kiểm chứng đã ghi ở research.md; '
                   'hình không được giả làm vật, sự kiện, giao diện thật' % ', '.join(map(str, minh_hoa)))
    cau = d.get('cau') or []
    n_cau = len([x for x in sentences_full(S) if not x[2]])
    if cau and len(cau) != n_cau:
        luu.append('kế hoạch hình có %d câu, lời đọc có %d câu: cập nhật "cau" trong tai-nguyen.json' % (len(cau), n_cau))
    luu += quy_dinh_ai_rules(d.get('muc', []))
    tom = ', '.join('%s %.0f%%' % (TEN[x], 100 * t[x] / tot) for x in TEN if t[x])
    return hong, luu, tom


def co_anh_ai(topic, S=None):
    """Các khóa ảnh AI (Gemini) mà reel dùng. Có thì phải bật nhãn AI khi đăng."""
    lk = loai_khoa(topic)
    if S is None:
        return sorted(k for k, x in lk.items() if x == 'ai')
    from check import visuals
    return sorted({v['key'] for v in visuals(S) if v['key'] and lk.get(v['key']) == 'ai'})

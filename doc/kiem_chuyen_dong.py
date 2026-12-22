"""Kiểm chuyển động và chỗ nối hình của reel (đặt 21/12/2026 sau reel RAM bị chủ chê "dựt dựt").

Vì sao có tệp này: reel RAM (và trước đó reel Siri) bị giật, mà `check.py` và `fbcheck.py` chỉ đo độ sáng, kích thước, kiểu chữ,
không đo chuyển động theo từng khung. Nguyên nhân tìm ra (xem `video-ngan/references/dung-hinh.md` mục 4C):
  1. hai đoạn LIỀN NHAU của cùng một video gốc: khi chồng mờ đoạn cũ đứng ở khung cuối còn đoạn mới đã chạy (đứng rồi nhảy),
     và mỗi đoạn tự zoom 1,00 lên 1,04 rồi quay về 1,00 ở đoạn sau;
  2. khe (thời gian hình phải chiếu) dài hơn đoạn nguồn dùng được: engine giữ khung cuối (đứng hình);
  3. video nguồn có đoạn dùng được ngắn hơn tổng nhu cầu (bàn làm việc chỉ dùng được 0 đến 7 giây).
Hai nhóm kiểm:
  - TRƯỚC KHI THU GIỌNG (`rules_truoc_giong`): đoạn nguồn mỗi hình (tu đến den trong tai-nguyen.json) phải phủ hết khe ước; không hai
    hình dùng chồng cùng đoạn nguồn; hai hình kề nhau từ cùng một video gốc phải LIỀN NHAU và không zoom riêng (frm = to).
  - SAU KHI DỰNG (`check_motion`): khe thật từ timeline.json (đã có giọng) phải phủ hết bằng đoạn nguồn; quét từng khung của MP4:
    không đứng hình từ 0,25 giây, không "tụt rồi vọt" ở chỗ nối cùng video gốc.
"""
import ast
import glob
import io
import json
import os
import re
import subprocess

FREEZE_SEC = 0.25        # đứng hình từ mức này trở lên là HỎNG
FREEZE_LEVEL = 0.5       # độ chênh khung (0-255, ảnh 108x192, dải giữa khung) dưới mức này coi là gần đứng
FREEZE_RATIO = 3.0       # đoạn đứng phải thấp hơn ít nhất 3 lần so với phần chạy trước đó của cùng hình (hình quay chậm không bị bắt)
DIP_RATIO = 0.3          # chỗ nối cùng video: chênh khung tụt dưới 30% mức trước đó
NOI_LIEN = 0.15          # giây: đoạn sau bắt đầu trong khoảng này so với chỗ đoạn trước kết thúc thì coi là liền nhau
CHONG_MOI = 0.3          # giây chồng mờ của engine (RL_MO trong reel.js)
KHE_THIEU_HONG = 0.4     # ước trước giọng: đoạn nguồn ngắn hơn khe ước quá mức này là HỎNG
KHE_THIEU_LUU = 0.2


def _load(topic):
    p = os.path.join(topic, 'tai-nguyen.json')
    if not os.path.exists(p):
        return {}
    with io.open(p, encoding='utf-8-sig') as f:
        return json.load(f)


def cua_so(topic):
    """{khóa: (tệp nguồn, tu, den)} cho mọi mục có "video" trong tai-nguyen.json."""
    out = {}
    for m in _load(topic).get('muc', []):
        v = m.get('video') or {}
        if v.get('tep') and float(v.get('den', 0)) > float(v.get('tu', 0)):
            ds = [m['nguon']] if isinstance(m.get('nguon'), str) else list(m.get('nguon') or [])
            nguon = 'phu' if 'phu' in ds else 'flow' if 'flow' in ds else 'gemini'
            out[m['key']] = (nguon + '/' + v['tep'], float(v.get('tu', 0)), float(v['den']))
    return out


_DUR = {}


def thoi_luong_nguon(topic, ref):
    """Độ dài (giây) của video gốc 'gemini/xxx.mp4' hoặc 'flow/xxx.mp4'; None nếu không đo được."""
    path = os.path.join(topic, 'assets', *ref.split('/'))
    if path in _DUR:
        return _DUR[path]
    d = None
    if os.path.exists(path):
        try:
            from render import ff
            r = subprocess.run([ff('ffprobe'), '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                               capture_output=True, text=True)
            d = float(r.stdout.strip())
        except Exception:
            d = None
    _DUR[path] = d
    return d


# ── 1. Trước khi thu giọng ─────────────────────────────────────────────────────────────────────────────────────────

def rules_truoc_giong(topic, V, cuts_seq, da_co_giong=False):
    """V: visuals(S) của check.py (mỗi hình có key, sec ước). cuts_seq: danh sách cut theo thứ tự chiếu [dict(clip=..., frm=..., to=...)].
    da_co_giong: giọng đã thu thì khe ước không còn quyết định (khe thật do check_motion đo), nên thiếu khe ước chỉ nhắc.
    Trả về (hong, luu): danh sách (nhãn, chi tiết)."""
    win = cua_so(topic)
    hong, luu = [], []
    if not win:
        return hong, luu
    # (a) đoạn nguồn phủ hết khe ước
    ngan_h, ngan_l = [], []
    for v in V:
        k = v.get('key')
        if k in win:
            dai = win[k][2] - win[k][1]
            thieu = v['sec'] - dai
            if thieu > KHE_THIEU_HONG:
                ngan_h.append('%s: khe ước %.1f giây, đoạn nguồn %.1f giây (thiếu %.1f)' % (k, v['sec'], dai, thieu))
            elif thieu > KHE_THIEU_LUU:
                ngan_l.append('%s thiếu %.1f giây' % (k, thieu))
    if ngan_h and da_co_giong:
        luu.append(('đoạn nguồn ngắn hơn khe ƯỚC (giọng đã thu: khe thật do mục CHUYỂN ĐỘNG đo)', '; '.join(ngan_h)))
    elif ngan_h:
        hong.append(('đoạn nguồn mỗi hình phủ hết khe (thiếu thì engine giữ khung cuối = đứng hình)', '; '.join(ngan_h) +
                     '. Sửa: dời tu/den sang đoạn nguồn trống, đổi hình khác chen vào, hoặc tạo clip dài hơn TRƯỚC khi thu giọng'))
    if ngan_l:
        luu.append(('đoạn nguồn gần phủ hết khe ước (khe thật chỉ biết sau khi có giọng)', '; '.join(ngan_l)))
    # (b) hai hình dùng chồng đoạn nguồn (lặp lại cùng đoạn)
    theo = {}
    for k, (ref, tu, den) in win.items():
        theo.setdefault(ref, []).append((tu, den, k))
    chong = []
    for ref, ds in theo.items():
        ds.sort()
        for (t1, d1, k1), (t2, d2, k2) in zip(ds, ds[1:]):
            if t2 < d1 - 0.2:
                chong.append('%s (%.1f-%.1f) và %s (%.1f-%.1f) cùng %s' % (k1, t1, d1, k2, t2, d2, ref.split('/')[-1]))
    if chong:
        hong.append(('không hai hình dùng chồng cùng một đoạn của video gốc (người xem thấy cảnh lặp)', '; '.join(chong)))
    # (c) đoạn nguồn không vượt quá video gốc
    qua = []
    for k, (ref, tu, den) in win.items():
        d = thoi_luong_nguon(topic, ref)
        if d is not None and den > d + 0.05:
            qua.append('%s den=%.2f > video gốc %.2f giây' % (k, den, d))
    if qua:
        hong.append(('đoạn nguồn không vượt quá độ dài video gốc', '; '.join(qua)))
    # (d) hai hình kề nhau từ cùng một video gốc
    nhay, zoom = [], []
    seq = [c for c in cuts_seq if c.get('clip') in win]
    for a, b in zip(seq, seq[1:]):
        ra, rb = win[a['clip']], win[b['clip']]
        if ra[0] != rb[0]:
            continue
        if abs(rb[1] - ra[2]) <= NOI_LIEN:
            for c in (a, b):
                frm, to = c.get('frm'), c.get('to')
                if not (frm and to and list(frm) == list(to)):
                    zoom.append('%s' % c['clip'])
        else:
            nhay.append('%s (đến %.1f) rồi %s (từ %.1f) cùng %s' % (a['clip'], ra[2], b['clip'], rb[1], ra[0].split('/')[-1]))
    if nhay:
        hong.append(('hai hình kề nhau cùng video gốc phải LIỀN NHAU (nhảy cóc cùng một cảnh gây dựt)',
                     '; '.join(nhay) + '. Sửa: nối liền tu/den, hoặc chen một hình từ video khác vào giữa'))
    if zoom:
        hong.append(('hình liền kề cùng video gốc không zoom riêng (frm = to), nếu không zoom về 1,00 ở chỗ nối gây nhảy khung',
                     ', '.join(dict.fromkeys(zoom)) + ' (đặt frm=[0.5,0.5,1], to=[0.5,0.5,1])'))
    return hong, luu


# ── 2. Sau khi dựng (có giọng thật) ────────────────────────────────────────────────────────────────────────────────

def _py(x):
    return ast.literal_eval(x) if isinstance(x, str) else x


def danh_sach_cat(tl):
    """Chép đúng cách reel.js (rlList): [(khóa clip, from, to)] theo giây phim."""
    def norm(s):
        return re.sub(r'[.,:;?!]', '', str(s).lower())
    sents = []
    for it in tl['items']:
        if not it.get('beats'):
            continue
        words = _py(it.get('words') or [])
        base = it['start'] + it.get('vo_start', 0)
        out, cur = [], []
        for k, (a, b, w) in enumerate(words):
            cur.append((base + a, base + b, w))
            if re.search(r'[.?!]$', w) or k == len(words) - 1:
                out.append(cur)
                cur = []
        for i, b in enumerate(_py(it['beats'])):
            ws = out[min(i, len(out) - 1)] if out else []
            sents.append(dict(b=b, words=ws, frm=(ws[0][0] - 0.12) if (sents and ws) else 0.0))
    for i, s in enumerate(sents):
        s['to'] = sents[i + 1]['frm'] if i + 1 < len(sents) else tl['total']
    lst = []
    for s in sents:
        cuts = s['b'].get('cuts') or [s['b']]
        last = s['frm']
        for k, c in enumerate(cuts):
            frm = s['frm']
            if k:
                frm = float('nan')
                want = norm(c.get('at') or '').split()
                for i in range(len(s['words']) - len(want) + 1 if want else 0):
                    if all(norm(s['words'][i + j][2]) == want[j] for j in range(len(want))):
                        frm = s['words'][i][0] - 0.06
                        break
                if not (frm > last + 0.3 and frm < s['to'] - 0.3):
                    frm = s['frm'] + (s['to'] - s['frm']) * k / len(cuts)
                frm = max(frm, last + 0.3)
            last = frm
            lst.append([c.get('clip') or c.get('img'), frm, None, c])
    for i, x in enumerate(lst):
        x[2] = lst[i + 1][1] if i + 1 < len(lst) else tl['total']
    return lst


def khe_that(topic, tl):
    """Khe thật từng hình so với đoạn nguồn (cộng đuôi 0,3 giây nếu video gốc còn). Trả về (danh sách thiếu, tổng thiếu)."""
    win = cua_so(topic)
    thieu, tong = [], 0.0
    for k, f, t, _ in danh_sach_cat(tl):
        if k not in win:
            continue
        ref, tu, den = win[k]
        gioi = thoi_luong_nguon(topic, ref)
        dai = (min(den + CHONG_MOI, gioi) if gioi else den) - tu
        if (t - f) - dai > 0.0:
            tong += (t - f) - dai
        if (t - f) - dai > FREEZE_SEC:
            thieu.append('%s giây %.1f-%.1f: khe %.2f, nguồn %.2f (đứng %.2f)' % (k, f, t, t - f, dai, (t - f) - dai))
    return thieu, tong


def _doc_khung(work, vert):
    """Ma trận khung xám nhỏ (n, 192, 108) của MP4 đã dựng; không có MP4 thì lấy từ thư mục khung. None nếu không có gì."""
    import numpy as np
    W, H = 108, 192
    mp4 = sorted(glob.glob(os.path.join(work, '*-doc.mp4' if vert else '*.mp4')), key=os.path.getmtime)
    if mp4:
        from render import ff
        p = subprocess.Popen([ff('ffmpeg'), '-v', 'error', '-i', mp4[-1], '-vf', 'scale=%d:%d,format=gray' % (W, H),
                              '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
        data = p.stdout.read()
        n = len(data) // (W * H)
        if n > 2:
            return np.frombuffer(data, np.uint8)[:n * W * H].reshape(n, H, W).astype(np.int16), os.path.basename(mp4[-1])
    fr = sorted(glob.glob(os.path.join(work, 'frames' + ('-doc' if vert else ''), 'f_*.jpg')))
    if fr:
        from PIL import Image
        a = np.stack([np.asarray(Image.open(p).convert('L').resize((W, H)), dtype=np.int16) for p in fr])
        return a, 'khung hình'
    return None, ''


def khoa_ve_bang_code(topic):
    """Khóa hình vẽ bằng code (nguon code/mockup): có chỗ đứng yên theo thiết kế, không tính là đứng hình."""
    import nguon_hinh
    return {m['key'] for m in _load(topic).get('muc', []) if nguon_hinh.loai(m) == 'code'}


def quet_chuyen_dong(a, cat, fps=24, bo_qua=(), het=None):
    """a: (n, H, W) khung xám. cat: danh_sach_cat. Trả về (dung_hinh, tut_roi_vot): hai danh sách mô tả."""
    import numpy as np
    H = a.shape[1]
    mid = a[:, int(H * 0.30):int(H * 0.68), :]               # dải giữa khung: bỏ chữ to ở trên, phụ đề ở dưới
    d = np.abs(np.diff(mid, axis=0)).mean(axis=(1, 2))        # d[i] = chênh giữa khung i và i+1
    n = len(d)
    dung, tut = [], []
    for idx, (k, f, t, c) in enumerate(cat):
        if not c.get('clip') or k in bo_qua:
            continue                       # ảnh tĩnh (img) đứng yên là chủ ý (zoom/lia hoặc static), không phải đứng hình của clip
        i0, i1 = int((f + CHONG_MOI) * fps) + 1, min(n, int((t if het is None else min(t, het)) * fps))
        if i1 - i0 < 4:
            continue
        seg = d[i0:i1]
        # đứng hình: chuỗi khung chênh thấp, MÀ phần chạy trước đó của cùng hình cao gấp FREEZE_RATIO lần (hình quay chậm thì không bắt)
        j = 0
        while j < len(seg):
            if seg[j] < FREEZE_LEVEL:
                e = j
                while e < len(seg) and seg[e] < FREEZE_LEVEL:
                    e += 1
                dai = (e - j) / float(fps)
                truoc = seg[:j]
                if dai >= FREEZE_SEC and len(truoc) >= int(0.3 * fps) and \
                        float(np.median(truoc)) > FREEZE_RATIO * max(float(np.median(seg[j:e])), 0.05):
                    dung.append('%s: đứng %.2f giây từ giây %.1f' % (k, dai, (i0 + j) / float(fps)))
                j = e
            else:
                j += 1
        # tụt rồi vọt ở chỗ nối với hình liền trước cùng video gốc
        if idx and cat[idx - 1][0] != k and c.get('_cung_nguon'):
            nen = d[max(0, int((f - 0.8) * fps)):int((f - 0.1) * fps)]
            dau = d[int(f * fps):int((f + 0.45) * fps)]
            if len(nen) >= 6 and len(dau) >= 6 and np.median(nen) >= 1.0:
                m = int(np.argmin(dau))
                if dau[m] < DIP_RATIO * np.median(nen) and dau[m:].max() > 2.0 * max(dau[m], 0.2):
                    tut.append('%s giây %.2f: chênh khung tụt %.1f (mức trước %.1f) rồi vọt %.1f' %
                               (k, f, dau[m], np.median(nen), dau[m:].max()))
    return dung, tut


def check_motion(topic, work, vert, ck, warn):
    """Gọi từ check.main khi có thư mục làm việc (sau khi dựng). ck/warn là hàm báo của check.py."""
    print('\n== CHUYỂN ĐỘNG VÀ CHỖ NỐI HÌNH ==')
    tlp = os.path.join(work, 'timeline.json')
    if not os.path.exists(tlp):
        ck(False, 'có timeline.json để đo khe thật', tlp)
        return
    with io.open(tlp, encoding='utf-8') as f:
        tl = json.load(f)
    cfg = {}
    cp = os.path.join(work, 'cfg.json')
    if os.path.exists(cp):
        with io.open(cp, encoding='utf-8') as f:
            cfg = json.load(f)
    fps = cfg.get('fps', 24)
    cat = danh_sach_cat(tl)
    win = cua_so(topic)
    if win:
        thieu, tong = khe_that(topic, tl)
        ck(not thieu, 'khe thật được phủ hết bằng đoạn nguồn (khe = lời đọc thật đã thu)',
           ('tổng đứng ước %.2f giây' % tong) if not thieu else '; '.join(thieu))
    # đánh dấu cặp hình liền trước cùng video gốc
    for i in range(1, len(cat)):
        ka, kb = cat[i - 1][0], cat[i][0]
        if ka in win and kb in win and win[ka][0] == win[kb][0]:
            cat[i][3] = dict(cat[i][3], _cung_nguon=True)
    a, nguon = _doc_khung(work, vert)
    if a is None:
        ck(False, 'có MP4 hoặc khung hình đã dựng để quét chuyển động', work)
        return
    het = tl['total'] - cfg.get('the_cuoi_giay', 1.2) if cfg.get('the_cuoi') else None      # thẻ logo cuối phim đứng yên theo thiết kế
    dung, tut = quet_chuyen_dong(a, cat, fps, khoa_ve_bang_code(topic), het)
    ck(not dung, 'không đứng hình từ %.2f giây (quét từng khung của %s)' % (FREEZE_SEC, nguon), '; '.join(dung) or 'đạt')
    ck(not tut, 'chỗ nối cùng video gốc không tụt rồi vọt', '; '.join(tut) or 'đạt')


def _cli():
    """python kiem_chuyen_dong.py ../<chu-de> [thu-muc-lam-viec]: đo khe thật sau khi thu giọng, TRƯỚC khi dựng (miễn phí)."""
    import sys
    import tempfile
    sys.stdout.reconfigure(encoding='utf-8')
    topic = os.path.abspath(sys.argv[1])
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import docfilm
    _, _, conf = docfilm.load(topic)
    work = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(
        tempfile.gettempdir(), 'doc_' + (conf.get('slug') or os.path.basename(topic)))
    tlp = os.path.join(work, 'timeline.json')
    if not os.path.exists(tlp):
        raise SystemExit('chưa có %s: thu giọng (run.py --only audio) rồi chạy lại' % tlp)
    with io.open(tlp, encoding='utf-8') as f:
        tl = json.load(f)
    thieu, tong = khe_that(topic, tl)
    print('Khe thật so với đoạn nguồn (tổng đứng ước %.2f giây):' % tong)
    for c, f, t, _ in danh_sach_cat(tl):
        w = cua_so(topic).get(c)
        if w:
            print('  %-18s %6.2f-%6.2f  khe %.2f   nguồn %s %.2f-%.2f (%.2f)' % (c, f, t, t - f, w[0].split('/')[-1], w[1], w[2], w[2] - w[1]))
    for x in thieu:
        print('  THIẾU: ' + x)
    raise SystemExit(1 if thieu else 0)


if __name__ == '__main__':
    _cli()

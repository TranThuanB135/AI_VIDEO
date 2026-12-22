# -*- coding: utf-8 -*-
"""Bảng "hình có khớp lời không" (chủ chê 21/12/2026: "video chả thể hiện việc ăn khớp với nội dung gì cả").

Máy KHÔNG biết hình có nói đúng lời không; việc đó phải có mắt (người duyệt hình, một subagent riêng). Tệp này làm phần máy làm được:
  1. từng câu lời đọc -> từng hình (cut): khoảng giây phim, khóa clip, đoạn nguồn, những từ đọc trong khoảng đó;
  2. mỗi video nguồn dùng bao nhiêu giây trên tổng (chủ hỏi: "all video đã được dùng hết chưa");
  3. cắt khung hình THẬT từ MP4 đã dựng (giữa mỗi hình) và ghép bảng theo câu để người duyệt mở xem.
Người duyệt ghi khop-hinh.md (cạnh script.py) với dòng "Mã dựng: <mã>" và "Kết luận: ĐẠT" hoặc "Kết luận: SỬA", mỗi hình một dòng
ĐẠT/LỆCH kèm lý do; check.py (khi có thư mục làm việc) HỎNG nếu reel đặt conf(khop_hinh=True) mà tệp thiếu, mã lệch hoặc kết luận SỬA.

  python khop_hinh.py <chu-de> [thu-muc-lam-viec]      # ghi <chu-de>/khop-hinh-bang.md và <chu-de>/khop-hinh/*.jpg
  python khop_hinh.py <chu-de> --ma                    # chỉ in "mã dựng" hiện tại
"""
import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def ma_dung(topic):
    """Mã của kịch bản + dãy hình (khóa clip theo thứ tự): đổi lời hay đổi hình đều đổi mã, người duyệt phải xem lại."""
    import docfilm
    S, M, C = docfilm.load(os.path.abspath(topic))
    raw = []
    for s in S:
        raw.append([s.get('say', ''), s.get('show', '')])
        for b in (s.get('beats') or []):
            raw.append([(c.get('clip') or c.get('img') or '') for c in (b.get('cuts') or [b])])
    try:                                   # đồ họa phủ (số liệu, nhãn trên hình) cũng là nội dung hình: đổi là phải xem lại
        raw.append(json.load(io.open(os.path.join(os.path.abspath(topic), 'tai-nguyen.json'), encoding='utf-8')).get('phu') or [])
    except (OSError, ValueError):
        pass
    return hashlib.sha256(json.dumps(raw, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:10]


def doc_khop(topic):
    """(có tệp, mã trong tệp, kết luận 'ĐẠT'/'SỬA'/'')."""
    p = os.path.join(topic, 'khop-hinh.md')
    if not os.path.exists(p):
        return False, '', ''
    s = io.open(p, encoding='utf-8').read()
    m = re.search(r'^\s*Mã dựng:\s*([0-9a-f]{6,})', s, re.M)
    k = re.search(r'^\s*Kết luận:\s*(ĐẠT|SỬA)', s, re.M)
    return True, (m.group(1) if m else ''), (k.group(1) if k else '')


def _tu_noi(words, a, b):
    ws = [w for (x, y, w) in words if x >= a - 0.02 and x < b - 0.02]
    return ' '.join(ws)


def _gop(ws):
    ws = sorted(ws)
    gop, cur = 0.0, 0.0
    for a, b in ws:
        gop += max(0.0, b - max(a, cur))
        cur = max(cur, b)
    return gop


def dung_goc(topic):
    """{tên clip AI gốc: [(từ, đến), ...]}: đoạn dùng trực tiếp + đoạn làm nền cho đồ họa phủ ("phu" trong tai-nguyen.json)."""
    import kiem_chuyen_dong as kd
    topic = os.path.abspath(topic)
    d = json.load(io.open(os.path.join(topic, 'tai-nguyen.json'), encoding='utf-8'))
    used = {}
    muc = {m['key']: m for m in d.get('muc', [])}
    phu_keys = set()
    for sp in d.get('phu') or []:
        ks = [k for k in sp.get('cat', []) if k in muc]
        phu_keys.update(ks)
        if not ks:
            continue
        den = max(muc[k]['video']['den'] for k in ks)
        nen = sp['nen']
        cham = float(sp.get('cham') or 1.0)
        used.setdefault(nen['tep'], []).append((nen.get('tu', 0.0), min(10.0, nen.get('tu', 0.0) + den / cham + 0.4)))
    for k, m in muc.items():
        v = m.get('video')
        if k in phu_keys or not v or 'phu' in (m.get('nguon') if isinstance(m.get('nguon'), list) else [m.get('nguon')]):
            continue
        used.setdefault(v['tep'], []).append((v.get('tu', 0.0), v.get('den', 0.0)))
    return used


def bang_dung_goc(topic):
    out = []
    for tep, ws in sorted(dung_goc(topic).items()):
        g = _gop(ws)
        out.append('| %s | %.1f | 10.0 | %.1f | %s |' % (tep, g, 10.0 - g, ', '.join('%.1f–%.1f' % x for x in sorted(ws))))
    return out


def ma_ke_hoach(topic):
    """Mã của kế hoạch hình: lời (say/show), danh sách hình theo câu ("cau"), prompt và mô tả từng hình. Đổi là phải duyệt kế hoạch lại."""
    d = json.load(io.open(os.path.join(os.path.abspath(topic), 'tai-nguyen.json'), encoding='utf-8'))
    raw = [d.get('cau'), [[m['key'], m.get('prompt', ''), m.get('minh_hoa', '')] for m in d.get('muc', [])], d.get('phu') or []]
    import docfilm
    S, M, C = docfilm.load(os.path.abspath(topic))
    raw.append([[x.get('say', ''), x.get('show', '')] for x in S])
    return hashlib.sha256(json.dumps(raw, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:10]


def doc_ke_hoach(topic):
    """(có tệp, mã trong tệp, kết luận) của doi-chieu-truoc.md."""
    p = os.path.join(topic, 'doi-chieu-truoc.md')
    if not os.path.exists(p):
        return False, '', ''
    t = io.open(p, encoding='utf-8').read()
    m = re.search(r'^\s*Mã kế hoạch:\s*([0-9a-f]{6,})', t, re.M)
    k = re.search(r'^\s*Kết luận:\s*(ĐẠT|SỬA)', t, re.M)
    return True, (m.group(1) if m else ''), (k.group(1) if k else '')


# Chủ 22/12/2026 (sau ba clip chống nước phải tạo lại): mọi điều kiện về hình trong de-tai.md phải được viết thành chữ trong
# từng prompt liên quan TRƯỚC khi tạo clip; thiếu là không tạo. Máy lọc các điều kiện có chữ về hình, người duyệt kế hoạch ghi
# từng điều kiện vào doi-chieu-truoc.md, check.py chặn khi còn clip chưa tạo mà thiếu hay LỆCH.
DK_HINH = re.compile(r'hình|cảnh|clip|prompt|điện thoại|máy tính|khung đầu|nhân vật|logo|giao diện', re.I)


def dieu_kien_hinh(topic):
    """[(số, nội dung)] các điều kiện về hình trong mục "Điều kiện" của de-tai.md (dòng đánh số, trước "Kết luận đề tài")."""
    p = os.path.join(topic, 'de-tai.md')
    if not os.path.exists(p):
        return []
    out, trong = [], False
    for ln in io.open(p, encoding='utf-8').read().splitlines():
        s = ln.strip()
        if re.match(r'^\**\s*Điều kiện\b', s):
            trong = True
            continue
        if not trong:
            continue
        if s.startswith('Kết luận đề tài'):
            break
        m = re.match(r'^(\d+)\.\s+(.*)', s)
        if m and DK_HINH.search(m.group(2)):
            out.append((int(m.group(1)), m.group(2)))
    return out


def doc_dk_hinh(topic):
    """{số điều kiện: 'ĐẠT' | 'LỆCH' | 'KHÔNG ÁP DỤNG'} người duyệt ghi trong doi-chieu-truoc.md (dòng "Điều kiện N: ...")."""
    p = os.path.join(topic, 'doi-chieu-truoc.md')
    if not os.path.exists(p):
        return {}
    t = io.open(p, encoding='utf-8').read()
    return {int(n): kq.upper() for n, kq in re.findall(r'Điều kiện\s+(\d+)\**\s*[:：]\s*\**\s*(ĐẠT|LỆCH|KHÔNG ÁP DỤNG)', t, re.I)}


def ke_hoach(topic):
    """Ghi doi-chieu-truoc-bang.md: bảng kế hoạch từng câu (lời, cảnh, có nhân vật không, màn hình hiện gì) + mỗi clip gốc dự định dùng bao nhiêu giây.
    Người duyệt (subagent riêng) so từng dòng với lời đọc, ghi doi-chieu-truoc.md. Chạy TRƯỚC khi tạo clip mới."""
    topic = os.path.abspath(topic)
    d = json.load(io.open(os.path.join(topic, 'tai-nguyen.json'), encoding='utf-8'))
    muc = {m['key']: m for m in d.get('muc', [])}
    md = ['# Bảng kế hoạch hình theo câu (máy ghi, %s)' % os.path.basename(topic), '', 'Mã kế hoạch: %s' % ma_ke_hoach(topic), '',
          'Người duyệt so từng dòng: cảnh dự định có cho thấy ĐÚNG thứ câu đọc nói không; nhân vật chỉ khi câu nói về người dùng; điện thoại/máy tính đang dùng '
          'phải có nội dung màn hình hợp câu (chèn khi dựng); mỗi clip AI phải được dùng hết 10 giây (xem cuối bảng). Kết quả ghi vào doi-chieu-truoc.md.', '',
          '| Câu (lời đọc) | Hình | Cảnh dự định | Nhân vật | Màn hình / chữ trên hình |', '|---|---|---|---|---|']
    for c in d.get('cau', []):
        for k in c.get('hinh', []):
            m = muc.get(k, {})
            pr = m.get('prompt', '')
            ng = 'có' if re.search(r'recurring character|NHI \(|KHOA \(', pr) else 'không'
            if 'phu' in (m.get('nguon') if isinstance(m.get('nguon'), list) else [m.get('nguon')]):
                mh = 'đồ họa vẽ khi dựng (số, chữ, sơ đồ) chồng lên clip nền'
            else:
                mh = 'nội dung màn hình: xem prompt' if re.search(r'screen|màn hình', pr, re.I) else 'không có thiết bị đang dùng'
            md.append('| %s | %s | %s | %s | %s |' % (c['y'][:90].replace('|', '/'), k, (m.get('minh_hoa') or '')[:80], ng, mh))
    md += ['', '## Mỗi clip AI gốc dự định dùng bao nhiêu giây (phải đủ 10)', '', '| Clip gốc | Dùng (giây) | Tổng | Bỏ phí | Đoạn dùng |', '|---|---|---|---|---|']
    md += bang_dung_goc(topic)
    dk = dieu_kien_hinh(topic)
    if dk:
        md += ['', '## Điều kiện hình trong de-tai.md (phải viết thành chữ trong từng prompt liên quan)', '',
               'Người duyệt ghi vào doi-chieu-truoc.md mục "## Điều kiện hình của de-tai.md", mỗi điều kiện một dòng: '
               '`- Điều kiện N: ĐẠT|LỆCH|KHÔNG ÁP DỤNG, khóa prompt đã ghi hoặc lý do`. ĐẠT chỉ khi điều kiện được viết rõ trong prompt '
               'của MỌI hình liên quan (không suy ra từ "plain phone", từ ảnh mẫu hay từ trí nhớ). Thiếu ở một prompt là LỆCH, kết luận SỬA, chưa tạo clip. '
               'KHÔNG ÁP DỤNG chỉ cho điều kiện không thuộc prompt (lời đọc, chữ chèn khi dựng, việc giấy tờ), ghi lý do.', '']
        md += ['- Điều kiện %d: %s' % (n, t.replace('|', '/')) for n, t in dk]
    io.open(os.path.join(topic, 'doi-chieu-truoc-bang.md'), 'w', encoding='utf-8', newline='').write('\n'.join(md) + '\n')
    print('đã ghi', os.path.join(topic, 'doi-chieu-truoc-bang.md'))


def chay(topic, work=None):
    import kiem_chuyen_dong as kd
    import docfilm
    topic = os.path.abspath(topic)
    _, _, conf = docfilm.load(topic)
    if not work:
        work = os.path.join(tempfile.gettempdir(), 'doc_' + (conf.get('slug') or os.path.basename(topic)))
    tl = json.load(io.open(os.path.join(work, 'timeline.json'), encoding='utf-8'))
    win = kd.cua_so(topic)
    cat = kd.danh_sach_cat(tl)
    # từ đọc toàn phim theo giây phim
    words = []
    for it in tl['items']:
        if not it.get('beats'):
            continue
        base = it['start'] + it.get('vo_start', 0)
        for a, b, w in kd._py(it.get('words') or []):
            words.append((base + a, base + b, w))
    mp4s = sorted(glob.glob(os.path.join(work, '*-doc.mp4')), key=os.path.getmtime)
    mp4 = mp4s[-1] if mp4s else None
    from render import ff
    out_dir = os.path.join(topic, 'khop-hinh')
    os.makedirs(out_dir, exist_ok=True)
    for f in glob.glob(os.path.join(out_dir, '*.jpg')):
        os.remove(f)
    rows, used = [], {}
    for i, (k, f, t, c) in enumerate(cat):
        w = win.get(k)
        nguon = '%s %.2f–%.2f' % (w[0].split('/')[-1], w[1], w[2]) if w else ('code/ảnh' if k else '?')
        if w:
            used.setdefault(w[0].split('/')[-1], []).append((w[1], w[2]))
        say = _tu_noi(words, f, t)
        jpg = ''
        if mp4:
            mid = f + (t - f) * 0.5
            jpg = 'khop-hinh/%02d_%s.jpg' % (i + 1, k)
            subprocess.run([ff('ffmpeg'), '-v', 'error', '-y', '-ss', '%.3f' % mid, '-i', mp4, '-vf', 'scale=360:-1',
                            '-frames:v', '1', os.path.join(topic, jpg)])
        rows.append((i + 1, f, t, k, nguon, say, jpg))
    # bảng khung theo hình (một ảnh, mỗi ô có số thứ tự trùng cột # của bảng)
    try:
        from PIL import Image, ImageDraw
        ims = [(r[0], Image.open(os.path.join(topic, r[6]))) for r in rows if r[6]]
        if ims:
            cols = 8
            w0, h0 = ims[0][1].size
            sw, sh = w0 // 2, h0 // 2
            nrow = (len(ims) + cols - 1) // cols
            sheet = Image.new('RGB', (cols * sw, nrow * sh), (0, 0, 0))
            dr = ImageDraw.Draw(sheet)
            for j, (n, im) in enumerate(ims):
                sheet.paste(im.resize((sw, sh)), ((j % cols) * sw, (j // cols) * sh))
                dr.rectangle(((j % cols) * sw, (j // cols) * sh, (j % cols) * sw + 34, (j // cols) * sh + 24), fill=(0, 0, 0))
                dr.text(((j % cols) * sw + 6, (j // cols) * sh + 5), str(n), fill=(255, 255, 0))
            sheet.save(os.path.join(topic, 'khop-hinh', '_bang.jpg'), quality=88)
    except Exception as e:                                   # bảng ảnh chỉ để xem nhanh, không chặn
        print('không ghép được bảng ảnh:', e)
    md = ['# Bảng hình khớp lời (máy ghi, %s)' % os.path.basename(topic), '',
          'Mã dựng: %s' % ma_dung(topic), '',
          'Phần máy làm: dòng lời đọc theo từng hình, đoạn nguồn, ảnh giữa hình (thư mục khop-hinh/). KHÔNG phải kết luận: người duyệt hình '
          'phải mở từng ảnh, ghi ĐẠT/LỆCH từng hình vào khop-hinh.md.', '',
          '| # | Giây | Clip | Nguồn dùng | Lời đang đọc | Ảnh |', '|---|---|---|---|---|---|']
    for n, f, t, k, nguon, say, jpg in rows:
        md.append('| %d | %.1f–%.1f | %s | %s | %s | %s |' % (n, f, t, k, nguon, say, jpg))
    md += ['', '## Mỗi clip AI gốc dùng bao nhiêu giây (cả phần làm nền cho đồ họa phủ)', '',
           '| Clip gốc | Dùng (giây) | Tổng | Bỏ phí | Đoạn dùng |', '|---|---|---|---|---|']
    md += bang_dung_goc(topic)
    io.open(os.path.join(topic, 'khop-hinh-bang.md'), 'w', encoding='utf-8', newline='').write('\n'.join(md) + '\n')
    print('đã ghi %s (%d hình)' % (os.path.join(topic, 'khop-hinh-bang.md'), len(rows)))
    return rows, used


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if '--ma' in sys.argv:
        print(ma_dung(sys.argv[1]))
    elif '--ma-kh' in sys.argv:
        print(ma_ke_hoach(sys.argv[1]))
    elif '--ke-hoach' in sys.argv:
        ke_hoach(sys.argv[1])
    else:
        chay(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else None)

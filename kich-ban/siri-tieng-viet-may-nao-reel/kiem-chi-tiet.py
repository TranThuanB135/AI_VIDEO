# -*- coding: utf-8 -*-
"""Trích khung để AI kiểm chi tiết từng clip (chủ 19/12/2026: hình AI tổng thể ổn, chi tiết chưa giống thật).

Chạy trong thư mục reel (cần ffmpeg và Pillow):
    python kiem-chi-tiet.py                      # mọi khóa clip đã có assets/clips/<khoa>.mp4
    python kiem-chi-tiet.py aiv_dt_pro aiv_di_bo # chỉ các khóa này
    python kiem-chi-tiet.py --vung 0.15,0.35,0.85,0.70 aiv_dt_pro
        # phóng to vùng (x0,y0,x1,y1 là tỉ lệ 0-1 của khung) ở 3 khung đầu, giữa, cuối, rộng 720 điểm ảnh mỗi khung

Ra build/_kiem_<khoa>.jpg (3 khung đầu, giữa, cuối) hoặc build/_kiem_<khoa>_vung.jpg (vùng phóng to).
Người kiểm (Claude) mở ảnh, chọn vùng có tay, mặt, điện thoại, chữ rồi chấm theo bảng ở gemini-prompts.md mục D.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def frame(path, t, out):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-q:v', '2', out], check=True)


def three(path, tmp):
    d = duration(path)
    ts = [min(0.15, d / 4), d / 2, max(d - 0.15, d * 0.75)]
    outs = []
    for i, t in enumerate(ts):
        o = os.path.join(tmp, 'f%d.jpg' % i)
        frame(path, t, o)
        outs.append(o)
    return ts, [Image.open(o).convert('RGB') for o in outs]


def main(argv):
    vung = None
    if '--vung' in argv:
        i = argv.index('--vung')
        vung = [float(x) for x in argv[i + 1].split(',')]
        if len(vung) != 4:
            raise SystemExit('--vung cần x0,y0,x1,y1')
        argv = argv[:i] + argv[i + 2:]
    muc = json.load(open(os.path.join(HERE, 'tai-nguyen.json'), encoding='utf-8'))['muc']
    keys = argv or [m['key'] for m in muc if m.get('loai') == 'clip']
    build = os.path.join(HERE, 'build')
    os.makedirs(build, exist_ok=True)
    made, thieu = [], []
    for k in keys:
        p = os.path.join(HERE, 'assets', 'clips', k + '.mp4')
        if not os.path.exists(p):
            thieu.append(k)
            continue
        with tempfile.TemporaryDirectory() as tmp:
            ts, ims = three(p, tmp)
            if vung:
                W, H = ims[0].size
                box = (int(vung[0] * W), int(vung[1] * H), int(vung[2] * W), int(vung[3] * H))
                crops = [im.crop(box) for im in ims]
                w = 720
                crops = [c.resize((w, max(1, int(c.size[1] * w / c.size[0]))), Image.LANCZOS) for c in crops]
                sheet = Image.new('RGB', (w * 3 + 20, max(c.size[1] for c in crops)), (20, 20, 20))
                for j, c in enumerate(crops):
                    sheet.paste(c, (j * (w + 10), 0))
                out = os.path.join(build, '_kiem_%s_vung.jpg' % k)
            else:
                w, h = 540, 960
                sheet = Image.new('RGB', (w * 3 + 20, h), (20, 20, 20))
                for j, im in enumerate(ims):
                    sheet.paste(im.resize((w, h), Image.LANCZOS), (j * (w + 10), 0))
                out = os.path.join(build, '_kiem_%s.jpg' % k)
            sheet.save(out, quality=92)
            made.append((out, ts))
    for out, ts in made:
        print('đã ghi', out, '(khung ở giây %s)' % ', '.join('%.2f' % t for t in ts))
    if thieu:
        print('chưa có clip:', ', '.join(thieu))


if __name__ == '__main__':
    main(sys.argv[1:])

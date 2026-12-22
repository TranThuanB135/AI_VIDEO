# -*- coding: utf-8 -*-
"""
Hình AI minh họa, do Claude Code gọi (quy trình 17/12/2026, QUY-TRINH.md mục "Hình AI").

Dùng FLUX.1 [schnell] trên Cloudflare Workers AI: mỗi tài khoản có 10.000 neuron miễn phí mỗi ngày
(trang giá Cloudflare, đọc 17/12/2026). Một ảnh 4 bước tốn khoảng 60 neuron theo bảng giá (ước tính, chưa đo),
tức khoảng 150 ảnh mỗi ngày không mất tiền. Ảnh ra vuông, reel.js tự cắt khổ dọc và zoom.

  python hinh_ai.py ../<chu-de> <khoa> "<mô tả tiếng Anh>"        # tạo assets/<khoa>.jpg
  python hinh_ai.py ../<chu-de> <khoa> "<mô tả>" --seed 7 --steps 6
  python hinh_ai.py ../<chu-de> <khoa> "<mô tả>" --tranh           # ngoại lệ: kiểu tranh phẳng (mặc định là ảnh như thật)

LUẬT (chủ chốt 17/12/2026): chủ không quay gì, mọi hình tự tạo. Hình AI là nguồn chính cho minh họa, cảnh so sánh, cảnh
mở đầu (được dùng cả ở 3 giây đầu). KHÔNG làm bằng chứng cho sản phẩm hay sự kiện có thật (dùng hình chính thức), KHÔNG
dùng cho giao diện app từng bước (AI viết sai chữ: dùng mockup.py). Không để chữ trong hình AI: chữ do bộ dựng chèn.

LUẬT MỚI (chủ chốt 17/12/2026 chiều): mặc định hình AI phải GIỐNG ẢNH THẬT (photorealistic), không còn kiểu tranh phẳng.
Chỉ dùng cho CẢNH CHUNG (tay cầm điện thoại, người ngồi làm việc, phòng máy chủ, căn phòng...). Sản phẩm, sự kiện, người
có thật vẫn dùng ảnh chính thức của hãng hoặc báo chí; không bao giờ đưa hình AI như ảnh chụp của một vật thật. Không
tả logo, tên hãng, khuôn mặt người có thật trong mô tả.
Luật Meta (12/2026): hình AI giống ảnh thật phải bật nhãn "Thông tin về AI" khi đăng, thiếu nhãn thì bị hạn chế đề xuất
tới người chưa theo dõi (96–98% lượt xem của trang). Ảnh mặc định được đánh dấu trong_nhu_that; check.py, info.txt và
fbcheck.py nhắc BẬT nhãn. --tranh (kiểu tranh phẳng, không cần nhãn) chỉ là ngoại lệ. Mỗi ảnh tự ghi vào assets/credits.json với nhãn "AI" để người duyệt thấy.

Khóa: Keys/cloudflare.txt, hai dòng "Account: <account id>" và "Token: <API token chỉ có quyền Workers AI>".
Khóa không đưa vào git, không in ra. CHƯA chạy thử thật (máy chủ đám mây không có khóa): lần đầu chạy
trên máy chủ dự án, xem ảnh ra rồi mới dùng.
"""
import base64
import io
import json
import os
import sys
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')   # console Windows (cp1252) không in được tiếng Việt: lỗi sau khi ảnh đã lưu làm lệnh thoát mã 1

HERE = os.path.dirname(os.path.abspath(__file__))
KEYFILE = os.path.join(HERE, '..', 'Keys', 'cloudflare.txt')
MODEL = '@cf/black-forest-labs/flux-1-schnell'
KIEU_ANH_THAT = ', photorealistic photograph, natural lighting, realistic details, shallow depth of field, no text, no letters, no logos, no watermark'
KIEU_TRANH = ', flat 2D vector illustration, simple shapes, bold colors, clearly a drawing, not a photograph, no text, no letters'
LIC = 'AI: FLUX.1 [schnell] trên Cloudflare Workers AI (giấy phép mô hình Apache-2.0)'


def _keys():
    if not os.path.exists(KEYFILE):
        raise SystemExit('thiếu Keys/cloudflare.txt (dòng "Account: ..." và "Token: ...")')
    got = {}
    for line in io.open(KEYFILE, encoding='utf-8-sig'):
        name, _, val = line.partition(':')
        if val.strip():
            got[name.strip().lower()] = val.strip()
    if not got.get('account') or not got.get('token'):
        raise SystemExit('Keys/cloudflare.txt cần cả "Account:" và "Token:"')
    return got['account'], got['token']


def tao(prompt, steps=4, seed=None):
    account, token = _keys()
    body = {'prompt': prompt, 'steps': max(1, min(8, int(steps)))}
    if seed is not None:
        body['seed'] = int(seed)
    req = urllib.request.Request(
        'https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s' % (account, MODEL),
        data=json.dumps(body).encode('utf-8'), method='POST',
        headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        raise SystemExit('Cloudflare trả lỗi %s: %s' % (e.code, e.read()[:300].decode('utf-8', 'replace')))
    img = (d.get('result') or d).get('image')
    if not img:
        raise SystemExit('Cloudflare không trả ảnh: %s' % str(d.get('errors') or d)[:300])
    return base64.b64decode(img)


def main():
    a = sys.argv[1:]
    if len(a) < 3:
        raise SystemExit(__doc__)
    topic, key, prompt = a[0], a[1], a[2]
    steps = int(a[a.index('--steps') + 1]) if '--steps' in a else 4
    seed = int(a[a.index('--seed') + 1]) if '--seed' in a else None
    that = '--tranh' not in a                # mặc định ảnh như thật (cần nhãn AI khi đăng); --anh-that cũ vẫn chạy, giống mặc định
    prompt = prompt.rstrip(' .') + (KIEU_ANH_THAT if that else KIEU_TRANH)
    adir = os.path.join(os.path.abspath(topic), 'assets')
    os.makedirs(adir, exist_ok=True)
    out = os.path.join(adir, key + '.jpg')
    with open(out, 'wb') as f:
        f.write(tao(prompt, steps, seed))
    cf = os.path.join(adir, 'credits.json')
    creds = json.load(io.open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    creds[key] = dict(title=prompt, src='AI', lic=LIC, ai=True, trong_nhu_that=that, seed=seed, steps=steps,
                      note='hình AI cảnh chung, không phải ảnh thật của sản phẩm, sự kiện hay người có thật')
    io.open(cf, 'w', encoding='utf-8').write(json.dumps(creds, ensure_ascii=False, indent=1))
    print('đã tạo %s (%d byte). MỞ RA XEM trước khi dùng.' % (out, os.path.getsize(out)))


if __name__ == '__main__':
    main()

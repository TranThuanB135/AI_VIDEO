# -*- coding: utf-8 -*-
"""
Tạo ảnh minh họa bằng AI qua API, khổ dọc 9:16, cất cạnh ảnh Commons để dựng như thường.

  python tao_hinh.py <chu-de> <khoa> "mô tả ảnh bằng tiếng Anh"      # một ảnh
  python tao_hinh.py <chu-de> --file <chu-de>/hinh_ai.json            # nhiều ảnh: {"khoa": "mô tả", ...}
  python tao_hinh.py <chu-de> <khoa> "..." --nhap                     # bản nháp rẻ (Nano Banana 2 Lite, 1K)
  python tao_hinh.py <chu-de> <khoa> "..." --flux                     # dùng FLUX (Black Forest Labs) thay Gemini

Ra: <chu-de>/assets/<khoa>.jpg và một mục trong <chu-de>/assets/credits.json (ai: true).
Khóa nào đã có file thì bỏ qua, trừ khi thêm --lai.

Khóa API đặt trong biến môi trường, KHÔNG ghi vào code hay đẩy lên git:
  Windows (PowerShell, đặt một lần):  setx GEMINI_API_KEY "khóa-của-bạn"
                                       setx BFL_API_KEY "khóa-của-bạn"      (chỉ khi dùng --flux)
  rồi mở lại cửa sổ dòng lệnh.

Đổi model không cần sửa code:  GEMINI_IMAGE_MODEL, GEMINI_IMAGE_SIZE (1K | 2K | 4K), FLUX_ENDPOINT.

Lưu ý khi dựng:
- Đừng bắt AI viết chữ tiếng Việt trong ảnh; để engine chèn chữ (font Inter) cho chắc dấu.
- Ảnh Gemini có dấu nước SynthID ẩn. Khi đăng Facebook, bật nhãn "Nội dung AI" cho reel có ảnh AI.
"""
import base64
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request

from PIL import Image

GEMINI_URL = 'https://generativelanguage.googleapis.com/v1/models/%s:generateContent'
BFL_URL = 'https://api.bfl.ai/v1/%s'

# Nano Banana 2: rõ, theo mô tả tốt. Bản Lite rẻ bằng nửa nhưng chỉ ra cỡ 1K.
MODEL = os.environ.get('GEMINI_IMAGE_MODEL', 'gemini-3.1-flash-image')
SIZE = os.environ.get('GEMINI_IMAGE_SIZE', '2K')
DRAFT_MODEL = 'gemini-3.1-flash-lite-image'
FLUX_ENDPOINT = os.environ.get('FLUX_ENDPOINT', 'flux-2-pro')

STYLE = ('Vertical 9:16 illustration for a tech explainer reel. Clean, photorealistic or crisp 3D, '
         'dark background, strong single subject, no text, no letters, no logos, no watermark. ')


def post(url, body, headers, timeout=180):
    req = urllib.request.Request(url, data=json.dumps(body).encode('utf-8'),
                                 headers=dict(headers, **{'Content-Type': 'application/json'}))
    for attempt in range(3):
        try:
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:400]
            if e.code in (429, 500, 503) and attempt < 2:
                time.sleep(5 + attempt * 10)
                continue
            raise RuntimeError('HTTP %d: %s' % (e.code, msg))


def gemini(prompt, draft=False):
    key = os.environ.get('GEMINI_API_KEY')
    if not key:
        sys.exit('Chưa đặt GEMINI_API_KEY (xem đầu file).')
    model = DRAFT_MODEL if draft else MODEL
    size = '1K' if draft else SIZE
    body = {'contents': [{'parts': [{'text': STYLE + prompt}]}],
            'generationConfig': {'responseModalities': ['IMAGE'],
                                 'responseFormat': {'image': {'aspectRatio': '9:16', 'imageSize': size}}}}
    r = post(GEMINI_URL % model, body, {'x-goog-api-key': key})
    for cand in r.get('candidates', []):
        for part in cand.get('content', {}).get('parts', []):
            data = (part.get('inlineData') or part.get('inline_data') or {}).get('data')
            if data:
                return base64.b64decode(data), model
    raise RuntimeError('Gemini không trả ảnh (có thể bị bộ lọc an toàn chặn): %s' % json.dumps(r)[:400])


def flux(prompt):
    key = os.environ.get('BFL_API_KEY')
    if not key:
        sys.exit('Chưa đặt BFL_API_KEY (xem đầu file).')
    r = post(BFL_URL % FLUX_ENDPOINT, {'prompt': STYLE + prompt, 'width': 1088, 'height': 1920},
             {'x-key': key, 'accept': 'application/json'})
    poll = r.get('polling_url')
    if not poll:
        raise RuntimeError('FLUX không trả polling_url: %s' % json.dumps(r)[:300])
    for _ in range(120):
        time.sleep(1.5)
        req = urllib.request.Request(poll, headers={'x-key': key, 'accept': 'application/json'})
        s = json.load(urllib.request.urlopen(req, timeout=60))
        if s.get('status') == 'Ready':
            return urllib.request.urlopen(s['result']['sample'], timeout=120).read(), FLUX_ENDPOINT
        if s.get('status') not in ('Pending', 'Processing', 'Queued'):
            raise RuntimeError('FLUX dừng với trạng thái %s' % s.get('status'))
    raise RuntimeError('FLUX quá lâu chưa xong')


def make(topic, key, prompt, use_flux=False, draft=False, again=False):
    out = os.path.join(os.path.abspath(topic), 'assets')
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, key + '.jpg')
    if os.path.exists(path) and not again:
        print('bỏ qua %s (đã có, thêm --lai để làm lại)' % key)
        return
    raw, model = flux(prompt) if use_flux else gemini(prompt, draft)
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    im.save(path, quality=92)

    cf = os.path.join(out, 'credits.json')
    credits = json.load(open(cf, encoding='utf-8')) if os.path.exists(cf) else {}
    maker = 'Black Forest Labs FLUX' if use_flux else 'Google Gemini'
    credits[key] = dict(title='Ảnh minh họa AI: ' + key, lic='AI-generated', ai=True,
                        short='Ảnh minh họa tạo bằng AI (%s)' % maker, model=model,
                        prompt=prompt, w=im.width, h=im.height,
                        date=time.strftime('%Y-%m-%d'))
    json.dump(credits, open(cf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('xong %s  %dx%d  %s' % (key, im.width, im.height, model))


def main(argv):
    flags = [a for a in argv if a.startswith('--')]
    args = [a for a in argv if not a.startswith('--')]
    opts = dict(use_flux='--flux' in flags, draft='--nhap' in flags, again='--lai' in flags)
    if len(args) >= 2 and '--file' in flags:
        jobs = json.load(open(args[1], encoding='utf-8'))
        for k, p in jobs.items():
            try:
                make(args[0], k, p, **opts)
            except Exception as e:  # một ảnh hỏng không làm dừng cả lô
                print('LỖI %s: %s' % (k, e))
    elif len(args) == 3:
        make(args[0], args[1], args[2], **opts)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])

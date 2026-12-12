"""
Bản thử (prototype) dựng video có câu chuyện, 9:16, dài hơn 1 phút, từ dữ liệu giá thật của dealy.
Chuỗi: lời đọc (edge-tts, CHỈ ĐỂ THỬ) -> khung hình (PIL) -> FFmpeg ghép. Chưa dùng cho đăng thật.

  python make_story_video.py <thư-mục-làm-việc> <ảnh-sản-phẩm.png> [ảnh-khác.png ...]
Cần: FFmpeg (winget install Gyan.FFmpeg), pip install edge-tts pillow.
"""
import asyncio
import glob
import json
import os
import subprocess
import sys

import edge_tts
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
NAVY, NAVY2, ORANGE, WHITE, GREY = (15, 23, 42), (30, 41, 59), (249, 115, 22), (255, 255, 255), (203, 213, 225)
GREEN, RED = (34, 197, 94), (239, 68, 68)
FONT_DIR = os.path.join(os.path.dirname(__file__), 'fonts')
VOICE = 'vi-VN-HoaiMyNeural'


def find_ffmpeg():
    hits = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe'))
    return hits[0] if hits else 'ffmpeg'


FF = find_ffmpeg()
FP = FF.replace('ffmpeg.exe', 'ffprobe.exe')


def font(size, weight='SemiBold'):
    return ImageFont.truetype(os.path.join(FONT_DIR, f'Inter-{weight}.ttf'), size)


# --- Nội dung: mỗi dòng = một câu đọc + một khung hình. scene quyết định bố cục. Số liệu lấy từ trang sản phẩm dealy ngày 01/12/2026 ---
PRICES = [('FPT Shop', 4_990_000), ('CellphoneS', 5_490_000), ('VNSHOP', 5_490_000), ('Hoàng Hà Mobile', 5_990_000)]
LINES = [
    ('hook', 'Năm triệu đồng. Mua được chiếc điện thoại nào xem phim cả ngày mà không lo hết pin?', None),
    ('hook', 'Đây là câu hỏi của rất nhiều người. Hôm nay Dealy đi tìm câu trả lời bằng số liệu giá thật.', None),
    ('story', 'Giả sử bạn là người xem phim, lướt mạng gần như cả ngày.', None),
    ('story', 'Điện thoại cũ đã chai pin, đi đâu cũng phải mang theo sạc dự phòng.', None),
    ('story', 'Ngân sách chỉ khoảng năm triệu, mà lựa chọn thì nhiều đến rối mắt.', None),
    ('hero', 'Một cái tên đáng chú ý trong tầm giá này là Xiaomi Redmi Note 15, bản sáu gi-ga-bai ram, một trăm hai mươi tám gi-ga-bai bộ nhớ.', 'name'),
    ('hero', 'Màn hình AMOLED sáu phẩy bảy bảy inch, độ sáng tối đa ba nghìn hai trăm nít.', 'AMOLED 6,77 inch · 3.200 nits'),
    ('hero', 'Pin sáu nghìn mi-li-am-pe giờ, đúng thứ người hay xem phim cần.', 'Pin 6.000 mAh'),
    ('hero', 'Camera chính một trăm linh tám mê-ga-pích-xen.', 'Camera chính 108 MP'),
    ('flaw', 'Nhưng câu chuyện nào cũng có điều chưa hoàn hảo.', None),
    ('flaw', 'Máy chỉ có bốn G, không có năm G.', 'Chỉ hỗ trợ 4G'),
    ('flaw', 'Bộ nhớ một trăm hai mươi tám gi-ga-bai và ram sáu gi-ga-bai ở mức cơ bản. Nếu cần năm G hoặc bộ nhớ lớn hơn, nên nhìn sang máy khác.', 'RAM 6 GB · 128 GB: mức cơ bản'),
    ('price', 'Và đây là phần bất ngờ nhất: cùng một chiếc máy, nhưng mỗi nơi một giá.', 'all'),
    ('price', 'Hôm nay, ngày một tháng mười hai, FPT Shop đang bán bốn triệu chín trăm chín mươi nghìn đồng.', 0),
    ('price', 'CellphoneS và VNSHOP là năm triệu bốn trăm chín mươi nghìn.', 1),
    ('price', 'Còn Hoàng Hà Mobile là năm triệu chín trăm chín mươi nghìn đồng.', 3),
    ('price', 'Chênh nhau đến một triệu đồng cho cùng một sản phẩm.', 'diff'),
    ('cta', 'Giá thay đổi liên tục, nên hãy kiểm tra lại trên sàn trước khi mua.', None),
    ('cta', 'Bảng giá cập nhật nằm trên dealy chấm com chấm vi en. Link ở bình luận đầu tiên.', None),
    ('cta', 'Video do AI tạo từ dữ liệu giá của Dealy, có chứa liên kết tiếp thị.', None),
]
CAPTIONS = {  # chữ hiện trên màn hình (ngắn hơn lời đọc, có số viết bằng chữ số)
    0: '5 triệu đồng.\nMua được chiếc điện thoại nào xem phim cả ngày không lo hết pin?',
    1: 'Dealy đi tìm câu trả lời\nbằng số liệu giá thật',
    2: 'Giả sử bạn xem phim,\nlướt mạng gần như cả ngày',
    3: 'Pin điện thoại cũ đã chai,\nđi đâu cũng mang sạc dự phòng',
    4: 'Ngân sách khoảng 5 triệu,\nlựa chọn thì nhiều đến rối mắt',
    5: 'Xiaomi Redmi Note 15\n6 GB RAM · 128 GB',
    6: 'Màn hình AMOLED 6,77 inch\nsáng tối đa 3.200 nits',
    7: 'Pin 6.000 mAh,\nđúng thứ người xem phim cần',
    8: 'Camera chính 108 MP',
    9: 'Nhưng chuyện nào\ncũng có điều chưa hoàn hảo',
    10: 'Chỉ có 4G,\nkhông có 5G',
    11: 'RAM 6 GB, bộ nhớ 128 GB: mức cơ bản.\nCần 5G hoặc bộ nhớ lớn hơn:\nnên nhìn sang máy khác',
    12: 'Cùng một chiếc máy,\nmỗi nơi một giá',
    13: 'FPT Shop\n4.990.000đ',
    14: 'CellphoneS và VNSHOP\n5.490.000đ',
    15: 'Hoàng Hà Mobile\n5.990.000đ',
    16: 'Chênh nhau 1.000.000đ\ncho cùng một sản phẩm',
    17: 'Giá thay đổi liên tục:\nkiểm tra lại trên sàn trước khi mua',
    18: 'Bảng giá cập nhật:\ndealy.com.vn',
    19: 'Cảm ơn bạn đã xem\ndealy.com.vn',
}


def money(v):
    return f'{v:,}'.replace(',', '.') + 'đ'


def wrap_center(d, text, fnt, cx, y, fill, line_gap=14, max_w=940):
    out = []
    for raw in text.split('\n'):
        words, cur = raw.split(' '), ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=fnt) <= max_w:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
    for ln in out:
        d.text((cx - d.textlength(ln, font=fnt) / 2, y), ln, font=fnt, fill=fill)
        y += fnt.size + line_gap
    return y


def fit_square(img, size, crop=None):
    im = Image.open(img).convert('RGB')
    if crop:
        im = im.crop(crop)
    im.thumbnail((size, size), Image.LANCZOS)
    return im


def frame(i, scene, extra, imgs, progress):
    im = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(im)
    # nền chuyển sắc nhẹ
    for y in range(0, H, 6):
        t = y / H
        d.rectangle([0, y, W, y + 6], fill=tuple(int(NAVY[k] * (1 - t) + NAVY2[k] * t) for k in range(3)))
    d.rectangle([0, 0, W, 10], fill=(51, 65, 85)); d.rectangle([0, 0, int(W * progress), 10], fill=ORANGE)
    d.text((54, 54), 'dealy', font=font(54, 'ExtraBold'), fill=WHITE)
    d.text((54 + d.textlength('deal', font=font(54, 'ExtraBold')), 54), 'y', font=font(54, 'ExtraBold'), fill=ORANGE)
    cap = CAPTIONS[i]
    # ảnh sản phẩm thật: chỉ lấy mặt lưng máy (cắt hẳn phần có hình người trong ảnh quảng cáo của hãng), đặt trên thẻ trắng bo góc
    BACK = (172, 70, 553, 1130)

    def card(imgpath, height, cy):
        p = Image.open(imgpath).convert('RGB').crop(BACK)
        p = p.resize((int(p.width * height / p.height), height), Image.LANCZOS)
        pad = 36
        cw, ch = p.width + 2 * pad, p.height + 2 * pad
        x0 = (W - cw) // 2
        d.rounded_rectangle([x0, cy, x0 + cw, cy + ch], 48, fill=WHITE)
        im.paste(p, (x0 + pad, cy + pad))
    if scene in ('hook', 'story'):
        card(imgs[0], 840, 190)
        wrap_center(d, cap, font(66, 'ExtraBold'), W // 2, 1270, WHITE)
    elif scene == 'hero':
        card(imgs[1 % len(imgs)], 820, 190)
        y = wrap_center(d, cap, font(60, 'ExtraBold'), W // 2, 1240, WHITE)
    elif scene == 'flaw':
        card(imgs[2 % len(imgs)], 640, 190)
        d.rounded_rectangle([60, 1000, W - 60, 1700], 44, fill=(69, 26, 3), outline=RED, width=6)
        d.text((W // 2 - d.textlength('Điểm cần cân nhắc', font=font(44, 'SemiBold')) / 2, 1040), 'Điểm cần cân nhắc', font=font(44, 'SemiBold'), fill=(254, 202, 202))
        wrap_center(d, cap, font(64, 'ExtraBold'), W // 2, 1160, WHITE)
    elif scene == 'price':
        d.text((W // 2 - d.textlength('Giá hôm nay · 01/12/2026', font=font(46, 'SemiBold')) / 2, 190), 'Giá hôm nay · 01/12/2026', font=font(46, 'SemiBold'), fill=GREY)
        d.text((W // 2 - d.textlength('Xiaomi Redmi Note 15 6GB/128GB', font=font(52, 'ExtraBold')) / 2, 260), 'Xiaomi Redmi Note 15 6GB/128GB', font=font(52, 'ExtraBold'), fill=WHITE)
        lo, hi = PRICES[0][1], PRICES[-1][1]
        y = 420
        for idx, (name, price) in enumerate(PRICES):
            active = extra in ('all', 'diff') or extra == idx or (extra == 1 and idx == 2)
            bar_w = int(price / hi * (W - 120))   # chiều dài tỉ lệ thật với giá, tính từ 0, để không phóng đại chênh lệch
            col = GREEN if idx == 0 else (ORANGE if active else (71, 85, 105))
            if extra not in ('all', 'diff') and not active:
                col = (51, 65, 85)
            d.rounded_rectangle([60, y, 60 + bar_w, y + 170], 36, fill=col)
            d.text((96, y + 18), name, font=font(46, 'SemiBold'), fill=WHITE)
            d.text((96, y + 88), money(price), font=font(62, 'ExtraBold'), fill=WHITE)
            y += 210
        if extra == 'diff':
            d.rounded_rectangle([60, 1330, W - 60, 1560], 44, fill=ORANGE)
            wrap_center(d, 'Chênh nhau 1.000.000đ\ncho cùng một sản phẩm', font(64, 'ExtraBold'), W // 2, 1370, WHITE)
        else:
            wrap_center(d, cap.replace('\n', ' · ') if extra == 'all' else cap, font(60, 'ExtraBold'), W // 2, 1360, WHITE)
    elif scene == 'cta':
        card(imgs[3 % len(imgs)], 700, 190)
        wrap_center(d, cap, font(64, 'ExtraBold'), W // 2, 1060, WHITE)
        if i == len(LINES) - 1:
            d.rounded_rectangle([60, 1500, W - 60, 1660], 44, fill=NAVY2, outline=ORANGE, width=5)
            wrap_center(d, 'Nội dung do AI tạo · có liên kết tiếp thị', font(46, 'SemiBold'), W // 2, 1550, WHITE)
        else:
            d.rounded_rectangle([200, 1560, W - 200, 1700], 60, fill=ORANGE)
            d.text((W // 2 - d.textlength('dealy.com.vn', font=font(64, 'ExtraBold')) / 2, 1580), 'dealy.com.vn', font=font(64, 'ExtraBold'), fill=WHITE)
    return im


async def tts(text, path):
    # edge-tts là đường không chính thức của Microsoft nên hay trả "không có âm thanh" ngẫu nhiên: thử lại có giãn cách
    for attempt in range(8):
        try:
            await edge_tts.Communicate(text, VOICE, rate='+4%').save(path)
            if os.path.getsize(path) > 2000:
                return
        except edge_tts.exceptions.NoAudioReceived:
            pass
        await asyncio.sleep(1.5 + attempt)
    raise RuntimeError('Không lấy được giọng đọc cho: ' + text[:40])


def dur(path):
    return float(subprocess.check_output([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode().strip())


def main(work, imgs):
    os.makedirs(work, exist_ok=True)
    segs, total = [], 0.0
    durs = []
    for i, (scene, text, extra) in enumerate(LINES):
        mp3 = os.path.join(work, f'a{i:02d}.mp3')
        asyncio.run(tts(text, mp3))
        durs.append(dur(mp3) + 0.45)
    total = sum(durs)
    t = 0.0
    for i, (scene, text, extra) in enumerate(LINES):
        png = os.path.join(work, f'f{i:02d}.png')
        frame(i, scene, extra, imgs, t / total).save(png)
        t += durs[i]
        seg = os.path.join(work, f's{i:02d}.mp4')
        subprocess.check_call([FF, '-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-i', png, '-i', os.path.join(work, f'a{i:02d}.mp3'),
                               '-t', f'{durs[i]:.3f}', '-vf', 'fade=t=in:st=0:d=0.2,format=yuv420p', '-af', 'apad', '-shortest',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-ac', '2', seg])
        segs.append(seg)
    lst = os.path.join(work, 'list.txt')
    open(lst, 'w', encoding='utf-8').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
    out = os.path.join(work, 'redmi-note-15-cau-chuyen.mp4')
    subprocess.check_call([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out])
    print('xong', out, f'{total:.1f} giây', f'{os.path.getsize(out) / 1e6:.1f} MB')
    json.dump({'durations': durs, 'lines': [l[1] for l in LINES]}, open(os.path.join(work, 'meta.json'), 'w', encoding='utf-8'), ensure_ascii=False)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1], sys.argv[2:])

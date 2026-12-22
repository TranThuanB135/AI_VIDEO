# -*- coding: utf-8 -*-
"""
Khung chung cho phim tài liệu. Mỗi chủ đề chỉ cần một thư mục có `script.py` gọi các hàm ở đây.

    from docfilm import conf, media, card, sc, outro
    conf(title='...', sub='...', era=(1400, 2045), marks=[...])
    media({'c1_abc': ['từ khóa tìm trên Commons', 'File:Tên chính xác.jpg']})
    card('title', 0, 'lời đọc...', title='...', kicker='...', sub='...', era='...', media=[...])
    sc(1, 'GIAI ĐOẠN 1 · ...', '1874', 'Tên hiện vật', 'chú thích', 'lời đọc...',
       ['dữ kiện 1', 'dữ kiện 2'], ['khoa_anh'], year_pos=1874)
    outro('lời đọc kêu gọi...', title='Bạn nghĩ sao?', sub='...')

Video ngắn (10-140 giây) thì khai conf(kind='short') rồi dùng shot() thay cho sc():

    conf(kind='short', title='...', era=(2026, 2026))
    shot('lời đọc...', fx='teardown')

Quy ước quan trọng:
  say  = chuỗi cho GIỌNG ĐỌC — số phải viết bằng chữ ("một nghìn tám trăm") để máy đọc đúng.
  show = chuỗi hiện làm PHỤ ĐỀ — số viết bằng chữ số. Bỏ trống thì lấy luôn `say`.
  media = danh sách khóa ảnh; mỗi cảnh nên có 2 ảnh để có chuyển cảnh mờ chồng.
  year_pos = vị trí trên thanh thời gian lịch sử (nằm trong khoảng `era`).
"""
import importlib.util
import os
import re
import sys

S = []
MEDIA = {}
CONF = dict(
    title='PHIM TÀI LIỆU',
    slug='',                       # tên file xuất ra; để trống thì lấy tên thư mục
    sub='',
    era=(1900, 2030),              # khoảng năm của thanh thời gian
    marks=[],                      # các mốc năm in trên thanh thời gian
    # Giọng chủ dự án đã chọn: "Cừu Ngộ Đạo" qua 11max (TỐN CREDIT).
    # edge-tts (miễn phí) CHỈ khi chủ dự án yêu cầu rõ: đặt voice='vi-VN-NamMinhNeural'
    # kèm giong_mien_phi=True, thiếu cờ này thì check.py và run.py chặn lại.
    voice='11max:minimax:4a8dd237-7f2d-4419-a48a-cfd6bfd1f914',
    giong_mien_phi=False,          # True = chủ dự án đã yêu cầu dùng edge-tts thay 11max
    rate='+16%',                   # nhịp edge-tts; với 11max chỉ dùng để ước lượng thời lượng
    tts_model='speech-2.8-hd',     # chỉ dùng cho 11max
    tts_speed=1.0,                 # nhịp đọc 11max (1.0 = bình thường); `rate` không có tác dụng với 11max
    fps=24,
    # 'film'  = phim tài liệu dài: có HUD, thanh thời gian, nhãn hiện vật, khối dữ kiện.
    # 'short' = video ngắn (10-140 giây): ẩn hết những thứ trên, chỉ còn hình động toàn khung + phụ đề.
    kind='film',
    brand='',                      # tên hiển thị ở thẻ cuối
    site='',                       # địa chỉ web ở thẻ cuối
    logo='',                       # tên file logo trong assets/ (svg hoặc png), để trống thì không hiện
    # Thẻ cuối: tối đa 3 dòng chữ. Mặc định để trống (chủ chốt 17/12/2026: không kết bằng câu hỏi mở,
    # không xin bình luận). Dòng nào thêm vào phải hợp với kiểu kết `ket` bên dưới.
    cta=[],
    follow='THEO DÕI KÊNH',        # chữ trên nút theo dõi
    min_width=900,                 # ảnh nhỏ hơn thế này thì loại khi tải
    # ── Chỉ cho video ngắn (kind='short'), check.py và run.py chặn nếu thiếu ──
    # Vì sao đề tài này đáng làm: ít nhất một khóa, mỗi khóa một câu.
    #   sai = người xem đang làm sai gì với máy của họ; tin = tin tức tuần này nhắc tới;
    #   vn  = chuyện đang xảy ra ở Việt Nam.
    # Âm thanh tự tạo chèn vào lời đọc (19/12/2026, reel modem): [{'tep': 'modem_ngan.wav' (trong assets/am_thanh/),
    #   'sau_cau': 1 (chèn ngay sau câu thứ 1 của lời đọc, dấu ngắt <#x#> chừa chỗ) HOẶC 'tu': 'nhau,' (từ hiện đầu tiên khớp),
    #   'tre': 0.1 (giây dời), 'vol': 1.0}]
    am_thanh=[],
    topic_why={},
    hook_q='',                     # câu hỏi của người xem mà video trả lời (nói bằng lời người xem)
    answer_at=0,                   # ĐÃ BỎ 17/12/2026 (không còn kiểm), giữ để reel cũ chạy được
    hook_kind='',                  # ĐÃ BỎ 17/12/2026 (không còn kiểm), giữ để reel cũ chạy được
    # 3 giây đầu (13/12/2026): vì sao người xem dừng lướt. 'dang-xay-ra' việc đang diễn ra chưa biết kết cục,
    # 'chuyen-cua-ban' chuyện của chính người xem / sợ thiệt, 'canh-la' cảnh lạ trước mắt,
    # 'doan' người xem được đoán hoặc tự xếp hạng, 'loi-ich' thấy lợi ích ngay trong 3 giây.
    mo_dau='',
    mo_dau_canh='',                # người xem THẤY gì ở giây 0, ~1,5 và tới giây 3 (tả bằng lời)
    # Luật payoff 2 giây đầu (16/12/2026): kết quả hoặc hình đáng xem nhất của video phải hiện trong 2 giây đầu,
    # không để dành tới cuối. Tả bằng lời: hình/kết quả nào, hiện ở giây mấy.
    payoff_2s='',
    cho_thu=False,                 # ĐÃ BỎ 17/12/2026 (luật mời thử rồi bình luận), giữ để reel cũ chạy được
    # ── Quy trình 17/12/2026 (video-ngan/SKILL.md, skill duyet-kich-ban) ──
    # Kiểu kết, chọn theo tình huống, KHÔNG kết bằng câu hỏi mở:
    #   'chot' nhắc lại kết luận bằng một câu; 'luu' video mẹo/hướng dẫn: mời lưu video lại để làm theo;
    #   'viec' một việc người xem làm được ngay; 'hen' hẹn gặp lại hoặc hẹn phần sau (chỉ khi phần sau có thật).
    ket='',
    # Thẻ cuối chuẩn (21/12/2026, chủ: reel kết mà không có câu chào tạm biệt "hẹn gặp lại"): câu cuối của outro() là lời chào kết
    # (xem video-ngan/references/kich-ban-ngan.md mục "Kết chuẩn"), và khoảng lặng cuối phim hiện thẻ logo Dealy kèm một dòng chữ.
    the_cuoi=True,                 # bật thẻ logo cuối phim (chỉ video ngắn kiểu beat)
    the_cuoi_chu='Hẹn gặp lại',    # dòng chữ trên thẻ
    the_cuoi_giay=1.2,             # thẻ chiếm bấy nhiêu giây cuối phim (đúng khoảng lặng sau lời đọc, build_audio.py)
    phat_am=None,                  # 21/12/2026: viết lại chữ viết tắt (AI, IDC, năm G...) thành cách đọc trước khi gửi 11max (phat_am.json). None = tự: bật nếu reel chưa thu câu nào, tắt nếu đã có bản đọc (tránh đổi băm, thu lại tốn credit)
    khop_hinh=None,                # 21/12/2026: True = check.py (có thư mục dựng) bắt buộc khop-hinh.md: người duyệt hình xem từng khung giữa mỗi hình, ghi ĐẠT/LỆCH từng câu, mã dựng khớp, kết luận ĐẠT. Dùng cho reel có số liệu, bản đồ, vệ tinh
)

# Cảm xúc giọng của MiniMax speech-2.8 (gửi qua 11max trong voice_settings.emotion). `whisper` không có ở 2.8.
# CHƯA thử trên 11max: lần đầu dùng thì thử một câu ngắn (có chủ duyệt credit) xem 11max có chuyển tiếp không.
GIONG_CAM = ('happy', 'sad', 'angry', 'fearful', 'disgusted', 'surprised', 'calm', 'fluent')
PAUSE = re.compile(r'\s*<#\d+(?:\.\d{1,2})?#>\s*')


def bo_ngat(text):
    """Bỏ dấu ngắt giọng <#0.4#> khỏi chữ hiện (phụ đề). Dấu ngắt chỉ dành cho lời đọc."""
    return PAUSE.sub(' ', text or '').strip()



def conf(**kw):
    unknown = [k for k in kw if k not in CONF]
    if unknown:
        raise KeyError('khóa cấu hình lạ: ' + ', '.join(unknown))
    CONF.update(kw)


def media(d):
    """Khóa ảnh -> danh sách cách tìm. Chuỗi bắt đầu bằng 'File:' là tên file chính xác trên Commons."""
    MEDIA.update(d)


def card(kind, ch, say, title='', kicker='', sub='', era='', media=None, year_pos=None, show=None, cam=''):
    """Thẻ toàn màn hình: kind = 'title' (mở đầu) | 'chapter' (thẻ chương) | 'outro' (kêu gọi)."""
    S.append(dict(type=kind, ch=ch, say=say, show=show or bo_ngat(say), title=title, kicker=kicker, cam=cam,
                  sub=sub, era=era, media=media or [],
                  year_pos=year_pos if year_pos is not None else CONF['era'][0],
                  chlabel=''))   # load() điền 'GIAI ĐOẠN x / tổng'


def sc(ch, chlabel, year, name, note, say, facts, media, year_pos, show=None, fx=''):
    """Một cảnh: ảnh toàn khung + nhãn hiện vật + khối dữ kiện + phụ đề.
    fx='rgmix': hình động hai chấm đỏ và lục chồng lên nhau ra vàng, chạy ở nửa sau cảnh."""
    S.append(dict(type='scene', ch=ch, chlabel=chlabel, year=year, name=name, note=note,
                  say=say, show=show or say, facts=facts, media=media, year_pos=year_pos, fx=fx))


def _beat_media(beats):
    keys = [k for b in beats for k in [b.get('img')] + b.get('imgs', []) +
            [r.get('img') for r in b.get('rows', [])] + [c.get('img') for c in b.get('cuts', [])] if k]
    return list(dict.fromkeys(keys))


def _beat_clips(beats):
    """Khóa đoạn video (assets/clips/<khóa>.mp4) dùng trong beat hoặc trong cuts của beat."""
    keys = [k for b in beats for k in [b.get('clip')] + [c.get('clip') for c in b.get('cuts', [])] if k]
    return list(dict.fromkeys(keys))


def shot(say, fx='', media=None, show=None, year_pos=None, beats=None, cam=''):
    """Một cảnh của VIDEO NGẮN — dùng với conf(kind='short').

    Khác `sc()`: không có nhãn hiện vật, không khối dữ kiện, không nhãn giai đoạn.
    Hình do `fx` vẽ toàn khung bằng canvas (xem player.js), nên không cần ảnh tư liệu.

    beats = dạng NÊN DÙNG: ảnh thật + hoạt hình + chữ HTML (reel.js), mỗi câu một beat.
            Nguồn của mỗi hình khai trong tai-nguyen.json (17/12/2026, chọn đề tài theo hình, xem nguon_hinh.py):
            ảnh Commons, hình vẽ bằng code (sơ đồ, chữ chạy, mô phỏng, biểu đồ), hình AI (minh họa, không làm bằng chứng),
            clip kho chỉ phụ. `own=True` chỉ còn cho cảnh scene.js tự vẽ không có khóa hình.
            Beat có `archive=True` là ảnh tư liệu phủ kín khung, bắt buộc ở câu nhắc chuyện cũ.
            Beat có `shots=n` khi scene.js tự cắt n cảnh trong câu đó (check.py chia thời lượng cho n).
            Beat có `cuts=[...]` để CẮT NHIỀU HÌNH TRONG MỘT CÂU (luật 13/12: 1,5–2 giây một hình).
              Mỗi cut là dict có đúng một trong hai:
                clip='khoa'  đoạn video assets/clips/khoa.mp4 (render.py tự tách khung bằng FFmpeg)
                img='khoa'   ảnh tĩnh assets/khoa.jpg, luôn có zoom/lia (frm/to), tối đa 1,5 giây
              và tùy chọn: at='cụm từ' (cut bắt đầu khi đọc tới cụm này; cut đầu luôn bắt đầu cùng câu),
              ss=giây (bỏ qua đoạn đầu của clip), own=True (hình tự quay/tự làm), archive=True,
              frm/to (khung nhìn), static=True (hình đứng yên hẳn, tối đa 3 giây).
              Chữ của beat (head/kick/label) đứng suốt câu, không nhảy lại ở mỗi cut.
            Beat cũng nhận clip='khoa' thay cho img khi cả câu chỉ một đoạn video.
            Beat đầu: từ 19/12/2026 ĐƯỢC có `head` (chữ to ngắn, một dòng, tối đa 4 tiếng) chứa kết quả hay con số, hiện từ giây 0 cho người tắt tiếng
            (trước đó, luật 13/12/2026: beat đầu không có head/kick/label). Khung đầu vẫn nên là hành động có chuyển động.

    Giọng (17/12/2026): trong `say` được chèn dấu ngắt <#0.4#> (giây, 0.01–99.99, không đặt hai dấu liền nhau);
    phụ đề tự bỏ dấu này. `cam=` là cảm xúc của cả mục (xem GIONG_CAM); muốn đổi cảm xúc giữa bài thì tách
    thành nhiều shot(). Ghi chú giọng từng câu nằm ở kich-ban.md (skill duyet-kich-ban).
    """
    if beats:
        fx, media = 'reel', _beat_media(beats)
    S.append(dict(type='scene', ch=0, chlabel='', year='', name='', note='',
                  say=say, show=show or bo_ngat(say), facts=[], media=media or [], fx=fx, cam=cam,
                  year_pos=year_pos if year_pos is not None else CONF['era'][0]))
    if beats:
        S[-1]['beats'] = beats
        S[-1]['clips'] = _beat_clips(beats)


def outro(say, title=None, kicker='CẢM ƠN BẠN ĐÃ XEM', sub='', media=None, show=None, beats=None, cam=''):
    """Thẻ cuối. Kết theo kiểu conf(ket=...), KHÔNG hỏi người xem hay xin bình luận (check.py chặn).
    Video ngắn mặc định không có chữ tiêu đề trên thẻ cuối (trước 17/12/2026 mặc định là "Bạn nghĩ sao?").
    Nội dung nút và dòng chữ lấy từ conf(cta=..., follow=...)."""
    if title is None:
        title = '' if CONF.get('kind') == 'short' else 'Cảm ơn bạn đã xem'
    card('outro', 0, say, title=title, kicker=kicker, sub=sub, era=CONF.get('site', ''),
         media=_beat_media(beats) if beats else media, year_pos=CONF['era'][1], show=show, cam=cam)
    if beats:
        S[-1].update(beats=beats, fx='reel', clips=_beat_clips(beats))


def load(topic):
    """Nạp script.py của một chủ đề. Trả về (S, MEDIA, CONF) đã điền."""
    S.clear(); MEDIA.clear()
    path = os.path.join(os.path.abspath(topic), 'script.py')
    if not os.path.exists(path):
        raise SystemExit('không thấy %s' % path)
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    spec = importlib.util.spec_from_file_location('topic_script', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not S:
        raise SystemExit('%s không tạo cảnh nào' % path)
    total = max(x.get('ch') or 0 for x in S)          # số giai đoạn tùy phim, không cố định
    for x in S:
        if x['type'] in ('title', 'chapter', 'outro') and x.get('ch'):
            x['chlabel'] = 'GIAI ĐOẠN %s / %s' % (x['ch'], total)
    return S, MEDIA, CONF


def assets_dir(topic):
    return os.path.join(os.path.abspath(topic), 'assets')


def words(S):
    return sum(len(x['say'].split()) for x in S)

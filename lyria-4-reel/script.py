# -*- coding: utf-8 -*-
"""Video ngắn: "Google ra mắt Lyria 4, mô hình nhạc AI vạch sẵn bố cục bài hát trước khi tạo từng nốt" (khoảng 60 giây, dọc 9:16).

Viết 16/12/2026 theo tiêu đề A (chủ chọn). HÌNH: toàn bộ là video và đồ họa CHÍNH THỨC của Google DeepMind
(trang blog.google và deepmind.google/models/lyria, 15/12/2026): phim giới thiệu có người thật làm nhạc, video demo chức năng,
ba tập hướng dẫn Flow Music (màn hình thật của sản phẩm), đồ họa Song Plan. Không Pixabay, không hình vẽ, không logo tự dựng.
  - không ghi nguồn trên video và trong title.txt; hồ sơ nguồn ở assets/credits.json và research.md;
  - không hỏi người xem, kết bằng câu chốt.
Đáp án (kế hoạch có mốc thời gian nên chỉnh riêng được từng đoạn) ở câu 7 (9 câu). 1 con số (tên Lyria 4, độ dài viết bằng chữ), 0 mốc năm.
Nguồn từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Google ra mắt Lyria 4, mô hình nhạc AI vạch sẵn bố cục bài hát trước khi tạo từng nốt',
     slug='lyria-4',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Ngày 15/12/2026 Google ra mắt Lyria 4, mô hình nhạc mới của DeepMind: lập kế hoạch bài hát có mốc thời gian '
                'trước khi tạo âm thanh, cho chỉnh riêng từng đoạn, nhạc cụ, lời, và gắn dấu SynthID vào mọi bài (blog Google).',
     },
     hook_kind='ban',
     hook_q='AI làm nhạc sai một chỗ thì sao, và Lyria 4 khác ở đâu?',
     answer_at=7,
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: ba người làm nhạc thật đang xúm quanh một laptop, một người chỉ tay vào màn hình; '
                 'giây ~1,8: sóng âm hiện trên màn hình; '
                 'giây ~3: tay cầm dùi gõ vào chũm chọe.')

SAY = ('Bạn nhờ AI làm nhạc, sai một chỗ là làm lại. '
       'Google nói các mô hình nhạc AI đầu tiên làm đúng vậy, và Lyria bốn thay đổi chuyện đó. '
       'Trước nốt nhạc đầu tiên, Lyria lập sẵn một bản kế hoạch cho bài hát từ bốn mươi lăm giây tới năm phút. '
       'Bản kế hoạch chia bài thành các đoạn, từ dạo đầu tới đoạn kết, kèm tốc độ nhịp, nhạc cụ và lời của từng đoạn. '
       'Bạn đưa vào được cả đoạn ghi âm của mình, như nhịp trống hay một đoạn guitar, để nó dựng bản phối quanh đó. '
       'Nó đổi cả bài sang thể loại khác, như Island Pop sang R&B, mà giữ giai điệu và giọng hát. '
       'Việc sửa gắn với bản kế hoạch có mốc thời gian, nên bạn chỉnh riêng được một đoạn, một nhạc cụ hay lời, phần còn lại giữ nguyên. '
       'Nó mở ở Google Flow Music, còn app Gemini mới mở sớm cho thuê bao Google AI Ultra đủ điều kiện. '
       'Mỗi bài tạo ra hoặc sửa đều gắn dấu SynthID mà tai người không nhận ra, và Gemini kiểm tra được dấu này trên ảnh, video lẫn âm thanh. ')

SHOW = ('Bạn nhờ AI làm nhạc, sai một chỗ là làm lại. '
        'Google nói các mô hình nhạc AI đầu tiên làm đúng vậy, và Lyria 4 thay đổi chuyện đó. '
        'Trước nốt nhạc đầu tiên, Lyria lập sẵn một bản kế hoạch cho bài hát từ bốn mươi lăm giây tới năm phút. '
        'Bản kế hoạch chia bài thành các đoạn, từ dạo đầu tới đoạn kết, kèm tốc độ nhịp, nhạc cụ và lời của từng đoạn. '
        'Bạn đưa vào được cả đoạn ghi âm của mình, như nhịp trống hay một đoạn guitar, để nó dựng bản phối quanh đó. '
        'Nó đổi cả bài sang thể loại khác, như Island Pop sang R&B, mà giữ giai điệu và giọng hát. '
        'Việc sửa gắn với bản kế hoạch có mốc thời gian, nên bạn chỉnh riêng được một đoạn, một nhạc cụ hay lời, phần còn lại giữ nguyên. '
        'Nó mở ở Google Flow Music, còn app Gemini mới mở sớm cho thuê bao Google AI Ultra đủ điều kiện. '
        'Mỗi bài tạo ra hoặc sửa đều gắn dấu SynthID mà tai người không nhận ra, và Gemini kiểm tra được dấu này trên ảnh, video lẫn âm thanh. ')

# Mỗi cut là hình CHỨNG MINH đúng điều câu đang nói (bảng "Hình chứng minh điều gì" trong research.md).
# ly_hero_* = phim giới thiệu chính thức; ly_ui_* = màn hình Flow Music trong tập hướng dẫn chính thức; ly_flow* và ly_songplan = ảnh/đồ họa chính thức.
shot(SAY, show=SHOW,
     year_pos=None,
     beats=[
         dict(k='mo', cuts=[dict(clip='ly_hero_a', nguoi=True),
                            dict(clip='ly_prompt', at='làm nhạc'),
                            dict(clip='ly_hero_b', at='sai một chỗ')]),
         dict(k='google', cuts=[dict(clip='ly_remix'),
                                dict(clip='ly_header', at='Lyria')]),
         dict(k='nhac', cuts=[dict(clip='ly_hero_e'),
                              dict(clip='ly_ui_wave', at='lập sẵn'),
                              dict(clip='ly_ext', at='từ bốn mươi lăm'),
                              dict(clip='ly_ref_b', at='năm phút')]),
         dict(k='chia', cuts=[dict(clip='ly_inp_a'),
                              dict(clip='ly_inp_b', at='từ dạo đầu'),
                              dict(img='ly_songplan', at='tốc độ nhịp'),
                              dict(clip='ly_stemlist', at='nhạc cụ'),
                              dict(clip='ly_ui_lyrics', at='và lời')]),
         dict(k='ghiam', cuts=[dict(clip='ly_hum'),
                               dict(clip='ly_instr', at='như nhịp trống'),
                               dict(clip='ly_ui_prompt', at='để nó dựng'),
                               dict(clip='ly_ref_c', at='quanh đó')]),
         dict(k='theloai', cuts=[dict(clip='ly_gen_c'),
                                 dict(clip='ly_gen_a', at='như Island Pop'),
                                 dict(clip='ly_gen_b', at='sang R&B')]),
         dict(k='dapan', cuts=[dict(clip='ly_inp_c'),
                               dict(clip='ly_ui_drums', at='một đoạn'),
                               dict(img='ly_flowstems', at='một nhạc cụ'),
                               dict(clip='ly_lyr', at='hay lời'),
                               dict(clip='ly_stem_b', at='phần còn lại')]),
         dict(k='mo_o', cuts=[dict(clip='ly_ppl_wide'),
                              dict(img='ly_flowlogo', at='Google Flow Music'),
                              dict(clip='ly_hero_d', at='còn app Gemini'),
                              dict(clip='ly_ppl_ep2', at='Google AI Ultra')]),
         dict(k='synthid', cuts=[dict(clip='ly_ref_a'),
                                 dict(clip='ly_sid', at='và Gemini')]),
     ])

outro('Nhạc AI giờ có dàn ý trước, và có dấu để kiểm tra sau.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='ly_stem_a')])

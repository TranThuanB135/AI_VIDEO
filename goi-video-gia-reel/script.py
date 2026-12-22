# -*- coding: utf-8 -*-
"""Video ngắn: "Thấy mặt người thân trong cuộc gọi video chưa phải là bằng chứng" (khoảng 34 giây, dọc 9:16).

Bản 1 (13/12/2026), lô 6 reel theo luật 3 giây đầu (SKILL.md):
  - mo_dau='chuyen-cua-ban': người xem là người được "mẹ" gọi video nhờ chuyển tiền;
  - giây 0 là người thật đang nghe cuộc gọi video (clip Pixabay), giây ~1,2 màn hình cuộc gọi đến từ "Mẹ"
    (vẽ lại, không người), giây ~2,2 người thật lo lắng nhìn điện thoại: 3 hình trong 3 giây đầu.
Ăn theo: short VTV "Nữ nhà báo mất hơn 160 triệu trước kịch bản lừa đảo giả mạo người thân"
(531 nghìn lượt xem trong 4 ngày khi xem 13/12/2026) và cảnh báo của công an đầu tháng 12/2026.
20 hình, không lặp, không ảnh tĩnh. mk_* vẽ lại (doc/canh/goi_video_gia.py), st_* clip người thật Pixabay.
Đáp án (kẻ gian chiếm tài khoản, làm mặt và giọng giả) ở câu 6, ~54% lời đọc. 1 con số (24 giây).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Thấy mặt người thân trong cuộc gọi video chưa phải là bằng chứng',
     slug='goi-video-gia',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người tin cuộc gọi video vì thấy đúng mặt, đúng giọng người thân; công an nói '
                '"thấy mặt chưa phải là bằng chứng" (CafeF 9/12/2026).',
         'tin': 'Đầu tháng 12/2026 công an nhiều địa phương chặn các vụ lừa qua cuộc gọi video Zalo, '
                'cảnh báo kẻ gian chiếm tài khoản rồi làm mặt, giọng giả để gọi cho người quen (CafeF 9/12/2026).',
         'vn': 'Vụ ở Hà Tĩnh (1/12), Hưng Yên (4/12), Hà Nội; short VTV về nữ nhà báo mất hơn 160 triệu '
               'đạt 531 nghìn lượt xem trong 4 ngày (YouTube, xem 13/12/2026).',
     },
     hook_kind='ban',
     hook_q='Đúng mặt, đúng giọng người thân rồi, cuộc gọi đó sao lại là giả được?',
     answer_at=6,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: người thật cầm điện thoại đang nghe cuộc gọi video; '
                 'giây ~1,2: màn hình cuộc gọi video đến từ "Mẹ", vòng sáng nhấp nháy; '
                 'giây ~2,2: người thật nhìn điện thoại, vẻ lo lắng.')

SAY = ('Mẹ bạn gọi video Zalo, giọng gấp, nhờ chuyển tiền ngay. '
       'Đúng khuôn mặt, đúng giọng, bạn chuyển luôn. '
       'Cuộc gọi tắt rất nhanh, khuôn mặt hơi đơ, miệng không khớp lời. '
       'Một cuộc gọi như vậy được phân tích chỉ dài khoảng hai mươi bốn giây. '
       'Đầu tháng này, công an nhiều nơi vừa cảnh báo đúng chiêu này. '
       'Kẻ gian chiếm Zalo của người thân, rồi dùng ảnh, video, giọng nói đăng công khai để làm mặt giả. '
       'Tắt máy, gọi lại số điện thoại thường của mẹ, hoặc hỏi một chuyện chỉ hai người biết. '
       'Khuôn mặt thì làm giả được, chuyện nhà mình thì không.')

SHOW = ('Mẹ bạn gọi video Zalo, giọng gấp, nhờ chuyển tiền ngay. '
        'Đúng khuôn mặt, đúng giọng, bạn chuyển luôn. '
        'Cuộc gọi tắt rất nhanh, khuôn mặt hơi đơ, miệng không khớp lời. '
        'Một cuộc gọi như vậy được phân tích chỉ dài khoảng 24 giây. '
        'Đầu tháng này, công an nhiều nơi vừa cảnh báo đúng chiêu này. '
        'Kẻ gian chiếm Zalo của người thân, rồi dùng ảnh, video, giọng nói đăng công khai để làm mặt giả. '
        'Tắt máy, gọi lại số điện thoại thường của mẹ, hoặc hỏi một chuyện chỉ hai người biết. '
        'Khuôn mặt thì làm giả được, chuyện nhà mình thì không.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_nghe_goi_video', nguoi=True, cx=0.44),      # giây 0: người thật, không chữ
                            dict(clip='mk_cuoc_goi_den', own=True, at='video'),
                            dict(clip='st_lo_lang', at='nhờ', cx=0.66)]),
         dict(k='chuyen', cuts=[dict(clip='mk_chuyen_nhanh', own=True),
                                dict(clip='st_bam_chuyen', at='bạn chuyển', cx=0.8)]),
         dict(k='dau', cuts=[dict(clip='st_goi_video_giat', cx=0.74),
                             dict(clip='mk_khong_khop', own=True, at='miệng')]),
         dict(k='giay', cuts=[dict(clip='mk_dong_ho', own=True),
                              dict(clip='st_dat_may_xuong', at='chỉ dài')]),
         dict(k='ca', cuts=[dict(clip='mk_canh_bao', own=True),
                            dict(clip='st_doc_tin', at='cảnh báo', ss=1.5, cx=0.75)]),
         dict(k='gia', head='[[Mặt giả]]',
              cuts=[dict(clip='mk_chiem_tk', own=True),
                    dict(clip='mk_ghep_mat', own=True, at='dùng ảnh'),
                    dict(clip='st_luot_anh', at='đăng công khai', cx=0.45)]),
         dict(k='lam', cuts=[dict(clip='mk_tat_may', own=True),
                             dict(clip='mk_goi_lai', own=True, at='gọi lại'),
                             dict(clip='st_hai_me_con', at='hoặc hỏi')]),
         dict(k='ket', cuts=[dict(clip='mk_cau_rieng', own=True),
                             dict(clip='st_goi_video_cuoi', at='chuyện nhà', cx=0.52)]),
     ])

outro('Nhà bạn đã có câu hỏi riêng chưa?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_cau_rieng', own=True, head='Câu hỏi [[riêng]]?')])

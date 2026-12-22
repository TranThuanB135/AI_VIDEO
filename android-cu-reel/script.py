# -*- coding: utf-8 -*-
"""Video ngắn: "Máy còn chạy Android 12 trở xuống: vẫn ngon nhưng không còn trong bản tin bảo mật" (khoảng 33 giây).

Bản 1 (13/12/2026), lô reel theo luật 3 giây đầu (SKILL.md):
  - mo_dau='doan': câu 1 rủ người xem đoán máy mình đang chạy Android mấy;
  - giây 0 là người thật cầm điện thoại Android (clip Pixabay), giây ~1,2 ô số phiên bản quay như máy xổ số
    (vẽ lại), giây ~2,4 người thật nhìn màn hình: 3 hình trong 3 giây đầu.
mk_* vẽ lại (doc/canh/android_cu.py, không logo Google/Android), st_* clip người thật Pixabay.
Đáp án (Android 12 không còn trong bản tin bảo mật từ tháng 4/2025) ở câu 6. 2 con số (12 hai lần), không mốc năm.
Không nói gì về Android 13 năm 2026 (chưa có nguồn).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Máy còn chạy Android 12 trở xuống: vẫn ngon nhưng không còn trong bản tin bảo mật',
     slug='android-cu',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người nghĩ máy còn chạy tốt là còn an toàn; từ bản tin tháng 4/2025 Google bỏ Android 12 và 12L '
                'khỏi bản tin bảo mật hằng tháng (9to5Google 15/4/2025).',
         'vn': 'Ở Việt Nam nhiều người dùng điện thoại Android đời cũ, máy cho lại người thân lớn tuổi.',
     },
     hook_kind='ban',
     hook_q='Máy vẫn chạy ngon, vậy có gì phải lo?',
     answer_at=6,
     mo_dau='doan',
     mo_dau_canh='giây 0: người thật cầm điện thoại Android; '
                 'giây ~1,2: ô số phiên bản Android quay như máy xổ số rồi dừng ở dấu hỏi; '
                 'giây ~2,4: người thật nhìn màn hình điện thoại.')

SAY = ('Bạn đoán thử máy bạn đang chạy Android mấy. '
       'Vào Cài đặt, mục Thông tin điện thoại, xem dòng Phiên bản Android. '
       'Nếu thấy số mười hai trở xuống, máy vẫn gọi, vẫn lướt bình thường. '
       'Nhiều người nghĩ máy còn chạy tốt là còn an toàn. '
       'Google vẫn công bố bản tin bảo mật mỗi tháng, vá các lỗ hổng mới. '
       'Từ tháng tư năm ngoái, Android mười hai không còn nằm trong các bản tin đó nữa. '
       'Lỗ hổng tìm ra sau đó, bản tin hằng tháng không còn vá cho máy bạn. '
       'Máy vẫn chạy ngon, chỉ là ổ khóa không còn được thay mới hằng tháng.')

SHOW = ('Bạn đoán thử máy bạn đang chạy Android mấy. '
        'Vào Cài đặt, mục Thông tin điện thoại, xem dòng Phiên bản Android. '
        'Nếu thấy số 12 trở xuống, máy vẫn gọi, vẫn lướt bình thường. '
        'Nhiều người nghĩ máy còn chạy tốt là còn an toàn. '
        'Google vẫn công bố bản tin bảo mật mỗi tháng, vá các lỗ hổng mới. '
        'Từ tháng tư năm ngoái, Android 12 không còn nằm trong các bản tin đó nữa. '
        'Lỗ hổng tìm ra sau đó, bản tin hằng tháng không còn vá cho máy bạn. '
        'Máy vẫn chạy ngon, chỉ là ổ khóa không còn được thay mới hằng tháng.')

shot(SAY, show=SHOW,
     year_pos=2025,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_cam_android', cx=0.6, nguoi=True),      # giây 0: người thật, không chữ
                            dict(clip='mk_doan_so', own=True, at='máy bạn'),
                            dict(clip='st_nhin_man_hinh', cx=0.5, at='chạy Android')]),
         dict(k='xem', cuts=[dict(clip='st_vuot_tim', cx=0.75),
                             dict(clip='mk_mo_cai_dat', own=True, at='mục')]),
         dict(k='so', cuts=[dict(clip='mk_hien_12', own=True),
                            dict(clip='st_goi_dien', at='vẫn gọi')]),
         dict(k='nghi', cuts=[dict(clip='st_luot_mang'),
                              dict(clip='mk_tin_an_toan', own=True, at='là còn')]),
         dict(k='tin', cuts=[dict(clip='mk_ban_tin', own=True),
                             dict(clip='st_lap_trinh', at='vá các')]),
         dict(k='bo', head='Hết [[bản vá]]',
              cuts=[dict(clip='mk_bo_12', own=True),
                    dict(clip='st_may_cu', cx=0.5, at='không còn nằm')]),
         dict(k='lo', cuts=[dict(clip='mk_lo_hong', own=True),
                            dict(clip='st_lo_lang', cx=0.42, at='không còn vá')]),
         dict(k='ket', cuts=[dict(clip='st_khoa_cua'),
                             dict(clip='mk_khoa_cu', own=True, at='ổ khóa')]),
     ])

outro('Máy bạn đang chạy Android mấy?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_phien_ban', own=True, head='Android [[mấy]]?')])

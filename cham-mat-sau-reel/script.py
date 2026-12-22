# -*- coding: utf-8 -*-
"""Video ngắn: "Gõ hai cái vào lưng iPhone để chụp màn hình" (khoảng 30 giây, dọc 9:16).

Bản 1 (13/12/2026), lô reel theo luật 3 giây đầu (SKILL.md):
  - mo_dau='loi-ich': câu 1 hứa ngay một mẹo dùng được (gõ lưng máy là chụp màn hình);
  - giây 0 là người thật cầm điện thoại (clip Pixabay), giây ~1,5 mặt lưng điện thoại vẽ lại với hai cú gõ,
    giây ~2,7 màn hình nháy chụp: 3 hình trong 3 giây đầu.
Ăn theo dạng video "tính năng ẩn iPhone" đang viral (554 nghìn lượt xem trong 2 ngày khi xem 13/12/2026).
mk_* vẽ lại (doc/canh/cham_mat_sau.py, điện thoại dáng chung không logo), st_* clip người thật Pixabay.
Đáp án (đường vào Chạm vào mặt sau) ở câu 5. 2 con số (iOS 14, iPhone 8), không mốc năm.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Gõ hai cái vào lưng iPhone để chụp màn hình',
     slug='cham-mat-sau',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người vẫn bấm hai nút cùng lúc để chụp màn hình, không biết iPhone có sẵn tính năng '
                'Chạm vào mặt sau nằm trong Trợ năng (Apple, support.apple.com/111772).',
         'tin': 'Dạng video "tính năng ẩn iPhone" đang được xem nhiều: một video 554 nghìn lượt xem trong 2 ngày '
                '(YouTube, xem 13/12/2026).',
     },
     hook_kind='ban',
     hook_q='Gõ lưng máy mà chụp được màn hình? Bật ở đâu?',
     answer_at=5,
     mo_dau='loi-ich',
     mo_dau_canh='giây 0: người thật cầm iPhone trên tay; '
                 'giây ~1,5: mặt lưng điện thoại vẽ lại, hai vòng sóng gõ; '
                 'giây ~2,7: màn hình nháy trắng, ảnh chụp thu về góc.')

SAY = ('Bạn gõ hai cái vào lưng iPhone là chụp màn hình. '
       'Không cần bấm hai nút cùng lúc, không cần vuốt hay chạm màn hình. '
       'Tính năng này có sẵn từ iOS mười bốn, trên iPhone tám trở lên. '
       'Nhưng nó không nằm ở mục Camera, mà nằm trong Trợ năng. '
       'Vào Cài đặt, Trợ năng, Cảm ứng, kéo xuống, chọn Chạm vào mặt sau. '
       'Chọn Chạm hai lần, rồi chọn Chụp ảnh màn hình. '
       'Cái lưng bạn vẫn úp xuống bàn mỗi ngày hóa ra cũng là một nút bấm.')

SHOW = ('Bạn gõ hai cái vào lưng iPhone là chụp màn hình. '
        'Không cần bấm hai nút cùng lúc, không cần vuốt hay chạm màn hình. '
        'Tính năng này có sẵn từ iOS 14, trên iPhone 8 trở lên. '
        'Nhưng nó không nằm ở mục Camera, mà nằm trong Trợ năng. '
        'Vào Cài đặt, Trợ năng, Cảm ứng, kéo xuống, chọn Chạm vào mặt sau. '
        'Chọn Chạm hai lần, rồi chọn Chụp ảnh màn hình. '
        'Cái lưng bạn vẫn úp xuống bàn mỗi ngày hóa ra cũng là một nút bấm.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_cam_iphone', nguoi=True, cx=0.6),       # giây 0: người thật, không chữ
                            dict(clip='mk_go_lung', own=True, at='cái vào'),
                            dict(clip='mk_chup_man_hinh', own=True, at='là chụp')]),
         dict(k='nut', cuts=[dict(clip='mk_hai_nut', own=True),
                             dict(clip='st_vuot_man_hinh', at='không cần vuốt', cx=0.3)]),
         dict(k='ios', cuts=[dict(clip='mk_ios14', own=True),
                             dict(clip='st_luot_dien_thoai', at='trên iPhone', cx=0.3)]),
         dict(k='tro', cuts=[dict(clip='st_tim_trong_may', ss=3.0, cx=0.55),
                             dict(clip='mk_khong_camera', own=True, at='mục Camera')]),
         dict(k='vao', head='[[Chạm vào mặt sau]]', cuts=[dict(clip='mk_duong_dan', own=True)]),
         dict(k='chon', cuts=[dict(clip='mk_chon_chup', own=True),
                              dict(clip='st_cam_may_cuoi', at='Chụp ảnh', ss=3.0, cx=0.7)]),
         dict(k='ket', cuts=[dict(clip='st_up_may', cx=0.45),
                             dict(clip='mk_lung_la_nut', own=True, at='hóa ra')]),
     ])

outro('Chạm ba lần, bạn sẽ cài làm gì?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_ba_lan', own=True, head='Ba lần [[làm gì]]?')])

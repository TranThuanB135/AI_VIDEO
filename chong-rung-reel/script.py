# -*- coding: utf-8 -*-
"""Video ngắn: "Video chạy mà không rung: điện thoại đã cắt bớt mép hình" (khoảng 31 giây, dọc 9:16).

Bản 1 (13/12/2026), lô 6 reel theo luật 3 giây đầu (SKILL.md):
  - mo_dau='canh-la': người chạy rung cả người mà hình trên màn hình đứng im;
  - giây 0 là người thật vừa chạy vừa cầm điện thoại quay (clip Pixabay), giây ~1,5 điện thoại vẽ lại rung lắc
    mạnh nhưng phong cảnh trên màn hình đứng im.
Ăn theo: "Samsung vs Vivo Camera Stability Test" (11 triệu lượt xem trong 4 ngày khi xem YouTube 13/12/2026).
Cơ chế theo Android Authority (OIS, EIS). 16 hình, không lặp, không ảnh tĩnh. Đáp án (máy cắt bớt mép, dịch khung
ngược chiều tay) ở câu 6. 0 con số, 0 mốc năm.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Video chạy mà không rung: điện thoại đã cắt bớt mép hình',
     slug='chong-rung',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Người quay tưởng chống rung chỉ làm hình mượt mà không mất gì; chống rung điện tử dùng phần mép '
                'cảm biến làm vùng đệm nên khung ra hẹp hơn cảm biến (Android Authority).',
         'tin': 'Short so sánh chống rung Samsung và Vivo đạt 11 triệu lượt xem trong 4 ngày (YouTube, xem 13/12/2026).',
     },
     hook_kind='ban',
     hook_q='Tay rung như vậy, sao video vẫn đứng im?',
     answer_at=6,
     mo_dau='canh-la',
     mo_dau_canh='giây 0: người thật vừa chạy vừa cầm điện thoại quay, cả người nảy lên xuống; '
                 'giây ~1,5: điện thoại vẽ lại rung lắc mạnh nhưng phong cảnh trên màn hình đứng im; '
                 'tới giây 3 máy vẫn rung, hình vẫn im.')

SAY = ('Bạn chạy rung cả người, video vẫn đứng im. '
       'Bên trong điện thoại có một con chip đo từng cú rung. '
       'Tay lệch sang trái, ống kính lập tức dịch sang phải. '
       'Phần mềm còn làm thêm một lớp nữa, và lớp này có cái giá. '
       'Cảm biến chụp rộng hơn khung hình bạn thấy. '
       'Máy cắt bớt phần mép, rồi xê dịch khung ngược chiều tay để cảnh đứng yên. '
       'Vì vậy bật chống rung, góc quay thường hẹp lại một chút. '
       'Video đứng im được vì bạn không thấy hết những gì máy quay.')

shot(SAY,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_chay_quay', nguoi=True, cx=0.44),             # giây 0: người thật, không chữ
                            dict(clip='mk_man_hinh_im', own=True, at='cả người')]),
         dict(k='chip', cuts=[dict(clip='st_ong_kinh_macro', cx=0.42),
                              dict(clip='mk_con_quay', own=True, at='con chip')]),
         dict(k='ois', cuts=[dict(clip='st_tay_lia', cx=0.66),
                             dict(clip='mk_ong_kinh_dich', own=True, at='ống kính')]),
         dict(k='eis', cuts=[dict(clip='mk_xu_ly', own=True),
                             dict(clip='st_di_bo_quay', at='và lớp', cx=0.15)]),
         dict(k='rong', clip='mk_cam_bien_rong', own=True),
         dict(k='cat', head='Cắt bớt [[mép]]',
              cuts=[dict(clip='mk_cat_mep', own=True),
                    dict(clip='st_xe_dap_quay', at='ngược chiều', ss=1.5, cx=0.45)]),
         dict(k='hep', cuts=[dict(clip='mk_goc_hep', own=True),
                             dict(clip='st_quay_nhom', at='góc quay', cx=0.68)]),
         dict(k='ket', cuts=[dict(clip='st_chay_cuoi', ss=4.0, cx=0.55),
                             dict(clip='mk_phan_bi_cat', own=True, at='không thấy')]),
     ])

outro('Bạn có bật chống rung khi quay không?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_chong_rung', own=True, head='Bật [[chống rung]]?')])

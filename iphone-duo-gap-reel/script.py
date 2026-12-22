# -*- coding: utf-8 -*-
"""Video ngắn: "Gập iPhone Duo 1 triệu lần: hỏng trước là bản lề, không phải màn hình" (khoảng 36 giây, dọc 9:16).

Bản 2 (15/12/2026): đổi câu 1 cho rõ máy gập chạy suốt bảy tuần (bản 1 "iPhone bạn đang mong suốt bảy tuần" dễ hiểu nhầm),
  thay clip câu 3 và câu 8 bằng tay gập giấy (Pixabay không có điện thoại gập; ẩn dụ nếp gấp).
Bản 1 (13/12/2026), lô 6 reel theo luật 3 giây đầu (SKILL.md):
  - mo_dau='dang-xay-ra': một cỗ máy đang gập điện thoại liên tục, chưa biết cái gì hỏng trước;
  - giây 0 là tay người thật mở gập một chiếc điện thoại gập (clip Pixabay), giây ~0,9 sơ đồ cỗ máy gập
    có bộ đếm chạy (vẽ lại).
Ăn theo: "Giới hạn gập màn hình của iPhone Duo" (3 triệu lượt xem trong 3 ngày) và CNET gập iPhone Duo 1 triệu lần
(2,1 triệu lượt xem trong 1 ngày) khi xem YouTube 13/12/2026; tin MacRumors, GadgetReview 10–11/12/2026.
KHÔNG có hình iPhone Duo thật: máy gập vẽ dáng chung (doc/canh/iphone_duo_gap.py), clip Pixabay là điện thoại
gập bất kỳ. Lời đọc không nói "chiếc trên hình là iPhone Duo"; research.md ghi rõ.
19 hình, không lặp, không ảnh tĩnh. Đáp án (bản lề yếu đi trước, từ khoảng 400 nghìn lần) ở câu 6.
2 con số (1 triệu, 400 nghìn), 0 mốc năm.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Gập iPhone Duo 1 triệu lần: hỏng trước là bản lề, không phải màn hình',
     slug='iphone-duo-gap',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Người mua điện thoại gập lo màn hình nứt ở nếp gấp; bài thử của CNET cho thấy bản lề '
                'yếu đi trước, màn hình trong vẫn chạy sau 1 triệu lần gập.',
         'tin': 'CNET gập iPhone Duo 1 triệu lần trong khoảng 7 tuần, đạt mốc ngày 10–11/12/2026 '
                '(MacRumors, GadgetReview 11/12/2026).',
     },
     hook_kind='ban',
     hook_q='Gập liên tục như vậy thì cái gì hỏng trước, màn hình hay bản lề?',
     answer_at=6,
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: tay người thật mở rồi gập một chiếc điện thoại gập; '
                 'giây ~0,9: sơ đồ cỗ máy kẹp chiếc máy gập, nửa trên mở ra gập vào liên tục, bộ đếm số lần gập chạy; '
                 'tới giây 3 bộ đếm vẫn đang tăng, chưa biết cái gì hỏng trước.')

SAY = ('Bạn thấy cỗ máy này gập iPhone Duo suốt bảy tuần. '
       'Ngày đêm không nghỉ, nó mở ra rồi gập vào, hết lần này đến lần khác. '
       'Ai cũng lo màn hình gập sẽ nứt ở nếp gấp. '
       'Máy đếm tới một triệu lần, như mở máy cả trăm lần mỗi ngày trong hơn hai mươi năm. '
       'Màn hình bên trong vẫn sáng, vẫn chạm được bình thường. '
       'Thứ yếu đi trước là bản lề, từ khoảng bốn trăm nghìn lần, chưa bằng nửa chặng đường. '
       'Bản lề lỏng dần, máy đóng không còn khít, mở cũng không phẳng hẳn. '
       'Màn hình qua được một triệu lần, cái khớp nhỏ mới là chỗ mòn trước.')

SHOW = ('Bạn thấy cỗ máy này gập iPhone Duo suốt bảy tuần. '
        'Ngày đêm không nghỉ, nó mở ra rồi gập vào, hết lần này đến lần khác. '
        'Ai cũng lo màn hình gập sẽ nứt ở nếp gấp. '
        'Máy đếm tới 1 triệu lần, như mở máy cả trăm lần mỗi ngày trong hơn hai mươi năm. '
        'Màn hình bên trong vẫn sáng, vẫn chạm được bình thường. '
        'Thứ yếu đi trước là bản lề, từ khoảng 400 nghìn lần, chưa bằng nửa chặng đường. '
        'Bản lề lỏng dần, máy đóng không còn khít, mở cũng không phẳng hẳn. '
        'Màn hình qua được một triệu lần, cái khớp nhỏ mới là chỗ mòn trước.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_tay_gap_may', ss=2.9, cx=0.5, nguoi=True),          # giây 0: tay người thật, không chữ
                            dict(clip='mk_may_gap', own=True, at='cỗ máy')]),
         dict(k='dem', cuts=[dict(clip='st_ngay_dem', cx=0.7),
                             dict(clip='mk_bay_tuan', own=True, at='không nghỉ'),
                             dict(clip='st_canh_tay_may', cx=0.25, at='nó mở')]),
         dict(k='lo', cuts=[dict(clip='st_mo_man_hinh', cx=0.45),
                            dict(clip='mk_nep_gap', own=True, at='nứt')]),
         dict(k='trieu', cuts=[dict(clip='mk_dem_trieu', own=True),
                               dict(clip='st_mo_may_sang', cx=0.85, at='như mở'),
                               dict(clip='st_lat_lich', cx=0.45, at='trong hơn')]),
         dict(k='sang', cuts=[dict(clip='mk_man_van_sang', own=True),
                              dict(clip='st_cham_man', cx=0.35, at='vẫn chạm')]),
         dict(k='banle', head='Hỏng trước: [[bản lề]]',
              cuts=[dict(clip='mk_ban_le_400', own=True),
                    dict(clip='st_ban_le_cua', cx=0.45, at='chưa bằng')]),
         dict(k='long', cuts=[dict(clip='st_dong_mo_may', cx=0.45),
                              dict(clip='mk_khong_khit', own=True, at='máy đóng')]),
         dict(k='ket', cuts=[dict(clip='mk_khop_nho', own=True),
                             dict(clip='st_tay_gap_cuoi', cx=0.5, at='cái khớp')]),
     ])

outro('Bạn có dám mua điện thoại gập không?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_may_gap', own=True, head='Dám mua [[máy gập]]?')])

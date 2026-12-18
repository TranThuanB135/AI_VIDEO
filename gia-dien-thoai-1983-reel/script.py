# -*- coding: utf-8 -*-
"""Video ngắn: "Chiếc di động đầu tiên, Motorola DynaTAC, đắt hơn cả ô tô rẻ nhất nước Mỹ năm 1985" (khoảng 55 giây, dọc 9:16).
Loạt "Giá ngày ấy". Kịch bản Claude mây 18/12/2026, tự duyệt hai vòng. Tiêu đề cũ "đắt ngang một chiếc ô tô" đã sửa vì chỉ đúng với ô tô rẻ nhất Mỹ (Yugo 1985).
Hình: ảnh thật Commons (cm_*: 1 ảnh VOA PD cắt 3 khung, 2 ảnh Yugo Koral), 2 hình code (cd_*), clip AI Flow (aiv_*), 1 ảnh AI (ai_*), Pixabay (st_*).
BẢN LƯU CHỜ DỰNG (19/12/2026): chép nguyên văn từ phiên bên kênh, CHƯA kiểm nguồn, chưa chạy check.py.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Chiếc di động đầu tiên, Motorola DynaTAC, đắt hơn cả ô tô rẻ nhất nước Mỹ năm 1985',
     slug='gia-dien-thoai-1983',
     era=(1983, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Lời đồn quen "điện thoại di động đầu tiên đắt ngang ô tô" chỉ đúng với chiếc ô tô rẻ nhất nước Mỹ: Yugo 3.990 đô '
                '(Time 9/9/1985), rẻ hơn giá lên kệ 3.995 đô của Motorola DynaTAC đúng 5 đô; ô tô mới trung bình năm 1983 đắt gấp hơn hai lần. '
                'Lý do mỏng (không phải việc làm sai trên máy, không có tin tuần này); chủ chọn đề tài 18/12/2026.',
     },
     hook_q='Chiếc điện thoại di động đầu tiên được bán ra có đắt hơn một chiếc ô tô không?',
     ket='chot',
     mo_dau='doan',
     mo_dau_canh='giây 0: ảnh thật chiếc Motorola DynaTAC, zoom chậm (chính vật câu 1 hỏi), lúc đọc lời chào; '
                 'khoảng giây 1,4, từ "điện thoại di động": clip AI tủ kính cửa hàng đồ điện tử thập niên 1980; '
                 'từ "được bán": clip AI tay treo mác giá trống lên kệ; từ "một chiếc ô tô" (khoảng giây 4): clip AI tay đặt chìa khóa ô tô trơn xuống bàn cạnh xấp tiền.',
     payoff_2s='giây 0-1,4: chính chiếc điện thoại di động đầu tiên (ảnh thật, zoom chậm), đúng vật câu 1 hỏi giá')

SAY = ('Chào các bạn, <#0.2#> chiếc điện thoại di động đầu tiên được bán ra có đắt hơn một chiếc ô tô không? <#0.3#> '
       'Chiếc điện thoại di động đầu tiên, <#0.2#> Motorola DynaTAC, <#0.2#> còn đắt hơn chiếc ô tô rẻ nhất nước Mỹ năm một chín tám lăm: '
       '<#0.4#> giá lên kệ ở Mỹ là ba nghìn chín trăm chín mươi lăm đô la. '
       'Chiếc ô tô rẻ nhất nước Mỹ năm một chín tám lăm là Yugo, <#0.2#> giá ba nghìn chín trăm chín mươi đô la, '
       '<#0.4#> rẻ hơn chiếc điện thoại DynaTAC đúng năm đô. '
       'Tính cả trượt giá tới hôm nay, <#0.2#> giá chiếc điện thoại DynaTAC là khoảng mười ba nghìn đô la, <#0.3#> đủ mua mười chiếc iPhone mười tám Pro. '
       'Vậy mà chiếc điện thoại DynaTAC nặng gần tám lạng, <#0.2#> gọi ba mươi phút là hết pin, <#0.3#> sạc đầy mất khoảng mười tiếng.')

SHOW = ('Chào các bạn, chiếc điện thoại di động đầu tiên được bán ra có đắt hơn một chiếc ô tô không? '
        'Chiếc điện thoại di động đầu tiên, Motorola DynaTAC, còn đắt hơn chiếc ô tô rẻ nhất nước Mỹ năm 1985: '
        'giá lên kệ ở Mỹ là 3.995 đô la. '
        'Chiếc ô tô rẻ nhất nước Mỹ năm 1985 là Yugo, giá 3.990 đô la, rẻ hơn chiếc điện thoại DynaTAC đúng 5 đô. '
        'Tính cả trượt giá tới hôm nay, giá chiếc điện thoại DynaTAC là khoảng 13.000 đô la, đủ mua 10 chiếc iPhone 18 Pro. '
        'Vậy mà chiếc điện thoại DynaTAC nặng gần 8 lạng, gọi 30 phút là hết pin, sạc đầy mất khoảng 10 tiếng.')

shot(SAY, show=SHOW,
     year_pos=1984,
     beats=[
         dict(k='mo', cuts=[dict(img='cm_dynatac_dung', vat=True, archive=True),
                            dict(clip='aiv_tu_kinh', at='điện thoại di động'),
                            dict(clip='aiv_ke_hang', at='được bán'),
                            dict(clip='aiv_chia_khoa', at='một chiếc ô tô')]),
         dict(k='gia', cuts=[dict(clip='aiv_van_phong_80'),
                             dict(img='cm_dynatac_nghieng', at='Motorola', archive=True),
                             dict(clip='aiv_bai_xe', at='còn đắt'),
                             dict(clip='st_pho_my', at='nước Mỹ năm'),
                             dict(clip='st_tien_do', at='giá lên kệ'),
                             dict(clip='cd_hai_gia', at='là 3.995')]),
         dict(k='yugo', cuts=[dict(clip='st_xe_cu'),
                              dict(img='cm_yugo', at='là Yugo', archive=True),
                              dict(clip='aiv_tra_tien_xe', at='giá 3.990'),
                              dict(img='cm_yugo_2', at='rẻ hơn', archive=True),
                              dict(clip='aiv_nam_to_tien', at='điện thoại DynaTAC đúng')]),
         dict(k='nay', cuts=[dict(clip='aiv_lich_bay'),
                             dict(clip='aiv_dem_tien', at='giá chiếc'),
                             dict(clip='cd_muoi_iphone', at='đủ mua')]),
         dict(k='may', cuts=[dict(clip='aiv_cuc_gach'),
                             dict(img='cm_dynatac_canh_moi', at='chiếc điện thoại', archive=True),
                             dict(img='ai_can_bep', at='nặng gần'),
                             dict(clip='aiv_dong_ho_cat', at='gọi 30'),
                             dict(clip='aiv_o_cam_dem', at='sạc đầy')]),
     ])

outro('Nên nhớ: <#0.3#> tính theo tiền hôm nay, <#0.2#> chiếc điện thoại di động đầu tiên đắt hơn mười chiếc iPhone mười tám Pro, '
      '<#0.3#> mà gọi ba mươi phút đã hết pin.',
      title='', kicker='', sub='',
      show='Nên nhớ: tính theo tiền hôm nay, chiếc điện thoại di động đầu tiên đắt hơn 10 chiếc iPhone 18 Pro, mà gọi 30 phút đã hết pin.',
      beats=[dict(k='chot', cuts=[dict(clip='st_luot_smartphone'),
                                  dict(clip='aiv_goi_dien_pho', at='chiếc điện thoại'),
                                  dict(clip='aiv_hop_dien_thoai', at='đắt hơn'),
                                  dict(clip='st_sac_dien_thoai', at='mà gọi'),
                                  dict(clip='aiv_bao_tang', at='đã hết')])])

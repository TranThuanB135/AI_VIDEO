# -*- coding: utf-8 -*-
"""Video ngắn: "Nếu bạn nhận ra tiếng rít của modem quay số, bạn đã ngoài 30" (khoảng 56 giây, dọc 9:16).
Kịch bản Claude mây 18/12/2026, tự duyệt hai vòng. Tiếng modem TỰ TẠO bằng am_thanh_modem.py, chèn vào dấu ngắt <#2.6#> sau câu 1.
Hình: clip AI Flow (aiv_*, cắt khung bỏ dấu sao), clip Pixabay (st_*, ≤ 1/3), ảnh Commons (cm_*, CC0/PD), đúng 2 hình code (cd_*).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Nếu bạn nhận ra tiếng rít của modem quay số, bạn đã ngoài 30',
     slug='modem-quay-so',
     era=(1997, 2000),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người nhớ tiếng rít của modem như tiếng máy chạy khi kết nối; thật ra đó chính là dữ liệu được biến '
                'thành âm thanh để đi qua dây điện thoại (HowToGeek 9/5/2020, lời Dale Heatherington, đồng sáng lập Hayes).',
         'vn': 'Việt Nam kết nối Internet từ 19/11/1997 bằng đường quay số (Znews 19/11/2022); số quay quen thuộc VNN 1260, '
               '1268, 1269 (VnExpress 21/11/2017); người xem trang 35 tuổi trở lên đúng thế hệ quán net.',
     },
     hook_q='Ngày xưa mỗi lần lên mạng, sao máy tính cứ rít lên inh ỏi?',
     ket='chot',
     am_thanh=[dict(tep='modem_ngan.wav', sau_cau=1, tre=0.10, vol=0.9)],   # tiếng modem tự tạo, chèn vào dấu ngắt <#2.6#> sau câu 1
     mo_dau='doan',
     mo_dau_canh='giây 0: clip AI cận cảnh modem rời màu be, đèn nhấp nháy, dây điện thoại cắm sau lưng (đúng vật câu 1 nói); '
                 'từ "nhận ra" (khoảng 1,6 giây): clip AI người đàn ông ngoài 40 ngồi trước máy tính màn hình lồi, quay đầu về phía tiếng kêu; '
                 'từ "bạn đã ngoài": hình vẽ code sóng âm chạy theo đúng tiếng modem tự tạo, tiếng phát to khoảng 2,4 giây ngay sau câu 1.',
     payoff_2s='giây 0-2: chính chiếc modem quay số đang nhấp nháy đèn, đúng vật câu 1 nhắc; người xem tự đoán tuổi mình ("bạn đã ngoài 30") '
               'rồi được nghe lại tiếng rít ngay sau câu 1')

SAY = ('Chào các bạn, <#0.2#> nếu bạn nhận ra tiếng rít của modem quay số, <#0.3#> bạn đã ngoài ba mươi. <#2.6#> '
       'Tiếng rít của modem quay số <#0.2#> chính là dữ liệu, <#0.3#> được biến thành âm thanh để chạy qua dây điện thoại. '
       'Lúc mới quay số, <#0.2#> modem ở nhà bạn và modem bên nhà mạng bắt tay làm quen như hai người lạ: <#0.3#> '
       'chào nhau, <#0.2#> thử đường dây, <#0.2#> rồi chốt tốc độ. '
       'Modem quay số cố ý bật loa, <#0.3#> để bạn biết đường dây bận, <#0.2#> có người nhấc máy, <#0.2#> hay modem nhà mạng đã trả lời. '
       'Ngày xưa ở Việt Nam, <#0.2#> muốn lên mạng thường quay số một hai sáu không hoặc một hai sáu chín, <#0.3#> '
       'và lúc đó <#0.2#> điện thoại bàn không gọi được. '
       'Đầu năm hai nghìn, <#0.2#> một giờ lên mạng quay số ban ngày mất mười bảy nghìn bốn trăm đồng, <#0.3#> chưa kể thuế và tiền điện thoại.')

SHOW = ('Chào các bạn, nếu bạn nhận ra tiếng rít của modem quay số, bạn đã ngoài 30. '
        'Tiếng rít của modem quay số chính là dữ liệu, được biến thành âm thanh để chạy qua dây điện thoại. '
        'Lúc mới quay số, modem ở nhà bạn và modem bên nhà mạng bắt tay làm quen như hai người lạ: chào nhau, thử đường dây, rồi chốt tốc độ. '
        'Modem quay số cố ý bật loa, để bạn biết đường dây bận, có người nhấc máy, hay modem nhà mạng đã trả lời. '
        'Ngày xưa ở Việt Nam, muốn lên mạng thường quay số 1260 hoặc 1269, và lúc đó điện thoại bàn không gọi được. '
        'Đầu năm 2000, một giờ lên mạng quay số ban ngày mất 17.400 đồng, chưa kể thuế và tiền điện thoại.')

shot(SAY, show=SHOW,
     year_pos=1997,
     beats=[
         dict(k='mo', cuts=[dict(clip='aiv_modem_den', vat=True),
                            dict(clip='aiv_nguoi_nghe_crt', at='nhận ra', nguoi=True),
                            dict(clip='cd_song_am', at='bạn đã ngoài')]),
         dict(k='du_lieu', cuts=[dict(clip='st_day_dien_thoai'),
                                 dict(clip='aiv_song_tren_day', at='chính là'),
                                 dict(img='cm_o_cam_dien_thoai', at='âm thanh'),
                                 dict(clip='aiv_may_tinh_cu', at='chạy qua')]),
         dict(k='bat_tay', cuts=[dict(clip='aiv_modem_nha'),
                                 dict(clip='aiv_tu_modem_nha_mang', at='modem bên'),
                                 dict(clip='aiv_bat_tay', at='bắt tay'),
                                 dict(clip='aiv_den_modem_nhay', at='thử đường')]),
         dict(k='loa', cuts=[dict(clip='aiv_loa_modem'),
                             dict(img='cm_modem_ngoai', at='đường dây bận'),
                             dict(clip='st_nhac_dien_thoai', at='có người'),
                             dict(clip='aiv_modem_tra_loi', at='hay modem')]),
         dict(k='vn', cuts=[dict(clip='aiv_quay_so'),
                            dict(img='cm_dien_thoai_ban', at='1269', archive=True),
                            dict(clip='aiv_teen_may_tinh', at='và lúc'),
                            dict(clip='aiv_me_nhac_may', at='điện thoại bàn')]),
         dict(k='gia', cuts=[dict(clip='st_dong_ho'),
                             dict(img='cm_may_tinh_crt', at='quay số ban', archive=True),
                             dict(clip='cd_dong_ho_cuoc', at='mất'),
                             dict(clip='aiv_hoa_don', at='chưa kể')]),
     ])

outro('Nên nhớ: <#0.3#> tiếng rít của modem quay số là tiếng của dữ liệu, <#0.3#> thời Internet còn nghe được bằng tai.',
      title='', kicker='', sub='',
      show='Nên nhớ: tiếng rít của modem quay số là tiếng của dữ liệu, thời Internet còn nghe được bằng tai.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_quan_net'),
                                  dict(clip='st_router_wifi', at='tiếng của'),
                                  dict(clip='aiv_modem_tat', at='thời Internet')])])

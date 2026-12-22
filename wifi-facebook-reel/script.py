# -*- coding: utf-8 -*-
"""Video ngắn: "Vì sao Facebook báo mất mạng dù wifi vẫn đầy" (khoảng 60 giây, dọc 9:16).

Viết 16/12/2026 theo skill video-ngan đã cập nhật (luật sâu, hình chứng minh, payoff 2 giây đầu, mời thử, logo Dealy).
Tiêu đề chủ đưa: "Vì sao Facebook báo mất mạng dù wifi vẫn đầy — Start here". "Start here" được hiểu là NHÃN của video (video mở đầu
chuỗi), KHÔNG đưa vào lời đọc, hình hay title.txt.
HÌNH: ảnh chụp cuộn các trang tài liệu/blog CÔNG KHAI chính thức (Apple, Android Developers, Engineering at Meta), câu đang đọc
được tô vàng; ba clip kho Pixabay chỉ PHỤ (tay cầm điện thoại, quán cà phê, phòng máy). Không hình vẽ, không ghi nguồn trên video.
Đáp án (có khi chính Facebook mất kết nối) ở câu 6 (8 câu). Câu cuối mời thử (cho_thu=True).
Nguồn từng câu và mức T/K: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Vì sao Facebook báo mất mạng dù wifi vẫn đầy',
     slug='wifi-facebook',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Người xem thấy wifi đầy vạch mà ứng dụng vẫn báo mất mạng và tưởng máy hay wifi hỏng; '
                'Apple, Android và chính Facebook đều mô tả các nguyên nhân khác nhau (xem research.md).',
     },
     hook_kind='ban',
     hook_q='Wifi đầy vạch mà sao Facebook vẫn báo mất mạng?',
     answer_at=6,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: bàn tay người thật cầm điện thoại, ngón tay lướt màn hình; '
                 'giây ~1,2: trang Apple cuộn tới dòng "No Internet Connection appears below the network name" được tô vàng; '
                 'giây ~3: tiêu đề mục "Connected to Wi-Fi but no internet access" được tô vàng.',
     payoff_2s='giây 0-1,2 tay người cầm điện thoại; giây 1,2-2 trang Apple tô vàng dòng "No Internet Connection" hiện dưới tên wifi',
     cho_thu=True)

SAY = ('Wifi nhà bạn đầy vạch mà Facebook vẫn báo mất mạng. '
       'Android đo cường độ sóng của mạng wifi đang nối để hiện cho bạn, và ghi riêng việc đã thấy kết nối internet thật hay chưa. '
       'Vì một mạng được cấu hình để ra internet vẫn có thể không có kết nối. '
       'Apple mô tả đúng tình huống này: máy nối được wifi nhưng không ra được internet, thường do lỗi DHCP, lỗi DNS hoặc sự cố mạng. '
       'Wifi quán cà phê, khách sạn, sân bay thường có trang đăng nhập, và hủy đăng nhập thì máy báo mạng không nối với internet. '
       'Có khi mạng nhà bạn ổn và Facebook mới là bên mất kết nối: ngày bốn tháng mười năm hai nghìn không trăm hai mươi mốt, một lệnh bảo trì vô tình làm đứt toàn bộ mạng nối các trung tâm dữ liệu của họ. '
       'Máy chủ DNS của Facebook trở nên không truy cập được, và cả internet không còn tìm ra máy chủ của họ. '
       'Muốn biết lỗi ở đâu, thử cùng wifi đó trên một thiết bị khác, rồi thử máy bạn trên một wifi khác. ')

SHOW = ('Wifi nhà bạn đầy vạch mà Facebook vẫn báo mất mạng. '
        'Android đo cường độ sóng của mạng wifi đang nối để hiện cho bạn, và ghi riêng việc đã thấy kết nối internet thật hay chưa. '
        'Vì một mạng được cấu hình để ra internet vẫn có thể không có kết nối. '
        'Apple mô tả đúng tình huống này: máy nối được wifi nhưng không ra được internet, thường do lỗi DHCP, lỗi DNS hoặc sự cố mạng. '
        'Wifi quán cà phê, khách sạn, sân bay thường có trang đăng nhập, và hủy đăng nhập thì máy báo mạng không nối với internet. '
        'Có khi mạng nhà bạn ổn và Facebook mới là bên mất kết nối: ngày 4/10/2021, một lệnh bảo trì vô tình làm đứt toàn bộ mạng nối các trung tâm dữ liệu của họ. '
        'Máy chủ DNS của Facebook trở nên không truy cập được, và cả internet không còn tìm ra máy chủ của họ. '
        'Muốn biết lỗi ở đâu, thử cùng wifi đó trên một thiết bị khác, rồi thử máy bạn trên một wifi khác. ')

# Mỗi cut là hình CHỨNG MINH đúng điều câu đang nói (bảng "Hình chứng minh điều gì" trong research.md).
# wf_* = ảnh chụp cuộn trang công khai chính thức, câu đang đọc tô vàng; st_* = clip kho Pixabay (chỉ phụ).
shot(SAY, show=SHOW,
     year_pos=None,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_tay_wifi', nguoi=True),
                            dict(clip='wf_ap_look_a', at='đầy vạch'),
                            dict(clip='wf_ap_hdr_a', at='báo mất mạng')]),
         dict(k='android', cuts=[dict(clip='wf_wi_rssi'),
                                 dict(clip='wf_wm_level', at='đang nối'),
                                 dict(clip='wf_wi_conv', at='để hiện'),
                                 dict(clip='wf_wm_range', at='và ghi riêng'),
                                 dict(clip='wf_nc_val2', at='đã thấy kết nối')]),
         dict(k='cauhinh', cuts=[dict(clip='wf_nc_cap'),
                                 dict(clip='wf_ap_hdr_b', at='vẫn có thể')]),
         dict(k='apple', cuts=[dict(clip='wf_ap_what'),
                               dict(clip='wf_ap_dns', at='thường do'),
                               dict(clip='wf_ap_look_b', at='sự cố mạng')]),
         dict(k='captive', cuts=[dict(clip='st_quan'),
                                 dict(clip='wf_cp_places', at='quán cà phê'),
                                 dict(clip='wf_cp_what_a', at='sân bay'),
                                 dict(clip='wf_cp_login', at='có trang đăng nhập'),
                                 dict(clip='wf_cp_msg', at='hủy đăng nhập'),
                                 dict(clip='wf_cp_after', at='không nối')]),
         dict(k='facebook', cuts=[dict(clip='wf_mt_top'),
                                  dict(clip='st_may_chu', at='Facebook mới là'),
                                  dict(clip='wf_mt_cmd', at='một lệnh bảo trì'),
                                  dict(clip='wf_mt_disc', at='các trung tâm')]),
         dict(k='dns', cuts=[dict(clip='wf_mt_dns_a'),
                             dict(clip='wf_mt_dns_b', at='của Facebook'),
                             dict(clip='wf_mt_bgp', at='trở nên không'),
                             dict(clip='wf_mt_find', at='không còn tìm')]),
         dict(k='thu', cuts=[dict(clip='wf_ap_test_a'),
                             dict(clip='wf_ap_test_b', at='một thiết bị'),
                             dict(clip='wf_ap_other', at='một wifi khác')]),
     ])

outro('Bạn thử hai cách đó rồi bình luận xem lỗi nằm ở đâu nhé.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='st_tay_hai')])

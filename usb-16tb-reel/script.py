# -*- coding: utf-8 -*-
"""Reel USB 16 TB (dựng lại 18/12/2026 theo kịch bản mới của Claude bên kênh: câu 1 có lời chào, cách mở 3).

Khác bản của kênh ở HAI chỗ (lý do ở duyet.md):
1. Câu 2 nói "chép thử", không nói "chép đầy thử", vì bài nguồn N1 (simfree-life) không nói rõ tác giả đã chép đầy 16 TB hay chưa.
   Câu 7 và câu kết "chép đầy" là cách dùng H2testw (N4), giữ nguyên.
2. Câu 1: clip AI cắm USB đứng đầu, clip kho người lướt mua hàng đứng thứ hai (từ "mua USB"), vì máy kiểm chặn khi hình giây 0 là clip kho.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='USB 16 TB giá rẻ: chép thử, chỉ giữ được 57,9 GB',
     slug='usb-16tb',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Người xem tin con số máy tính báo khi cắm USB, rồi chép ảnh quan trọng vào; máy vẫn báo chép xong dù tệp '
                'không được lưu (VnReview 10/7/2026; Notebookcheck 8/9/2025; SlashGear 4/9/2026).',
         'vn': 'VnReview (10/7/2026): mua ngẫu nhiên 10 USB giá rẻ trên các nền tảng thương mại điện tử, '
               'một nửa khai khống dung lượng.',
     },
     hook_q='Có nên mua USB 16 TB giá rẻ trên sàn không, nó chứa được thật bao nhiêu?',
     ket='luu',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI tay cắm chiếc USB vỏ nhôm không nhãn vào laptop (đúng vật câu 1 hỏi); từ "mua USB" (khoảng giây 1,7): '
                 'clip kho người lướt mua hàng trên điện thoại ("trên sàn"); "Khoan đã": ảnh AI tay giơ chiếc USB trơn lên, ngắt nhịp; '
                 'sau đó biểu đồ cột 16 TB khổng lồ cạnh cột 57,9 GB nhỏ xíu.',
     payoff_2s='giây 0-2: chính chiếc USB được cắm vào máy, đúng vật mà câu 1 hỏi; ngay sau đó là người lướt mua hàng trên sàn')

SAY = ('Chào các bạn, <#0.2#> bạn có định mua USB mười sáu terabyte giá rẻ trên sàn không? <#0.3#> '
       'Khoan đã: <#0.4#> một trang công nghệ Nhật Bản chép thử một chiếc USB ghi mười sáu terabyte, <#0.3#> chỉ giữ được năm mươi bảy phẩy chín gigabyte. '
       'Ở Việt Nam, <#0.2#> bài thử trên VnReview: <#0.3#> mười chiếc USB giá rẻ mua trên sàn, <#0.2#> một nửa khai khống dung lượng. '
       'Máy tính không đo sai: <#0.4#> con chip trong USB đã bị sửa để khai con số giả. '
       'USB khai khống giống cuốn sổ bìa ghi mười sáu nghìn trang, <#0.3#> ruột chỉ có năm mươi tám trang. '
       'Chép quá dung lượng thật của USB, <#0.2#> máy vẫn báo xong, <#0.3#> nhưng tệp không được lưu, <#0.2#> có loại còn ghi đè lên tệp cũ. '
       'Muốn kiểm USB, <#0.2#> chạy phần mềm miễn phí hát hai tét vê kép: <#0.3#> chép đầy rồi đọc lại, '
       '<#0.3#> phần đọc đúng mới là dung lượng thật.')

SHOW = ('Chào các bạn, bạn có định mua USB 16 TB giá rẻ trên sàn không? '
        'Khoan đã: một trang công nghệ Nhật Bản chép thử một chiếc USB ghi 16 TB, chỉ giữ được 57,9 GB. '
        'Ở Việt Nam, bài thử trên VnReview: 10 chiếc USB giá rẻ mua trên sàn, một nửa khai khống dung lượng. '
        'Máy tính không đo sai: con chip trong USB đã bị sửa để khai con số giả. '
        'USB khai khống giống cuốn sổ bìa ghi 16.000 trang, ruột chỉ có 58 trang. '
        'Chép quá dung lượng thật của USB, máy vẫn báo xong, nhưng tệp không được lưu, có loại còn ghi đè lên tệp cũ. '
        'Muốn kiểm USB, chạy phần mềm miễn phí H2testw: chép đầy rồi đọc lại, phần đọc đúng mới là dung lượng thật.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='aiv_cam_usb', vat=True),
                            dict(clip='st_luot_dien_thoai', at='mua USB', nguoi=True)]),
         dict(k='khong', cuts=[dict(img='ai_usb_tay'),
                               dict(clip='aiv_chep_file', at='một trang'),
                               dict(clip='cd_cot_dung_luong', at='chỉ giữ')]),
         dict(k='vn', cuts=[dict(clip='st_cong_usb'),
                            dict(img='cm_nhieu_usb', at='mua trên'),
                            dict(clip='aiv_usb_ban', at='một nửa')]),
         dict(k='chip', cuts=[dict(clip='aiv_thao_usb'),
                              dict(img='cm_mach_usb', at='con chip'),
                              dict(clip='aiv_chip_zoom', at='đã bị')]),
         dict(k='so', cuts=[dict(img='ai_so_bia'),
                            dict(clip='aiv_lat_so', at='cuốn sổ'),
                            dict(clip='aiv_so_mong', at='ruột')]),
         dict(k='de', cuts=[dict(clip='st_chep_laptop'),
                            dict(clip='st_bao_loi', at='nhưng tệp'),
                            dict(clip='cd_ghi_de', at='có loại')]),
         dict(k='kiem', cuts=[dict(clip='st_go_phim'),
                              dict(img='cm_usb_laptop', at='miễn phí'),
                              dict(clip='aiv_tien_do', at='chép đầy'),
                              dict(clip='aiv_o_dia_day', at='phần đọc')]),
     ])

outro('Lưu video này lại: <#0.3#> USB mới mua thì chép đầy thử trước, <#0.3#> rồi mới cất ảnh vào.',
      title='', kicker='', sub='',
      show='Lưu video này lại: USB mới mua thì chép đầy thử trước, rồi mới cất ảnh vào.',
      beats=[dict(k='luu', cuts=[dict(clip='st_cat_anh'),
                                 dict(clip='aiv_tay_usb', at='USB mới'),
                                 dict(clip='aiv_cat_anh', at='rồi mới')])])

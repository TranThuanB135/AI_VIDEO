# -*- coding: utf-8 -*-
"""Video ngắn: "USB 16 TB giá rẻ: thử chép đầy, chỉ giữ được 57,9 GB" (khoảng 45 giây, dọc 9:16).

Kịch bản do Claude mây viết 18/12/2026, tự duyệt hai vòng (duyet.md). Nguồn từng câu: research.md. Giọng từng câu: kich-ban.md.

Hình (theo luật mới trên máy chủ, 18/12/2026): clip kho Pixabay (≤ 1/3 thời lượng), clip AI chuyển động (aiv_*), ảnh AI tĩnh
(ai_*, ≤ 1/4 thời lượng, mỗi ảnh ≤ 1,5 giây), ảnh thật Commons (cm_*, máy chọn tệp CC0/phạm vi công cộng), đúng 2 hình vẽ
bằng code (cd_*). Không dùng ảnh chụp màn hình chữ làm hình chính. Hình AI không chữ, không logo, không tên hãng.
Câu cuối nằm trong outro() (thẻ cuối, kiểu kết 'luu').
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='USB 16 TB giá rẻ: thử chép đầy, chỉ giữ được 57,9 GB',
     slug='usb-16tb',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'sai': 'Người xem tin con số máy tính báo khi cắm USB, rồi chép ảnh quan trọng vào; máy vẫn báo chép xong dù tệp '
                'không được lưu (VnReview 10/7/2026; Notebookcheck 8/9/2025; SlashGear 4/9/2026).',
         'vn': 'VnReview (10/7/2026): mua ngẫu nhiên 10 USB giá rẻ trên các nền tảng thương mại điện tử, '
               'một nửa khai khống dung lượng.',
     },
     hook_q='USB 16 TB giá rẻ trên sàn, cắm vào máy vẫn báo đủ 16 TB, vậy có phải hàng thật không?',
     ket='luu',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI tay cắm một chiếc USB vỏ nhôm không nhãn vào laptop; giây 1,8: clip kho cận cảnh cổng USB; '
                 'giây 3: biểu đồ cột 16 TB khổng lồ cạnh cột 57,9 GB nhỏ xíu bắt đầu mọc lên.',
     payoff_2s='giây 0-2: chính chiếc USB rẻ được cắm vào máy, đúng vật mà câu 1 hỏi')

SAY = ('USB mười sáu terabyte giá rẻ, <#0.2#> máy báo đủ, <#0.3#> có thật không? '
       'Thường là không: <#0.4#> một trang công nghệ Nhật Bản chép đầy thử một chiếc, <#0.3#> chỉ giữ được năm mươi bảy phẩy chín gigabyte. '
       'Ở Việt Nam, <#0.2#> bài thử trên VnReview: <#0.3#> mười chiếc USB giá rẻ mua trên sàn, <#0.2#> một nửa khai khống dung lượng. '
       'Máy tính không đo sai: <#0.4#> con chip trong USB đã bị sửa để khai con số giả. '
       'Giống cuốn sổ bìa ghi mười sáu nghìn trang, <#0.3#> ruột chỉ có năm mươi tám trang. '
       'Chép quá phần thật, <#0.2#> máy vẫn báo xong, <#0.3#> nhưng tệp không được lưu, <#0.2#> có loại còn ghi đè lên tệp cũ. '
       'Muốn kiểm, <#0.2#> chạy phần mềm miễn phí hát hai tét vê kép: <#0.3#> chép đầy rồi đọc lại, '
       '<#0.3#> phần đọc đúng mới là dung lượng thật.')

SHOW = ('USB 16 TB giá rẻ, máy báo đủ, có thật không? '
        'Thường là không: một trang công nghệ Nhật Bản chép đầy thử một chiếc, chỉ giữ được 57,9 GB. '
        'Ở Việt Nam, bài thử trên VnReview: 10 chiếc USB giá rẻ mua trên sàn, một nửa khai khống dung lượng. '
        'Máy tính không đo sai: con chip trong USB đã bị sửa để khai con số giả. '
        'Giống cuốn sổ bìa ghi 16.000 trang, ruột chỉ có 58 trang. '
        'Chép quá phần thật, máy vẫn báo xong, nhưng tệp không được lưu, có loại còn ghi đè lên tệp cũ. '
        'Muốn kiểm, chạy phần mềm miễn phí H2testw: chép đầy rồi đọc lại, phần đọc đúng mới là dung lượng thật.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ (trong show) mà hình đó bắt đầu.
# aiv_* = clip AI chuyển động (~3 giây, cảnh chung, không chữ, cần nhãn AI khi đăng); ai_* = ảnh AI tĩnh giống thật (≤ 1,5 giây);
# st_* = clip kho Pixabay (cảnh chung); cm_* = ảnh thật Commons (CC0/phạm vi công cộng, máy chọn đúng tệp, không chữ);
# cd_* = hình vẽ bằng code (đúng 2 cảnh: biểu đồ dung lượng, mô phỏng chép quá dung lượng).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='aiv_cam_usb', vat=True),
                            dict(clip='st_cong_usb', at='máy báo')]),
         dict(k='khong', cuts=[dict(clip='aiv_chep_file'),
                               dict(img='ai_usb_tay', at='thử một chiếc'),
                               dict(clip='cd_cot_dung_luong', at='chỉ giữ')]),
         dict(k='vn', cuts=[dict(clip='st_luot_dien_thoai'),
                            dict(img='cm_nhieu_usb', at='mua trên'),
                            dict(clip='aiv_usb_ban', at='một nửa')]),
         dict(k='chip', cuts=[dict(clip='aiv_thao_usb'),
                              dict(img='cm_mach_usb', at='con chip'),
                              dict(clip='aiv_chip_zoom', at='đã bị')]),
         dict(k='so', cuts=[dict(img='ai_so_bia'),
                            dict(clip='aiv_lat_so', at='ghi 16.000'),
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

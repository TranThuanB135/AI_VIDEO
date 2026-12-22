# -*- coding: utf-8 -*-
"""Video ngắn: "Ổ USB ghi 16 TB giá chưa tới 120 đô: bên trong chỉ là thẻ nhớ vài chục GB" (khoảng 45 giây, dọc 9:16).

Loạt "Rẻ có lừa không?" (18/12/2026). Nguồn từng câu: research.md (N1 GRC ValiDrive, N2 tài liệu F3, N3 Tom's Hardware về ổ "16TB",
N4 Notebookcheck, N5 Tom's Hardware về ValiDrive). Giọng từng câu: kich-ban.md. Không nêu tên shop, người bán hay hãng.
Hình (luật 18/12/2026: không hình chữ): 7 clip kho Pixabay, 6 ảnh AI giống thật dựng cảnh tĩnh có zoom, 11 ảnh AI dựng thành clip chuyển động.
Cần nhãn "Thông tin về AI" khi đăng. Câu 6 nằm trong thẻ cuối (hàm outro), kiểu kết 'luu'.
Chữ mượn trong say đọc theo âm tiếng Việt (Steve Gibson, H2testw, F3, ValiDrive): chưa nghe 11max đọc, cần nghe lại.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Ổ USB ghi 16 TB giá chưa tới 120 đô: bên trong chỉ là thẻ nhớ vài chục GB',
     slug='usb-gia-dung-luong',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'sai': 'Người mua ổ USB hoặc ổ cắm ngoài giá rẻ ghi dung lượng khủng dễ tin con số trên nhãn, chép dữ liệu thật vào rồi mất; '
                'cách thử đúng là ghi đầy ổ rồi đọc lại (tài liệu F3, trang GRC ValiDrive, đọc 18/12/2026).',
     },
     hook_q='Ổ USB giá rẻ mà ghi dung lượng khủng, có dùng được thật không?',
     ket='luu',
     mo_dau='canh-la',
     mo_dau_canh='giây 0: ảnh AI giống thật bàn tay cầm một ổ USB kim loại trong nền tối, hơi zoom; giây 1,4: clip tay cầm ổ USB; '
                 'giây 2,8: ảnh AI chuyển động tay tháo vỏ ổ USB lộ bo mạch nhỏ.',
     payoff_2s='giây 0-3: ổ USB trên tay rồi tay tháo vỏ ổ ra, đúng điều câu 1 nói (có người tháo ra, bên trong chỉ là thẻ nhớ nhỏ)')

SAY = ('Ổ USB ghi mười sáu terabyte, giá chưa tới một trăm hai mươi đô: <#0.3#> có người tháo ra, bên trong chỉ là thẻ nhớ sáu mươi bốn gigabyte. '
       'Ổ giả này khai man với máy tính: <#0.3#> cắm vào vẫn hiện mười sáu terabyte, vẫn chép được file. '
       'Khi phần thật đầy, <#0.3#> tùy ổ, file ghi thêm đè lên dữ liệu cũ, hoặc chỉ còn cái tên, <#0.3#> bên trong trống. '
       'Ông Xtiv Gíp sần, nhà nghiên cứu bảo mật, mua mười hai ổ giá rẻ: <#0.3#> ổ nào cũng giả, có ổ ghi hai terabyte mà chỉ có sáu mươi hai gigabyte. '
       'Cách thử: ghi đầy ổ rồi đọc lại, <#0.3#> bằng hát hai tét, ép ba hay va li drai; chép dữ liệu ra chỗ khác trước, vì bài thử có thể làm mất dữ liệu.')

SHOW = ('Ổ USB ghi 16 TB, giá chưa tới 120 đô: có người tháo ra, bên trong chỉ là thẻ nhớ 64 GB. '
        'Ổ giả này khai man với máy tính: cắm vào vẫn hiện 16 TB, vẫn chép được file. '
        'Khi phần thật đầy, tùy ổ, file ghi thêm đè lên dữ liệu cũ, hoặc chỉ còn cái tên, bên trong trống. '
        'Ông Steve Gibson, nhà nghiên cứu bảo mật, mua mười hai ổ giá rẻ: ổ nào cũng giả, có ổ ghi 2 TB mà chỉ có 62 GB. '
        'Cách thử: ghi đầy ổ rồi đọc lại, bằng H2testw, F3 hay ValiDrive; chép dữ liệu ra chỗ khác trước, vì bài thử có thể làm mất dữ liệu.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ (đọc ra) mà hình đó bắt đầu.
# st_* = clip kho Pixabay (cảnh chung); ai_* = ảnh AI giống thật (cảnh tĩnh, zoom); ad_* = ảnh AI giống thật dựng thành clip chuyển động
# (tai_nguyen.py make_ai_dong). Không ảnh chụp trang chữ, không hình vẽ code.
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(img='ai_usb_ghi', vat=True),
                            dict(clip='st_usb_tay', at='giá chưa tới'),
                            dict(clip='ad_thao_usb', at='có người tháo ra'),
                            dict(clip='ad_the_nho', at='bên trong'),
                            dict(clip='ad_chip', at='sáu mươi bốn')]),
         dict(k='khai', cuts=[dict(clip='st_cam_usb'),
                              dict(clip='ad_man_hinh', at='cắm vào'),
                              dict(img='ai_chep_file', at='vẫn chép')]),
         dict(k='day', cuts=[dict(clip='ad_coc_day'),
                             dict(clip='ad_viet_de', at='đè lên'),
                             dict(clip='ad_hop_trong', at='chỉ còn'),
                             dict(img='ai_tay_lo', at='bên trong trống')]),
         dict(k='gib', cuts=[dict(clip='st_nguoi_dem'),
                             dict(clip='ad_nhieu_usb', at='mười hai'),
                             dict(img='ai_kiem_tra', at='ổ nào cũng'),
                             dict(clip='st_laptop', at='có ổ ghi')]),
         dict(k='thu', cuts=[dict(clip='ad_tien_do'),
                             dict(clip='st_ghi', at='bằng'),
                             dict(img='ai_o_cung', at='chép dữ liệu'),
                             dict(clip='ad_xoa_phim', at='làm mất')]),
     ])

outro('Lưu video này lại, <#0.3#> lần sau thấy ổ USB giá rẻ mà dung lượng khủng thì thử trước khi chép dữ liệu thật vào.',
      title='', kicker='', sub='',
      show='Lưu video này lại, lần sau thấy ổ USB giá rẻ mà dung lượng khủng thì thử trước khi chép dữ liệu thật vào.',
      beats=[dict(k='luu', cuts=[dict(clip='st_luu'),
                                 dict(img='ai_usb_ban', at='lần sau'),
                                 dict(clip='st_cam_usb2', at='thì thử'),
                                 dict(clip='ad_usb_laptop', at='trước khi chép')])])

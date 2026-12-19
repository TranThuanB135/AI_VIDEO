# -*- coding: utf-8 -*-
"""Video ngắn hướng dẫn: "iPhone của bạn đã sạc bao nhiêu chu kỳ?" (mục tiêu 25-35 giây, dọc 9:16).
Viết 19/12/2026 (chỉ nội dung: CHƯA tạo hình, CHƯA thu giọng). Hai vòng duyệt ở duyet.md.
Hình: mọi khóa cd_*/aiv_*/st_* trong tai-nguyen.json còn ở trạng thái "chua_tao"; chưa chạy được run.py cho tới khi có hình.
Giao diện iPhone vẽ bằng code (cd_*), nhãn "Ảnh minh họa", KHÔNG logo Apple; số trên máy bạn để chỗ trống.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='iPhone 15 trở lên xem được pin đã dùng bao nhiêu chu kỳ sạc',
     slug='iphone-chu-ky-pin',
     era=(2024, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người đếm "số lần cắm sạc"; Apple đếm chu kỳ: một chu kỳ là dùng hết lượng pin bằng 100% dung lượng '
                '(support.apple.com/vi-vn/iphone-battery-performance, chú thích 1). Từ iOS 17.4, iPhone 15 trở lên hiện số chu kỳ ngay '
                'trong Cài đặt (support.apple.com/en-us/106348) nhưng chưa thấy nguồn nào nói người xem trang biết điều này.',
         'vn': 'Dịp Tết nhiều người mua iPhone cũ: GIẢ ĐỊNH của người viết, chưa có số liệu mùa mua iPhone cũ ở Việt Nam; '
               'cần chủ xác nhận góc này trước khi dựng.',
     },
     hook_q='Máy iPhone tôi đang dùng (hoặc sắp mua cũ) đã dùng bao nhiêu chu kỳ sạc rồi?',
     ket='luu',
     mo_dau='doan',
     mo_dau_canh='giây 0: màn hình "Tình trạng pin" vẽ bằng code trong khung iPhone không logo, chữ lớn "1.000 chu kỳ / pin còn 80%", '
                 'ngón tay chạm sáng dòng "Số chu kỳ"; khoảng 2 giây, từ "bao nhiêu": clip AI tay cầm iPhone (mặt lưng trơn, không logo); '
                 'từ "ba bước": hình vẽ code ba màn hình nối nhau.',
     payoff_2s='giây 0-2: chính màn hình có dòng số chu kỳ mà câu 1 nói người xem xem được (hình minh họa, số trên máy để trống)')

SAY = ('Chào các bạn, <#0.2#> iPhone mười lăm cũ dịp Tết, <#0.2#> xem được pin đã dùng bao nhiêu chu kỳ, <#0.2#> chỉ ba bước. '
       'Vào Cài đặt, <#0.2#> Pin, <#0.2#> Tình trạng pin: <#0.3#> có số chu kỳ và Dung lượng tối đa. '
       'Mỗi chu kỳ là dùng hết một trăm phần trăm pin; <#0.3#> Apple thiết kế pin iPhone mười lăm trở lên còn tám mươi phần trăm sau một nghìn chu kỳ, <#0.2#> trong điều kiện lý tưởng. '
       'Cần iOS mười bảy chấm bốn; <#0.2#> iPhone mười bốn trở về trước mốc năm trăm, <#0.2#> không hiện số chu kỳ.')

SHOW = ('Chào các bạn, iPhone 15 cũ dịp Tết, xem được pin đã dùng bao nhiêu chu kỳ, chỉ ba bước. '
        'Vào Cài đặt, Pin, Tình trạng pin: có số chu kỳ và Dung lượng tối đa. '
        'Mỗi chu kỳ là dùng hết 100% pin; Apple thiết kế pin iPhone 15 trở lên còn 80% sau 1.000 chu kỳ, trong điều kiện lý tưởng. '
        'Cần iOS 17.4; iPhone 14 trở về trước mốc 500, không hiện số chu kỳ.')

shot(SAY, show=SHOW,
     year_pos=2024,
     beats=[
         # Beat 1 KHÔNG có head/kick/label (check.py: khung đầu là hành động). Chữ lớn "1.000 chu kỳ / pin còn 80%" nằm TRONG hình vẽ code cd_man_pin,
         # hiện từ khung 0 và giữ tới hết giây 3 (cut 2 chỉ bắt đầu ở "dịp Tết", khoảng giây 3).
         dict(k='mo', cuts=[dict(clip='cd_man_pin', vat=True),
                            dict(clip='aiv_tiem_may_cu', at='dịp Tết'),
                            dict(clip='aiv_tay_cam_iphone', at='pin đã dùng'),
                            dict(clip='cd_ba_buoc', at='chỉ ba')]),
         dict(k='buoc', head='Tình trạng\n[[pin]]',
              cuts=[dict(clip='cd_man_cai_dat'),
                    dict(clip='cd_man_pin_menu', at='Pin'),
                    dict(clip='cd_man_tinh_trang', at='Tình trạng pin'),
                    dict(clip='cd_hai_dong_so', at='có số')]),
         dict(k='moc', head='1.000 chu kỳ\n[[80%]]',
              cuts=[dict(clip='cd_vong_pin'),
                    dict(clip='cd_thanh_100', at='100%'),
                    dict(clip='aiv_dien_thoai_ban', at='Apple thiết kế'),
                    dict(clip='cd_moc_1000', at='sau 1.000'),
                    dict(clip='cd_dieu_kien', at='điều kiện')]),
         dict(k='gioi_han', head='iOS 17.4\n[[iPhone 15+]]',
              cuts=[dict(clip='cd_the_ios'),
                    dict(clip='cd_the_iphone15', at='iPhone 14'),
                    dict(clip='cd_the_iphone14', at='mốc 500')]),
     ])

outro('Lưu video lại, <#0.3#> Dealy hẹn gặp lại các bạn.',
      title='', kicker='', sub='',
      show='Lưu video lại, Dealy hẹn gặp lại các bạn.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_nguoi_ban_dua_may'),
                                  dict(clip='aiv_nguoi_mua_cam_may', at='Dealy')])])

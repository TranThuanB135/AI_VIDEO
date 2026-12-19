# -*- coding: utf-8 -*-
"""Video ngắn hướng dẫn: "iPhone của bạn đã sạc bao nhiêu chu kỳ?" (mục tiêu 25-35 giây, dọc 9:16).
Viết 19/12/2026 (chỉ nội dung: CHƯA tạo hình, CHƯA thu giọng). Hai vòng duyệt ở duyet.md.
Hình: mọi khóa aiv_* trong tai-nguyen.json còn ở trạng thái "chua_tao"; chưa chạy được run.py cho tới khi có clip.
Bản 4: toàn bộ hình là clip AI (aiv_*), màn hình điện thoại mờ, KHÔNG logo Apple, KHÔNG chữ trong clip; chữ do engine đè (head/label), nhãn "Ảnh minh họa".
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
     mo_dau_canh='giây 0: clip AI tay thật cầm iPhone chĩa màn hình MỜ (không chữ, không logo) về phía người xem, có chuyển động tay; '
                 'chữ to một dòng "1.000 chu kỳ: 80%" (số Apple thiết kế) và nhãn "Ảnh minh họa" do engine đè từ khung 0 hết câu 1; phụ đề câu 1 từ khung 0; từ "xem được": ngón tay chạm màn hình; từ "ba bước": tay giơ ba ngón.',
     payoff_2s='giây 0-2: tay cầm iPhone chạm màn hình, đúng việc câu 1 nói (xem số chu kỳ trên iPhone); số cụ thể do phụ đề và lời đọc nói')

SAY = ('Chào các bạn, <#0.2#> iPhone của bạn đã dùng bao nhiêu chu kỳ pin? <#0.2#> '
       'Ba bước là biết. '
       'Mỗi chu kỳ là dùng đủ một trăm phần trăm pin, <#0.2#> cộng dồn qua nhiều lần sạc. '
       'Vào Cài đặt, <#0.2#> Pin, <#0.2#> Tình trạng pin: <#0.3#> có số chu kỳ. '
       'Pin iPhone mười lăm trở lên, <#0.2#> Apple thiết kế còn tám mươi phần trăm sau một nghìn chu kỳ, <#0.2#> trong điều kiện lý tưởng. '
       'Máy cần iOS mười bảy chấm bốn. <#0.2#> iPhone mười bốn trở về trước thì mốc là năm trăm chu kỳ, và máy không hiện số này.')

SHOW = ('Chào các bạn, iPhone của bạn đã dùng bao nhiêu chu kỳ pin? '
        'Ba bước là biết. '
        'Mỗi chu kỳ là dùng đủ 100% pin, cộng dồn qua nhiều lần sạc. '
        'Vào Cài đặt, Pin, Tình trạng pin: có số chu kỳ. '
        'Pin iPhone 15 trở lên, Apple thiết kế còn 80% sau 1.000 chu kỳ, trong điều kiện lý tưởng. '
        'Máy cần iOS 17.4. iPhone 14 trở về trước thì mốc là 500 chu kỳ, và máy không hiện số này.')

shot(SAY, show=SHOW,
     year_pos=2024,
     beats=[
         # Bản 4 (19/12/2026): TOÀN BỘ hình là clip AI Flow (aiv_*), không hình vẽ bằng code. Màn hình điện thoại trong clip mờ, không chữ.
         # Chữ (tên bước, số, nhãn) do engine đè bằng head/label. Từ 19/12/2026 beat 1 ĐƯỢC có head (chủ "Sửa luật"): chữ to một dòng chứa số từ giây 0.
         dict(k='mo', head='Số chu kỳ [[pin?]]', label='Ảnh minh họa', cuts=[dict(clip='aiv_tay_cam_iphone', vat=True),
                            dict(clip='st_ngon_tay_cham', at='đã dùng')]),
         dict(k='ba_buoc', head='Ba bước', label='Ảnh minh họa', cuts=[dict(clip='aiv_ba_ngon_tay')]),
         dict(k='chu_ky', head='Một chu kỳ\n[[100%]]', label='Ảnh minh họa',
              cuts=[dict(clip='st_dt_sac', ss=1.5),
                    dict(clip='aiv_nguoi_dung_may', at='cộng dồn')]),
         dict(k='buoc', head='Tình trạng\n[[pin]]', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_mo_cai_dat'),
                    dict(clip='aiv_cham_muc_pin', at='Pin'),
                    dict(clip='aiv_hien_so_pin', at='Tình trạng pin')]),
         dict(k='moc', head='Pin còn\n[[80%]]', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_dien_thoai_ban'),
                    dict(clip='st_cam_sac', at='còn 80%', ss=3.5, cx=0.85),
                    dict(clip='aiv_phong_mat_em', at='điều kiện')]),
         dict(k='ios', head='iOS 17.4', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_hai_dien_thoai')]),
         dict(k='gioi_han', head='iPhone 14\n[[500]]', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_tay_cam_may_cu'),
                    dict(clip='aiv_lac_dau', at='không hiện')]),
     ])

outro('Lưu video lại, <#0.3#> Dealy hẹn gặp lại các bạn.',
      title='', kicker='', sub='',
      show='Lưu video lại, Dealy hẹn gặp lại các bạn.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_nguoi_ban_dua_may'),
                                  dict(clip='aiv_nguoi_mua_cam_may', at='Dealy')])])

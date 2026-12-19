# -*- coding: utf-8 -*-
"""Video ngắn hướng dẫn: "iPhone tự làm tối trang web nền trắng" (Safari trên iOS 27.3; mục tiêu 27-33 giây, dọc 9:16).
Viết 19/12/2026 (chỉ nội dung: CHƯA tạo hình, CHƯA thu giọng). Hai vòng duyệt ở duyet.md.
Hình: clip AI Gemini Pro (aiv_*, 14 khóa) + 2 clip kho Pixabay (st_*), xem tai-nguyen.json và gemini-prompts.md; chưa chạy được run.py cho tới khi có clip.
Màn hình điện thoại trong clip mờ, KHÔNG logo, KHÔNG chữ trong clip; tên bước là chữ do engine đè (head). KHÔNG nhãn "Ảnh minh họa" (chủ bỏ 19/12/2026).
Tên mục tiếng Việt lấy từ trang Apple Việt Nam (xem research.md); "Chế độ tối thích ứng" mới thấy ở bản tóm tắt: cần đối chiếu máy thật.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Safari tự làm tối trang web nền trắng trên iOS 27.3',
     slug='safari-toi-trang-web',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'iOS 27.3 (Apple, 14/12/2026) thêm Adaptive Dark Mode cho Safari: tự áp chế độ tối cho trang web không có chế độ tối '
                '(support.apple.com/en-us/149076; hướng dẫn bật trên trang Apple "Customize your Safari settings on iPhone").',
         'vn': 'Người Việt hay lướt web ban đêm; trang Apple Việt Nam đã có hướng dẫn tiếng Việt (support.apple.com/vi-vn/guide/iphone/iphb3100d149/ios).',
     },
     hook_q='Ban đêm lướt web bị chói vì nền trắng, bạn làm sao cho dịu mắt?',
     ket='luu',
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: clip AI người đàn ông nằm trong phòng tối, nheo mắt vì ánh sáng trắng của điện thoại (màn hình mờ, không chữ, không logo); '
                 'chữ to "Web trắng chói mắt" do engine đè từ khung 0; từ "ban đêm": đưa tay dụi mắt; câu 2: ánh sáng trên mặt dịu lại.',
     payoff_2s='giây 0-2: người nheo mắt vì màn hình sáng chói trong phòng tối (đúng chuyện câu 1 hỏi); câu 2 (giây 4-8) cho biết cách: Safari tự làm tối trang web')

SAY = ('Chào các bạn, <#0.2#> ban đêm lướt web bị chói vì nền trắng? <#0.2#> '
       'iOS hai mươi bảy chấm ba cho Safari tự làm tối trang web, <#0.2#> ba bước là xong. '
       'Một: <#0.2#> vào Cài đặt, Giao diện, chọn Tối. '
       'Hai: <#0.2#> vào Cài đặt, Ứng dụng, Safari, <#0.2#> bật Chế độ tối thích ứng. '
       'Ba: <#0.2#> mở trang web nền trắng, Safari làm tối trang. '
       'iPhone mười một trở lên cài được iOS hai mươi bảy chấm ba. '
       'Không phải trang web nào cũng làm tối được.')

SHOW = ('Chào các bạn, ban đêm lướt web bị chói vì nền trắng? '
        'iOS 27.3 cho Safari tự làm tối trang web, ba bước là xong. '
        'Một: vào Cài đặt, Giao diện, chọn Tối. '
        'Hai: vào Cài đặt, Ứng dụng, Safari, bật Chế độ tối thích ứng. '
        'Ba: mở trang web nền trắng, Safari làm tối trang. '
        'iPhone 11 trở lên cài được iOS 27.3. '
        'Không phải trang web nào cũng làm tối được.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         # Hình: clip AI Gemini Pro cắt từ 3 video (dem_giuong, cai_dat_tay, may_cu_moi) + 2 clip kho. Chữ to do engine đè (head).
         dict(k='mo', head='Web trắng\n[[chói mắt]]',
              cuts=[dict(clip='aiv_chu_mat', nguoi=True, vat=True),
                    dict(clip='aiv_day_mat', at='ban đêm')]),
         dict(k='ios', head='Safari\n[[tự tối]]',
              cuts=[dict(clip='aiv_anh_diu'),
                    dict(clip='st_dem_giuong', at='ba bước')]),
         dict(k='buoc1', head='Bước 1\n[[Giao diện]]',
              cuts=[dict(clip='aiv_cuon_cai_dat'),
                    dict(clip='aiv_cham_giao_dien', at='Giao diện')]),
         dict(k='buoc2', head='Bước 2\n[[Safari]]',
              cuts=[dict(clip='aiv_cuon_xuong'),
                    dict(clip='aiv_cham_safari', at='Safari'),
                    dict(clip='aiv_gat_bat', at='bật Chế độ')]),
         dict(k='buoc3', head='Bước 3\n[[Mở web]]',
              cuts=[dict(clip='st_trang_trang'),
                    dict(clip='aiv_thu_gian', at='làm tối')]),
         dict(k='may', head='iPhone 11\n[[trở lên]]',
              cuts=[dict(clip='aiv_hai_dt'),
                    dict(clip='aiv_dt_tay_cu', at='cài được')]),
         dict(k='luu_y', head='Có trang\n[[không tối]]',
              cuts=[dict(clip='aiv_nhun_vai')]),
     ])

outro('Lưu video lại, <#0.3#> Dealy hẹn gặp lại các bạn.',
      title='', kicker='', sub='',
      show='Lưu video lại, Dealy hẹn gặp lại các bạn.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_dat_dt_xuong'),
                                  dict(clip='aiv_vay_tay', at='Dealy')])])

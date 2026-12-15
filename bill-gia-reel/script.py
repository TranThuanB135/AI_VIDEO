# -*- coding: utf-8 -*-
"""Video ngắn: "Ảnh chuyển khoản thành công không phải là tiền" (khoảng 32 giây, dọc 9:16).

Bản 1 (13/12/2026), reel đầu tiên viết theo luật 3 giây đầu (SKILL.md, mục "3 giây đầu"):
  - mo_dau='chuyen-cua-ban': người xem là người bán đang cầm hàng, sợ mất tiền;
  - giây 0 là TAY NGƯỜI THẬT giơ điện thoại (clip Pixabay), giây ~1 đổi sang màn hình
    "Chuyển tiền thành công" giơ sát mắt, giây ~2,6 là tay đeo găng gói hàng (Pixabay không có cảnh đưa túi qua quầy): 3 hình trong 3 giây đầu;
  - câu 1 là câu kể, có "bạn", không chữ tiêu đề trên khung đầu.
18 hình khác nhau, không lặp hình, không ảnh tĩnh, không cảnh chủ quay:
  - mk_*  ứng dụng ngân hàng VẼ LẠI kiểu chung (không logo, không tên ngân hàng thật), doc/mockup.py;
  - st_*  clip người/vật thật từ Pixabay, chọn bằng tai_nguyen.py --xem rồi --chon.
Đáp án (màn hình đó chỉ là ảnh sửa được) ở câu 7, khoảng 61% lời đọc; sau đó 2 câu, câu kết đảo
về "thứ duy nhất khách chuyển cho bạn là một tấm ảnh", hình cuối gần giống hình đầu.
1 con số (100 triệu đồng), 0 mốc năm. Nguồn từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Ảnh chuyển khoản thành công không phải là tiền',
     slug='anh-chuyen-khoan-gia',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'sai': 'Nhiều người bán giao hàng khi khách giơ màn hình chuyển khoản thành công, '
                'không mở tài khoản của mình ra xem; công an khuyên không giao hàng chỉ dựa vào ảnh biên lai.',
         'tin': 'Ngày 9/12/2026 Công an xã Xuân Mai (Hà Nội) cảnh báo lừa đảo mua sắm cuối năm, '
                'nhắc không chỉ căn cứ vào ảnh biên lai chuyển khoản (CafeF, theo Báo Pháp luật).',
         'vn': 'Tháng 2/2026 một người bán ở chợ nông sản Sông Hồng (Hưng Yên) bị lừa 100 triệu đồng '
               'bằng ảnh chuyển khoản giả (Tuổi Trẻ, 25/2/2026).',
     },
     hook_kind='ban',
     hook_q='Màn hình chuyển khoản thành công đó có thật không, tiền đã vào chưa?',
     answer_at=7,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: bàn tay người thật giơ điện thoại lên; '
                 'giây ~1: màn hình "Chuyển tiền thành công" giơ sát mắt, rung như đang cầm tay; '
                 'giây ~2,6: bàn tay người thật gói hàng vào túi giấy.')

SAY = ('Khách giơ màn hình chuyển khoản thành công, bạn đưa hàng. '
       'Lô gô ngân hàng, mã giao dịch, giờ chuyển, đủ cả. '
       'Khách đi rồi, bạn mới mở ứng dụng ngân hàng. '
       'Số dư vẫn y như cũ. '
       'Đầu năm nay, một người bán ở chợ Hưng Yên mất một trăm triệu đồng như vậy. '
       'Kẻ gian không cần hack gì cả. '
       'Màn hình đó chỉ là một tấm ảnh, sửa được bằng ứng dụng chỉnh ảnh. '
       'Tiền chỉ thật khi chính ứng dụng ngân hàng của bạn báo tiền vào. '
       'Thứ duy nhất khách chuyển cho bạn là một tấm ảnh.')

SHOW = ('Khách giơ màn hình chuyển khoản thành công, bạn đưa hàng. '
        'Logo ngân hàng, mã giao dịch, giờ chuyển, đủ cả. '
        'Khách đi rồi, bạn mới mở ứng dụng ngân hàng. '
        'Số dư vẫn y như cũ. '
        'Đầu năm nay, một người bán ở chợ Hưng Yên mất 100 triệu đồng như vậy. '
        'Kẻ gian không cần hack gì cả. '
        'Màn hình đó chỉ là một tấm ảnh, sửa được bằng ứng dụng chỉnh ảnh. '
        'Tiền chỉ thật khi chính ứng dụng ngân hàng của bạn báo tiền vào. '
        'Thứ duy nhất khách chuyển cho bạn là một tấm ảnh.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# nguoi=True: cut mở đầu có tay/mặt người thật (luật 3 giây đầu).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_gio_dien_thoai', nguoi=True, cx=0.53),  # giây 0: tay người thật, không chữ
                            dict(clip='mk_bill_gia', own=True, at='màn hình'),
                            dict(clip='st_dua_hang', ss=3.0, cx=0.45, at='bạn đưa')]),
         dict(k='du', cuts=[dict(clip='mk_soi_logo', own=True),
                            dict(clip='mk_soi_gio', own=True, at='giờ chuyển')]),
         dict(k='di', cuts=[dict(clip='st_khach_di', ss=1.0, cx=0.16),
                            dict(clip='mk_mo_app', own=True, at='bạn mới')]),
         dict(k='sodu', clip='mk_so_du_cu', own=True),
         dict(k='cho', cuts=[dict(clip='st_cho'),
                             dict(clip='st_dem_tien', cx=0.38, at='100')]),
         dict(k='hack', head='Không cần [[hack]]', clip='st_go_phim_toi'),
         dict(k='anh', head='Chỉ là [[ảnh]]',
              cuts=[dict(clip='mk_sua_anh', own=True),
                    dict(clip='mk_bill_ra_lo', own=True, at='sửa được')]),
         dict(k='that', cuts=[dict(clip='mk_thong_bao_that', own=True),
                              dict(clip='st_nhin_dien_thoai', cx=0.55, at='của bạn')]),
         dict(k='ket', cuts=[dict(clip='st_khach_ra_cua', ss=4.0, cx=1.0),
                             dict(clip='mk_bill_cuoi', own=True, at='là một')]),
     ])

outro('Bạn kiểm tiền vào bằng cách nào?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_kiem_tien', own=True, head='Bạn kiểm [[thế nào]]?')])

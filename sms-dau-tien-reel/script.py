# -*- coding: utf-8 -*-
"""Video ngắn: "Tin nhắn SMS đầu tiên chỉ có hai chữ Merry Christmas" (khoảng 37 giây, dọc 9:16).

Viết 16/12/2026. HÌNH PHA, chủ chọn ngày 16/12/2026 ("Làm SMS với hình pha"):
  - hình của đúng đề tài chỉ có MỘT: ảnh Neil Papworth của Vodafone (chụp lại 2017, KHÔNG phải cảnh 1992:
    lời đọc và chữ trên hình không nói như thể đó là năm 1992);
  - ảnh chung của thời đó (Commons, CC0/phạm vi công cộng): điện thoại nắp gập, cây Giáng sinh 1992 (ảnh năm 1992);
  - còn lại là clip kho Pixabay (st_*), chỉ PHỤ; không có video thật của sự kiện;
  - không ghi nguồn trên video và trong title.txt; hồ sơ nguồn ở assets/credits.json và research.md;
  - không hỏi người xem, kết bằng câu chốt.
Đáp án (nội dung hai chữ đó là Merry Christmas) ở câu 6. 2 con số (22, 160) + 1 mốc năm (1992).
Nguồn từng câu và mức T/K: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Tin nhắn SMS đầu tiên chỉ có hai chữ Merry Christmas',
     slug='sms-dau-tien',
     era=(1992, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Ngày 3/12/2026 tròn 34 năm kể từ tin nhắn SMS đầu tiên (gửi 3/12/1992, theo Vodafone 04/12/2017) '
                'và Giáng sinh sắp tới. Đây là lý do mỏng (kỷ niệm tròn năm, không phải tin mới), chủ đã chọn làm.',
     },
     hook_kind='dau-tien',
     hook_q='Chỉ hai chữ? Hai chữ nào, và ai gửi cho ai?',
     answer_at=6,
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: bàn tay người thật đang bấm tin nhắn trên điện thoại; '
                 'giây ~1,5: màn hình điện thoại hiện một tin SMS; '
                 'giây ~3: màn hình máy tính đang gõ.')

SAY = ('Tin nhắn đầu tiên trên thế giới chỉ có hai chữ. '
       'Người ta gửi nó đi từ một chiếc máy tính. '
       'Người gửi là Neil Papworth, lập trình viên phần mềm người Anh, mới hai mươi hai tuổi. '
       'Lúc đó anh làm nhà phát triển và kỹ sư thử nghiệm, tạo dịch vụ tin nhắn ngắn cho khách hàng Vodafone. '
       'Người nhận là đồng nghiệp của anh, Richard Jarvis. '
       'Tháng Mười Hai năm một nghìn chín trăm chín mươi hai, tin đó viết: Merry Christmas. '
       'Hồi đó mỗi tin chỉ được dài một trăm sáu mươi ký tự. '
       'Một năm sau, Nokia đưa vào điện thoại tiếng bíp báo có tin nhắn. '
       'Ngày nay lời chúc Merry Christmas vẫn được gửi đi khắp thế giới.')

SHOW = ('Tin nhắn đầu tiên trên thế giới chỉ có hai chữ. '
        'Người ta gửi nó đi từ một chiếc máy tính. '
        'Người gửi là Neil Papworth, lập trình viên phần mềm người Anh, mới 22 tuổi. '
        'Lúc đó anh làm nhà phát triển và kỹ sư thử nghiệm, tạo dịch vụ tin nhắn ngắn cho khách hàng Vodafone. '
        'Người nhận là đồng nghiệp của anh, Richard Jarvis. '
        'Tháng Mười Hai năm 1992, tin đó viết: Merry Christmas. '
        'Hồi đó mỗi tin chỉ được dài 160 ký tự. '
        'Một năm sau, Nokia đưa vào điện thoại tiếng bíp báo có tin nhắn. '
        'Ngày nay lời chúc Merry Christmas vẫn được gửi đi khắp thế giới.')

# nguoi=True: cut mở đầu có tay người thật. anh_papworth = ảnh Vodafone chụp lại 2017 (không phải cảnh 1992);
# anh_* khác = ảnh chung Commons; st_* = clip kho Pixabay (chỉ phụ).
shot(SAY, show=SHOW,
     year_pos=1992,
     beats=[
         dict(k='dau', cuts=[dict(clip='st_tay_nhan', nguoi=True),
                             dict(clip='st_tin_nhan', at='trên thế giới'),
                             dict(clip='st_ban_phim', at='chỉ có hai chữ')]),
         dict(k='may', cuts=[dict(clip='st_may_tinh'),
                             dict(clip='st_man_hinh_may', at='từ một chiếc')]),
         dict(k='gui', cuts=[dict(clip='st_lap_trinh'),
                             dict(img='anh_papworth', at='Neil Papworth'),
                             dict(clip='st_nguoi_anh', at='lập trình viên')]),
         dict(k='lamviec', cuts=[dict(clip='st_test'),
                                 dict(img='anh_650e', at='dịch vụ'),
                                 dict(clip='st_khach_hang', at='ngắn cho khách hàng')]),
         dict(k='nhan', clip='st_dong_nghiep'),
         dict(k='viet', cuts=[dict(clip='st_giang_sinh'),
                              dict(img='anh_cay_1992', at='năm 1992', archive=True),
                              dict(clip='st_thiep_chuc', at='tin đó viết')]),
         dict(k='dai', cuts=[dict(img='anh_mr30'),
                             dict(clip='st_bam_phim', at='chỉ được')]),
         dict(k='bip', cuts=[dict(clip='st_dt_gap'),
                             dict(clip='st_thong_bao', at='tiếng bíp')]),
         dict(k='nay', cuts=[dict(clip='st_nhieu_nguoi'),
                             dict(clip='st_the_gioi', at='khắp thế giới')]),
     ])

outro('Hai chữ chúc mừng đó mở ra cả một thói quen nhắn tin.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='st_qua_giang_sinh')])

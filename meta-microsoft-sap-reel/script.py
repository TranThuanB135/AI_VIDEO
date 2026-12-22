# -*- coding: utf-8 -*-
"""Video ngắn: "Meta chưa nói vì sao sập. Microsoft thì nói: một chương trình nhỏ tự tắt" (~40 giây, dọc 9:16).

Bản 1 (16/12/2026), làm lại theo luật 16/12: KHÔNG hình vẽ, KHÔNG ghi nguồn trên video.
  - mo_dau='chuyen-cua-ban': người xem là người Việt hôm thứ Hai gửi ảnh Messenger không đi;
  - giây 0 là NGƯỜI THẬT trên phố Việt Nam (Nha Trang) đứng bên xe đạp điện nhìn điện thoại, xe máy chạy ngang (clip Pixabay; thay clip tay cầm điện thoại đã dùng quá nhiều ở các reel trước, 16/12/2026), giây ~1,2 điện thoại đang tải, giây ~2,2 người nhìn máy;
  - 6 hình là ảnh chụp THẬT trang Azure status history của đúng sự cố YG6T-SK8 (cuộn trang, do Dealy chụp 16/12/2026);
    16 hình còn lại là clip kho Pixabay, CHỈ làm phụ (người, máy chủ, sân bay chung chung).
Meta chưa công bố nguyên nhân (chỉ nói "sự cố kỹ thuật"): lời đọc nói rõ là chưa công bố, không đoán.
Microsoft đã công bố: chương trình Host Agent tự tắt; dấu hiệu lỗi bộ nhớ; nguyên nhân gốc đang điều tra.
2 con số (hơn 250 chuyến, hơn 11 tiếng), 0 mốc năm. Nguồn từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Meta chưa nói vì sao sập. Microsoft thì nói: một chương trình nhỏ tự tắt',
     slug='meta-microsoft-sap',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': 'Sáng thứ Hai 14/12/2026 Facebook, Messenger, Instagram, WhatsApp trục trặc toàn cầu; cùng đêm 13 rạng 14/12 '
                'dịch vụ lưu trữ Azure của Microsoft sập nhiều vùng gần 11 giờ (trang Azure status history, VTV, AP).',
         'vn': 'Người dùng Việt Nam sáng 14/12 không gửi được ảnh qua Messenger, Facebook báo "Không thể tải ảnh lên" '
               '(VTV 14/12, Báo Lâm Đồng 14/12).',
     },
     hook_kind='ban',
     hook_q='Sao ảnh không gửi được? Máy mình hỏng hay lỗi ở đâu đó?',
     answer_at=6,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: người phụ nữ thật đứng bên xe đạp điện trên phố, xe máy chạy ngang, cô cúi nhìn điện thoại; '
                 'giây ~1,2: điện thoại trong tay đang tải, quay mãi; '
                 'giây ~2,2: người thật nhìn điện thoại, bực bội chờ.')

SAY = ('Sáng thứ Hai, ảnh bạn gửi qua Messenger cứ quay mãi. '
       'Cùng ngày, một hãng bay Ấn Độ hủy hơn hai trăm năm mươi chuyến vì sự cố của Microsoft. '
       'Meta chỉ nhận có sự cố kỹ thuật, còn hỏng ở đâu thì chưa công bố. '
       'Microsoft thì nói rõ: một chương trình nhỏ trên máy chủ lưu trữ cứ tự tắt. '
       'Họ thấy dấu hiệu lỗi bộ nhớ trong đó, còn nguyên nhân gốc vẫn đang điều tra. '
       'Chương trình đó chỉ quản lý máy chủ, nhưng thiếu nó, máy chủ không phục vụ được ai. '
       'Máy ảo và cơ sở dữ liệu dựa vào kho đó cũng đứng theo. '
       'Cách chữa cũng nhỏ thôi: xóa trạng thái chương trình rồi bật lại, không cần khởi động cả máy.')

SHOW = ('Sáng thứ Hai, ảnh bạn gửi qua Messenger cứ quay mãi. '
        'Cùng ngày, một hãng bay Ấn Độ hủy hơn 250 chuyến vì sự cố của Microsoft. '
        'Meta chỉ nhận có sự cố kỹ thuật, còn hỏng ở đâu thì chưa công bố. '
        'Microsoft thì nói rõ: một chương trình nhỏ trên máy chủ lưu trữ cứ tự tắt. '
        'Họ thấy dấu hiệu lỗi bộ nhớ trong đó, còn nguyên nhân gốc vẫn đang điều tra. '
        'Chương trình đó chỉ quản lý máy chủ, nhưng thiếu nó, máy chủ không phục vụ được ai. '
        'Máy ảo và cơ sở dữ liệu dựa vào kho đó cũng đứng theo. '
        'Cách chữa cũng nhỏ thôi: xóa trạng thái chương trình rồi bật lại, không cần khởi động cả máy.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# nguoi=True: cut mở đầu có tay/mặt người thật (luật 3 giây đầu). az_* = ảnh chụp THẬT trang Azure.
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_mo_dau', nguoi=True, cx=0.45),          # giây 0: người thật trên phố Việt Nam, xe máy chạy ngang, không chữ
                            dict(clip='st_anh_quay', at='ảnh bạn'),
                            dict(clip='st_nhin_dt', at='cứ quay')]),
         dict(k='bay', cuts=[dict(clip='st_hang_cho'),
                             dict(clip='st_bang_bay', at='hủy'),
                             dict(clip='az_ds', at='vì sự cố')]),
         dict(k='meta', cuts=[dict(clip='st_facebook'),
                              dict(clip='st_nghi_ngo', at='còn hỏng')]),
         dict(k='ms', cuts=[dict(clip='az_host'),
                            dict(clip='st_phong_may', at='trên máy chủ'),
                            dict(clip='st_bat_tat', at='cứ tự tắt')]),
         dict(k='loi', cuts=[dict(clip='st_ma_nguon'),
                             dict(clip='az_bonho', at='còn nguyên nhân')]),
         dict(k='dap', cuts=[dict(clip='st_may_chu'),
                             dict(clip='st_den_may_chu', at='thiếu nó')]),
         dict(k='keo', cuts=[dict(clip='az_what'),
                             dict(clip='st_trung_tam', at='cơ sở dữ liệu')]),
         dict(k='chua', cuts=[dict(clip='az_gio'),
                              dict(clip='st_go_phim', at='xóa trạng thái'),
                              dict(clip='st_nut_bat_lai', at='rồi bật lại')]),
     ])

outro('Hơn mười một tiếng, bắt đầu từ một chương trình nhỏ tự tắt.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', cuts=[dict(clip='az_xong'),
                                 dict(clip='st_ket', at='một chương trình')])])

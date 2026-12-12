# -*- coding: utf-8 -*-
"""Video ngắn: tấm ảnh của bạn đang được giữ bằng cái gì (khoảng 45 giây, dọc 9:16).

Hình là hoạt hình tự vẽ (fx='storage' trong doc/player.js), mỗi câu một cảnh.
Giữ người xem: câu đầu mở câu hỏi, giữa bài lật ra cái giá, đáp án chỉ có ở đoạn kết,
và đoạn kết vẫn là hình động + phụ đề, không có thẻ thương hiệu đứng yên.

Nguồn của từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Tấm ảnh của bạn nằm ở đâu',
     slug='bo-nho-1956',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

# TÁM CÂU, hình bám theo mốc từng câu (ST_STAGE trong player.js: 0,1,2,3,4,4,5,5).
# Thêm hay bớt câu thì phải sửa ST_STAGE cho khớp.
shot('Tấm ảnh trong điện thoại bạn, năm một nghìn chín trăm năm mươi sáu, '
     'phải cần cỗ máy nặng cỡ một tấn mới giữ nổi. '
     'Năm mươi chiếc đĩa quay, mỗi chiếc rộng hơn sáu mươi phân. '
     'Giờ nó nằm gọn trong một góc con chip, không gì chuyển động. '
     'Bí quyết là những cái bẫy tí hon nhốt electron, tắt máy vẫn còn. '
     'Loại chip chứa dày còn chia mỗi bẫy thành mười sáu mức điện. '
     'Mức càng sát nhau càng dễ đọc nhầm, nên máy phải tự sửa lỗi liên tục. '
     'Nhưng cái bẫy ấy không kín tuyệt đối. '
     'Electron rò dần ra ngoài, máy càng nóng thì rò càng nhanh.',
     show='Tấm ảnh trong điện thoại bạn, năm 1956, '
          'phải cần cỗ máy nặng cỡ một tấn mới giữ nổi. '
          'Năm mươi chiếc đĩa quay, mỗi chiếc rộng hơn 60 phân. '
          'Giờ nó nằm gọn trong một góc con chip, không gì chuyển động. '
          'Bí quyết là những cái bẫy tí hon nhốt electron, tắt máy vẫn còn. '
          'Loại chip chứa dày còn chia mỗi bẫy thành 16 mức điện. '
          'Mức càng sát nhau càng dễ đọc nhầm, nên máy phải tự sửa lỗi liên tục. '
          'Nhưng cái bẫy ấy không kín tuyệt đối. '
          'Electron rò dần ra ngoài, máy càng nóng thì rò càng nhanh.',
     fx='storage',
     year_pos=2026)

outro('Ảnh của bạn không được khắc vào đá. '
      'Nó chỉ đang được giữ, thường là hơn mười năm, chứ không phải mãi mãi. '
      'Tấm quý nhất của bạn đã có bản thứ hai chưa?',
      show='Ảnh của bạn không được khắc vào đá. '
           'Nó chỉ đang được giữ, thường là hơn 10 năm, chứ không phải mãi mãi. '
           'Tấm quý nhất của bạn đã có bản thứ hai chưa?',
      title='',
      kicker='',
      sub='')

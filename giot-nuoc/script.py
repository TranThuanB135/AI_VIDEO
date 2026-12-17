# -*- coding: utf-8 -*-
"""Video ngắn: "Nhỏ một giọt nước lên màn hình, bạn thấy gì?" (khoảng 40 giây, dọc 9:16).

Một ý: màn hình không có chấm vàng, màu vàng được pha trong mắt bạn.
Vật đi xuyên suốt là giọt nước (thành kính lúp). Biên đạo ở scene.js. Nguồn từng câu: research.md.
Kịch bản chủ duyệt 13/12/2026 (kich-ban-duyet.md).
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Nhỏ một giọt nước lên màn hình, bạn thấy gì?',
     slug='giot-nuoc',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'phone': ['File:Hand holding (Unsplash).jpg'],
    'giot_lcd': ['File:WaterdropletLCD.JPG'],
    'sunflower': ['File:Sunflower from Silesia2.jpg'],
})

shot('Thử nhỏ một giọt nước bé xíu lên màn hình điện thoại đang sáng trắng, rồi nhìn thật gần. '
     'Mặt cong của giọt nước biến nó thành một chiếc kính lúp. '
     'Màu trắng bỗng tách ra thành những chấm đỏ, xanh lá và xanh dương nằm sát nhau. '
     'Giọt càng nhỏ, mặt càng cong, nhìn càng được phóng to. '
     'Giờ mở một ảnh màu vàng rồi soi lại, bạn sẽ không tìm thấy chấm vàng nào. '
     'Chỉ chấm đỏ và xanh lá sáng mạnh, còn xanh dương gần như tắt. '
     'Màu vàng ấy không nằm trên màn hình, nó được pha ngay trong mắt bạn.',
     show='Thử nhỏ một giọt nước bé xíu lên màn hình điện thoại đang sáng trắng, rồi nhìn thật gần. '
          'Mặt cong của giọt nước biến nó thành một chiếc kính lúp. '
          'Màu trắng bỗng tách ra thành những chấm đỏ, xanh lá và xanh dương nằm sát nhau. '
          'Giọt càng nhỏ, mặt càng cong, nhìn càng được phóng to. '
          'Giờ mở một ảnh màu vàng rồi soi lại, bạn sẽ không tìm thấy chấm vàng nào. '
          'Chỉ chấm đỏ và xanh lá sáng mạnh, còn xanh dương gần như tắt. '
          'Màu vàng ấy không nằm trên màn hình, nó được pha ngay trong mắt bạn.',
     year_pos=2026,
     beats=[
         dict(k='land', img='phone', head='Nhỏ một giọt\nlên màn hình,\nbạn [[thấy gì?]]'),
         dict(k='real', img='giot_lcd', head='Giọt nước thành\n[[kính lúp]]'),
         dict(k='split', img='phone', head='Màu trắng\n[[tách làm ba]]'),
         dict(k='size', img='phone', head='Giọt càng nhỏ,\n[[phóng càng to]]'),
         dict(k='yellow', img='phone', imgs=['sunflower'], head='Thử ảnh vàng:\n[[chấm vàng đâu?]]'),
         dict(k='two', img='phone', imgs=['sunflower'], head='Chỉ có\n[[đỏ]] và [[xanh lá]]'),
         dict(k='mix', img='phone', imgs=['sunflower'], head='Vàng được pha\n[[trong mắt bạn]]'),
     ])

outro('Máy bạn soi ra chấm hình gì: vạch thẳng, hình tròn hay hình thoi?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', head='Máy bạn soi ra\n[[chấm hình gì?]]')])

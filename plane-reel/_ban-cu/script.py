# -*- coding: utf-8 -*-
"""Video ngắn: "Quên bật chế độ máy bay, máy bay có rơi không?" (khoảng 50 giây, dọc 9:16).

Điều người xem tưởng sai: một chiếc điện thoại quên tắt sóng là đủ làm rơi máy bay, và lệnh cấm gọi
là vì máy bay. Hình: ảnh thật; chiếc điện thoại đang phát sóng đi xuyên các cảnh. Biên đạo ở scene.js.
Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Quên bật chế độ máy bay, máy bay có rơi không?',
     slug='quen-che-do-may-bay',
     era=(1966, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'vna': ['File:VN-A866@PEK (20190529142608).jpg'],
    'radio': ['File:Tonepet boys transistor radio ca 1950s Made in Japan.jpg'],
    'panel': ['File:Flight training cockpit-0.jpg'],
    'seat': ['File:Airplane Window (Unsplash).jpg'],
    'tower': ['File:Georgia, Abkhazia, Pitsunda, Picunda - Cellular antenna mast (Pitsunda) cell site - cell tower WMID6970663.jpg'],
    'navajo': ['File:VH-OCF Piper PA-31-350 Navajo 01.jpg'],
    'night': ['File:Flight training cockpit-3.jpg'],
    'window': ['File:Airplane window sunset (Unsplash).jpg'],
    'phone': ['File:Hand holding Smartphone.jpg'],
})

shot('Quên bật chế độ máy bay thì máy bay gần như chắc chắn không rơi. '
     'Nhưng từ năm một nghìn chín trăm sáu mươi sáu, Mỹ đã cấm đồ điện tử trên máy bay, vì đài radio cầm tay từng làm nhiễu thiết bị dẫn đường. '
     'Năm hai nghìn không trăm mười ba, sau chín tháng nghiên cứu, Mỹ cho dùng máy suốt chuyến bay, miễn là bật chế độ máy bay. '
     'Còn lệnh cấm gọi điện trên trời ở Mỹ, là để trạm sóng dưới đất khỏi bị rối. '
     'Vậy mà có một vụ rơi điện thoại bị nêu tên: New Zealand năm hai nghìn không trăm linh ba, máy bay nhỏ, tám người chết. '
     'Lúc hạ cánh, điện thoại phi công đang gọi về nhà, và có thể đã làm sai kim dẫn đường. '
     'Nhưng sóng không phải thứ kéo máy bay xuống quá thấp, điều tra cho rằng phi công nhiều khả năng đã phân tâm. '
     'Ở Việt Nam, dùng điện thoại trên máy bay khi không được phép bị phạt từ ba đến năm triệu đồng.',
     show='Quên bật chế độ máy bay thì máy bay gần như chắc chắn không rơi. '
          'Nhưng từ năm 1966, Mỹ đã cấm đồ điện tử trên máy bay, vì đài radio cầm tay từng làm nhiễu thiết bị dẫn đường. '
          'Năm 2013, sau chín tháng nghiên cứu, Mỹ cho dùng máy suốt chuyến bay, miễn là bật chế độ máy bay. '
          'Còn lệnh cấm gọi điện trên trời ở Mỹ, là để trạm sóng dưới đất khỏi bị rối. '
          'Vậy mà có một vụ rơi điện thoại bị nêu tên: New Zealand năm 2003, máy bay nhỏ, tám người chết. '
          'Lúc hạ cánh, điện thoại phi công đang gọi về nhà, và có thể đã làm sai kim dẫn đường. '
          'Nhưng sóng không phải thứ kéo máy bay xuống quá thấp, điều tra cho rằng phi công nhiều khả năng đã phân tâm. '
          'Ở Việt Nam, dùng điện thoại trên máy bay khi không được phép bị phạt từ 3 đến 5 triệu đồng.',
     year_pos=2026,
     beats=[
         dict(k='land', img='vna', head='Quên chế độ bay,\ncó [[rơi]] không?'),
         dict(k='radio', img='radio', imgs=['panel'], head='Cấm từ thời\n[[đài radio]]'),
         dict(k='allow', img='seat', head='Được dùng,\n[[có điều kiện]]'),
         dict(k='tower', img='tower', head='Cấm gọi là vì\n[[dưới đất]]'),
         dict(k='crash', img='navajo', head='Một vụ rơi\n[[có thật]]'),
         dict(k='call', img='night', head='Cuộc gọi\n[[về nhà]]'),
         dict(k='verdict', img='window', head='Điều tra\nnói [[khác]]'),
         dict(k='fine', img='vna', head='Ở Việt Nam,\n[[phạt tiền]] thật'),
     ])

outro('Chuyến bay gần nhất, bạn có chắc mình đã bật chế độ máy bay chưa?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', head='Chuyến gần nhất,\nbạn [[bật]] chưa?')])

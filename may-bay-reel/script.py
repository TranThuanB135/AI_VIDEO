# -*- coding: utf-8 -*-
"""Video ngắn: "Quên chế độ máy bay, chuyến bay có gặp nguy không?" (khoảng 40 giây, dọc 9:16).

Viết lại `plane-reel/` theo luật video ngắn 12/12/2026:
  - câu 1 dưới 12 từ, chỉ hỏi; đáp án tới câu 5;
  - bỏ ba mốc năm 1966/2013/2002, cả video còn 2 con số (30 cm, 3–5 triệu) và 0 mốc năm;
  - mức phạt ở Việt Nam lên giữa bài thay vì câu cuối;
  - 3 beat hình tự làm (sơ đồ trạm sóng, đồng hồ lệch kim, giao diện bật chế độ máy bay vẽ lại).
Biên đạo ở scene.js. Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Quên chế độ máy bay, chuyến bay có gặp nguy không?',
     slug='quen-che-do-may-bay-v3',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Bản dựng thử: giọng edge-tts miễn phí, không tốn credit.
     # Đăng thật thì xóa dòng voice này để về giọng Cừu Ngộ Đạo (11max, khoảng 760 credit).
     voice='vi-VN-NamMinhNeural',
     topic_why={
         'sai': 'Nhiều người lên máy bay vẫn quên bật chế độ máy bay.',
         'vn': 'Ở Việt Nam dùng thiết bị phát sóng trên tàu bay khi không được phép bị phạt 3–5 triệu đồng; '
               'mùa bay Tết sắp tới.',
     },
     hook_q='Quên bật thì chuyến bay có gặp nguy thật không?',
     answer_at=5)

media({
    'vna': ['File:VN-A866@PEK (20190529142608).jpg'],
    'panel': ['File:Flight training cockpit-0.jpg'],
    'seat': ['File:Airplane Window (Unsplash).jpg'],
    'window': ['File:Airplane window sunset (Unsplash).jpg'],
    'phone': ['File:Hand holding Smartphone.jpg'],
})

shot('Quên chế độ máy bay, chuyến bay có gặp nguy không? '
     'Chuyến nào tiếp viên cũng nhắc, chắc phải có lý do. '
     'Máy bay lướt rất nhanh, điện thoại chưa tắt sóng cứ đòi nối lại từng trạm nó bay qua. '
     'Trong phòng thí nghiệm ở Anh, sóng mạnh như điện thoại cách ba mươi phân làm gần hết đồng hồ máy bay nhỏ chỉ sai. '
     'Nhưng ngoài đời, hai nghiên cứu ở Mỹ không tìm ra bằng chứng sóng điện thoại làm nhiễu máy bay. '
     'Cái giá thật nằm ở chỗ khác: ở Việt Nam, dùng thiết bị phát sóng trên tàu bay khi không được phép bị phạt ba đến năm triệu đồng. '
     'Ngồi vào ghế, vuốt màn hình xuống, chạm hình máy bay. '
     'Nhớ một câu: thắt dây an toàn là tắt sóng.',
     show='Quên chế độ máy bay, chuyến bay có gặp nguy không? '
          'Chuyến nào tiếp viên cũng nhắc, chắc phải có lý do. '
          'Máy bay lướt rất nhanh, điện thoại chưa tắt sóng cứ đòi nối lại từng trạm nó bay qua. '
          'Trong phòng thí nghiệm ở Anh, sóng mạnh như điện thoại cách 30 cm làm gần hết đồng hồ máy bay nhỏ chỉ sai. '
          'Nhưng ngoài đời, hai nghiên cứu ở Mỹ không tìm ra bằng chứng sóng điện thoại làm nhiễu máy bay. '
          'Cái giá thật nằm ở chỗ khác: ở Việt Nam, dùng thiết bị phát sóng trên tàu bay khi không được phép bị phạt 3–5 triệu đồng. '
          'Ngồi vào ghế, vuốt màn hình xuống, chạm hình máy bay. '
          'Nhớ một câu: thắt dây an toàn là tắt sóng.',
     year_pos=2026,
     beats=[
         dict(k='hook', img='vna', head='Quên chế độ\nmáy bay thì\n[[sao]]?'),
         dict(k='remind', img='seat', head='Chuyến nào\ncũng [[nhắc]]'),
         dict(k='hunt', img='window', own=True, head='Máy cứ đòi\n[[nối từng trạm]]'),
         dict(k='lab', img='panel', own=True, head='Trong phòng\nthí nghiệm:\n[[kim chỉ sai]]'),
         dict(k='study', img='panel', head='Ngoài đời:\n[[chưa thấy]]\nbằng chứng'),
         dict(k='fine', img='vna', head='Ở Việt Nam:\n[[bị phạt]]'),
         dict(k='howto', img='phone', own=True, head='Vuốt xuống,\nchạm [[máy bay]]'),
         dict(k='motto', img='window', head='Thắt dây,\n[[tắt sóng]]'),
     ])

outro('Tết này bay về quê, bạn có hay quên không?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', head='Tết này bay,\nbạn có hay\n[[quên]] không?')])

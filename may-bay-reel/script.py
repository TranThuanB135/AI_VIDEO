# -*- coding: utf-8 -*-
"""Video ngắn: "Chế độ máy bay" bản 4 (khoảng 38 giây, dọc 9:16).

Bản 3 (12/12/2026) viết theo luật móc câu; bản 4 (13/12/2026) viết lại theo công thức video viral
đã xem tận mắt (SKILL.md mục "Công thức video viral"):
  - câu 1 là câu KỂ đặt người xem vào tình huống ("bạn"), không hỏi, khung đầu không chữ tiêu đề;
  - câu ngắn 6–12 tiếng, mỗi câu một cảnh (khoảng 2–3,5 giây);
  - đáp án (cái giá thật là tiền phạt) tới ở khoảng 60% lời đọc, sau đó một cảnh làm ngay và câu kết đảo;
  - vẫn 2 con số (30 cm, 3–5 triệu đồng), 0 mốc năm; tiêu đề trên hình tối đa 4 tiếng.
Biên đạo ở scene.js (dùng lại các cảnh của bản 3; câu dài được chia thành hai beat cùng cảnh).
Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Điện thoại không làm rơi máy bay, nhưng làm bạn mất tiền',
     slug='quen-che-do-may-bay-v4',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Bản dựng thử: giọng edge-tts miễn phí, không tốn credit.
     # Đăng thật thì xóa dòng voice này để về giọng Cừu Ngộ Đạo (11max, khoảng 640 credit).
     voice='vi-VN-NamMinhNeural',
     topic_why={
         'sai': 'Nhiều người lên máy bay vẫn quên bật chế độ máy bay.',
         'vn': 'Ở Việt Nam dùng thiết bị phát sóng trên tàu bay khi không được phép bị phạt 3–5 triệu đồng; '
               'mùa bay Tết sắp tới.',
     },
     hook_kind='ban',
     hook_q='Điện thoại còn sóng trên máy bay thì có sao không?',
     answer_at=9)

media({
    'vna': ['File:VN-A866@PEK (20190529142608).jpg'],
    'panel': ['File:Flight training cockpit-0.jpg'],
    'seat': ['File:Airplane Window (Unsplash).jpg'],
    'window': ['File:Airplane window sunset (Unsplash).jpg'],
    'phone': ['File:Hand holding Smartphone.jpg'],
})

shot('Bạn vừa ngồi xuống ghế, điện thoại vẫn còn sóng. '
     'Tiếp viên nhắc lần nữa, bạn để lát làm. '
     'Máy bay đang lướt rất nhanh. '
     'Điện thoại cứ đòi nối từng trạm nó bay qua. '
     'Trong phòng thí nghiệm ở Anh, sóng mạnh làm kim đồng hồ chỉ sai. '
     'Mạnh cỡ một chiếc điện thoại cách ba mươi phân. '
     'Nhưng ngoài đời, chưa có bằng chứng nó làm nhiễu máy bay. '
     'Cái giá thật nằm ở chỗ khác. '
     'Ở Việt Nam, phát sóng trên tàu bay khi không được phép là bị phạt. '
     'Từ ba đến năm triệu đồng. '
     'Thắt dây xong, vuốt màn hình xuống, chạm hình máy bay. '
     'Máy bay thì không sao, ví của bạn mới có sao.',
     show='Bạn vừa ngồi xuống ghế, điện thoại vẫn còn sóng. '
          'Tiếp viên nhắc lần nữa, bạn để lát làm. '
          'Máy bay đang lướt rất nhanh. '
          'Điện thoại cứ đòi nối từng trạm nó bay qua. '
          'Trong phòng thí nghiệm ở Anh, sóng mạnh làm kim đồng hồ chỉ sai. '
          'Mạnh cỡ một chiếc điện thoại cách 30 cm. '
          'Nhưng ngoài đời, chưa có bằng chứng nó làm nhiễu máy bay. '
          'Cái giá thật nằm ở chỗ khác. '
          'Ở Việt Nam, phát sóng trên tàu bay khi không được phép là bị phạt. '
          'Từ 3–5 triệu đồng. '
          'Thắt dây xong, vuốt màn hình xuống, chạm hình máy bay. '
          'Máy bay thì không sao, ví của bạn mới có sao.',
     year_pos=2026,
     beats=[
         dict(k='hook', img='vna'),                                      # khung đầu: không chữ tiêu đề
         dict(k='remind', img='seat', head='Để [[lát làm]]'),
         dict(k='hunt', img='window', own=True),
         dict(k='hunt', img='window', own=True, head='[[Nối từng trạm]]'),
         dict(k='lab', img='panel', own=True, head='[[Kim chỉ sai]]'),
         dict(k='lab', img='panel', own=True, head='[[30 cm]]'),
         dict(k='study', img='panel', head='[[Chưa có]] bằng chứng'),
         dict(k='fine', img='vna'),
         dict(k='fine', img='vna', head='[[Bị phạt]]'),
         dict(k='fine', img='vna', head='[[3–5 triệu]]'),
         dict(k='howto', img='phone', own=True, head='Chạm [[máy bay]]'),
         dict(k='fine', img='vna', head='Ví bạn [[mới sao]]'),
     ])

outro('Tết này bay về quê, bạn có hay quên không?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', head='Bạn có [[hay quên]]?')])

# -*- coding: utf-8 -*-
"""Video ngắn: "Tab ẩn danh không giấu bạn khỏi Google" (khoảng 35 giây, dọc 9:16).

Viết theo công thức video viral 13/12/2026 (SKILL.md, mẫu may-bay-reel bản 4):
  - câu 1 là câu KỂ đặt người xem vào tình huống ("bạn" mở tab ẩn danh tìm quà), khung đầu không chữ tiêu đề;
  - câu ngắn 6–12 tiếng, mỗi câu một cảnh;
  - đáp án (Google và trang web vẫn thu dữ liệu như thường) tới ở câu 7, khoảng 53% lời đọc;
  - sau đáp án: vụ kiện ở Mỹ, dữ liệu bị xóa, rồi câu kết đảo về món quà;
  - 0 con số, 0 mốc năm; tiêu đề trên hình tối đa 4 tiếng.
Biên đạo ở scene.js. Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Tab ẩn danh không giấu bạn khỏi Google',
     slug='tab-an-danh-google',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Bản dựng thử: giọng edge-tts miễn phí, không tốn credit.
     # Đăng thật thì xóa dòng voice này để về giọng Cừu Ngộ Đạo (11max, khoảng 550 credit).
     voice='vi-VN-NamMinhNeural',
     topic_why={
         'sai': 'Nhiều người tin tab ẩn danh giấu mình khỏi mọi người, kể cả Google; '
                'chính trang trợ giúp Chrome nói việc thu dữ liệu của trang web và Google không đổi.',
     },
     hook_kind='ban',
     hook_q='Tab ẩn danh giấu chuyện tìm quà khỏi ai, và không giấu khỏi ai?',
     answer_at=7)

media({
    'phone': ['File:Hand holding Smartphone.jpg'],
    'google': ['File:Google Logo on Pixel 3 XL Android Phone (46195395115).jpg'],
    'sunset': ['File:Hand holding iphone with a setting sun (Unsplash).jpg'],
})

SAY = ('Bạn mở tab ẩn danh tìm một món quà bí mật. '
       'Đóng tab lại, lịch sử trống trơn. '
       'Bạn nghĩ mình vừa tàng hình trên mạng. '
       'Nhưng ngay trên trang ẩn danh có một dòng chữ nhỏ. '
       'Ít ai chịu đọc kỹ dòng chữ đó. '
       'Ẩn danh chỉ giúp máy của bạn không lưu lại dấu vết. '
       'Google và các trang bạn vào vẫn thu dữ liệu như thường. '
       'Google từng bị kiện ở Mỹ vì chuyện này. '
       'Họ đồng ý xóa hàng loạt dữ liệu duyệt web ẩn danh. '
       'Người nhà không biết, nhưng Google thì biết.')

shot(SAY, show=SAY,
     year_pos=2026,
     beats=[
         dict(k='hook', img='phone', own=True),                          # khung đầu: không chữ tiêu đề
         dict(k='close', img='phone', own=True),                         # trang Lịch sử vẽ trên màn hình đã là chữ
         dict(k='ghost', img='sunset'),
         dict(k='page', img='phone', own=True, head='Dòng [[chữ nhỏ]]'),
         dict(k='magnify', img='phone', own=True),
         dict(k='local', img='phone', own=True),
         dict(k='collect', img='google', head='Google [[vẫn thấy]]'),
         dict(k='court', img='google'),
         dict(k='wipe', img='google', own=True, head='Đồng ý [[xóa]]'),
         dict(k='end', img='phone'),
     ])

outro('Bạn từng mở ẩn danh để giấu chuyện gì?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', head='Bạn giấu [[chuyện gì]]?')])

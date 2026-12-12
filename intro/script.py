# -*- coding: utf-8 -*-
"""Video ngắn giới thiệu kênh — khổ dọc 9:16, khoảng 25 giây.

Hình là HOẠT HÌNH tự vẽ (fx='teardown' trong doc/player.js), không dùng ảnh tư liệu:
chiếc điện thoại tách thành bốn lớp — kính màn hình, con chip, cụm camera, viên pin.

Bốn dữ kiện trong lời đọc đều lấy từ research.md của các phim đã làm, xem intro/research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Giới thiệu kênh',
     slug='gioi-thieu-kenh',
     era=(2025, 2026),          # video ngắn không có thanh thời gian, chỉ cần một khoảng hợp lệ
     marks=[],
     brand='Dealy',
     site='dealy.com.vn',
     logo='dealy-logo.svg',
     cta=['Chuyện về con chip, màn hình, bàn phím, camera, viên pin'],
     follow='THEO DÕI KÊNH')

# BỐN CÂU ĐẦU, MỖI CÂU MỘT LỚP — hình động bám theo mốc từng câu (tdSlot trong player.js),
# nên thêm hay bớt câu đều được, miễn là bốn câu đầu vẫn theo đúng thứ tự
# kính màn hình → con chip → cụm camera → viên pin. Câu thứ năm là nhịp kết, sáng đều cả bốn lớp.
shot('Trong tay bạn có một tấm kính với hơn sáu triệu đèn màu phía sau. '
     'Một con chip với những chi tiết nhỏ hơn cả một con virus. '
     'Một cụm camera mà mỗi ô chỉ đo một màu, hai màu kia là đoán. '
     'Và một viên pin từng đắt hơn gấp trăm lần so với bây giờ. '
     'Mỗi thứ là một câu chuyện dài mấy chục năm.',
     show='Trong tay bạn có một tấm kính với hơn 6 triệu đèn màu phía sau. '
          'Một con chip với những chi tiết nhỏ hơn cả một con virus. '
          'Một cụm camera mà mỗi ô chỉ đo một màu, hai màu kia là đoán. '
          'Và một viên pin từng đắt hơn gấp trăm lần so với bây giờ. '
          'Mỗi thứ là một câu chuyện dài mấy chục năm.',
     fx='teardown',
     year_pos=2026)

outro('Kênh này kể những câu chuyện đó bằng tiếng Việt, '
      'và mọi con số đều đối chiếu nguồn công khai. '
      'Bạn muốn nghe về món đồ nào tiếp theo?',
      title='Dealy',
      kicker='PHIM TÀI LIỆU CÔNG NGHỆ',
      sub='Những câu chuyện phía sau món đồ bạn đang dùng')

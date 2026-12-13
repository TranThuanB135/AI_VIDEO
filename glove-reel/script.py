# -*- coding: utf-8 -*-
"""Video ngắn: "Vì sao đeo găng thì màn hình không nhận?" (khoảng 25 giây, dọc 9:16).

Điều người xem tưởng sai: màn hình không ăn thì cứ ấn mạnh hơn. Công thức thử từ viral/so-mau.md:
mở giữa hành động, có chữ từ giây đầu, cho thấy thứ mắt không thấy (lưới điện), ngắn, hết việc là hết.
Biên đạo ở scene.js. Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Vì sao đeo găng thì màn hình không nhận?',
     slug='deo-gang-bam-man-hinh',
     era=(2010, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'phone': ['File:Hand holding (Unsplash).jpg'],
    'glove': ['File:A worn sheep leather glove.jpg'],
    'finger': ['File:Hand, fingers - back.jpg'],
    'sausage': ['File:Sausages on a Grill.jpg'],
    'snow': ['File:Heavy snow in Seoul, 4 Jan. 2010 - Covered the park with snow.jpg'],
})

shot('Đeo găng vào, bạn ấn mạnh mấy màn hình cũng trơ ra. '
     'Vì nó không đo lực, nó dò điện. '
     'Dưới mặt kính là một lưới điện trong suốt. '
     'Ngón tay dẫn điện, chạm vào là lưới biết ngay. '
     'Găng dày đẩy ngón ra xa, lưới gần như không thấy gì. '
     'Nên mùa đông năm hai nghìn không trăm mười, người Hàn Quốc từng bấm iPhone bằng xúc xích. '
     'Muốn khỏi tháo găng, chọn loại có sợi dẫn điện ở đầu ngón.',
     show='Đeo găng vào, bạn ấn mạnh mấy màn hình cũng trơ ra. '
          'Vì nó không đo lực, nó dò điện. '
          'Dưới mặt kính là một lưới điện trong suốt. '
          'Ngón tay dẫn điện, chạm vào là lưới biết ngay. '
          'Găng dày đẩy ngón ra xa, lưới gần như không thấy gì. '
          'Nên mùa đông năm 2010, người Hàn Quốc từng bấm iPhone bằng xúc xích. '
          'Muốn khỏi tháo găng, chọn loại có sợi dẫn điện ở đầu ngón.',
     year_pos=2026,
     beats=[
         dict(k='stuck', img='phone', imgs=['glove'], head='Đeo găng,\nbấm [[không ăn]]'),
         dict(k='force', img='phone', imgs=['glove'], head='Ấn mạnh\ncũng [[vô ích]]'),
         dict(k='grid', img='phone', head='Dưới kính là\n[[lưới điện]]'),
         dict(k='touch', img='phone', imgs=['finger'], head='Ngón trần:\n[[nhận ngay]]'),
         dict(k='block', img='phone', imgs=['glove'], head='Đeo găng:\n[[quá xa]]'),
         dict(k='sausage', img='snow', imgs=['sausage', 'phone'], head='Bấm iPhone\nbằng [[xúc xích]]'),
         dict(k='tip', img='phone', imgs=['glove'], head='Găng cảm ứng\ncó [[sợi dẫn điện]]'),
     ])

outro('Găng của bạn có bấm được không?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', imgs=['glove'], head='Găng của bạn\n[[bấm được]] không?')])

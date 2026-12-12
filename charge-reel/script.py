# -*- coding: utf-8 -*-
"""Video ngắn: "Đang sạc, bạn để điện thoại ở đâu?" (khoảng 40 giây, dọc 9:16).

Hai cú lật: (1) bạn sợ cắm qua đêm, nhưng thứ đáng lo là chỗ nóng;
(2) quá 35 độ có thể hao pin vĩnh viễn kể cả khi không cắm sạc.
Hình: mỗi câu một ảnh thật nhận ra được; cây nhiệt kế bay xuyên các cảnh (scene.js).
Nguồn của từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Đang sạc, bạn để điện thoại ở đâu?',
     slug='dang-sac-de-dau',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'dead': ['File:Dead battery (Unsplash).jpg'],
    'bed': ['File:Messy bed and closed blinds (Unsplash).jpg'],
    'alarm': ['File:Roman numerals on alarm clock (Unsplash).jpg'],
    'sunphone': ['File:Hand holding iphone with a setting sun (Unsplash).jpg'],
    'thermo': ['File:CelsiusKelvinThermometer.jpg'],
    'car': ['File:In the morning traffic (Unsplash).jpg'],
    'pillow': ['File:Stockholm, Sweden (Unsplash PIQCA1ReSgU).jpg'],
    'desk': ['File:White work table with notes, smartphone and laptop (Unsplash).jpg'],
    'room': ['File:NY loft bedroom (Unsplash).jpg'],
    'hotel': ['File:Hotel bedroom windows (Unsplash).jpg'],
    'books': ['File:Books, pencils, laptop, and iphone on a desk (Unsplash).jpg'],
    'night': ['File:Bedroom window (Unsplash).jpg'],
})

shot('Bạn sợ cắm sạc qua đêm làm chai pin? '
     'Có thể bạn đang lo nhầm chỗ. '
     'iPhone còn biết tự hoãn sạc đầy tới gần lúc bạn cần dùng. '
     'Thứ nó không tự làm được là bò ra khỏi chỗ nóng. '
     'Theo Apple, pin dễ chịu nhất ở mười sáu đến hai mươi hai độ. '
     'Quá ba mươi lăm độ là có thể hao pin vĩnh viễn, kể cả khi không cắm sạc. '
     'Gối, chăn, ốp dày lại ủ nóng thêm đúng lúc máy đang sạc. '
     'Thấy máy nóng thì tháo ốp, đặt lên bàn thoáng, tránh nắng. '
     'Nhớ một câu: giường để ngủ, bàn để sạc.',
     show='Bạn sợ cắm sạc qua đêm làm chai pin? '
          'Có thể bạn đang lo nhầm chỗ. '
          'iPhone còn biết tự hoãn sạc đầy tới gần lúc bạn cần dùng. '
          'Thứ nó không tự làm được là bò ra khỏi chỗ nóng. '
          'Theo Apple, pin dễ chịu nhất ở 16 đến 22 độ. '
          'Quá 35 độ là có thể hao pin vĩnh viễn, kể cả khi không cắm sạc. '
          'Gối, chăn, ốp dày lại ủ nóng thêm đúng lúc máy đang sạc. '
          'Thấy máy nóng thì tháo ốp, đặt lên bàn thoáng, tránh nắng. '
          'Nhớ một câu: giường để ngủ, bàn để sạc.',
     year_pos=2026,
     beats=[
         dict(k='fear', img='dead', head='Cắm sạc qua đêm\nlàm [[chai pin]]?'),
         dict(k='wrong', img='bed', head='Có thể bạn\n[[lo nhầm chỗ]]'),
         dict(k='wait', img='alarm', head='iPhone biết\n[[tự chờ]]'),
         dict(k='stuck', img='sunphone', head='Nhưng không biết\n[[tự bò đi]]'),
         dict(k='comfort', img='thermo', head='Pin dễ chịu ở\n[[16–22 độ]]'),
         dict(k='over', img='car', head='Quá 35 độ:\ncó thể [[hao mãi]]'),
         dict(k='smother', img='pillow', head='Gối, chăn, ốp\n[[ủ nóng thêm]]'),
         dict(k='fix', img='desk', head='Máy nóng?\n[[Làm 3 việc]]'),
         dict(k='motto', img='room', imgs=['hotel', 'books'], head='Nhớ [[một câu]]'),
     ])

outro('Tối nay, máy bạn sạc ở đâu?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='night', head='Đang sạc,\nbạn để máy\n[[ở đâu]]?')])

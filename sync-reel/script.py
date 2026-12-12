# -*- coding: utf-8 -*-
"""Video ngắn: "Ảnh đã lên mây, sao vẫn mất?" (khoảng 40 giây, dọc 9:16).

Điều người xem tưởng sai: đã đồng bộ lên mây là đã có bản thứ hai.
Hình: mỗi câu một ảnh thật nhận ra được; tấm ảnh hoàng hôn ("ảnh của bạn") bay xuyên các cảnh.
Phần biên đạo riêng nằm ở scene.js. Nguồn của từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Ảnh đã lên mây, sao vẫn mất?',
     slug='anh-len-may',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'sunset': ['File:Ha Long Bay Sunset, Vietnam.jpg'],
    'phone': ['File:Hand holding Smartphone.jpg'],
    'clouds': ['File:Clouds (Unsplash).jpg'],
    'desk': ['File:Gadgets on a desk (Unsplash).jpg'],
    'lake': ['File:Mirror Mirror (Unsplash).jpg'],
    'glass': ['File:Sand Clock.jpg'],
    'drive': ['File:Seagate SRD0NF1 portable hard drive HS1.jpg'],
    'print': ['File:Polaroid picture (Unsplash).jpg'],
})

shot('Bạn xóa ảnh trong máy cho nhẹ, vì nghĩ trên mây vẫn còn. '
     'Nếu đang bật đồng bộ, bản trên mây biến mất cùng lúc. '
     'Máy tính bảng, máy tính cùng tài khoản cũng mất theo. '
     'Vì đó không phải bản thứ hai, mà là tấm gương: bên này xóa, bên kia xóa. '
     'Còn đường lui: mục đã xóa, iCloud giữ ba mươi ngày, Google Photos giữ sáu mươi ngày. '
     'Quá hạn đó là mất vĩnh viễn. '
     'Ảnh quý thì chép thêm ra một chỗ không đồng bộ với ai. '
     'Đồng bộ là soi gương, sao lưu là cất đi.',
     show='Bạn xóa ảnh trong máy cho nhẹ, vì nghĩ trên mây vẫn còn. '
          'Nếu đang bật đồng bộ, bản trên mây biến mất cùng lúc. '
          'Máy tính bảng, máy tính cùng tài khoản cũng mất theo. '
          'Vì đó không phải bản thứ hai, mà là tấm gương: bên này xóa, bên kia xóa. '
          'Còn đường lui: mục đã xóa, iCloud giữ 30 ngày, Google Photos giữ 60 ngày. '
          'Quá hạn đó là mất vĩnh viễn. '
          'Ảnh quý thì chép thêm ra một chỗ không đồng bộ với ai. '
          'Đồng bộ là soi gương, sao lưu là cất đi.',
     year_pos=2026,
     beats=[
         dict(k='del', img='phone', imgs=['sunset'], head='Ảnh đã lên mây,\nsao vẫn [[mất]]?'),
         dict(k='cloud', img='clouds', imgs=['sunset'], head='Bản trên mây\n[[mất theo]]'),
         dict(k='devices', img='desk', imgs=['sunset'], head='Máy khác\ncũng [[mất]]'),
         dict(k='mirror', img='lake', imgs=['sunset'], head='Không phải bản sao,\nlà [[tấm gương]]'),
         dict(k='days', img='glass', head='Còn đường\n[[lấy lại]]'),
         dict(k='gone', img='glass', imgs=['sunset'], head='Quá hạn là\n[[mất hẳn]]'),
         dict(k='keep', img='drive', imgs=['sunset'], head='Cất một bản\n[[không đồng bộ]]'),
         dict(k='motto', img='lake', imgs=['sunset', 'drive'], head='Nhớ [[một câu]]'),
     ])

outro('Ảnh của bạn đang soi gương, hay đã được cất?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='print', imgs=['sunset'],
                  head='Ảnh của bạn\nđang soi gương\nhay [[đã cất]]?')])

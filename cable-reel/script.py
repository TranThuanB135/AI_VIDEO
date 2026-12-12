# -*- coding: utf-8 -*-
"""Video ngắn: "Internet của bạn không ở trên mây" (khoảng 50 giây, dọc 9:16).

Rút từ phim dài ../cable/ (cáp quang biển). Điều người xem tưởng sai: mạng quốc tế đi qua vệ tinh,
nằm "trên mây". Hình: ảnh thật; một xung sáng ("dữ liệu của bạn") chạy xuyên mọi cảnh; máy quay lặn
xuống đáy biển, đi dọc sợi cáp rồi ngoi lên. Biên đạo ở scene.js. Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Internet của bạn không ở trên mây',
     slug='internet-duoi-bien',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'earth': ['File:Pacific Ocean as viewed from GOES-18 on September 23, 2023.jpg'],
    'floor': ['File:Cable observatory network.jpg'],
    'hair': ['File:12 Optical fibers (1).jpg'],
    'tir': ['File:Laser in fibre.jpg'],
    'spool': ['File:Bobine Fibres optiques.jpg'],
    'erbium': ['File:Erbium-doped fiber with green light.jpg'],
    'samples': ['File:Musée des Arts et Métiers - Câbles sous-marins (37545950582).jpg'],
    'shark': ['File:Oahu Sharks (Unsplash).jpg'],
    'chain': ['File:Matthew Wheeler 2014-09-16 (Unsplash xklFhsIvcnA).jpg'],
    'ship': ['File:2024-10-02 01 ILE DE BREHAT (Île de Bréhat) - IMO 9247053.jpg'],
    'grapnel': ['File:Forward Deck of the Great Eastern Cleared for the First Attempt to Grapple for the Lost Cable, August 11th, 1865 MET DP801257.jpg'],
    'cafe': ['File:Newone - people relax with smartphone at cafe in Hanoi.jpg'],
    'clouds': ['File:Clouds (Unsplash).jpg'],
    'phone': ['File:Hand holding Smartphone.jpg'],
})

shot('Bạn tưởng mạng quốc tế bay qua vệ tinh, nhưng khoảng chín mươi chín phần trăm đang đi dưới đáy biển. '
     'Đó là những chớp sáng trong sợi thủy tinh mảnh như tóc, chạm thành lại bật ngược vào trong. '
     'Nhưng thủy tinh trong đến mấy, qua một trăm cây số ánh sáng còn chưa tới một phần trăm. '
     'Nên dọc đáy biển phải đặt máy khuếch đại, ăn điện hàng nghìn vôn gửi từ bờ qua chính sợi cáp. '
     'Kẻ phá cáp không phải cá mập: khoảng hai phần ba sự cố là do tàu cá và mỏ neo. '
     'Đứt rồi thì tàu ra thả móc xuống đáy câu lên, cách người ta đã thử từ năm một nghìn tám trăm sáu mươi lăm. '
     'Đầu năm hai nghìn không trăm hai mươi ba, bốn trong năm tuyến cáp quốc tế của Việt Nam cùng gặp sự cố. '
     'Cái bạn gọi là mây, thật ra là những sợi tóc thủy tinh nằm dưới đáy biển.',
     show='Bạn tưởng mạng quốc tế bay qua vệ tinh, nhưng khoảng 99% đang đi dưới đáy biển. '
          'Đó là những chớp sáng trong sợi thủy tinh mảnh như tóc, chạm thành lại bật ngược vào trong. '
          'Nhưng thủy tinh trong đến mấy, qua 100 cây số ánh sáng còn chưa tới 1%. '
          'Nên dọc đáy biển phải đặt máy khuếch đại, ăn điện hàng nghìn vôn gửi từ bờ qua chính sợi cáp. '
          'Kẻ phá cáp không phải cá mập: khoảng 2/3 sự cố là do tàu cá và mỏ neo. '
          'Đứt rồi thì tàu ra thả móc xuống đáy câu lên, cách người ta đã thử từ năm 1865. '
          'Đầu 2023, bốn trong năm tuyến cáp quốc tế của Việt Nam cùng gặp sự cố. '
          'Cái bạn gọi là mây, thật ra là những sợi tóc thủy tinh nằm dưới đáy biển.',
     year_pos=2026,
     beats=[
         dict(k='space', img='earth', imgs=['floor'], head='Internet của bạn\nkhông ở [[trên mây]]'),
         dict(k='fiber', img='hair', imgs=['tir'], head='Ánh sáng\n[[bị nhốt]] trong sợi'),
         dict(k='fade', img='spool', head='Nhưng ánh sáng\n[[đuối dần]]'),
         dict(k='amp', img='erbium', imgs=['samples'], head='Trạm tiếp sức\n[[dưới đáy biển]]'),
         dict(k='shark', img='shark', imgs=['chain'], head='Thủ phạm\n[[không phải]] cá mập'),
         dict(k='hook', img='ship', imgs=['grapnel'], head='Vá cáp:\n[[thả móc câu]]'),
         dict(k='vn', img='cafe', head='Khi nhiều tuyến\n[[cùng hỏng]]'),
         dict(k='deep', img='clouds', imgs=['floor'], head='"Mây" thật ra\nở [[dưới biển]]'),
     ])

outro('Nếu mạng quốc tế đứt cả tuần, thứ gì trong đời bạn đứng hình đầu tiên?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='phone', head='Đứt một tuần,\nbạn [[kẹt]] ở đâu?')])

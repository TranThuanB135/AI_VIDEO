# -*- coding: utf-8 -*-
"""Video ngắn tin có giải thích: đợt tăng giá card đồ họa Radeon tháng 12 được cho là hoãn, đầu năm sau giá vẫn được cho là tăng và có thể mạnh hơn
(máy ước khoảng 54 giây, dọc 9:16). Viết 25/12/2026, theo duyệt đề tài (de-tai.md điều kiện 11 đến 22), SỬA vòng 2 theo duyệt kịch bản vòng 1 (duyet.md: SỬA, mã 0ff8ad2a12).
Nguồn T: PC Gamer 21/12/2026 (N1) và NoobFeed (trang ghi 25/12/2026, N2), tự tải và đọc 25/12/2026. N3, N4 (Wccftech, mức D), N5 (ChannelGate gốc, chưa mở): không dùng ở lời đọc.
Tiêu đề: "Đợt tăng giá card Radeon tháng 12 được cho là hoãn, đầu năm sau có thể tăng mạnh hơn" (chủ chọn 25/12/2026 phương án A của tieu-de-de-xuat.md, thay tiêu đề chốt ban đầu "AMD hoãn tăng giá card đồ họa dịp cuối năm, nhưng đợt tăng năm 2027 có thể mạnh hơn").
Người duyệt đề tài khuyên đổi (nguồn không thống nhất ai hoãn: PC Gamer và ba bài khác nói hãng làm card hoãn, không phải AMD; tiêu đề nói như sự thật, không "được cho là"):
xem tieu-de-de-xuat.md; chủ quyết cuối. Lời đọc dùng thể bị động, "được cho là", không nói ai hoãn.
CHƯA thu giọng, CHƯA tạo clip, 0 credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Điều kiện: "theo PC Gamer", "được cho là", "nhận định"; hoãn nói bị động, không "AMD hoãn", "hãng đối tác hoãn", "hủy", "AMD xác nhận"; "mạnh hơn" là nhận định của PC Gamer so với đợt dự kiến tháng 12, không con số;
6% và 50% là giá card đồ họa nói chung theo NoobFeed (không riêng Radeon, không ở Việt Nam); không khuyên mua hay chờ; không mốc năm trong lời đọc; "card Radeon" thống nhất;
KHÔNG chữ dẫn nguồn (ChannelGate, PC Gamer, NoobFeed) trên hình; thẻ chữ chỉ 6%, 50%, GDDR6, Radeon và chữ ngắn.
Hình: chỉ cảnh chung (card đồ họa đen trơn không logo, phòng tối đèn dây Giáng sinh, cận chip nhớ trơn, hộp card đen trơn trên kệ) + thẻ chữ vẽ bằng code (phu_hinh.py); không nhân vật cố định, chỉ bàn tay.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Đợt tăng giá card Radeon tháng 12 được cho là hoãn, đầu năm sau có thể tăng mạnh hơn',
     slug='amd-hoan-tang-gia',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'PC Gamer 21/12/2026 (theo bài đăng của ChannelGate, chưa xác nhận): đợt tăng giá card Radeon dự kiến tháng 12 được cho là đã hoãn, đầu năm sau vẫn có đợt tăng; '
                'NoobFeed (trang ghi 25/12/2026): giá card đồ họa tăng thêm khoảng 6% trong tháng 12 và khoảng 50% cả năm 2026 (đã tự đọc cả hai trang 25/12/2026, mức T).',
     },
     hook_q='Giá card đồ họa Radeon có còn tăng nữa không?',
     ket='chot',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI một card đồ họa đen trơn trên bàn, bàn tay xoay card dưới ánh đèn bàn ấm, đèn dây Giáng sinh làm điểm sáng mờ phía sau (khung SÁNG, thấy rõ card, không tối đứng yên), camera tiến vào ngay từ khung đầu; '
                 'chữ to "Radeon [[tăng giá]]?" do engine đè từ khung 0 suốt 3 giây đầu; phụ đề câu 1 từ lúc giọng bắt đầu; '
                 'giây 1,5: cắt sang góc khác của cùng card, vẫn chuyển động; giây 3: cận mặt lưng card, camera trôi sang phải.',
     payoff_2s='giây 0-2: card đồ họa xoay trong tay, đúng chuyện "giá card Radeon có còn tăng nữa không" câu 1 hỏi; câu trả lời (được cho là hoãn, nhưng vẫn tăng đầu năm sau) ở câu 2 và 3')

TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> giá card đồ họa Radeon có còn tăng nữa không? '
       'Theo PC Gamer, <#0.2#> đợt tăng giá card Radeon dự kiến trong tháng mười hai <#0.2#> được cho là hoãn. '
       'Nhưng hoãn chưa phải hết tăng: <#0.2#> đầu năm sau giá vẫn được cho là sẽ tăng, <#0.2#> và PC Gamer nhận định mức tăng có thể mạnh hơn đợt vừa hoãn. '
       'Lý do, <#0.2#> theo PC Gamer, <#0.2#> là giá chip nhớ GDDR sáu đang tăng lại, <#0.2#> gần mức cao nhất hồi tháng ba. '
       'Còn giá card đang bán vẫn tăng: <#0.2#> theo NoobFeed, ở nhiều thị trường, giá nói chung tháng này tăng thêm khoảng sáu phần trăm, <#0.2#> cả năm nay khoảng năm mươi phần trăm. '
       'Riêng giá card nói chung, <#0.2#> NoobFeed cho là đầu năm sau có thể dịu bớt.')

SHOW = ('Chào các bạn, giá card đồ họa Radeon có còn tăng nữa không? '
        'Theo PC Gamer, đợt tăng giá card Radeon dự kiến trong tháng 12 được cho là hoãn. '
        'Nhưng hoãn chưa phải hết tăng: đầu năm sau giá vẫn được cho là sẽ tăng, và PC Gamer nhận định mức tăng có thể mạnh hơn đợt vừa hoãn. '
        'Lý do, theo PC Gamer, là giá chip nhớ GDDR6 đang tăng lại, gần mức cao nhất hồi tháng ba. '
        'Còn giá card đang bán vẫn tăng: theo NoobFeed, ở nhiều thị trường, giá nói chung tháng này tăng thêm khoảng 6%, cả năm nay khoảng 50%. '
        'Riêng giá card nói chung, NoobFeed cho là đầu năm sau có thể dịu bớt.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Radeon [[tăng giá]]?',
              cuts=[dict(clip='g_card0', frm=TINH, to=TINH, vat=True),
                    dict(clip='g_card1', frm=TINH, to=TINH, at='giá'),
                    dict(clip='g_card2', frm=TINH, to=TINH, at='có')]),
         dict(k='hoan', head='Được cho là [[hoãn]]',
              cuts=[dict(clip='g_noel0', frm=TINH, to=TINH),
                    dict(clip='v_hoan0', frm=TINH, to=TINH, at='đợt'),
                    dict(clip='v_hoan1', frm=TINH, to=TINH, at='được')]),
         dict(k='dau', head='Hoãn, chưa [[hết tăng]]',
              cuts=[dict(clip='g_ke0', frm=TINH, to=TINH),
                    dict(clip='v_dau0', frm=TINH, to=TINH, at='đầu'),
                    dict(clip='v_dau1', frm=TINH, to=TINH, at='vẫn'),
                    dict(clip='v_dau2', frm=TINH, to=TINH, at='nhận')]),
         dict(k='nho', head='Chip nhớ [[tăng giá]]',
              cuts=[dict(clip='g_chip0', frm=TINH, to=TINH),
                    dict(clip='g_chip1', frm=TINH, to=TINH, at='là'),
                    dict(clip='v_nho0', frm=TINH, to=TINH, at='GDDR6'),
                    dict(clip='v_nho1', frm=TINH, to=TINH, at='gần')]),
         dict(k='gia', head='Giá bán [[vẫn tăng]]',
              cuts=[dict(clip='g_card3', frm=TINH, to=TINH),
                    dict(clip='v_gia0', frm=TINH, to=TINH, at='theo'),
                    dict(clip='v_gia1', frm=TINH, to=TINH, at='tháng'),
                    dict(clip='v_gia2', frm=TINH, to=TINH, at='cả')]),
         dict(k='giam', head='Có thể [[dịu bớt]]',
              cuts=[dict(clip='g_ke1', frm=TINH, to=TINH),
                    dict(clip='v_giam0', frm=TINH, to=TINH, at='đầu'),
                    dict(clip='v_giam1', frm=TINH, to=TINH, at='dịu')]),
     ])

outro('Tóm lại: <#0.2#> tin hoãn tăng giá Radeon chưa được xác nhận, <#0.2#> còn theo hai trang tin, <#0.2#> giá chip nhớ vẫn đẩy giá card lên. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại: tin hoãn tăng giá Radeon chưa được xác nhận, còn theo hai trang tin, giá chip nhớ vẫn đẩy giá card lên. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='v_ket0', frm=TINH, to=TINH),
                                  dict(clip='v_ket1', frm=TINH, to=TINH, at='chưa'),
                                  dict(clip='v_ket2', frm=TINH, to=TINH, at='chip')]),
             dict(k='chao', cuts=[dict(clip='g_noel1')])])

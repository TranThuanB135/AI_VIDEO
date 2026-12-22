# -*- coding: utf-8 -*-
"""Video ngắn giải thích: Starlink hứa internet vệ tinh 1 Gbps, vệ tinh thế hệ ba (V3) khác gì (mục tiêu 40-50 giây, dọc 9:16). Viết 21/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Chưa duyệt: người viết không tự duyệt (subagent duyệt riêng ghi duyet.md).
Nhân vật: Nhi và Khoa (references/nhan-vat.md), chỉ diễn xuất không nói, ít lộ mặt; bộ đồ riêng của reel này ghi ở tai-nguyen.json.
Nguồn chính (thư SpaceX trên X, PCMag, starlink.com) KHÔNG mở được: lời đọc nói "theo bản tin về thư SpaceX" / "theo các bản tin về kế hoạch vệ tinh thế hệ ba", "tối đa", "được thiết kế để", không khẳng định hơn bản tin.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Starlink: 1 terabit của cả vệ tinh thế hệ ba không phải tốc độ mỗi người',
     slug='starlink-1gbps',
     era=(2026, 2029),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'SpaceX gửi thư ngày 18/12/2026 cho các thượng nghị sĩ Mỹ (chương trình BEAD): vệ tinh V3 có thể đem 1 Gbps cho người dùng toàn Mỹ sớm nhất 2029 '
                '(TeslaNorth 19/12, Drive Tesla Canada 20/12, Aroged 20/12); lãnh đạo Starlink Michael Nicolls nói gần 1 Gbps từ 2027 (X, 19/12).',
         'vn': 'Starlink là mạng vệ tinh nhiều người Việt biết; reel KHÔNG nói gì về Starlink ở Việt Nam vì chưa đọc nguồn nào về việc đó (xem de-tai.md, điểm yếu "chưa gắn Việt Nam").',
     },
     hook_q='Starlink nhắm tới 1 gigabit, vệ tinh thế hệ ba khác gì?',
     ket='chot',
     mo_dau='doan',
     mo_dau_canh='giây 0: clip AI (Khoa, chỉ thấy bàn tay và cẳng tay áo sơ mi denim xanh navy) đặt một điện thoại trơn không logo cạnh laptop tối màu trên bàn gỗ có đèn bàn ấm; chuyển động ngay từ khung đầu; '
                 'chữ to "Starlink [[1 gigabit?]]" do engine đè từ khung 0; phụ đề câu 1 từ lúc giọng bắt đầu (khoảng 0,44 giây).',
     payoff_2s='giây 0-2: tay đặt điện thoại cạnh laptop trên bàn (đúng chuyện "internet" câu 1 nói); mốc và tên vệ tinh do lời đọc và phụ đề nói')

TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> Starlink nhắm tới một gigabit, vậy vệ tinh thế hệ ba khác gì? '
       'Theo bản tin về thư SpaceX gửi thượng nghị sĩ Mỹ, <#0.2#> thế hệ ba có thể đem tốc độ tối đa một gigabit tới toàn nước Mỹ, <#0.2#> sớm nhất năm hai nghìn không trăm hai mươi chín. '
       'Hiện nay, <#0.2#> Starlink ở Mỹ tải xuống khoảng bảy mươi đến hơn ba trăm megabit. '
       'Theo các bản tin về kế hoạch vệ tinh thế hệ ba của SpaceX, <#0.2#> mỗi vệ tinh được thiết kế để tải xuống tổng một terabit mỗi giây, dự kiến gấp khoảng mười lần thế hệ hai. '
       'Nhưng một terabit, tức một nghìn gigabit, là tổng của cả vệ tinh, <#0.2#> không phải tốc độ mỗi người.')

SHOW = ('Chào các bạn, Starlink nhắm tới 1 gigabit, vậy vệ tinh thế hệ ba khác gì? '
        'Theo bản tin về thư SpaceX gửi thượng nghị sĩ Mỹ, thế hệ ba có thể đem tốc độ tối đa 1 gigabit tới toàn nước Mỹ, sớm nhất năm 2029. '
        'Hiện nay, Starlink ở Mỹ tải xuống khoảng 70 đến hơn 300 megabit. '
        'Theo các bản tin về kế hoạch vệ tinh thế hệ ba của SpaceX, mỗi vệ tinh được thiết kế để tải xuống tổng 1 terabit mỗi giây, dự kiến gấp khoảng 10 lần thế hệ hai. '
        'Nhưng 1 terabit, tức 1.000 gigabit, là tổng của cả vệ tinh, không phải tốc độ mỗi người.')

shot(SAY, show=SHOW,
     year_pos=2029,
     beats=[
         dict(k='mo', head='Starlink [[1 gigabit?]]',
              cuts=[dict(clip='s_cs0', frm=TINH, to=TINH, vat=True),
                    dict(clip='v_mo0', frm=TINH, to=TINH, at='nhắm'),
                    dict(clip='v_mo1', frm=TINH, to=TINH, at='vậy')]),
         dict(k='thu', head='Thư [[SpaceX]]',
              cuts=[dict(clip='v_thu0', frm=TINH, to=TINH),
                    dict(clip='v_thu1', frm=TINH, to=TINH, at='gửi'),
                    dict(clip='v_thu2', frm=TINH, to=TINH, at='thế'),
                    dict(clip='v_thu3', frm=TINH, to=TINH, at='đem'),
                    dict(clip='v_thu4', frm=TINH, to=TINH, at='sớm')]),
         dict(k='hien_nay', head='Hiện nay [[70-300]]',
              cuts=[dict(clip='v_now0', frm=TINH, to=TINH),
                    dict(clip='v_now1', frm=TINH, to=TINH, at='khoảng'),
                    dict(clip='v_now2', frm=TINH, to=TINH, at='hơn')]),
         dict(k='v3', head='Vệ tinh [[1 terabit]]',
              cuts=[dict(clip='v_v30', frm=TINH, to=TINH),
                    dict(clip='v_v31', frm=TINH, to=TINH, at='mỗi'),
                    dict(clip='v_v32', frm=TINH, to=TINH, at='tổng'),
                    dict(clip='v_v33', frm=TINH, to=TINH, at='dự'),
                    dict(clip='v_v34', frm=TINH, to=TINH, at='lần')]),
         dict(k='chung', head='Dung lượng [[chung]]',
              cuts=[dict(clip='v_chung0', frm=TINH, to=TINH),
                    dict(clip='v_chung1', frm=TINH, to=TINH, at='tức'),
                    dict(clip='v_chung2', frm=TINH, to=TINH, at='tổng'),
                    dict(clip='v_chung3', frm=TINH, to=TINH, at='không')]),
     ])

outro('Tóm lại, <#0.2#> một gigabit là mục tiêu tối đa, <#0.2#> sớm nhất năm hai nghìn không trăm hai mươi chín, <#0.2#> còn một terabit là tổng dung lượng của cả vệ tinh. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại, 1 gigabit là mục tiêu tối đa, sớm nhất năm 2029, còn 1 terabit là tổng dung lượng của cả vệ tinh. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='v_chot0', frm=TINH, to=TINH),
                                  dict(clip='v_chot1', frm=TINH, to=TINH, at='gigabit'),
                                  dict(clip='v_chot2', frm=TINH, to=TINH, at='còn')]),
             dict(k='chao', cuts=[dict(clip='s_chao')])])

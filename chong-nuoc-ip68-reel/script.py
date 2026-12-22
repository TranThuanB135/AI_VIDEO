# -*- coding: utf-8 -*-
"""Video ngắn giải thích: điện thoại ghi chống nước IP68 có mang đi tắm, đi bơi được không (mục tiêu 40-45 giây, dọc 9:16). Viết 22/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Chưa duyệt: người viết không tự duyệt (subagent duyệt riêng ghi duyet.md).
Nhân vật: Nhi (câu 1, câu 5 vòi sen, đầu câu kết) và Khoa (câu 5 xà phòng, câu kết), chỉ diễn xuất không nói, ít lộ mặt; bộ đồ riêng của reel ghi ở tai-nguyen.json.
Sửa theo duyet.md vòng 1 (22/12/2026): câu 3 chỉ nói số 8 là ngâm; câu 4 thêm 'để yên, không cử động' (Samsung); câu 5 bỏ chữ 'cả'; câu 1 gọn hơn.
Điều kiện duyệt đề tài (de-tai.md): bảo hành chỉ gán cho Apple; nước biển, hồ bơi, xà phòng, áp lực mạnh và phép thử nước ngọt 1,5 mét chỉ gán cho Samsung;
"5 tiếng" là của Apple; không số IP69/HONOR; điện thoại AI không dáng iPhone hay Galaxy; phòng thử là cảnh chung.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='iPhone chịu được nước sâu 6 mét trong 30 phút, nhưng hỏng vì nước thì không được bảo hành',
     slug='chong-nuoc-ip68',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người tưởng điện thoại IP68 mang đi tắm, đi bơi thoải mái; Apple (support.apple.com/HT207043, đọc 22/12/2026) khuyên tránh bơi, tắm, vòi sen và ghi '
                'hỏng do chất lỏng không được bảo hành; Samsung (samsung.com/uk, hai trang hỗ trợ) ghi phép thử là ngâm nước ngọt 1,5 mét 30 phút và dặn tránh nước biển, hồ bơi, xà phòng, áp lực mạnh.',
         'tin': 'GenK 21/12/2026 viết về điện thoại HONOR X9e Pro ghi bốn chuẩn IP66, IP68, IP69, IP69K (chỉ là cái cớ; không vào lời đọc).',
     },
     hook_q='Điện thoại ghi chống nước IP68 thì mang đi tắm, đi bơi được không?',
     ket='viec',
     mo_dau='loi-ich',
     mo_dau_canh='giây 0: clip AI cận bàn tay Nhi cầm một điện thoại trơn, màn hình đang sáng phát video nhiều màu, ngay cạnh vòi sen đang chảy sau tấm kính, hơi nước và giọt nước bám lên màn hình; '
                 'chuyển động ngay từ khung đầu; chữ to "IP68 [[đi tắm?]]" do engine đè từ khung 0 suốt 3 giây đầu; phụ đề câu 1 từ lúc giọng bắt đầu.',
     payoff_2s='giây 0-2: tay cầm điện thoại sáng màn hình sát vòi sen, đúng chuyện "mang đi tắm" câu 1 nói; câu trả lời (Apple khuyên là không) ở câu 2')

TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> điện thoại chống nước IP sáu tám có mang đi tắm, đi bơi được không? '
       'Apple khuyên là không, <#0.2#> dù iPhone từ đời mười hai chịu được nước sâu sáu mét trong ba mươi phút. '
       'Vì số tám trong IP sáu tám chỉ nói máy chịu được khi ngâm trong nước. '
       'Samsung ghi rõ cách thử: <#0.2#> ngâm Galaxy trong nước ngọt, sâu một phẩy năm mét, ba mươi phút, <#0.2#> và để yên, không cử động. '
       'Samsung dặn tránh nước biển, hồ bơi, xà phòng và nước áp lực mạnh, <#0.2#> còn Apple dặn tránh nước áp lực như vòi sen. '
       'Apple còn ghi: <#0.2#> khả năng chống nước giảm dần khi dùng, <#0.2#> và hỏng do chất lỏng thì không được bảo hành.')

SHOW = ('Chào các bạn, điện thoại chống nước IP68 có mang đi tắm, đi bơi được không? '
        'Apple khuyên là không, dù iPhone từ đời 12 chịu được nước sâu 6 mét trong 30 phút. '
        'Vì số 8 trong IP68 chỉ nói máy chịu được khi ngâm trong nước. '
        'Samsung ghi rõ cách thử: ngâm Galaxy trong nước ngọt, sâu 1,5 mét, 30 phút, và để yên, không cử động. '
        'Samsung dặn tránh nước biển, hồ bơi, xà phòng và nước áp lực mạnh, còn Apple dặn tránh nước áp lực như vòi sen. '
        'Apple còn ghi: khả năng chống nước giảm dần khi dùng, và hỏng do chất lỏng thì không được bảo hành.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='IP68 [[đi tắm?]]',
              cuts=[dict(clip='n_tam0', frm=TINH, to=TINH, vat=True),
                    dict(clip='n_tam0b', frm=TINH, to=TINH, at='chống nước'),
                    dict(clip='n_tam1', frm=TINH, to=TINH, at='mang')]),
         dict(k='apple', head='Apple [[khuyên không]]',
              cuts=[dict(clip='n_bien2', frm=TINH, to=TINH),
                    dict(clip='v_6m0', frm=TINH, to=TINH, at='iPhone'),
                    dict(clip='v_6m1', frm=TINH, to=TINH, at='sâu')]),
         dict(k='ip', head='Số 8 [[là ngâm]]',
              cuts=[dict(clip='n_ngam0', frm=TINH, to=TINH),
                    dict(clip='v_ip0', frm=TINH, to=TINH, at='chịu được')]),
         dict(k='samsung', head='Để [[yên]]',
              cuts=[dict(clip='n_cot0', frm=TINH, to=TINH),
                    dict(clip='v_15m0', frm=TINH, to=TINH, at='ngâm'),
                    dict(clip='v_15m1', frm=TINH, to=TINH, at='sâu'),
                    dict(clip='v_15m2', frm=TINH, to=TINH, at='để yên')]),
         dict(k='tranh', head='Nên [[tránh]]',
              cuts=[dict(clip='n_bien0', frm=TINH, to=TINH),
                    dict(clip='n_bien1', frm=TINH, to=TINH, at='hồ bơi'),
                    dict(clip='n_lau0', frm=TINH, to=TINH, at='xà phòng'),
                    dict(clip='n_cot1', frm=TINH, to=TINH, at='áp lực'),
                    dict(clip='n_tam3', frm=TINH, to=TINH, at='Apple')]),
         dict(k='bao_hanh', head='Không [[bảo hành]]',
              cuts=[dict(clip='n_bien3', frm=TINH, to=TINH),
                    dict(clip='n_cot2', frm=TINH, to=TINH, at='giảm'),
                    dict(clip='v_bh0', frm=TINH, to=TINH, at='hỏng')]),
     ])

outro('Lỡ máy bị ướt, <#0.2#> bạn lau bằng vải mềm, để trước quạt mát, <#0.2#> và theo Apple, chờ ít nhất năm tiếng mới cắm sạc. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Lỡ máy bị ướt, bạn lau bằng vải mềm, để trước quạt mát, và theo Apple, chờ ít nhất 5 tiếng mới cắm sạc. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='viec', cuts=[dict(clip='n_tam4', frm=TINH, to=TINH),
                                  dict(clip='n_lau1', frm=TINH, to=TINH, at='lau'),
                                  dict(clip='v_5h0', frm=TINH, to=TINH, at='để'),
                                  dict(clip='v_5h1', frm=TINH, to=TINH, at='chờ')]),
             dict(k='chao', cuts=[dict(clip='n_lau4')])])

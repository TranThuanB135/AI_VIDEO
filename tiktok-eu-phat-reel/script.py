# -*- coding: utf-8 -*-
"""Video ngắn giải thích: vì sao lướt TikTok khó dừng tay, và bốn thiết kế Ủy ban châu Âu nêu tên khi phạt TikTok 1,91 tỷ euro (17/12/2026)
(mục tiêu 45-52 giây, dọc 9:16). Viết 22/12/2026. Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit.
Chưa duyệt: người viết không tự duyệt (subagent duyệt riêng ghi duyet.md). Sửa theo duyet.md và doi-chieu-truoc.md vòng 1 (22/12/2026).
Điều kiện duyệt đề tài (de-tai.md): tin phạt chỉ ở câu 1 và một câu nguồn (câu 4); ít nhất nửa thân bài giải thích cơ chế (câu 2, 3, 5 trên 5 câu thân bài); câu máy đánh bạc đã bỏ để reel dưới 50 giây, có câu lấy từ trang TikTok;
"500 video" là dữ liệu công khai Ủy ban dẫn; câu máy đánh bạc là lời bà Virkkunen; chỉ bốn tính năng; không nói kháng cáo, hạn 5/2027, "lần đầu";
không logo, giao diện TikTok thật, không tòa nhà thật; giọng trung lập.
Nhân vật: Khoa (người lướt điện thoại), chỉ diễn xuất không nói, ít lộ mặt; bộ đồ riêng ghi ở tai-nguyen.json.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='TikTok bị EU phạt 1,91 tỷ euro vì cuộn vô tận và video tự chạy tiếp',
     slug='tiktok-eu-phat',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Ủy ban châu Âu ngày 17/12/2026 phạt TikTok 1,91 tỷ euro theo Đạo luật Dịch vụ số vì thiết kế gây nghiện: cuộn vô tận, tự phát, video ngắn, '
                'trang đề xuất cá nhân hóa cao (thông cáo IP/26/2854, europa.eu; đọc 22/12/2026).',
     },
     hook_q='Vì sao lướt TikTok khó dừng tay, đến mức châu Âu phạt 1,91 tỷ euro?',
     ket='chot',
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: clip AI cận ngón cái Khoa vuốt lên trên một điện thoại trơn, màn hình sáng đổi sang một khung video dọc nhiều màu khác (giao diện chung, không logo); '
                 'chuyển động ngay từ khung đầu; chữ to "Khó [[dừng lướt?]]" do engine đè từ khung 0 suốt 3 giây đầu; phụ đề câu 1 từ lúc giọng bắt đầu.',
     payoff_2s='giây 0-2: ngón tay vuốt và video mới hiện ngay, đúng chuyện "lướt khó dừng tay" câu 1 nói; cơ chế (xem hết là dấu hiệu bạn thích) ở câu 2')

TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> vì sao lướt TikTok khó dừng tay, đến mức châu Âu phạt một phẩy chín mốt tỷ euro? '
       'Theo trang giải thích TikTok viết năm hai nghìn không trăm hai mươi, <#0.2#> không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm. '
       'TikTok còn dựa vào video bạn thích, chia sẻ và tài khoản bạn theo dõi. '
       'Ủy ban châu Âu nêu tên bốn thiết kế: <#0.2#> cuộn vô tận, tự động phát, video ngắn và trang đề xuất cá nhân hóa cao. '
       'Cuộn vô tận là kéo mãi vẫn còn video, <#0.2#> tự động phát là video sau tự chạy, không cần bấm. '
       'Theo dữ liệu công khai mà Ủy ban dẫn, <#0.2#> người dùng có thể xem hơn năm trăm video một ngày.')

SHOW = ('Chào các bạn, vì sao lướt TikTok khó dừng tay, đến mức châu Âu phạt 1,91 tỷ euro? '
        'Theo trang giải thích TikTok viết năm 2020, không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm. '
        'TikTok còn dựa vào video bạn thích, chia sẻ và tài khoản bạn theo dõi. '
        'Ủy ban châu Âu nêu tên bốn thiết kế: cuộn vô tận, tự động phát, video ngắn và trang đề xuất cá nhân hóa cao. '
        'Cuộn vô tận là kéo mãi vẫn còn video, tự động phát là video sau tự chạy, không cần bấm. '
        'Theo dữ liệu công khai mà Ủy ban dẫn, người dùng có thể xem hơn 500 video một ngày.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Khó [[dừng lướt?]]',
              cuts=[dict(clip='t_luot0', frm=TINH, to=TINH, vat=True),
                    dict(clip='t_luot1', frm=TINH, to=TINH, at='lướt'),
                    dict(clip='t_luot2', frm=TINH, to=TINH, at='khó dừng'),
                    dict(clip='v_co0', frm=TINH, to=TINH, at='phạt')]),
         dict(k='xem_het', head='Xem hết [[= quan tâm]]',
              cuts=[dict(clip='t_luot3', frm=TINH, to=TINH),
                    dict(clip='v_het0', frm=TINH, to=TINH, at='không cần'),
                    dict(clip='v_het1', frm=TINH, to=TINH, at='xem hết'),
                    dict(clip='v_het2', frm=TINH, to=TINH, at='dấu hiệu')]),
         dict(k='tin_hieu', head='Tín hiệu [[của bạn]]',
              cuts=[dict(clip='t_tim0', frm=TINH, to=TINH),
                    dict(clip='t_tim1', frm=TINH, to=TINH, at='chia sẻ'),
                    dict(clip='t_tim2', frm=TINH, to=TINH, at='tài khoản')]),
         dict(k='phat', head='Bốn [[thiết kế]]',
              cuts=[dict(clip='v_phat0', frm=TINH, to=TINH),
                    dict(clip='v_phat1', frm=TINH, to=TINH, at='cuộn'),
                    dict(clip='v_phat2', frm=TINH, to=TINH, at='video ngắn'),
                    dict(clip='v_phat3', frm=TINH, to=TINH, at='trang đề xuất')]),
         dict(k='cuon', head='Không có [[điểm dừng]]',
              cuts=[dict(clip='t_tu0', frm=TINH, to=TINH),
                    dict(clip='t_tu1', frm=TINH, to=TINH, at='tự động phát'),
                    dict(clip='t_tu2', frm=TINH, to=TINH, at='không cần')]),
         dict(k='so', head='Hơn [[500 video]]',
              cuts=[dict(clip='t_luot4', frm=TINH, to=TINH),
                    dict(clip='v_500', frm=TINH, to=TINH, at='người dùng')]),
     ])

outro('Tóm lại, <#0.2#> Ủy ban châu Âu cho rằng chính thiết kế làm bạn khó dừng, <#0.2#> và buộc TikTok tắt cuộn vô tận, thêm quãng nghỉ màn hình. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại, Ủy ban châu Âu cho rằng chính thiết kế làm bạn khó dừng, và buộc TikTok tắt cuộn vô tận, thêm quãng nghỉ màn hình. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='t_dem0', frm=TINH, to=TINH),
                                  dict(clip='t_dem1', frm=TINH, to=TINH, at='cho rằng'),
                                  dict(clip='t_dem1b', frm=TINH, to=TINH, at='làm bạn'),
                                  dict(clip='v_sua0', frm=TINH, to=TINH, at='buộc'),
                                  dict(clip='v_sua1', frm=TINH, to=TINH, at='thêm')]),
             dict(k='chao', cuts=[dict(clip='t_dem2')])])

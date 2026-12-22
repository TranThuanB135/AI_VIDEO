# -*- coding: utf-8 -*-
"""Video ngắn: "Robot lộn nhào được, sao cầm cái cốc lại khó?" (khoảng 43 giây, dọc 9:16).

Bản 2 (15/12/2026), viết lại theo luật 3 giây đầu và luật số hình (SKILL.md video-ngan, nhánh
video-ngan-luat-moi). Bản 1 (12 câu, giọng đã tạo ở robot-vung-tay/) trượt các luật: câu 1 không có
"bạn", 4 con số + 1 ngày, đáp án lộ ở câu 4, không có clip người thật ở giây 0.
  - mo_dau='doan': người xem được đoán; câu 1 hỏi thẳng "bạn";
  - giây 0 là TAY NGƯỜI THẬT nhấc cốc cà phê (clip Pixabay, nguoi=True), giây ~0,9 ảnh robot hình người
    thật (Commons), giây ~2,1 thẻ đoán "Lộn nhào / Cầm cốc": 3 hình trong 3 giây đầu;
  - 23 hình khác nhau, không lặp hình; 3 ảnh tĩnh (robot thật, Commons), còn lại là clip Pixabay
    và hình tự vẽ rt_* (doc/canh/robot_tay.py, có nhãn "Hình minh họa").
Đáp án (tay người có khoảng 17.000 đầu dò, tay robot hầu như chỉ biết chạm hay chưa) ở câu 7,
khoảng 53% lời đọc; sau đó 3 câu, câu kết đảo về "lộn nhào được rồi, rửa cái cốc thì còn lâu",
hình cuối là tay người với cái cốc, gần giống hình đầu.
2 con số (Motion 2, 17.000), 0 mốc năm. Nguồn từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Robot lộn nhào được, sao cầm cái cốc lại khó?',
     slug='robot-vung-tay',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'sai': 'Nhiều người xem clip robot lộn nhào, đấm bốc rồi tưởng robot sắp làm được việc nhà; '
                'giới nghiên cứu nói việc cầm nắm khéo léo mới là chỗ khó nhất (UC Berkeley, 27/8/2025).',
         'tin': 'Ngày 10/12/2026 IShowSpeed đá ngã robot hình người ở Thâm Quyến, robot tự đứng dậy; '
                'cùng buổi có robot lộn ngược, nhảy xa (geo.tv, sundayguardianlive.com, robodoor.net).',
         'vn': 'Robot hình người Motion 2 của VinMotion (Việt Nam) ra mắt ở CES 2026 (nguoiquansat.vn 8/1/2026).',
     },
     hook_kind='ban',
     hook_q='Robot lộn nhào, nhảy xa được, vậy sao cầm cái cốc lại khó hơn?',
     answer_at=7,
     mo_dau='doan',
     mo_dau_canh='giây 0: bàn tay người thật nhấc cốc cà phê lên khỏi bàn; '
                 'giây ~0,9: ảnh robot hình người thật, zoom chậm; '
                 'giây ~2,1: hai thẻ "Lộn nhào" và "Cầm cốc", khung vàng nhảy qua lại như đang đoán.')

SAY = ('Bạn đoán xem, robot lộn nhào hay cầm cốc khó hơn? '
       'Mới đây ở Thâm Quyến, robot hình người lộn ngược, chạy, nhảy xa. '
       'IShowSpeed đá ngã một con robot, nó tự bật dậy. '
       'Ở Việt Nam, robot Motion hai của VinMotion cũng đấm bốc, nhảy múa. '
       'Vậy mà theo giới nghiên cứu, cầm cái cốc vẫn cực khó với robot. '
       'Đó là nghịch lý Moravec: việc ta thấy dễ nhất lại khó nhất với máy. '
       'Da tay bạn có khoảng mười bảy nghìn đầu dò cảm giác, như những cảm biến tí hon. '
       'Tay robot thường chỉ có ít cảm biến, hầu như chỉ biết đã chạm hay chưa. '
       'Gây tê đầu ngón tay, chính con người cũng không còn bóp vừa lực. '
       'Nên robot lộn nhào được rồi, nhưng rửa giúp bạn cái cốc thì còn lâu.')

SHOW = ('Bạn đoán xem, robot lộn nhào hay cầm cốc khó hơn? '
        'Mới đây ở Thâm Quyến, robot hình người lộn ngược, chạy, nhảy xa. '
        'IShowSpeed đá ngã một con robot, nó tự bật dậy. '
        'Ở Việt Nam, robot Motion 2 của VinMotion cũng đấm bốc, nhảy múa. '
        'Vậy mà theo giới nghiên cứu, cầm cái cốc vẫn cực khó với robot. '
        'Đó là nghịch lý Moravec: việc ta thấy dễ nhất lại khó nhất với máy. '
        'Da tay bạn có khoảng 17.000 đầu dò cảm giác, như những cảm biến tí hon. '
        'Tay robot thường chỉ có ít cảm biến, hầu như chỉ biết đã chạm hay chưa. '
        'Gây tê đầu ngón tay, chính con người cũng không còn bóp vừa lực. '
        'Nên robot lộn nhào được rồi, nhưng rửa giúp bạn cái cốc thì còn lâu.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# st_* clip Pixabay, anh_* ảnh Commons (tĩnh, tự zoom), mk_* hình tự vẽ (own=True).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='doan', cuts=[dict(clip='st_cam_coc', nguoi=True),          # giây 0: tay người thật, không chữ
                              dict(img='anh_robot_g1', at='robot'),
                              dict(clip='mk_doan', own=True, at='hay')]),
         dict(k='tq', cuts=[dict(clip='st_tham_quyen'),
                            dict(img='anh_robot_trien_lam', at='robot'),
                            dict(clip='mk_nhay_xa', own=True, at='lộn ngược')]),
         dict(k='da', cuts=[dict(clip='mk_bi_da', own=True),
                            dict(img='anh_agibot', at='nó tự')]),
         dict(k='vn', cuts=[dict(clip='st_viet_nam'),
                            dict(clip='mk_dam_boc', own=True, at='VinMotion')]),
         dict(k='coc', cuts=[dict(clip='st_coc_ban'),
                             dict(clip='mk_kep_coc', own=True, at='cực khó')]),
         dict(k='moravec', head='Nghịch lý [[Moravec]]',
              cuts=[dict(clip='st_co_vua'),
                    dict(clip='mk_moravec', own=True, at='việc ta')]),
         dict(k='tay', cuts=[dict(clip='st_ngon_tay'),
                             dict(clip='mk_tay_cham', own=True, at='17.000')]),
         dict(k='robot', cuts=[dict(clip='st_kep_robot'),
                               dict(clip='mk_cham_chua', own=True, at='hầu như')]),
         dict(k='te', cuts=[dict(clip='st_cam_trung'),
                            dict(clip='mk_luc_bop', own=True, at='không còn')]),
         dict(k='ket', cuts=[dict(clip='mk_lon_nhao', own=True),
                             dict(clip='st_rua_coc', at='rửa giúp')]),
     ])

outro('Bạn muốn robot làm việc nhà nào trước?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_viec_nha', own=True, head='Việc nào [[trước]]?')])

# -*- coding: utf-8 -*-
"""Video ngắn: "Quay TV bằng điện thoại thấy sọc chạy, mắt nhìn vẫn bình thường" (khoảng 57 giây, dọc 9:16).

Kịch bản do Claude mây viết 18/12/2026, tự duyệt hai vòng. Câu mở chào người xem (luật anh tran, 18/12/2026).

Hình (theo luật mới, như usb-16tb): clip kho Pixabay (≤ 1/3 thời lượng), clip AI chuyển động (aiv_*), ảnh AI tĩnh
(ai_*, ≤ 1/4 thời lượng, mỗi ảnh ≤ 1,5 giây), ảnh thật Commons (cm_*, máy chọn tệp CC0/phạm vi công cộng), đúng 2 hình vẽ
bằng code (cd_*). Không ảnh chụp màn hình chữ, không hình toàn chữ: chữ chỉ ở phụ đề. Hình AI không chữ, không logo, không tên hãng.
Câu cuối nằm trong outro() (kiểu kết 'luu').
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Quay TV bằng điện thoại thấy sọc chạy, mắt nhìn vẫn bình thường',
     slug='man-hinh-tv-soc',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'sai': 'Người xem thấy sọc trôi khi quay TV bằng điện thoại thì tưởng TV hỏng; màn hình làm mới hình rất nhanh '
                'và camera điện thoại đọc hình từng hàng (Samsung Members CamCyclopedia; Samsung Mỹ; Mi; Insta360; BBC Science Focus).',
     },
     hook_q='Quay TV bằng điện thoại sao lại thấy sọc chạy, TV nhà mình hỏng à?',
     ket='luu',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI tay cầm điện thoại quay TV trong phòng khách, màn điện thoại hiện dải tối trôi ngang trên hình TV; '
                 'giây 4: cận màn điện thoại, vệt đen trôi chậm từ trên xuống.',
     payoff_2s='giây 0-2: chính cảnh người xem hay gặp, điện thoại quay TV thấy sọc, đúng điều câu 1 hỏi')

SAY = ('Chào các bạn, <#0.2#> có bao giờ quay ti vi bằng điện thoại <#0.2#> mà thấy vệt đen chạy ngang màn hình không? '
       'Mắt nhìn ti vi vẫn bình thường thì đừng vội gọi thợ: <#0.3#> sọc chỉ có trong video. '
       'Màn hình thật ra làm mới hình liên tục, <#0.2#> hàng chục lần mỗi giây. '
       'Còn camera điện thoại không chụp cả khung một lúc, <#0.3#> mà đọc từng hàng, từ trên xuống dưới. '
       'Hàng nào trúng lúc màn tắt thì thành vệt tối, <#0.3#> mà nhịp màn với nhịp máy lệch nhau nên vệt cứ trôi. '
       'Giống chụp ảnh cả lớp lần lượt từng hàng, <#0.3#> hàng nào trúng lúc chớp mắt thì hỏng. '
       'Muốn bớt sọc, <#0.2#> vào chế độ chuyên nghiệp của camera, <#0.3#> chỉnh tốc độ chụp chậm lại. '
       'Vân gợn như sóng nước thì khác: <#0.4#> lưới điểm ảnh của ti vi chồng lên lưới của camera, '
       '<#0.3#> lùi ra xa hơn là đỡ.')

SHOW = ('Chào các bạn, có bao giờ quay TV bằng điện thoại mà thấy vệt đen chạy ngang màn hình không? '
        'Mắt nhìn TV vẫn bình thường thì đừng vội gọi thợ: sọc chỉ có trong video. '
        'Màn hình thật ra làm mới hình liên tục, hàng chục lần mỗi giây. '
        'Còn camera điện thoại không chụp cả khung một lúc, mà đọc từng hàng, từ trên xuống dưới. '
        'Hàng nào trúng lúc màn tắt thì thành vệt tối, mà nhịp màn với nhịp máy lệch nhau nên vệt cứ trôi. '
        'Giống chụp ảnh cả lớp lần lượt từng hàng, hàng nào trúng lúc chớp mắt thì hỏng. '
        'Muốn bớt sọc, vào chế độ chuyên nghiệp của camera, chỉnh tốc độ chụp chậm lại. '
        'Vân gợn như sóng nước thì khác: lưới điểm ảnh của TV chồng lên lưới của camera, lùi ra xa hơn là đỡ.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ (trong show) mà hình đó bắt đầu.
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='aiv_quay_tv', vat=True),
                            dict(clip='aiv_soc_can', at='quay TV'),
                            dict(clip='aiv_hai_ben_cu', at='chạy ngang')]),
         dict(k='mat', cuts=[dict(clip='st_xem_tv'),
                             dict(clip='aiv_hai_ben', at='sọc chỉ')]),
         dict(k='chop', cuts=[dict(img='cm_den_nen_led'),
                              dict(clip='aiv_tang_sang', at='làm mới')]),
         dict(k='hang', cuts=[dict(clip='aiv_camera_macro'),
                              dict(img='cm_cam_bien', at='một lúc'),
                              dict(clip='aiv_quet_xuong', at='mà đọc')]),
         dict(k='vet', cuts=[dict(clip='cd_quet_hang'),
                             dict(clip='aiv_den_chop', at='màn tắt'),
                             dict(clip='st_man_hinh_toi', at='mà nhịp')]),
         dict(k='lop', cuts=[dict(img='ai_lop_anh'),
                             dict(clip='aiv_chup_lop', at='lần lượt'),
                             dict(clip='aiv_chup_lop_cu', at='hàng nào')]),
         dict(k='cach', cuts=[dict(clip='st_remote_tv'),
                              dict(clip='aiv_xoay_nut', at='chế độ'),
                              dict(clip='aiv_xoay_nut_cu', at='chỉnh tốc độ')]),
         dict(k='van', cuts=[dict(clip='aiv_van_goi'),
                             dict(clip='aiv_van_goi_cu', at='thì khác'),
                             dict(clip='cd_hai_luoi', at='lưới điểm'),
                             dict(clip='aiv_nghieng', at='lùi ra'),
                             dict(clip='aiv_nghieng_cu', at='xa hơn')]),
     ])

outro('Lưu video này lại: <#0.3#> lần sau quay ti vi thấy sọc, chỉnh tốc độ chụp chậm lại trước đã.',
      title='', kicker='', sub='',
      show='Lưu video này lại: lần sau quay TV thấy sọc, chỉnh tốc độ chụp chậm lại trước đã.',
      beats=[dict(k='luu', cuts=[dict(clip='st_gia_dinh_tv'),
                                 dict(clip='aiv_quay_sach', at='lần sau'),
                                 dict(clip='aiv_quay_sach_cu', at='chỉnh tốc độ')])])

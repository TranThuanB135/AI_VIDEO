# -*- coding: utf-8 -*-
"""Video ngắn: "Remote TV phát ánh sáng mắt không thấy, camera selfie soi ra được" (khoảng 44 giây, dọc 9:16).

Dạng mẹo "thử ngay trên máy bạn" (18/12/2026). Nguồn từng câu: research.md (N1 Samsung Việt Nam, N2 Samsung Đức, N3 Samsung UAE, N4 Wikipedia).
Giọng từng câu: kich-ban.md. Nói đúng giới hạn: chỉ "một số" điện thoại có kính lọc hồng ngoại ở camera sau (N2), không nêu hãng hay model.

Hình: 8 ảnh chụp trang công khai chính thức (Samsung Việt Nam, Samsung Đức, Wikipedia) làm bằng chứng, 7 clip kho Pixabay (cảnh chung),
8 ảnh AI giống thật (cảnh chung, cần nhãn AI khi đăng), 2 hình vẽ bằng code (đốm sáng nháy, sơ đồ camera sau/trước).
Câu 8 nằm trong thẻ cuối (hàm outro), kiểu kết 'luu'.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Remote TV phát ra ánh sáng mắt không thấy, camera selfie điện thoại thường soi ra được',
     slug='remote-camera-hong-ngoai',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'sai': 'Remote TV bấm không ăn thì nhiều người đoán mò (thay remote, gọi thợ, nghi TV hỏng); trang hỗ trợ Samsung chỉ cách '
                'kiểm tra remote có phát tín hiệu hay không bằng camera điện thoại (samsung.com/vn, đọc 18/12/2026).',
         'vn': 'Hướng dẫn chính thức bằng tiếng Việt của Samsung Việt Nam, Cách 4: kiểm tra tín hiệu hồng ngoại bằng camera selfie '
               '(samsung.com/vn, cập nhật 17-11-2021, đọc 18/12/2026).',
     },
     hook_q='Remote TV bấm không ăn, là hết pin hay hỏng? Có cách nào biết ngay không?',
     ket='luu',
     mo_dau='canh-la',
     mo_dau_canh='giây 0: ảnh AI giống thật bàn tay bấm remote trong phòng tối có TV sáng, hơi zoom; giây 1,4: clip người xem TV trong phòng tối; '
                 'giây 2,8: ảnh chụp trang hỗ trợ Samsung Việt Nam, mục Cách 4 kiểm tra tín hiệu hồng ngoại.',
     payoff_2s='giây 0-2: bàn tay bấm remote trong phòng tối đúng điều câu 1 nói (remote phát ánh sáng khi bấm), rồi người xem TV')

SAY = ('Mỗi lần bạn bấm, <#0.3#> remote TV thường phát ra ánh sáng mà mắt bạn không thấy. '
       'Mở camera selfie của điện thoại, <#0.3#> chĩa đầu remote, chỗ hướng về TV, vào ống kính rồi giữ nút nguồn. '
       'Màn hình hiện đốm sáng tím hoặc trắng nhấp nháy: <#0.3#> đó là tia hồng ngoại. '
       'Mắt bạn không thấy, <#0.3#> nhưng cảm biến camera thì thấy được. '
       'Camera sau thì khác: <#0.3#> một số điện thoại có kính lọc hồng ngoại ở đó, <#0.3#> nên có thể màn hình chẳng thấy gì. '
       'Thấy đèn nháy là remote vẫn phát tín hiệu: <#0.3#> đừng vội thay remote, <#0.3#> hãy xem có vật nào che đầu thu tín hiệu trên TV. '
       'Camera selfie không thấy đèn nháy, <#0.3#> dù pin đã thay mới: <#0.4#> nhiều khả năng remote có vấn đề.')

SHOW = ('Mỗi lần bạn bấm, remote TV thường phát ra ánh sáng mà mắt bạn không thấy. '
        'Mở camera selfie của điện thoại, chĩa đầu remote, chỗ hướng về TV, vào ống kính rồi giữ nút nguồn. '
        'Màn hình hiện đốm sáng tím hoặc trắng nhấp nháy: đó là tia hồng ngoại. '
        'Mắt bạn không thấy, nhưng cảm biến camera thì thấy được. '
        'Camera sau thì khác: một số điện thoại có kính lọc hồng ngoại ở đó, nên có thể màn hình chẳng thấy gì. '
        'Thấy đèn nháy là remote vẫn phát tín hiệu: đừng vội thay remote, hãy xem có vật nào che đầu thu tín hiệu trên TV. '
        'Camera selfie không thấy đèn nháy, dù pin đã thay mới: nhiều khả năng remote có vấn đề.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# chup_* = ảnh chụp trang công khai chính thức (Samsung VN, Samsung DE, Wikipedia), dựng thành clip zoom/lia; st_* = clip kho Pixabay (cảnh chung);
# ai_* = ảnh AI giống thật (cảnh chung, chỉ minh họa, cần nhãn AI khi đăng); cd_* = hình vẽ bằng code (chỉ 2 cảnh).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(img='ai_remote_toi', vat=True),
                            dict(clip='st_remote_bam', at='remote TV'),
                            dict(clip='chup_vn_c4', at='mà mắt')]),
         dict(k='chon', cuts=[dict(clip='st_selfie'),
                              dict(img='ai_tay_chi', at='chĩa đầu'),
                              dict(clip='chup_vn_c4g', at='hướng về')]),
         dict(k='dom', cuts=[dict(clip='cd_dom_sang', own=True),
                             dict(clip='st_phone_toi', at='đó là')]),
         dict(k='mat', cuts=[dict(clip='st_mat', ss=2.4),
                             dict(clip='chup_wiki_c4', at='nhưng cảm biến')]),
         dict(k='sau', cuts=[dict(clip='st_phone_sau'),
                             dict(clip='cd_loc_hong_ngoai', at='kính lọc', own=True),
                             dict(clip='chup_de_tip', at='nên có thể')]),
         dict(k='tv', cuts=[dict(img='ai_tv'),
                            dict(clip='chup_vn_c3', at='vẫn phát'),
                            dict(img='ai_tv_cam_bien', at='đừng vội'),
                            dict(clip='chup_vn_c3b', at='hãy xem')]),
         dict(k='toi', cuts=[dict(clip='chup_vn_c4b'),
                             dict(img='ai_remote_pin', at='dù pin'),
                             dict(img='ai_selfie_toi', at='thay mới'),
                             dict(clip='chup_vn_c4v', at='nhiều khả năng')]),
     ])

outro('Lưu video này lại, <#0.3#> lần sau remote không ăn thì soi bằng camera selfie trước khi mua cái mới.',
      title='', kicker='', sub='',
      show='Lưu video này lại, lần sau remote không ăn thì soi bằng camera selfie trước khi mua cái mới.',
      beats=[dict(k='luu', cuts=[dict(clip='st_luu'),
                                 dict(img='ai_remote_ban', at='lần sau'),
                                 dict(clip='st_soi', at='thì soi'),
                                 dict(img='ai_remote_moi', at='trước khi')])])

# -*- coding: utf-8 -*-
"""Video ngắn hướng dẫn: "Chĩa camera dịch chữ nước ngoài sang tiếng Việt" (ví dụ chữ Trung) (mục tiêu 25-35 giây, dọc 9:16).
Viết 19/12/2026 (chỉ nội dung: CHƯA tạo hình, CHƯA thu giọng). Hai vòng duyệt ở duyet.md.
Hình: mọi khóa cd_*/aiv_*/st_* trong tai-nguyen.json còn ở trạng thái "chua_tao".
KHÔNG dùng clip AI vẽ chữ Trung: chữ Trung chỉ xuất hiện trong hình vẽ code (cd_*, phông CJK thật), nhãn "Ảnh minh họa".
Lời đọc nói "chữ nước ngoài", KHÔNG nói "chữ Trung": chưa có nguồn chính nào đọc được nói cặp Trung -> Việt dùng được bằng camera (research.md giới hạn 1).
Nếu chủ thử trên máy thật thấy chạy tốt thì đổi lại "chữ Trung" (kịch bản mới phải duyệt lại, mã đổi).
KHÔNG logo Google: nói tên "Google Dịch" bằng lời, hình dùng biểu tượng chung.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Chĩa camera vào chữ nước ngoài là đọc được tiếng Việt',
     slug='google-dich-camera-trung',
     era=(2019, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Nhiều người vẫn gõ tay hoặc chụp ảnh rồi dán chữ vào máy dịch, và cũng dễ tin tuyệt đối bản dịch máy; Google ghi rõ chữ nhỏ, mờ, '
                'cách điệu "may not be correct" (support.google.com/translate/answer/6142483). Chưa có số liệu về thói quen người xem trang.',
         'vn': 'Hàng Trung Quốc (thuốc, mỹ phẩm, đồ điện) bán nhiều ở Việt Nam: GIẢ ĐỊNH của người viết, chưa có số liệu; '
               'cần chủ xác nhận góc này.',
     },
     hook_q='Cầm hộp hàng hay biển hiệu toàn chữ nước ngoài mà không biết tiếng đó thì đọc bằng cách nào?',
     ket='luu',
     mo_dau='doan',
     mo_dau_canh='giây 0: clip AI tay thật cầm điện thoại (mặt lưng trơn, không logo) chĩa màn hình về phía người xem, màn hình là hình vẽ code '
                 'dịch camera lồng vào (mẫu 出口 thành "Lối ra", nhãn Ảnh minh họa), chữ lớn "Chĩa camera / ra tiếng Việt" hiện từ khung 0 giữ hết giây 3; '
                 'từ "vào chữ": cùng màn hình vẽ code phóng to; từ "ba bước": hình vẽ code ba bước.',
     payoff_2s='giây 0-2: tay cầm điện thoại, màn hình dịch camera có bản dịch tiếng Việt hiện ngay trên chữ (hình minh họa)')

SAY = ('Chào các bạn, <#0.2#> chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, <#0.3#> chỉ ba bước. '
       'Mở Google Dịch, <#0.2#> chọn Phát hiện ngôn ngữ, <#0.2#> rồi chọn Tiếng Việt. '
       'Bấm Máy ảnh, <#0.2#> chĩa vào chữ, <#0.2#> bản dịch hiện ngay. '
       'Muốn dùng không mạng, <#0.2#> lúc còn mạng hãy bấm Máy ảnh, <#0.2#> bộ chọn ngôn ngữ, <#0.2#> rồi tải ngôn ngữ cần dịch. '
       'Chữ nhỏ, mờ có thể dịch sai: <#0.3#> thuốc, mỹ phẩm, đồ điện <#0.2#> đừng chỉ tin bản dịch máy.')

SHOW = ('Chào các bạn, chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, chỉ ba bước. '
        'Mở Google Dịch, chọn Phát hiện ngôn ngữ, rồi chọn Tiếng Việt. '
        'Bấm Máy ảnh, chĩa vào chữ, bản dịch hiện ngay. '
        'Muốn dùng không mạng, lúc còn mạng hãy bấm Máy ảnh, bộ chọn ngôn ngữ, rồi tải ngôn ngữ cần dịch. '
        'Chữ nhỏ, mờ có thể dịch sai: thuốc, mỹ phẩm, đồ điện đừng chỉ tin bản dịch máy.')

shot(SAY, show=SHOW,
     year_pos=2019,
     beats=[
         # Beat 1 KHÔNG có head/kick/label (check.py). Chữ lớn "Chĩa camera / ra tiếng Việt" nằm TRONG hình aiv_tay_man_dich (clip AI tay cầm điện thoại + màn hình vẽ code lồng vào), hiện từ khung 0, giữ tới hết giây 3; cut 2 là cd_man_dich (màn hình vẽ code phóng to, cùng chữ lớn).
         dict(k='mo', cuts=[dict(clip='aiv_tay_man_dich', vat=True),
                            dict(clip='cd_man_dich', at='vào chữ'),
                            dict(clip='cd_ba_buoc', at='chỉ ba')]),
         dict(k='ngon_ngu', head='Phát hiện\n[[→ Tiếng Việt]]',
              cuts=[dict(clip='cd_man_mo_dich'),
                    dict(clip='cd_o_phat_hien', at='Phát hiện'),
                    dict(clip='cd_o_tieng_viet', at='Tiếng Việt')]),
         dict(k='camera', head='Máy ảnh\n[[→ dịch]]',
              cuts=[dict(clip='cd_nut_may_anh'),
                    dict(clip='aiv_chi_hop_hang', at='chĩa')]),
         dict(k='offline', head='Tải sẵn\n[[không mạng]]',
              cuts=[dict(clip='cd_tai_ngon_ngu', at='Muốn dùng'),
                    dict(clip='cd_bo_chon_ngon_ngu', at='bộ chọn')]),
         dict(k='canh_bao', head='Đừng chỉ tin\n[[máy]]',
              cuts=[dict(clip='aiv_ke_thuoc'),
                    dict(clip='aiv_hop_do_dien', at='đồ điện'),
                    dict(clip='cd_canh_bao', at='đừng chỉ')]),
     ])

outro('Lưu video lại, <#0.3#> Dealy hẹn gặp lại các bạn.',
      title='', kicker='', sub='',
      show='Lưu video lại, Dealy hẹn gặp lại các bạn.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_nguoi_cam_dt'),
                                  dict(clip='cd_nut_luu', at='Dealy')])])

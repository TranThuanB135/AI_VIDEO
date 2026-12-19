# -*- coding: utf-8 -*-
"""Video ngắn hướng dẫn: "Chĩa camera dịch chữ nước ngoài sang tiếng Việt" (ví dụ chữ Trung) (mục tiêu 25-35 giây, dọc 9:16).
Viết 19/12/2026 (chỉ nội dung: CHƯA tạo hình, CHƯA thu giọng). Hai vòng duyệt ở duyet.md.
Hình: mọi khóa aiv_* trong tai-nguyen.json còn ở trạng thái "chua_tao" (bản 4: toàn bộ clip AI, không hình vẽ bằng code).
KHÔNG dùng clip AI vẽ chữ Trung: chữ Trung (mẫu 出口) chỉ do engine đè bằng head ở beat "camera", kèm label "Ảnh minh họa".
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
     mo_dau_canh='giây 0: clip AI tay thật cầm điện thoại chĩa camera vào hộp hàng (chữ in mờ, không đọc được), màn hình không thấy; '
                 'chữ to một dòng "Chĩa camera → tiếng Việt" và nhãn "Ảnh minh họa" do engine đè từ khung 0 hết câu 1; phụ đề câu 1 từ khung 0; từ "vào chữ": người giơ điện thoại về phía biển hiệu mờ; từ "ba bước": tay giơ ba ngón.',
     payoff_2s='giây 0-2: chính cảnh chĩa camera điện thoại vào chữ lạ trên hộp hàng; kết quả tiếng Việt do phụ đề và lời đọc nói')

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
         # Bản 4 (19/12/2026): TOÀN BỘ hình là clip AI Flow (aiv_*), không hình vẽ bằng code, không chữ Trung trong clip.
         # Chữ (tên nút, mẫu 出口 -> Lối ra, nhãn) do engine đè bằng head/label. Từ 19/12/2026 beat 1 ĐƯỢC có head (chủ "Sửa luật"): chữ to một dòng chứa kết quả từ giây 0.
         dict(k='mo', head='Chĩa camera → tiếng Việt', label='Ảnh minh họa', cuts=[dict(clip='aiv_tay_chi_camera', vat=True),
                            dict(clip='aiv_bien_hieu', at='vào chữ'),
                            dict(clip='aiv_ba_ngon_tay', at='chỉ ba')]),
         dict(k='ngon_ngu', head='Phát hiện\n[[→ Tiếng Việt]]', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_ngon_cai_mo_app'),
                    dict(clip='aiv_cham_o_ngon_ngu', at='Phát hiện'),
                    dict(clip='aiv_chon_trong_danh_sach', at='Tiếng Việt')]),
         dict(k='camera', head='出口\n[[→ Lối ra]]', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_cham_nut_may_anh'),
                    dict(clip='aiv_chi_hop_hang', at='chĩa')]),
         dict(k='offline', head='Tải sẵn\n[[không mạng]]', label='Ảnh minh họa',
              cuts=[dict(clip='aiv_dt_gan_router', at='Muốn dùng'),
                    dict(clip='aiv_cham_bo_chon', at='bộ chọn'),
                    dict(clip='aiv_vong_tai_xong', at='rồi tải')]),
         dict(k='canh_bao', head='Đừng chỉ tin\n[[máy]]',
              cuts=[dict(clip='aiv_ke_thuoc'),
                    dict(clip='aiv_hop_do_dien', at='đồ điện'),
                    dict(clip='aiv_nhin_nhan_mo', at='đừng chỉ')]),
     ])

outro('Lưu video lại, <#0.3#> Dealy hẹn gặp lại các bạn.',
      title='', kicker='', sub='',
      show='Lưu video lại, Dealy hẹn gặp lại các bạn.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_nguoi_cam_dt'),
                                  dict(clip='aiv_nguoi_vay_tay', at='Dealy')])])

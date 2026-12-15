# -*- coding: utf-8 -*-
"""Video ngắn: "Messenger kẹt ảnh trưa 14/12 không phải lỗi máy bạn" (khoảng 43 giây, dọc 9:16).

Bản 1 (15/12/2026), theo skill video-ngan bản 15/12 (đề tài công nghệ, nghiên cứu nhiều nguồn, sáu điều chiều sâu):
  - mo_dau='chuyen-cua-ban': chính người xem trưa thứ Hai 14/12 gửi ảnh qua Messenger mà ảnh cứ quay;
  - giây 0 là TAY NGƯỜI THẬT cầm điện thoại gõ (clip Pixabay), giây ~1,8 màn hình chat vẽ lại có ảnh quay vòng
    "Đang gửi…", giây ~3 người thật trên phố cầm điện thoại;
  - câu 1 là câu kể, có "bạn", không chữ tiêu đề trên khung đầu.
Hình: chủ dự án chốt 15/12 "video tự vẽ thì vứt". Hình chính là clip người/vật thật (st_*, Pixabay). Hình tự làm
(mk_*) CHỈ là màn hình điện thoại vẽ lại kiểu bill-gia-reel (khung chat, hộp báo lỗi, danh sách chuyến bay, bảng
trạng thái, biểu đồ báo lỗi), không nhân vật, không robot, không đồ vật vẽ tay. Cảnh: doc/canh/meta_microsoft_sap.py.
Meta chưa công bố hệ thống nào hỏng: lời đọc chỉ nói "một hệ thống nội bộ". Không nói sự cố Microsoft gây ra sự cố
Meta. Đáp án (thay đổi phần mềm chạy trên mọi máy, kể cả máy dự phòng) ở câu 8, khoảng 61% lời đọc.
1 con số (250 chuyến bay), 0 mốc năm. Nguồn từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Messenger kẹt ảnh trưa 14/12 không phải lỗi máy bạn',
     slug='meta-microsoft-sap',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': '14/12/2026 Facebook, Instagram, WhatsApp, Messenger trục trặc toàn cầu (Meta: lỗi một hệ thống nội bộ, '
                'không phải tấn công); cùng ngày lưu trữ Azure của Microsoft lỗi ở nhiều vùng từ 17:20 UTC 13/12 tới '
                '04:30 UTC 14/12, IndiGo hủy hơn 250 chuyến (AP, Inc., trang trạng thái Azure YG6T-SK8).',
         'vn': 'Trưa 14/12 người dùng Việt Nam không gửi được ảnh qua Messenger, Facebook báo "Không thể tải ảnh lên" '
               '(VTV 14/12/2026, Báo Lâm Đồng 14/12/2026).',
     },
     hook_kind='ban',
     hook_q='Ảnh kẹt là do máy mình hay do đâu, và sao một lỗi lại làm kẹt cả thế giới cùng lúc?',
     answer_at=8,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: bàn tay người thật cầm điện thoại gõ phím; '
                 'giây ~1: vẫn tay người gõ, ngón cái chạm màn hình; '
                 'giây ~1,8: màn hình chat vẽ lại, tấm ảnh cứ quay vòng "Đang gửi…", tin chữ bên trên đã gửi.')

SAY = ('Bạn gửi ảnh qua Messenger, nó cứ quay mãi. '
       'Trưa thứ Hai vừa rồi, Facebook, Instagram, WhatsApp cùng trục trặc ở nhiều nước. '
       'Meta chỉ nói một hệ thống nội bộ bị lỗi, không phải bị tấn công. '
       'Cũng hôm đó, dịch vụ đám mây của Microsoft hỏng gần nửa ngày vì một thứ rất nhỏ. '
       'Một chương trình quản lý máy chủ lưu trữ bỗng tự tắt, không bật lại được. '
       'Kho dữ liệu đứng, hãng bay lớn nhất Ấn Độ phải hủy hơn hai trăm năm mươi chuyến. '
       'Đáng lẽ còn vùng dự phòng, nhưng vùng dự phòng cũng hỏng theo. '
       'Microsoft nghi do một thay đổi phần mềm mới, mà phần mềm đó chạy trên mọi máy, kể cả máy dự phòng. '
       'Lần sau ảnh kẹt, mở Downdetector: số báo lỗi vọt lên là lỗi ở họ, không ở máy bạn. '
       'Internet to vậy, mà có lúc chỉ treo trên một chương trình nhỏ.')

SHOW = ('Bạn gửi ảnh qua Messenger, nó cứ quay mãi. '
        'Trưa thứ Hai vừa rồi, Facebook, Instagram, WhatsApp cùng trục trặc ở nhiều nước. '
        'Meta chỉ nói một hệ thống nội bộ bị lỗi, không phải bị tấn công. '
        'Cũng hôm đó, dịch vụ đám mây của Microsoft hỏng gần nửa ngày vì một thứ rất nhỏ. '
        'Một chương trình quản lý máy chủ lưu trữ bỗng tự tắt, không bật lại được. '
        'Kho dữ liệu đứng, hãng bay lớn nhất Ấn Độ phải hủy hơn 250 chuyến. '
        'Đáng lẽ còn vùng dự phòng, nhưng vùng dự phòng cũng hỏng theo. '
        'Microsoft nghi do một thay đổi phần mềm mới, mà phần mềm đó chạy trên mọi máy, kể cả máy dự phòng. '
        'Lần sau ảnh kẹt, mở Downdetector: số báo lỗi vọt lên là lỗi ở họ, không ở máy bạn. '
        'Internet to vậy, mà có lúc chỉ treo trên một chương trình nhỏ.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# st_* = clip người/vật thật (Pixabay); mk_* = màn hình điện thoại vẽ lại (own=True).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_tay_go_dien_thoai', nguoi=True, cx=0.5),   # giây 0: tay người thật, không chữ
                            dict(clip='mk_anh_quay', own=True, at='nó cứ')]),
         dict(k='khap', cuts=[dict(clip='st_pho_dien_thoai', cx=0.5),
                              dict(clip='mk_khong_tai_anh', own=True, at='cùng trục trặc')]),
         dict(k='meta', cuts=[dict(clip='st_trung_tam_du_lieu'),
                              dict(clip='mk_loi_meta', own=True, at='một hệ thống')]),
         dict(k='ms', cuts=[dict(clip='st_den_may_chu'),
                            dict(clip='st_dong_ho', at='gần nửa ngày'),
                            dict(clip='st_linh_kien_macro', at='một thứ')]),
         dict(k='tat', head='Tự [[tắt]]',
              cuts=[dict(clip='st_ky_su_may_chu', cx=0.5),
                    dict(clip='mk_tac_tu_tat', own=True, at='bỗng tự tắt')]),
         dict(k='bay', cuts=[dict(clip='st_o_cung'),
                             dict(clip='st_san_bay_dong', cx=0.5, at='hãng bay'),
                             dict(clip='mk_chuyen_huy', own=True, at='phải hủy')]),
         dict(k='phong', head='Dự phòng [[cũng hỏng]]',
              cuts=[dict(clip='st_toa_nha_du_lieu'),
                    dict(clip='mk_du_phong', own=True, at='nhưng')]),
         dict(k='vi', cuts=[dict(clip='st_ma_lenh'),
                            dict(clip='mk_cap_nhat_lan', own=True, at='mà phần mềm'),
                            dict(clip='st_den_canh_bao', at='kể cả')]),
         dict(k='thu', cuts=[dict(clip='st_tay_luot_dien_thoai', cx=0.5),
                             dict(clip='mk_bieu_do_vot', own=True, at='số báo lỗi'),
                             dict(clip='st_nguoi_cuoi_dien_thoai', cx=0.5, at='không ở')]),
         dict(k='ket', cuts=[dict(clip='st_thanh_pho_dem'),
                             dict(clip='mk_anh_quay_cuoi', own=True, at='chỉ treo')]),
     ])

outro('Trưa thứ Hai, bạn có bị kẹt ảnh không?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_ket', own=True, head='Bạn có [[bị kẹt]]?')])

# -*- coding: utf-8 -*-
"""Video ngắn: "Tab ẩn danh không giấu bạn khỏi Google" (khoảng 35 giây, dọc 9:16).

Bản 2 (13/12/2026): theo luật số hình đo trên 5 video viral: 20 hình khác nhau trong ~32 giây,
1,5–2 giây một hình, không lặp hình, ảnh tĩnh tối đa 1,5 giây. KHÔNG có cảnh người quay tay:
  - mk_*  giao diện Chrome ẩn danh vẽ lại và sơ đồ động, tự dựng bằng doc/mockup.py;
  - st_*  clip người/vật THẬT từ Pixabay, chọn bằng tai_nguyen.py --xem rồi --chon (không vẽ người);
  - ảnh tĩnh: anh_toa_an (Commons, tự tải) và google (đã có).
Chuẩn bị hình: python tai_nguyen.py ../an-danh-reel --tat-ca (run.py và preview.py tự gọi).
Công thức video viral 13/12/2026 (SKILL.md):
  - câu 1 là câu KỂ đặt người xem vào tình huống ("bạn" mở tab ẩn danh tìm quà), khung đầu không chữ tiêu đề;
  - câu ngắn 6–12 tiếng, mỗi câu một cảnh;
  - đáp án (Google và trang web vẫn thu dữ liệu như thường) tới ở câu 7, khoảng 53% lời đọc;
  - sau đáp án: vụ kiện ở Mỹ, dữ liệu bị xóa, rồi câu kết đảo về món quà;
  - 0 con số, 0 mốc năm; tiêu đề trên hình tối đa 4 tiếng.
Biên đạo ở scene.js. Nguồn từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Tab ẩn danh không giấu bạn khỏi Google',
     slug='tab-an-danh-google',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max (khoảng 550 credit), không đặt voice ở đây.
     topic_why={
         'sai': 'Nhiều người tin tab ẩn danh giấu mình khỏi mọi người, kể cả Google; '
                'chính trang trợ giúp Chrome nói việc thu dữ liệu của trang web và Google không đổi.',
     },
     hook_kind='ban',
     hook_q='Tab ẩn danh giấu chuyện tìm quà khỏi ai, và không giấu khỏi ai?',
     answer_at=7)

# Ảnh tĩnh khai ở đây để fetch_media.py không cảnh báo; file do tai_nguyen.py tải (anh_toa_an)
# hoặc đã có sẵn (google). Clip và mockup không cần khai: chúng nằm ở assets/clips/<khóa>.mp4.
media({
    'google': ['File:Google Logo on Pixel 3 XL Android Phone (46195395115).jpg'],
    'anh_toa_an': [],
})

SAY = ('Bạn mở tab ẩn danh tìm một món quà bí mật. '
       'Đóng tab lại, lịch sử trống trơn. '
       'Bạn nghĩ mình vừa tàng hình trên mạng. '
       'Nhưng ngay trên trang ẩn danh có một dòng chữ nhỏ. '
       'Ít ai chịu đọc kỹ dòng chữ đó. '
       'Ẩn danh chỉ giúp máy của bạn không lưu lại dấu vết. '
       'Google và các trang bạn vào vẫn thu dữ liệu như thường. '
       'Google từng bị kiện ở Mỹ vì chuyện này. '
       'Họ đồng ý xóa hàng loạt dữ liệu duyệt web ẩn danh. '
       'Người nhà không biết, nhưng Google thì biết.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
shot(SAY, show=SAY,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='mk_mo_an_danh', own=True),          # khung đầu: hành động, không chữ
                            dict(clip='mk_go_qua', own=True, at='tìm một')]),
         dict(k='dong', cuts=[dict(clip='mk_dong_tab', own=True),
                              dict(clip='mk_lich_su', own=True, at='lịch sử')]),
         dict(k='nghi', cuts=[dict(clip='st_thu_gian'),
                              dict(clip='st_tang_hinh', ss=1.0, at='tàng hình')]),
         dict(k='trang', head='Dòng [[chữ nhỏ]]',
              cuts=[dict(clip='mk_trang_an_danh', own=True),
                    dict(clip='mk_zoom_chu_nho', own=True, at='có một')]),
         dict(k='luot', clip='st_luot_nhanh'),
         dict(k='may', cuts=[dict(clip='mk_khong_luu', own=True),
                             dict(clip='st_dau_chan', ss=8.3, cx=0.18, at='không lưu')]),
         dict(k='thu', head='Google [[vẫn thấy]]',
              cuts=[dict(clip='mk_doc_chu', own=True),
                    dict(clip='mk_so_do_du_lieu', own=True, at='vẫn thu')]),
         dict(k='kien', cuts=[dict(img='anh_toa_an', archive=True, frm=[0.5, 0.45, 1.0], to=[0.5, 0.4, 1.14]),
                              dict(clip='st_bua_toa', cx=0.22, at='ở mỹ')]),
         dict(k='xoa', head='Đồng ý [[xóa]]',
              cuts=[dict(clip='st_go_phim', ss=1.0),
                    dict(clip='mk_xoa_du_lieu', own=True, at='dữ liệu')]),
         dict(k='biet', cuts=[dict(clip='st_gia_dinh'),
                              dict(img='google', frm=[0.58, 0.67, 1.35], to=[0.58, 0.67, 1.6], dim=0.45, at='nhưng')]),
     ])

outro('Bạn từng mở ẩn danh để giấu chuyện gì?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_bieu_tuong', own=True, head='Bạn giấu [[chuyện gì]]?')])

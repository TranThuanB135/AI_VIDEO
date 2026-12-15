# -*- coding: utf-8 -*-
"""Video ngắn: "Tin nhờ bình chọn đòi mã xác thực: mã đó là chìa khóa Zalo của bạn" (khoảng 30 giây, dọc 9:16).

Bản 1 (13/12/2026), lô reel theo luật 3 giây đầu (SKILL.md):
  - mo_dau='chuyen-cua-ban': người xem là người vừa nhận tin bạn bè nhờ bình chọn;
  - giây 0 là người thật đang đọc tin nhắn trên điện thoại (clip Pixabay), giây ~1,2 tin nhắn kèm đường dẫn
    bình chọn (vẽ lại), giây ~2,1 ngón tay thật bấm vào điện thoại: 3 hình trong 3 giây đầu.
Ăn theo: bài CafeF 5/12/2026 "Tất cả người dùng Zalo cần đặc biệt chú ý 2 dấu hiệu sau".
mk_* vẽ lại (doc/canh/ma_xac_thuc_zalo.py, không logo Zalo, mã luôn che bằng chấm), st_* clip người thật Pixabay.
Đáp án (kẻ gian đang đăng nhập Zalo của bạn, mã là chìa khóa) ở câu 6. Không con số, không mốc năm.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Tin nhờ bình chọn đòi mã xác thực: mã đó là chìa khóa Zalo của bạn',
     slug='ma-xac-thuc-zalo',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'sai': 'Người bị lừa tưởng mã nhập trên trang bình chọn là mã để bình chọn; thật ra đó là mã '
                'đăng nhập Zalo do kẻ gian vừa kích hoạt trên máy khác (CafeF 5/12/2026).',
         'tin': 'Đầu tháng 12/2026 báo chí cảnh báo người dùng Zalo chú ý hai dấu hiệu: cảnh báo ghim '
                'trong khung chat và hộp "Cảnh báo bảo mật" khi nhập mã đăng nhập (CafeF 5/12/2026).',
         'vn': 'Tin nhờ bình chọn gửi từ tài khoản người quen là chiêu quen thuộc ở Việt Nam.',
     },
     hook_kind='ban',
     hook_q='Chỉ nhập một cái mã để bình chọn giúp bạn bè, sao lại mất tài khoản?',
     answer_at=6,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: người thật cầm điện thoại đọc tin nhắn; '
                 'giây ~1,2: tin nhắn của bạn bè kèm đường dẫn "Bình chọn ảnh đẹp"; '
                 'giây ~2,1: ngón tay thật chạm vào màn hình.')

SAY = ('Bạn bè nhắn nhờ bình chọn, bạn bấm vào đường dẫn. '
       'Trang bình chọn bỗng đòi một mã xác thực, đúng lúc Zalo gửi mã cho bạn. '
       'Bạn nhập mã vào cho xong việc. '
       'Nhưng mã đó chẳng hề dùng để bình chọn cho ai cả. '
       'Đầu tháng này, báo chí vừa cảnh báo đúng chiêu lừa này. '
       'Kẻ gian đang đăng nhập Zalo của bạn trên máy khác, và mã đó là chìa khóa. '
       'Lỡ nhập rồi, vào Thiết bị đăng nhập, đăng xuất máy lạ, đổi mật khẩu. '
       'Không thì tin nhờ bình chọn tiếp theo sẽ gửi đi từ chính Zalo của bạn.')

shot(SAY,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_doc_tin_nhan', nguoi=True, cx=0.56),     # giây 0: người thật, không chữ
                            dict(clip='mk_tin_binh_chon', own=True, at='bình chọn'),
                            dict(clip='st_bam_link', at='bấm', cx=0.66)]),
         dict(k='trang', cuts=[dict(clip='mk_trang_binh_chon', own=True),
                               dict(clip='mk_ma_den', own=True, at='đúng lúc')]),
         dict(k='nhap', cuts=[dict(clip='st_go_ma', cx=0.72),
                              dict(clip='mk_nhap_ma', own=True, at='cho xong')]),
         dict(k='khong', cuts=[dict(clip='mk_khong_phai', own=True)]),
         dict(k='bao', cuts=[dict(clip='mk_bao_canh_bao', own=True),
                             dict(clip='st_doc_bao', at='cảnh báo', cx=0.33)]),
         dict(k='khoa', head='Mã là [[chìa khóa]]',
              cuts=[dict(clip='mk_may_khac', own=True),
                    dict(clip='st_may_tinh_la', at='trên máy', ss=4.5, cx=0.56),
                    dict(clip='mk_chia_khoa', own=True, at='và mã')]),
         dict(k='lam', cuts=[dict(clip='mk_thiet_bi', own=True),
                             dict(clip='mk_doi_mat_khau', own=True, at='đổi mật')]),
         dict(k='ket', cuts=[dict(clip='st_lo_lang', ss=1.0, cx=0.52),
                             dict(clip='mk_tin_tu_ban', own=True, at='gửi đi')]),
     ])

outro('Bạn đã từng nhận tin nhờ bình chọn chưa?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='mk_hoi_binh_chon', own=True, head='Từng [[bình chọn]]?')])

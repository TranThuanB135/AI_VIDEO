# -*- coding: utf-8 -*-
"""Video ngắn hướng dẫn: "Bật Siri nói tiếng Việt" (iOS 27.3, iPhone 15 Pro trở lên). Mục tiêu 28-30 giây, dọc 9:16.
Soạn 20/12/2026 từ kịch bản chủ gửi (giữ ĐÚNG NGUYÊN VĂN lời hiện/đọc, chỉ viết số thành chữ ở phần đọc).
Hình: 14 clip AI Gemini Pro (b_*) cắt từ 3 video + 1 clip kho Pixabay (st_mua); không Flow, không hình vẽ bằng code, không nhãn "Ảnh minh họa".
Chữ to giây 0: "Hỏi Siri bằng tiếng Việt được rồi" (chủ yêu cầu; dài hơn luật 4 tiếng của check.py: xem duyet.md mục Xung đột luật).
Tên mục "Apple Intelligence và Siri" và việc Siri chọn được ngôn ngữ Tiếng Việt CHƯA đối chiếu máy thật (chủ biết: xem duyet.md).
Câu kết xin bình luận là NGUYÊN VĂN của chủ; check.py chặn câu mồi tương tác và câu hỏi cuối bài: xem duyet.md.
Chưa tạo hình, chưa thu giọng: chờ clip Gemini và chủ đồng ý credit giọng.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Bật Siri nói tiếng Việt trên iPhone 15 Pro trở lên',
     slug='bat-siri-tieng-viet',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'iOS 27.3 (Apple, 14/12/2026) thêm tiếng Việt cho Siri AI trên iPhone 15 Pro, 15 Pro Max và mọi iPhone 16 trở lên; '
                'Apple Việt Nam: "Giới hạn sử dụng Siri AI hằng ngày khá cao." (support.apple.com/vi-vn/127901).',
         'vn': 'Chức năng mới, tiếng Việt, hướng dẫn ba bước làm được ngay; chưa có số liệu về nhu cầu của người xem trang.',
     },
     hook_q='Muốn hỏi Siri bằng tiếng Việt thì bật ở đâu?',
     ket='viec',
     mo_dau='loi-ich',
     mo_dau_canh='giây 0: clip AI người phụ nữ mỉm cười chào, rồi cầm iPhone nói với máy (màn hình mờ, không chữ, không logo); '
                 'chữ to "Hỏi Siri bằng tiếng Việt được rồi" do engine đè từ khung 0 (nguyên văn chủ); từ "iPhone mười lăm Pro": cầm máy nói chuyện; từ "được rồi": nghiêng đầu lắng nghe.',
     payoff_2s='giây 0-2: người phụ nữ chào, giây 2-4 nói chuyện với điện thoại (đúng điều câu 1 hứa: hỏi Siri bằng tiếng Việt); chữ to nêu luôn lợi ích')

SAY = ('Chào các bạn, <#0.2#> iPhone mười lăm Pro trở lên giờ hỏi Siri bằng tiếng Việt được rồi. Một: <#0.2#> cập nhật lên iOS hai mươi bảy chấm ba. Hai: <#0.2#> vào Cài đặt, <#0.2#> Apple Intelligence và Siri, <#0.2#> chọn ngôn ngữ Tiếng Việt. Ba: <#0.2#> giữ nút bên và hỏi thử, <#0.2#> ví dụ <#0.2#> mai Sài Gòn có mưa không. Mỗi ngày có giới hạn lượt dùng, <#0.2#> nhưng Apple nói mức này khá cao.')

SHOW = ('Chào các bạn, iPhone 15 Pro trở lên giờ hỏi Siri bằng tiếng Việt được rồi. Một: cập nhật lên iOS 27.3. Hai: vào Cài đặt, Apple Intelligence và Siri, chọn ngôn ngữ Tiếng Việt. Ba: giữ nút bên và hỏi thử, ví dụ "mai Sài Gòn có mưa không". Mỗi ngày có giới hạn lượt dùng, nhưng Apple nói mức này khá cao.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', head='Hỏi Siri bằng\n[[tiếng Việt được rồi]]',
              cuts=[dict(clip='b_chao', nguoi=True),
                    dict(clip='b_noi_voi_dt', at='iPhone mười lăm Pro', vat=True),
                    dict(clip='b_nghe', at='được rồi')]),
         dict(k='mot', head='Một:\n[[iOS 27.3]]',
              cuts=[dict(clip='b_cap_nhat')]),
         dict(k='hai', head='Hai:\n[[Tiếng Việt]]',
              cuts=[dict(clip='b_cuon_cai_dat'),
                    dict(clip='b_cham_dong', at='Apple Intelligence'),
                    dict(clip='b_chon_ngon_ngu', at='chọn ngôn ngữ')]),
         dict(k='ba', head='Ba:\n[[Giữ nút bên]]',
              cuts=[dict(clip='b_giu_nut'),
                    dict(clip='b_vien_sang', at='và hỏi thử'),
                    dict(clip='b_hoi_siri', at='ví dụ'),
                    dict(clip='st_mua', at='mai Sài Gòn')]),
         dict(k='gh', head='Giới hạn\n[[khá cao]]',
              cuts=[dict(clip='b_nhun_vai'),
                    dict(clip='b_gat_dau', at='khá cao')]),
     ])

outro('Bạn sẽ hỏi Siri câu đầu tiên là gì? <#0.3#> Bình luận cho mình biết nhé.',
      title='', kicker='', sub='',
      show='Bạn sẽ hỏi Siri câu đầu tiên là gì? Bình luận cho mình biết nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='b_nhin_cam')]),
             dict(k='chot2', cuts=[dict(clip='b_chi_xuong')])])

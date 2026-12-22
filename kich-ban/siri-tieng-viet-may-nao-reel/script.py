# -*- coding: utf-8 -*-
"""Video ngắn: "Máy bạn có Siri tiếng Việt không?" (iPhone 15 thường KHÔNG có Siri AI mới; iOS 27.3). Mục tiêu 28-30 giây, dọc 9:16.
Soạn 20/12/2026 từ kịch bản chủ gửi (đã giữ ĐÚNG NGUYÊN VĂN lời hiện/đọc, chỉ viết số thành chữ ở phần đọc).
Hình: 14 clip AI Gemini Pro (a_*) cắt từ 3 video, không Flow, không hình vẽ bằng code, không nhãn "Ảnh minh họa" (chủ bỏ 19/12/2026).
Chữ to giây 0: "iPhone 15 thường: KHÔNG có Siri mới" (chủ yêu cầu; dài hơn luật 4 tiếng của check.py: xem duyet.md mục Xung đột luật).
Câu kết xin bình luận là NGUYÊN VĂN của chủ; check.py chặn câu mồi tương tác: xem duyet.md.
Chưa tạo hình, chưa thu giọng: chờ clip Gemini và chủ đồng ý credit giọng.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='iPhone 15 thường không có Siri AI tiếng Việt: máy nào mới có',
     slug='siri-tieng-viet-may-nao',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'iOS 27.3 (Apple, 14/12/2026) thêm tiếng Việt cho Siri AI, nhưng chỉ iPhone 15 Pro, 15 Pro Max và mọi iPhone 16 trở lên; '
                'iPhone 15 thường không có (support.apple.com/en-us/149076; trang Việt 15/12/2026).',
         'vn': 'Nhiều người dùng iPhone 11 đến 15 thường; câu "máy tôi có Siri mới không" liên quan trực tiếp đến họ. Chưa có số liệu về tỉ lệ máy của người xem trang.',
     },
     hook_q='Máy iPhone của bạn có dùng được Siri AI nói tiếng Việt không?',
     ket='viec',
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: clip AI người đàn ông cầm iPhone, nghiêng đầu về phía máy như hỏi (màn hình mờ, không chữ, không logo); '
                 'chữ to "iPhone 15 thường: KHÔNG có Siri mới" do engine đè từ khung 0 (nguyên văn chủ); từ "iPhone mười lăm thường": chau mày nhìn máy; "không dùng được": nhún vai.',
     payoff_2s='giây 0-2: cảnh người xem iPhone thường rồi chau mày (đúng điều câu 1 nói: iPhone 15 thường không dùng được Siri mới); chữ to nêu luôn kết quả')

SAY = ('iOS hai mươi bảy chấm ba vừa cho Siri AI nói tiếng Việt, <#0.2#> nhưng iPhone mười lăm thường cũng không dùng được. Chỉ iPhone mười lăm Pro, <#0.2#> mười lăm Pro Max <#0.2#> và iPhone mười sáu trở lên mới có. Xem máy bạn đời nào: <#0.2#> vào Cài đặt, <#0.2#> Cài đặt chung, <#0.2#> Giới thiệu, <#0.2#> dòng Tên kiểu máy. iPhone mười một đến mười lăm thường <#0.2#> vẫn lên được iOS hai mươi bảy chấm ba, <#0.2#> chỉ là không có Siri mới.')

SHOW = ('iOS 27.3 vừa cho Siri AI nói tiếng Việt, nhưng iPhone 15 thường cũng không dùng được. Chỉ iPhone 15 Pro, 15 Pro Max và iPhone 16 trở lên mới có. Xem máy bạn đời nào: vào Cài đặt, Cài đặt chung, Giới thiệu, dòng Tên kiểu máy. iPhone 11 đến 15 thường vẫn lên được iOS 27.3, chỉ là không có Siri mới.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', head='iPhone 15 thường:\n[[KHÔNG có Siri mới]]',
              cuts=[dict(clip='a_noi_voi_may', nguoi=True, vat=True),
                    dict(clip='a_chau_may', at='iPhone mười lăm thường'),
                    dict(clip='a_nhun_vai', at='không dùng được')]),
         dict(k='pro', head='15 Pro\n[[trở lên]]',
              cuts=[dict(clip='a_pro_lung'),
                    dict(clip='a_pro_max', at='Pro Max'),
                    dict(clip='a_ba_may', at='mười sáu')]),
         dict(k='xem', head='Xem\n[[Tên kiểu máy]]',
              cuts=[dict(clip='a_cham_icon'),
                    dict(clip='a_cuon_ds', at='Cài đặt chung'),
                    dict(clip='a_cham_dong', at='Giới thiệu'),
                    dict(clip='a_dung_dong', at='Tên kiểu máy')]),
         dict(k='cu', head='Lên được\n[[iOS 27.3]]',
              cuts=[dict(clip='a_hang_may_cu'),
                    dict(clip='a_cam_may_cu', at='vẫn lên được'),
                    dict(clip='a_gat_dau', at='không có Siri mới')]),
     ])

outro('Máy bạn đời nào, <#0.2#> có Siri mới không? <#0.3#> Ghi vào bình luận nhé.',
      title='', kicker='', sub='',
      show='Máy bạn đời nào, có Siri mới không? Ghi vào bình luận nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='a_nhin_cam')]),
             dict(k='chot2', cuts=[dict(clip='a_chi_xuong')])])

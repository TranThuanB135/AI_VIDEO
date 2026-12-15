# -*- coding: utf-8 -*-
"""Video ngắn: "AI Agent là gì" (khoảng 40 giây, dọc 9:16).

Bản 1 (15/12/2026), viết theo SKILL.md video-ngan bản 15/12 (đề tài công nghệ, sáu điều chiều sâu)
và luật 3 giây đầu:
  - mo_dau='chuyen-cua-ban': người xem đang nhờ chatbot một việc thật (đặt bàn) và chỉ nhận lại số điện thoại;
  - giây 0 là TAY NGƯỜI THẬT gõ trên điện thoại (clip Pixabay), giây ~0,9 khung chat vẽ lại đang gõ
    "Đặt giúp mình bàn tối nay", giây ~2,4 chatbot trả về một số điện thoại bị che: 3 hình trong 3 giây đầu;
  - câu 1 là câu kể có "bạn", không chữ tiêu đề trên khung đầu.
Sáu điều chiều sâu (SKILL.md mục 1):
  1. câu mở: chuyện người xem tự thử được ngay với chatbot của mình;
  2. góc Việt Nam: cuộc thi Zalo AI Challenge 12/12/2026 chấm agent theo việc làm xong, đội vô địch đúng 72,4%;
  3. vì sao / chạy thế nào: cùng một mô hình, khác ở vòng "nhìn, bấm, xem kết quả, bấm tiếp";
  4. cú lật: đã bấm được thì cũng bấm nhầm được;
  5. vật thật: điện thoại của người xem, chatbot họ đang dùng;
  6. đổi gì cho người xem: việc của bạn chuyển từ hỏi sang duyệt.
Đáp án (vòng lặp) ở câu 8, khoảng 60% lời đọc; sau đó 2 câu, câu kết đảo "hỏi hay → duyệt đúng",
hình cuối là tay người cầm điện thoại với khung chat, gần giống hình đầu.
1 con số (72%), 0 mốc năm. Nguồn từng câu: research.md.
Hình (chủ chốt 15/12/2026: không cảnh vẽ hoạt hình nhân vật, robot, đồ vật): hình chính là clip người thật
Pixabay (st_*); phần tự làm (mk_*) chỉ là giao diện điện thoại vẽ lại kiểu chung (khung chat, cuộc gọi,
trang web, hộp xác nhận, bảng chấm), giữ gần mức tối thiểu 1/3 mà SKILL.md đòi.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='AI Agent là gì',
     slug='ai-agent-la-gi',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': 'Ngày 14/12/2026 Google ra mắt Gemini agent: tự gọi điện cho cửa hàng, so giá, '
                'mua hàng sau khi người dùng bấm đồng ý (blog.google, 14/12/2026). '
                'Ngày 12/12/2026 Zalo AI Summit lấy chủ đề "Việt Nam trong làn sóng AI tác nhân" (Znews).',
         'vn': 'Zalo AI Challenge 2026 có bảng AI tác nhân LifeMate, chấm agent theo việc gọi đúng công cụ '
               'và hoàn thành mục tiêu; đội TrustedAI vô địch với 72,4% tỷ lệ chính xác (Znews, 12/12/2026).',
     },
     hook_kind='ban',
     hook_q='Cũng là AI, sao chatbot chỉ đưa số điện thoại, còn AI Agent lại tự làm được việc?',
     answer_at=8,
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: bàn tay người thật đang gõ trên điện thoại; '
                 'giây ~0,9: khung chat vẽ lại, chữ "Đặt giúp mình một bàn tối nay nhé" hiện từng chữ; '
                 'giây ~2,4: chatbot trả lời bằng một số điện thoại bị che, ngón tay khựng lại.')

# "AI Agent" đọc theo kiểu người Việt hay nói ("ây-ai ây-giần"); chủ dự án nghe lại bản giọng.
SAY = ('Bạn nhờ chatbot đặt bàn, nó chỉ gửi số điện thoại. '
       'Tuần này, Google cho Gemini tự gọi điện, so giá thay người dùng. '
       'Người ta gọi nó là Ây-ai Ây-giần. '
       'Lạ là bên trong vẫn là Gemini, cái chatbot quen thuộc. '
       'Cuộc thi Zalo Ây-ai tuần trước chấm ây-giần ở chỗ gọi đúng công cụ, làm xong việc. '
       'Nhưng đã bấm được thì cũng bấm nhầm được. '
       'Đội vô địch cũng chỉ làm đúng khoảng bảy mươi hai phần trăm. '
       'Vì chatbot trả lời xong là dừng, còn ây-giần chạy vòng: nhìn, bấm, xem kết quả, bấm tiếp. '
       'Vòng nào cũng có thể sai, nên muốn trả tiền, Gemini phải chờ bạn đồng ý. '
       'Chatbot cần bạn hỏi hay, ây-giần cần bạn duyệt đúng.')

SHOW = ('Bạn nhờ chatbot đặt bàn, nó chỉ gửi số điện thoại. '
        'Tuần này, Google cho Gemini tự gọi điện, so giá thay người dùng. '
        'Người ta gọi nó là AI Agent. '
        'Lạ là bên trong vẫn là Gemini, cái chatbot quen thuộc. '
        'Cuộc thi Zalo AI tuần trước chấm agent ở chỗ gọi đúng công cụ, làm xong việc. '
        'Nhưng đã bấm được thì cũng bấm nhầm được. '
        'Đội vô địch cũng chỉ làm đúng khoảng 72%. '
        'Vì chatbot trả lời xong là dừng, còn agent chạy vòng: nhìn, bấm, xem kết quả, bấm tiếp. '
        'Vòng nào cũng có thể sai, nên muốn trả tiền, Gemini phải chờ bạn đồng ý. '
        'Chatbot cần bạn hỏi hay, agent cần bạn duyệt đúng.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ (trong show) mà hình đó bắt đầu.
# nguoi=True: cut mở đầu có tay người thật (luật 3 giây đầu).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_go_dien_thoai', nguoi=True, cx=0.5),   # giây 0: tay người thật, không chữ
                            dict(clip='mk_go_dat_ban', own=True, at='đặt bàn'),
                            dict(clip='mk_tra_so', own=True, at='số điện')]),
         dict(k='goi', cuts=[dict(clip='mk_agent_goi', own=True),
                             dict(clip='st_nghe_may', cx=0.5, at='gọi điện'),
                             dict(clip='st_so_gia', cx=0.5, at='thay người')]),
         dict(k='ten', head='[[AI Agent]]', clip='st_noi_dien_thoai', cx=0.5),
         dict(k='nao', cuts=[dict(clip='st_may_chu', cx=0.5),
                             dict(clip='st_hoi_laptop', cx=0.5, at='cái chatbot')]),
         dict(k='zalo', cuts=[dict(clip='st_thi_code', cx=0.5),
                              dict(clip='mk_bang_cham', own=True, at='gọi đúng')]),
         dict(k='lat', head='Bấm [[nhầm]]',
              cuts=[dict(clip='st_bam_man_hinh', cx=0.5),
                    dict(clip='mk_bam_nham', own=True, at='bấm nhầm')]),
         dict(k='so', head='Chỉ đúng [[72%]]',
              cuts=[dict(clip='st_doi_thi', cx=0.5),
                    dict(clip='st_thot_vong', cx=0.5, at='làm đúng')]),
         dict(k='vong', head='Nhìn, [[bấm]], xem',
              cuts=[dict(clip='mk_chatbot_dung', own=True),
                    dict(clip='mk_vong_nhin', own=True, at='còn agent'),
                    dict(clip='mk_vong_lap', own=True, at='xem kết')]),
         dict(k='duyet', cuts=[dict(clip='mk_hoi_dong_y', own=True),
                               dict(clip='st_ngon_cai_cham', cx=0.5, at='chờ bạn')]),
         dict(k='ket', cuts=[dict(clip='st_tay_dien_thoai_cuoi', cx=0.5),
                             dict(clip='mk_duyet_cuoi', own=True, at='agent cần')]),
     ])

outro('Bạn sẽ giao cho Ây-ai việc gì đầu tiên?',
      show='Bạn sẽ giao cho AI việc gì đầu tiên?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='st_nghi_ngoi', cx=0.5, head='Giao [[việc gì]]?')])

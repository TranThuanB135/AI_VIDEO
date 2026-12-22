# -*- coding: utf-8 -*-
"""Video ngắn: "AI Agent là gì: khác chatbot ở chỗ nó làm thay bạn" (khoảng 36 giây, dọc 9:16).

Bản 1 làm lại (16/12/2026) theo luật mới (SKILL.md, khối "Chủ chốt 16/12/2026" và luật 10):
  - hình chính là video demo CHÍNH THỨC của Gemini agent trên blog Google (14/12/2026) và ảnh thật của
    Zalo AI Summit / Zalo AI Challenge 2026 (Znews, 12/12/2026); không cảnh vẽ, không mockup, không own=True;
  - clip Pixabay (st_*) chỉ PHỤ: giây 0 (tay người thật nhắn tin), "gọi điện", "trả tiền";
  - không ghi nguồn trên video và trong title.txt; hồ sơ nguồn ở assets/credits.json và research.md;
  - không hỏi người xem, kết bằng câu chốt.
  - mo_dau='dang-xay-ra': ba việc đang xếp hàng trong Gemini, chưa biết nó làm được không.
Đáp án (chatbot trả lời rồi dừng, agent chạy vòng) ở câu 8, khoảng 58% lời đọc; sau đó 3 câu rồi thẻ cuối.
1 con số (72%), 0 mốc năm. Nguồn từng câu: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='AI Agent là gì: khác chatbot ở chỗ nó làm thay bạn',
     slug='ai-agent',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': 'Ngày 14/12/2026 Google ra mắt Gemini agent: soạn thư, tìm tiệm, gọi điện cho cửa hàng, so giá, '
                'mua khi có khuyến mãi, hỏi người dùng trước khi gửi tin hay thanh toán (blog Google). '
                'Ngày 12/12/2026 Zalo AI Summit chọn chủ đề AI tác nhân và Zalo AI Challenge chấm AI agent (Znews).',
         'vn': 'Zalo AI Challenge 2026 có bảng LifeMate chấm agent gọi đúng công cụ; đội TrustedAI vô địch '
               'với 72,4% tỷ lệ chính xác (Znews, 12/12/2026).',
     },
     hook_kind='ban',
     hook_q='AI nhận ba việc rồi bỏ đó là làm thật à, và nó khác chatbot ở chỗ nào?',
     answer_at=8,
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: bàn tay người thật đang nhắn tin trên điện thoại; '
                 'giây ~1: khung chat thật của Gemini, ba việc xếp hàng từng dòng (gọi hiệu thuốc, kiểm tra thư, đặt giấy); '
                 'giây ~2,6: Gemini mở thư nháp Gmail soạn sẵn.')

SAY = ('Bạn giao ba việc cho AI rồi bỏ điện thoại xuống. '
       'Tuần này Google cho Gemini tự soạn thư, tìm tiệm, rồi gọi điện giùm bạn. '
       'Loại AI đó tên là AI Agent. '
       'Bản agent mới này mở trước ở bốn nước, Việt Nam chưa có. '
       'Nhưng cuộc thi Zalo AI Challenge đã chấm điểm loại AI này. '
       'Họ không chấm câu trả lời hay. '
       'Họ chấm việc nó gọi đúng công cụ và làm xong việc. '
       'Chatbot trả lời xong là dừng. '
       'Agent thì chạy vòng: nhìn, bấm, xem kết quả, bấm tiếp. '
       'Nhưng đội vô địch Zalo cũng chỉ đúng khoảng bảy mươi hai phần trăm. '
       'Nên Gemini chờ bạn đồng ý trước những việc quan trọng như gửi tin hay trả tiền.')

SHOW = ('Bạn giao ba việc cho AI rồi bỏ điện thoại xuống. '
        'Tuần này Google cho Gemini tự soạn thư, tìm tiệm, rồi gọi điện giùm bạn. '
        'Loại AI đó tên là AI Agent. '
        'Bản agent mới này mở trước ở bốn nước, Việt Nam chưa có. '
        'Nhưng cuộc thi Zalo AI Challenge đã chấm điểm loại AI này. '
        'Họ không chấm câu trả lời hay. '
        'Họ chấm việc nó gọi đúng công cụ và làm xong việc. '
        'Chatbot trả lời xong là dừng. '
        'Agent thì chạy vòng: nhìn, bấm, xem kết quả, bấm tiếp. '
        'Nhưng đội vô địch Zalo cũng chỉ đúng khoảng 72%. '
        'Nên Gemini chờ bạn đồng ý trước những việc quan trọng như gửi tin hay trả tiền.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# nguoi=True: cut mở đầu có tay/mặt người thật (luật 3 giây đầu). gm_* = video demo chính thức của Google;
# z_* = ảnh thật Zalo AI Summit/Challenge 2026; st_* = clip kho Pixabay (chỉ phụ).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_tay_dt', nguoi=True, cx=0.72),                      # giây 0: tay người thật, không chữ
                            dict(clip='gm_viec_a', at='cho AI')]),
         dict(k='tuan', cuts=[dict(clip='gm_do_thu'),
                              dict(clip='gm_tiem', at='tìm tiệm'),
                              dict(clip='st_goi_dien', cx=0.3, at='gọi điện')]),
         dict(k='ten', clip='gm_sao'),
         dict(k='nuoc', cuts=[dict(clip='gm_cam_1'),
                              dict(img='z_hoi_truong', at='chưa có')]),
         dict(k='zalo', cuts=[dict(img='z_man_hinh'),
                              dict(clip='gm_thu_a', at='AI Challenge')]),
         dict(k='khong', cuts=[dict(img='z_gs_minh'),
                               dict(clip='gm_cam_2', at='câu trả lời')]),
         dict(k='cham', cuts=[dict(clip='gm_ban_do'),
                              dict(img='z_slide_lifemate', at='gọi đúng'),
                              dict(clip='gm_lich', at='làm xong')]),
         dict(k='dung', clip='gm_chao'),
         dict(k='vong', cuts=[dict(clip='gm_do_cam'),
                              dict(clip='gm_do_sheet', at='xem kết quả')]),
         dict(k='lat', head='[[72%]]',
              cuts=[dict(img='z_trustedai'),
                    dict(clip='gm_cam_3', at='Zalo cũng')]),
         dict(k='duyet', cuts=[dict(clip='gm_thu_b'),
                               dict(clip='gm_yes', at='bạn đồng ý'),
                               dict(clip='st_tra_tien', at='gửi tin')]),
     ])

outro('Chatbot cần bạn hỏi hay, agent cần bạn duyệt đúng.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='gm_viec_b')])

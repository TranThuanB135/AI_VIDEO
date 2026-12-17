# -*- coding: utf-8 -*-
"""Video ngắn: "ChatGPT cụt giữa câu: OpenAI báo sự cố lúc 0 giờ 8 phút sáng 18/12" (khoảng 41 giây, dọc 9:16).

Kịch bản 7 câu do Claude mây duyệt ĐẠT (18/12/2026), giữ nguyên chữ; bản đầu 10 câu bị cắt câu 3-5 (streaming, tài liệu API)
vì dễ bị hiểu là nguyên nhân trong khi OpenAI chưa nêu. Nguồn từng câu: research.md. Giọng từng câu: kich-ban.md.

Hình (làm lại 18/12/2026, giọng và lời giữ nguyên): 8 clip từ ảnh chụp trang công khai chính thức của OpenAI (status.openai.com, bằng chứng),
6 clip kho Pixabay và 5 ảnh AI giống thật (cảnh chung, chỉ minh họa, cần nhãn AI khi đăng), 2 hình vẽ bằng code (biểu đồ, hai bước).
Không khung chat giả, không giao diện ChatGPT vẽ lại.
Câu 7 nằm trong outro() (thẻ cuối, kiểu kết 'luu').
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='ChatGPT cụt giữa câu: OpenAI báo sự cố lúc 0 giờ 8 phút sáng 18/12',
     slug='chatgpt-cut-giua-cau',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': 'Trang trạng thái OpenAI ghi sự cố "Elevated errors with ChatGPT conversations" (Monitoring) lúc '
                '17:08 UTC ngày 17/12/2026, tức 0 giờ 8 phút sáng 18/12 giờ Việt Nam: "Some ChatGPT responses may end early." '
                '(status.openai.com, đọc 17/12/2026).',
     },
     hook_q='Sao ChatGPT đang trả lời thì dừng giữa chừng, có phải máy tôi lỗi không?',
     ket='luu',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: ảnh người đàn ông ôm đầu nhìn màn hình laptop, hơi zoom; giây 1,2: clip người sốt ruột trước máy tính; '
                 'giây 2,4: clip người gõ máy tính, rồi tới giây 4 là ảnh chụp trang sự cố chính thức của OpenAI.',
     payoff_2s='giây 0-2: người bực nhìn màn hình rồi clip người sốt ruột, đúng cảm giác khi ChatGPT trả lời cụt giữa câu')

SAY = ('ChatGPT đang trả lời thì cụt <#0.3#> giữa câu? '
       'Chưa chắc lỗi ở máy bạn: <#0.4#> lúc không giờ tám phút sáng mười tám tháng mười hai, '
       'OpenAI báo một số câu trả lời có thể kết thúc sớm. '
       'Họ chưa nói nguyên nhân, <#0.3#> chỉ nói tỉ lệ lỗi đang giảm. '
       'Điều đáng chú ý: <#0.3#> sự cố cùng tên này từng xảy ra hôm bảy tháng mười hai, '
       'và lần đó kéo dài <#0.4#> hơn mười bốn tiếng rưỡi. '
       'Nên gặp câu cụt, hãy xem status chấm openai chấm com <#0.3#> trước khi sửa máy hay đổi mạng. '
       'OpenAI hướng dẫn: <#0.3#> ChatGPT báo lỗi thì bấm Regenerate để thử lại, <#0.3#> không được thì tải lại trang.')

SHOW = ('ChatGPT đang trả lời thì cụt giữa câu? '
        'Chưa chắc lỗi ở máy bạn: lúc 0 giờ 8 phút sáng 18/12, '
        'OpenAI báo một số câu trả lời có thể kết thúc sớm. '
        'Họ chưa nói nguyên nhân, chỉ nói tỉ lệ lỗi đang giảm. '
        'Điều đáng chú ý: sự cố cùng tên này từng xảy ra hôm 7/12, '
        'và lần đó kéo dài hơn mười bốn tiếng rưỡi. '
        'Nên gặp câu cụt, hãy xem status.openai.com trước khi sửa máy hay đổi mạng. '
        'OpenAI hướng dẫn: ChatGPT báo lỗi thì bấm Regenerate để thử lại, không được thì tải lại trang.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# chup_* = ảnh chụp trang công khai chính thức của OpenAI (bằng chứng, dựng thành clip zoom/lia); st_* = clip kho Pixabay (cảnh chung);
# ai_* = ảnh AI giống thật (cảnh chung, chỉ minh họa, cần nhãn AI khi đăng); cd_* = hình vẽ bằng code (chỉ 2 cảnh: biểu đồ, hai bước).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(img='ai_buc', vat=True),
                            dict(clip='st_buc_xuc', at='thì')]),
         dict(k='chua', cuts=[dict(clip='st_go_may'),
                              dict(clip='chup_cur_gio', at='không giờ'),
                              dict(clip='chup_cur', at='OpenAI báo'),
                              dict(clip='chup_cur_chu', at='có thể')]),
         dict(k='nguyen', cuts=[dict(clip='chup_main'),
                                dict(clip='chup_cur_giam', at='chỉ nói')]),
         dict(k='bay', cuts=[dict(img='ai_dong_ho'),
                             dict(clip='chup_d7', at='sự cố'),
                             dict(clip='chup_d7_dong', at='hôm bảy'),
                             dict(clip='cd_cot_gio', at='kéo dài')]),
         dict(k='xem', cuts=[dict(clip='st_phone_sot'),
                             dict(clip='chup_he_thong', at='status'),
                             dict(img='ai_router', at='sửa máy')]),
         dict(k='regen', cuts=[dict(clip='st_tay_dt'),
                               dict(img='ai_loi', at='ChatGPT'),
                               dict(clip='cd_hai_buoc', at='bấm')]),
     ])

outro('Lưu video này lại, <#0.3#> lần sau câu trả lời cụt giữa chừng thì làm đúng hai bước đó.',
      title='', kicker='', sub='',
      show='Lưu video này lại, lần sau câu trả lời cụt giữa chừng thì làm đúng hai bước đó.',
      beats=[dict(k='luu', cuts=[dict(clip='st_luu'),
                                 dict(img='ai_tay_dt', at='lần sau'),
                                 dict(clip='st_binh_tinh', at='cụt giữa chừng')])])

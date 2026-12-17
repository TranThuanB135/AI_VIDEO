# -*- coding: utf-8 -*-
"""Video ngắn: "ChatGPT cụt giữa câu: OpenAI báo sự cố lúc 0 giờ 8 phút sáng 18/12" (khoảng 41 giây, dọc 9:16).

Kịch bản 7 câu do Claude mây duyệt ĐẠT (18/12/2026), giữ nguyên chữ; bản đầu 10 câu bị cắt câu 3-5 (streaming, tài liệu API)
vì dễ bị hiểu là nguyên nhân trong khi OpenAI chưa nêu. Nguồn từng câu: research.md. Giọng từng câu: kich-ban.md.

Hình: toàn bộ vẽ bằng code (khung chat chung không logo, thẻ chữ, sơ đồ giờ, biểu đồ cột) cộng 5 hình AI tranh phẳng chỉ minh họa
(Cloudflare FLUX, không chữ). Không ảnh chụp trang web, không logo. Hình AI không làm bằng chứng cho câu nào.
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
     mo_dau_canh='giây 0: khung chat đang chạy chữ trả lời câu hỏi nấu cơm; giây 1: câu trả lời dừng giữa chừng, '
                 'con trỏ nhấp nháy, hiện dòng "Câu trả lời dừng ở đây"; giây 1,8: hình người bực nhìn màn hình laptop.',
     payoff_2s='giây 0-2: khung chat chạy chữ rồi dừng giữa câu, đúng điều người xem hay gặp')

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
# cd_* = hình vẽ bằng code (clip); ai_* = ảnh AI tranh phẳng (img, chỉ minh họa).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         dict(k='mo', cuts=[dict(clip='cd_chat_cut', vat=True),
                            dict(img='ai_buc', at='giữa câu')]),
         dict(k='chua', cuts=[dict(clip='cd_may_ban'),
                              dict(clip='cd_gio_vn', at='không giờ'),
                              dict(clip='cd_bao_som', at='OpenAI báo'),
                              dict(img='ai_may_chu', at='kết thúc sớm')]),
         dict(k='nguyen', cuts=[dict(clip='cd_chua_nguyen_nhan'),
                                dict(clip='cd_ty_le_giam', at='chỉ nói')]),
         dict(k='bay', cuts=[dict(img='ai_dong_ho'),
                             dict(clip='cd_cung_ten', at='sự cố'),
                             dict(clip='cd_7_12', at='hôm bảy'),
                             dict(clip='cd_cot_gio', at='kéo dài')]),
         dict(k='xem', cuts=[dict(clip='cd_status'),
                             dict(clip='cd_xem_truoc', at='status'),
                             dict(img='ai_router', at='sửa máy')]),
         dict(k='regen', cuts=[dict(img='ai_tay_dt'),
                               dict(clip='cd_regen', at='ChatGPT'),
                               dict(clip='cd_hai_buoc', at='không được')]),
     ])

outro('Lưu video này lại, <#0.3#> lần sau câu trả lời cụt giữa chừng thì làm đúng hai bước đó.',
      title='', kicker='', sub='',
      show='Lưu video này lại, lần sau câu trả lời cụt giữa chừng thì làm đúng hai bước đó.',
      beats=[dict(k='luu', cuts=[dict(clip='cd_luu'),
                                 dict(clip='cd_nhac_lai', at='lần sau')])])

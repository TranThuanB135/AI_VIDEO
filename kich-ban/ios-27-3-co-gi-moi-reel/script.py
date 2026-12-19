# -*- coding: utf-8 -*-
"""Video ngắn: "iOS 27.3 có gì mới" (mục tiêu 28-34 giây, dọc 9:16).
Viết 19/12/2026 (chỉ nội dung: CHƯA tạo hình, CHƯA thu giọng). Hai vòng duyệt ở duyet.md.
Hình: clip AI Gemini Pro (aiv_*) + 1 clip kho Pixabay (st_*), xem tai-nguyen.json và gemini-prompts.md; chưa chạy được run.py cho tới khi có clip.
Màn hình điện thoại trong clip mờ, KHÔNG logo, KHÔNG chữ trong clip; chữ do engine đè (head). KHÔNG nhãn "Ảnh minh họa" (chủ bỏ 19/12/2026).
Tab dọc của Safari KHÔNG đưa vào lời đọc: chưa có nguồn nói iPhone thường có (xem research.md, giới hạn 3).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='iOS 27.3: Siri AI tiếng Việt và 3 thay đổi nữa',
     slug='ios-27-3-co-gi-moi',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Apple phát hành iOS 27.3 ngày 14/12/2026 (support.apple.com/en-us/149076, "Published Date: December 14, 2026"; bản tiếng Việt đề ngày 15/12): '
                'Siri AI thêm tiếng Việt, app Sức khỏe có Tuổi sức khỏe, Safari tự làm tối trang web, Chế độ chờ thêm mặt Lịch và Thời tiết.',
         'vn': 'Tiếng Việt là một trong bốn ngôn ngữ Siri AI thêm ở iOS 27.3; trang Apple Việt Nam có bản dịch ghi chú phát hành (support.apple.com/vi-vn/149076).',
     },
     hook_q='Siri AI mới trên iPhone của tôi dùng được tiếng Việt chưa?',
     ket='luu',
     mo_dau='doan',
     mo_dau_canh='giây 0: clip AI người phụ nữ cầm điện thoại nói với nó (màn hình mờ, không chữ, không logo); chữ to "Siri AI tiếng Việt" do engine đè từ khung 0; '
                 'từ "Siri AI": cận mặt đang lắng nghe; câu 2: gật đầu ngạc nhiên.',
     payoff_2s='giây 0-2: người nói với điện thoại, đúng việc câu 1 hỏi (Siri AI dùng bằng tiếng Việt); câu trả lời "Rồi" ở câu 2 (giây 4-6)')

SAY = ('Chào các bạn, <#0.2#> Siri AI mới của iPhone dùng được tiếng Việt chưa? <#0.2#> '
       'Rồi, <#0.2#> từ iOS hai mươi bảy chấm ba. '
       'Siri AI cần từ iPhone mười lăm Pro trở lên, <#0.2#> mỗi ngày có giới hạn lượt dùng khá cao. '
       'App Sức khỏe có chỉ số Tuổi sức khỏe, <#0.2#> cũng từ mười lăm Pro, cần Apple Watch. '
       'Safari có thể tự làm tối trang web không có chế độ tối. '
       'Chế độ chờ thêm mặt Lịch và Thời tiết. '
       'iPhone mười một trở lên cài được iOS hai mươi bảy chấm ba.')

SHOW = ('Chào các bạn, Siri AI mới của iPhone dùng được tiếng Việt chưa? '
        'Rồi, từ iOS 27.3. '
        'Siri AI cần từ iPhone 15 Pro trở lên, mỗi ngày có giới hạn lượt dùng khá cao. '
        'App Sức khỏe có chỉ số Tuổi sức khỏe, cũng từ 15 Pro, cần Apple Watch. '
        'Safari có thể tự làm tối trang web không có chế độ tối. '
        'Chế độ chờ thêm mặt Lịch và Thời tiết. '
        'iPhone 11 trở lên cài được iOS 27.3.')

shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         # Hình: clip AI Gemini Pro cắt từ 4 video (siri_goc, dt_cac_doi, suc_khoe, dem_cuoi) + 1 clip kho. Chữ to do engine đè (head).
         dict(k='mo', head='Siri AI\n[[tiếng Việt]]',
              cuts=[dict(clip='aiv_noi_voi_dt', nguoi=True, vat=True),
                    dict(clip='aiv_nghe_tra_loi', at='Siri AI')]),
         dict(k='roi', head='iOS 27.3',
              cuts=[dict(clip='aiv_gat_dau')]),
         dict(k='may', head='Từ iPhone\n[[15 Pro]]',
              cuts=[dict(clip='aiv_dt_pro'),
                    dict(clip='aiv_tay_xoay_dt', at='trở lên'),
                    dict(clip='aiv_dt_dat_ban', at='giới hạn')]),
         dict(k='suc_khoe', head='Tuổi\n[[sức khỏe]]',
              cuts=[dict(clip='aiv_di_bo'),
                    dict(clip='aiv_dong_ho', at='cũng từ'),
                    dict(clip='aiv_xem_dt', at='cần Apple Watch')]),
         dict(k='safari', head='Safari\n[[tự tối]]',
              cuts=[dict(clip='st_dem_choi_mat'),
                    dict(clip='aiv_dem_thu_gian', at='tự làm tối')]),
         dict(k='cho', head='Chế độ chờ\n[[mới]]',
              cuts=[dict(clip='aiv_standby_dau_giuong'),
                    dict(clip='aiv_standby_can', at='Lịch')]),
         dict(k='cai', head='iPhone 11\n[[trở lên]]',
              cuts=[dict(clip='aiv_hai_dt'),
                    dict(clip='aiv_dt_xep_hang', at='cài được')]),
     ])

outro('Lưu video lại, <#0.3#> Dealy hẹn gặp lại các bạn.',
      title='', kicker='', sub='',
      show='Lưu video lại, Dealy hẹn gặp lại các bạn.',
      beats=[dict(k='chot', cuts=[dict(clip='aiv_cuoi_ket'),
                                  dict(clip='aiv_vay_tay', at='Dealy')])])

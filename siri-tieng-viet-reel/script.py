# -*- coding: utf-8 -*-
"""Video ngắn: "Siri AI hiểu tiếng Việt trên iOS 27.3" (khoảng 41 giây, dọc 9:16).

!!! 16/12/2026: BẢN THẢO CŨ, CHƯA SỬA. Chủ không quay màn hình nên 19 cảnh q_* không có; đã tìm hình thật thay thế
(research.md mục 5) nhưng KHÔNG ĐỦ CLIP THẬT để dựng reel >= 15 giây theo luật. Đừng chạy run.py với tệp này.

Bản 1 (15/12/2026), viết theo luật mới 15/12 (chủ dự án chốt, đang ở commit cục bộ trên máy chủ dự án):
  - KHÔNG cảnh tự vẽ: không mk_*, không own=True, không màn hình vẽ lại, không sơ đồ vẽ.
  - Hình chính là hình thật đúng chủ đề:
      q_*    quay màn hình iPhone thật (iOS 27.3, Siri AI tiếng Việt) do chủ dự án tự quay, xem danh-sach-quay.md;
      ap_*   video/ảnh báo chí chính thức của Apple (Apple Newsroom), link tải trong tai-nguyen.json;
      st_*   clip Pixabay, chỉ làm phụ (2 cảnh: tay người thật ở giây 0, iPhone đời cũ).
  - Không dẫn nguồn trên hình, không dòng nguồn trong title.txt. Nguồn nằm trong research.md (hồ sơ nội bộ).
  - Không câu mồi: lời đọc, thẻ cuối, title.txt không kết bằng "?", không xin bình luận/thả tim/chia sẻ/tag.
  - Video hướng dẫn: câu 7–8 là các bước làm theo được.
24 hình khác nhau, không lặp hình, 2 ảnh tĩnh (mỗi ảnh ≤ 1,5 giây).
Đáp án (máy nào dùng được, bật thế nào) bắt đầu ở câu 7, khoảng 52% lời đọc; sau đó 3 câu.
2 con số (iOS 27.3, iPhone 15 Pro), 0 mốc năm. Nguồn từng câu: research.md.

LỜI ĐỌC PHỤ THUỘC CẢNH QUAY: câu 1 và câu 10 nói "gom ảnh thành album", câu 3 nói "email, tin nhắn,
ảnh và tệp", câu 9 nói "hẹn giờ, báo thức". Nếu Siri AI trên máy bạn KHÔNG làm được việc nào đó khi quay,
sửa câu đó cho khớp với điều đã quay được (xem danh-sach-quay.md, cột "nếu không được"), rồi mới tạo giọng.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Siri AI hiểu tiếng Việt trên iOS 27.3',
     slug='siri-tieng-viet',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': 'Apple phát hành iOS 27.3 ngày 14/12/2026 giờ Mỹ (rạng sáng 15/12 giờ Việt Nam); '
                'Siri AI thêm tiếng Việt cùng tiếng Trung phồn thể, Na Uy, Thổ Nhĩ Kỳ (MacRumors, ZNews, Dân trí).',
         'vn': 'Tiếng Việt nằm trong 10 ngôn ngữ đầu tiên của Siri AI; Apple nói đã dạy riêng giọng Bắc và giọng Nam '
               '(Greg Joswiak trả lời ZNews, 15/12/2026).',
     },
     hook_kind='ban',
     hook_q='Máy của bạn có dùng được Siri AI tiếng Việt không, và bật ở đâu?',
     answer_at=7,
     mo_dau='loi-ich',
     mo_dau_canh='giây 0: bàn tay người thật cầm iPhone đưa lên gần miệng như đang nói; '
                 'giây ~1: màn hình iPhone thật sáng viền Siri, câu lệnh tiếng Việt hiện thành chữ; '
                 'giây ~2,3: album ảnh mới hiện ra trong ứng dụng Ảnh.')

SAY = ('Bạn nói tiếng Việt, Siri tự gom ảnh thành album. '
       'iOS hai mươi bảy chấm ba vừa ra, Siri AI đã hiểu tiếng Việt. '
       'Một câu lệnh, nó lục cả email, tin nhắn, ảnh và tệp. '
       'Apple dạy riêng cho Siri cả giọng Bắc lẫn giọng Nam. '
       'Nhưng iPhone đời cũ lên bản mới xong vẫn không có Siri AI. '
       'Phải từ iPhone mười lăm Pro trở lên. '
       'Máy đủ đời thì cập nhật, đặt ngôn ngữ máy và ngôn ngữ Siri cùng là tiếng Việt. '
       'Rồi vào mục Siri trong Cài đặt, bật Siri AI và chờ máy tải dữ liệu. '
       'Siri AI có giới hạn lượt mỗi ngày, hết lượt vẫn hẹn giờ, báo thức như cũ. '
       'Còn lục ảnh, tìm tin nhắn, giờ bạn chỉ việc nói tiếng Việt.')

SHOW = ('Bạn nói tiếng Việt, Siri tự gom ảnh thành album. '
        'iOS 27.3 vừa ra, Siri AI đã hiểu tiếng Việt. '
        'Một câu lệnh, nó lục cả email, tin nhắn, ảnh và tệp. '
        'Apple dạy riêng cho Siri cả giọng Bắc lẫn giọng Nam. '
        'Nhưng iPhone đời cũ lên bản mới xong vẫn không có Siri AI. '
        'Phải từ iPhone 15 Pro trở lên. '
        'Máy đủ đời thì cập nhật, đặt ngôn ngữ máy và ngôn ngữ Siri cùng là tiếng Việt. '
        'Rồi vào mục Siri trong Cài đặt, bật Siri AI và chờ máy tải dữ liệu. '
        'Siri AI có giới hạn lượt mỗi ngày, hết lượt vẫn hẹn giờ, báo thức như cũ. '
        'Còn lục ảnh, tìm tin nhắn, giờ bạn chỉ việc nói tiếng Việt.')

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ mà hình đó bắt đầu.
# nguoi=True: cut mở đầu có tay người thật (luật 3 giây đầu).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         # 1. giây 0 tay người thật (Pixabay, phụ) -> Siri nhận lệnh -> album hiện ra
         dict(k='mo', cuts=[dict(clip='st_tay_noi_iphone', nguoi=True, cx=0.5),
                            dict(clip='q_siri_lenh_album', at='Siri tự'),
                            dict(clip='q_album_moi', at='thành album')]),
         # 2. video báo chí Apple -> màn hình Giới thiệu thấy Phiên bản iOS 27.3
         dict(k='ra', cuts=[dict(clip='ap_siri_ai_hero'),
                            dict(clip='q_phien_ban_ios', at='Siri AI')]),
         # 3. tìm email -> tìm tệp
         dict(k='luc', cuts=[dict(clip='q_tim_email'),
                             dict(clip='q_tim_tep', at='ảnh và')]),
         # 4. ảnh Apple (Siri soạn email) -> chữ lệnh tiếng Việt có dấu trên màn hình thật
         dict(k='giong', head='Giọng [[Bắc]] lẫn [[Nam]]',
              cuts=[dict(img='anh_ap_siri_email', frm=(0.5, 0.45, 1.0), to=(0.5, 0.4, 1.1)),
                    dict(clip='q_siri_chu_tieng_viet', at='riêng cho')]),
         # 5. cú lật: iPhone đời cũ (Pixabay, phụ) -> màn hình đang tải bản cập nhật
         dict(k='lat', cuts=[dict(clip='st_iphone_cu'),
                             dict(clip='q_dang_tai_ios', at='vẫn không')]),
         # 6. Tên kiểu máy -> ảnh Apple ứng dụng Siri trên iPhone 18 Pro
         dict(k='may', head='Từ [[iPhone 15 Pro]]',
              cuts=[dict(clip='q_ten_kieu_may'),
                    dict(img='anh_ap_siri_app', frm=(0.5, 0.5, 1.12), to=(0.5, 0.5, 1.0), at='trở lên')]),
         # 7. ĐÁP ÁN, bước 1–2: cập nhật -> ngôn ngữ máy -> ngôn ngữ Siri
         dict(k='buoc1', cuts=[dict(clip='q_cap_nhat_phan_mem'),
                               dict(clip='q_ngon_ngu_may', at='ngôn ngữ máy'),
                               dict(clip='q_ngon_ngu_siri', at='ngôn ngữ Siri')]),
         # 8. bước 3: mục Siri -> bật Siri AI -> đang tải
         dict(k='buoc2', cuts=[dict(clip='q_muc_siri'),
                               dict(clip='q_bat_siri_ai', at='bật Siri'),
                               dict(clip='q_tai_du_lieu', at='chờ máy')]),
         # 9. giới hạn lượt: Siri hẹn giờ -> Siri đặt báo thức
         dict(k='luot', cuts=[dict(clip='q_hen_gio'),
                              dict(clip='q_bao_thuc', at='báo thức')]),
         # 10. kết: tìm tin nhắn -> album (hình cuối gần giống hình đầu)
         dict(k='ket', cuts=[dict(clip='q_tim_tin_nhan'),
                             dict(clip='q_album_ket', at='bạn chỉ')]),
     ])

# Thẻ cuối: câu chốt, không hỏi.
outro('Cập nhật, đổi ngôn ngữ, bật Siri AI.',
      title='', kicker='', sub='',
      beats=[dict(k='chot', clip='q_siri_cho_lenh', head='Siri nghe [[tiếng Việt]]')])

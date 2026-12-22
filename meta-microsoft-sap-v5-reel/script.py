# -*- coding: utf-8 -*-
"""Video ngắn (BẢN NHÁP KHÔNG TIẾNG): "Microsoft và Meta cùng sự cố ngày 14/12/2026" (~2 phút, dọc 9:16).

Bản v5 (16/12/2026), luật 16/12: KHÔNG hình vẽ, KHÔNG ghi nguồn trên video, kết bằng câu chốt không hỏi.
Lời đọc = ĐÚNG NGUYÊN VĂN 22 câu của loi-doc.txt (chủ dự án giao, không sửa chữ nào). SHOW đọc thẳng từ tệp đó;
SAY chỉ đổi các con số sang cách đọc thành chữ (14/12, 7 giờ 28, 97,8%, 287, 2.253, 11 giờ 30), không đổi chữ nào khác.

Hình:
  - ms_az_*: clip chụp THẬT trang Azure status history của đúng sự cố YG6T-SK8 (Dealy chụp 16/12/2026);
  - mt_status_* / mt_cl_*: ảnh và clip chụp THẬT trang Meta Status (metastatus.com) ngày 14/12;
  - mt_dc_*: ảnh báo chí CHUNG của trung tâm dữ liệu Meta (không phải ảnh sự cố), chỉ đặt ở câu 20-22;
  - st_*: clip kho Pixabay, chỉ PHỤ. Câu 1, 10, 11, 14, 16, 17, 18 chỉ có hình kho (chưa tìm được hình thật);
    nhiều khóa st_*_b/_c/_d là đoạn KHÁC của cùng một clip kho dài (cắt bằng ffmpeg), xem research.md.
Không dùng ms_az_top (lộ thẻ DNS JR7S-M18, sự cố khác), mt_status_wa_bar (ô đỏ/cam không ghi ngày).
Nguồn từng câu: research.md.
"""
import io
import os

from docfilm import conf, shot, outro

conf(kind='short',
     title='Microsoft và Meta cùng sự cố ngày 14/12: hai vụ riêng, một hệ thống bên trong',
     slug='meta-microsoft-sap-v5',
     era=(2026, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     # Giọng: mặc định Cừu Ngộ Đạo qua 11max, không đặt voice ở đây.
     topic_why={
         'tin': 'Ngày 14/12/2026 dịch vụ lưu trữ Azure Storage của Microsoft lỗi hơn 11 tiếng ở nhiều vùng (trang Azure status '
                'history, tracking ID YG6T-SK8; TechRepublic, Business Standard/PTI, Verdict 14/12), IndiGo hủy 287 chuyến; '
                'cùng ngày Facebook, Instagram, WhatsApp gián đoạn khoảng ba tiếng (metastatus.com; Euronews 14/12, Archyde).',
         'vn': 'Trang Meta Status ghi giờ GMT+7: Ads Manager báo lỗi 10:50 sáng 14/12 theo giờ Việt Nam; người dùng Facebook, '
               'Messenger ở Việt Nam là một phần số người bị ảnh hưởng.',
     },
     hook_kind='ban',
     hook_q='Vì sao một hãng bay phải cấp thẻ bằng tay, và lỗi nằm ở đâu?',
     answer_at=14,
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: người thật (phi công, tiếp viên, hành khách) kéo vali trong hành lang sân bay; '
                 'giây ~1,8: sảnh làm thủ tục đông người xếp hàng ở quầy; '
                 'giây ~3,3: người đứng trước bảng chuyến bay điện tử màu cam.')

_LINES = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'loi-doc.txt'), encoding='utf-8').read().split('\n')
_LINES = [x.strip() for x in _LINES if x.strip()]
assert len(_LINES) == 22, len(_LINES)

# SHOW = nguyên văn loi-doc.txt (số hiển thị bằng chữ số).
SHOW = ' '.join(_LINES)

# SAY: chỉ thay các con số bằng chữ để giọng đọc đúng; mọi chữ khác giữ nguyên.
_DOC = [
    ('14/12', 'mười bốn tháng mười hai'),
    ('7 giờ 28', 'bảy giờ hai mươi tám'),
    ('97,8%', 'chín mươi bảy phẩy tám phần trăm'),
    ('287 trên 2.253', 'hai trăm tám mươi bảy trên hai nghìn hai trăm năm mươi ba'),
    ('11 giờ 30', 'mười một giờ ba mươi'),
    ('Gần 11 giờ trưa', 'Gần mười một giờ trưa'),
]
SAY = SHOW
for a, b in _DOC:
    assert a in SAY, a
    SAY = SAY.replace(a, b)

# Mỗi câu một beat; cuts = các hình cắt nhau trong câu, `at` = cụm từ (của SHOW) mà hình đó bắt đầu.
# nguoi=True: cut mở đầu có người thật (luật 3 giây đầu).
shot(SAY, show=SHOW,
     year_pos=2026,
     beats=[
         # 1. Hãng bay lớn nhất Ấn Độ phải cấp thẻ bằng tay. (chỉ hình kho)
         dict(k='hang', cuts=[dict(clip='st_ms_vali', ss=1.0, nguoi=True),
                              dict(clip='st_ms_hall', ss=2.5, at='Ấn Độ'),
                              dict(clip='st_ms_bang', at='cấp thẻ')]),
         # 2. Rạng sáng 14/12, lỗi không nằm ở sân bay, mà ở kho dữ liệu đám mây của Microsoft, tên là Azure Storage.
         dict(k='kho', cuts=[dict(clip='st_ms_ghe'),
                             dict(clip='st_ms_vali_b', at='sân bay'),
                             dict(clip='st_ms_may_chu', at='kho dữ'),
                             dict(clip='ms_az_card', ss=0.7, at='của Microsoft')]),
         # 3. Rất nhiều công ty thuê kho này để chứa dữ liệu cho máy chủ và cơ sở dữ liệu của họ.
         dict(k='thue', cuts=[dict(clip='st_ms_ky_su', ss=0.3),
                              dict(clip='st_ms_switch', at='chứa dữ liệu'),
                              dict(clip='ms_az_what', at='cơ sở dữ liệu')]),
         # 4. Trên các máy trong kho có một phần mềm tên Host Agent, lo quản lý từng máy chủ.
         dict(k='host', cuts=[dict(clip='st_ms_phong_may'),
                              dict(clip='ms_az_host', at='phần mềm')]),
         # 5. Đêm đó, phần mềm này bị lỗi bộ nhớ, tự tắt hoặc không bật lên được, và máy chủ ngừng hoạt động bình thường.
         dict(k='loi', cuts=[dict(clip='st_ms_phong_may_b'),
                             dict(clip='ms_az_mem', at='lỗi bộ nhớ'),
                             dict(clip='st_ms_terminal', at='tự tắt')]),
         # 6. Lỗi xảy ra cùng lúc ở nhiều khu vực của Azure trên thế giới.
         dict(k='khuvuc', cuts=[dict(clip='ms_az_khuvuc'),
                                dict(clip='st_ms_trung_tam', at='của Azure')]),
         # 7. Hai tiếng sau, Microsoft tìm ra Host Agent là nghi phạm và dừng mọi đợt triển khai mới để lỗi không lan thêm.
         dict(k='nghi', cuts=[dict(clip='st_ms_ky_su_b'),
                              dict(clip='ms_az_nghi', at='Host Agent'),
                              dict(clip='ms_az_dung', at='dừng mọi')]),
         # 8. Họ phải dọn trạng thái và khởi động lại phần mềm này trên từng cụm máy.
         dict(k='don', cuts=[dict(clip='ms_az_restart'),
                             dict(clip='st_ms_terminal_b', at='khởi động lại')]),
         # 9. Tới 7 giờ 28 sáng giờ Việt Nam, khoảng 97,8% máy đã chạy lại.
         dict(k='chay', head='[[97,8%]]',
              cuts=[dict(clip='ms_az_978'),
                    dict(clip='st_ms_ky_su_c', at='máy đã')]),
         # 10. Khách muốn chuyển gấp sang kho dự phòng cũng có rủi ro, vì phần dữ liệu chưa kịp sao chép có thể mất. (chỉ hình kho)
         dict(k='rui', cuts=[dict(clip='st_ms_ky_su_d'),
                             dict(clip='st_ms_phong_may_c', at='cũng có'),
                             dict(clip='st_ms_phong_may_d', at='chưa kịp')]),
         # 11. Ở Ấn Độ, 287 trên 2.253 chuyến IndiGo bị hủy, hơn năm mươi mốt nghìn khách bị ảnh hưởng. (chỉ hình kho)
         dict(k='indigo', cuts=[dict(clip='st_ms_bang_b'),
                                dict(clip='st_ms_hall_b', at='chuyến'),
                                dict(clip='st_ms_vali_c', at='hơn năm'),
                                dict(clip='st_ms_hall_c', at='bị ảnh')]),
         # 12. Tới 11 giờ 30 trưa, sau hơn mười một tiếng, Microsoft mới báo xử lý xong.
         dict(k='xong', cuts=[dict(clip='ms_az_0430'),
                              dict(clip='ms_az_next', at='Microsoft mới')]),
         # 13. Microsoft nói không thấy dấu hiệu tấn công mạng, và vẫn đang tìm thay đổi nào gây ra lỗi.
         dict(k='mang', cuts=[dict(clip='ms_az_cyber'),
                              dict(clip='ms_az_change', at='vẫn đang')]),
         # 14. Cùng ngày, Facebook, Instagram và WhatsApp cũng gặp sự cố, nhưng là một vụ hoàn toàn khác. (chỉ hình kho)
         dict(k='meta', cuts=[dict(clip='st_mt_mxh2', ss=0.3),
                              dict(clip='st_mt_mxh2_b', at='cũng gặp'),
                              dict(clip='st_mt_phone_ket', at='một vụ')]),
         # 15. Gần 11 giờ trưa giờ Việt Nam, trang trạng thái của Meta bắt đầu báo lỗi. (Ads Manager 10:50, KHÔNG phải WhatsApp 12:24)
         dict(k='gan11', cuts=[dict(clip='st_mt_mxh2_c'),
                               dict(clip='mt_cl_ads_scroll', at='trang trạng'),
                               dict(img='mt_status_ads', at='bắt đầu', frm=(0.5, 0.30, 1.0), to=(0.5, 0.42, 1.25))]),
         # 16. Trên Facebook, nhiều người không đăng nhập được hoặc không đăng được bài mới. (chỉ hình kho)
         dict(k='fb', cuts=[dict(clip='st_mt_mxh2_d'),
                            dict(clip='st_mt_quay', at='hoặc không')]),
         # 17. Instagram báo lỗi khi tải bảng tin, ảnh và video không tải lên được. (chỉ hình kho)
         dict(k='ig', cuts=[dict(clip='st_mt_mxh'),
                            dict(clip='st_mt_chup', at='ảnh và'),
                            dict(clip='st_mt_mxh_b', at='không tải lên')]),
         # 18. WhatsApp thì nhiều người không gửi được ảnh và video, dù có người vẫn nhắn chữ được. (chỉ hình kho)
         dict(k='wa', cuts=[dict(clip='st_mt_chup_b'),
                            dict(clip='st_mt_chat_b', at='dù có'),
                            dict(clip='st_mt_chat', at='vẫn nhắn')]),
         # 19. Trình quản lý quảng cáo của Facebook và WhatsApp Business cũng bị gián đoạn.
         dict(k='qc', cuts=[dict(clip='st_mt_quang_cao'),
                            dict(clip='mt_cl_wa_scroll', at='và WhatsApp')]),
         # 20. Khoảng ba tiếng sau, Meta báo đã khắc phục.
         dict(k='khacphuc', cuts=[dict(img='mt_status_wa_list', frm=(0.5, 0.35, 1.0), to=(0.5, 0.5, 1.2)),
                                  dict(img='mt_dc_ky_su_odense', at='Meta báo', frm=(0.3, 0.45, 1.0), to=(0.45, 0.5, 1.2))]),
         # 21. Meta nói đây là lỗi kỹ thuật ở một hệ thống nội bộ, không phải tấn công mạng, nhưng chưa nói là hệ thống nào.
         #     (ảnh chung của trung tâm dữ liệu Meta, KHÔNG phải hình sự cố)
         dict(k='noibo', cuts=[dict(img='mt_dc_ky_su_papillion', frm=(0.5, 0.5, 1.0), to=(0.4, 0.5, 1.2)),
                               dict(img='mt_dc_may_chu', at='lỗi kỹ', frm=(0.4, 0.5, 1.0), to=(0.6, 0.5, 1.2)),
                               dict(clip='st_mt_phong_may', at='một hệ thống'),
                               dict(img='mt_dc_tu_may', at='tấn công', frm=(0.5, 0.4, 1.0), to=(0.5, 0.6, 1.2)),
                               dict(clip='st_mt_ky_su', at='nhưng chưa'),
                               dict(img='mt_dc_lam_mat', at='hệ thống nào', frm=(0.4, 0.5, 1.0), to=(0.5, 0.5, 1.2))]),
         # 22. Hai sự cố riêng, cùng một ngày, đều bắt đầu từ một hệ thống bên trong mà người dùng không nhìn thấy.
         dict(k='chung', cuts=[dict(img='mt_dc_quat', frm=(0.4, 0.5, 1.0), to=(0.55, 0.5, 1.2)),
                               dict(img='mt_dc_clonee', at='cùng một', frm=(0.5, 0.5, 1.0), to=(0.5, 0.5, 1.2)),
                               dict(img='mt_dc_prineville', at='đều bắt', frm=(0.5, 0.5, 1.0), to=(0.4, 0.5, 1.2)),
                               dict(img='mt_dc_odense', at='hệ thống bên', frm=(0.5, 0.5, 1.0), to=(0.55, 0.5, 1.2)),
                               dict(clip='st_mt_quang_cao_b', at='người dùng')]),
     ])

# Thẻ cuối: câu chốt dựa đúng ý câu 22, không hỏi, không thêm dữ kiện.
outro('Hai sự cố riêng, nhưng cả hai nằm ở tầng bên trong mà người dùng không thấy.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', cuts=[dict(img='mt_status_wa_loi', frm=(0.5, 0.40, 1.0), to=(0.5, 0.55, 1.25)),
                                 dict(clip='mt_cl_wa_expand', at='nhưng cả')])])

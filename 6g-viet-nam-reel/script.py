# -*- coding: utf-8 -*-
"""Video ngắn giải thích: 6G là gì, nhanh hơn 5G ra sao, khi nào Việt Nam có (mục tiêu 40-50 giây, dọc 9:16). Viết 21/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Chưa duyệt: người viết không tự duyệt (subagent duyệt riêng ghi duyet.md).
Nhân vật: Nhi và Khoa (references/nhan-vat.md), chỉ diễn xuất không nói, ít lộ mặt; bộ đồ riêng của reel này ghi ở tai-nguyen.json.
Mốc Viettel lấy từ công bố MWC 2026 (03/2026, bài gốc đã mở). Phát biểu REV-ECIT 19/12 (2027-2028, 2030) KHÔNG dùng vì chưa tìm được bài gốc.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='ITU nêu mục tiêu nghiên cứu cho 6G: tốc độ đỉnh tới 200 gigabit mỗi giây, gấp 10 lần 5G; người dùng chỉ gấp 3 đến 5 lần',
     slug='6g-viet-nam',
     era=(2023, 2029),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Viettel công bố lộ trình 6G tại MWC Barcelona 2026 (03/03/2026): thử nghiệm sớm hệ thống và thiết bị tiền thương mại năm 2028, chuẩn bị triển khai thương mại từ năm 2029; '
                'bản tin tổng hợp 20/12/2026 nhắc lại lộ trình 6G của Viettel (phát biểu REV-ECIT chưa tìm được bài gốc). 3GPP ấn định ngày chốt tiêu chuẩn 6G đầu tiên (10/06/2026).',
         'vn': 'Mạng di động Việt Nam đạt tốc độ tải xuống trung vị 230,31 Mbps, thứ 8 thế giới (Ookla, tháng 9/2026); Viettel là doanh nghiệp Việt Nam làm thiết bị 6G.',
     },
     hook_q='Mạng 6G nhanh hơn 5G bao nhiêu, bao giờ Việt Nam có?',
     ket='chot',
     mo_dau='doan',
     mo_dau_canh='giây 0: clip AI (Nhi, quay từ phía sau) một tay cầm điện thoại trơn không logo trên phố lúc chiều tà, tay đưa điện thoại lên; chuyển động ngay từ khung đầu; '
                 'chữ to "6G [[nhanh hơn?]]" do engine đè từ khung 0; phụ đề câu 1 từ lúc giọng bắt đầu (khoảng 0,44 giây).',
     payoff_2s='giây 0-2: tay cầm điện thoại giơ lên giữa khung, đúng vật câu 1 nói (mạng di động); mốc và tốc độ do lời đọc và phụ đề nói')

# Lời đọc: 5 câu + câu kết (kết có lời chào). say không chữ số; show có chữ số; số câu và số dấu chấm hai bên bằng nhau.
# Hình liền nhau từ cùng một video gốc: frm = to (không zoom riêng từng đoạn).
TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> sáu G nhanh hơn năm G bao nhiêu, bao giờ Việt Nam có? '
       'Theo mục tiêu nghiên cứu của ITU, <#0.2#> tốc độ đỉnh của sáu G có thể tới hai trăm gigabit mỗi giây, gấp mười lần năm G. '
       'Nhưng với người dùng, <#0.2#> ví dụ ITU nêu chỉ là ba trăm đến năm trăm megabit mỗi giây, <#0.2#> so với một trăm của năm G, tức gấp ba đến năm lần. '
       'Còn thời điểm cho Việt Nam, <#0.2#> Viettel công bố hồi tháng ba năm nay: <#0.2#> thử nghiệm sớm thiết bị sáu G vào năm hai nghìn không trăm hai mươi tám, <#0.2#> chuẩn bị triển khai thương mại từ năm hai nghìn không trăm hai mươi chín.')

SHOW = ('Chào các bạn, 6G nhanh hơn 5G bao nhiêu, bao giờ Việt Nam có? '
        'Theo mục tiêu nghiên cứu của ITU, tốc độ đỉnh của 6G có thể tới 200 gigabit mỗi giây, gấp 10 lần 5G. '
        'Nhưng với người dùng, ví dụ ITU nêu chỉ là 300 đến 500 megabit mỗi giây, so với 100 của 5G, tức gấp 3 đến 5 lần. '
        'Còn thời điểm cho Việt Nam, Viettel công bố hồi tháng ba năm nay: thử nghiệm sớm thiết bị 6G vào năm 2028, chuẩn bị triển khai thương mại từ năm 2029.')

shot(SAY, show=SHOW,
     year_pos=2028,
     beats=[
         dict(k='mo', head='6G [[nhanh hơn?]]',
              cuts=[dict(clip='g_tay_dt', frm=TINH, to=TINH, vat=True),
                    dict(clip='g_pho_lung', frm=TINH, to=TINH, at='hơn'),
                    dict(clip='g_ban_khoa', frm=TINH, to=TINH, at='bao giờ')]),
         dict(k='dinh', head='Tốc độ [[đỉnh]]',
              cuts=[dict(clip='g_tram_len', frm=TINH, to=TINH),
                    dict(clip='g_lab_tay', frm=TINH, to=TINH, at='cứu'),
                    dict(clip='g_tram_xa', frm=TINH, to=TINH, at='độ'),
                    dict(clip='g_lab_ban', frm=TINH, to=TINH, at='thể'),
                    dict(clip='g_pho_cuoi', frm=TINH, to=TINH, at='200'),
                    dict(clip='g_ban_tay', frm=TINH, to=TINH, at='gấp')]),
         dict(k='nguoi_dung', head='Người dùng [[3-5 lần]]',
              cuts=[dict(clip='g_hai_nguoi', frm=TINH, to=TINH),
                    dict(clip='g_pho_hai', frm=TINH, to=TINH, at='ví'),
                    dict(clip='g_lab_cuoi', frm=TINH, to=TINH, at='300'),
                    dict(clip='g_ban_dt', frm=TINH, to=TINH, at='mỗi'),
                    dict(clip='g_tram_dem', frm=TINH, to=TINH, at='100'),
                    dict(clip='g_tram_cuoi', frm=TINH, to=TINH, at='gấp')]),
         dict(k='khi_nao', head='Mốc [[2028, 2029]]',
              cuts=[dict(clip='g_lab_mach', frm=TINH, to=TINH),
                    dict(clip='g_ban_may', frm=TINH, to=TINH, at='Nam'),
                    dict(clip='g_cuoi3', frm=TINH, to=TINH, at='hồi'),
                    dict(clip='g_hai_vai', frm=TINH, to=TINH, at='thử'),
                    dict(clip='g_cuoi2', frm=TINH, to=TINH, at='bị'),
                    dict(clip='g_cua_so', frm=TINH, to=TINH, at='chuẩn'),
                    dict(clip='g_pho_tay', frm=TINH, to=TINH, at='thương')]),
     ])

outro('Tóm lại, <#0.2#> sáu G nhanh hơn trên giấy, còn ở Việt Nam mới là kế hoạch thử nghiệm của Viettel, chưa phải mạng cho người dùng. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại, 6G nhanh hơn trên giấy, còn ở Việt Nam mới là kế hoạch thử nghiệm của Viettel, chưa phải mạng cho người dùng. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='g_lab_ke', frm=TINH, to=TINH),
                                  dict(clip='g_cuoi0', frm=TINH, to=TINH, at='ở'),
                                  dict(clip='g_cuoi1', frm=TINH, to=TINH, at='Viettel')]),
             dict(k='chao', cuts=[dict(clip='g_chao')])])

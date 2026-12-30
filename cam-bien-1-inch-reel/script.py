# -*- coding: utf-8 -*-
"""Video ngắn giải thích: cảm biến camera "1 inch" trên điện thoại không rộng 1 inch (khoảng 40 giây, dọc 9:16). Viết 30/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Nguồn T: trang thông số Sony DSC-RX100 ("1.0" type (13.2 x 8.8mm)"; chéo tự tính khoảng 15,9 mm, khoảng 62% của 25,4 mm);
DPReview 2002, tài liệu Oxford 2012, Wikipedia "Video camera tube" (tên gọi theo đường kính ngoài ống thu hình, phần thu hình khoảng hai phần ba;
mức D mạnh cho chuyện lịch sử nên lời đọc nói kèm "giới nhiếp ảnh giải thích"); trang Samsung Semiconductor ISOCELL HPU (tên, ngày 28/12/2026);
9to5Google 28/12/2026 (báo ghi khổ 1/1.1 inch; lời đọc nói rõ là báo ghi).
Điều kiện duyệt đề tài (de-tai.md): số dẫn Sony, "chưa tới hai phần ba"; ống thủy tinh không năm, không hãng; 1/1.1 inch là theo báo;
không gọi tên máy cụ thể là máy 1 inch; không nói lừa đảo; thước không chữ số; sơ đồ code đúng tỉ lệ; ảnh Commons ống vidicon; ảnh Samsung chính thức.
Không nhân vật (chỉ bàn tay). Cảnh vẽ bằng code nằm ở canh-cam-bien-1-inch.py (đề xuất chép vào doc/canh/).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Cảm biến camera 1 inch chỉ chéo khoảng 16 mm, chưa tới hai phần ba inch',
     slug='cam-bien-1-inch',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Samsung Semiconductor đăng trang ISOCELL HPU ngày 28/12/2026; 9to5Google cùng ngày ghi khổ 1/1.1 inch, 200 MP (đọc 30/12/2026).',
         'sai': 'Người xem tưởng "1 inch" là bề ngang thật của cảm biến; thông số Sony ghi khổ 1 inch chỉ 13,2 x 8,8 mm, chéo khoảng 16 mm (đọc 30/12/2026).',
     },
     hook_q='Điện thoại quảng cáo camera cảm biến 1 inch, vậy nó to bằng 2,54 cm thật à?',
     ket='chot',
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: clip AI bàn tay đặt một thước kẻ thép chỉ có vạch mm (không chữ số) cạnh cụm camera lớn sau lưng điện thoại trơn; '
                 'giây 1,6: máy quay lướt thấp dọc vạch mm sát ống kính; giây 3,0: nhíp gắp con chip cảm biến trơn khỏi khay; '
                 'chữ to "Cảm biến [[1 inch?]]" do engine đè từ khung 0 suốt 3 giây đầu.',
     payoff_2s='giây 0-2: thước đặt cạnh cụm camera là đúng phép đo câu 1 hỏi; câu 2 trả lời ngay: đường chéo chỉ khoảng 16 mm, chưa tới hai phần ba inch')

TINH = [0.5, 0.5, 1]


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


SAY = ('Chào các bạn, cảm biến một inch trên điện thoại có to đúng một inch không? '
       'Không, đường chéo chỉ khoảng mười sáu mi li mét, chưa tới hai phần ba inch. '
       'Thông số Sony ghi khổ một inch chỉ mười ba phẩy hai nhân tám phẩy tám mi li mét. '
       'Giới nhiếp ảnh giải thích, tên này có từ thời máy quay dùng ống thủy tinh. '
       'Một inch là đường kính ngoài cả cái ống, phần thu hình chỉ khoảng hai phần ba. '
       'Cảm biến ISOCELL HPU Samsung vừa ra cũng ghi khổ một phần một phẩy một inch, theo báo công nghệ.')

SHOW = ('Chào các bạn, cảm biến 1 inch trên điện thoại có to đúng 1 inch không? '
        'Không, đường chéo chỉ khoảng 16 mm, chưa tới hai phần ba inch. '
        'Thông số Sony ghi khổ 1 inch chỉ 13,2 x 8,8 mm. '
        'Giới nhiếp ảnh giải thích, tên này có từ thời máy quay dùng ống thủy tinh. '
        'Một inch là đường kính ngoài cả cái ống, phần thu hình chỉ khoảng hai phần ba. '
        'Cảm biến ISOCELL HPU Samsung vừa ra cũng ghi khổ 1/1,1 inch, theo báo công nghệ.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Cảm biến [[1 inch?]]',
              cuts=[c('a_thuoc', vat=True), c('a_vach', at='1 inch trên'), c('c_nhac', at='có to đúng')]),
         dict(k='cheo', head='Chéo [[khoảng 16 mm]]',
              cuts=[c('c_soi'), c('s_khung', at='chỉ khoảng')]),
         dict(k='sony', head='Sony: [[13,2 x 8,8]]',
              cuts=[c('c_mat'), c('v_sony0', at='ghi khổ'), c('v_sony1', at='chỉ 13,2')]),
         dict(k='ong', head='Từ [[ống thủy tinh]]',
              cuts=[c('d_ban'), c('d_cam', at='có từ thời'), dict(img='cm_vidicon', at='dùng ống')]),
         dict(k='duong_kinh', head='Đo [[cả cái ống]]',
              cuts=[c('d_mat'), c('s_ong', at='phần thu hình')]),
         dict(k='samsung', head='Samsung: [[1/1,1 inch]]',
              cuts=[c('c_hpu'), c('v_hpu0', at='cũng ghi'), c('v_hpu1', at='khổ')]),
     ])

outro('Nên chữ inch chỉ là tên gọi chung, không phải thước đo: so số mi li mét hoặc ảnh chụp mẫu. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Nên chữ inch chỉ là tên gọi chung, không phải thước đo: so số milimét hoặc ảnh chụp mẫu. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('a_cum'), c('a_nhac', at='không phải'), c('v_mm', at='so số'), c('e_so', at='hoặc ảnh')]),
             dict(k='chao', cuts=[c('e_chup')])])

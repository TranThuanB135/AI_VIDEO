# -*- coding: utf-8 -*-
"""Video ngắn giải thích: cảm biến camera "1 inch" trên điện thoại không rộng 1 inch (khoảng 40 giây, dọc 9:16). Viết 30/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Nguồn T: trang thông số Sony DSC-RX100 ("1.0" type (13.2 x 8.8mm)"; chéo tự tính khoảng 15,9 mm, khoảng 62% của 25,4 mm);
DPReview 2002, tài liệu Oxford 2012, Wikipedia "Video camera tube" (tên gọi theo đường kính ngoài ống thu hình, phần thu hình khoảng hai phần ba;
mức D mạnh cho chuyện lịch sử nên lời đọc nói kèm "giới nhiếp ảnh giải thích"); trang Samsung Semiconductor ISOCELL HPU (tên, ngày 28/12/2026);
9to5Google 28/12/2026 (báo gọi là "near-1-inch"; lời đọc nói rõ là báo công nghệ gọi, không gán con số cho Samsung).
Sửa vòng 1 (30/12/2026, theo duyet.md và doi-chieu-truoc.md): câu 3 nói rõ máy ảnh Sony RX100; câu 4 "ống thu hình bằng thủy tinh";
câu 6 bỏ phân số 1/1,1, khép vòng "cách gọi theo ống thu hình"; câu 7 đổi việc làm thành "so ảnh chụp mẫu"; bỏ chữ to bốn beat.
Điều kiện duyệt đề tài (de-tai.md): số dẫn Sony, "chưa tới hai phần ba"; ống thủy tinh không năm, không hãng; khổ HPU chỉ theo báo;
không gọi tên máy cụ thể là máy 1 inch; không nói lừa đảo; thước không chữ số; sơ đồ code đúng tỉ lệ; ống thu hình là clip AI (ảnh Commons ống vidicon đã bỏ vì CC BY-SA 3.0, sửa vòng 2 kế hoạch hình); ảnh Samsung chính thức.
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
         'tin': 'Samsung Semiconductor đăng trang ISOCELL HPU ngày 28/12/2026; 9to5Google cùng ngày gọi là cảm biến gần 1 inch (near-1-inch) (đọc 30/12/2026).',
         'sai': 'Người xem tưởng "1 inch" là bề ngang thật của cảm biến; thông số máy ảnh Sony RX100 ghi khổ 1 inch chỉ 13,2 x 8,8 mm, chéo khoảng 16 mm (đọc 30/12/2026).',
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
       'Thông số máy ảnh Sony a ích một trăm ghi khổ một inch chỉ rộng mười ba phẩy hai, cao tám phẩy tám mi li mét. '
       'Giới nhiếp ảnh giải thích, tên này có từ thời máy quay dùng ống thu hình bằng thủy tinh. '
       'Một inch là đường kính ngoài cả cái ống, phần thu hình chỉ khoảng hai phần ba. '
       'Cảm biến Samsung vừa công bố, báo công nghệ gọi là gần một inch, cũng là cách gọi theo ống thu hình.')

SHOW = ('Chào các bạn, cảm biến 1 inch trên điện thoại có to đúng 1 inch không? '
        'Không, đường chéo chỉ khoảng 16 mm, chưa tới hai phần ba inch. '
        'Thông số máy ảnh Sony RX100 ghi khổ 1 inch chỉ rộng 13,2, cao 8,8 mm. '
        'Giới nhiếp ảnh giải thích, tên này có từ thời máy quay dùng ống thu hình bằng thủy tinh. '
        'Một inch là đường kính ngoài cả cái ống, phần thu hình chỉ khoảng hai phần ba. '
        'Cảm biến Samsung vừa công bố, báo công nghệ gọi là gần 1 inch, cũng là cách gọi theo ống thu hình.')

# Vòng 1 (duyet.md, doi-chieu-truoc.md): bỏ chữ to (head) ở bốn beat cheo, sony, duong_kinh, samsung vì đè tiêu đề sơ đồ code
# và mép trên thẻ chữ; chữ to beat samsung cũ còn gán 1/1,1 inch cho Samsung (điều kiện 3). Chỉ beat mo và ong còn chữ to.
shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Cảm biến [[1 inch?]]',
              cuts=[c('a_thuoc', vat=True), c('a_vach', at='1 inch trên'), c('c_nhac', at='có to đúng')]),
         dict(k='cheo',
              cuts=[c('c_soi'), c('s_khung', at='chỉ khoảng')]),
         dict(k='sony',
              cuts=[c('c_mat'), c('v_sony0', at='Sony RX100'), c('v_sony1', at='chỉ rộng')]),
         dict(k='ong', head='Từ [[ống thu hình]]',
              cuts=[c('d_may'), c('d_kinh', at='có từ thời'), c('d_ong', at='dùng ống')]),
         dict(k='duong_kinh',
              cuts=[c('d_mat'), c('s_ong', at='cả cái ống')]),
         dict(k='samsung',
              cuts=[c('c_hpu'), c('v_hpu0', at='báo công nghệ'), c('v_hpu1', at='gần 1 inch'), c('v_hpu2', at='cũng là')]),
     ])

outro('Nên chữ inch chỉ là tên gọi chung, không phải thước đo: muốn so camera, hãy so ảnh chụp mẫu. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Nên chữ inch chỉ là tên gọi chung, không phải thước đo: muốn so camera, hãy so ảnh chụp mẫu. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('a_cum'), c('a_nhac', at='không phải'), c('e_so', at='muốn so')]),
             dict(k='chao', cuts=[c('e_chup')])])

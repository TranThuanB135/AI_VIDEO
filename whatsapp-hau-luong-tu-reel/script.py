# -*- coding: utf-8 -*-
"""Video ngắn giải thích: tin nhắn đã mã hóa vẫn có thể bị "ghi trước, mở sau" khi có máy tính lượng tử; vì sao WhatsApp đổi sang
mã hóa chống lượng tử (khoảng 40 giây, dọc 9:16). Viết 30/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Nguồn T: Engineering at Meta 21/12/2026 (WhatsApp bắt đầu bảo vệ hậu lượng tử kiểu lai cho tin nhắn chat riêng trên điện thoại và web;
"store now, decrypt later"; ghi lại rồi thì nâng cấp sau không gỡ được; "someday" máy lượng tử đủ mạnh), NIST 13/08/2024 (mã hóa dựa
trên bài toán máy tính thường không giải nổi; máy lượng tử đủ mạnh có thể phá; chuẩn mới làm khó cả máy lượng tử).
Điều kiện duyệt đề tài (de-tai.md): câu 1 hỏi về tin nhắn mã hóa nói chung; đúng phạm vi (chat riêng, điện thoại và web); câu bất ngờ ở câu 3;
không năm máy lượng tử phá mã; không "hacker", không dọa, không bảo đổi app; một ẩn dụ lá thư khóa kín; không iMessage, Signal;
hình: không logo WhatsApp, Meta, không chép giao diện WhatsApp, màn chat vẽ bằng code bố cục chung, ảnh Commons cho máy lượng tử, không hình hacker.
Không nhân vật (chỉ bàn tay).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='WhatsApp gắn thêm khóa chống máy tính lượng tử cho tin nhắn chat riêng',
     slug='whatsapp-hau-luong-tu',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Engineering at Meta 21/12/2026 "Accelerating Meta\'s Migration to Post-Quantum Cryptography": WhatsApp đã bắt đầu đưa bảo vệ '
                'hậu lượng tử kiểu lai vào mã hóa đầu cuối, trước hết cho tin nhắn chat riêng trên điện thoại và web (đọc 30/12/2026).',
         'sai': 'Nhiều người tưởng tin nhắn đã mã hóa thì an toàn mãi; Meta viết tin mã hóa có thể bị ghi lại hôm nay và giải mã sau '
                '("store now, decrypt later"), ghi rồi thì nâng cấp sau không gỡ được (Meta 21/12/2026; NIST 13/08/2024).',
     },
     hook_q='Tin nhắn đã mã hóa rồi, sao còn phải mã hóa chống máy tính lượng tử?',
     ket='chot',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI hai ngón cái đang gõ tin trên điện thoại trơn, màn hình sáng nền xám nhạt, bong bóng trắng và xám trung tính; '
                 'giây 1,8: màn chat chung vẽ bằng code, ổ khóa vẽ bằng code bật lên trên bong bóng; giây 3,6: ngón cái bấm gửi, bong bóng mới trượt lên; '
                 'chữ to "Đã [[mã hóa]] rồi?" do engine đè từ khung 0 suốt 3 giây đầu.',
     payoff_2s='giây 0-2: chính tin nhắn đang gõ trên điện thoại là thứ câu 1 hỏi, ổ khóa hiện ngay trên bong bóng; câu 3 trả lời: '
               'thư khóa kín vẫn có thể bị chép lại hôm nay, chờ ngày mở được')

TINH = [0.5, 0.5, 1]


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


def anh(k, at, frm, to):
    """Ảnh thật Commons: ảnh tĩnh có zoom/lia (tối đa 1,5 giây)."""
    return dict(img=k, at=at, frm=frm, to=to)


SAY = ('Chào các bạn, <#0.2#> tin nhắn đã mã hóa rồi, sao WhatsApp còn phải chống máy tính lượng tử? '
       'Tin nhắn mã hóa giống lá thư khóa kín. '
       'Meta viết: <#0.2#> thư khóa kín vẫn có thể bị chép hôm nay, cất đi, chờ ngày mở được. '
       'Ổ khóa là bài toán máy tính thường bó tay, <#0.2#> nhưng máy lượng tử đủ mạnh, một ngày nào đó, có thể giải. '
       'Thư đã bị chép thì nâng cấp sau không gỡ lại được, <#0.2#> nên phải đổi khóa ngay. '
       'WhatsApp giữ khóa cũ, gắn thêm khóa chống lượng tử, <#0.2#> trước hết cho chat riêng trên điện thoại và web.')

SHOW = ('Chào các bạn, tin nhắn đã mã hóa rồi, sao WhatsApp còn phải chống máy tính lượng tử? '
        'Tin nhắn mã hóa giống lá thư khóa kín. '
        'Meta viết: thư khóa kín vẫn có thể bị chép hôm nay, cất đi, chờ ngày mở được. '
        'Ổ khóa là bài toán máy tính thường bó tay, nhưng máy lượng tử đủ mạnh, một ngày nào đó, có thể giải. '
        'Thư đã bị chép thì nâng cấp sau không gỡ lại được, nên phải đổi khóa ngay. '
        'WhatsApp giữ khóa cũ, gắn thêm khóa chống lượng tử, trước hết cho chat riêng trên điện thoại và web.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Đã [[mã hóa]] rồi?',
              cuts=[c('a_go', vat=True), c('s_khoa', at='đã mã hóa'), c('a_gui', at='sao WhatsApp'),
                    anh('cm_tulanh', 'máy tính lượng tử', [0.5, 0.45, 1.0], [0.5, 0.5, 1.15])]),
         dict(k='thu', head='Lá thư [[khóa kín]]',
              cuts=[c('b_thu'), c('b_khoa', at='giống lá thư')]),
         dict(k='chep', head='Chép trước, [[mở sau]]',
              cuts=[c('s_tu'), c('c_ke', at='cất đi'), c('c_day', at='chờ ngày')]),
         dict(k='bai_toan', head='Khóa là [[bài toán]]',
              cuts=[c('d_may'), c('d_cham', at='máy tính thường'), anh('cm_ibm', 'lượng tử đủ', [0.5, 0.5, 1.1], [0.5, 0.45, 1.25]),
                    c('d_dem', at='một ngày'), c('v_giai', at='có thể giải')]),
         dict(k='muon', head='Nâng cấp sau: [[muộn]]',
              cuts=[c('c_bui'), c('v_muon0', at='nâng cấp sau'), c('v_muon1', at='nên phải')]),
         dict(k='them', head='Thêm [[ổ khóa]]',
              cuts=[c('b_them'), c('b_kep', at='gắn thêm'), c('a_rieng', at='trước hết'), c('a_web', at='điện thoại và web')]),
     ])

outro('Nên nhớ: <#0.2#> đổi khóa hôm nay để thư hôm nay không bị mở mai sau. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Nên nhớ: đổi khóa hôm nay để thư hôm nay không bị mở mai sau. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('v_chot0'), c('v_chot1', at='để thư')]),
             dict(k='chao', cuts=[dict(clip='b_chao')])])

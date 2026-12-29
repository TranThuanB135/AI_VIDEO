# -*- coding: utf-8 -*-
"""Video ngắn giải thích: pin silicon-carbon là gì, khác pin thường ở đâu (khoảng 48 giây, dọc 9:16). Viết 29/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Nguồn T: bài tổng quan Nano-Micro Letters 2024 (4.200 và 372 mAh mỗi gam trên lý thuyết, đổi thể tích khoảng 400%), trang pin của Honor
(thay than chì bằng silicon ở cực âm, phồng tới 300%, pin thế hệ ba trên Magic V3 tới 10% silicon, dung lượng lớn mà không dày thêm).
Điều kiện duyệt đề tài (de-tai.md): "vẫn là lithium-ion" dẫn bài khoa học; 10% là lời Honor về pin Magic V3; số trên lý thuyết cho silicon nguyên chất;
phồng 300 đến 400%; câu 6 nói chủ thể silicon (không nói pin silicon-carbon mau chai); không hứa mAh cao là dùng lâu hơn; một ẩn dụ bọt biển; không ghép tên Honor lên máy AI; pin, máy trơn không nhãn.
Không nhân vật (chỉ bàn tay).
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Pin silicon-carbon vẫn là pin lithium-ion, chỉ trộn thêm silicon vào cực âm',
     slug='pin-silicon-carbon',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Znews 22/12/2026 "Có nên trả thêm tiền cho điện thoại pin Silicon Carbon": pin silicon-carbon dung lượng lớn đang có trên nhiều máy Trung Quốc (đọc 29/12/2026).',
         'sai': 'Nhiều người tưởng silicon-carbon là loại pin mới hẳn, tự thân trâu hơn ở cùng số mAh; thật ra vẫn là pin lithium-ion, chỉ đổi một phần than chì ở cực âm (Nano-Micro Letters 2024, trang pin Honor).',
     },
     hook_q='Pin silicon-carbon trên điện thoại mới khác pin thường ở chỗ nào?',
     ket='chot',
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: clip AI bàn tay xoay một điện thoại trơn rất mỏng cho thấy cạnh bên, màn hình đang sáng; giây 1,5: tay cắm dây sạc, màn hình hiện biểu tượng pin lớn; '
                 'giây 3,6: cận biểu tượng pin đầy; chữ to "Pin [[silicon-carbon?]]" do engine đè từ khung 0 suốt 3 giây đầu.',
     payoff_2s='giây 0-2: chính chiếc điện thoại mỏng và cục pin là thứ câu 1 hỏi; câu 2 và 3 trả lời ngay: khác ở cực âm, vẫn là pin lithium-ion')

TINH = [0.5, 0.5, 1]


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


SAY = ('Chào các bạn, <#0.2#> pin silicon-carbon trên điện thoại mới khác pin thường ở chỗ nào? '
       'Khác ở cực âm, nơi xưa nay làm bằng than chì. '
       'Pin này vẫn là pin lithium-ion, <#0.2#> chỉ thay một phần than chì bằng silicon. '
       'Trên lý thuyết, mỗi gam silicon nguyên chất giữ được bốn nghìn hai trăm mAh, gấp hơn mười lần than chì. '
       'Nhưng silicon như miếng bọt biển: <#0.2#> giữ càng nhiều điện càng phồng, thể tích tăng khoảng ba trăm đến bốn trăm phần trăm khi nạp. '
       'Silicon phồng co mãi thì nhanh mất dung lượng, nên hãng chỉ trộn ít: <#0.2#> Honor ghi pin thế hệ ba trên máy gập Magic V ba có tới mười phần trăm silicon.')

SHOW = ('Chào các bạn, pin silicon-carbon trên điện thoại mới khác pin thường ở chỗ nào? '
        'Khác ở cực âm, nơi xưa nay làm bằng than chì. '
        'Pin này vẫn là pin lithium-ion, chỉ thay một phần than chì bằng silicon. '
        'Trên lý thuyết, mỗi gam silicon nguyên chất giữ được 4.200 mAh, gấp hơn mười lần than chì. '
        'Nhưng silicon như miếng bọt biển: giữ càng nhiều điện càng phồng, thể tích tăng khoảng 300 đến 400% khi nạp. '
        'Silicon phồng co mãi thì nhanh mất dung lượng, nên hãng chỉ trộn ít: Honor ghi pin thế hệ ba trên máy gập Magic V3 có tới 10% silicon.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Pin [[silicon-carbon?]]',
              cuts=[c('a_xoay', vat=True), c('a_sac', at='silicon-carbon'), c('a_pin', at='khác pin')]),
         dict(k='cuc_am', head='Cực âm [[than chì]]',
              cuts=[c('a_cell'), c('a_la', at='cực âm')]),
         dict(k='van_li', head='Vẫn là [[lithium-ion]]',
              cuts=[c('a_la2'), c('s_cucam', at='thay một phần')]),
         dict(k='so', head='Hơn [[10 lần]]',
              cuts=[c('a_xuc'), c('v_so0', at='giữ được'), c('v_so1', at='gấp hơn'), c('a_den', at='than chì')]),
         dict(k='phong', head='Phồng như [[bọt biển]]',
              cuts=[c('a_bb0'), c('a_bb1', at='giữ càng'), c('s_phong', at='thể tích')]),
         dict(k='it', head='Chỉ trộn [[ít]]',
              cuts=[c('a_bb2'), c('a_tron', at='nên hãng'), c('v_honor0', at='Honor'), c('v_honor1', at='có tới')]),
     ])

outro('Khi xem máy, <#0.2#> số mAh mới là lượng điện, còn silicon-carbon chỉ giải thích vì sao số đó lớn mà máy vẫn mỏng. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Khi xem máy, số mAh mới là lượng điện, còn silicon-carbon chỉ giải thích vì sao số đó lớn mà máy vẫn mỏng. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('v_mah0'), c('v_mah1', at='còn silicon'), c('a_dat', at='vì sao')]),
             dict(k='chao', cuts=[dict(clip='a_mong')])])

# -*- coding: utf-8 -*-
"""Video ngắn: Apple lắp ráp Mac mini ở Houston, linh kiện lấy từ khắp thế giới (khoảng 40 giây, dọc 9:16). Viết 28/12/2026.
Nguồn T: ba thông cáo Apple Newsroom (24/2, 25/8, 15/12/2026), tự tải và đọc 28/12/2026. Tiêu đề: chủ chọn phương án A ngày 28/12/2026.
Hình: ảnh báo chí chính thức của Apple (giữ nguyên, không cắt), thẻ chữ vẽ bằng code, clip AI dùng lại cho cảnh chung, một clip kho.
Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Apple lần đầu giao máy Mac mini từ cơ sở lắp ráp ở Houston, Mỹ',
     slug='mac-mini-houston',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={'tin': 'Apple Newsroom 15/12/2026: lần đầu giao Mac mini lắp ráp tại Houston (tự tải và đọc 28/12/2026, mức T).'},
     hook_q='Máy tính Mac mini của Apple lắp ở Mỹ có phải toàn linh kiện Mỹ không?',
     ket='chot',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: ảnh Mac mini chính thức của Apple (bàn tay cầm máy), phóng dần; chữ to "Linh kiện [[Mỹ]]?"; giây 1,2: Mac mini trên bàn làm việc; giây 3: cờ Mỹ trong khu nhà máy ở Houston; giây 4,5: hình chip chính thức',
     payoff_2s='giây 0-2: thấy đúng chiếc Mac mini và nơi lắp ở Houston; câu 2 trả lời ngay: linh kiện lấy từ khắp thế giới')

TINH = [0.5, 0.5, 1]


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if k == 'k_cang1':
        d['cx'] = 0.56   # lệch khung để không lộ tên hãng tàu trên thùng hàng
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


SAY = ('Chào các bạn, <#0.2#> máy tính Mac mini của Apple lắp ở Mỹ có phải toàn linh kiện Mỹ không? '
       'Không hẳn: <#0.3#> Apple ghi rõ máy lắp ráp ở Houston, còn linh kiện lấy từ khắp thế giới. '
       'Đây là lần đầu Mac mini xuất xưởng từ nhà máy ở Houston, <#0.2#> để giao cho khách ở Mỹ. '
       'Nhà máy này được công bố hồi tháng hai, <#0.2#> nay đã hoạt động, và làm khu sản xuất của Apple ở Houston rộng gấp đôi. '
       'Cũng ở Houston, <#0.2#> Apple còn lắp máy chủ AI, làm luôn bo mạch tại chỗ, cho trung tâm dữ liệu của chính Apple. '
       'Apple cho biết việc lắp Mac mini ở Houston nằm trong cam kết đầu tư sáu trăm tỷ đô la tại Mỹ.')

SHOW = ('Chào các bạn, máy tính Mac mini của Apple lắp ở Mỹ có phải toàn linh kiện Mỹ không? '
        'Không hẳn: Apple ghi rõ máy lắp ráp ở Houston, còn linh kiện lấy từ khắp thế giới. '
        'Đây là lần đầu Mac mini xuất xưởng từ nhà máy ở Houston, để giao cho khách ở Mỹ. '
        'Nhà máy này được công bố hồi tháng hai, nay đã hoạt động, và làm khu sản xuất của Apple ở Houston rộng gấp đôi. '
        'Cũng ở Houston, Apple còn lắp máy chủ AI, làm luôn bo mạch tại chỗ, cho trung tâm dữ liệu của chính Apple. '
        'Apple cho biết việc lắp Mac mini ở Houston nằm trong cam kết đầu tư 600 tỷ đô la tại Mỹ.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Linh kiện [[Mỹ]]?',
              cuts=[c('a_hand', vat=True), c('a_desk', at='máy'), c('a_flag', at='lắp'), c('a_m6', at='linh')]),
         dict(k='khong', head='[[Khắp thế giới]]',
              cuts=[c('a_front'), c('a_line4', at='lắp'), c('g_lab0', at='linh'), c('k_cang0', at='khắp')]),
         dict(k='dau', head='Lần [[đầu tiên]]',
              cuts=[c('a_aerial2'), c('k_xe', at='giao')]),
         dict(k='to', head='',
              cuts=[c('v_moc0'), c('v_moc1', at='nay'), c('v_moc2', at='gấp')]),
         dict(k='server', head='Máy chủ [[AI]]',
              cuts=[c('a_line1'), c('a_line5', at='máy'), c('a_line2', at='bo'), c('a_line3', at='trung')]),
         dict(k='tien', head='',
              cuts=[c('a_floor1'), c('v_tien0', at='nằm'), c('v_tien1', at='600')]),
     ])

outro('Tóm lại: <#0.3#> Mac mini lắp ở Houston vẫn dùng linh kiện lấy từ khắp thế giới. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại: Mac mini lắp ở Houston vẫn dùng linh kiện lấy từ khắp thế giới. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('a_rear'), c('a_m5', at='linh'), c('k_cang1', at='khắp')]),
             dict(k='chao', cuts=[c('a_floor2')])])

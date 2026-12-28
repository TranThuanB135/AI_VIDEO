# -*- coding: utf-8 -*-
"""Video ngắn: Qualcomm làm chip phụ chạy AI cho điện thoại (khoảng 45 đến 50 giây, dọc 9:16). Viết 28/12/2026.
Nguồn T: bản ghi chữ hội nghị UBS 1/12/2026 (stockanalysis.com), lời CEO Qualcomm Cristiano Amon; tự tải và đọc 28/12/2026.
Tiêu đề: chủ chọn phương án A ngày 28/12/2026. Hình: cảnh người dùng điện thoại (clip AI dùng lại và clip kho), sơ đồ và thẻ chữ vẽ bằng code.
Không logo, không dùng hình chip máy tính làm chip điện thoại. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Qualcomm làm chip phụ chạy AI cho điện thoại, CEO nói sẽ công bố tại MWC',
     slug='qualcomm-chip-ai-phu',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={'tin': 'Hội nghị UBS 1/12/2026: CEO Qualcomm nói sẽ công bố chip phụ cho điện thoại tại MWC (bản ghi chữ, tự tải và đọc 28/12/2026).'},
     hook_q='Sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại?',
     ket='chot',
     mo_dau='doan',
     mo_dau_canh='giây 0: người nói vào điện thoại, chữ to "Thêm [[chip riêng]]?"; giây 1,4: cận tay cầm điện thoại; giây 2,8: người cầm điện thoại đi trên phố',
     payoff_2s='giây 0-2: người đang dùng điện thoại; câu 2 trả lời ngay: có hãng AI muốn điện thoại chạy được mô hình rất lớn')

TINH = [0.5, 0.5, 1]


LECH = {'k_t0': 0.76, 'k_t2': 0.85, 'k_tab0': 0.22, 'k_pin0': 0.77, 'k_vi0': 0.65, 'k_dt0': 0.42, 'k_t3': 0.88}   # clip kho quay ngang: vị trí khung cắt 9:16
TU = {'k_tab0': 3.0, 'k_pin0': 1.8, 'k_t3': 2.0}   # giây bắt đầu trong clip kho (đoạn đầu mất nét)


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if k in LECH:
        d['cx'] = LECH[k]
    if k in TU:
        d['ss'] = TU[k]
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


SAY = ('Chào các bạn, <#0.2#> sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại? '
       'CEO Qualcomm, ông Amon, kể lý do: <#0.2#> có hãng AI muốn đến năm hai nghìn không trăm hai mươi tám, điện thoại chạy được mô hình AI rất lớn, cỡ một trăm tỷ tham số, mà pin vẫn dùng cả ngày. '
       'Muốn vậy, <#0.2#> điện thoại vừa phải tính rất nhiều, vừa phải đưa dữ liệu giữa bộ nhớ và chip thật nhanh, lại còn phải tiết kiệm điện. '
       'Cách của Qualcomm: <#0.3#> làm một con chip riêng, chồng bộ nhớ tiết kiệm điện ngay lên trên, để dữ liệu đỡ phải đi xa. '
       'Theo ông Amon, con chip đó rất nhỏ, <#0.2#> sẽ làm bộ xử lý phụ cho điện thoại hoặc máy tính bảng.')

SHOW = ('Chào các bạn, sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại? '
        'CEO Qualcomm, ông Amon, kể lý do: có hãng AI muốn đến năm 2028, điện thoại chạy được mô hình AI rất lớn, cỡ 100 tỷ tham số, mà pin vẫn dùng cả ngày. '
        'Muốn vậy, điện thoại vừa phải tính rất nhiều, vừa phải đưa dữ liệu giữa bộ nhớ và chip thật nhanh, lại còn phải tiết kiệm điện. '
        'Cách của Qualcomm: làm một con chip riêng, chồng bộ nhớ tiết kiệm điện ngay lên trên, để dữ liệu đỡ phải đi xa. '
        'Theo ông Amon, con chip đó rất nhỏ, sẽ làm bộ xử lý phụ cho điện thoại hoặc máy tính bảng.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Thêm [[chip riêng]]?',
              cuts=[c('g_mic0', vat=True), c('u_chip0', at='sao'), c('g_pho0', at='cho')]),
         dict(k='so', head='',
              cuts=[c('k_t1'), c('k_t2', at='có'), c('v_100a', at='đến'), c('v_100b', at='mô'), c('v_100c', at='pin')]),
         dict(k='can', head='',
              cuts=[c('k_t3'), c('v_can0', at='vừa'), c('q_xa', at='đưa'), c('k_pin0', at='lại')]),
         dict(k='chong', head='Chồng [[bộ nhớ]]',
              cuts=[c('r_wafer0'), c('k_vi0', at='làm'), c('q_chong', at='chồng')]),
         dict(k='chip', head='',
              cuts=[c('v_phu0'), c('v_phu1', at='sẽ'), c('k_dt0', at='cho'), c('k_tab0', at='máy')]),
     ])

outro('Tóm lại: <#0.3#> Qualcomm muốn thêm chip phụ để điện thoại tự chạy được mô hình AI lớn hơn mà vẫn tiết kiệm điện, <#0.2#> và sẽ công bố chip tại triển lãm di động MWC. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại: Qualcomm muốn thêm chip phụ để điện thoại tự chạy được mô hình AI lớn hơn mà vẫn tiết kiệm điện, và sẽ công bố chip tại triển lãm di động MWC. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('k_t0'), c('s_cs0', at='điện'), c('u_ban0', at='mô'), c('t_dem0', at='mà'), c('v_mwc0', at='công')]),
             dict(k='chao', cuts=[c('s_bc0')])])

# -*- coding: utf-8 -*-
"""Video ngắn: ảnh trong máy bạn đang được giữ bằng cái gì (khoảng 45 giây, dọc 9:16).

Một ý duy nhất: ảnh được giữ rất mong manh -> hãy có bản thứ hai.
Hình: ảnh thật + hoạt hình gắn lên ảnh + chữ HTML (doc/reel.js), mỗi câu một beat.
Nguồn của từng câu: research.md.
"""
from docfilm import conf, media, shot, outro

conf(kind='short',
     title='Ảnh của bạn đang bị nhốt',
     slug='anh-cua-ban',
     era=(2025, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='')

media({
    'r_sunset': ['File:Ha Long Bay Sunset, Vietnam.jpg'],
    # các ảnh c4_*, c5_* chép từ ../storage/assets (kèm dòng tương ứng trong credits.json)
    'c4_flash': ['flash memory die'],
    'r_broken': ['File:Samsung Galaxy S2 shattered screen.jpg'],
    'c4_die': ['M.2 SSD microSD card'],
    'c5_dc': ['data center server room'],
})

shot('Tấm ảnh quý nhất của bạn đang bị nhốt trong những cái chuồng không kín hẳn. '
     'Chuồng là những cái bẫy tí hon trong con chip, còn thứ bị nhốt là electron. '
     'Có loại chip bắt mỗi bẫy giữ đúng một trong mười sáu mức điện. '
     'Lệch một nấc là đọc nhầm, nên máy phải âm thầm sửa lỗi. '
     'Electron cũng rò dần ra ngoài, càng nóng thì rò càng nhanh. '
     'Nhưng đáng lo hơn là chuyện khác: dữ liệu thường giữ được hơn mười năm, '
     'còn rơi vỡ hay mất máy chỉ cần một giây. '
     'Nên hãy nhớ ba, hai, một: ba bản, hai loại thiết bị, một bản để nơi khác.',
     show='Tấm ảnh quý nhất của bạn đang bị nhốt trong những cái chuồng không kín hẳn. '
          'Chuồng là những cái bẫy tí hon trong con chip, còn thứ bị nhốt là electron. '
          'Có loại chip bắt mỗi bẫy giữ đúng 1 trong 16 mức điện. '
          'Lệch một nấc là đọc nhầm, nên máy phải âm thầm sửa lỗi. '
          'Electron cũng rò dần ra ngoài, càng nóng thì rò càng nhanh. '
          'Nhưng đáng lo hơn là chuyện khác: dữ liệu thường giữ được hơn 10 năm, '
          'còn rơi vỡ hay mất máy chỉ cần 1 giây. '
          'Nên hãy nhớ 3, 2, 1: 3 bản, 2 loại thiết bị, 1 bản để nơi khác.',
     year_pos=2026,
     beats=[
         # 1. móc: ảnh đẹp "của bạn" vỡ thành hạt đúng lúc nghe chữ "nhốt"
         dict(k='photo', img='r_sunset', shatter='nhốt',
              to=(0.5, 0.5, 1.14), head='Ảnh quý nhất\ncủa bạn đang\nbị [[nhốt]]'),
         # 2. soi vào chip thật, vòng ngắm nở thành kính phóng to
         dict(k='lens', img='c4_flash', to=(0.5, 0.45, 1.16), point=(0.40, 0.56), lens='cage',
              kick='BÊN TRONG CON CHIP', head='Chuồng là\n[[bẫy tí hon]]',
              label='Thứ bị nhốt: electron', dim=0.18),
         dict(k='lens', img='c4_flash', frm=(0.5, 0.45, 1.16), to=(0.5, 0.45, 1.26), point=(0.40, 0.56),
              lens='levels', kick='CÓ LOẠI CHIP', head='Mỗi bẫy\n[[16 mức]] điện',
              label='Phải giữ đúng mức', dim=0.34),
         dict(k='lens', img='c4_flash', frm=(0.5, 0.45, 1.26), to=(0.5, 0.45, 1.36), point=(0.40, 0.56),
              lens='error', head='Lệch một nấc\nlà [[đọc nhầm]]',
              label='Máy âm thầm sửa lỗi', dim=0.40),
         dict(k='lens', img='c4_flash', frm=(0.5, 0.45, 1.36), to=(0.5, 0.45, 1.48), point=(0.40, 0.56),
              lens='leak', head='Electron\n[[rò dần]] ra',
              label='Càng nóng, rò càng nhanh', dim=0.34),
         # 6. lật ý: mối nguy thật là chuyện khác
         dict(k='versus', img='r_broken', frm=(0.5, 0.5, 1.0), to=(0.5, 0.5, 1.14),
              head='Đáng lo hơn\nlà [[chuyện khác]]', dim=0.30,
              cards=[dict(big='Hơn 10 năm', small='dữ liệu thường giữ được', cue='10 năm'),
                     dict(big='1 giây', small='rơi vỡ hoặc mất máy', cue='rơi vỡ', shake=True)]),
         # 7. việc làm được ngay
         dict(k='rows', img='c5_dc', to=(0.5, 0.5, 1.14), head='Nhớ [[3 - 2 - 1]]', dim=0.52,
              rows=[dict(n='3', text='bản của ảnh', img='r_sunset', copies=3, cue='3 bản'),
                    dict(n='2', text='loại thiết bị', img='c4_die', cue='2 loại'),
                    dict(n='1', text='bản để nơi khác', img='c5_dc', cue='1 bản')]),
     ])

outro('Nếu máy mất ngay tối nay, tấm ảnh nào bạn tiếc nhất?',
      title='', kicker='', sub='',
      beats=[dict(k='ask', img='r_sunset', gather=True, frm=(0.5, 0.5, 1.14), to=(0.5, 0.5, 1.0),
                  head='Mất máy tối nay,\nbạn tiếc nhất\n[[tấm nào?]]')])

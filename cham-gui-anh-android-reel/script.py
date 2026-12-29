# -*- coding: utf-8 -*-
"""Video ngắn giải thích: chạm hai điện thoại Android để gửi ảnh, tấm ảnh đi bằng đường nào (khoảng 48 giây, dọc 9:16). Viết 29/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Nguồn T: trang hỗ trợ Google "Tap to share" (cách chạm, máy hỗ trợ), android.com/updates (bật Bluetooth, Wi-Fi, NFC; khỏi tìm, ghép đôi; Android 17),
trang tiếng Việt Google "Chia sẻ nhanh" (Bluetooth tìm máy, Wi-Fi cục bộ chuyển tệp, không cần dữ liệu di động), NFC Forum 02/02/2026 (106 kbps cho NFC-A/B).
Điều kiện duyệt đề tài (de-tai.md): bỏ ý tốn dữ liệu; 106 kbps đúng chủ thể; "năm phút" là tính nhẩm; vai trò NFC nói là nối ý; không nói "mới ra";
không logo Bluetooth, NFC, Quick Share, Google; cài đặt vẽ bằng code chữ thường; thẻ trơn không logo.
Nhân vật: Nhi và Khoa chỉ ở cảnh hai người gửi ảnh cho nhau ở quán (c_quan); bộ đồ riêng ghi ở tai-nguyen.json.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Chạm hai điện thoại Android để gửi ảnh, tấm ảnh không đi qua cú chạm',
     slug='cham-gui-anh-android',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Google mở rộng "chạm để chia sẻ" (Tap to share) của Quick Share sang máy chạy Android 17 trong bản cập nhật tháng 12/2026 (android.com/updates; '
                'trang hỗ trợ Google liệt kê Pixel 6 trở lên, Xiaomi 17, 18 Pro, OPPO Find X10; đọc 29/12/2026).',
     },
     hook_q='Chạm hai máy Android vào nhau là ảnh bay sang, vậy tấm ảnh đi đường nào?',
     ket='chot',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI hai bàn tay đưa hai điện thoại trơn lại gần, màn hình ngửa; giây 1,2: mép trên hai máy chồng lên nhau, viền hai màn hình sáng lên; '
                 'giây 3,4: một tấm ảnh trượt sang và hiện trên máy nhận; chữ to "Ảnh đi [[đường nào?]]" do engine đè từ khung 0 suốt 3 giây đầu.',
     payoff_2s='giây 0-2: hai máy đang chạm nhau, đúng việc câu 1 hỏi; câu 2 và 3 trả lời ngay: cú chạm dùng NFC, mà NFC quá chậm để chở tấm ảnh')

TINH = [0.5, 0.5, 1]


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


SAY = ('Chào các bạn, <#0.2#> chạm hai máy Android vào nhau là ảnh bay sang, vậy tấm ảnh đi đường nào? '
       'Cú chạm dùng NFC, mà theo NFC Forum, chuẩn NFC loại A và B chỉ chạy một trăm linh sáu kilobit mỗi giây. '
       'Tính nhẩm, <#0.2#> một tấm ảnh bốn MB đi qua NFC mất khoảng năm phút. '
       'Vì vậy Google đòi bật cả Bluetooth, Wi-Fi và NFC. '
       'Theo Google, Bluetooth chỉ để tìm máy ở gần, <#0.2#> còn ảnh đi thẳng qua Wi-Fi cục bộ. '
       'Hai máy không cần chung mạng Wi-Fi, cũng không cần dữ liệu di động. '
       'Muốn thử, hai máy cần Android mười bảy trở lên: <#0.2#> mở khóa, ngửa màn hình, chạm mép trên, giữ tới khi máy sáng.')

SHOW = ('Chào các bạn, chạm hai máy Android vào nhau là ảnh bay sang, vậy tấm ảnh đi đường nào? '
        'Cú chạm dùng NFC, mà theo NFC Forum, chuẩn NFC loại A và B chỉ chạy 106 kilobit mỗi giây. '
        'Tính nhẩm, một tấm ảnh 4 MB đi qua NFC mất khoảng năm phút. '
        'Vì vậy Google đòi bật cả Bluetooth, Wi-Fi và NFC. '
        'Theo Google, Bluetooth chỉ để tìm máy ở gần, còn ảnh đi thẳng qua Wi-Fi cục bộ. '
        'Hai máy không cần chung mạng Wi-Fi, cũng không cần dữ liệu di động. '
        'Muốn thử, hai máy cần Android 17 trở lên: mở khóa, ngửa màn hình, chạm mép trên, giữ tới khi máy sáng.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Ảnh đi [[đường nào?]]',
              cuts=[c('b_dua', vat=True), c('b_sang', at='chạm hai'), c('b_anh', at='ảnh bay'), c('b_quay', at='đường nào')]),
         dict(k='nfc', head='NFC [[106 kbps]]',
              cuts=[c('t_the'), c('t_mep', at='theo NFC'), c('v_nfc0', at='chuẩn'), c('v_nfc1', at='chỉ chạy')]),
         dict(k='nham', head='Khoảng [[5 phút]]',
              cuts=[c('v_5phut0'), c('v_5phut1', at='mất khoảng')]),
         dict(k='ba_song', head='Bật [[cả ba]]',
              cuts=[c('s_caidat')]),
         dict(k='duong', head='Wi-Fi [[cục bộ]]',
              cuts=[c('s_noi')]),
         dict(k='khong_4g', head='Không cần [[4G]]',
              cuts=[c('q_cham'), c('q_anh', at='cũng không')]),
         dict(k='thu', head='Cách [[chạm]]',
              cuts=[c('v_and'), c('b_mokhoa', at='mở khóa'), c('b_mep', at='ngửa màn hình'), c('b_giu', at='giữ tới')]),
     ])

outro('Cú chạm thay cho bước tìm và ghép đôi máy, <#0.2#> còn tấm ảnh đi qua Wi-Fi nối thẳng hai máy. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Cú chạm thay cho bước tìm và ghép đôi máy, còn tấm ảnh đi qua Wi-Fi nối thẳng hai máy. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[c('b_ban'), c('v_chot0', at='còn tấm ảnh'), c('v_chot1', at='nối thẳng')]),
             dict(k='chao', cuts=[dict(clip='q_chao')])])

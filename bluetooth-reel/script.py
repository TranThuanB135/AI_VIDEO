# -*- coding: utf-8 -*-
"""Video ngắn: "Logo Bluetooth ghép từ hai chữ rune cổ, chính là chữ cái đầu tên vua Harald Bluetooth" (khoảng 45 giây, dọc 9:16).

Viết 16/12/2026. HÌNH PHA (chủ chọn): KHÔNG có logo Bluetooth (không có bản dùng được giấy phép), không có video thật.
  - ảnh chung Commons CC0/phạm vi công cộng: vua Harald (Roskilde, hình khắc HaraldusBlaatand), đá rune (Egå, Medeltidsmuseet),
    Jelling (đá, nhà thờ, bản vẽ 1591). Không ảnh nào là ảnh của chính logo hay của cuộc họp 1996;
  - còn lại là clip kho Pixabay (st_*), chỉ PHỤ;
  - không ghi nguồn trên video và trong title.txt; hồ sơ nguồn ở assets/credits.json và research.md;
  - không hỏi người xem, kết bằng câu chốt.
Đáp án (hai chữ rune là chữ cái đầu tên vua) ở câu 9. 0 con số + 1 mốc năm (958).
Nguồn từng câu và mức T/K: research.md.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Logo Bluetooth ghép từ hai chữ rune cổ, chính là chữ cái đầu tên vua Harald Bluetooth',
     slug='bluetooth-logo',
     era=(958, 2026),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'vn': 'Hầu như điện thoại, tai nghe, loa người xem dùng ở Việt Nam đều có biểu tượng Bluetooth hằng ngày. '
               'Đây là lý do yếu (không có tin tuần này, không có số liệu Việt Nam), chủ đã chọn làm.',
     },
     hook_kind='ban',
     hook_q='Biểu tượng đó đọc ra thành chữ gì, và của ai?',
     answer_at=9,
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: bàn tay người thật đang bấm bật Bluetooth trên điện thoại; '
                 'giây ~1,5: một người khác cầm điện thoại bấm trên màn hình; '
                 'giây ~3: đá cổ có chữ khắc.')

SAY = ('Bạn nhìn biểu tượng Bluetooth mỗi ngày mà chưa đọc nó. '
       'Nó là hai chữ rune cổ, ghép chồng lên nhau. '
       'Một chữ tên là Hagall, chữ kia tên là Bjarkan. '
       'Intel, Ericsson và Nokia họp để chuẩn hóa công nghệ vô tuyến tầm ngắn này. '
       'Jim Kardach của Intel đề nghị gọi tạm nó là Bluetooth. '
       'Ông nhắc tới vua Harald Gormsson, người đã thống nhất Đan Mạch và Na Uy năm chín trăm năm mươi tám. '
       'Họ cũng muốn thống nhất ngành máy tính và ngành điện thoại. '
       'Biệt danh Bluetooth đến từ chiếc răng chết màu xanh xám đậm của ông. '
       'Hai chữ rune kia chính là chữ cái đầu tên ông. '
       'Tên chính thức dự kiến là PAN hoặc RadioWire, nhưng PAN đã có quá nhiều kết quả trên mạng, còn RadioWire chưa kiểm tra xong nhãn hiệu. '
       'Cuối cùng Bluetooth là lựa chọn duy nhất còn lại. '
       'Nên tên tạm ở lại, và logo vẫn mang chữ cái đầu của vị vua ấy.')

SHOW = ('Bạn nhìn biểu tượng Bluetooth mỗi ngày mà chưa đọc nó. '
        'Nó là hai chữ rune cổ, ghép chồng lên nhau. '
        'Một chữ tên là Hagall, chữ kia tên là Bjarkan. '
        'Intel, Ericsson và Nokia họp để chuẩn hóa công nghệ vô tuyến tầm ngắn này. '
        'Jim Kardach của Intel đề nghị gọi tạm nó là Bluetooth. '
        'Ông nhắc tới vua Harald Gormsson, người đã thống nhất Đan Mạch và Na Uy năm 958. '
        'Họ cũng muốn thống nhất ngành máy tính và ngành điện thoại. '
        'Biệt danh Bluetooth đến từ chiếc răng chết màu xanh xám đậm của ông. '
        'Hai chữ rune kia chính là chữ cái đầu tên ông. '
        'Tên chính thức dự kiến là PAN hoặc RadioWire, nhưng PAN đã có quá nhiều kết quả trên mạng, còn RadioWire chưa kiểm tra xong nhãn hiệu. '
        'Cuối cùng Bluetooth là lựa chọn duy nhất còn lại. '
        'Nên tên tạm ở lại, và logo vẫn mang chữ cái đầu của vị vua ấy.')

# nguoi=True: cut mở đầu có tay người thật. anh_* = ảnh Commons chung (không phải logo, không phải cuộc họp);
# st_* = clip kho Pixabay (chỉ phụ).
shot(SAY, show=SHOW,
     year_pos=958,
     beats=[
         dict(k='mo', cuts=[dict(clip='st_tay_bt', nguoi=True),
                            dict(clip='st_tay_bt2', at='mỗi ngày')]),
         dict(k='rune', cuts=[dict(clip='st_da_co'),
                              dict(img='anh_ega', at='ghép chồng')]),
         dict(k='ten', cuts=[dict(clip='st_chu_co'),
                             dict(img='anh_med', at='tên là Bjarkan')]),
         dict(k='hop', cuts=[dict(clip='st_hop'),
                             dict(clip='st_ky_su', at='chuẩn hóa'),
                             dict(clip='st_song', at='vô tuyến')]),
         dict(k='kardach', cuts=[dict(clip='st_thuyet_trinh'),
                                 dict(clip='st_ghi_ten', at='gọi tạm')]),
         dict(k='harald', cuts=[dict(img='anh_harald'),
                                dict(img='anh_da_rune', at='Harald Gormsson'),
                                dict(clip='st_dan_mach', at='đã thống nhất'),
                                dict(clip='st_na_uy', at='Na Uy'),
                                dict(img='anh_jelling_1591', at='năm 958', archive=True)]),
         dict(k='thongnhat', cuts=[dict(clip='st_may_dt'),
                                   dict(clip='st_ket_noi', at='ngành điện thoại')]),
         dict(k='rang', cuts=[dict(clip='st_rang'),
                              dict(img='anh_jelling_kirke', at='của ông')]),
         dict(k='chucai', cuts=[dict(clip='st_chu_cai'),
                                dict(img='anh_harald2', at='chữ cái đầu')]),
         dict(k='tenchinh', cuts=[dict(clip='st_tim_kiem'),
                                  dict(clip='st_giay_to', at='RadioWire chưa')]),
         dict(k='duynhat', clip='st_tai_nghe'),
         dict(k='onlai', cuts=[dict(clip='st_loa'),
                               dict(clip='st_xoa', at='logo vẫn mang')]),
     ])

outro('Mỗi lần bật Bluetooth, bạn bật cả chữ cái đầu tên một vị vua.',
      title='', kicker='', sub='',
      beats=[dict(k='ask', clip='st_xe_bt')])

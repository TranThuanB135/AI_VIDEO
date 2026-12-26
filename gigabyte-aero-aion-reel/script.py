# -*- coding: utf-8 -*-
"""Video ngắn giải thích: laptop Gigabyte (Aero Aion) lộ ảnh trước CES, có vẻ dùng chip NVIDIA RTX Spark: chơi game có ngang RTX 5070 laptop không
(máy ước khoảng 47 giây, dọc 9:16). Viết 25/12/2026, SỬA 25/12/2026 theo duyệt đề tài (de-tai.md điều kiện 11 đến 21) và SỬA vòng 2 theo duyệt kịch bản vòng 1 (duyet.md: SỬA, mã 3863669918).
Nguồn T: Notebookcheck 23/12/2026 (N1), trang thông số RTX Spark của NVIDIA (N2), bài đánh giá RTX Spark của Notebookcheck 15/10/2026 (N6), tự tải và đọc 25/12/2026.
Tiêu đề: "Laptop Gigabyte lộ ảnh, có vẻ dùng chip NVIDIA: gần RTX 5070 khi đo, chơi game thật kém hơn" (chủ chọn 25/12/2026 phương án A của tieu-de-de-xuat.md, thay tiêu đề chốt ban đầu "Laptop Gigabyte dùng chip Nvidia lộ ảnh trước CES, RAM tới 128 GB và card ngang RTX 5070").
Người duyệt đề tài khuyên đổi (video nói 128 GB chỉ là mức tối đa của chip, và RTX 5070 chỉ đúng khi đo điểm): xem tieu-de-de-xuat.md; chủ quyết cuối.
CHƯA thu giọng, CHƯA tạo clip, 0 credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Điều kiện: theo Notebookcheck, "có vẻ", "lộ ảnh", "chưa ra mắt", "nhiều khả năng", "theo người đăng ảnh"; 128 gigabyte là mức của bản chip mạnh nhất, không phải cấu hình đã biết của máy;
"gần RTX 5070 laptop" chỉ kèm "chạy phần mềm đo điểm", chơi game thật kém hơn, mức chênh tùy game (lớp giả lập vì game viết cho chip Intel, AMD); không nói máy có hay không có card rời;
không số nhân CUDA, số nhân CPU, giá, ngày bán, sạc; không "Gigabyte xác nhận". Chữ "ảnh lộ" và tên "Aero Aion" không đặt trên hay cạnh clip AI laptop (nền thẻ tên máy là cảnh chip).
Hình: chỉ cảnh chung (laptop gaming đen không logo, người chơi nhìn từ phía sau, cận bộ vi xử lý trơn, laptop đóng nắp) + thẻ chữ vẽ bằng code (phu_hinh.py); không ảnh rò rỉ thật; không nhân vật cố định.
Chỉ đăng trước họp báo 4-5/1/2027 và CES 6-9/1/2027; từ 1/1/2027 đổi "CES đầu năm sau" thành "CES tháng này"; Gigabyte công bố máy trước đó thì bỏ đề tài.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='Laptop Gigabyte lộ ảnh, có vẻ dùng chip NVIDIA: gần RTX 5070 khi đo, chơi game thật kém hơn',
     slug='gigabyte-aero-aion',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'Notebookcheck 23/12/2026: ảnh rò rỉ laptop Gigabyte Aero Aion (qua @94G8LA trên X), dự kiến CES đầu năm 2027, có vẻ dùng chip RTX Spark; '
                'NVIDIA ghi thông số chip trên trang chính thức (đã tự tải và đọc 25/12/2026, mức T).',
     },
     hook_q='Laptop Gigabyte mới lộ ảnh, chơi game có ngang RTX 5070 laptop không?',
     ket='chot',
     mo_dau='dang-xay-ra',
     mo_dau_canh='giây 0: clip AI cận một laptop gaming đen mở nắp, màn hình sáng cảnh game đường núi hoàng hôn, camera tiến vào ngay từ khung đầu; '
                 'chữ to "Ngang [[RTX 5070]]?" do engine đè từ khung 0 suốt 3 giây đầu; phụ đề câu 1 từ lúc giọng bắt đầu; '
                 'giây 1,5: cắt sang góc khác của cùng laptop, màn hình vẫn sáng; giây 3: laptop đổi góc, camera trôi sang phải.',
     payoff_2s='giây 0-2: laptop gaming mở nắp, màn hình sáng cảnh game, đúng chuyện "chơi game có ngang RTX 5070 laptop không" câu 1 hỏi; kết quả đo (gần bằng khi chạy phần mềm đo điểm ở câu 2, chơi thật kém hơn ở câu 3)')

TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> laptop Gigabyte mới lộ ảnh, chơi game có ngang RTX năm không bảy mươi laptop không? '
       'Theo Notebookcheck, máy này có vẻ dùng chip RTX Spark, <#0.2#> mà khi chạy phần mềm đo điểm, <#0.2#> phần đồ họa của chip gần bằng RTX năm không bảy mươi laptop. '
       'Nhưng chơi game thật thì kém hơn, <#0.2#> tùy game. '
       'Vì phần lớn game viết cho chip Intel, AMD, <#0.2#> không phải RTX Spark, <#0.2#> nên phải chạy qua lớp dịch lại. '
       'Theo người đăng ảnh, máy tên Aero Aion, <#0.2#> chưa ra mắt, nhiều khả năng ở CES đầu năm sau. '
       'Chip RTX Spark bản mạnh nhất tới một trăm hai mươi tám giga bộ nhớ, <#0.2#> còn bộ nhớ và giá của máy <#0.2#> chưa thấy công bố.')

SHOW = ('Chào các bạn, laptop Gigabyte mới lộ ảnh, chơi game có ngang RTX 5070 laptop không? '
        'Theo Notebookcheck, máy này có vẻ dùng chip RTX Spark, mà khi chạy phần mềm đo điểm, phần đồ họa của chip gần bằng RTX 5070 laptop. '
        'Nhưng chơi game thật thì kém hơn, tùy game. '
        'Vì phần lớn game viết cho chip Intel, AMD, không phải RTX Spark, nên phải chạy qua lớp dịch lại. '
        'Theo người đăng ảnh, máy tên Aero Aion, chưa ra mắt, nhiều khả năng ở CES đầu năm sau. '
        'Chip RTX Spark bản mạnh nhất tới 128 giga bộ nhớ, còn bộ nhớ và giá của máy chưa thấy công bố.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='Ngang [[RTX 5070]]?',
              cuts=[dict(clip='g_lap0', frm=TINH, to=TINH, vat=True),
                    dict(clip='g_lap1', frm=TINH, to=TINH, at='mới'),
                    dict(clip='g_lap2', frm=TINH, to=TINH, at='ngang')]),
         dict(k='so', head='Đo điểm [[gần bằng]]',
              cuts=[dict(clip='g_dong0', frm=TINH, to=TINH),
                    dict(clip='v_so0', frm=TINH, to=TINH, at='chip'),
                    dict(clip='v_so1', frm=TINH, to=TINH, at='đo')]),
         dict(k='kem', head='Chơi thật [[kém hơn]]',
              cuts=[dict(clip='g_choi0', frm=TINH, to=TINH),
                    dict(clip='v_so2', frm=TINH, to=TINH, at='kém')]),
         dict(k='gl', head='Qua [[lớp dịch lại]]',
              cuts=[dict(clip='g_choi1', frm=TINH, to=TINH),
                    dict(clip='v_gl0', frm=TINH, to=TINH, at='viết'),
                    dict(clip='v_gl1', frm=TINH, to=TINH, at='không'),
                    dict(clip='v_gl2', frm=TINH, to=TINH, at='nên')]),
         dict(k='aion', head='Chưa [[ra mắt]]',
              cuts=[dict(clip='v_aion0', frm=TINH, to=TINH),
                    dict(clip='v_aion1', frm=TINH, to=TINH, at='chưa'),
                    dict(clip='v_aion2', frm=TINH, to=TINH, at='nhiều')]),
         dict(k='chip', head='Chip [[tới 128 GB]]',
              cuts=[dict(clip='g_chip0', frm=TINH, to=TINH),
                    dict(clip='v_chip0', frm=TINH, to=TINH, at='bản'),
                    dict(clip='v_chip1', frm=TINH, to=TINH, at='tới'),
                    dict(clip='v_chua0', frm=TINH, to=TINH, at='còn'),
                    dict(clip='v_chua1', frm=TINH, to=TINH, at='giá')]),
     ])

outro('Tóm lại: <#0.2#> chip RTX Spark chỉ gần RTX năm không bảy mươi laptop khi đo điểm, <#0.2#> còn chơi game thật kém hơn. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Tóm lại: chip RTX Spark chỉ gần RTX 5070 laptop khi đo điểm, còn chơi game thật kém hơn. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='chot', cuts=[dict(clip='v_ket0', frm=TINH, to=TINH),
                                  dict(clip='v_ket1', frm=TINH, to=TINH, at='khi'),
                                  dict(clip='v_ket2', frm=TINH, to=TINH, at='còn')]),
             dict(k='chao', cuts=[dict(clip='g_dong2')])])

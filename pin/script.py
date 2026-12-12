# -*- coding: utf-8 -*-
"""
Kịch bản "Câu chuyện pin lithium: cái lồng và cái giá" — bản 2 (09/12/2026), CHỜ CHỦ DỰ ÁN DUYỆT.
Viết lại sau góp ý "thiếu độ sâu của ngành pin" và "nội dung chưa đáng tin": mọi dữ kiện đã được mở trang để
đọc (xem research.md, cột "Mức kiểm"), thêm tầng NGÀNH: nhà máy, đường cong giá, coban và sắt, tái chế.
Câu hỏi xuyên suốt: cái giá rẻ hơn trăm lần của pin đến từ đâu, và cái lồng nhốt lithium giữ chắc tới đâu?
Sáu tầng: kim loại quá giỏi → ba mảnh ghép → lớp màng vô hình → khi lồng nứt → nhà máy và mỏ → phía trước.
Dựng:  cd doc && python run.py ../pin
Trạng thái: CHỜ DUYỆT. Giọng chưa tạo, phim chưa dựng.
"""
import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='CÂU CHUYỆN PIN LITHIUM',
    sub='Cái lồng và cái giá',
    slug='cau-chuyen-pin-lithium',
    era=(1970, 2030),
    marks=[1972, 1980, 1985, 1991, 2016, 2019, 2027],
    brand='Dealy',
    site='dealy.com.vn',
    logo='dealy-logo.svg',
)

# Tên file chính xác trên Wikimedia Commons.
media({
    'm0_cell': ['File:18650 and 21700 lithium ion battery cell.jpg'],
    'm0_swollen': ['File:20250807 200830 Swollen Samsung battery, front.jpg'],
    'm0_phone': ['File:Nokia Lumia 720 smartphone cover battery (2025-11-26).jpg'],
    'c1_li': ['File:Lithium in mineral oil.jpg'],
    'c1_olaroz': ['File:Salar de Olaroz, Jujuy, Argentina.jpg'],
    'c1_whit': ['File:Stanley Whittingham 2019.jpg'],
    'c1_graph_side': ['File:Graphite-layers-side-3D-balls.png'],
    'c2_good': ['File:John B. Goodenough (2010).jpg'],
    'c2_yosh': ['File:Akira Yoshino 20170920 (cropped).jpg'],
    'c2_graph_top': ['File:Graphite-layers-top-3D-balls.png'],
    'c2_sony': ['File:Sony CCD-TRV27E PAL 20161010.jpg'],
    'c2_varta': ['File:Lithium-Ionen-Accumulator.jpg'],
    'c3_18650': ['File:18650, AA, and AAA battery with penny.jpg'],
    'c3_failed': ['File:Failed 5-year-old Li-ion 18650 battery 01.jpg'],
    'c4_swollen_side': ['File:20250807 200849 Swollen Samsung battery, side.jpg'],
    'c4_note7': ['File:Samsung Galaxy Note 7 Air New Zealand.jpg'],
    'c5_miners': ['File:Artisanal cobalt miners in the Democratic Republic of Congo.jpg'],
    'c5_lfp': ['File:Lithium Iron Phosphate LiFePO4 Cells 400 Ah Amp Hours 3.25 Volts - 5.jpg'],
    'c5_greenbushes': ['File:Open pit of the Greenbushes mine, January 2023 07.jpg'],
    'c5_recycle': ['File:Battery Recycling Container.jpg'],
    'c5_bmw': ['File:Lithium-Ion Battery for BMW i3 - Battery Pack.JPG'],
    'c5_tesla': ['File:Tesla Model S P100D (32685082233).jpg'],
    'c5_acer': ['File:Acer AC10D31 Li-ion battery pack-3588.jpg'],
    'c5_na': ['File:Faradion sodium-ion battery - Science Museum, London.jpg'],
    'c5_na_cells': ['File:Top view of Sodium Ion Cells.jpg'],
})

# ══════════ MỞ ĐẦU ══════════
card('title', 0,
     'Năm một nghìn chín trăm chín mươi mốt, cả thế giới làm ra chừng một trăm ba mươi kilowatt giờ pin lithium-ion trong cả năm. '
     'Từ đó giá rẻ đi hơn một trăm lần, nhưng lõi của nó vẫn là một kim loại hung hãn, chỉ nhốt được bằng một lớp màng tự mọc. '
     'Câu hỏi của phim này: cái giá rẻ ấy đến từ đâu, và cái lồng giữ chắc tới đâu?',
     title='PIN LITHIUM\n<span style="color:#ffe600">RẺ HƠN 100 LẦN</span>', kicker='PIN TRONG TÚI BẠN',
     sub='Cái lồng và cái giá', era='1972 — 2026', year_pos=1972,
     media=['m0_cell', 'm0_swollen', 'm0_phone'])
docfilm.S[-1]['instant'] = True

# ══════════ TẦNG 1: KIM LOẠI QUÁ GIỎI ══════════
card('chapter', 1, 'Tầng thứ nhất. Kim loại quá giỏi.',
     title='Kim loại quá giỏi', kicker='TẦNG THỨ NHẤT',
     sub='Vì sao là lithium, và vì sao nó nguy hiểm', era='1970 — 1980',
     media=['c1_li', 'c1_whit', 'c1_olaroz'], year_pos=1972)

sc(1, 'TẦNG 1 · KIM LOẠI QUÁ GIỎI', '1972', 'Mứt trong bánh sandwich',
   'Whittingham cất ion lithium vào cấu trúc lớp',
   'Pin là chuyện chuyển electron, và lithium thắng ở cả hai mặt: kim loại nhẹ nhất, và nhả electron háo hức nhất. '
   'Nhẹ mà mạnh nghĩa là nhiều năng lượng trên mỗi gam. Nhưng nguyên chất, nó phản ứng dữ dội với nước và không khí. '
   'Ở Exxon, theo lời kể, vào năm một nghìn chín trăm bảy mươi hai, Stanley Whittingham không giữ lithium thành khối, '
   'mà cất ion lithium vào cấu trúc lớp của titan disulfide. Ông ví nó như quết mứt vào bánh sandwich: mứt ra vào mà bánh không đổi hình. '
   'Pin đạt hai phẩy bốn vôn, trong khi pin niken cadimi lúc đó tối đa một phẩy ba.',
   ['Ion lithium cất vào khe giữa các lớp TiS₂',
    'Điện áp ~2,4 V (niken cadimi: tối đa 1,3 V)',
    'Whittingham: "như quết mứt vào bánh sandwich"'],
   ['c1_li', 'c1_whit'], 1972,
   show='Pin là chuyện chuyển electron, và lithium thắng ở cả hai mặt: kim loại nhẹ nhất, và nhả electron háo hức nhất. '
        'Nhẹ mà mạnh nghĩa là nhiều năng lượng trên mỗi gam. Nhưng nguyên chất, nó phản ứng dữ dội với nước và không khí. '
        'Ở Exxon, theo lời kể, vào năm 1972, Stanley Whittingham không giữ lithium thành khối, '
        'mà cất ion lithium vào cấu trúc lớp của titan disulfide. Ông ví nó như quết mứt vào bánh sandwich: mứt ra vào mà bánh không đổi hình. '
        'Pin đạt 2,4 vôn, trong khi pin niken cadimi lúc đó tối đa 1,3.')

sc(1, 'TẦNG 1 · KIM LOẠI QUÁ GIỎI', '1976 → 1977', 'Một phát minh quá sớm',
   'Gai lithium, vật liệu đắt, và vì sao Exxon dừng',
   'Cái giá nằm ở cực còn lại, vì có nguồn ghi là lithium kim loại, có nguồn ghi là hợp kim lithium nhôm. '
   'Pin sạc lại được không quá năm mươi lần. Lithium kim loại mọc thành những tinh thể nhánh như cành cây, '
   'xuyên qua màng ngăn, gây đoản mạch và có thể cháy. Titan disulfide đắt cỡ một nghìn đô một ký, và gặp không khí thì nhả khí độc. '
   'Rồi Exxon dừng dự án, cấp phép cho ba công ty. Các nguồn kể lý do khác nhau: Wikipedia nói kỹ thuật và chi phí; '
   'còn Whittingham nói thị trường chưa đủ lớn, và phát minh của ông đã đến quá sớm.',
   ['Sạc lại được không quá ~50 lần',
    'Gai lithium xuyên màng ngăn: đoản mạch, cháy',
    'Exxon dừng: kỹ thuật hay thị trường?'],
   ['c1_graph_side', 'c1_whit'], 1976,
   show='Cái giá nằm ở cực còn lại, vì có nguồn ghi là lithium kim loại, có nguồn ghi là hợp kim lithium nhôm. '
        'Pin sạc lại được không quá 50 lần. Lithium kim loại mọc thành những tinh thể nhánh như cành cây, '
        'xuyên qua màng ngăn, gây đoản mạch và có thể cháy. Titan disulfide đắt cỡ 1.000 đô một ký, và gặp không khí thì nhả khí độc. '
        'Rồi Exxon dừng dự án, cấp phép cho ba công ty. Các nguồn kể lý do khác nhau: Wikipedia nói kỹ thuật và chi phí; '
        'còn Whittingham nói thị trường chưa đủ lớn, và phát minh của ông đã đến quá sớm.')

# ══════════ TẦNG 2: BA MẢNH GHÉP ══════════
card('chapter', 2, 'Tầng thứ hai. Ba mảnh ghép.',
     title='Ba mảnh ghép', kicker='TẦNG THỨ HAI',
     sub='Không ai làm ra nó một mình', era='1978 — 2019',
     media=['c2_good', 'c2_yosh', 'c2_sony'], year_pos=1980)

sc(2, 'TẦNG 2 · BA MẢNH GHÉP', '1980', 'Mảnh ghép không mang lại một xu',
   'Goodenough: oxit coban chứa lithium, 4 vôn',
   'Mảnh ghép thứ nhất đến từ Oxford. John Goodenough thay titan disulfide bằng oxit coban chứa lithium. '
   'Điện áp tăng thêm hai phần ba, lên bốn vôn, và điện áp chính là năng lượng mà mỗi ion mang theo. '
   'Vật liệu này còn là nguồn cung ion lithium, nên cực kia không còn bắt buộc là lithium kim loại. '
   'Nhưng chuyện tiền thì lạ. Oxford từ chối trả phí bằng sáng chế. Một viện nghiên cứu nguyên tử của Anh chịu bỏ tiền, '
   'với điều kiện ông ký nhường quyền tài chính. Theo IEEE, ông không nhận một xu nào. Và ba người sau này nhận Nobel cũng không ai được chia lợi nhuận.',
   ['Oxit coban chứa lithium thay TiS₂',
    'Điện áp: 2,4 V → 4 V',
    'Ký nhường quyền: không nhận một xu'],
   ['c2_good', 'c2_varta'], 1980,
   show='Mảnh ghép thứ nhất đến từ Oxford. John Goodenough thay titan disulfide bằng oxit coban chứa lithium. '
        'Điện áp tăng thêm hai phần ba, lên 4 vôn, và điện áp chính là năng lượng mà mỗi ion mang theo. '
        'Vật liệu này còn là nguồn cung ion lithium, nên cực kia không còn bắt buộc là lithium kim loại. '
        'Nhưng chuyện tiền thì lạ. Oxford từ chối trả phí bằng sáng chế. Một viện nghiên cứu nguyên tử của Anh chịu bỏ tiền, '
        'với điều kiện ông ký nhường quyền tài chính. Theo IEEE, ông không nhận một xu nào. Và ba người sau này nhận Nobel cũng không ai được chia lợi nhuận.')

sc(2, 'TẦNG 2 · BA MẢNH GHÉP', '1978 → 1985', 'Chiếc ghế bập bênh',
   'Armand nêu ý niệm, Yoshino làm ra cực carbon',
   'Mảnh ghép thứ hai gồm một ý niệm và một vật liệu. Ý niệm là của Michel Armand, năm một nghìn chín trăm bảy mươi tám: '
   'pin ghế bập bênh, nơi cùng một loại ion chui vào ra cả hai cực. '
   'Vật liệu là của Akira Yoshino ở Asahi Kasei, năm một nghìn chín trăm tám mươi lăm. Ông ghép cực dương của Goodenough với cực âm carbon, '
   'bản đầu là than cốc từ dầu mỏ, dù một nguồn khác ghi là carbon đen axetilen. Trong pin không còn lithium kim loại để mọc gai. '
   'Số liệu thử an toàn trên các nguyên mẫu đủ để Bộ Giao thông Mỹ gửi thư xác nhận. Và pin được lắp ở trạng thái xả, an toàn hơn và rẻ hơn khi sản xuất.',
   ['1978 Armand: ý niệm "ghế bập bênh"',
    '1985 Yoshino: cực âm carbon, hết gai lithium',
    'Lắp ở trạng thái xả: an toàn, rẻ hơn'],
   ['c2_yosh', 'c2_graph_top'], 1985,
   show='Mảnh ghép thứ hai gồm một ý niệm và một vật liệu. Ý niệm là của Michel Armand, năm 1978: '
        'pin ghế bập bênh, nơi cùng một loại ion chui vào ra cả hai cực. '
        'Vật liệu là của Akira Yoshino ở Asahi Kasei, năm 1985. Ông ghép cực dương của Goodenough với cực âm carbon, '
        'bản đầu là than cốc từ dầu mỏ, dù một nguồn khác ghi là carbon đen axetilen. Trong pin không còn lithium kim loại để mọc gai. '
        'Số liệu thử an toàn trên các nguyên mẫu đủ để Bộ Giao thông Mỹ gửi thư xác nhận. Và pin được lắp ở trạng thái xả, an toàn hơn và rẻ hơn khi sản xuất.')

sc(2, 'TẦNG 2 · BA MẢNH GHÉP', '1991 → 2019', 'Mảnh ghép cuối là nhà máy',
   'Sony bán đầu tiên; Nobel chia ba',
   'Mảnh ghép thứ ba là sản xuất. Sony gọi hỏi mua bằng sáng chế từ năm một nghìn chín trăm tám mươi chín, '
   'và năm một nghìn chín trăm chín mươi mốt bán những chiếc pin lithium-ion đầu tiên trên thế giới. '
   'Liên doanh Asahi Kasei với Toshiba bán theo sau đó, năm một nghìn chín trăm chín mươi hai theo hai nguồn, chín mươi ba theo IEEE. '
   'Pin vào máy quay phim, rồi điện thoại. Hai mươi lăm năm sau, Sony bán mảng pin cho Murata. '
   'Năm hai nghìn không trăm mười chín, Nobel Hóa học chia ba cho Whittingham, Goodenough và Yoshino. '
   'Goodenough chín mươi bảy tuổi, người nhận Nobel lớn tuổi nhất lịch sử.',
   ['1991: Sony bán pin lithium-ion đầu tiên',
    '2016: Sony bán mảng pin cho Murata',
    '2019: Nobel chia ba; Goodenough 97 tuổi'],
   ['c2_sony', 'c2_varta'], 1991,
   show='Mảnh ghép thứ ba là sản xuất. Sony gọi hỏi mua bằng sáng chế từ năm 1989, '
        'và năm 1991 bán những chiếc pin lithium-ion đầu tiên trên thế giới. '
        'Liên doanh Asahi Kasei với Toshiba bán theo sau đó, năm 1992 theo hai nguồn, 1993 theo IEEE. '
        'Pin vào máy quay phim, rồi điện thoại. 25 năm sau, Sony bán mảng pin cho Murata. '
        'Năm 2019, Nobel Hóa học chia ba cho Whittingham, Goodenough và Yoshino. '
        'Goodenough 97 tuổi, người nhận Nobel lớn tuổi nhất lịch sử.')

# ══════════ TẦNG 3: LỚP MÀNG VÔ HÌNH ══════════
card('chapter', 3, 'Tầng thứ ba. Lớp màng vô hình.',
     title='Lớp màng vô hình', kicker='TẦNG THỨ BA',
     sub='Pin sống nhờ một phản ứng phụ, và già đi vì nó', era='1979 — nay',
     media=['c3_18650', 'c2_graph_top', 'c3_failed'], year_pos=1985)

sc(3, 'TẦNG 3 · LỚP MÀNG VÔ HÌNH', '1979 → nay', 'Cái tường mọc từ vết thương',
   'SEI: lớp màng tự hình thành trên cực carbon',
   'Còn một điều lạ. Cực carbon, khi sạc, ở điện thế đáng lẽ phải phá hỏng chất điện phân quanh nó. '
   'Và quả thật, trong những chu kỳ sạc đầu, chất điện phân bị phân hủy ngay trên mặt carbon. '
   'Sản phẩm của phản ứng hỏng ấy đọng thành một lớp màng rắn: lớp trong chứa lithium fluoride và lithium carbonate, lớp ngoài xốp và hữu cơ. '
   'Nó cách điện với electron nhưng dẫn ion lithium, nên chặn phản ứng phá hoại tiếp theo. Emanuel Peled đề ra ý niệm này năm một nghìn chín trăm bảy mươi chín. '
   'Cái giá: việc hình thành tiêu hao lithium không lấy lại được, nên pin mất một phần ngay từ lần sạc đầu. '
   'Một nhà nghiên cứu từng gọi nó là lớp quan trọng nhất mà ít được hiểu nhất.',
   ['Chu kỳ sạc đầu: chất điện phân phân hủy',
    'Màng cách điện với electron, dẫn ion lithium',
    'Hình thành tiêu hao lithium vĩnh viễn'],
   ['c3_18650', 'c2_graph_top'], 1985,
   show='Còn một điều lạ. Cực carbon, khi sạc, ở điện thế đáng lẽ phải phá hỏng chất điện phân quanh nó. '
        'Và quả thật, trong những chu kỳ sạc đầu, chất điện phân bị phân hủy ngay trên mặt carbon. '
        'Sản phẩm của phản ứng hỏng ấy đọng thành một lớp màng rắn: lớp trong chứa lithium fluoride và lithium carbonate, lớp ngoài xốp và hữu cơ. '
        'Nó cách điện với electron nhưng dẫn ion lithium, nên chặn phản ứng phá hoại tiếp theo. Emanuel Peled đề ra ý niệm này năm 1979. '
        'Cái giá: việc hình thành tiêu hao lithium không lấy lại được, nên pin mất một phần ngay từ lần sạc đầu. '
        'Một nhà nghiên cứu từng gọi nó là lớp quan trọng nhất mà ít được hiểu nhất.')

sc(3, 'TẦNG 3 · LỚP MÀNG VÔ HÌNH', 'Mọi thời', 'Pin già đi, và người canh gác',
   'Màng dày dần, sạc nhanh làm lithium đọng, phần mềm canh chừng',
   'Lớp màng không ngừng lớn chậm suốt đời pin, và mỗi lần lớn, nó giữ lại thêm lithium. Đó là một nguyên nhân chính khiến dung lượng giảm dần. '
   'Sạc nhanh hoặc sạc lúc lạnh thì tệ hơn: ion không kịp chui vào carbon, lithium kim loại đọng ngoài mặt, '
   'và các nguồn nói điều này gây mất lithium, đoản mạch, thậm chí cháy. Sạc ở trên bốn mươi lăm độ cũng làm hại pin. '
   'Vì vậy trong pin có một phần mềm quản lý. Nó theo dõi điện áp và nhiệt độ, giữ các cell cân bằng, '
   'và có công tắc, rơ le hoặc transistor, sẽ ngắt khi pin chạy ra ngoài vùng an toàn.',
   ['Màng dày dần: giữ lithium, dung lượng giảm',
    'Sạc nhanh/lạnh: lithium đọng, nguy cơ đoản mạch',
    'BMS: theo dõi, cân bằng, ngắt khi quá ngưỡng'],
   ['c3_failed', 'c3_18650'], 2000,
   show='Lớp màng không ngừng lớn chậm suốt đời pin, và mỗi lần lớn, nó giữ lại thêm lithium. Đó là một nguyên nhân chính khiến dung lượng giảm dần. '
        'Sạc nhanh hoặc sạc lúc lạnh thì tệ hơn: ion không kịp chui vào carbon, lithium kim loại đọng ngoài mặt, '
        'và các nguồn nói điều này gây mất lithium, đoản mạch, thậm chí cháy. Sạc ở trên 45 độ cũng làm hại pin. '
        'Vì vậy trong pin có một phần mềm quản lý. Nó theo dõi điện áp và nhiệt độ, giữ các cell cân bằng, '
        'và có công tắc, rơ le hoặc transistor, sẽ ngắt khi pin chạy ra ngoài vùng an toàn.')

# ══════════ TẦNG 4: KHI LỒNG NỨT ══════════
card('chapter', 4, 'Tầng thứ tư. Khi lồng nứt.',
     title='Khi lồng nứt', kicker='TẦNG THỨ TƯ',
     sub='Một cell hỏng kéo theo cả pin', era='2016 — 2017',
     media=['c4_swollen_side', 'c4_note7', 'm0_swollen'], year_pos=2016)

sc(4, 'TẦNG 4 · KHI LỒNG NỨT', 'Cơ chế', 'Nóng thêm làm nóng thêm',
   'Đoản mạch, nhiệt, và chất điện phân dễ cháy',
   'Khi lồng nứt, chuyện xảy ra thành chuỗi. Đoản mạch sinh nhiệt. Nhiệt làm hỏng lớp cách điện bên trong, gây thêm đoản mạch, sinh thêm nhiệt. '
   'Nhiệt độ có thể nhanh chóng lên tới năm trăm độ, lúc đó cell bắt lửa hoặc nổ. '
   'Chất điện phân hữu cơ trong pin rất dễ cháy, và nhiệt của một cell hỏng có thể lan sang các cell bên cạnh trong cùng bộ pin. '
   'Một cell đang hỏng thường báo trước: nó rít, phồng lên và rỉ chất điện phân. Đó là lý do pin phồng không bao giờ nên dùng tiếp.',
   ['Đoản mạch → nhiệt → hỏng lớp cách điện',
    'Có thể lên tới ~500 °C: cháy hoặc nổ',
    'Nhiệt lan sang cell bên cạnh'],
   ['c4_swollen_side', 'm0_swollen'], 2016,
   show='Khi lồng nứt, chuyện xảy ra thành chuỗi. Đoản mạch sinh nhiệt. Nhiệt làm hỏng lớp cách điện bên trong, gây thêm đoản mạch, sinh thêm nhiệt. '
        'Nhiệt độ có thể nhanh chóng lên tới 500 độ, lúc đó cell bắt lửa hoặc nổ. '
        'Chất điện phân hữu cơ trong pin rất dễ cháy, và nhiệt của một cell hỏng có thể lan sang các cell bên cạnh trong cùng bộ pin. '
        'Một cell đang hỏng thường báo trước: nó rít, phồng lên và rỉ chất điện phân. Đó là lý do pin phồng không bao giờ nên dùng tiếp.')

sc(4, 'TẦNG 4 · KHI LỒNG NỨT', '2016 → 2017', 'Hai lỗi, một màng ngăn quá mỏng',
   'Galaxy Note bảy: cuộc điều tra hai trăm nghìn máy',
   'Ngày hai tháng chín năm hai nghìn không trăm mười sáu, Samsung ngừng bán Galaxy Note bảy. Đầu tháng mười họ thu hồi toàn cầu và ngừng sản xuất. '
   'Máy thay thế, tưởng đã sửa, vẫn cháy. Tháng một năm sau, Samsung công bố cuộc điều tra: bảy trăm nhân viên, hai trăm nghìn máy, ba mươi nghìn pin. '
   'Kết luận là hai lỗi khác nhau. Pin lô đầu có linh kiện bên trong bị nén ở một góc. Pin thay thế có lỗi hàn gây đoản mạch. '
   'Điểm chung là cả hai đều dùng màng ngăn mỏng đến đáng ngại. Cái lồng nằm trong hóa học, và cũng nằm trong từng phần trăm milimet của sản xuất.',
   ['Lô đầu: linh kiện bị nén ở một góc',
    'Lô thay: lỗi hàn gây đoản mạch',
    'Chung: màng ngăn mỏng đáng ngại'],
   ['c4_note7', 'm0_phone'], 2016,
   show='Ngày 2/9/2016, Samsung ngừng bán Galaxy Note 7. Đầu tháng 10 họ thu hồi toàn cầu và ngừng sản xuất. '
        'Máy thay thế, tưởng đã sửa, vẫn cháy. Tháng 1 năm sau, Samsung công bố cuộc điều tra: 700 nhân viên, 200.000 máy, 30.000 pin. '
        'Kết luận là hai lỗi khác nhau. Pin lô đầu có linh kiện bên trong bị nén ở một góc. Pin thay thế có lỗi hàn gây đoản mạch. '
        'Điểm chung là cả hai đều dùng màng ngăn mỏng đến đáng ngại. Cái lồng nằm trong hóa học, và cũng nằm trong từng phần trăm milimet của sản xuất.')

# ══════════ TẦNG 5: NHÀ MÁY VÀ MỎ ══════════
card('chapter', 5, 'Tầng thứ năm. Nhà máy và mỏ.',
     title='Nhà máy và mỏ', kicker='TẦNG THỨ NĂM',
     sub='Cái giá rẻ hơn trăm lần đến từ đâu', era='1991 — nay',
     media=['c5_lfp', 'c5_greenbushes', 'c5_miners'], year_pos=1991)

sc(5, 'TẦNG 5 · NHÀ MÁY VÀ MỎ', 'Sản xuất', 'Căn phòng khô hơn sa mạc',
   'Phủ điện cực trong phòng khô, và tạo màng ở nhà máy',
   'Pin thật sự ra đời ở nhà máy. Hỗn hợp điện cực được phủ thành lớp mỏng lên lá nhôm cho cực dương và lá đồng cho cực âm. '
   'Nhiều công đoạn diễn ra trong phòng khô: điểm sương thường dưới âm năm mươi độ, và nồng độ hơi nước trong không khí phải dưới một trăm phần triệu, vì pin sợ ẩm. '
   'Rồi là những chu kỳ sạc đầu tiên, gọi là formation, đúng lúc lớp màng ở tầng ba mọc ra. '
   'Pin tốt hay không phụ thuộc vào độ lặp lại của hàng triệu bước như vậy, nên bí quyết thật sự nằm ở dây chuyền, không chỉ ở công thức hóa học.',
   ['Phủ điện cực lên lá nhôm và lá đồng',
    'Phòng khô: điểm sương dưới -50 °C',
    'Formation: sạc lần đầu để tạo màng'],
   ['c5_lfp', 'c3_18650'], 2000,
   show='Pin thật sự ra đời ở nhà máy. Hỗn hợp điện cực được phủ thành lớp mỏng lên lá nhôm cho cực dương và lá đồng cho cực âm. '
        'Nhiều công đoạn diễn ra trong phòng khô: điểm sương thường dưới âm 50 độ, và nồng độ hơi nước trong không khí phải dưới 100 phần triệu, vì pin sợ ẩm. '
        'Rồi là những chu kỳ sạc đầu tiên, gọi là formation, đúng lúc lớp màng ở tầng ba mọc ra. '
        'Pin tốt hay không phụ thuộc vào độ lặp lại của hàng triệu bước như vậy, nên bí quyết thật sự nằm ở dây chuyền, không chỉ ở công thức hóa học.')

sc(5, 'TẦNG 5 · NHÀ MÁY VÀ MỎ', '1991 → 2024', 'Đường cong học tập',
   'Vì sao giá giảm hơn một trăm lần',
   'Năm một nghìn chín trăm chín mươi mốt, thị trường nhỏ đến mức cả thế giới chỉ làm chừng một trăm ba mươi kilowatt giờ, và Sony gần như độc quyền. '
   'Giá một kilowatt giờ khi đó chừng chín nghìn hai trăm đô. Cuối thập niên chín mươi, Samsung, LG rồi các hãng Trung Quốc vào cuộc, cạnh tranh giá và tự động hóa. '
   'Từ năm một nghìn chín trăm chín mươi tám, cứ mỗi lần sản lượng tích lũy của thế giới tăng gấp đôi, giá giảm khoảng mười chín phần trăm. '
   'Đến hai nghìn không trăm hai mươi bốn, giá chỉ còn bảy mươi tám đô. Mỗi lít pin cũng chứa được từ hai trăm lên hơn bảy trăm watt giờ.',
   ['1991: ~130 kWh toàn thế giới, ~$9.200/kWh',
    'Từ 1998: gấp đôi sản lượng, giá -19%',
    '2024: $78/kWh; 200 → 700+ Wh/L'],
   ['c5_tesla', 'c5_bmw'], 2010,
   show='Năm 1991, thị trường nhỏ đến mức cả thế giới chỉ làm chừng 130 kilowatt giờ, và Sony gần như độc quyền. '
        'Giá một kilowatt giờ khi đó chừng 9.200 đô. Cuối thập niên 1990, Samsung, LG rồi các hãng Trung Quốc vào cuộc, cạnh tranh giá và tự động hóa. '
        'Từ năm 1998, cứ mỗi lần sản lượng tích lũy của thế giới tăng gấp đôi, giá giảm khoảng 19%. '
        'Đến 2024, giá chỉ còn 78 đô. Mỗi lít pin cũng chứa được từ 200 lên hơn 700 watt giờ.')

sc(5, 'TẦNG 5 · NHÀ MÁY VÀ MỎ', '1996 → nay', 'Người cũng nghĩ ra cách bỏ coban',
   'Coban đắt và khó, sắt thì sẵn: pin LFP',
   'Phần đắt nhất là cực dương, và coban là vấn đề. Phần lớn coban thế giới khai thác ở Congo, ước tính từ năm mươi đến tám mươi phần trăm tùy năm. '
   'Một phần khai bằng tay, và các nguồn ghi nhận lao động trẻ em trong những mỏ thủ công ấy. '
   'Năm một nghìn chín trăm chín mươi sáu, chính nhóm của Goodenough đề xuất một lựa chọn khác: sắt phốt phát, gọi tắt là LFP. '
   'Không niken, không coban, hơn ba nghìn chu kỳ sạc. Bù lại, mỗi ký chứa ít năng lượng hơn: loại tốt nhất chưa tới hai trăm lẻ năm watt giờ, '
   'còn loại niken mangan coban tốt nhất vượt ba trăm. Đổi lại độ bền và giá, bạn mất vài phần tầm xa.',
   ['Coban: phần lớn khai thác ở Congo',
    'LFP (1996): không coban, không niken',
    'Đổi lại: ít năng lượng hơn mỗi ký'],
   ['c5_miners', 'c5_lfp'], 1996,
   show='Phần đắt nhất là cực dương, và coban là vấn đề. Phần lớn coban thế giới khai thác ở Congo, ước tính từ 50 đến 80% tùy năm. '
        'Một phần khai bằng tay, và các nguồn ghi nhận lao động trẻ em trong những mỏ thủ công ấy. '
        'Năm 1996, chính nhóm của Goodenough đề xuất một lựa chọn khác: sắt phốt phát, gọi tắt là LFP. '
        'Không niken, không coban, hơn 3.000 chu kỳ sạc. Bù lại, mỗi ký chứa ít năng lượng hơn: loại tốt nhất chưa tới 205 watt giờ, '
        'còn loại niken mangan coban tốt nhất vượt 300. Đổi lại độ bền và giá, bạn mất vài phần tầm xa.')

# ══════════ TẦNG 6: PHÍA TRƯỚC ══════════
card('chapter', 6, 'Tầng cuối cùng. Phía trước.',
     title='Phía trước', kicker='TẦNG THỨ SÁU',
     sub='Cái đã có, cái đang làm, cái mới là dự đoán', era='2016 — ?',
     media=['c5_recycle', 'c5_acer', 'c5_na'], year_pos=2019)

sc(6, 'TẦNG 6 · PHÍA TRƯỚC', 'Đã có', 'Vòng đời chưa khép kín',
   'Tái chế: nghịch lý của việc bỏ coban',
   'Tái chế là nửa còn lại của câu chuyện giá. Các quy trình hiện nay thu hồi từ hai mươi lăm đến chín mươi sáu phần trăm vật liệu của một cell, tùy phương pháp. '
   'Nhưng thu gom mới là nút thắt: Mỹ ước tính tối đa mười lăm phần trăm pin lithium hết vòng đời năm hai nghìn không trăm mười chín được tái chế. '
   'Về kinh tế, một nguồn năm hai nghìn không trăm mười bảy cho rằng lấy lithium từ pin cũ đắt gấp năm lần khai mỏ. '
   'Giá trị của coban là thứ làm tái chế có lãi. Nếu ngành bỏ coban để theo LFP, một nguồn cảnh báo điều đó có thể làm tái chế bớt hấp dẫn. Giải pháp này tạo ra vấn đề kia.',
   ['Thu hồi 25-96% vật liệu, tùy phương pháp',
    'Mỹ: tối đa ~15% pin hết đời 2019 tái chế',
    'Bỏ coban có thể làm tái chế bớt lãi'],
   ['c5_recycle', 'c5_greenbushes'], 2019,
   show='Tái chế là nửa còn lại của câu chuyện giá. Các quy trình hiện nay thu hồi từ 25 đến 96% vật liệu của một cell, tùy phương pháp. '
        'Nhưng thu gom mới là nút thắt: Mỹ ước tính tối đa 15% pin lithium hết vòng đời năm 2019 được tái chế. '
        'Về kinh tế, một nguồn năm 2017 cho rằng lấy lithium từ pin cũ đắt gấp năm lần khai mỏ. '
        'Giá trị của coban là thứ làm tái chế có lãi. Nếu ngành bỏ coban để theo LFP, một nguồn cảnh báo điều đó có thể làm tái chế bớt hấp dẫn. Giải pháp này tạo ra vấn đề kia.')

sc(6, 'TẦNG 6 · PHÍA TRƯỚC', 'Đang làm', 'Thay chất lỏng cháy được bằng chất rắn',
   'Pin thể rắn: lời hứa bị dời',
   'Điểm yếu nằm ở chất điện phân lỏng cháy được. Cách chữa nghe hợp lý: thay bằng chất rắn. Nhưng chất rắn có chuyện riêng: gai lithium vẫn có thể xuyên, '
   'các lớp rắn tiếp xúc kém nhau, và pin thường phải chịu áp suất ép. Samsung SDI nhắm sản xuất loại sulfide trên chín trăm watt giờ mỗi lít từ nửa cuối năm hai nghìn không trăm hai mươi bảy, nhưng nhà máy chưa chạy. '
   'Toyota từng hứa xe pin thể rắn vào năm hai nghìn không trăm hai mươi và không thành, nay nhắm hai nghìn không trăm hai mươi bảy hoặc hai mươi tám. '
   'QuantumScape mới khai trương dây chuyền thử đầu năm hai nghìn không trăm hai mươi sáu. Một nguồn cho rằng đại trà trước năm hai nghìn không trăm ba mươi là khó.',
   ['Samsung SDI: sulfide, nhắm nửa cuối 2027',
    'Toyota: hứa 2020, không thành; nay 2027-28',
    'Khó: gai lithium, tiếp xúc lớp rắn, áp suất'],
   ['c5_acer', 'c5_bmw'], 2027,
   show='Điểm yếu nằm ở chất điện phân lỏng cháy được. Cách chữa nghe hợp lý: thay bằng chất rắn. Nhưng chất rắn có chuyện riêng: gai lithium vẫn có thể xuyên, '
        'các lớp rắn tiếp xúc kém nhau, và pin thường phải chịu áp suất ép. Samsung SDI nhắm sản xuất loại sulfide trên 900 watt giờ mỗi lít từ nửa cuối năm 2027, nhưng nhà máy chưa chạy. '
        'Toyota từng hứa xe pin thể rắn vào năm 2020 và không thành, nay nhắm 2027 hoặc 2028. '
        'QuantumScape mới khai trương dây chuyền thử đầu năm 2026. Một nguồn cho rằng đại trà trước năm 2030 là khó.')

sc(6, 'TẦNG 6 · PHÍA TRƯỚC', 'Dự đoán', 'Bỏ lithium, hay làm lồng chắc hơn?',
   'Pin natri và một câu hỏi mở',
   'Một hướng khác là bỏ hẳn lithium. CATL giới thiệu pin natri Naxtra: natri dồi dào, nhất là trong nước biển, và nhiều loại không cần coban, đồng hay niken. '
   'Theo hãng, mật độ lên tới một trăm bảy mươi lăm watt giờ mỗi ký. Ion natri lớn hơn ion lithium, nên pin nặng hơn cho cùng một lượng năng lượng. '
   'Hãng nói mẫu xe đầu tiên dùng pin này là Changan Nevo A không sáu, và đó là lời của hãng, chưa có kiểm chứng độc lập. '
   'Đây là dự đoán, không phải điều đã có: nhiều khả năng sẽ có nhiều loại pin cùng tồn tại, mỗi loại hợp một việc. '
   'Vậy câu hỏi dành cho bạn: cái lồng nào cũng có khe hở, bạn chấp nhận rủi ro nào để đổi lấy một cái pin dùng cả ngày?',
   ['Đang làm: pin ion natri (CATL Naxtra)',
    'Theo hãng: ~175 Wh/kg; ion Na lớn hơn Li',
    'Dự đoán: nhiều loại pin cùng tồn tại'],
   ['c5_na', 'c5_na_cells'], 2026,
   show='Một hướng khác là bỏ hẳn lithium. CATL giới thiệu pin natri Naxtra: natri dồi dào, nhất là trong nước biển, và nhiều loại không cần coban, đồng hay niken. '
        'Theo hãng, mật độ lên tới 175 watt giờ mỗi ký. Ion natri lớn hơn ion lithium, nên pin nặng hơn cho cùng một lượng năng lượng. '
        'Hãng nói mẫu xe đầu tiên dùng pin này là Changan Nevo A không sáu, và đó là lời của hãng, chưa có kiểm chứng độc lập. '
        'Đây là dự đoán, không phải điều đã có: nhiều khả năng sẽ có nhiều loại pin cùng tồn tại, mỗi loại hợp một việc. '
        'Vậy câu hỏi dành cho bạn: cái lồng nào cũng có khe hở, bạn chấp nhận rủi ro nào để đổi lấy một cái pin dùng cả ngày?')

# ══════════ KẾT ══════════
outro('Bạn chọn rủi ro nào, hãy viết xuống phần bình luận. '
      'Hẹn gặp lại ở tập tiếp theo về lịch sử công nghệ.',
      title='Bạn nghĩ sao?',
      sub='Cái lồng nào cũng có khe hở: bạn chấp nhận gì?',
      media=['m0_cell', 'm0_phone'])

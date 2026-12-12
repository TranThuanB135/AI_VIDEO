# -*- coding: utf-8 -*-
"""
Kịch bản "Câu chuyện màn hình: từ ống đèn đến màn hình gập" — bản 2.
Xương sống: NĂM BỨC TƯỜNG (tốc độ, màu sắc, độ dày, ánh sáng, hình dạng).
Mỗi cảnh đi theo mạch: vướng gì → ý tưởng đột phá → nó chạy ra sao → để lại vấn đề gì.
Mọi dữ kiện có nguồn trong research.md.  Dựng:  cd doc && python run.py ../screen
Chủ dự án đã duyệt kịch bản và yêu cầu dựng (08/12/2026).
"""
import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='CÂU CHUYỆN MÀN HÌNH',
    sub='Từ ống đèn đến màn hình gập',
    slug='cau-chuyen-man-hinh',
    era=(1880, 2030),
    marks=[1897, 1927, 1953, 1971, 1992, 2007, 2019, 2026],
    brand='Dealy',
    site='dealy.com.vn',
    logo='dealy-logo.svg',
)

# Tên file chính xác trên Wikimedia Commons.
media({
    'm0_subpixel': ['File:LCD subpixels.jpg'],
    'm0_crt': ['File:Old Philips television set, pic2.JPG'],
    'm0_fold': ['File:Samsung Galaxy Z Fold 7 Unfolded.jpg'],
    'c1_braun_tube': ['File:Braun cathode ray tube on stand.jpg'],
    'c1_baird': ['File:John Logie Baird and Stooky Bill.png'],
    'c1_disc': ['File:Mechanical television receiver 1927 - Indiana State Museum.JPG'],
    'c1_farnsworth': ['File:Philo T Farnsworth.jpg'],
    'c1_dissector': ['File:Mini Star 416 - cathode ray tube with deflection coils-2212.jpg'],
    'c2_phosphor': ['File:CRT Phosphors.jpg'],
    'c2_mask': ['File:CRT color enhanced.png'],
    'c2_ct100': ['File:Prototype RCA color television at the Early Television Museum June 2022.jpg'],
    'c2_bwtv': ['File:Television set from the early 1950s.jpg'],
    'c2_bigcrt': ['File:Sony Trinitron KV-27FS100.jpg'],
    'c3_reinitzer': ['File:Friedrich Reinitzer 01.jpg'],
    'c3_lc': ['File:Texture in a polarizing microscope of a B7 bent-core phase of a liquid crystal.jpg'],
    'c3_polarizer': ['File:TN-LCD-schematic-MS-208kB.png'],
    'c3_seiko': ['File:Seiko LCD Solar Alarm Chronograph A156-5000, 1978.jpg'],
    'c3_tft': ['File:Dell axim LCD under microscope.jpg'],
    'c3_panel': ['File:Disassembled LCD screen assembly of a Lenovo ThinkPad X220.jpg'],
    'c4_backlight': ['File:LCD-Hintergrundbeleuchtung mit LEDs.JPG'],
    'c4_blueled': ['File:Blue light emitting diodes over a proto-board.jpg'],
    'c4_akasaki': ['File:Hiroshi Amano.jpg'],
    'c4_oled_lab': ['File:OLED 01.jpg'],
    'c4_oled_panel': ['File:OLED SUBPIXELS.jpg'],
    'c4_phone_macro': ['File:Nokia 8-display pixel pattern PNr°0495.jpg'],
    'c4_xel1': ['File:Sony XEL-1.jpg'],
    'c5_flex': ['File:Flexible display.jpg'],
    'c5_hinge': ['File:PlasticLogic flexible display.jpg'],
    'c5_fold': ['File:Galaxy Fold - 1.jpg'],
    'c5_zflip': ['File:Samsung Galaxy Z Flip - 4.jpg'],
    'c5_microled': ['File:The Wall (Samsung MicroLED display).jpg'],
    'c5_led_macro': ['File:202506 LED電視牆的螢幕壞點 02.jpg'],
    'c5_ar': ['File:Augmented Reality Glasses.jpg'],
})

# ══════════ MỞ ĐẦU ══════════
card('title', 0,
     'Điện thoại của bạn không có chấm nào màu vàng. '
     'Vậy dòng chữ vàng trên kia từ đâu ra? Nó là một trò lừa. '
     'Và để lừa được mắt bạn tinh vi như thế, con người đã phải đâm thủng năm bức tường tưởng như không thể qua: '
     'tốc độ, màu sắc, độ dày, ánh sáng, và hình dạng.',
     title='KHÔNG CÓ\n<span style="color:#ffe600">CHẤM VÀNG</span>\nNÀO?', kicker='MÀN HÌNH BẠN ĐANG XEM',
     sub='Năm bức tường, từ ống đèn đến màn hình gập', era='1897 — 2026', year_pos=1897,
     media=['m0_subpixel', 'm0_crt', 'c2_ct100', 'c3_lc', 'c4_blueled', 'm0_fold'])
docfilm.S[-1]['instant'] = True     # chữ vàng phải thấy được ngay từ khung đầu

# ══════════ BỨC TƯỜNG 1: TỐC ĐỘ ══════════
card('chapter', 1, 'Bức tường thứ nhất. Tốc độ.',
     title='Tốc độ', kicker='BỨC TƯỜNG THỨ NHẤT',
     sub='Làm sao vẽ cả một bức hình trước khi mắt kịp quên', era='1897 — 1927',
     media=['c1_disc', 'c1_braun_tube', 'c1_dissector'], year_pos=1897)

sc(1, 'BỨC TƯỜNG 1 · TỐC ĐỘ', '1926', 'Cái đĩa quay',
   'Truyền hình cơ khí chạy được, nhưng chỉ có ba mươi dòng',
   'Muốn gửi một bức hình qua dây, bạn không gửi cả tấm được. Phải cắt nó thành từng dòng, gửi lần lượt, đủ nhanh để mắt tưởng là liền. '
   'Năm một nghìn chín trăm hai mươi sáu, John Logie Baird làm điều đó bằng một cái đĩa đục lỗ quay tít. Nó chạy thật. '
   'Nhưng cả bức hình chỉ có ba mươi dòng, mỗi giây năm hình: vừa đủ nhận ra một khuôn mặt. '
   'Muốn nét hơn, đĩa phải to hơn và quay nhanh hơn. Kim loại không chiều bạn mãi được.',
   ['Hình cắt thành từng dòng rồi gửi lần lượt',
    'Baird: 30 dòng, 5 hình mỗi giây',
    'Cơ khí chạm trần: không thể nhanh mãi'],
   ['c1_baird', 'c1_disc'], 1926,
   show='Muốn gửi một bức hình qua dây, bạn không gửi cả tấm được. Phải cắt nó thành từng dòng, gửi lần lượt, đủ nhanh để mắt tưởng là liền. '
        'Năm 1926, John Logie Baird làm điều đó bằng một cái đĩa đục lỗ quay tít. Nó chạy thật. '
        'Nhưng cả bức hình chỉ có 30 dòng, mỗi giây 5 hình: vừa đủ nhận ra một khuôn mặt. '
        'Muốn nét hơn, đĩa phải to hơn và quay nhanh hơn. Kim loại không chiều bạn mãi được.')

sc(1, 'BỨC TƯỜNG 1 · TỐC ĐỘ', '1897 → 1927', 'Thứ gần như không trọng lượng',
   'Thay đĩa quay bằng chùm electron',
   'Đột phá là đổi thứ phải chuyển động. Từ năm một nghìn tám trăm chín mươi bảy, Karl Ferdinand Braun đã có một cái ống thủy tinh '
   'bắn ra chùm electron, chỗ nào trúng thì sáng, và lái được nó bằng điện. Electron nhẹ đến mức gần như không có quán tính. '
   'Bẻ nó sang trái, sang phải hàng nghìn lần mỗi giây là chuyện nhỏ. '
   'Một cậu bé nhà nông tên Philo Farnsworth, theo lời kể, nghĩ ra cách quét từng dòng khi nhìn những luống cày. '
   'Ngày bảy tháng chín năm một nghìn chín trăm hai mươi bảy, hệ thống của anh truyền đi một vạch thẳng.',
   ['Braun, 1897: ống tia âm cực',
    'Electron đổi hướng gần như tức thời',
    '7/9/1927: Farnsworth truyền một vạch thẳng'],
   ['c1_braun_tube', 'c1_farnsworth'], 1927,
   show='Đột phá là đổi thứ phải chuyển động. Từ năm 1897, Karl Ferdinand Braun đã có một cái ống thủy tinh '
        'bắn ra chùm electron, chỗ nào trúng thì sáng, và lái được nó bằng điện. Electron nhẹ đến mức gần như không có quán tính. '
        'Bẻ nó sang trái, sang phải hàng nghìn lần mỗi giây là chuyện nhỏ. '
        'Một cậu bé nhà nông tên Philo Farnsworth, theo lời kể, nghĩ ra cách quét từng dòng khi nhìn những luống cày. '
        'Ngày 7/9/1927, hệ thống của anh truyền đi một vạch thẳng.')

sc(1, 'BỨC TƯỜNG 1 · TỐC ĐỘ', 'Sự thật khó tin', 'Mỗi lúc chỉ có một chấm',
   'Cả bức hình ti vi do một điểm sáng chạy rất nhanh vẽ ra',
   'Và đây là điều ít người để ý. Trên chiếc ti vi cũ, chưa bao giờ có một bức hình hoàn chỉnh. '
   'Tại mỗi khoảnh khắc, chùm tia chỉ đang vẽ đúng một chỗ. Theo chuẩn Mỹ sau này, nó chạy hơn mười lăm nghìn dòng mỗi giây. '
   'Lớp phát quang còn sáng thêm một chút, mắt bạn còn lưu lại một chút, và não ghép tất cả thành khuôn mặt, trận bóng, bản tin. '
   'Màn hình đầu tiên đã không cho bạn xem hình. Nó cho bạn tự dựng hình trong đầu.',
   ['Một điểm sáng vẽ lần lượt cả khung hình',
    'Chuẩn Mỹ: hơn 15.000 dòng mỗi giây',
    'Mắt và não ghép thành bức hình'],
   ['m0_crt', 'c1_dissector'], 1941,
   show='Và đây là điều ít người để ý. Trên chiếc ti vi cũ, chưa bao giờ có một bức hình hoàn chỉnh. '
        'Tại mỗi khoảnh khắc, chùm tia chỉ đang vẽ đúng một chỗ. Theo chuẩn Mỹ sau này, nó chạy hơn 15.000 dòng mỗi giây. '
        'Lớp phát quang còn sáng thêm một chút, mắt bạn còn lưu lại một chút, và não ghép tất cả thành khuôn mặt, trận bóng, bản tin. '
        'Màn hình đầu tiên đã không cho bạn xem hình. Nó cho bạn tự dựng hình trong đầu.')

# ══════════ BỨC TƯỜNG 2: MÀU SẮC ══════════
card('chapter', 2, 'Bức tường thứ hai. Màu sắc.',
     title='Màu sắc', kicker='BỨC TƯỜNG THỨ HAI',
     sub='Màu vàng không có thật từ đâu ra', era='1953 — 1960s',
     media=['c2_phosphor', 'c2_ct100', 'c2_mask'], year_pos=1953)

sc(2, 'BỨC TƯỜNG 2 · MÀU SẮC', 'Lời giải', 'Đỏ cộng lục ra vàng',
   'Mắt người chỉ có ba loại tế bào cảm thụ màu',
   'Giờ trả lời câu hỏi đầu phim. Mắt bạn không đo từng màu. Nó chỉ có ba loại tế bào cảm thụ, và não đoán màu từ tỉ lệ giữa chúng. '
   'Ánh sáng vàng thật kích thích cùng lúc loại nhạy với đỏ và loại nhạy với lục. '
   'Vậy cứ thắp một chấm đỏ và một chấm lục thật sát nhau. Hai loại tế bào nhận tín hiệu y hệt, và não tuyên bố: vàng. '
   'Chẳng cần tia vàng nào cả. Chỉ cần ba màu chấm, đỏ, lục, lam, là giả được gần như mọi thứ.',
   ['Mắt có 3 loại tế bào cảm thụ màu',
    'Đỏ + lục sát nhau: não thấy vàng',
    'Ba màu chấm giả được gần như mọi màu'],
   ['m0_subpixel', 'c2_phosphor'], 1953, fx='rgmix')

sc(2, 'BỨC TƯỜNG 2 · MÀU SẮC', '1953', 'Bài toán tưởng vô lý',
   'Phát màu mà hàng triệu ti vi đen trắng vẫn xem được',
   'Biết trò lừa rồi vẫn chưa xong. Lúc đó hàng chục triệu nhà đã có ti vi đen trắng. Phát màu theo kiểu mới thì đống máy ấy thành sắt vụn. '
   'Lời giải được duyệt cuối năm một nghìn chín trăm năm mươi ba cực kỳ khôn: vẫn gửi tín hiệu sáng tối y như cũ, '
   'rồi giấu thông tin màu vào một sóng phụ mà máy cũ gần như không để ý. Máy cũ thấy đen trắng, máy mới thấy màu. '
   'Phần màu còn được gửi mờ hơn phần sáng tối, vì mắt người hầu như không nhận ra.',
   ['Chuẩn màu được duyệt ngày 17/12/1953',
    'Sáng tối gửi như cũ, màu giấu ở sóng phụ',
    'Màu ít chi tiết hơn mà mắt không để ý'],
   ['c2_bwtv', 'c2_ct100'], 1953,
   show='Biết trò lừa rồi vẫn chưa xong. Lúc đó hàng chục triệu nhà đã có ti vi đen trắng. Phát màu theo kiểu mới thì đống máy ấy thành sắt vụn. '
        'Lời giải được duyệt cuối năm 1953 cực kỳ khôn: vẫn gửi tín hiệu sáng tối y như cũ, '
        'rồi giấu thông tin màu vào một sóng phụ mà máy cũ gần như không để ý. Máy cũ thấy đen trắng, máy mới thấy màu. '
        'Phần màu còn được gửi mờ hơn phần sáng tối, vì mắt người hầu như không nhận ra.')

sc(2, 'BỨC TƯỜNG 2 · MÀU SẮC', 'Cái giá', 'Tấm lưới nuốt năng lượng',
   'Mặt nạ chắn giữ đúng màu nhưng chặn phần lớn electron',
   'Trong đèn hình có ba súng bắn, cho ba màu. Để tia đỏ không chạm nhầm chấm lục, người ta đặt sau mặt kính một tấm thép đục lỗ li ti. '
   'Nó dẫn đường rất chuẩn, nhưng khoảng tám mươi phần trăm electron đập vào thép và biến thành nhiệt. '
   'Muốn sáng thì phải bắn mạnh, muốn to thì phải làm ống sâu và kính dày. '
   'Một chiếc ti vi đèn hình bốn mươi inch của Sony nặng một trăm ba mươi tám ký. Cái ống đã tới giới hạn. Phải bỏ nó.',
   ['Khoảng 80% electron bị tấm lưới chặn',
    'Sony 40 inch đèn hình nặng 138 kg',
    'Muốn to hơn, mỏng hơn: phải bỏ ống'],
   ['c2_mask', 'c2_bigcrt'], 1960,
   show='Trong đèn hình có ba súng bắn, cho ba màu. Để tia đỏ không chạm nhầm chấm lục, người ta đặt sau mặt kính một tấm thép đục lỗ li ti. '
        'Nó dẫn đường rất chuẩn, nhưng khoảng 80 phần trăm electron đập vào thép và biến thành nhiệt. '
        'Muốn sáng thì phải bắn mạnh, muốn to thì phải làm ống sâu và kính dày. '
        'Một chiếc ti vi đèn hình 40 inch của Sony nặng 138 kg. Cái ống đã tới giới hạn. Phải bỏ nó.')

# ══════════ BỨC TƯỜNG 3: ĐỘ DÀY ══════════
card('chapter', 3, 'Bức tường thứ ba. Độ dày.',
     title='Độ dày', kicker='BỨC TƯỜNG THỨ BA',
     sub='Thôi tạo ra ánh sáng, chuyển sang chặn nó lại', era='1888 — 1970s',
     media=['c3_lc', 'c3_polarizer', 'c3_seiko'], year_pos=1888)

sc(3, 'BỨC TƯỜNG 3 · ĐỘ DÀY', '1888 → 1968', 'Chất lỏng chảy hai lần',
   'Từ một hiện tượng lạ đến màn hình tinh thể lỏng đầu tiên',
   'Chìa khóa nằm trong ngăn kéo suốt tám mươi năm. Năm một nghìn tám trăm tám mươi tám, nhà thực vật học Friedrich Reinitzer '
   'đun một hợp chất của cholesterol và thấy nó chảy hai lần: lần đầu ra chất lỏng đục, nóng thêm mới trong. '
   'Thứ đục đó chảy như nước nhưng phân tử vẫn xếp hàng như tinh thể. Gọi là tinh thể lỏng. '
   'Năm một nghìn chín trăm sáu mươi tám, hãng RCA dùng điện bắt nó đổi hàng, và công bố màn hình tinh thể lỏng đầu tiên.',
   ['1888: đục ở 145,5°C, trong ở 178,5°C',
    'Chảy như lỏng, xếp hàng như tinh thể',
    '1968: RCA công bố màn LCD đầu tiên'],
   ['c3_reinitzer', 'c3_lc'], 1968,
   show='Chìa khóa nằm trong ngăn kéo suốt 80 năm. Năm 1888, nhà thực vật học Friedrich Reinitzer '
        'đun một hợp chất của cholesterol và thấy nó chảy hai lần: lần đầu ra chất lỏng đục, nóng thêm mới trong. '
        'Thứ đục đó chảy như nước nhưng phân tử vẫn xếp hàng như tinh thể. Gọi là tinh thể lỏng. '
        'Năm 1968, hãng RCA dùng điện bắt nó đổi hàng, và công bố màn hình tinh thể lỏng đầu tiên.')

sc(3, 'BỨC TƯỜNG 3 · ĐỘ DÀY', '1971', 'Cầu thang xoắn',
   'Schadt và Helfrich: hiệu ứng tinh thể lỏng xoắn',
   'Nhưng đột phá thật sự đến sau đó vài năm. Hãy đặt hai tấm lọc phân cực vuông góc nhau: ánh sáng bị chặn gần như hoàn toàn. '
   'Kẹp vào giữa một lớp tinh thể lỏng xoắn chín mươi độ như cầu thang, ánh sáng sẽ leo theo cầu thang đó, xoay mình, và lọt qua. '
   'Cấp một điện áp nhỏ, cầu thang duỗi thẳng, ánh sáng lại bị chặn. '
   'Martin Schadt và Wolfgang Helfrich công bố hiệu ứng này năm một nghìn chín trăm bảy mươi mốt. '
   'Một cánh cửa ánh sáng không có bánh răng nào, tốn điện cực ít.',
   ['Hai tấm lọc vuông góc: tối',
    'Tinh thể xoắn 90°: sáng lọt qua',
    'Có điện thì duỗi thẳng: tối lại'],
   ['c3_polarizer', 'c3_seiko'], 1971,
   show='Nhưng đột phá thật sự đến sau đó vài năm. Hãy đặt hai tấm lọc phân cực vuông góc nhau: ánh sáng bị chặn gần như hoàn toàn. '
        'Kẹp vào giữa một lớp tinh thể lỏng xoắn 90 độ như cầu thang, ánh sáng sẽ leo theo cầu thang đó, xoay mình, và lọt qua. '
        'Cấp một điện áp nhỏ, cầu thang duỗi thẳng, ánh sáng lại bị chặn. '
        'Martin Schadt và Wolfgang Helfrich công bố hiệu ứng này năm 1971. '
        'Một cánh cửa ánh sáng không có bánh răng nào, tốn điện cực ít.')

sc(3, 'BỨC TƯỜNG 3 · ĐỘ DÀY', 'Đầu thập niên 1970', 'Sáu triệu công tắc',
   'Ma trận chủ động: mỗi điểm một bóng bán dẫn',
   'Một cái đồng hồ chỉ cần vài chục cánh cửa. Một màn Full H D cần hơn sáu triệu. Nối dây chung theo hàng và cột thì điện rò sang hàng xóm, hình nhòe. '
   'Lời giải của nhóm Peter Brody ở Westinghouse: đặt ngay sau mỗi điểm một bóng bán dẫn màng mỏng làm công tắc riêng. '
   'Công tắc mở, nạp điện, rồi đóng lại, điểm ảnh giữ nguyên trạng thái cho tới lượt sau. '
   'Đó là ba chữ T F T trong bảng thông số điện thoại. Trên màn LCD là hàng triệu bóng bán dẫn mà bạn nhìn xuyên qua mỗi ngày.',
   ['Full HD: hơn 6 triệu điểm màu',
    'Mỗi điểm một công tắc, giữ điện tới lượt sau',
    'TFT = bóng bán dẫn màng mỏng'],
   ['c3_tft', 'c3_panel'], 1973,
   show='Một cái đồng hồ chỉ cần vài chục cánh cửa. Một màn Full HD cần hơn 6 triệu. Nối dây chung theo hàng và cột thì điện rò sang hàng xóm, hình nhòe. '
        'Lời giải của nhóm Peter Brody ở Westinghouse: đặt ngay sau mỗi điểm một bóng bán dẫn màng mỏng làm công tắc riêng. '
        'Công tắc mở, nạp điện, rồi đóng lại, điểm ảnh giữ nguyên trạng thái cho tới lượt sau. '
        'Đó là ba chữ TFT trong bảng thông số điện thoại. Trên màn LCD là hàng triệu bóng bán dẫn mà bạn nhìn xuyên qua mỗi ngày.')

# ══════════ BỨC TƯỜNG 4: ÁNH SÁNG ══════════
card('chapter', 4, 'Bức tường thứ tư. Ánh sáng.',
     title='Ánh sáng', kicker='BỨC TƯỜNG THỨ TƯ',
     sub='Vứt đi chín phần mười ánh sáng, rồi tìm cách khác', era='1986 — 2007',
     media=['c4_backlight', 'c4_blueled', 'c4_oled_lab'], year_pos=1986)

sc(4, 'BỨC TƯỜNG 4 · ÁNH SÁNG', 'Nghịch lý', 'Chín phần mười bị vứt đi',
   'Tấm lọc phân cực và lọc màu chặn gần hết đèn nền',
   'Cửa chớp thì phải có đèn phía sau. Và đây là chỗ đau. Tấm lọc phân cực nuốt ít nhất một nửa ánh sáng. '
   'Lớp lọc màu nuốt tiếp khoảng hai phần ba phần còn lại. Dây dẫn và công tắc che thêm một ít. '
   'Theo nhiều tài liệu kỹ thuật, chỉ khoảng một phần mười ánh sáng đèn nền, có khi ít hơn, tới được mắt bạn. '
   'Phần còn lại thành nhiệt trong máy, còn pin thì cạn. Muốn đỡ phí, trước hết cái đèn phải thật tiết kiệm. Mà đèn đó còn thiếu một màu.',
   ['Lọc phân cực: mất ít nhất một nửa',
    'Lọc màu: mất thêm khoảng hai phần ba',
    'Chỉ khoảng 5–10% ánh sáng tới mắt'],
   ['c4_backlight', 'c3_panel'], 1986,
   show='Cửa chớp thì phải có đèn phía sau. Và đây là chỗ đau. Tấm lọc phân cực nuốt ít nhất một nửa ánh sáng. '
        'Lớp lọc màu nuốt tiếp khoảng hai phần ba phần còn lại. Dây dẫn và công tắc che thêm một ít. '
        'Theo nhiều tài liệu kỹ thuật, chỉ khoảng một phần mười ánh sáng đèn nền, có khi ít hơn, tới được mắt bạn. '
        'Phần còn lại thành nhiệt trong máy, còn pin thì cạn. Muốn đỡ phí, trước hết cái đèn phải thật tiết kiệm. Mà đèn đó còn thiếu một màu.')

sc(4, 'BỨC TƯỜNG 4 · ÁNH SÁNG', '1986 — 1992', 'Màu xanh lam bất trị',
   'Giải Nobel cho thứ mà nhiều phòng thí nghiệm đã bó tay',
   'Đèn LED đỏ và lục đã có từ lâu. Thiếu xanh lam thì không ghép được ánh sáng trắng, và nhiều phòng thí nghiệm thử mãi không xong. '
   'Vấn đề là nuôi cho được tinh thể gali nitrua sạch lỗi. Năm một nghìn chín trăm tám mươi sáu, Akasaki và Amano làm được, '
   'bằng cách lót một lớp nhôm nitrua bên dưới. Rồi họ tình cờ nhận ra vật liệu sáng hơn hẳn sau khi soi dưới kính hiển vi điện tử. '
   'Đến năm một nghìn chín trăm chín mươi hai, đèn xanh lam rực sáng. Cùng với Nakamura, họ nhận giải Nobel.',
   ['1986: nuôi được tinh thể GaN chất lượng cao',
    '1992: đèn LED xanh lam sáng mạnh',
    'Nobel 2014: Akasaki, Amano, Nakamura'],
   ['c4_blueled', 'c4_akasaki'], 1992,
   show='Đèn LED đỏ và lục đã có từ lâu. Thiếu xanh lam thì không ghép được ánh sáng trắng, và nhiều phòng thí nghiệm thử mãi không xong. '
        'Vấn đề là nuôi cho được tinh thể gali nitrua sạch lỗi. Năm 1986, Akasaki và Amano làm được, '
        'bằng cách lót một lớp nhôm nitrua bên dưới. Rồi họ tình cờ nhận ra vật liệu sáng hơn hẳn sau khi soi dưới kính hiển vi điện tử. '
        'Đến năm 1992, đèn xanh lam rực sáng. Cùng với Nakamura, họ nhận giải Nobel.')

sc(4, 'BỨC TƯỜNG 4 · ÁNH SÁNG', '1987', 'Bỏ luôn cái đèn',
   'OLED: hai lớp chất hữu cơ siêu mỏng tự phát sáng',
   'Trong lúc đó, ở hãng Kodak, Ching Tang và Steven Van Slyke đi một hướng táo bạo hơn: sao phải chặn ánh sáng, khi có thể chỉ tạo ra đúng chỗ cần? '
   'Họ xếp hai lớp chất hữu cơ, mỗi lớp mỏng cỡ một phần nghìn sợi tóc. Điện tích từ hai phía đi vào, gặp nhau ở mặt tiếp giáp, và phát sáng. '
   'Chưa tới mười vôn. Đó là OLED. Điểm ảnh nào cần sáng thì sáng. Cần màu đen thì tắt hẳn. Không đèn nền, không cửa chớp.',
   ['Hai lớp hữu cơ dày khoảng 60–75 nm',
    'Phát sáng ở điện áp dưới 10 V',
    'Màu đen = tắt hẳn điểm ảnh'],
   ['c4_oled_lab', 'c4_oled_panel'], 1987,
   show='Trong lúc đó, ở hãng Kodak, Ching Tang và Steven Van Slyke đi một hướng táo bạo hơn: sao phải chặn ánh sáng, khi có thể chỉ tạo ra đúng chỗ cần? '
        'Họ xếp hai lớp chất hữu cơ, mỗi lớp mỏng cỡ một phần nghìn sợi tóc. Điện tích từ hai phía đi vào, gặp nhau ở mặt tiếp giáp, và phát sáng. '
        'Chưa tới 10 vôn. Đó là OLED. Điểm ảnh nào cần sáng thì sáng. Cần màu đen thì tắt hẳn. Không đèn nền, không cửa chớp.')

sc(4, 'BỨC TƯỜNG 4 · ÁNH SÁNG', '2007', 'Gót chân màu lam',
   'Chất phát màu lam thường xuống sức nhanh hơn đỏ và lục',
   'Lại là màu lam gây chuyện. Chất hữu cơ phát màu lam thường xuống sức nhanh hơn đỏ và lục. Một mẹo của kỹ sư là làm chấm lam to ra, '
   'để nó không phải gắng sức. Soi kính lúp lên nhiều điện thoại, bạn sẽ thấy ba loại chấm không hề giống nhau, chấm lục thì đông gấp đôi. '
   'Phải mất hai mươi năm, OLED mới lên được cỡ ti vi: năm hai nghìn không trăm linh bảy, Sony bán chiếc XEL một, chỉ mười một inch. '
   'Nhỏ, nhưng mỏng đến mức người ta bắt đầu hỏi: thế thì uốn được không?',
   ['Chấm lam thường được làm to hơn',
    'Kiểu PenTile: chấm lục nhiều gấp đôi',
    '2007: Sony XEL-1, ti vi OLED 11 inch'],
   ['c4_phone_macro', 'c4_xel1'], 2007,
   show='Lại là màu lam gây chuyện. Chất hữu cơ phát màu lam thường xuống sức nhanh hơn đỏ và lục. Một mẹo của kỹ sư là làm chấm lam to ra, '
        'để nó không phải gắng sức. Soi kính lúp lên nhiều điện thoại, bạn sẽ thấy ba loại chấm không hề giống nhau, chấm lục thì đông gấp đôi. '
        'Phải mất 20 năm, OLED mới lên được cỡ ti vi: năm 2007, Sony bán chiếc XEL-1, chỉ 11 inch. '
        'Nhỏ, nhưng mỏng đến mức người ta bắt đầu hỏi: thế thì uốn được không?')

# ══════════ BỨC TƯỜNG 5: HÌNH DẠNG ══════════
card('chapter', 5, 'Bức tường cuối cùng. Hình dạng.',
     title='Hình dạng', kicker='BỨC TƯỜNG THỨ NĂM',
     sub='Gập một thứ đầy mạch điện mà không làm nó gãy', era='2018 — nay',
     media=['c5_flex', 'c5_fold', 'c5_microled'], year_pos=2018)

sc(5, 'BỨC TƯỜNG 5 · HÌNH DẠNG', 'Nguyên lý', 'Lớp không bị kéo, không bị nén',
   'Đặt mạch điện đúng vào mặt trung hòa',
   'Hãy bẻ cong một cục tẩy. Mặt ngoài bị kéo giãn, mặt trong bị ép lại. Nhưng ở giữa có một lớp gần như chẳng chịu gì cả. '
   'Dân kỹ thuật gọi nó là mặt trung hòa. Đó là chỗ giấu những thứ mong manh nhất. '
   'Người ta thay đế kính bằng một màng nhựa dẻo, xếp các lớp thật mỏng, rồi tính độ dày từng lớp để mạch điện nằm gần vùng yên tĩnh đó. '
   'Cuối năm hai nghìn không trăm mười tám, công ty Royole ở Thâm Quyến mở bán FlexPai, điện thoại gập đầu tiên.',
   ['Ngoài bị kéo, trong bị nén, giữa yên',
    'Mạch điện đặt gần mặt trung hòa',
    '2018: Royole FlexPai mở bán'],
   ['c5_flex', 'c5_hinge'], 2018,
   show='Hãy bẻ cong một cục tẩy. Mặt ngoài bị kéo giãn, mặt trong bị ép lại. Nhưng ở giữa có một lớp gần như chẳng chịu gì cả. '
        'Dân kỹ thuật gọi nó là mặt trung hòa. Đó là chỗ giấu những thứ mong manh nhất. '
        'Người ta thay đế kính bằng một màng nhựa dẻo, xếp các lớp thật mỏng, rồi tính độ dày từng lớp để mạch điện nằm gần vùng yên tĩnh đó. '
        'Cuối năm 2018, công ty Royole ở Thâm Quyến mở bán FlexPai, điện thoại gập đầu tiên.')

sc(5, 'BỨC TƯỜNG 5 · HÌNH DẠNG', '2019 — 2020', 'Vỡ trận, rồi kính biết uốn',
   'Galaxy Fold hỏng trước ngày bán; năm sau có kính siêu mỏng',
   'Lý thuyết đẹp, đời thực thì phũ. Tháng tư năm hai nghìn không trăm mười chín, nhiều máy Galaxy Fold gửi cho nhà báo hỏng màn chỉ sau ít ngày. '
   'Có người bóc một lớp tưởng là miếng dán, hóa ra đó là một phần của màn hình. Samsung hoãn bán tới tháng chín. '
   'Rồi đầu năm hai nghìn không trăm hai mươi, họ làm được điều nghe rất ngược đời: kính gập được. '
   'Bí quyết là mỏng. Chỉ khoảng ba mươi mi-crô-mét, kính uốn như một tờ phim. Dù vậy mặt trên vẫn mềm và dễ xước.',
   ['4/2019: máy dùng thử hỏng, phải hoãn bán',
    '2020: kính siêu mỏng khoảng 30 µm',
    'Gập được, nhưng mặt vẫn dễ xước'],
   ['c5_fold', 'c5_zflip'], 2020,
   show='Lý thuyết đẹp, đời thực thì phũ. Tháng 4/2019, nhiều máy Galaxy Fold gửi cho nhà báo hỏng màn chỉ sau ít ngày. '
        'Có người bóc một lớp tưởng là miếng dán, hóa ra đó là một phần của màn hình. Samsung hoãn bán tới tháng 9. '
        'Rồi đầu năm 2020, họ làm được điều nghe rất ngược đời: kính gập được. '
        'Bí quyết là mỏng. Chỉ khoảng 30 µm, kính uốn như một tờ phim. Dù vậy mặt trên vẫn mềm và dễ xước.')

sc(5, 'BỨC TƯỜNG 5 · HÌNH DẠNG', 'Đang diễn ra', 'Hai mươi lăm triệu bóng đèn',
   'Micro LED: bài toán gắp và đặt',
   'Còn một giấc mơ nữa: mỗi chấm màu là một đèn LED bé xíu, rất sáng và bền. Gọi là micro LED. Nghe hoàn hảo, cho tới khi bạn đếm. '
   'Một màn bốn K cần khoảng hai mươi lăm triệu bóng như thế, phải gắp và đặt đúng chỗ. '
   'Kể cả làm đúng tới chín mươi chín phẩy chín chín chín phần trăm, vẫn còn hơn hai trăm bóng lỗi, và một chấm chết là nhìn thấy được. '
   'Samsung đã trưng bày mẫu một trăm bốn mươi sáu inch từ năm hai nghìn không trăm mười tám. Giá thì vẫn ngoài tầm hầu hết gia đình.',
   ['Màn 4K cần khoảng 25 triệu đèn LED',
    'Đúng 99,999% vẫn còn hơn 200 lỗi',
    '2018: Samsung trưng bày mẫu 146 inch'],
   ['c5_microled', 'c5_led_macro'], 2024,
   show='Còn một giấc mơ nữa: mỗi chấm màu là một đèn LED bé xíu, rất sáng và bền. Gọi là micro LED. Nghe hoàn hảo, cho tới khi bạn đếm. '
        'Một màn 4K cần khoảng 25 triệu bóng như thế, phải gắp và đặt đúng chỗ. '
        'Kể cả làm đúng tới 99,999 phần trăm, vẫn còn hơn 200 bóng lỗi, và một chấm chết là nhìn thấy được. '
        'Samsung đã trưng bày mẫu 146 inch từ năm 2018. Giá thì vẫn ngoài tầm hầu hết gia đình.')

sc(5, 'BỨC TƯỜNG 5 · HÌNH DẠNG', 'Phía trước', 'Bức tường nào tiếp theo',
   'Cái đã có, cái còn đang hoàn thiện, cái mới là dự đoán',
   'Cần phân biệt cho rõ. Điện thoại gập: mua được hôm nay. '
   'Còn chuyện bỏ hẳn tấm màn, hình hiện thẳng trước mắt cho mọi người dùng cả ngày, thì vẫn là dự đoán. '
   'Hơn một trăm năm, năm bức tường đã đổ. Thế mà màu vàng bạn thấy hôm nay vẫn là trò lừa cũ: một chấm đỏ đứng cạnh một chấm lục. '
   'Theo bạn, bức tường tiếp theo bị phá sẽ là gì: giá tiền, độ bền, hay chính tấm màn hình?',
   ['Đã có: điện thoại gập',
    'Đang hoàn thiện: micro LED',
    'Mới là dự đoán: bỏ hẳn tấm màn'],
   ['c5_fold', 'c5_ar'], 2026,
   show='Cần phân biệt cho rõ. Điện thoại gập: mua được hôm nay. '
        'Còn chuyện bỏ hẳn tấm màn, hình hiện thẳng trước mắt cho mọi người dùng cả ngày, thì vẫn là dự đoán. '
        'Hơn một trăm năm, năm bức tường đã đổ. Thế mà màu vàng bạn thấy hôm nay vẫn là trò lừa cũ: một chấm đỏ đứng cạnh một chấm lục. '
        'Theo bạn, bức tường tiếp theo bị phá sẽ là gì: giá tiền, độ bền, hay chính tấm màn hình?')

# ══════════ KẾT ══════════
outro('Nếu bạn có câu trả lời cho câu hỏi đó, hãy viết xuống phần bình luận. '
      'Hẹn gặp lại ở tập tiếp theo về lịch sử công nghệ.',
      title='Bạn nghĩ sao?',
      sub='Bức tường tiếp theo: giá, độ bền, hay chính tấm màn hình?',
      media=['m0_subpixel', 'c5_fold'])

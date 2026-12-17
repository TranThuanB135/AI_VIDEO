# -*- coding: utf-8 -*-
"""
Kịch bản "Một bể cá làm Wi-Fi yếu đi" (Wi-Fi và Bluetooth). CHỜ CHỦ DUYỆT.
Dàn ý: dan-y.md. Tiêu đề đổi theo đề xuất chủ chọn ngày 13/12/2026.
Trục phim: một dải sóng bị coi là chỗ ồn ào, ai muốn dùng cũng được, rốt cuộc gánh cả nhà bạn.
Mười giai đoạn: bốn về Wi-Fi, ba về Bluetooth, đồ quanh người và khóa, ba về tương lai.
Nguồn từng dữ kiện: research.md.
Ảnh: tên file Commons đã soát bằng mắt ngày 13/12/2026.

Quy ước trong file này: {cách đọc|cách hiện} — vế trái cho giọng đọc, vế phải cho phụ đề.
"""
import re

import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='MỘT BỂ CÁ LÀM WI-FI YẾU ĐI',
    sub='Wi-Fi và Bluetooth',
    slug='be-ca-wi-fi',
    era=(1940, 2030),
    marks=[1947, 1971, 1997, 2017, 2025],
    brand='Dealy',
    site='dealy.com.vn',
    logo='dealy-logo.svg',
)


def hai(text):
    return (re.sub(r'\{([^|{}]*)\|[^{}]*\}', r'\1', text),
            re.sub(r'\{[^|{}]*\|([^{}]*)\}', r'\1', text))


def canh(ch, chlabel, year, name, note, text, facts, anh, year_pos):
    say, show = hai(text)
    sc(ch, chlabel, year, name, note, say, facts, anh, year_pos, show=show)


def chuong(ch, doc, title, kicker, sub, era, anh, year_pos):
    card('chapter', ch, doc, title=title, kicker=kicker, sub=sub, era=era, media=anh, year_pos=year_pos)


media({
    'm0_tank': ['File:Goldfish in fish tank.jpg'],
    'm0_router': ['File:Home Gateway and Wi-Fi Router.jpg'],
    'm0_micro': ['File:California Kitchen Microwave Oven.jpg'],
    'c1_tank': ['File:Fish tank,madurai.jpg'],
    'c1_water': ['File:Water-3D-balls-A.png'],
    'c1_door': ['File:전자레인지 01 01 2.jpg'],
    'c1_candle': ['File:Candle light projected through a glass orb.jpg'],
    'c2_atlantic': ['File:Ss manhattan 1931 united states line.png'],
    'c2_diathermy': ["File:Nagelschmidt's diathermy apparatus. Wellcome M0014868.jpg"],
    'c2_register': ['File:Bicentennial Cash Register.jpg'],
    'c2_wavelan': ['File:Orinoco silver pc card.jpg'],
    'c3_echo': ['File:Empty apartment room with extension cord.jpg'],
    'c3_dish': ['File:Parkes Radio Telescope (CSIRO).jpg'],
    'c3_westerbork': ['File:Westerbork Synthese Radio Telescoop.JPG'],
    'c3_csiro': ['File:Dwingeloo Radio telescoop 2022.jpg'],
    'c4_meeting': ['File:A Conversation of Virtuosis...at the Kings Arms by Gawen Hamilton.jpg'],
    'c4_hawaii': ['File:Hawaje-NoRedLine.jpg'],
    'c4_aloha': ['File:Holmes Hall Manoa ALOHAnet IEEE Milestone.jpg'],
    'c4_devices': ['File:Aerial view of woman using computer laptop and a smartphone on wooden table (40640189245).jpg'],
    'c5_stone': ['File:Jelling stone.jpg'],
    'c5_logo': ['File:Bluetooth Logo on mouse (backlit).jpg'],
    'c5_headset': ['File:ActiveSound wireless earbuds by Hykker (POJM200483).jpg'],
    'c5_phone': ['File:Sony Ericsson Bluetooth Headset HBH-PV705 (2220451715).jpg'],
    'c5_lamarr': ['File:Hedy lamarr - 1940.jpg'],
    'c5_patent': ['File:Patent Case File No. 2,292,387, Secret Communication System, Inventors Hedy Kiesler Markey and George Antheil - DPLA - 128f022cfd9421aa10de72958a7edf90 (page 42).jpg'],
    'c6_airtag': ['File:Apple AirTags einrichten.jpg'],
    'c6_keys': ['File:Apple AirTag (51334123725).jpg'],
    'c6_crowd': ['File:DSC 6225 Crowd capturing the night sky with smartphones lights and bokeh glowing in the background.jpg'],
    'c7_lock': ['File:Squire Old English Padlock and Latch.jpg'],
    'c7_hacker': ['File:Arch Linux system update via pacman on an Acer laptop.jpg'],
    'c7_router': ['File:Adsl connections.jpg'],
    'c8_room': ['File:Living room in apartment of Condomínio do Edifício Zaher, Le Blond, Rio de Janeiro, Brazil.jpg'],
    'c8_cafe': ['File:Laptop, phone and coffee - geograph.org.uk - 8303798.jpg'],
    'c8_kit': ['File:Karlsruhe KIT Kollegiengebäude Maschinenbau II LAZ 2025-02-06.jpg'],
    'c9_led': ['File:2010s IKEA 3 5W E14 2700K LED light bulb made in China.jpg'],
    'c9_lamp': ['File:US Navy 020623-N-5329L-007 Signalman 2nd Class Eric Palmer signals the U.S. Navy mine hunter coastal ship USS Raven (MHC 61.jpg'],
    'c10_warehouse': ['File:European Distribution Center Well Stocked, Prepared for COVID-19 (6143414).jpg'],
    'c10_walmart': ['File:Walmart store exterior 5266815680.jpg'],
    'c10_tag': ['File:IC Inlay of Standard Ticket Transit Card.jpg'],
})

# ══════════ MỞ ĐẦU ══════════
say, show = hai(
    'Đặt một bể cá giữa cục phát Wi-Fi và chỗ bạn ngồi, mạng nhà bạn có thể yếu hẳn đi. '
    'Thủ phạm là nước. Cũng chính dải sóng ấy đang chạy trong chiếc lò vi sóng ngoài bếp. '
    'Vậy sao nó hâm được cơm mà không hâm bạn? '
    'Và vì sao một dải sóng từng bị coi là chỗ ồn ào lại gánh cả mạng nhà bạn?')
card('title', 0, say, title='MỘT BỂ CÁ\n<span style="color:#ffe600">LÀM WI-FI YẾU ĐI</span>',
     kicker='WI-FI VÀ BLUETOOTH', sub='Chuyện một dải sóng dùng chung', era='1947 — ?',
     media=['m0_tank', 'm0_router', 'm0_micro'], year_pos=1947, show=show)
docfilm.S[-1]['instant'] = True

# ══════════ GIAI ĐOẠN 1 ══════════
C1 = 'GIAI ĐOẠN 1 · SÓNG VÀ NƯỚC'
chuong(1, 'Giai đoạn một. Vì sao nước cản được sóng?', 'Vì sao nước cản được sóng?', 'GIAI ĐOẠN MỘT',
       'Từ bể cá đến lò vi sóng', 'NGUYÊN LÝ', ['c1_tank', 'c1_door'], 1947)

canh(1, C1, 'HÔM NAY', 'Một bức tường nước', 'Kính trong suốt, sóng vẫn hụt hơi',
     'Bể cá trong veo, mắt nhìn xuyên qua được. Sóng Wi-Fi thì khác. '
     'Phân tử nước có hai đầu mang điện lệch nhau, nên bị sóng kéo xoay qua xoay lại liên tục. '
     'Sức của sóng tiêu vào đó và biến thành một chút nhiệt. '
     'Cùng loại sóng ấy, trong lò vi sóng, chỉ lọt vào thức ăn chừng một phân. '
     'Mà cơ thể người phần lớn cũng là nước. Cơ quan viễn thông Anh khuyên đặt cục phát tránh xa bể cá.',
     ['Phân tử nước bị sóng kéo xoay',
      'Sức sóng biến thành nhiệt',
      'Nên đặt cục phát xa bể cá'],
     ['c1_tank', 'c1_water'], 1947)

canh(1, C1, '0,1 W', 'Sao không hâm bạn?', 'Khác nhau ở công suất và cái hộp',
     'Vậy lò vi sóng hơn gì? Nhiều người nghĩ nó dùng đúng tần số làm nước cộng hưởng. Không hề có tần số thần kỳ nào. '
     'Khác nhau là sức mạnh. Ở châu Âu, Wi-Fi dải này chỉ được phát tối đa {không phẩy một|0,1} oát, '
     'còn lò vi sóng gia đình nấu bằng {sáu trăm đến một nghìn hai trăm|600–1.200} oát. '
     'Lò lại nhốt sóng trong hộp kim loại. Lưới trên cửa có lỗ nhỏ hơn bước sóng nhiều, '
     'ánh sáng lọt ra còn sóng thì không. Ngọn nến và bếp ga đều là lửa, nhưng một thứ không nấu nổi nồi cơm.',
     ['Wi-Fi ở châu Âu: tối đa 0,1 W',
      'Lò vi sóng: 600–1.200 W',
      'Hộp kim loại nhốt sóng lại'],
     ['c1_door', 'c1_candle'], 1947)

# ══════════ GIAI ĐOẠN 2 ══════════
C2 = 'GIAI ĐOẠN 2 · DẢI SÓNG ỒN ÀO'
chuong(2, 'Giai đoạn hai. Một dải sóng quý, sao lại cho dùng không?', 'Sóng quý, sao cho dùng không?',
       'GIAI ĐOẠN HAI', 'Vì một cái lò trên tàu vượt biển', '1947 — 1999', ['c2_atlantic', 'c2_register'], 1947)

canh(2, C2, '1947', 'Chỗ để gây nhiễu', 'Hội nghị vô tuyến quốc tế',
     'Năm {một nghìn chín trăm bốn mươi bảy|1947}, các nước họp để chia sóng vô tuyến. '
     'Đại biểu Mỹ xin dành tần số quanh {hai nghìn bốn trăm năm mươi|2.450} mê ga héc. '
     'Biên bản ghi lý do: đã có một máy trị liệu bằng nhiệt, và một cái lò điện tử, '
     'mà sau này có thể lắp trên tàu thủy và máy bay vượt đại dương. '
     'Thế là dải này được để cho máy móc công nghiệp, khoa học và y tế. '
     'Ai muốn liên lạc ở đó thì phải tự chịu nhiễu. Nói cách khác, đây là khu đất ồn mà ít người muốn ở.',
     ['1947: phân chia dải sóng quốc tế',
      'Dành cho lò nấu và máy trị liệu',
      'Liên lạc ở đây phải tự chịu nhiễu'],
     ['c2_atlantic', 'c2_diathermy'], 1947)

canh(2, C2, '1985 → 1999', 'Từ máy tính tiền', 'Khu đất ồn hóa đất vàng',
     'Chính vì ít ai tranh, năm {một nghìn chín trăm tám mươi lăm|1985} Mỹ cho phép dùng dải ấy để truyền tin '
     'mà không cần xin giấy phép riêng. Năm {một nghìn chín trăm tám mươi bảy|1987}, một phòng thí nghiệm của hãng NCR ở Hà Lan '
     'thử một tiền thân của Wi-Fi. Năm sau họ đem dùng cho máy tính tiền. '
     'Còn cái tên Wi-Fi không phải do kỹ sư đặt. Một công ty chuyên đặt tên thương hiệu đưa ra mười cái tên, '
     'và người ta chọn nó, nghe na ná chữ Hi-Fi của dàn âm thanh.',
     ['1985: dùng không cần giấy phép',
      '1988: dùng cho máy tính tiền',
      'Tên Wi-Fi chọn từ 10 đề xuất'],
     ['c2_register', 'c2_wavelan'], 1987)

# ══════════ GIAI ĐOẠN 3 ══════════
C3 = 'GIAI ĐOẠN 3 · TIẾNG VỌNG'
chuong(3, 'Giai đoạn ba. Sóng dội tường tứ tung, sao đọc ra được?', 'Sóng dội tứ tung, sao đọc được?',
       'GIAI ĐOẠN BA', 'Lời giải đến từ người ngắm trời', '1970 — 1996', ['c3_echo', 'c3_dish'], 1990)

canh(3, C3, 'TRONG NHÀ', 'Căn phòng vang', 'Phát to hơn không cứu được',
     'Trong nhà, sóng đập vào tường, vào tủ, rồi dội về. Máy của bạn nhận cùng một lời nhiều lần, '
     'lần đến sớm, lần đến muộn, đè lên nhau. Phát to hơn là xong chăng? Không, vì tiếng vọng cũng to theo. '
     'Cách gỡ giống như nói trong phòng vang: đọc chậm lại thì nghe rõ. '
     'Nhưng chậm thì tốn thời gian, nên người ta chia dữ liệu thành nhiều luồng chậm, chạy song song trên những tần số sát nhau, '
     'rồi thêm mã để lỡ mất vài mẩu vẫn dựng lại được.',
     ['Tiếng vọng làm tín hiệu đè nhau',
      'Chia thành nhiều luồng chậm',
      'Thêm mã sửa lỗi'],
     ['c3_echo', 'c4_devices'], 1990)

canh(3, C3, '1990s', 'Người ngắm trời', 'Nhóm của John O’Sullivan',
     'Một lời giải cho bài toán ấy đến từ giới thiên văn vô tuyến ở Úc. '
     'Kỹ sư John O’Sullivan từng làm việc ở Hà Lan và cùng đồng nghiệp viết một bài về cách làm nét ảnh bầu trời chụp bằng sóng vô tuyến. '
     'Ông cũng từng tham gia thí nghiệm dò tìm hố đen phát nổ. '
     'Đầu thập niên chín mươi, ông dẫn một nhóm ở cơ quan khoa học quốc gia Úc, dùng kỹ thuật có họ hàng với cách làm nét ấy để gỡ tiếng vọng. '
     'Bằng sáng chế này về sau mang lại cho họ hơn bốn trăm triệu đô la Úc, phần lớn sau những vụ kiện đòi bản quyền.',
     ['Gốc từ toán của thiên văn vô tuyến',
      'Được cấp bằng sáng chế năm 1996',
      'Thu hơn 400 triệu đô la Úc'],
     ['c3_westerbork', 'c3_csiro'], 1996)

# ══════════ GIAI ĐOẠN 4 ══════════
C4 = 'GIAI ĐOẠN 4 · CHUNG MỘT ĐƯỜNG'
chuong(4, 'Giai đoạn bốn. Cả nhà cùng dùng, sao không loạn?', 'Cả nhà cùng dùng, sao không loạn?',
       'GIAI ĐOẠN BỐN', 'Một cuộc họp không có chủ tọa', '1971 — nay', ['c4_meeting', 'c4_hawaii'], 1971)

canh(4, C4, 'HÔM NAY', 'Nghe trước, nói sau', 'Các máy phải chia lượt với nhau',
     'Bạn tưởng mỗi máy có một đường riêng? Thường thì không. Trên cùng một kênh, điện thoại, tivi, máy tính '
     'phải thay phiên nhau. Trước khi phát, mỗi máy nghe xem có ai đang nói không. '
     'Có thì chờ thêm một khoảng ngẫu nhiên. Gửi xong mà không thấy bên kia báo đã nhận, thì coi như đụng nhau và gửi lại. '
     'Y như một cuộc họp đông người không có chủ tọa. Đời Wi-Fi mới đã chia khéo hơn cho vài máy nói cùng lúc, nhưng vẫn phải giành lượt. Càng đông, thời gian chờ nhau càng nhiều, '
     'nên tối cả nhà lên mạng là thấy chậm.',
     ['Nghe trước khi phát',
      'Đụng nhau thì chờ rồi gửi lại',
      'Càng đông máy càng phải chờ'],
     ['c4_meeting', 'c4_devices'], 2020)

canh(4, C4, '1971', 'Tổ tiên ở Hawaii', 'Mạng ALOHA',
     'Phép lịch sự này có tổ tiên ở Hawaii. Năm {một nghìn chín trăm bảy mươi mốt|1971}, đại học Hawaii cần nối '
     'máy trạm trên các đảo với máy tính trung tâm, và dùng sóng vô tuyến. Cách của họ liều hơn: '
     'cứ gửi, không thấy hồi đáp thì chờ một lúc ngẫu nhiên rồi gửi lại. Mạng ấy tên là ALOHA, cũng là lời chào ở đảo. '
     'Người đi sau thêm vào một bước nghe trước khi nói. '
     'Còn mẹo cho bạn: dải năm ghi ga héc có nhiều kênh hơn, đỡ chen, nhưng tường chặn nó mạnh hơn.',
     ['1971: mạng ALOHA ở Hawaii',
      'Không hồi đáp thì gửi lại',
      '5 GHz: rộng hơn, xuyên tường kém hơn'],
     ['c4_hawaii', 'c4_aloha'], 1971)

# ══════════ GIAI ĐOẠN 5 ══════════
C5 = 'GIAI ĐOẠN 5 · RĂNG XANH'
chuong(5, 'Giai đoạn năm. Một ông vua Viking làm gì trong điện thoại bạn?', 'Vua Viking làm gì trong máy bạn?',
       'GIAI ĐOẠN NĂM', 'Một cái tên tạm không bao giờ được thay', '1942 — nay', ['c5_stone', 'c5_headset'], 1997)

canh(5, C5, '1997', 'Cái tên tạm', 'Vua Harald “Răng Xanh”',
     'Bluetooth nghĩa đen là răng xanh, biệt danh của Harald, vua Đan Mạch thế kỷ thứ mười, '
     'người gom các bộ tộc về một nước. Một kỹ sư Intel tên Jim Kardach nghe kể chuyện Viking, '
     'rồi đề nghị lấy tên ấy làm mật danh cho công nghệ nối các máy lại với nhau. '
     'Nó chỉ là tên tạm. Tên chính thức định là PAN hoặc RadioWire. Nhưng PAN thì trùng khắp nơi, '
     'còn RadioWire chưa kịp tra xong nhãn hiệu. Logo bạn thấy hôm nay là hai chữ cái cổ của ông vua ghép lại.',
     ['Biệt danh vua Harald, thế kỷ 10',
      'Ban đầu chỉ là mật danh',
      'Logo: hai chữ rune ghép lại'],
     ['c5_stone', 'c5_logo'], 1997)

canh(5, C5, '1.600 LẦN/GIÂY', 'Né nhau bằng cách nhảy', 'Cùng dải sóng với Wi-Fi và lò vi sóng',
     'Tai nghe của bạn cũng sống ở khu đất ồn đó. Nó sống sót bằng cách không đứng yên. '
     'Dải sóng được chia thành {bảy mươi chín|79} kênh hẹp, và kết nối thường đổi kênh '
     '{một nghìn sáu trăm|1.600} lần mỗi giây. Kênh nào đông quá thì bỏ qua. '
     'Nhiễu có đụng, cũng chỉ đụng một thoáng. '
     'Nó lại phát rất khẽ, loại phổ biến chỉ {hai phẩy năm|2,5} phần nghìn oát, đủ đi chừng mười mét. '
     'Giống người đi giữa đám đông, lách liên tục và chỉ nói thì thầm.',
     ['79 kênh hẹp',
      'Đổi kênh 1.600 lần mỗi giây',
      'Công suất phổ biến: 2,5 mW'],
     ['c5_headset', 'c5_phone'], 2000)

canh(5, C5, '1942', 'Bằng sáng chế của minh tinh', 'Hedy Lamarr và George Antheil',
     'Ý tưởng nhảy tần đã được nhắc từ đầu thế kỷ hai mươi. Nhưng một bản đáng nhớ là của diễn viên Hollywood Hedy Lamarr '
     'và nhạc sĩ George Antheil. Thời chiến, họ nghĩ cách để đối phương không phá được sóng điều khiển của hải quân: '
     'hai đầu cùng nhảy qua {tám mươi tám|88} tần số, theo cuộn giấy đục lỗ như của đàn piano tự chơi. '
     'Bằng được cấp năm {một nghìn chín trăm bốn mươi hai|1942}. Hải quân gạt đi. '
     'Công nghệ kiểu đó mãi đến năm {một nghìn chín trăm sáu mươi hai|1962} mới được dùng, khi bằng đã hết hạn.',
     ['1942: cấp bằng sáng chế',
      '88 tần số, điều khiển bằng cuộn giấy',
      'Được dùng khi bằng đã hết hạn'],
     ['c5_lamarr', 'c5_patent'], 1942)

# ══════════ GIAI ĐOẠN 6 ══════════
C6 = 'GIAI ĐOẠN 6 · CHÙM CHÌA KHÓA'
chuong(6, 'Giai đoạn sáu. Thẻ không có định vị, sao tìm được chìa khóa?', 'Không có GPS, sao tìm được đồ?',
       'GIAI ĐOẠN SÁU', 'Một tỷ người lạ tìm hộ bạn', '2021', ['c6_airtag', 'c6_crowd'], 2021)

canh(6, C6, '2021', 'Người lạ tìm giúp', 'Thẻ định vị của Apple',
     'Cái thẻ tròn móc vào chìa khóa, nhiều người tưởng bên trong có định vị vệ tinh. Không có. '
     'Nó chỉ làm một việc: khẽ gọi bằng Bluetooth. Điện thoại của người lạ đi ngang nghe thấy, '
     'lặng lẽ báo vị trí lên mạng, ẩn danh. Người lạ không hề biết, còn bạn thấy chìa khóa hiện trên bản đồ. '
     'Đầu năm {hai nghìn không trăm hai mươi mốt|2021}, mạng tìm đồ ấy được ước tính gồm khoảng một tỷ thiết bị. '
     'Sức mạnh không nằm trong cái thẻ, mà ở đám đông quanh nó.',
     ['Thẻ chỉ phát Bluetooth',
      'Máy người lạ báo hộ, ẩn danh',
      'Khoảng 1 tỷ thiết bị (2021)'],
     ['c6_airtag', 'c6_crowd'], 2021)

canh(6, C6, 'MẶT TRÁI', 'Khi thẻ đi theo bạn', 'Công cụ tìm đồ bị dùng để theo dõi',
     'Tìm được chìa khóa thì cũng tìm được người. Đã có những người phát hiện thẻ lạ bị nhét trong xe, trong túi của mình. '
     'Vì thế điện thoại iPhone sẽ nhắc nếu một chiếc thẻ không phải của bạn cứ đi theo bạn quá lâu. '
     'Thẻ xa chủ từ tám đến hai mươi bốn giờ cũng tự kêu. Lớp bảo vệ này chưa kín: '
     'có người tháo loa để thẻ im. Nên nếu máy báo có thẻ lạ đi theo, đừng bấm bỏ qua.',
     ['iPhone nhắc khi có thẻ lạ đi theo',
      'Xa chủ 8–24 giờ thì tự kêu',
      'Được báo thì đừng bỏ qua'],
     ['c6_keys', 'c6_airtag'], 2022)

# ══════════ GIAI ĐOẠN 7 ══════════
C7 = 'GIAI ĐOẠN 7 · Ổ KHÓA'
chuong(7, 'Giai đoạn bảy. Mật khẩu thật dài là yên tâm chưa?', 'Mật khẩu dài là yên tâm chưa?',
       'GIAI ĐOẠN BẢY', 'Hai lần ổ khóa bị phát hiện hở', '1997 — 2018', ['c7_lock', 'c7_router'], 2001)

canh(7, C7, '2001', 'Khóa đời đầu', 'Chuẩn khóa WEP',
     'Sóng bay qua tường, hàng xóm cũng nghe được, nên phải khóa. Khóa đời đầu ra mắt cùng Wi-Fi năm '
     '{một nghìn chín trăm chín mươi bảy|1997}. Bốn năm sau, ba nhà mật mã học công bố chỗ hổng: '
     'chỉ cần ngồi nghe đủ nhiều gói tin là tính ngược ra chìa. Khi mạng đang bận, có lúc chỉ mất khoảng một phút. '
     'Công cụ phá khóa tự động xuất hiện ngay sau đó. Đổi mật khẩu khác cũng vô ích, vì hỏng ở chính cách khóa.',
     ['1997: khóa WEP ra mắt',
      '2001: công bố lỗ hổng',
      'Có khi phá trong khoảng 1 phút'],
     ['c7_lock', 'c7_hacker'], 2001)

canh(7, C7, '2017', 'Lỗ ngay trong bản vẽ', 'Lỗ hổng KRACK',
     'Người ta thay bằng khóa mới, tên {đúp liu pi ây hai|WPA2}, và tin nó suốt hơn mười năm. Năm '
     '{hai nghìn không trăm mười bảy|2017}, nhà nghiên cứu ở Bỉ chỉ ra một chỗ hở nằm ngay trong chuẩn. '
     'Không phải hãng nào làm sai, mà làm càng đúng chuẩn càng dễ dính. Kẻ tấn công đứng trong tầm sóng '
     'có thể đọc dữ liệu mà chẳng cần biết mật khẩu, nên mật khẩu dài cũng không cứu được. '
     'Cứu được là bản cập nhật, cho cả điện thoại, máy tính lẫn cục phát. Máy bạn cập nhật lần cuối khi nào?',
     ['Lỗ hổng nằm trong chuẩn WPA2',
      'Mật khẩu dài không cứu được',
      'Cập nhật thiết bị mới vá được'],
     ['c7_router', 'c7_hacker'], 2017)

# ══════════ GIAI ĐOẠN 8 ══════════
C8 = 'GIAI ĐOẠN 8 · SÓNG BIẾT NHÌN'
chuong(8, 'Giai đoạn tám. Wi-Fi có nhìn thấy người được không?', 'Wi-Fi có nhìn thấy người không?',
       'GIAI ĐOẠN TÁM · TƯƠNG LAI', 'Tiếng vọng bỗng thành có ích', '2025 →', ['c8_room', 'c8_cafe'], 2025)

canh(8, C8, '2025', 'Tiếng vọng biết kể chuyện', 'Đã có chuẩn chính thức',
     'Nhớ tiếng vọng ở giai đoạn ba chứ? Thứ từng phải gỡ bỏ, nay được đem ra đọc. '
     'Bạn đi ngang phòng, thậm chí chỉ thở, sóng dội cũng đổi đi một chút. '
     'Máy đo những thay đổi ấy là biết có người chuyển động, không cần máy quay. '
     'Tháng năm năm {hai nghìn không trăm hai mươi lăm|2025}, một chuẩn bổ sung cho việc cảm nhận bằng Wi-Fi được ban hành. '
     'Có chuẩn rồi thì các hãng mới làm ra thiết bị hiểu được nhau. Đèn tự bật, nhà tự biết có ai, là những việc nó nhắm tới.',
     ['Người cử động, sóng dội đổi theo',
      '5/2025: có chuẩn 802.11bf',
      'Không cần máy quay'],
     ['c8_room', 'c3_echo'], 2025)

canh(8, C8, '197 NGƯỜI', 'Nhận ra cả bạn', 'Thử nghiệm ở viện KIT, Đức',
     'Đi xa hơn một bước: không chỉ biết có người, mà biết là ai. Năm {hai nghìn không trăm hai mươi lăm|2025}, '
     'nhóm nghiên cứu ở viện công nghệ Karlsruhe, Đức, thử trên {một trăm chín mươi bảy|197} người và nhận ra từng người '
     'gần như chính xác tuyệt đối. Người đi qua không cần mang điện thoại. Thiết bị chỉ là Wi-Fi thông thường. '
     'Đây là kết quả trong phòng thí nghiệm, chưa có nghĩa đang có ai dùng nó để theo dõi bạn. '
     'Nhưng chính nhóm nghiên cứu đã đề nghị chuẩn mới phải có lớp bảo vệ riêng tư.',
     ['Thử trên 197 người',
      'Không cần mang điện thoại',
      'Mới là kết quả nghiên cứu'],
     ['c8_cafe', 'c8_kit'], 2025)

# ══════════ GIAI ĐOẠN 9 ══════════
C9 = 'GIAI ĐOẠN 9 · MẠNG BẰNG ÁNH SÁNG'
chuong(9, 'Giai đoạn chín. Bóng đèn phát mạng được không?', 'Bóng đèn phát mạng được không?',
       'GIAI ĐOẠN CHÍN · TƯƠNG LAI', 'Khi sóng vô tuyến quá chật', '2023 →', ['c9_led', 'c9_lamp'], 2023)

canh(9, C9, '2023', 'Đèn nhấp nháy', 'Công nghệ Li-Fi',
     'Tàu biển từng đánh đèn để nhắn nhau. Li-Fi làm đúng việc đó, nhưng chớp nhanh tới mức mắt bạn chỉ thấy đèn sáng đều. '
     'Ánh sáng không xuyên tường, nên mỗi phòng cần một đèn phát. Nghe như điểm yếu. '
     'Nhưng cũng nhờ vậy, người ở phòng bên khó nghe lén, và nó không làm nhiễu thiết bị vô tuyến. '
     'Tháng bảy năm {hai nghìn không trăm hai mươi ba|2023}, nó có chuẩn riêng. Có chuẩn chưa phải là phổ biến: '
     'phần lớn chúng ta vẫn chưa từng dùng.',
     ['Đèn chớp nhanh hơn mắt nhận ra',
      'Không xuyên tường: khó nghe lén',
      '7/2023: có chuẩn riêng'],
     ['c9_led', 'c9_lamp'], 2023)

# ══════════ GIAI ĐOẠN 10 ══════════
C10 = 'GIAI ĐOẠN 10 · KHÔNG CẦN PIN'
chuong(10, 'Giai đoạn mười. Đồ vật không có pin lên mạng được không?', 'Không pin, sao lên mạng?',
       'GIAI ĐOẠN MƯỜI · TƯƠNG LAI', 'Sống bằng sóng thừa quanh mình', '2025 →', ['c10_warehouse', 'c10_tag'], 2025)

canh(10, C10, '2025', 'Ăn sóng để sống', 'Nhãn không pin',
     'Có loại nhãn mỏng như miếng dán, không có pin. Nó gom năng lượng từ chính sóng vô tuyến quanh nó, '
     'đủ để thỉnh thoảng báo bằng Bluetooth rằng tôi đang ở đâu, nóng hay lạnh. '
     'Tháng mười năm {hai nghìn không trăm hai mươi lăm|2025}, chuỗi siêu thị Walmart công bố triển khai lớn loại này '
     'cho các kiện hàng trong kho, với mục tiêu chín mươi triệu nhãn trong năm {hai nghìn không trăm hai mươi sáu|2026}. Đó là mục tiêu công bố, chưa phải con số đã làm xong. '
     'Nếu thành, thùng sữa sẽ tự khai nó đã nằm ngoài tủ lạnh bao lâu.',
     ['Gom năng lượng từ sóng vô tuyến',
      'Walmart công bố triển khai 10/2025',
      'Mục tiêu công bố: 90 triệu nhãn'],
     ['c10_tag', 'c10_walmart'], 2025)

canh(10, C10, '2028', 'Wi-Fi đời thứ tám', 'Ổn định trước, tốc độ sau',
     'Còn Wi-Fi thì sao? Mỗi đời trước thường khoe nhanh hơn. Đời thứ tám, dự kiến hoàn tất năm '
     '{hai nghìn không trăm hai mươi tám|2028}, đặt một mục tiêu khác: đáng tin hơn. '
     'Nghĩa là bớt trễ, bớt khựng khi đông máy, và đỡ đứt khi bạn đi từ cục phát này sang cục phát khác. '
     'Sau bao năm chạy đua tốc độ, thứ được quan tâm lại là chuyện người dùng bực nhất: '
     'đang gọi video thì đứng hình.',
     ['Wi-Fi 8: dự kiến xong năm 2028',
      'Ưu tiên độ ổn định',
      'Đỡ đứt khi đi giữa các cục phát'],
     ['c4_devices', 'm0_router'], 2028)

# ══════════ CHỐT ══════════
canh(10, 'CẦN PHÂN BIỆT', 'TỪ NAY', 'Cái gì có thật', 'Đừng trộn ba loại vào nhau',
     'Cần tách bạch. Đã có thật: chuẩn cảm nhận bằng Wi-Fi, chuẩn mạng bằng ánh sáng. '
     'Đang thử: nhận ra từng người bằng sóng, mới ở phòng thí nghiệm. '
     'Đang triển khai dở: nhãn không pin trong kho hàng. Còn đời Wi-Fi thứ tám mới đang soạn. '
     'Cái chưa xong thì có thể trễ, có thể đổi. Điều khá chắc là dải sóng quanh bạn sẽ còn đông hơn, '
     'và nó sẽ biết về bạn nhiều hơn là chỉ chở giúp bạn vài đoạn phim.',
     ['Đã có: chuẩn cảm nhận, chuẩn Li-Fi',
      'Đang thử: nhận ra người',
      'Chưa xong: nhãn không pin, Wi-Fi 8'],
     ['c8_room', 'c9_led'], 2030)

canh(10, 'CẦN PHÂN BIỆT', 'MỘT DẢI SÓNG', 'Khu đất ồn năm nào', 'Từ cái lò đến cả ngôi nhà',
     'Một dải sóng từng để cho cái lò nấu, nay chở tai nghe, chùm chìa khóa và cả ngôi nhà bạn. '
     'Nó đi được xa hay không, đôi khi chỉ vì một bể cá đặt nhầm chỗ. '
     'Nếu dải sóng này im lặng một ngày, thứ gì trong nhà bạn ngừng trước?',
     ['Một dải sóng dùng chung',
      'Cả ngôi nhà dựa vào nó',
      'Nhà bạn thiếu gì trước?'],
     ['m0_micro', 'm0_tank'], 2030)

outro('Bạn đang đặt cục phát Wi-Fi ở đâu, và cạnh nó có gì? Hãy kể ở phần bình luận.',
      title='Bạn nghĩ sao?', sub='Dải sóng này im một ngày, nhà bạn ngừng gì trước?',
      media=['m0_router', 'm0_tank'])

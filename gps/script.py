# -*- coding: utf-8 -*-
"""
Kịch bản "Bốn bầu trời trên đầu bạn" (GPS, GLONASS, BeiDou, Galileo).
Dàn ý bản 2 chủ duyệt 12/12/2026, bản khoảng 13 phút.
Trục phim: bốn bên, bốn nỗi sợ khác nhau, cùng một cách làm là đọc giờ từ trên cao.
Mười giai đoạn: hai về nguyên lý, bốn về bốn hệ, một về hôm nay, ba về tương lai.
Nguồn từng dữ kiện: research.md.
Ảnh: media() đang là từ khóa tìm, sẽ ghim tên file sau khi soát bằng mắt.

Quy ước trong file này: {cách đọc|cách hiện} — vế trái cho giọng đọc, vế phải cho phụ đề.
"""
import re

import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='BỐN BẦU TRỜI TRÊN ĐẦU BẠN',
    sub='GPS và ba đối thủ',
    slug='bon-bau-troi',
    era=(1955, 2030),
    marks=[1957, 1983, 2000, 2014, 2025],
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
    'm0_earth': ['File:The Earth seen from Apollo 17.jpg'],
    'm0_sat': ['File:GPS Satellite NASA art-iif.jpg'],
    'm0_phone': ['File:Smartphone with navigation map app.jpg'],
    'c1_phone': ['File:Girl Holding a Smartphone.jpg'],
    'c1_lightning': ['File:Lightning 14.07.2009 20-42-33.JPG'],
    'c1_constellation': ['File:GPS-IIR.jpg'],
    'c1_clock': ['File:NIST-F2 cesium fountain atomic clock.jpg'],
    'c2_einstein': ['File:Einstein 1921 by F Schmutzer - restoration.jpg'],
    'c2_clockroom': ['File:US Naval Observatory Master Clock.jpg'],
    'c2_crowd': ['File:Jamaa el Fna (7346063132).jpg'],
    'c2_antenna': ['File:Gps-receiver-GT750-top.jpg'],
    'c3_sputnik': ['File:Replica of Sputnik 1, World Museum Liverpool (1).JPG'],
    'c3_apl': ['File:Hallicrafters S-38E.jpg'],
    'c3_transit': ['File:Transit 5-A.jpg'],
    'c3_sub': ['File:Polaris missile first submerged launch.png'],
    'c3_west': ['File:181206-F-DT527-087.jpg'],
    'c3_kal': ['File:Korean Air Lines Boeing 747-2B5B HL7458 (33490077925).jpg'],
    'c3_reagan': ['File:Official Portrait of President Reagan 1981.jpg'],
    'c3_gulf': ['File:Operation Desert Storm - Newly arrived Marines.jpg'],
    'c3_slgr': ['File:A Marine moves out with his unit during Operation Desert Shield - DPLA - 154ce45cd62449ed643712cfd8877576.jpg'],
    'c3_burst': ['File:Able nuclear test at Bikini atoll 1946.jpg'],
    'c3_gpssat': ['File:Navstar-2F.jpg'],
    'c4_glonass': ['File:Russian Navigation Spacecraft Glonass K1 at CeBIT.jpg'],
    'c4_proton': ['File:Soyuz 2.1b GLONASS-K2 13L launch 01.jpg'],
    'c4_station': ['File:ЦКС Дубна ГПКС -3.jpg'],
    'c5_ship': ['File:MSC HARMONY III (container ship, 2006) in Port Koper (SIKOP, 2024).jpg'],
    'c5_beidou': ['File:Beidou satellite mockup at FING UNLP 01.jpg'],
    'c5_launch': ['File:The Launch of Long March 3B Rocket.jpg'],
    'c5_galileo_sign': ['File:Belgique - Bruxelles - Schuman - Berlaymont - 01.jpg'],
    'c5_huawei': ['File:HUAWEI Mate 50 and HUAWEI FreeBuds 5.jpg'],
    'c5_mountain': ['File:Valley of Flowers National Park 27.JPG'],
    'c6_galileo': ['File:GalileoSatModel.jpg'],
    'c6_soyuz': ['File:Galileo launch on Soyuz, 21 Oct 2011 (6266227357).jpg'],
    'c6_control': ["File:Main Control Room at ESA's Space Operations Centre ESA11252261.jpeg"],
    'c7_bank': ['File:New York Stock Exchange trading floor on Wall Street, New York, New York LCCN2011634218.tif'],
    'c7_grid': ['File:DSC04737 APG Leoben Substation, Leoben-Donawitz, 2026-04.jpg'],
    'c7_tractor': ['File:John Deere 8295 R with StarFire receiver.jpg'],
    'c7_aurora': ['File:Continued Strong Solar Flare Activity- May 10-11, 2024 (SVS14589 - SDO X1pt5 Flare 1145UT May 11 2024 171-193-131).jpg'],
    'c7_cors': ['File:Swiss GPS reference station SARG (Sargans) (6135699347).jpg'],
    'c8_jammer': ["File:2ABCT's Electronic Warfare equipment (6208945).jpg"],
    'c8_ships': ['File:Container ship Reecon Whale on Black Sea near Constanța Romania.jpg'],
    'c8_bridge': ['File:Conti Peridot bridge.jpg'],
    'c9_sextant': ['File:Compass rose detail from 1748 Bowen Mariner’s Compass and Armillary Sphere - Geographicus - CircleofWinds-bowen-1747 (cropped).jpg'],
    'c9_boeing': ['File:Braunschweig Airport Private Wings Beechcraft 1900D D-COCA (DSC07660).jpg'],
    'c9_quantum': ['File:Cold atoms experiment 03.JPG'],
    'c9_magmap': ['File:Magnetic Anomaly Map of the World.jpg'],
    'c10_blueghost': ['File:Blue Ghost M1 in fairing.jpg'],
    'c10_earthrise': ['File:NASA-Apollo8-Dec24-Earthrise.jpg'],
    'c10_antenna': ['File:GPS Block IIIA.jpg'],
    'c10_artemis': ['File:Lunanet, an astronaut using a tablet on the moon.png'],
})

# ══════════ MỞ ĐẦU ══════════
say, show = hai(
    'Ngay lúc này, vệ tinh của Mỹ, Nga, Trung Quốc và châu Âu đang bay trên đầu bạn. '
    'Không cái nào biết bạn đang ở đâu. Vậy mà chiếc điện thoại thì biết. '
    'Bốn bên, mỗi bên tự dựng một bầu trời riêng, vì một nỗi sợ riêng. '
    'Và một trong bốn bầu trời ấy còn cho phép điện thoại nhắn tin ngược lên.')
card('title', 0, say, title='BỐN BẦU TRỜI\n<span style="color:#ffe600">TRÊN ĐẦU BẠN</span>',
     kicker='GPS VÀ BA ĐỐI THỦ', sub='Vì sao bốn cường quốc đều phải có hệ riêng?', era='1957 — ?',
     media=['m0_phone', 'm0_sat', 'm0_earth'], year_pos=1957, show=show)
docfilm.S[-1]['instant'] = True

# ══════════ GIAI ĐOẠN 1 ══════════
C1 = 'GIAI ĐOẠN 1 · AI NHÌN AI?'
chuong(1, 'Giai đoạn một. Vệ tinh có nhìn thấy bạn không?', 'Vệ tinh có nhìn thấy bạn không?', 'GIAI ĐOẠN MỘT',
       'Một phép tính diễn ra ngay trong túi bạn', 'NGUYÊN LÝ', ['c1_phone', 'c1_constellation'], 2000)

canh(1, C1, 'HÔM NAY', 'Nó không hề nhìn bạn', 'Để định vị, máy chỉ cần nghe',
     'Nhiều người nghĩ chấm xanh trên bản đồ có được là nhờ vệ tinh đang dõi theo mình. Ngược lại hẳn. '
     'Muốn biết mình ở đâu bằng GPS, máy của bạn không cần gửi đi một chữ nào. '
     'Vệ tinh chỉ làm một việc, suốt ngày đêm: đọc to vị trí của nó và giờ hiện tại. '
     'Máy nghe, xem câu ấy đi mất bao lâu, rồi nhân với tốc độ ánh sáng. '
     'Giống như thấy tia chớp, đếm giây chờ tiếng sấm, là biết sét đánh xa chừng nào.',
     ['Máy chỉ nghe, không cần gửi gì',
      'Vệ tinh phát vị trí và giờ của nó',
      'Thời gian đi × tốc độ ánh sáng'],
     ['c1_phone', 'c1_lightning'], 2000)

canh(1, C1, '1 µs = 300 m', 'Một phần triệu giây', 'Vì sao cần tới bốn vệ tinh',
     'Khó ở chỗ ánh sáng nhanh khủng khiếp. Đếm lệch một phần triệu giây thôi, khoảng cách đã sai {ba trăm mét|300 m}. '
     'Vệ tinh mang đồng hồ nguyên tử, còn điện thoại chỉ có đồng hồ rẻ tiền. '
     'Cách gỡ rất khéo: nghe thêm một vệ tinh nữa. Ba quả để tìm ra chỗ đứng, '
     'quả thứ tư để tìm ra đồng hồ trong máy đang sai bao nhiêu. '
     'Hãy nhớ: để định vị, vệ tinh không cần nghe bạn. Nhưng có một ngoại lệ, lát nữa sẽ tới.',
     ['Lệch 1 phần triệu giây là sai 300 m',
      'Đồng hồ điện thoại không đủ chính xác',
      'Vệ tinh thứ tư dùng để sửa giờ máy'],
     ['c1_constellation', 'c1_clock'], 2000)

# ══════════ GIAI ĐOẠN 2 ══════════
C2 = 'GIAI ĐOẠN 2 · HAI KẺ THÙ'
chuong(2, 'Giai đoạn hai. Đồng hồ nguyên tử, sao phải cho chạy sai?', 'Sao phải cho đồng hồ chạy sai?',
       'GIAI ĐOẠN HAI', 'Einstein nằm trong điện thoại của bạn', 'NGUYÊN LÝ', ['c2_einstein', 'c1_clock'], 2000)

canh(2, C2, 'TRƯỚC KHI PHÓNG', 'Chỉnh cho chạy chậm', 'Thuyết tương đối thành một con số',
     'Đã cần đồng hồ đúng đến thế, thì cứ làm thật đúng là xong? Không. '
     'Người ta cố ý chỉnh cho nó chạy chậm đi ngay từ dưới đất. '
     'Vì lên quỹ đạo, xa Trái Đất, trọng lực yếu hơn, thời gian trên vệ tinh trôi nhanh hơn. '
     'Tốc độ bay thì kéo ngược lại một ít. Tính cả hai, mỗi ngày đồng hồ trên đó vẫn chạy nhanh '
     'hơn {ba mươi tám|38} phần triệu giây. Thuyết tương đối của Einstein, ở đây, '
     'là một con số phải cài vào máy trước khi phóng.',
     ['Trọng lực yếu: đồng hồ chạy nhanh',
      'Tổng cộng nhanh 38,6 µs mỗi ngày',
      'Được chỉnh chậm trước khi phóng'],
     ['c2_einstein', 'c2_clockroom'], 2000)

canh(2, C2, 'MẶT ĐẤT', 'Tiếng thì thầm', 'Sóng yếu hơn cả tiếng ồn',
     'Khó thứ hai còn lạ hơn. Vệ tinh bay cao hơn {hai mươi nghìn|20.000} cây số. '
     'Đến tay bạn, sóng của nó yếu hơn cả tiếng ồn điện từ xung quanh. Vậy sao nghe được? '
     'Mỗi vệ tinh có một chuỗi mã riêng. Máy biết trước chuỗi ấy, trượt đi trượt lại cho tới khi khớp, '
     'và tiếng thì thầm bỗng nổi lên. Như nghe ra ai đó gọi đúng tên mình giữa quán đông. '
     'Còn bộ lịch của cả chùm vệ tinh thì mất {mười hai phút rưỡi|12,5 phút} mới phát hết, '
     'nên điện thoại thường xin qua mạng cho nhanh.',
     ['Sóng tới đất yếu hơn nhiễu nền',
      'Mỗi vệ tinh một chuỗi mã riêng',
      'Trọn bộ lịch: 12,5 phút'],
     ['c2_crowd', 'c2_antenna'], 2000)

# ══════════ GIAI ĐOẠN 3: MỸ ══════════
C3 = 'GIAI ĐOẠN 3 · MỸ'
chuong(3, 'Giai đoạn ba. Nước Mỹ. Sao quân đội phải tự gỡ cái khóa của mình?', 'Sao quân đội tự gỡ khóa của mình?',
       'GIAI ĐOẠN BA · MỸ', 'Bắt đầu từ một tiếng bíp của đối thủ', '1957 — 2000', ['c3_sputnik', 'c3_gulf'], 1957)

canh(3, C3, '1957', 'Tiếng bíp từ Liên Xô', 'Một lần bay qua là đủ',
     'Ý tưởng này không bắt đầu từ một kế hoạch của Mỹ, mà từ một tiếng bíp của Liên Xô. '
     'Tháng mười năm {một nghìn chín trăm năm mươi bảy|1957}, vệ tinh Sputnik bay lên. '
     'Hai nhà vật lý Mỹ, Guier và Weiffenbach, ngồi nghe tín hiệu của nó. '
     'Tần số tiếng bíp cao lên khi nó lại gần, thấp xuống khi nó đi xa, như tiếng còi xe cứu thương chạy ngang. '
     'Chỉ từ độ đổi giọng đó, trong một lần bay qua, họ suy ra được quỹ đạo của vệ tinh.',
     ['4/10/1957: Sputnik 1 bay lên',
      'Tần số đổi khi vệ tinh lại gần, ra xa',
      'Một lần bay qua: suy ra quỹ đạo'],
     ['c3_sputnik', 'c3_apl'], 1957)

canh(3, C3, '1958 → 1960', 'Lật ngược bài toán', 'Tổ tiên của GPS',
     'Rồi lãnh đạo phòng thí nghiệm, Frank McClure, đề nghị làm ngược lại. '
     'Biết chỗ đứng mà tìm ra được quỹ đạo, thì biết quỹ đạo phải tìm ra được chỗ đứng. '
     'Hải quân Mỹ đang rất cần điều đó: tàu ngầm mang tên lửa Polaris muốn bắn trúng thì phải biết mình ở đâu. '
     'Hệ Transit ra đời, thử thành công năm {một nghìn chín trăm sáu mươi|1960}. '
     'Về sau, muốn định vị chính xác còn phải biết Trái Đất méo ra sao, '
     'và nhà toán học Gladys West đã góp phần tính hình dạng ấy trên máy tính.',
     ['McClure: hãy làm ngược lại',
      'Tàu ngầm cần biết mình ở đâu',
      'Transit thử thành công năm 1960'],
     ['c3_transit', 'c3_sub', 'c3_west'], 1960)

canh(3, C3, '1983', 'Chuyến bay không bao giờ tới', 'Cho dân dùng, nhưng làm lệch',
     'GPS là của quân đội. Vậy sao bạn được dùng? Tháng chín năm {một nghìn chín trăm tám mươi ba|1983}, '
     'chuyến bay {không không bảy|007} của hãng Hàn Quốc Korean Air bay lạc vào không phận Liên Xô và bị bắn rơi. '
     '{Hai trăm sáu mươi chín|269} người thiệt mạng. Nước Mỹ tuyên bố GPS sẽ được mở cho dân dùng. '
     'Nhưng không cho trọn vẹn: tín hiệu dân sự bị cố tình làm sai, lệch tới hàng chục, cả trăm mét. '
     'Đủ để khỏi lạc giữa biển, mà đối phương khó tận dụng để ngắm bắn.',
     ['1983: KAL007 bị bắn, 269 người chết',
      'Mỹ tuyên bố sẽ mở GPS cho dân dùng',
      'Tín hiệu dân sự bị cố ý làm lệch'],
     ['c3_kal', 'c3_reagan'], 1983)

canh(3, C3, '1991 → 2000', 'Cái khóa vướng chân chủ', 'Lính Mỹ tự mua máy dân sự',
     'Rồi cái khóa ấy quay lại làm khó chính chủ nhân. Chiến tranh vùng Vịnh nổ ra, máy GPS quân sự không đủ phát. '
     'Nhiều lính Mỹ và gia đình họ tự đi mua máy dân sự. '
     'Mà những chiếc máy ấy đang bị làm lệch bởi chính quân đội Mỹ. '
     'Thế là quân đội phải tắt khóa trong suốt cuộc chiến. '
     'Còn tắt hẳn thì đến ngày mùng một tháng năm năm {hai nghìn|2000}. '
     'Từ hôm đó, chấm trên bản đồ của cả thế giới chính xác lên hẳn.',
     ['Thiếu máy quân sự, lính tự mua máy',
      'Phải tắt khóa trong suốt chiến tranh',
      'Tắt hẳn từ ngày 1/5/2000'],
     ['c3_gulf', 'c3_slgr'], 2000)

canh(3, C3, 'HÔM NAY', 'Người lính gác đi kèm', 'Đầu dò vụ nổ hạt nhân',
     'Còn một điều ít ai ngờ về những vệ tinh đang dẫn bạn đi ăn trưa. Trên đó không chỉ có đồng hồ. '
     'Vệ tinh GPS còn mang cảm biến ánh sáng, tia X và xung điện từ, '
     'để phát hiện các vụ nổ hạt nhân. Cùng một quả vệ tinh, một mặt đọc giờ cho bản đồ của bạn, '
     'mặt kia canh chừng cả hành tinh. '
     'Nước Mỹ đã có bầu trời của mình. Và bên kia Chiến tranh Lạnh cũng đang dựng một bầu trời khác.',
     ['Cảm biến ánh sáng và tia X',
      'Cảm biến xung điện từ',
      'Để phát hiện các vụ nổ hạt nhân'],
     ['c3_gpssat', 'c3_burst'], 2020)

# ══════════ GIAI ĐOẠN 4: NGA ══════════
C4 = 'GIAI ĐOẠN 4 · NGA'
chuong(4, 'Giai đoạn bốn. Nước Nga. Cả một bầu trời có thể cùng nói sai không?', 'Cả bầu trời cùng nói sai được không?',
       'GIAI ĐOẠN BỐN · NGA', 'Một hệ từng chết đi rồi sống lại', '1976 — 2014', ['c4_glonass', 'c4_proton'], 2011)

canh(4, C4, '1976 → 2011', 'Chết đi rồi dựng lại', 'Hệ GLONASS',
     'Liên Xô khởi công hệ của mình, tên là GLONASS, từ năm {một nghìn chín trăm bảy mươi sáu|1976}. '
     'Phóng mãi tới năm {một nghìn chín trăm chín mươi lăm|1995} thì đủ chùm. '
     'Nhưng chỉ vài năm sau, cuối thập niên đó, năng lực của nó tụt dốc. '
     'Sang năm {hai nghìn không trăm lẻ một|2001}, nước Nga coi việc cứu nó là ưu tiên quốc gia. '
     'Có năm, riêng hệ này ngốn một phần ba ngân sách của cơ quan vũ trụ. '
     'Đến tháng mười năm {hai nghìn không trăm mười một|2011}, chùm {hai mươi tư|24} vệ tinh mới đầy đủ trở lại.',
     ['Khởi công 1976, đủ chùm 1995',
      '2010: ngốn 1/3 ngân sách vũ trụ Nga',
      '10/2011: đủ 24 vệ tinh trở lại'],
     ['c4_glonass', 'c4_proton'], 2011)

canh(4, C4, '4 / 2014', 'Mười hai giờ lạc lối', 'Vệ tinh sống, lời đọc sai',
     'Hàng chục vệ tinh trên trời thì làm sao hỏng cùng một lúc được? '
     'Vậy mà đầu tháng tư năm {hai nghìn không trăm mười bốn|2014}, cả hệ GLONASS gần như không dùng được '
     'suốt khoảng mười hai tiếng. Vệ tinh vẫn bay, vẫn phát. Thứ sai là dữ liệu do mặt đất nạp lên. '
     'Nhớ chứ: mỗi vệ tinh phải tự đọc rằng tôi đang ở đây. '
     'Câu đó không phải nó tự biết, mà do trạm mặt đất viết cho. '
     'Giống một người chỉ đường cầm nhầm tờ giấy ghi địa chỉ. Viết sai, thì cả chùm đồng thanh nói sai.',
     ['4/2014: cả hệ gần tê liệt ~12 giờ',
      'Vệ tinh vẫn bay và vẫn phát sóng',
      'Dữ liệu nạp từ mặt đất bị sai'],
     ['c4_station', 'c4_glonass'], 2014)

# ══════════ GIAI ĐOẠN 5: TRUNG QUỐC ══════════
C5 = 'GIAI ĐOẠN 5 · TRUNG QUỐC'
chuong(5, 'Giai đoạn năm. Trung Quốc. Đã góp tiền cho châu Âu, sao vẫn làm riêng?', 'Góp tiền rồi, sao vẫn làm riêng?',
       'GIAI ĐOẠN NĂM · TRUNG QUỐC', 'Từ một con tàu bị kẹt giữa đại dương', '1993 — 2022',
       ['c5_ship', 'c5_beidou'], 1994)

canh(5, C5, '1993', 'Con tàu Ngân Hà', 'Nỗi sợ bị tắt từ xa',
     'Trung Quốc có một câu chuyện họ không quên. Năm {một nghìn chín trăm chín mươi ba|1993}, '
     'Mỹ nghi tàu hàng Ngân Hà chở hóa chất làm vũ khí sang Iran. '
     'Con tàu phải lênh đênh ngoài Ấn Độ Dương {hai mươi bốn|24} ngày, '
     'và theo phía Trung Quốc, tín hiệu GPS của nó bị làm nhiễu, không định hướng được. '
     'Khám xong, không có hóa chất nào cả. Nhưng bài học thì ở lại: bản đồ của người khác, người khác tắt được. '
     'Năm sau, dự án {Bắc Đẩu|BeiDou} khởi động.',
     ['1993: tàu Ngân Hà kẹt ngoài biển 24 ngày',
      'Theo Trung Quốc: GPS bị làm nhiễu',
      '1994: khởi động BeiDou'],
     ['c5_ship', 'c5_launch'], 1994)

canh(5, C5, '2003 → 2009', 'Cùng một tần số', 'Phá sóng người là phá sóng mình',
     'Nhưng họ còn thử một đường khác. Năm {hai nghìn không trăm lẻ ba|2003}, Trung Quốc định góp '
     '{hai trăm ba mươi|230} triệu euro vào Galileo, hệ định vị của châu Âu. '
     'Vài năm sau thì cơm không lành, và {Bắc Đẩu|BeiDou} được mở rộng thành hệ riêng. '
     'Chỗ làm châu Âu giật mình hồi đó: tín hiệu công khai của Trung Quốc được đặt đúng tần số '
     'châu Âu dành cho tín hiệu mật. Lỡ có xung đột, muốn phá sóng bên kia ở đó thì phá luôn sóng mật của mình. '
     'Như hai người nói cùng một tông giọng, bịt tiếng người này là mất luôn tiếng người kia.',
     ['2003: định góp 230 triệu euro',
      'Rồi mở rộng BeiDou thành hệ riêng',
      'Trùng tần số tín hiệu mật của châu Âu'],
     ['c5_galileo_sign', 'c5_beidou'], 2009)

canh(5, C5, '2022', 'Bầu trời biết nghe', 'Ngoại lệ đã hẹn',
     'Và bây giờ là ngoại lệ tôi đã hẹn. Vệ tinh {Bắc Đẩu|BeiDou} không chỉ đọc giờ. '
     'Các quả đời mới còn nhận được tin nhắn ngắn gửi lên từ mặt đất. '
     'Tháng chín năm {hai nghìn không trăm hai mươi hai|2022}, Huawei đưa tính năng đó lên điện thoại phổ thông: '
     'giữa nơi không một vạch sóng, vẫn gửi được vài dòng kèm vị trí. '
     'Cần nói rõ: chỉ khi bạn tự bấm gửi, trên máy có hỗ trợ, chủ yếu tại Trung Quốc. '
     'Còn định vị thì vẫn chỉ là nghe.',
     ['BeiDou nhận được tin nhắn ngắn',
      '2022: có trên điện thoại phổ thông',
      'Chỉ khi người dùng tự bấm gửi'],
     ['c5_huawei', 'c5_mountain'], 2022)

# ══════════ GIAI ĐOẠN 6: CHÂU ÂU ══════════
C6 = 'GIAI ĐOẠN 6 · CHÂU ÂU'
chuong(6, 'Giai đoạn sáu. Châu Âu. Phóng hỏng mà lại giúp được Einstein?', 'Phóng hỏng mà giúp được Einstein?',
       'GIAI ĐOẠN SÁU · CHÂU ÂU', 'Tai nạn đáng giá nhất của Galileo', '2014 — 2018', ['c6_galileo', 'c6_soyuz'], 2014)

canh(6, C6, '2014', 'Hai vệ tinh đi lạc', 'Tầng trên tên lửa trục trặc',
     'Châu Âu làm Galileo với một mục tiêu nói thẳng: nhà cầm quyền và quân đội của họ không phải dựa vào hệ của Mỹ '
     'hay của Nga, thứ người khác có thể tắt hoặc làm yếu đi. '
     'Năm {hai nghìn không trăm mười bốn|2014}, vệ tinh số năm và số sáu được phóng lên. '
     'Tầng trên của tên lửa Soyuz trục trặc, thả cả hai vào quỹ đạo méo, không dẫn đường được. '
     'Tưởng là mất trắng. Các kỹ sư ở mặt đất đốt nhiên liệu, kéo điểm thấp nhất lên cho quỹ đạo tròn hơn, '
     'nhưng hai quả vẫn cứ lên cao rồi xuống thấp.',
     ['Mục tiêu: không phải dựa vào nước khác',
      '2014: hai vệ tinh vào sai quỹ đạo',
      'Được cứu về quỹ đạo tròn hơn'],
     ['c6_soyuz', 'c6_control'], 2014)

canh(6, C6, '2018', 'Cái lỗi đáng giá', 'Đo lại Einstein',
     'Và chính chỗ lên xuống đó hóa ra đáng giá. Mỗi ngày hai lần, chúng trồi lên rồi sụt xuống '
     'khoảng {tám nghìn năm trăm|8.500} cây số. Còn nhớ chuyện đồng hồ lúc nãy chứ? '
     'Càng lên cao, đồng hồ càng chạy nhanh. Vậy là hai chiếc đồng hồ cực chuẩn ngày nào cũng tự đi thang máy '
     'cho các nhà vật lý đo. Sau hơn một nghìn ngày, họ kiểm tra được hiệu ứng ấy chính xác hơn khoảng năm lần, '
     'bước cải thiện đầu tiên sau hơn bốn mươi năm. Einstein vẫn đúng.',
     ['Lên xuống 8.500 km, mỗi ngày 2 lần',
      'Đo chính xác hơn khoảng 5 lần',
      'Cải thiện đầu tiên sau hơn 40 năm'],
     ['c6_galileo', 'c2_einstein'], 2018)

# ══════════ GIAI ĐOẠN 7: HÔM NAY ══════════
C7 = 'GIAI ĐOẠN 7 · KHI CHẤM XANH TẮT'
chuong(7, 'Giai đoạn bảy. Chấm xanh mà tắt, thứ gì dừng trước?', 'Chấm xanh tắt, thứ gì dừng trước?',
       'GIAI ĐOẠN BẢY', 'Không chỉ là chuyện lạc đường', 'HÔM NAY', ['c7_bank', 'c7_tractor'], 2024)

canh(7, C7, 'MỖI GIÂY', 'Đồng hồ của thế giới', 'Không chỉ là bản đồ',
     'Nếu một sáng chấm xanh biến mất, bạn nghĩ mình chỉ bị lạc đường? Thứ đáng lo hơn là đồng hồ. '
     'Vì vệ tinh mang giờ chuẩn đi khắp hành tinh, rất nhiều hệ thống đã lấy giờ từ trên trời: '
     'giao dịch ngân hàng, mạng điện thoại di động, cả việc điều phối lưới điện. '
     'Những cỗ máy cách nhau hàng nghìn cây số giữ được cùng một nhịp là nhờ cùng nghe một người gõ phách. '
     'Mất người ấy, dàn nhạc không im ngay, nhưng sẽ khó mà giữ được nhịp chung lâu dài.',
     ['Ngân hàng lấy giờ từ vệ tinh',
      'Mạng di động cũng vậy',
      'Cả việc điều phối lưới điện'],
     ['c7_bank', 'c7_grid'], 2024)

canh(7, C7, '5 / 2024', 'Máy cày đứng giữa đồng', 'Bão Mặt Trời, và Việt Nam',
     'Chuyện trục trặc không phải giả định. Tháng năm năm {hai nghìn không trăm hai mươi tư|2024}, '
     'một cơn bão Mặt Trời mạnh ập tới. Máy kéo tự lái ở Mỹ, vốn bám luống bằng vệ tinh, bỗng lệch vị trí, '
     'có nông dân phải ngừng gieo hạt đúng mùa. '
     'Ở Việt Nam, tín hiệu vệ tinh được kèm thêm bằng {sáu mươi lăm|65} trạm mặt đất đặt khắp nước, '
     'đưa độ chính xác xuống cỡ vài phân cho người đo đạc.',
     ['5/2024: bão Mặt Trời mạnh',
      'Có nông dân ở Mỹ phải ngừng gieo',
      'Việt Nam: 65 trạm, cỡ centimet'],
     ['c7_aurora', 'c7_tractor', 'c7_cors'], 2024)

# ══════════ GIAI ĐOẠN 8: TƯƠNG LAI, GIẢ GIỌNG ══════════
C8 = 'GIAI ĐOẠN 8 · TƯƠNG LAI: GIẢ GIỌNG'
chuong(8, 'Giai đoạn tám. Tương lai. Ai đó giả giọng vệ tinh thì sao?', 'Ai đó giả giọng vệ tinh thì sao?',
       'TƯƠNG LAI', 'Cuộc chiến đã bắt đầu', 'ĐANG XẢY RA', ['c8_jammer', 'c8_ships'], 2026)

canh(8, C8, 'CƠ CHẾ', 'Kẻ nói to hơn', 'Vì sao đánh lừa được',
     'Còn nhớ sóng vệ tinh yếu hơn cả tiếng ồn chứ? Đó cũng là gót chân của nó. '
     'Phá thì đơn giản: phát nhiễu cho mạnh là máy điếc. Tinh vi hơn là giả giọng. '
     'Kẻ tấn công phát một tín hiệu bắt chước vệ tinh, mạnh hơn bản thật, '
     'và máy có thể tin ngay người nói to hơn. Nó không báo mất sóng. '
     'Nó vẫn vẽ một chấm xanh rất tự tin, chỉ là ở sai chỗ.',
     ['Sóng thật tới đất rất yếu',
      'Gây nhiễu: máy không nghe được',
      'Giả tín hiệu: máy chỉ sai chỗ'],
     ['c8_jammer', 'c2_antenna'], 2026)

canh(8, C8, '2017 → NAY', 'Hai mươi con tàu lạc chỗ', 'Không còn là chuyện phim',
     'Nghe như chuyện phim? Tháng sáu năm {hai nghìn không trăm mười bảy|2017}, '
     'khoảng hai mươi con tàu trên Biển Đen báo rằng máy định vị đặt họ lệch đi nhiều dặm. '
     'Một chuyên gia đầu ngành cho rằng rất có thể đó là tín hiệu giả. '
     'Đến nay, nhiễu và giả tín hiệu xuất hiện dày quanh Biển Đen, vùng Baltic và Biển Đỏ. '
     'Máy nghe được cùng lúc nhiều bầu trời thì có thêm chỗ để đối chiếu, '
     'nhưng đó không phải lá chắn tuyệt đối. Người cầm lái vẫn phải biết nghi ngờ chấm xanh.',
     ['6/2017: ~20 tàu bị hiện sai vị trí',
      'Chuyên gia: rất có thể là tín hiệu giả',
      'Nay: Biển Đen, Baltic, Biển Đỏ'],
     ['c8_ships', 'c8_bridge'], 2026)

# ══════════ GIAI ĐOẠN 9: TƯƠNG LAI, KHÔNG VỆ TINH ══════════
C9 = 'GIAI ĐOẠN 9 · TƯƠNG LAI: KHỎI CẦN TRỜI'
chuong(9, 'Giai đoạn chín. Tương lai. Không vệ tinh thì sao biết mình ở đâu?', 'Không vệ tinh thì làm sao?',
       'TƯƠNG LAI', 'Cách của người đi biển, bằng đồ của vật lý lượng tử', 'ĐANG THỬ',
       ['c9_sextant', 'c9_quantum'], 2027)

canh(9, C9, '2024', 'Bay bốn giờ không GPS', 'Cảm biến lượng tử',
     'Nếu bầu trời không đáng tin thì sao? Quay về cách của người đi biển xưa: biết mình xuất phát từ đâu, '
     'đi nhanh bao nhiêu, rẽ hướng nào, rồi tự cộng dần. Điểm yếu là sai số cứ dồn lại. '
     'Lời giải đang thử là bộ đo chuyển động kiểu lượng tử, được thiết kế để sai ít hơn nhiều. '
     'Năm {hai nghìn không trăm hai mươi tư|2024}, Boeing cho một máy bay thử cảm biến lượng tử '
     'dẫn đường bốn giờ liền không dùng GPS. Đây mới là thử nghiệm, chưa có trên chuyến bay bạn đi.',
     ['Tự cộng dần quãng đường và hướng',
      '2024: Boeing bay 4 giờ không GPS',
      'Mới thử nghiệm, chưa dùng đại trà'],
     ['c9_sextant', 'c9_boeing', 'c9_quantum'], 2027)

canh(9, C9, 'ĐANG NGHIÊN CỨU', 'Vân tay của Trái Đất', 'Dẫn đường bằng từ trường',
     'Còn một ý tưởng nữa. Lớp vỏ dưới chân ta nhiễm từ chỗ mạnh chỗ yếu, tạo thành những hoa văn riêng. '
     'Đo từ trường ngay trên máy bay, so với bản đồ từ đã vẽ sẵn, là đoán được mình đang ở đâu. '
     'Không cần sóng từ trên trời, nên không bị phá sóng. Cái khó là chính chiếc máy bay cũng gây nhiễu, '
     'phải lọc nó ra. Một nhóm công bố bay thử đạt sai số cuối chỉ {hai mươi hai|22} mét, '
     'nhưng đó là số của chính họ, chưa qua bình duyệt.',
     ['Mỗi vùng đất một hoa văn từ riêng',
      'So với bản đồ từ vẽ sẵn',
      'Bay thử: 22 m, chưa bình duyệt'],
     ['c9_magmap', 'c9_boeing'], 2028)

# ══════════ GIAI ĐOẠN 10: TƯƠNG LAI, MẶT TRĂNG ══════════
C10 = 'GIAI ĐOẠN 10 · TƯƠNG LAI: MẶT TRĂNG'
chuong(10, 'Giai đoạn mười. Tương lai. Lên Mặt Trăng còn bắt được GPS không?', 'Lên Mặt Trăng còn GPS không?',
       'TƯƠNG LAI', 'Chấm xanh đầu tiên ngoài Trái Đất xa đến thế', 'ĐÃ THỬ → SẮP TỚI',
       ['c10_earthrise', 'c10_blueghost'], 2025)

canh(10, C10, '2025', 'Chấm xanh trên Mặt Trăng', 'Máy thu thử nghiệm của NASA',
     'Vệ tinh GPS chĩa ăng ten xuống Trái Đất, vậy lên Mặt Trăng chắc là chịu? '
     'Ngày mùng ba tháng ba năm {hai nghìn không trăm hai mươi lăm|2025}, '
     'một máy thu của NASA đặt trên Mặt Trăng bắt được tín hiệu GPS, cả Galileo nữa, '
     'rồi tự tính ra vị trí của mình. Khoảng cách lúc đó chừng {ba trăm sáu mươi nghìn|360.000} cây số, '
     'gấp mười mấy lần độ cao của chính những vệ tinh đang phát sóng.',
     ['3/3/2025: định vị ngay trên Mặt Trăng',
      'Bắt cả GPS và Galileo',
      'Cách Trái Đất khoảng 362.000 km'],
     ['c10_blueghost', 'c10_earthrise'], 2025)

canh(10, C10, 'SẮP TỚI', 'Nghe phần sóng tràn', 'Búp phụ của ăng ten',
     'Bí quyết nằm ở phần sóng vốn bị coi là thừa. Ăng ten vệ tinh dồn sức xuống Trái Đất, '
     'nhưng vẫn rò sang hai bên những chùm yếu hơn. Chúng lướt qua ngoài rìa Trái Đất rồi đi tiếp ra không gian. '
     'Máy trên Mặt Trăng dùng ăng ten nhạy để nhặt, rồi lại trượt khớp mã như đã kể. '
     'NASA cho rằng các chuyến Artemis có thể nhờ tín hiệu này mà tự biết mình đang ở đâu. '
     'Phi hành gia trên Mặt Trăng cũng có chấm xanh, nhờ chính những vệ tinh đang dẫn bạn về nhà.',
     ['Ăng ten vẫn rò sóng yếu ra hai bên',
      'Sóng lọt qua ngoài rìa Trái Đất',
      'Hướng tới chương trình Artemis'],
     ['c10_antenna', 'c10_artemis'], 2028)

canh(10, C10, 'NÓI CHO RÕ', 'Cần phân biệt', 'Cái đã có và cái đang thử',
     'Trước khi khép lại, xin tách cho rõ. Đã có thật: bốn hệ định vị đang chạy, và trò gây nhiễu, giả sóng đang xảy ra. '
     'Đang thử nghiệm: cảm biến lượng tử, dẫn đường bằng từ trường, định vị trên Mặt Trăng. '
     'Còn đây là dự đoán, có thể đúng có thể sai: mười năm nữa, máy của bạn sẽ không chỉ tin bầu trời, '
     'mà hỏi cùng lúc vệ tinh, mặt đất và cảm biến trong chính nó. '
     'Dự đoán này sai nếu cảm biến mới cứ mãi to và đắt.',
     ['Đã có: 4 hệ, và cả trò giả sóng',
      'Đang thử: lượng tử, từ trường, Mặt Trăng',
      'Dự đoán: máy hỏi nhiều nguồn một lúc'],
     ['m0_sat', 'm0_phone'], 2030)

# ══════════ KẾT ══════════
say, show = hai(
    'Bốn bên dựng bốn bầu trời, vì không ai muốn chỗ đứng của mình nằm trong tay người khác. '
    'Còn chiếc điện thoại đời mới của bạn thì lặng lẽ nghe cả bốn. '
    'Nếu sáng mai mọi chấm xanh cùng tắt, ngoài chuyện lạc đường, thứ gì trong ngày của bạn dừng trước tiên?')
outro(say, title='Bốn bầu trời', sub='Mất chấm xanh một ngày, bạn kẹt ở đâu?',
      media=['m0_earth', 'm0_phone'], show=show)

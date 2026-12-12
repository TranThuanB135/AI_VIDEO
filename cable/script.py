# -*- coding: utf-8 -*-
"""
Kịch bản "Thế giới treo trên sợi tóc" (cáp quang biển) — bản 2, chủ duyệt 11/12/2026 (bản gọn ~13:40).
Bản 1 bị chê: nội dung chưa sâu, chưa có bất ngờ (kể mốc theo thứ tự, không giải cơ chế).
Cách viết bản 2: mỗi giai đoạn là một câu hỏi -> đáp án hay đoán sai -> lời giải bằng cơ chế.
Câu hỏi xuyên suốt: sợi dây mỏng thế, sao cả thế giới dám đặt lên đó?
Chín giai đoạn: sáu giai đoạn đã qua và hôm nay, ba giai đoạn tương lai.
Nguồn từng dữ kiện: research.md.
Ảnh: tên file Commons trong media() đã soát bằng mắt (11/12/2026).

Quy ước trong file này: {cách đọc|cách hiện} — vế trái cho giọng đọc, vế phải cho phụ đề.
"""
import re

import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='THẾ GIỚI TREO TRÊN SỢI TÓC',
    sub='Chuyện những sợi cáp dưới đáy biển',
    slug='the-gioi-treo-tren-soi-toc',
    era=(1850, 2040),
    marks=[1858, 1917, 1966, 1988, 2022, 2035],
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
    'm0_map': ['File:Submarine cable map umap.png'],
    'm0_cable': ['File:Musée des Arts et Métiers - Câbles sous-marins (37545950582).jpg'],
    'm0_hair': ['File:12 Optical fibers (1).jpg'],
    'c1_thomson': ['File:ETH-BIB-Lord Kelvin , William Thomson (1824-1907)-Portrait-Portr 09529.tif'],
    'c1_coil': ['File:Ruhmkorff induction coil-MHS 75-P5200134-gradient.jpg'],
    'c1_1857': ['File:HMS Agamemnon, 91 Guns, shipping the English Portion of the Atlantic Submarine Cable at East Greenwich - ILN 1857.jpg'],
    'c1_sample': ['File:Specimen of the Atlantic Cable MET 45258.jpg'],
    'c1_victoria': ['File:The laying of the cable--John and Jonathan joining hands LCCN2004665357.tif'],
    'c1_galvo': ['File:Thomsons mirror galvanometer, 1858. (9663806048).jpg'],
    'c1_eastern': ['File:Great Eastern 1866.jpg'],
    'c1_grapnel': ['File:Forward Deck of the Great Eastern Cleared for the First Attempt to Grapple for the Lost Cable, August 11th, 1865 MET DP801257.jpg'],
    'c2_ww1ship': ['File:Cable tank aboard the cable ship Anglia (US Census Bulletin 102, 1909).png'],
    'c2_room40': ['File:London - Old Admiralty or Ripley Building 1826 Thomas Ripley.jpg'],
    'c2_zimm': ['File:Zimmermann Telegram as Received by the German Ambassador to Mexico - NARA - 302025.jpg'],
    'c2_zimmman': ['File:Artur Zimmermann. Staatssekretär des Auswärtigen Amtes (cropped).png'],
    'c2_halibut': ['File:USS Halibut with diver lockout.jpg'],
    'c2_diver': ['File:330-PSA-168-64 (USN 1105345) (22592467470).jpg'],
    'c2_nsa': ['File:National Security Agency headquarters, Fort Meade, Maryland.jpg'],
    'c2_embassy': ["File:Russian ambassador's residence (Washington, D.C.).JPG"],
    'c3_tir': ['File:Laser in fibre.jpg'],
    'c3_fiber': ['File:FIBER OPTICS CABLES - NARA - 17496514.jpg'],
    'c3_kao': ['File:Charles K. Kao cropped (2).jpg'],
    'c3_tat8': ['File:FIBER OPTICS CABLES - NARA - 17496485.jpg'],
    'c4_edfa': ['File:Erbium-doped fiber with green light.jpg'],
    'c4_lab': ['File:ARL Laser Fiber Laboratory (34667281410).jpg'],
    'c4_station': ['File:KDDI CHIKURA Cable Landing Station.jpg'],
    'c4_prism': ['File:Colorful fibers - mirrored and cropped square.jpg'],
    'c5_trawler': ['File:FISHING TRAWLER CRUISING THE GOLDEN SEA (3730828403).jpg'],
    'c5_whale': ['File:Mother and baby sperm whale.jpg'],
    'c5_rubymar': ['File:MV Rubymar sinks in the Red Sea on 2 March 2024.jpg'],
    'c5_anchor': ['File:Expl0549 - Flickr - NOAA Photo Library.jpg'],
    'c5_tonga': ['File:ISS-66 Atmospheric plume from 2022 Hunga Tonga eruption - edited.jpg'],
    'c5_nukualofa': ['File:NZDF over Tonga 18 January 2022.jpg'],
    'c5_repairship': ['File:2024-10-02 01 ILE DE BREHAT (Île de Bréhat) - IMO 9247053.jpg'],
    'c6_quynhon': ['File:Skyline of Quy Nhon.jpg'],
    'c6_vietnam': ['File:Newone - people relax with smartphone at cafe in Hanoi.jpg'],
    'c7_1929': ['File:Burin2, NL.jpg'],
    'c7_turbidity': ['File:Suspensionsstromseitansicht.JPG'],
    'c7_seismo': ['File:A seismogram of 2011 Tōhoku earthquake and tsunami.jpg'],
    'c7_seafloor': ['File:Cable observatory network.jpg'],
    'c7_portugal': ['File:Aerial view of Mosteiros, São Miguel Island, Azores, Portugal (PPL1-Corrected).jpg'],
    'c8_sky': ['File:Blue Skies (124941669).jpeg'],
    'c8_glass': ['File:Glass blowing factory action shot.jpg'],
    'c8_hollow': ['File:Hollow-core photonic bandgap fiber.jpg'],
    'c8_spool': ['File:Bobine Fibres optiques.jpg'],
    'c9_aurora': ['File:G5 aurora over Tuntorp, Lysekil Municipality 15.jpg'],
    'c9_telegraph': ['File:Rebel telegraph operator near Egypt, on the Mississippi Central R.R. LCCN2002725413.jpg'],
    'c9_sun': ['File:Spectacular Coronal Mass Ejection (5815073933).jpg'],
    'c9_sat': ['File:Starlink 10-50 Launches from Cape Canaveral Space Force Station (9793560).jpg'],
    'c9_ship': ['File:20140311 Cable-Layer SUBARU at Port of Keelung.jpg'],
    'c9_earth': ['File:Pacific Ocean as viewed from GOES-18 on September 23, 2023.jpg'],
})

# ══════════ MỞ ĐẦU ══════════
say, show = hai(
    'Gần như cả internet quốc tế đang treo trên những sợi thủy tinh mảnh như sợi tóc, nằm dưới đáy biển. '
    'Khoảng {chín mươi chín phần trăm|99%} lưu lượng đi đường đó, không phải qua vệ tinh. '
    'Những sợi cáp biển từng chở một bức điện góp phần đẩy nước Mỹ vào chiến tranh, '
    'từng bị nghe lén ngay dưới đáy đại dương, và giờ đang học cách nghe động đất. '
    'Còn sợi đầu tiên thì ì ạch đến thảm hại, dù đã có người tính ra điều đó từ trước.')
card('title', 0, say, title='THẾ GIỚI TREO TRÊN\n<span style="color:#ffe600">SỢI TÓC</span>',
     kicker='CÁP QUANG BIỂN', sub='Mảnh đến thế, sao cả thế giới dám đặt lên đó?', era='1854 — ?',
     media=['m0_cable', 'm0_hair', 'm0_map'], year_pos=1858, show=show)
docfilm.S[-1]['instant'] = True

# ══════════ GIAI ĐOẠN 1: CÀNG ĐẨY, CÀNG HỎNG ══════════
C1 = 'GIAI ĐOẠN 1 · CÀNG ĐẨY CÀNG HỎNG'
chuong(1, 'Giai đoạn một. Dài gấp đôi, chậm gấp mấy?', 'Dài gấp đôi, chậm gấp mấy?', 'GIAI ĐOẠN MỘT',
       'Phép tính mà người ta không muốn nghe', '1854 — 1866', ['c1_thomson', 'c1_1857'], 1854)

canh(1, C1, '1854', 'Một câu đố', 'Đáp án không phải là gấp đôi',
     'Một đường điện báo dưới biển dài gấp đôi, thì tín hiệu chậm đi mấy lần? Ai cũng muốn đáp: gấp đôi. '
     'Sai, gấp bốn. Dài gấp mười thì chậm gấp một trăm. '
     'Nhà vật lý William Thomson, sau này là huân tước Kelvin, tính ra quy luật ấy năm {một nghìn tám trăm năm mươi tư|1854}. '
     'Lý do: lõi đồng, lớp cách điện, bên ngoài là nước biển, cả sợi cáp thành một chiếc tụ điện dài hàng nghìn cây số. '
     'Muốn đầu bên kia nhận được tín hiệu, phải đổ điện cho nó đầy dần, như bơm nước vào một cái ống mềm cứ phình ra.',
     ['Dài gấp đôi: chậm gấp 4',
      'Cả sợi cáp là một tụ điện khổng lồ',
      'Thomson tính ra từ năm 1854'],
     ['c1_thomson', 'c1_sample'], 1854)

canh(1, C1, '1857 → 1858', 'Ông bác sĩ làm kỹ sư điện', 'Công ty chọn cách rẻ hơn',
     'Theo Thomson, muốn nhanh thì lõi đồng phải to hơn, lớp bọc phải dày hơn, nghĩa là tốn tiền hơn. '
     'Kỹ sư điện trưởng của dự án, Wildman Whitehouse, vốn học nghề y, không tin phép tính đó. '
     'Ông cho rằng cáp mảnh vẫn chạy được, chỉ cần đẩy điện áp thật cao. '
     'Công ty đang vội, và đi theo cách rẻ hơn ấy, dù Thomson ngồi ngay trong ban giám đốc. '
     'Năm đầu cáp đứt giữa biển. Mùa hè năm sau thì nối được hai bờ, và New York bắn một trăm phát đại bác ăn mừng.',
     ['Thomson: lõi to hơn, bọc dày hơn',
      'Whitehouse: cáp mảnh, điện áp cao',
      '1857 đứt, 1858 nối được hai bờ'],
     ['c1_coil', 'c1_1857', 'c1_victoria'], 1857)

canh(1, C1, '1858', 'Đừng đẩy mạnh, hãy nghe khẽ', 'Chiếc gương tí hon',
     'Và đúng như phép tính, tín hiệu bò. Lời chào {chín mươi tám|98} chữ của Nữ hoàng Victoria mất hàng giờ mới trao đổi xong. '
     'Whitehouse càng ép mạnh, có lúc tới {hai nghìn|2.000} vôn, lớp cách điện vốn đã hư càng không chịu nổi. '
     'Sau chừng ba tuần, sợi cáp câm hẳn. Cách của Thomson thì ngược lại: một chiếc gương tí hon. '
     'Dòng điện yếu ớt chỉ xoay gương một chút, nhưng vệt sáng phản chiếu trên tường nhảy cả một đoạn. '
     'Nghe được tiếng thì thầm thì không cần phải hét.',
     ['98 chữ mất hàng giờ',
      'Ép tới 2.000 V, cáp chết sau ~3 tuần',
      'Gương Thomson đọc dòng điện rất yếu'],
     ['c1_sample', 'c1_galvo'], 1858)

canh(1, C1, '1866', 'Vớt cáp giữa đại dương', 'Không định vị, không camera',
     'Tám năm sau, họ có cáp tốt hơn và con tàu khổng lồ Great Eastern đủ chở cả sợi dây. '
     'Cáp mới truyền tám từ mỗi phút, nhanh gấp tám mươi lần sợi cũ. Nhưng chuyện khó tin còn ở sau. '
     'Sợi cáp thả năm trước đó đã đứt và chìm giữa đại dương. Không định vị vệ tinh, không camera dưới nước, '
     'họ thả móc xuống dò, móc được nó, kéo lên, nối tiếp. '
     'Từ chỗ không có đường dây nào, chỉ trong một mùa hè, hai bờ có tới hai đường điện báo.',
     ['Cáp 1866: nhanh gấp 80 lần',
      'Móc được cáp đã chìm từ 1865',
      'Một mùa hè, hai đường điện báo'],
     ['c1_eastern', 'c1_grapnel'], 1866)

# ══════════ GIAI ĐOẠN 2: SỢI DÂY LÀ VŨ KHÍ ══════════
C2 = 'GIAI ĐOẠN 2 · AI ĐANG ĐỌC THƯ?'
chuong(2, 'Giai đoạn hai. Nằm sâu thế, ai đụng được?', 'Nằm sâu thế, ai đụng được?', 'GIAI ĐOẠN HAI',
       'Cắt, đọc trộm và nghe lén', '1914 — 1985', ['c2_zimm', 'c2_halibut'], 1917)

canh(2, C2, '1914', 'Nhát cắt đầu tiên', 'Chiến tranh bắt đầu từ đáy biển',
     'Chiến tranh thế giới thứ nhất vừa nổ ra, người Anh cắt các tuyến cáp quốc tế của Đức. '
     'Không phá được thành phố nào, nhưng từ đó Đức muốn nhắn đi xa phải đi đường vòng: '
     'sóng vô tuyến, hoặc đi nhờ cáp của nước khác. '
     'Mà những gì đi qua tay người Anh đều đến một nơi: phòng giải mã bí mật của Bộ Hải quân, gọi là Phòng bốn mươi. '
     'Cắt dây của đối thủ chỉ là một nửa. Nửa còn lại là buộc họ nói chuyện ở nơi mình nghe được.',
     ['Anh cắt cáp quốc tế của Đức',
      'Đức phải đi vô tuyến hoặc nhờ cáp',
      'Phòng 40: nơi giải mã của Anh'],
     ['c2_ww1ship', 'c2_room40'], 1914)

canh(2, C2, '1917', 'Mượn đường dây của chính nước Mỹ', 'Bức điện Zimmermann',
     'Tháng một năm {một nghìn chín trăm mười bảy|1917}, ngoại trưởng Đức Zimmermann gửi một đề nghị cho Mexico: '
     'nếu Mỹ tham chiến chống Đức, hãy cùng chúng tôi đánh Mỹ, và các bạn sẽ lấy lại Texas, Arizona, New Mexico. '
     'Gửi bằng đường nào? Một trong các đường là đường điện báo ngoại giao của chính nước Mỹ, '
     'thứ Mỹ cho Đức mượn để tiện bàn chuyện hòa bình. '
     'Người Anh đọc được, và cho nước Mỹ biết. Rồi chính Zimmermann công khai nhận bức điện là thật. '
     'Tháng tư, Mỹ tuyên chiến.',
     ['Hứa trả Texas, Arizona, New Mexico',
      'Gửi qua cả đường ngoại giao của Mỹ',
      'Góp phần đưa Mỹ vào chiến tranh'],
     ['c2_zimm', 'c2_zimmman'], 1917)

canh(2, C2, '1971', 'Nghe lén mà không rạch dây', 'Chiến dịch Ivy Bells',
     'Muốn nghe trộm một sợi cáp thì phải rạch nó ra? Không cần. '
     'Tháng mười năm {một nghìn chín trăm bảy mươi mốt|1971}, tàu ngầm Mỹ Halibut lặng lẽ lẻn vào biển Okhotsk, vùng diễn tập của hải quân Liên Xô. '
     'Thợ lặn tìm ra sợi cáp quân sự ở độ sâu một trăm hai mươi mét, rồi ốp quanh nó một thiết bị dài hơn sáu mét. '
     'Dòng điện trong dây tỏa từ trường ra ngoài vỏ, và máy chỉ việc đọc cái bóng ấy. '
     'Không một vết thủng. Mỗi tháng, thợ lặn quay lại thay băng ghi âm.',
     ['Cáp quân sự ở độ sâu 120 m',
      'Thiết bị dài 6,1 m, không đâm thủng cáp',
      'Mỗi tháng quay lại thay băng'],
     ['c2_halibut', 'c2_diver'], 1971)

canh(2, C2, '1980', 'Bí mật giá ba mươi lăm nghìn đô', 'Chỗ yếu nhất không nằm dưới biển',
     'Công trình tinh vi ấy không bị lộ vì máy móc. Đầu năm {một nghìn chín trăm tám mươi|1980}, Ronald Pelton, '
     'cựu nhân viên Cơ quan An ninh Quốc gia Mỹ đang túng quẫn, gọi điện cho đại sứ quán Liên Xô. '
     'Trớ trêu là FBI đang nghe lén đúng đường dây đó, nghe được cuộc gọi, mà không kịp nhận ra người gọi. '
     'Pelton bán bí mật, đổi lấy {ba mươi lăm nghìn|35.000} đô la. Mãi năm {một nghìn chín trăm tám mươi lăm|1985} ông mới bị bắt. '
     'Sợi cáp sâu đến đâu cũng không sâu hơn lòng tin vào một con người.',
     ['Pelton gọi sứ quán Liên Xô, 1980',
      'Bán bí mật lấy 35.000 đô la',
      'Bị bắt năm 1985, án chung thân'],
     ['c2_nsa', 'c2_embassy'], 1980)

# ══════════ GIAI ĐOẠN 3: NHỐT ÁNH SÁNG ══════════
C3 = 'GIAI ĐOẠN 3 · NHỐT ÁNH SÁNG'
chuong(3, 'Giai đoạn ba. Làm sao nhốt được ánh sáng?', 'Làm sao nhốt được ánh sáng?', 'GIAI ĐOẠN BA',
       'Đổi dòng điện lấy tia sáng', '1966 — 1988', ['c3_tir', 'c3_fiber'], 1966)

canh(3, C3, 'NGUYÊN LÝ', 'Cái gương không ai tráng', 'Phản xạ toàn phần',
     'Ánh sáng đi thẳng, còn sợi cáp thì uốn lượn theo đáy biển. Sao ánh sáng không đâm xuyên ra ngoài? '
     'Sợi quang có hai lớp thủy tinh: lõi ở giữa đặc quang hơn lớp vỏ một chút xíu, chênh chưa tới một phần trăm. '
     'Chạm vào ranh giới ở góc thật sượt, tia sáng bật ngược toàn bộ vào trong, như một viên đá lia trên mặt nước. '
     'Không tráng bạc gì cả, mà phản xạ gần như hoàn hảo. '
     'Cứ thế nó nảy qua nảy lại, đi theo mọi khúc quanh của sợi dây.',
     ['Hai lớp thủy tinh: lõi và vỏ',
      'Chiết suất chênh chưa tới 1%',
      'Góc sượt thì bật lại toàn bộ'],
     ['c3_tir', 'c3_fiber'], 1966)

canh(3, C3, '1966', 'Hai mươi mét là hết', 'Thủ phạm là thủy tinh bẩn',
     'Nghe hay vậy, sao không dùng ngay? Vì chỉ sau hai mươi mét, ánh sáng còn đúng một phần trăm. '
     'Dễ tưởng là do kéo sợi chưa khéo. Charles Kao chỉ ra: lỗi nằm trong chính chất thủy tinh, nó còn bẩn. '
     'Ông đặt một cái đích nghe viển vông: sau một cây số vẫn còn một phần trăm. '
     'Năm năm sau, xưởng Corning kéo được sợi dài trọn một cây số. '
     'Ngày nay còn lại khoảng {chín mươi lăm phần trăm|95%}. Kao nhận giải Nobel năm {hai nghìn không trăm lẻ chín|2009}. '
     'Và năm {một nghìn chín trăm tám mươi tám|1988}, sợi cáp quang đầu tiên vượt Đại Tây Dương.',
     ['Trước đó: sau 20 m còn 1%',
      'Đích của Kao: sau 1 km còn 1%',
      'Ngày nay: sau 1 km còn ~95%'],
     ['c3_kao', 'c3_fiber', 'c3_tat8'], 1966)

# ══════════ GIAI ĐOẠN 4: NHÂN BẢN ÁNH SÁNG ══════════
C4 = 'GIAI ĐOẠN 4 · NHÂN BẢN ÁNH SÁNG'
chuong(4, 'Giai đoạn bốn. Ánh sáng cạn giữa đại dương thì sao?', 'Ánh sáng cạn giữa đại dương', 'GIAI ĐOẠN BỐN',
       'Một hạt ánh sáng thành hai', '1986 — nay', ['c4_edfa', 'c4_lab'], 1995)

canh(4, C4, '1986 → 1995', 'Nhân bản ánh sáng', 'Một đoạn sợi pha chất erbium',
     'Thử nhẩm: mỗi cây số giữ được {chín mươi lăm phần trăm|95%}, nghe quá ổn. Nhưng nhân dồn lại, sau một trăm cây số còn chưa tới một phần trăm. '
     'Cách cũ là đổi ánh sáng ra điện, tăng lực, rồi đổi lại. Cách mới nghe như ảo thuật: pha chút erbium vào một đoạn sợi, '
     'bơm laser cho các nguyên tử ấy tích năng lượng. Hạt ánh sáng tín hiệu đi ngang gõ vào, '
     'nguyên tử nhả ra một hạt y hệt: cùng màu, cùng hướng, cùng nhịp. Một thành hai, hai thành bốn. '
     'Đó cũng chính là nguyên lý làm ra tia laser, mà Einstein đã mô tả từ hơn một trăm năm trước.',
     ['100 km: còn chưa tới 1% ánh sáng',
      'Erbium nhả ra hạt sáng y hệt',
      'Dùng trong cáp biển từ 1995'],
     ['c4_edfa', 'c4_lab'], 1995)

canh(4, C4, 'HÔM NAY', 'Nhiều màu, và điện hàng nghìn vôn', 'Sợi cáp ánh sáng vẫn phải mang điện',
     'Bộ khuếch đại ấy tiếp sức cho nhiều màu ánh sáng cùng một lúc, nên một sợi chở được hàng loạt luồng dữ liệu, mỗi màu một luồng. '
     'Nhưng giữa đại dương không có ổ cắm. Laser bơm lấy điện ở đâu? Từ chính sợi cáp. '
     'Hai trạm trên bờ đẩy vào một lớp kim loại dòng điện một chiều, thường từ ba nghìn tới {mười lăm nghìn|15.000} vôn. '
     'Sợi dây bạn tưởng chỉ có ánh sáng, thật ra đang mang điện cao thế dưới đáy biển. Hãy nhớ chi tiết này, cuối phim nó trở thành điểm yếu.',
     ['Mỗi màu ánh sáng một luồng dữ liệu',
      'Cấp điện từ trạm ở hai bờ',
      '3.000 – 15.000 vôn một chiều'],
     ['c4_prism', 'c4_station'], 2020)

# ══════════ GIAI ĐOẠN 5: THỦ PHẠM ══════════
C5 = 'GIAI ĐOẠN 5 · AI LÀM ĐỨT?'
chuong(5, 'Giai đoạn năm. Thứ gì làm đứt internet?', 'Thứ gì làm đứt internet?', 'GIAI ĐOẠN NĂM',
       'Cá mập, mỏ neo hay núi lửa', 'HÔM NAY', ['c5_anchor', 'c5_tonga'], 2022)

canh(5, C5, 'MỖI NĂM', 'Cá mập bị oan', 'Hơn một trăm sự cố mỗi năm',
     'Mỗi năm có hơn một trăm lần cáp biển gặp sự cố. Thủ phạm là cá mập? '
     'Số liệu của ủy ban bảo vệ cáp ngầm quốc tế cho thấy từ {hai nghìn không trăm lẻ bảy|2007} đến {hai nghìn không trăm mười bốn|2014}, '
     'không một sự cố nào do cá cắn. Khoảng hai phần ba là do chính con người: lưới kéo của tàu cá và mỏ neo rê dưới đáy. '
     'Còn con vật gây chuyện ly kỳ nhất không phải cá mập, mà là một con cá voi: năm {một nghìn tám trăm bảy mươi ba|1873}, '
     'nó vướng đuôi vào cáp điện báo ngoài khơi Karachi.',
     ['Hơn 100 sự cố mỗi năm',
      '2007–2014: 0 sự cố do cá cắn',
      'Khoảng 2/3 do tàu cá và mỏ neo'],
     ['c5_trawler', 'c5_whale'], 2014)

canh(5, C5, '2024', 'Con tàu không người lái', 'Mỏ neo kéo lê trên đáy Biển Đỏ',
     'Năm {hai nghìn không trăm hai mươi tư|2024}, tàu hàng Rubymar trúng tên lửa trên Biển Đỏ. '
     'Tàu đã thả neo, nhưng vẫn trôi hơn bảy mươi cây số không ai điều khiển, kéo theo chiếc neo cày trên đáy biển. '
     'Chiếc neo đó có thể đã làm hỏng nhiều sợi cáp, chạm tới một phần tư lưu lượng internet chạy ngầm qua Biển Đỏ. '
     'Không cần tàu ngầm, không cần thợ lặn. Chỉ một khối sắt bị kéo đi đúng chỗ.',
     ['Thả neo mà vẫn trôi hơn 70 km',
      'Neo kéo lê có thể làm hỏng nhiều cáp',
      'Tới 1/4 lưu lượng qua Biển Đỏ'],
     ['c5_rubymar', 'c5_anchor'], 2022)

canh(5, C5, '2022', 'Cả một nước mất tiếng', 'Núi lửa Tonga',
     'Tháng một năm {hai nghìn không trăm hai mươi hai|2022}, núi lửa ngầm ở Tonga phun dữ dội, và đảo quốc này gần như im bặt với thế giới. '
     'Điều lạ là sợi cáp không chỉ đứt một chỗ. Khoảng {năm mươi lăm|55} cây số cáp biến mất, '
     'nhiều đoạn bị lôi đi năm cây số rồi vùi dưới bùn. '
     'Dấu vết ấy khớp với một dòng thác bùn cát chạy ngầm dưới đáy biển. '
     'Con người từng thấy kiểu phá này một lần, gần một trăm năm trước. Chuyện đó đáng kinh ngạc tới mức tôi để dành cho phần tương lai.',
     ['Khoảng 55 km cáp bị mất',
      'Đoạn cáp bị đẩy đi 5 km, vùi dưới bùn',
      'Nối lại sau hơn một tháng'],
     ['c5_tonga', 'c5_nukualofa', 'c5_repairship'], 2022)

# ══════════ GIAI ĐOẠN 6: VIỆT NAM ══════════
C6 = 'GIAI ĐOẠN 6 · VIỆT NAM'
chuong(6, 'Giai đoạn sáu. Còn Việt Nam thì sao?', 'Còn Việt Nam thì sao?', 'GIAI ĐOẠN SÁU',
       'Khi bốn trên năm đường cùng nghẽn', '2023 — 2025', ['c6_quynhon', 'c6_vietnam'], 2023)

canh(6, C6, '2023', 'Bốn trên năm', 'Mạng chậm cả nước',
     'Năm tuyến cáp, đứt một thì còn bốn, chắc không sao? Đầu năm {hai nghìn không trăm hai mươi ba|2023}, '
     'bốn trong số năm tuyến cáp biển của Việt Nam trục trặc chồng lên nhau. '
     'Trong một khảo sát của VnExpress với hơn {mười ba nghìn|13.000} người, {chín mươi lăm phần trăm|95%} nói mạng chậm hơn bình thường. '
     'Nhiều người mở tài liệu trực tuyến mãi không xong, tưởng trang web hỏng. Thật ra thứ hỏng nằm ở dưới biển. '
     'Dự phòng chỉ có nghĩa khi các đường không cùng gặp nạn một lúc. '
     'Từ tháng tư năm {hai nghìn không trăm hai mươi lăm|2025}, thêm một tuyến thứ sáu cập bờ ở Quy Nhơn.',
     ['5 tuyến cáp biển quốc tế khi đó',
      '4 tuyến cùng gặp sự cố',
      '95% người được hỏi thấy mạng chậm'],
     ['c6_vietnam', 'm0_map', 'c6_quynhon'], 2023)

# ══════════ GIAI ĐOẠN 7: TƯƠNG LAI, CÁP BIẾT NGHE ══════════
C7 = 'GIAI ĐOẠN 7 · TƯƠNG LAI: CÁP BIẾT NGHE'
chuong(7, 'Giai đoạn bảy. Tương lai. Cáp internet nghe được động đất.', 'Cáp internet nghe được động đất', 'TƯƠNG LAI',
       'Bắt đầu từ một vụ đứt cáp năm 1929', 'ĐÃ THỬ → ĐANG CHUẨN BỊ',
       ['c7_seismo', 'c7_seafloor'], 2027)

canh(7, C7, '1929', 'Mười hai sợi cáp làm đồng hồ', 'Chúng không đứt cùng một lúc',
     'Tháng mười một năm {một nghìn chín trăm hai mươi chín|1929}, một trận động đất rung đáy biển ngoài khơi Newfoundland. '
     'Mười hai sợi cáp xuyên đại dương đứt. Lẽ ra động đất làm đứt thì phải đứt cùng lúc. Nhưng không: '
     'chúng đứt lần lượt, sợi nằm xa và sâu hơn đứt sau, và giờ đứt từng sợi đều được ghi lại. '
     'Mãi tới năm {một nghìn chín trăm năm mươi hai|1952}, các nhà khoa học đại học Columbia ghép những mốc giờ ấy lại, '
     'và thấy một dòng thác bùn ngầm, ước chừng một trăm cây số một giờ, quét qua khoảng sáu trăm cây số. '
     'Chưa ai nhìn thấy nó. Những sợi cáp đứt đã bấm giờ hộ.',
     ['12 cáp đứt lần lượt, không cùng lúc',
      'Dòng bùn ngầm ước chừng 100 km/h',
      '1952: giải mã từ giờ đứt cáp'],
     ['c7_1929', 'c7_turbidity'], 1929)

canh(7, C7, '2020', 'Khỏi cần đứt cũng nghe được', 'Động đất cách một nghìn rưỡi cây số',
     'Câu hỏi tự nhiên: có cần đợi cáp đứt mới biết đáy biển rung? Không. '
     'Khi đáy biển rung, sợi cáp bị bóp méo cực nhẹ, và hướng dao động của ánh sáng bên trong đổi theo. '
     'Máy ở trạm bờ vốn vẫn theo dõi điều đó để sửa tín hiệu. Kỹ sư Google nhìn lại số liệu và thấy một gai nhọn: '
     'trận động đất mạnh ngoài khơi Jamaica, cách điểm gần nhất của cáp {một nghìn năm trăm|1.500} cây số, hiện lên sau khoảng năm phút. '
     'Không lắp thêm một cảm biến nào. Dữ liệu vốn bị coi là nhiễu hóa ra là một chiếc tai.',
     ['Rung động làm đổi phân cực ánh sáng',
      'Không cần lắp thêm cảm biến',
      'Bắt được động đất cách 1.500 km'],
     ['c7_seafloor', 'c7_seismo'], 2020)

canh(7, C7, 'SẮP TỚI', 'Đại dương có tai', 'Từ nghe nhờ tới cáp có giác quan',
     'Các nhà địa chấn ở viện công nghệ California làm tiếp trên cáp Curie, dài hơn mười nghìn cây số từ Mỹ xuống Chile. '
     'Đáy sâu yên tĩnh, nên động đất và sóng bão hiện lên rất rõ. Bước sau là gắn hẳn cảm biến áp suất, nhiệt độ, rung chấn vào các bộ khuếch đại. '
     'Bồ Đào Nha đang chuẩn bị một vòng cáp như vậy, nối đất liền với hai quần đảo, ở nơi ba mảng kiến tạo gặp nhau. '
     'Nói cho rõ: cảnh báo sóng thần bằng cáp mới là triển vọng, chưa phải hệ thống đang canh gác.',
     ['Cáp Curie: hơn 10.000 km',
      'Bồ Đào Nha: vòng cáp có cảm biến',
      'Cảnh báo sóng thần: mới là triển vọng'],
     ['c7_portugal', 'c7_seafloor'], 2027)

# ══════════ GIAI ĐOẠN 8: TƯƠNG LAI, BỎ THỦY TINH ══════════
C8 = 'GIAI ĐOẠN 8 · TƯƠNG LAI: BỎ THỦY TINH'
chuong(8, 'Giai đoạn tám. Tương lai. Trời xanh đang cản internet.', 'Trời xanh đang cản internet', 'TƯƠNG LAI',
       'Thứ bẩn không bao giờ lau được', 'ĐANG THỬ', ['c8_sky', 'c8_hollow'], 2025)

canh(8, C8, 'BÀI TOÁN', 'Vì sao bầu trời xanh', 'Cùng một hiện tượng nằm trong sợi cáp',
     'Lọc suốt sáu mươi năm, thủy tinh làm cáp giờ sạch đến khó tin. Vậy ánh sáng còn mất đi đâu? '
     'Phần lớn là do một thứ không lau được. Khi thủy tinh nguội lại, các nguyên tử đóng cứng ở chỗ dày chỗ thưa, '
     'lệch nhau ở cỡ cực nhỏ. Ánh sáng đụng vào những chỗ gợn ấy và văng ra ngoài. '
     'Đó là tán xạ Rayleigh, chính hiện tượng làm bầu trời màu xanh. Nó không phải tạp chất, nó là bản chất của thủy tinh. '
     'Muốn thoát, chỉ còn một cách: đừng đi trong thủy tinh nữa.',
     ['Thủy tinh nguội: nguyên tử xếp không đều',
      'Tán xạ Rayleigh: như làm trời xanh',
      'Phần mất mát lớn nhất, không lọc được'],
     ['c8_sky', 'c8_glass'], 2025)

canh(8, C8, '2025', 'Sợi cáp rỗng ruột', 'Southampton và Microsoft',
     'Thế là có sợi quang rỗng: giữa sợi là không khí, bao quanh bằng những màng kính cực mỏng giữ cho ánh sáng không lọt ra. '
     'Năm {hai nghìn không trăm hai mươi lăm|2025}, đại học Southampton và Microsoft công bố kỷ lục. '
     'Sợi thường cứ khoảng mười lăm cây số là mất một nửa ánh sáng, sợi rỗng này được ba mươi ba cây số. '
     'Tín hiệu cũng đi nhanh hơn, theo nhóm công bố là gần một nửa. '
     'Còn đây là phần chưa xong: kéo hàng nghìn cây số, hàn nối, rồi thả xuống đáy đại dương.',
     ['Giữa sợi là không khí',
      'Mất một nửa sau 33 km thay vì 15 km',
      'Chưa phải cáp biển đang chạy'],
     ['c8_hollow', 'c8_spool'], 2025)

# ══════════ GIAI ĐOẠN 9: TƯƠNG LAI, CƠN BÃO MẶT TRỜI ══════════
C9 = 'GIAI ĐOẠN 9 · TƯƠNG LAI: MẶT TRỜI NỔI GIẬN'
chuong(9, 'Giai đoạn chín. Tương lai. Khi Mặt Trời nổi giận.', 'Khi Mặt Trời nổi giận', 'TƯƠNG LAI',
       'Mối đe dọa đến từ cách đáy biển rất xa', 'PHÁN ĐOÁN CÓ CƠ SỞ', ['c9_sun', 'c9_aurora'], 2030)

canh(9, C9, '1859', 'Nhắn tin không cần pin', 'Đêm cực quang kỳ lạ',
     'Đầu tháng chín năm {một nghìn tám trăm năm mươi chín|1859}, một cơn bão Mặt Trời cực mạnh ập tới. Đường điện báo nhiều nơi tê liệt, '
     'cột dây tóe lửa, có người bị điện giật. Còn giữa Boston và Portland, hai điện báo viên làm một việc lạ: tháo hết pin ra, '
     'và vẫn nhắn được cho nhau bằng dòng điện do cực quang sinh ra. Người ở Portland còn đáp: tốt hơn cả khi cắm pin. '
     'Bài học: Mặt Trời có thể tự bơm điện vào bất cứ sợi dây kim loại nào đủ dài.',
     ['Cột điện báo tóe lửa',
      'Tháo pin ra vẫn nhắn được',
      'Dòng điện do cơn bão sinh ra'],
     ['c9_telegraph', 'c9_aurora'], 1859)

canh(9, C9, 'NẾU LẶP LẠI', 'Sợi kính vô sự, mạng vẫn chết', 'Điểm yếu là lớp kim loại cấp điện',
     'Nếu cơn bão cỡ đó đến hôm nay? Sợi thủy tinh không dẫn điện nên vô sự. Nhưng nhớ dòng điện cấp cho các bộ khuếch đại chứ? '
     'Nó chạy trên lớp kim loại dài hàng nghìn cây số. Một nghiên cứu năm {hai nghìn không trăm hai mươi mốt|2021} cho rằng bão có thể ép vào đó '
     'dòng một trăm tới một trăm ba mươi ampe, trong khi bình thường chỉ chừng một ampe. Hỏng một bộ khuếch đại, '
     'cả bó sợi quang đi chung có thể tắt theo. Các ước tính cho xác suất thảm họa là từ một phẩy sáu đến mười hai phần trăm mỗi thập kỷ. '
     'Đây là mô hình, chưa từng bị thử thật.',
     ['Sợi thủy tinh không bị ảnh hưởng',
      'Bộ khuếch đại: 100–130 A thay vì ~1 A',
      'Ước tính 1,6–12% mỗi thập kỷ'],
     ['c9_sun', 'c4_station'], 2030)

canh(9, C9, 'MƯỜI NĂM TỚI', 'Thêm dây, thêm trời', 'Kế hoạch và phán đoán',
     'Câu trả lời của ngành là thêm đường đi. Meta đã công bố dự án Waterworth, hơn {năm mươi nghìn|50.000} cây số cáp, dài hơn một vòng Trái Đất. '
     'Vệ tinh thì tới được nơi không sợi dây nào tới, nhưng theo ước tính chỉ gánh dưới năm phần trăm dữ liệu. '
     'Còn đây là phán đoán: mười năm nữa, cáp biển có thể vừa chở nhanh hơn, vừa làm tai mắt cho đại dương. '
     'Phán đoán này sai nếu sợi rỗng quá đắt, cảm biến không đủ nhạy, hoặc vệ tinh tiến nhanh hơn người ta tưởng.',
     ['Waterworth: hơn 50.000 km (kế hoạch)',
      'Vệ tinh: ước tính dưới 5% dữ liệu',
      'Phán đoán: cáp vừa truyền vừa canh biển'],
     ['c9_ship', 'c9_sat', 'c9_earth'], 2035)

# ══════════ KẾT ══════════
say, show = hai(
    'Từ chiếc gương bé xíu đọc từng chữ một, đến những sợi kính chở gần như cả thế giới. '
    'Internet không ở trên mây. Nó nằm dưới đáy biển, trong những sợi mảnh như tóc, '
    'và ngoài kia luôn có một con tàu đang thả móc để vá nó lại. '
    'Nếu một tuần liền mọi sợi cáp đều đứt, thứ gì trong đời bạn sụp trước tiên?')
outro(say, title='Treo trên sợi tóc', sub='Đứt cáp một tuần, đời bạn kẹt ở đâu?',
      media=['m0_cable', 'm0_map'], show=show)

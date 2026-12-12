# -*- coding: utf-8 -*-
"""
Kịch bản "Câu chuyện bộ nhớ: giữ một thứ khi không còn điện" — bản 1 (10/12/2026).
Câu hỏi xuyên suốt: làm sao giữ được thông tin khi mất điện, và giữ được bao lâu?
Năm giai đoạn: lỗ và băng từ → đĩa quay → ánh sáng → nhốt electron → phía trước (đã có / đang làm / phán đoán).
Nguồn từng dữ kiện: research.md.
Trạng thái: chủ dự án đã duyệt bản đầy đủ ngày 10/12/2026.

Quy ước trong file này: {cách đọc|cách hiện} — vế trái cho giọng đọc, vế phải cho phụ đề.
"""
import re

import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='CÂU CHUYỆN BỘ NHỚ',
    sub='Giữ một thứ khi không còn điện',
    slug='cau-chuyen-bo-nho',
    era=(1800, 2040),
    marks=[1804, 1890, 1956, 1982, 2005, 2026, 2035],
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


# Tên file chính xác trên Wikimedia Commons, đã xem bằng mắt ngày 10/12/2026.
media({
    'm0_phone': ['File:Disassembled SONY XPERIA.JPG'],
    'm0_card': ['File:IBM card storage.NARA.jpg'],
    'm0_hdd': ['File:3.5 inch hard disk drive, side view.jpg'],
    'c1_jacquard': ['File:A Jacquard loom showing information punchcards, National Museum of Scotland.jpg'],
    'c1_hollerith': ['File:HollerithMachine.CHM.jpg'],
    'c1_card': ['File:Hollerith Punched Card.jpg'],
    'c1_univac': ['File:Uniservo I.png'],
    'c1_reel': ['File:UNISERVO I Tape on Scale.png'],
    'c2_ramac': ['File:IBM 350 RAMAC disk mechanism.agr.jpg'],
    'c2_ramac2': ['File:IBM 305 RAMAC system (1).jpg'],
    'c2_head': ['File:HDD read-write head.jpg'],
    'c2_platter': ['File:Seagate ST33232A hard disk inner view.jpg'],
    'c2_fert': ['File:Fert-002 (cropped).jpg'],
    'c2_grunberg': ['File:Peter Gruenberg 01.jpg'],
    'c2_toshiba': ['File:Toshiba MK4009GAL Laptop Hard Disk Drive.jpg'],
    'c2_seagate': ['File:Seagate EXOS X18 18 TB 20221006 bottom view 001.png'],
    'c3_cd': ['File:Compact-disc in de handel, Bestanddeelnr 932-5170.jpg'],
    'c3_pits': ['File:CD digital coding pits.jpg'],
    'c3_bluray': ['File:1, Blu-ray, Backside.jpg'],
    'c4_eprom': ['File:EPROM Chip (16504280273).png'],
    'c4_eraser': ['File:EPROM UV eraser.jpg'],
    'c4_flash': ['File:AMD and Fujitsu Flash Memory Chip from 1997.png'],
    'c4_usb': ['File:Philips FM02FD00B - board-40189.jpg'],
    'c4_die': ['File:M.2 2230 M-key SSD in comparison with Micro-SD card.jpg'],
    'c4_ssd': ['File:Innovation IT SSD 2.5" 1 TB SATA III TLC - board-7788.jpg'],
    'c4_ssd2': ['File:Samsung 980 PRO PCIe 4.0 NVMe SSD 1TB-top PNr°0915.jpg'],
    'c5_tape': ['File:LTX400G.jpg'],
    'c5_library': ['File:Magnetic tape library at USDA.jpg'],
    'c5_dc': ['File:Racks Amravati Data Center.jpg'],
    'c5_glass': ['File:Pyrex and PYREX.jpg'],
    'c5_silica': ['File:Femtosecond laser spark.jpg'],
    'c5_dna': ['File:20251019 Replica DNA double helix model Berlin 03.jpg'],
    'c5_pipette': ['File:NHGRI researcher uses a pipette to remove DNA from a micro test tube.jpg'],
})

# ══════════ MỞ ĐẦU ══════════
say, show = hai(
    'Tắt hẳn điện thoại đi. Hàng nghìn tấm ảnh của bạn vẫn nằm đó. Không có điện, không có gì chuyển động. '
    'Vậy chúng được giữ bằng cái gì? Câu trả lời đi qua tấm bìa đục lỗ, một chiếc ổ đĩa nặng hơn một tấn, tia laser, '
    'và hàng tỷ cái bẫy nhốt electron đang rò rỉ từng chút một.')
card('title', 0, say, title='ẢNH CỦA BẠN\n<span style="color:#ffe600">NẰM Ở ĐÂU?</span>',
     kicker='CÂU CHUYỆN BỘ NHỚ', sub='Giữ một thứ khi không còn điện', era='1804 — 2026',
     media=['m0_phone', 'm0_card', 'm0_hdd'], year_pos=1804, show=show)
docfilm.S[-1]['instant'] = True

# ══════════ GIAI ĐOẠN 1: LỖ VÀ BĂNG TỪ ══════════
card('chapter', 1, 'Giai đoạn một. Lỗ và băng từ.', title='Lỗ và băng từ', kicker='GIAI ĐOẠN MỘT',
     sub='Hai trạng thái không cần nuôi', era='1804 — 1951',
     media=['c1_jacquard', 'c1_hollerith', 'c1_univac'], year_pos=1804)

canh(1, 'GIAI ĐOẠN 1 · LỖ VÀ BĂNG TỪ', '1804 → 1890', 'Có lỗ, hay không có lỗ',
     'Từ khung dệt đến cuộc điều tra dân số',
     'Muốn giữ thông tin mà không cần điện, bạn cần một thứ tự nó không đổi. Cái lỗ trên tấm bìa là như vậy. '
     'Năm {một nghìn tám trăm lẻ bốn|1804}, Joseph Marie Jacquard đăng ký sáng chế cỗ máy dệt đọc một chuỗi bìa đục lỗ: '
     'đổi chuỗi bìa là đổi hoa văn. Chính cỗ máy này gợi ý cho Charles Babbage. '
     'Nhiều thập niên sau, nước Mỹ mắc kẹt: cuộc điều tra dân số năm {một nghìn tám trăm tám mươi|1880} mất tám năm mới xử lý xong. '
     'Herman Hollerith biến câu trả lời của mỗi người thành những lỗ tròn trên bìa cho máy đếm. '
     'Cuộc điều tra năm {một nghìn tám trăm chín mươi|1890} tạo ra chừng một trăm triệu tấm, và xong sớm hơn lịch nhiều tháng. '
     'Nhưng lỗ đã đục thì không vá lại được, và mỗi tấm chứa quá ít.',
     ['1804: Jacquard, bìa đục lỗ điều khiển khung dệt',
      '1880: xử lý dân số Mỹ mất 8 năm',
      '1890: chừng 100 triệu tấm bìa'],
     ['c1_jacquard', 'c1_card'], 1890)

canh(1, 'GIAI ĐOẠN 1 · LỖ VÀ BĂNG TỪ', '1951', 'Cuộn băng kim loại',
     'Từ tính: ghi được, xóa được, ghi lại được',
     'Lời giải tiếp theo là từ tính. Thay vì đục, ta từ hóa từng đốm nhỏ theo một trong hai chiều. '
     'Đọc được, xóa được, ghi lại được, và tắt máy vẫn còn. Năm {một nghìn chín trăm năm mươi mốt|1951}, '
     'máy UNIVAC mang đến ổ băng đầu tiên cho một máy tính được bán ra thị trường. Băng của nó không phải bằng nhựa. '
     'Đó là một dải đồng thanh mạ niken, rộng hơn một phân, dài hơn ba trăm sáu mươi mét, chạy hai mét rưỡi mỗi giây. '
     'Nhưng nó có một tật chết người: muốn lấy thứ nằm cuối cuộn, '
     'phải tua qua tất cả những gì đứng trước. Con người cần một cách nhảy thẳng tới chỗ mình muốn.',
     ['1951: ổ băng UNISERVO cho máy UNIVAC',
      'Băng kim loại dài hơn 360 mét',
      'Điểm yếu: phải tua tuần tự'],
     ['c1_univac', 'c1_reel'], 1951)

# ══════════ GIAI ĐOẠN 2: ĐĨA QUAY ══════════
card('chapter', 2, 'Giai đoạn hai. Chiếc đĩa quay.', title='Chiếc đĩa quay', kicker='GIAI ĐOẠN HAI',
     sub='Nhảy thẳng tới chỗ cần', era='1956 — nay',
     media=['c2_ramac', 'c2_platter', 'c2_head'], year_pos=1956)

canh(2, 'GIAI ĐOẠN 2 · ĐĨA QUAY', '1956', 'Một tấn cho một tấm ảnh',
     'IBM 350: ổ đĩa cứng thương mại đầu tiên',
     'Tháng sáu năm {một nghìn chín trăm năm mươi sáu|1956}, IBM giao chiếc ổ đĩa cứng thương mại đầu tiên. '
     'Ý tưởng: trải thông tin lên mặt đĩa đang quay, rồi cho một cánh tay chạy thẳng tới đúng chỗ. '
     'Nó có năm mươi chiếc đĩa, mỗi chiếc đường kính hơn sáu mươi phân, quay {một nghìn hai trăm|1.200} vòng một phút. '
     'Khối máy cao một mét rưỡi, rộng gần hai mét, tính cả máy nén khí thì nặng hơn một tấn. '
     'Sức chứa là năm triệu ký tự, khoảng {ba phẩy bảy lăm|3,75} megabyte, cỡ một tấm ảnh điện thoại ngày nay. '
     'Nhưng ký tự nào cũng lấy được trong trung bình chưa đầy một giây, không phải tua. '
     'Máy tính bắt đầu trả lời ngay được.',
     ['1956: IBM 350, 50 đĩa đường kính 61 cm',
      '5 triệu ký tự, khoảng 3,75 MB',
      'Nặng hơn 1 tấn, truy cập dưới 1 giây'],
     ['c2_ramac', 'c2_ramac2'], 1956)

canh(2, 'GIAI ĐOẠN 2 · ĐĨA QUAY', '1956 → nay', 'Đầu đọc biết bay',
     'Không được chạm, nhưng phải thật gần',
     'Đĩa quay đặt ra một nghịch lý. Đầu đọc không được chạm mặt đĩa, vì chạm là xước, là mất dữ liệu. '
     'Nhưng càng đứng xa thì đốm từ càng phải to, chứa càng ít. Chiếc máy đầu tiên thổi khí nén để đầu đọc nổi trên một đệm khí, '
     'cách mặt đĩa khoảng hai mươi phần nghìn milimét. Các thế hệ sau thiết kế đầu đọc có hình dạng để tự bay trên luồng khí của đĩa. '
     'Ở ổ cứng ngày nay, khoảng hở có thể chỉ còn ba nanomét, mỏng hơn sợi tóc hàng chục nghìn lần. '
     'Đó là lý do đánh rơi một ổ cứng đang chạy rất dễ mất dữ liệu.',
     ['1956: đệm khí nén, hở cỡ 20 micromét',
      'Nay: có thể chỉ còn 3 nanomét',
      'Rơi khi đang chạy: dễ va, dễ mất dữ liệu'],
     ['c2_head', 'c2_platter'], 1980)

canh(2, 'GIAI ĐOẠN 2 · ĐĨA QUAY', '1988 → 2005', 'Đốm từ nhỏ đến mức tự quên',
     'Từ trở khổng lồ và ghi vuông góc',
     'Muốn chứa nhiều hơn, phải làm đốm từ nhỏ lại, và hai bức tường hiện ra. Bức thứ nhất: đốm nhỏ thì tín hiệu yếu, đầu đọc không nhận ra. '
     'Năm {một nghìn chín trăm tám mươi tám|1988}, Albert Fert và Peter Grünberg, độc lập nhau, phát hiện từ trở khổng lồ: '
     'trong những lớp kim loại cực mỏng, từ trường làm điện trở đổi rõ rệt. Đầu đọc kiểu này vào ổ cứng từ năm '
     '{một nghìn chín trăm chín mươi bảy|1997}, và hai ông nhận Nobel Vật lý năm {hai nghìn không trăm lẻ bảy|2007}. '
     'Bức thứ hai đáng sợ hơn: hạt từ quá nhỏ thì chính hơi nóng trong phòng cũng đủ lật ngược nó, và thông tin tự biến mất. '
     'Cách lách là cho các đốm từ đứng dựng thay vì nằm. Shunichi Iwasaki chứng minh ưu thế của nó từ năm '
     '{một nghìn chín trăm bảy mươi sáu|1976}, nhưng đến {hai nghìn không trăm lẻ năm|2005} Toshiba mới bán chiếc ổ đầu tiên.',
     ['1988: từ trở khổng lồ (Nobel 2007)',
      'Hạt quá nhỏ: nhiệt đủ lật bit',
      'Ghi vuông góc: 1976 → bán năm 2005'],
     ['c2_fert', 'c2_grunberg', 'c2_toshiba'], 2005)

canh(2, 'GIAI ĐOẠN 2 · ĐĨA QUAY', '2026', 'Nung để ghi',
     'HAMR: laser đốt nóng đúng một đốm',
     'Dựng đứng rồi vẫn chạm tường. Muốn hạt nhỏ hơn mà không tự lật, phải dùng vật liệu rất khó đổi từ. '
     'Nhưng khó đổi thì đầu ghi cũng không viết nổi. Lời giải nghe như đùa: nung nó. '
     'Một tia laser tí hon đốt nóng đúng một đốm lên hơn bốn trăm độ, vật liệu dễ đổi từ hơn, đầu ghi viết vào, rồi đốm ấy nguội ngay. '
     'Cả nung, ghi và nguội diễn ra trong chưa tới một phần tỷ giây. Công nghệ này tên là HAMR. '
     'Tháng ba năm {hai nghìn không trăm hai mươi sáu|2026}, Seagate công bố đang giao ổ cứng dung lượng tới {bốn mươi bốn|44} terabyte cho hai công ty đám mây lớn. '
     'So với cỗ máy một tấn năm xưa, đó là gấp hơn mười một triệu lần, trong một chiếc hộp cầm gọn trong tay.',
     ['Laser nung đốm ghi lên hơn 400 °C',
      'Nung, ghi, nguội: dưới 1 nano giây',
      '2026: ổ cứng tới 44 TB (Seagate)'],
     ['c2_seagate', 'c2_platter'], 2026)

# ══════════ GIAI ĐOẠN 3: ÁNH SÁNG ══════════
card('chapter', 3, 'Giai đoạn ba. Ghi bằng ánh sáng.', title='Ghi bằng ánh sáng', kicker='GIAI ĐOẠN BA',
     sub='Đọc mà không chạm', era='1982 — 2006',
     media=['c3_cd', 'c3_pits', 'c3_bluray'], year_pos=1982)

canh(3, 'GIAI ĐOẠN 3 · ÁNH SÁNG', '1982 → 2006', 'Cùng một ý tưởng, ba màu ánh sáng',
     'CD, DVD, Blu-ray',
     'Từ tính cần đầu đọc sát mặt đĩa. Ánh sáng thì đọc được từ xa, không chạm gì. '
     'Tháng mười năm {một nghìn chín trăm tám mươi hai|1982}, đĩa CD do Sony và Philips cùng phát triển ra mắt ở Nhật. '
     'Trong đĩa là một đường xoắn gồm những chỗ lõm và chỗ phẳng. Tia laser chiếu vào, ánh phản xạ đổi khi đi qua mép chỗ lõm, '
     'và máy dịch những thay đổi ấy thành số. Đĩa đầu tiên chứa được {bảy mươi tư|74} phút nhạc. '
     'Muốn chứa nhiều hơn, chỗ lõm phải nhỏ hơn, mà điểm sáng không thể nhỏ tùy ý: nó tỷ lệ với bước sóng. '
     'Vì thế CD dùng laser hồng ngoại, DVD chuyển sang đỏ, còn Blu-ray năm {hai nghìn không trăm lẻ sáu|2006} dùng xanh tím, '
     'chứa {hai mươi lăm|25} gigabyte mỗi lớp.',
     ['1982: đĩa CD, 74 phút nhạc',
      'CD 780 nm · DVD 650 nm · Blu-ray 405 nm',
      'Bước sóng ngắn hơn, điểm ghi nhỏ hơn'],
     ['c3_pits', 'c3_bluray'], 1982)

# ══════════ GIAI ĐOẠN 4: NHỐT ELECTRON ══════════
card('chapter', 4, 'Giai đoạn bốn. Nhốt electron.', title='Nhốt electron', kicker='GIAI ĐOẠN BỐN',
     sub='Bộ nhớ không có gì chuyển động', era='1967 — nay',
     media=['c4_eprom', 'c4_flash', 'c4_ssd'], year_pos=1967)

canh(4, 'GIAI ĐOẠN 4 · NHỐT ELECTRON', '1967 → 1971', 'Cái bẫy không có cửa',
     'Cổng nổi, và chip phải phơi tia cực tím',
     'Đĩa nào cũng phải quay, mà thứ phải quay thì chậm, tốn điện và dễ hỏng. Có cách nào giữ thông tin mà không gì chuyển động không? '
     'Năm {một nghìn chín trăm sáu mươi bảy|1967}, tại phòng thí nghiệm Bell, Dawon Kahng và Simon Sze làm ra một thứ kỳ lạ: '
     'một cực cổng bị bọc kín bằng lớp cách điện, không nối dây tới đâu cả. Đẩy electron vào đó, chúng mắc kẹt. '
     'Có hay không có electron khiến transistor mở khó hay dễ, và đó chính là số không và số một. '
     'Nhưng nhốt được rồi, làm sao thả ra? Con chip EPROM của Dov Frohman năm {một nghìn chín trăm bảy mươi mốt|1971} có một cửa sổ thạch anh nhỏ. '
     'Muốn xóa phải tháo chip, chiếu tia cực tím chừng hai ba chục phút, và mất sạch cùng một lúc.',
     ['1967: cổng nổi (Kahng và Sze)',
      'Electron bị nhốt = một bit',
      '1971: EPROM, xóa bằng tia cực tím'],
     ['c4_eprom', 'c4_eraser'], 1971)

canh(4, 'GIAI ĐOẠN 4 · NHỐT ELECTRON', '1980 → 1987', 'Đèn flash và người bị quên',
     'Fujio Masuoka, bộ nhớ flash và NAND',
     'Người biến cái bẫy ấy thành bộ nhớ của đại chúng là Fujio Masuoka ở Toshiba. Năm {một nghìn chín trăm tám mươi|1980}, '
     'ông cùng đồng nghiệp nộp sáng chế một bộ nhớ xóa bằng điện, cả khối một lúc. Một người trong nhóm gợi ý tên flash, '
     'vì cảnh xóa ấy giống ánh đèn flash máy ảnh. Năm {một nghìn chín trăm tám mươi bảy|1987}, nhóm ông trình bày kiểu NAND, '
     'nối các ô thành chuỗi cho dày đặc và rẻ. Đó là thứ đang giữ ảnh trong điện thoại của bạn. '
     'Còn electron vượt lớp cách điện bằng cách nào? Chúng chui hầm lượng tử: điện trường đủ mạnh thì electron xuyên qua bức tường '
     'mà theo vật lý cổ điển nó không thể vượt. Còn phần thưởng cho người phát minh: theo báo chí, Toshiba thưởng ông vài trăm đô, '
     'rồi sau đó tìm cách giáng chức. Năm {hai nghìn không trăm lẻ sáu|2006}, ông dàn xếp vụ kiện công ty, nhận {tám mươi bảy|87} triệu yên.',
     ['1980: sáng chế flash; 1987: NAND',
      'Electron vào ra bằng chui hầm lượng tử',
      '2006: dàn xếp kiện, 87 triệu yên'],
     ['c4_flash', 'c4_usb'], 1987)

canh(4, 'GIAI ĐOẠN 4 · NHỐT ELECTRON', '2013 → nay', 'Mười sáu mức trong một cái bẫy',
     'Nhét thêm bit, xây thêm tầng, trả bằng tuổi thọ',
     'Muốn rẻ hơn nữa, người ta nhét nhiều hơn một bit vào mỗi ô. Thay vì chỉ hỏi có điện tích hay không, máy đo xem có bao nhiêu. '
     'Một bit cần hai mức. Hai bit cần bốn mức. Bốn bit, loại gọi là QLC, phải phân biệt {mười sáu|16} mức trong cùng một cái bẫy tí hon. '
     'Cái giá nằm ở độ bền. Mỗi lần xóa, điện trường cực mạnh lại làm lớp cách điện hao mòn thêm. '
     'Ô một bit chịu được chừng năm mươi đến một trăm nghìn lần ghi xóa. Ô bốn bit, tối đa khoảng một nghìn. '
     'Chật chỗ trên mặt phẳng, người ta xây lên cao. Năm {hai nghìn không trăm mười ba|2013}, Samsung bán chip nhớ ba chiều đầu tiên với '
     '{hai mươi tư|24} tầng, và từ đó số tầng đã vượt một trăm.',
     ['1 bit: 2 mức · 4 bit: 16 mức',
      'Tuổi thọ: 50.000+ lần còn khoảng 1.000',
      '2013: chip nhớ 3D đầu tiên, 24 tầng'],
     ['c4_die', 'c4_flash'], 2013)

canh(4, 'GIAI ĐOẠN 4 · NHỐT ELECTRON', 'Hằng ngày', 'Bấm xóa thì chuyện gì xảy ra?',
     'Bộ điều khiển, TRIM và việc cứu dữ liệu',
     'Flash còn một tật: không ghi đè được. Muốn sửa phải xóa trước, mà đã xóa là xóa cả một khối lớn. '
     'Nên trong mỗi ổ có một bộ điều khiển làm việc như thủ thư: dữ liệu mới ghi sang chỗ trống khác, chỗ cũ chỉ bị đánh dấu bỏ, lúc rảnh mới dọn. '
     'Nó còn chia đều việc ghi để không ô nào chết sớm. Còn khi bạn bấm xóa? '
     'Hệ điều hành thường chỉ đánh dấu vùng đó là trống. Trên đĩa cứng, dữ liệu còn nguyên cho đến khi bị ghi đè, nên nhiều khi cứu được. '
     'Trên ổ flash, một lệnh tên là TRIM báo cho ổ biết, và sau khi ổ dọn xong thì khôi phục trở nên rất khó, có khi không thể. '
     'Bài học rút ra: ảnh quý thì sao lưu trước, đừng đợi đến khi lỡ tay.',
     ['Flash phải xóa cả khối trước khi ghi lại',
      'Bộ điều khiển chia đều việc ghi',
      'Sau TRIM và dọn rác: rất khó cứu'],
     ['c4_ssd', 'c4_ssd2'], 2010)

# ══════════ GIAI ĐOẠN 5: PHÍA TRƯỚC ══════════
card('chapter', 5, 'Giai đoạn cuối. Phía trước.', title='Phía trước', kicker='GIAI ĐOẠN NĂM',
     sub='Đã có · Đang làm · Phán đoán', era='2026 — ?',
     media=['c5_dc', 'c5_silica', 'c5_dna'], year_pos=2026)

canh(5, 'GIAI ĐOẠN 5 · ĐÃ CÓ', 'Đã có', 'Đám mây là những kệ máy',
     'Flash khổng lồ, đĩa cứng, và băng từ vẫn sống',
     'Trước hết là những thứ đã có thật. Tháng năm năm {hai nghìn không trăm hai mươi sáu|2026}, Micron đưa ra ổ flash '
     '{hai trăm bốn mươi lăm|245} terabyte, gần một phần tư petabyte trong một chiếc ổ. '
     'Còn băng từ, thứ tưởng đã chết từ lâu, vẫn khỏe: thế hệ mới nhất, LTO mười, chứa tới bốn mươi terabyte một hộp. '
     'Vì sao người ta còn dùng băng? Vì rẻ trên mỗi terabyte, giữ lâu ổn định hơn, và tốn ít điện hơn hẳn. '
     'Khi bạn tải ảnh lên đám mây, đám mây ấy thực ra là máy móc trong những trung tâm dữ liệu. '
     'Ở đó, thứ cần nhanh nằm trên flash, thứ cần nhiều nằm trên đĩa, thứ cần cất lâu có thể nằm trên băng.',
     ['2026: ổ flash 245 TB (Micron)',
      'Băng LTO-10: tới 40 TB mỗi hộp',
      'Băng: rẻ, bền, ít tốn điện'],
     ['c5_library', 'c5_tape'], 2026)

canh(5, 'GIAI ĐOẠN 5 · ĐANG LÀM', 'Đang làm', 'Khắc vào thủy tinh',
     'Dự án Silica của Microsoft',
     'Bây giờ đến những thứ còn trong phòng thí nghiệm. Thứ nhất là thủy tinh. Trong dự án Silica của Microsoft, '
     'tia laser xung cực ngắn tạo ra những điểm biến đổi li ti bên trong tấm kính dày hai milimét, xếp hàng trăm tầng. '
     'Đọc bằng kính hiển vi với ánh sáng thường, nên không thể lỡ tay ghi đè. Công bố đầu năm '
     '{hai nghìn không trăm hai mươi sáu|2026} cho thấy họ làm được cả trên thủy tinh borosilicate, loại làm đồ chịu nhiệt trong bếp, '
     'rẻ hơn nhiều so với thạch anh. Thử già hóa cấp tốc gợi ý dữ liệu còn nguyên ít nhất mười nghìn năm. '
     'Đó là suy ra từ thí nghiệm, không phải đã chờ đủ. Nhóm nói giai đoạn nghiên cứu đã xong, nhưng chưa công bố ngày bán hay giá.',
     ['Laser khắc hàng trăm tầng trong kính 2 mm',
      'Thử già hóa gợi ý: trên 10.000 năm',
      'Chưa có ngày bán, chưa có giá'],
     ['c5_glass', 'c5_silica'], 2026)

canh(5, 'GIAI ĐOẠN 5 · ĐANG LÀM', 'Đang làm', 'Viết vào ADN',
     'Dày đặc không tưởng, chậm không tưởng',
     'Thứ hai còn xa hơn: ADN, chính cách sự sống lưu trữ thông tin, viết bằng bốn chữ cái hóa học. '
     'Nó dày đặc đến khó tin: có thí nghiệm đạt hơn hai trăm petabyte trên một gam. '
     'Năm {hai nghìn không trăm mười chín|2019}, toàn bộ chữ của Wikipedia tiếng Anh, {mười sáu|16} gigabyte, đã được mã hóa vào ADN tổng hợp. '
     'Nhưng bức tường là tốc độ và tiền. Một máy ghi công bố năm {hai nghìn không trăm hai mươi mốt|2021} đạt một megabit mỗi giây. '
     'Với tốc độ ấy, muốn ghi đầy lượng dữ liệu của một ổ cứng {bốn mươi bốn|44} terabyte sẽ mất chừng mười một năm. '
     'Hãy hình dung một chiếc két cực nhỏ, cực bền, nhưng khe bỏ đồ chỉ lọt từng đồng xu một.',
     ['Thí nghiệm: hơn 200 PB mỗi gam',
      '2019: 16 GB chữ Wikipedia vào ADN',
      '1 Mbps: ghi 44 TB mất ~11 năm'],
     ['c5_dna', 'c5_pipette'], 2030)

canh(5, 'GIAI ĐOẠN 5 · PHÁN ĐOÁN', 'Khoảng 2030', 'Năm đến mười năm tới',
     'Phán đoán, chưa phải sự thật',
     'Từ đây là phán đoán của chúng tôi, không phải sự thật đã kiểm chứng. Trong năm đến mười năm tới, '
     'có thể máy tính và điện thoại cá nhân gần như chỉ còn bộ nhớ flash, còn đĩa cứng rút hẳn về trung tâm dữ liệu. '
     'Đĩa cứng chưa chết: chừng nào mỗi terabyte của nó còn rẻ hơn flash thì đám mây còn mua. '
     'Seagate nói công nghệ của họ mở đường tới ổ một trăm terabyte, nhưng không hẹn năm nào; đó mới là lộ trình. '
     'Điện thoại có lẽ không tăng chỗ chứa nhanh như trước, vì ảnh và phim ngày càng nằm trên đám mây. '
     'Khi đó câu hỏi không còn là máy bạn chứa được bao nhiêu, mà là ai đang giữ hộ bạn.',
     ['Phán đoán: máy cá nhân gần như chỉ còn flash',
      'Đĩa cứng lui về trung tâm dữ liệu',
      'Đích 100 TB là lộ trình, chưa có thật'],
     ['c5_dc', 'c4_ssd2'], 2030)

canh(5, 'GIAI ĐOẠN 5 · PHÁN ĐOÁN', 'Sau 2035', 'Bộ nhớ chia tầng theo tuổi dữ liệu',
     'Phán đoán xa, và điều kiện để nó sai',
     'Xa hơn nữa, phỏng đoán của chúng tôi là bộ nhớ sẽ chia tầng theo tuổi của dữ liệu. Thứ đang dùng nằm trong chip. '
     'Thứ thỉnh thoảng mới mở nằm trên đĩa và băng. Thứ phải giữ hàng thế kỷ, như hồ sơ, phim và kho tri thức, có thể được khắc vào thủy tinh. '
     'ADN, theo chúng tôi, khó rời phòng thí nghiệm trong mười năm tới, trừ khi tốc độ ghi tăng lên hàng nghìn lần. '
     'Phán đoán này sẽ sai nếu xuất hiện một vật liệu mới vừa nhanh, vừa rẻ, vừa bền cùng lúc. Chưa công nghệ nào trong phim làm được điều đó. '
     'Từ tấm bìa đến tấm kính, lần nào cũng là một cuộc đổi chác: được nhanh thì mất bền, được rẻ thì mất tuổi thọ.',
     ['Phán đoán: dữ liệu chia tầng theo tuổi',
      'Thủy tinh cho kho lưu trữ hàng thế kỷ',
      'Sai nếu có vật liệu nhanh, rẻ và bền'],
     ['c5_tape', 'c5_glass'], 2035)

# ══════════ KẾT ══════════
say, show = hai(
    'Còn một điều chắc chắn: cái bẫy electron nào cũng rò, đĩa nào cũng có ngày hỏng. Nên đừng giữ thứ quý ở chỉ một nơi. '
    'Và đây là câu hỏi dành cho bạn: nếu phải giữ một tấm ảnh suốt một trăm năm, bạn sẽ cất nó ở đâu? '
    'Hãy viết xuống phần bình luận.')
outro(say, title='Bạn nghĩ sao?', sub='Giữ một tấm ảnh 100 năm, bạn cất ở đâu?',
      media=['m0_phone', 'm0_card'], show=show)

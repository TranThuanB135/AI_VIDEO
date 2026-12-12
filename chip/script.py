# -*- coding: utf-8 -*-
"""
Kịch bản phim tài liệu "Câu chuyện con chip", 5 giai đoạn.
Mọi mốc thời gian, tên người và con số trong lời đọc đều phải kiểm chứng (nguồn ở research.md).
Dựng bằng engine chung:  python doc/run.py chip --vert

Lời đọc cố ý gọn: con số chi tiết nằm ở khối dữ kiện trên hình, không đọc hết ra miệng.
"""
from docfilm import conf, media, card, sc, outro

conf(
    title='CÂU CHUYỆN CON CHIP',
    sub='Từ cái bóng đèn đến giới hạn của nguyên tử',
    slug='cau-chuyen-con-chip',
    era=(1940, 2040),
    marks=[1945, 1947, 1958, 1965, 1971, 2000, 2026],
    # Giọng "Cừu Ngộ Đạo" qua 11max (tốn credit, xem doc/tts_11max.py).
    # Muốn quay lại edge-tts: voice='vi-VN-NamMinhNeural'
    voice='11max:minimax:4a8dd237-7f2d-4419-a48a-cfd6bfd1f914',
    tts_speed=1.0,
    rate='+16%',                 # chỉ còn dùng để ước lượng thời lượng trong check.py
    brand='Dealy',
    site='dealy.com.vn',
    logo='dealy-logo.svg',
    # Không xin like/share: Meta coi là câu tương tác và giảm phân phối video.
    cta=['Viết câu trả lời của bạn ở phần bình luận'],
    follow='THEO DÕI KÊNH',
)

media({
    # ── Giai đoạn 1: thời của bóng đèn ──
    'c1_eniac': ['File:Glen Beck and Betty Snyder program the ENIAC in building 328 at the '
                 'Ballistic Research Laboratory.jpg'],
    'c1_tube_change': ['File:ENIAC-changing a tube.jpg'],
    'c1_tubes': ['File:ENIAC Tubes (2585374699).jpg'],
    'c1_tube': ['File:RCA ’808’ Power Vacuum Tube.jpg'],
    # ── Giai đoạn 2: bóng bán dẫn ──
    'c2_first_transistor': ['File:A replica of the first working transistor 02.jpg'],
    'c2_three': ['File:Bardeen Shockley Brattain 1948.JPG'],
    'c2_shockley': ['File:Shockley.jpg'],
    'c2_shockley_board': ['File:William Shockley blackboard transistor (Vd304ks6545).jpg'],
    'c2_point_contact': ['File:С1А точечный '
                         'транзистор, '
                         'Пульсар 1956 (01).jpg'],
    'c2_germanium': ['File:Vintage IPRS Baneasa germanium transistors.jpg'],
    'c2_tr1': ['File:Vintage Regency TR-1 Transistor Radio, Mandarin Red, Made in the USA, '
               'Circa 1954, The World’s First Commercially Produced Transistor Radio '
               '(8543573706).jpg',
               'Regency TR-1 transistor radio'],
    'c2_tr1_ad': ['File:Vintage Brochure For The Regency TR-1 Transistor Radio (34515268072).jpg'],
    # ── Giai đoạn 3: mạch tích hợp ──
    'c3_kilby_ic': ['File:Replica IC.png'],
    'c3_kilby': ['File:TIPhippsWeaverBiardKilbyFischer.jpg'],
    'c3_noyce': ['File:Intel CEOs Gordon Moore and Robert Noyce in 1970.jpg'],
    'c3_fairchild': ['File:Fairchild ad Electronics-1958-08-15.jpg'],
    # Phai la anh RIENG Moore: anh Moore+Noyce 1970 gan nhu trung voi c3_noyce.
    'c3_moore': ['File:Former Intel CEO Gordon Moore in his cubicle.jpg'],
    'c3_moore_law': ['File:Moore’s Law Transistor Count 1970-2020.png',
                     'Moore law transistor count graph'],
    'c3_4004': ['File:The Intel 4004 CPU.png'],
    'c3_4004_die': ['File:Intel 4004 Chip Layout (29983532570).jpg'],
    'c3_4004_board': ['File:Intel 4004 on Busicom calculator circuit board.jpg'],
    # ── Giai đoạn 4: cuộc đua thu nhỏ ──
    'c4_wafer': ['File:Silicon wafer researcher.jpg'],
    'c4_wafer2': ['File:12-inch silicon wafer.jpg'],
    'c4_die': ['File:Intel Celeron D 340 (Prescott) (JPG).jpg'],
    'c4_die2': ['File:Winbond W83310DS Winbond Bus Termination Regulator (49826708753).png'],
    'c4_cleanroom': ['File:Reinraum BBS Automation Blaichach.jpg'],
    # Commons KHÔNG có ảnh máy EUV nào dùng lại được (ASML không mở giấy phép ảnh máy).
    # Dùng ảnh nhà máy ASML + thùng vận chuyển + thiết bị xử lý wafer. Xem README.
    'c4_asml': ['File:Bezoek ASML (13739923945).jpg'],
    'c4_asml_box': ['File:ASML air freight containers in Tainan May 2025 1.jpg'],
    'c4_tool': ['File:Wafertraksystem.jpg'],
    # Sơ đồ phẳng → vây → bọc quanh. Chỉ có bản chú thích tiếng Thổ (phạm vi công cộng).
    'c4_finfet': ['File:Planar MOSFET FinFET and GAAFET structure comparison horizontal tr.png'],
    'c4_finfet2': ['File:FinFET structure tr.png'],
    # ── Giai đoạn 5: giới hạn ──
    'c5_nano': ['File:Scanning transmission electron microscopy la07sr03mno.jpg'],
    'c5_nano2': ['File:Au atomic wire.jpg'],
    'c5_chiplet': ['File:Zen 2 vs Zen 3 CCD Layout.jpg'],
    'c5_gpu': ['File:Tesla NVIDIA GPU cluster (3707257190).jpg'],
    'c5_quantum': ['File:Dilution Fridge with Quantum Processors Enclosed 008 8K.png'],
    'c5_quantum2': ['File:IBM Quantum System One.jpg'],
    'c5_lab': ['File:Dr Thaddeus (Tadj) Asel focuses on the growth of oxide semiconductor '
               'materials such as Gallium Oxide to address the need for smaller and higher '
               'power electronics (8380318).jpg'],
})

# ══════════ MỞ ĐẦU ══════════
card('title', 0,
     'Chiếc điện thoại bạn đang cầm chứa một con chip. Bên trong nó có nhiều công tắc tí hon hơn cả số người đang sống '
     'trên Trái Đất. Chúng nhỏ tới mức không kính hiển vi thường nào nhìn thấy được. '
     'Đây là câu chuyện loài người học cách làm ra chúng, và về cái giới hạn chúng ta sắp chạm tới.',
     title='CÂU CHUYỆN\nCON CHIP', kicker='PHIM TÀI LIỆU CÔNG NGHỆ',
     sub='Từ cái bóng đèn đến giới hạn của nguyên tử',
     era='1945 — 2026', year_pos=1945,
     media=['c1_eniac', 'c1_tube', 'c2_first_transistor', 'c2_tr1', 'c3_4004', 'c5_nano'])

# ══════════ GIAI ĐOẠN 1 ══════════
card('chapter', 1, 'Giai đoạn một. Thời của những cái bóng đèn.',
     title='Thời của\nnhững cái bóng đèn', kicker='GIAI ĐOẠN MỘT',
     sub='Khi một chiếc máy tính chiếm trọn một căn phòng', era='1945 — 1947',
     media=['c1_eniac', 'c1_tubes', 'c1_tube_change'], year_pos=1945)

sc(1, 'GIAI ĐOẠN 1 · THỜI CỦA BÓNG ĐÈN', '1946', 'ENIAC',
   'Chiếc máy tính điện tử đa năng đầu tiên, nặng ba mươi tấn',
   'Tháng hai năm một nghìn chín trăm bốn mươi sáu, tại Đại học Pennsylvania, người ta vén tấm vải phủ một cỗ máy. '
   'Nó nặng ba mươi tấn. Nó chiếm một căn phòng rộng hơn một trăm sáu mươi mét vuông. Và nó ngốn điện bằng cả một khu phố nhỏ. '
   'Tên nó là ENIAC.',
   ['Nặng 30 tấn, chiếm hơn 160 m²',
    'Tiêu thụ 150 đến 174 kilowatt điện',
    '500.000 mối hàn, 70.000 điện trở'],
   ['c1_eniac', 'c1_tubes'], 1946,
   show='Tháng 2/1946, tại Đại học Pennsylvania, người ta vén tấm vải phủ một cỗ máy. '
        'Nó nặng 30 tấn. Nó chiếm một căn phòng rộng hơn 160 m². Và nó ngốn điện bằng cả một khu phố nhỏ. '
        'Tên nó là ENIAC.')

sc(1, 'GIAI ĐOẠN 1 · THỜI CỦA BÓNG ĐÈN', 'Đèn điện tử', 'Trái tim của cỗ máy',
   'Khoảng mười tám nghìn bóng đèn thủy tinh, mỗi bóng là một công tắc',
   'Thứ làm nên sức mạnh của ENIAC là khoảng mười tám nghìn bóng đèn điện tử. Mỗi bóng là một ống thủy tinh có dây tóc nung đỏ, '
   'và làm đúng một việc: đóng hoặc mở dòng điện. Đó chính là công tắc. '
   'Toàn bộ ngành máy tính, từ ngày đó tới hôm nay, chỉ là câu chuyện làm cho cái công tắc ấy nhỏ hơn.',
   ['Mỗi bóng đèn là một công tắc điện tử',
    'Nóng, cồng kềnh, tốn điện',
    'Cả ngành máy tính là cuộc đua thu nhỏ công tắc'],
   ['c1_tube', 'c1_tubes'], 1946,
   show='Thứ làm nên sức mạnh của ENIAC là khoảng 18.000 bóng đèn điện tử. Mỗi bóng là một ống thủy tinh có dây tóc nung đỏ, '
        'và làm đúng một việc: đóng hoặc mở dòng điện. Đó chính là công tắc. '
        'Toàn bộ ngành máy tính, từ ngày đó tới hôm nay, chỉ là câu chuyện làm cho cái công tắc ấy nhỏ hơn.')

sc(1, 'GIAI ĐOẠN 1 · THỜI CỦA BÓNG ĐÈN', 'Điểm yếu', 'Bóng đèn cháy, và máy dừng',
   'Trung bình chỉ chạy được 5,6 giờ là có lỗi',
   'Nhưng bóng đèn có một tật chí mạng: nó cháy. Cứ một hai ngày ENIAC lại mất một bóng, '
   'và đội kỹ thuật phải mò trong gần mười tám nghìn cái bóng giống hệt nhau. '
   'Một báo cáo đo đạc của quân đội Mỹ năm một nghìn chín trăm năm mươi lăm cho biết '
   'máy chạy trung bình năm phẩy sáu giờ thì gặp lỗi. '
   'Muốn mạnh hơn thì phải thêm bóng đèn. Mà càng thêm thì càng hay hỏng. Ngõ cụt.',
   ['Mất một bóng đèn mỗi 1-2 ngày',
    'Chạy trung bình 5,6 giờ thì gặp lỗi',
    'Càng mạnh thì càng hay hỏng — ngõ cụt'],
   ['c1_tube_change', 'c1_tubes'], 1947,
   show='Nhưng bóng đèn có một tật chí mạng: nó cháy. Cứ 1-2 ngày ENIAC lại mất một bóng, '
        'và đội kỹ thuật phải mò trong gần 18.000 cái bóng giống hệt nhau. '
        'Một báo cáo đo đạc của quân đội Mỹ năm 1955 cho biết máy chạy trung bình 5,6 giờ thì gặp lỗi. '
        'Muốn mạnh hơn thì phải thêm bóng đèn. Mà càng thêm thì càng hay hỏng. Ngõ cụt.')

# ══════════ GIAI ĐOẠN 2 ══════════
card('chapter', 2, 'Giai đoạn hai. Món quà Giáng sinh.',
     title='Món quà\nGiáng sinh', kicker='GIAI ĐOẠN HAI',
     sub='Thứ thay thế bóng đèn ra đời trong một phòng thí nghiệm', era='1947 — 1958',
     media=['c2_first_transistor', 'c2_three', 'c2_germanium'], year_pos=1947)

sc(2, 'GIAI ĐOẠN 2 · BÓNG BÁN DẪN', '16/12/1947', 'Bardeen và Brattain',
   'Lá vàng ép lên một phiến germani — và dòng điện được khuếch đại',
   'Ngày mười sáu tháng mười hai năm một nghìn chín trăm bốn mươi bảy, tại phòng thí nghiệm Bell ở New Jersey, '
   'John Bardeen và Walter Brattain ép hai mũi tiếp xúc bằng vàng lên một phiến germani. Dòng điện qua đó được khuếch đại. '
   'Cái vật xấu xí bằng nhựa, vàng và germani ấy làm đúng việc của một bóng đèn, nhưng không có dây tóc, và không cháy.',
   ['Bardeen lo lý thuyết, Brattain làm thực nghiệm',
    'Vật liệu: germani, lá vàng, nêm nhựa',
    'Làm được việc của bóng đèn mà không có dây tóc'],
   ['c2_first_transistor', 'c2_three'], 1947,
   show='Ngày 16/12/1947, tại phòng thí nghiệm Bell ở New Jersey, '
        'John Bardeen và Walter Brattain ép hai mũi tiếp xúc bằng vàng lên một phiến germani. Dòng điện qua đó được khuếch đại. '
        'Cái vật xấu xí bằng nhựa, vàng và germani ấy làm đúng việc của một bóng đèn, nhưng không có dây tóc, và không cháy.')

sc(2, 'GIAI ĐOẠN 2 · BÓNG BÁN DẪN', '23/12/1947', 'Món quà Giáng sinh',
   'Buổi trình diễn cho lãnh đạo Bell, hai ngày trước lễ',
   'Một tuần sau, họ đem nó trình diễn cho ban lãnh đạo. William Shockley, trưởng nhóm, '
   'gọi đó là một món quà Giáng sinh tuyệt vời. Đồng nghiệp John Pierce đặt cho nó cái tên sẽ đi vào lịch sử: transistor. '
   'Nhưng phải tới ngày ba mươi tháng sáu năm một nghìn chín trăm bốn mươi tám Bell mới họp báo công bố. '
   'Báo chí lúc đó gần như không để ý.',
   ['Trình diễn nội bộ ngày 23/12/1947',
    'Tên "transistor" do John Pierce đặt',
    'Công bố ra công chúng ngày 30/6/1948'],
   ['c2_three', 'c2_first_transistor'], 1948,
   show='Một tuần sau, họ đem nó trình diễn cho ban lãnh đạo. William Shockley, trưởng nhóm, '
        'gọi đó là "một món quà Giáng sinh tuyệt vời". Đồng nghiệp John Pierce đặt cho nó cái tên sẽ đi vào lịch sử: transistor. '
        'Nhưng phải tới 30/6/1948 Bell mới họp báo công bố. Báo chí lúc đó gần như không để ý.')

sc(2, 'GIAI ĐOẠN 2 · BÓNG BÁN DẪN', 'Chuyện công trạng', 'Ba người, một giải thưởng',
   'Bằng sáng chế chỉ ghi hai tên, nhưng giải Nobel trao cho cả ba',
   'Ở đây có một chi tiết ít người kể. Tấm bằng sáng chế của chiếc transistor đầu tiên chỉ ghi hai cái tên: '
   'Bardeen và Brattain. Shockley không có trong đó. Ông đáp lại bằng cách lao vào làm một mình, '
   'và chỉ một tháng sau đã nghĩ ra một kiểu transistor khác hẳn. Giải Nobel vật lý sau đó trao cho cả ba.',
   ['Bằng sáng chế đầu: chỉ Bardeen và Brattain',
    'Shockley nghĩ ra kiểu tiếp giáp tháng 1/1948',
    'Nobel Vật lý 1956 trao cho cả ba'],
   ['c2_shockley_board', 'c2_shockley'], 1956,
   show='Ở đây có một chi tiết ít người kể. Tấm bằng sáng chế của chiếc transistor đầu tiên chỉ ghi hai cái tên: '
        'Bardeen và Brattain. Shockley không có trong đó. Ông đáp lại bằng cách lao vào làm một mình, '
        'và chỉ một tháng sau đã nghĩ ra một kiểu transistor khác hẳn. Giải Nobel vật lý 1956 trao cho cả ba.')

sc(2, 'GIAI ĐOẠN 2 · BÓNG BÁN DẪN', '1951', 'Kiểu làm ra hàng loạt được',
   'Transistor tiếp giáp: một khối liền, không còn mũi tiếp xúc mong manh',
   'Và kiểu của Shockley mới là kiểu thắng. Chiếc đầu tiên có hai mũi kim loại ấn vào mặt vật liệu, '
   'một cấu trúc quá mong manh để sản xuất hàng loạt. Kiểu mới làm từ một khối bán dẫn liền. '
   'Từ đây, transistor không còn là thí nghiệm. Nó thành hàng hóa.',
   ['Mũi tiếp xúc cơ học: không sản xuất hàng loạt được',
    'Kiểu tiếp giáp làm từ một khối liền',
    'Bell công bố tháng 7/1951, bán ra 1952'],
   ['c2_point_contact', 'c2_germanium'], 1951,
   show='Và kiểu của Shockley mới là kiểu thắng. Chiếc đầu tiên có hai mũi kim loại ấn vào mặt vật liệu, '
        'một cấu trúc quá mong manh để sản xuất hàng loạt. Kiểu mới làm từ một khối bán dẫn liền. '
        'Từ đây, transistor không còn là thí nghiệm. Nó thành hàng hóa.')

sc(2, 'GIAI ĐOẠN 2 · BÓNG BÁN DẪN', '1952 — 1954', 'Ra khỏi phòng thí nghiệm',
   'Món đồ đầu tiên không phải cái radio, mà là một chiếc máy trợ thính',
   'Rất nhiều bài viết nói món đồ tiêu dùng đầu tiên dùng transistor là chiếc radio bỏ túi. Thật ra không phải. '
   'Món đầu tiên là một chiếc máy trợ thính, ra trước radio hai năm, giá hai trăm hai mươi chín đô la rưỡi. '
   'Chiếc Regency T R một giá chưa tới năm mươi đô, bên trong vỏn vẹn bốn transistor. '
   'Và lần đầu tiên người thường cầm được công nghệ này trong lòng bàn tay.',
   ['Món tiêu dùng đầu tiên: máy trợ thính Sonotone, 1952, giá 229,50 đô',
    'Regency TR-1 bán 1/11/1954, giá 49,95 đô',
    'Chỉ 4 transistor, bán hơn 100.000 chiếc'],
   ['c2_tr1', 'c2_tr1_ad'], 1954,
   show='Rất nhiều bài viết nói món đồ tiêu dùng đầu tiên dùng transistor là chiếc radio bỏ túi. Thật ra không phải. '
        'Món đầu tiên là một chiếc máy trợ thính Sonotone, ra trước radio 2 năm, giá 229,50 đô. '
        'Chiếc Regency TR-1 giá 49,95 đô, bên trong vỏn vẹn 4 transistor. '
        'Và lần đầu tiên người thường cầm được công nghệ này trong lòng bàn tay.')

# ══════════ GIAI ĐOẠN 3 ══════════
card('chapter', 3, 'Giai đoạn ba. Tất cả trên một miếng silic.',
     title='Tất cả trên\nmột miếng silic', kicker='GIAI ĐOẠN BA',
     sub='Mạch tích hợp, và một lời tiên đoán sống sáu mươi năm', era='1958 — 1971',
     media=['c3_kilby_ic', 'c3_moore_law', 'c3_4004'], year_pos=1958)

sc(3, 'GIAI ĐOẠN 3 · MẠCH TÍCH HỢP', '12/9/1958', 'Jack Kilby',
   'Cả một mạch điện nằm trong một miếng germani duy nhất',
   'Transistor giải được bài toán cái công tắc, nhưng sinh ra bài toán mới: '
   'muốn làm một cỗ máy thì phải hàn tay hàng nghìn con lại. '
   'Rồi ngày mười hai tháng chín năm một nghìn chín trăm năm mươi tám, tại Texas Instruments, '
   'Jack Kilby đặt cả một mạch điện vào trong một miếng germani duy nhất. '
   'Năm linh kiện, nối với nhau bằng những sợi dây vàng mảnh bay trên mặt chip.',
   ['Một miếng germani, không phải silic',
    '5 linh kiện: 1 transistor, 1 tụ, 3 điện trở',
    'Nối bằng dây vàng, hàn từng sợi'],
   ['c3_kilby_ic', 'c3_kilby'], 1958,
   show='Transistor giải được bài toán cái công tắc, nhưng sinh ra bài toán mới: '
        'muốn làm một cỗ máy thì phải hàn tay hàng nghìn con lại. '
        'Ngày 12/9/1958, tại Texas Instruments, Jack Kilby đặt cả một mạch điện vào trong một miếng germani duy nhất. '
        'Năm linh kiện, nối với nhau bằng những sợi dây vàng mảnh bay trên mặt chip.')

sc(3, 'GIAI ĐOẠN 3 · MẠCH TÍCH HỢP', '23/1/1959', 'Robert Noyce',
   'Tòa xử một người, giải Nobel trao người kia',
   'Nhưng cách của Kilby không làm hàng loạt được, vì từng sợi dây phải hàn bằng tay. '
   'Bốn tháng sau, ở Fairchild, Robert Noyce nghĩ ra cách khác: in luôn dây nối bằng kim loại lên lớp oxit silic, '
   'biến việc nối dây thành một bước của quy trình chế tạo. Hai công ty kiện nhau nhiều năm. Tòa xử Noyce thắng. '
   'Giải Nobel lại trao cho Kilby, vì khi đó Noyce đã mất.',
   ['Noyce ghi sổ tay ngày 23/1/1959',
    'Dây nối in trên lớp oxit — thành một bước sản xuất',
    'Tòa xử Noyce thắng; Nobel 2000 trao Kilby'],
   ['c3_noyce', 'c3_fairchild'], 1959,
   show='Nhưng cách của Kilby không làm hàng loạt được, vì từng sợi dây phải hàn bằng tay. '
        'Bốn tháng sau, ở Fairchild, Robert Noyce nghĩ ra cách khác: in luôn dây nối bằng kim loại lên lớp oxit silic, '
        'biến việc nối dây thành một bước của quy trình chế tạo. Hai công ty kiện nhau nhiều năm. Tòa xử Noyce thắng. '
        'Giải Nobel lại trao cho Kilby, vì khi đó Noyce đã mất.')

sc(3, 'GIAI ĐOẠN 3 · MẠCH TÍCH HỢP', '19/4/1965', 'Định luật Moore',
   'Một bài báo ngắn, và con số mười tám tháng mà Moore chưa từng nói',
   'Gordon Moore viết một bài ngắn trên một tạp chí ngành. Ông nhận xét số linh kiện trên một con chip '
   'đang gấp đôi mỗi năm, và đoán nhịp đó giữ được ít nhất mười năm. '
   'Mười năm sau, chính ông sửa lại: gấp đôi mỗi hai năm. '
   'Người đặt cái tên định luật Moore là Carver Mead, không phải Moore. '
   'Còn con số mười tám tháng mà cả thế giới trích dẫn? Moore nói thẳng: ông chưa bao giờ nói con số đó.',
   ['Bài gốc 19/4/1965: gấp đôi mỗi NĂM',
    'Năm 1975 Moore tự sửa thành mỗi 2 năm',
    'Tên "định luật Moore" do Carver Mead đặt',
    '18 tháng là của David House, và nói về hiệu năng'],
   ['c3_moore', 'c3_moore_law'], 1965,
   show='Ngày 19/4/1965, Gordon Moore viết một bài ngắn trên một tạp chí ngành. Ông nhận xét số linh kiện trên một con chip '
        'đang gấp đôi mỗi năm, và đoán nhịp đó giữ được ít nhất 10 năm. '
        'Mười năm sau, chính ông sửa lại: gấp đôi mỗi 2 năm. '
        'Người đặt cái tên "định luật Moore" là Carver Mead, không phải Moore. '
        'Còn con số 18 tháng mà cả thế giới trích dẫn? Moore nói thẳng: ông chưa bao giờ nói con số đó.')

sc(3, 'GIAI ĐOẠN 3 · MẠCH TÍCH HỢP', '15/11/1971', 'Intel 4004',
   'Trọn bộ xử lý của một chiếc máy tính, trên một con chip',
   'Sáu năm sau bài báo đó, Intel bán ra một con chip chứa trọn bộ xử lý của một chiếc máy tính. '
   'Nó tên là bốn nghìn lẻ bốn. Hai nghìn ba trăm transistor, nét vẽ rộng mười nghìn nanomet. '
   'Và nó không được làm cho máy tính: một hãng Nhật đặt hàng để đặt vào một chiếc máy tính tiền in giấy.',
   ['Ra mắt 15/11/1971',
    '2.300 transistor, nét vẽ 10 micromet = 10.000 nm',
    'Khách đặt là Busicom, cho máy tính tiền'],
   ['c3_4004', 'c3_4004_die', 'c3_4004_board'], 1971,
   show='Sáu năm sau bài báo đó, Intel bán ra một con chip chứa trọn bộ xử lý của một chiếc máy tính. '
        'Nó tên là 4004. 2.300 transistor, nét vẽ rộng 10.000 nm. '
        'Và nó không được làm cho máy tính: một hãng Nhật đặt hàng để đặt vào một chiếc máy tính tiền in giấy.')

# ══════════ GIAI ĐOẠN 4 ══════════
card('chapter', 4, 'Giai đoạn bốn. Cuộc đua xuống thang nanomet.',
     title='Cuộc đua xuống\nthang nanomet', kicker='GIAI ĐOẠN BỐN',
     sub='Năm mươi năm thu nhỏ, và hai lần ngành phải đổi hướng', era='1971 — 2025',
     media=['c4_wafer', 'c4_asml', 'c4_die'], year_pos=1974)

sc(4, 'GIAI ĐOẠN 4 · CUỘC ĐUA THU NHỎ', '1974', 'Vì sao thu nhỏ lại tốt',
   'Quy luật Dennard: nhỏ hơn thì ít điện hơn, nên nhiệt không tăng',
   'Vì sao thu nhỏ lại tốt? Robert Dennard ở I B M chỉ ra một quy luật đẹp: '
   'transistor càng nhỏ thì càng ít tốn điện, nên nhồi thêm vào cùng một diện tích mà nhiệt gần như không tăng. '
   'Suốt ba mươi năm, chip nhỏ hơn đồng nghĩa với nhanh hơn và mát hơn. Rồi quy luật đó vỡ.',
   ['Bài của Robert Dennard, IBM, tháng 10/1974',
    'Nhỏ hơn = ít điện hơn, nhiệt không tăng',
    'Vỡ dần từ 2007, hết hẳn khoảng 2012'],
   ['c4_wafer', 'c4_die'], 1974,
   show='Vì sao thu nhỏ lại tốt? Năm 1974, Robert Dennard ở IBM chỉ ra một quy luật đẹp: '
        'transistor càng nhỏ thì càng ít tốn điện, nên nhồi thêm vào cùng một diện tích mà nhiệt gần như không tăng. '
        'Suốt 30 năm, chip nhỏ hơn đồng nghĩa với nhanh hơn và mát hơn. Rồi quy luật đó vỡ.')

sc(4, 'GIAI ĐOẠN 4 · CUỘC ĐUA THU NHỎ', '10/2004', 'Bức tường xung nhịp',
   'Intel hủy con chip bốn gigahertz của chính mình',
   'Dấu hiệu đầu tiên rất công khai. Intel hủy con chip bốn gigahertz mà chính họ đã hứa, và dừng ở ba phẩy tám. '
   'Chip quá nóng. Từ đó ngành bỏ cuộc đua xung nhịp và chuyển sang nhồi nhiều nhân. '
   'Hơn hai mươi năm sau, con chip máy tính nhanh nhất của Intel mới đạt sáu phẩy hai. '
   'Nếu nhịp cũ còn giữ, đáng lẽ nó đã phải là hàng trăm.',
   ['10/2004: Intel hủy Pentium 4 bản 4 GHz',
    'Đỉnh một nhân dừng lại ở 3,8 GHz',
    'Hơn 20 năm sau mới đạt 6,2 GHz'],
   ['c4_die2', 'c4_die'], 2004,
   show='Dấu hiệu đầu tiên rất công khai. Tháng 10/2004, Intel hủy con chip 4 GHz mà chính họ đã hứa, và dừng ở 3,8. '
        'Chip quá nóng. Từ đó ngành bỏ cuộc đua xung nhịp và chuyển sang nhồi nhiều nhân. '
        'Hơn 20 năm sau, con chip máy tính nhanh nhất của Intel mới đạt 6,2 GHz. '
        'Nếu nhịp cũ còn giữ, đáng lẽ nó đã phải là hàng trăm.')

sc(4, 'GIAI ĐOẠN 4 · CUỘC ĐUA THU NHỎ', '2011', 'Dựng transistor đứng lên',
   'FinFET: cổng điều khiển bọc quanh ba mặt một cái vây',
   'Lần đổi hướng thứ hai là đổi hình dáng chính con transistor. Suốt bốn mươi năm nó là một cấu trúc phẳng. '
   'Rồi Intel dựng nó đứng lên thành một cái vây, và bọc cổng điều khiển quanh ba mặt. '
   'Lý do thì chính thông cáo của Intel nói ra: kích thước đã nhỏ tới mức các định luật vật lý trở thành rào cản.',
   ['Công bố 4/5/2011, ở tiến trình 22 nm',
    'Intel gọi Tri-Gate, giới kỹ thuật gọi FinFET',
    'Năm 2025 chuyển sang cổng bọc quanh bốn mặt'],
   ['c4_finfet', 'c4_finfet2'], 2011,
   show='Lần đổi hướng thứ hai là đổi hình dáng chính con transistor. Suốt 40 năm nó là một cấu trúc phẳng. '
        'Năm 2011, Intel dựng nó đứng lên thành một cái vây, và bọc cổng điều khiển quanh ba mặt. '
        'Lý do thì chính thông cáo của Intel nói ra: kích thước đã nhỏ tới mức các định luật vật lý trở thành rào cản.')

sc(4, 'GIAI ĐOẠN 4 · CUỘC ĐUA THU NHỎ', '2018 — 2019', 'Ánh sáng gần như tia X',
   'Một giọt thiếc bị bắn năm mươi nghìn lần mỗi giây',
   'Để vẽ được nét nhỏ như thế, ngành cần một loại ánh sáng mới. '
   'Người ta bắn laze vào một giọt thiếc đang bay, năm mươi nghìn lần mỗi giây, '
   'để nó bốc hơi và phát ra ánh sáng có bước sóng mười ba phẩy năm nanomet, gần như tia X. '
   'Trên cả thế giới chỉ một công ty làm được cái máy đó: A S M L của Hà Lan. '
   'Họ mất mười bảy năm và hơn sáu tỷ euro.',
   ['Bước sóng 13,5 nm — gần vùng tia X',
    'Laze bắn giọt thiếc 50.000 lần mỗi giây',
    'ASML: hãng duy nhất trên thế giới làm được'],
   ['c4_asml_box', 'c4_tool', 'c4_asml'], 2018,
   show='Để vẽ được nét nhỏ như thế, ngành cần một loại ánh sáng mới. '
        'Người ta bắn laze vào một giọt thiếc đang bay, 50.000 lần mỗi giây, '
        'để nó bốc hơi và phát ra ánh sáng bước sóng 13,5 nm — gần như tia X. '
        'Trên cả thế giới chỉ một công ty làm được cái máy đó: ASML của Hà Lan. '
        'Họ mất 17 năm và hơn 6 tỷ euro.')

sc(4, 'GIAI ĐOẠN 4 · CUỘC ĐUA THU NHỎ', 'Sự thật', 'Con số trên hộp không còn là kích thước',
   'Chính tổ chức vẽ lộ trình của ngành nói: ngành mới ở thế hệ mười tám nanomet',
   'Và đây là chỗ cần nói thật. Con số nanomet in trên hộp chip không còn là kích thước thật của bất cứ thứ gì. '
   'Nó từng là, cho tới giữa thập niên chín mươi. '
   'Sau đó mỗi thế hệ chỉ còn đặt tên bằng bảy mươi phần trăm tên thế hệ trước. '
   'Trên một con chip Intel từng gọi là hai mươi hai nanomet, cái cổng đo được hai mươi sáu, '
   'còn cái vây rộng tám. Không có chi tiết nào bằng hai mươi hai. '
   'Chính tổ chức vẽ lộ trình của ngành viết: ngành không ở thế hệ bảy hay mười nanomet, '
   'mà mới chỉ ở thế hệ mười tám nanomet.',
   ['Intel "22 nm": cổng 26 nm, vây rộng 8 nm',
    'Nhãn mỗi đời = 70% nhãn đời trước',
    'IEEE (IRDS): thực chất mới ở thế hệ 18 nm'],
   ['c4_cleanroom', 'c4_wafer2'], 2022,
   show='Và đây là chỗ cần nói thật. Con số nanomet in trên hộp chip không còn là kích thước thật của bất cứ thứ gì. '
        'Nó từng là, cho tới giữa thập niên 1990. '
        'Sau đó mỗi thế hệ chỉ còn đặt tên bằng 70% tên thế hệ trước. '
        'Trên một con chip Intel từng gọi là "22 nm", cái cổng đo được 26 nm, còn cái vây rộng 8 nm. '
        'Không có chi tiết nào bằng 22 nm. '
        'Chính tổ chức vẽ lộ trình của ngành (IRDS, thuộc IEEE) viết: ngành không ở thế hệ 7 hay 10 nm, '
        'mà mới chỉ ở thế hệ 18 nm.')

# ══════════ GIAI ĐOẠN 5 ══════════
card('chapter', 5, 'Giai đoạn năm. Chạm vào giới hạn.',
     title='Chạm vào\ngiới hạn', kicker='GIAI ĐOẠN NĂM',
     sub='Khi transistor nhỏ hơn một con virus', era='2025 — 2040',
     media=['c5_nano', 'c5_quantum', 'c5_chiplet'], year_pos=2026)

sc(5, 'GIAI ĐOẠN 5 · GIỚI HẠN', 'Thang đo', 'Nhỏ hơn một con virus',
   'Sợi tóc rộng gấp mười nghìn lần cái vây transistor',
   'Hãy thử hình dung. Sợi tóc của bạn rộng khoảng tám mươi nghìn nanomet. '
   'Cái vây transistor trong một con chip Intel rộng tám nanomet: nhỏ hơn sợi tóc cả mười nghìn lần, '
   'và nhỏ hơn cả một con virus. Một nguyên tử silic thì rộng chừng hai phần mười nanomet. '
   'Nghĩa là bề ngang cái vây đó chỉ còn chừng bốn mươi nguyên tử.',
   ['Sợi tóc: 80.000 đến 100.000 nm',
    'Vây transistor Intel 22 nm: rộng 8 nm',
    'Virus SARS-CoV-2: 50 đến 140 nm',
    'Một nguyên tử silic: khoảng 0,2 nm'],
   ['c5_nano', 'c4_die'], 2026,
   show='Hãy thử hình dung. Sợi tóc của bạn rộng khoảng 80.000 nm. '
        'Cái vây transistor trong một con chip Intel rộng 8 nm: nhỏ hơn sợi tóc cả 10.000 lần, '
        'và nhỏ hơn cả một con virus. Một nguyên tử silic thì rộng chừng 0,2 nm. '
        'Nghĩa là bề ngang cái vây đó chỉ còn chừng 40 nguyên tử.')

sc(5, 'GIAI ĐOẠN 5 · GIỚI HẠN', 'Vật lý', 'Electron xuyên qua cửa đã đóng',
   'Ở thang nguyên tử, transistor rò điện ngay cả khi đã tắt',
   'Ở thang đó, electron bắt đầu làm một việc kỳ lạ. Nó không còn bị cái cổng đang đóng chặn lại, mà xuyên thẳng qua. '
   'Transistor rò điện ngay cả khi đã tắt, và cái công tắc thôi không còn là công tắc nữa. '
   'Các mô phỏng đặt giới hạn này quanh mức mười nanomet trở xuống. '
   'So với cái vây tám nanomet ở trên: ngành không còn cách giới hạn bao xa.',
   ['Hiệu ứng xuyên hầm: electron qua cổng đã đóng',
    'Mô phỏng: giới hạn khoảng 3 đến 10 nm',
    'Đây là mô phỏng, chưa phải đo trên chip bán ra'],
   ['c5_nano2', 'c5_nano'], 2026,
   show='Ở thang đó, electron bắt đầu làm một việc kỳ lạ. Nó không còn bị cái cổng đang đóng chặn lại, mà xuyên thẳng qua. '
        'Transistor rò điện ngay cả khi đã tắt, và cái công tắc thôi không còn là công tắc nữa. '
        'Các mô phỏng đặt giới hạn này ở khoảng 3 đến 10 nm chiều dài cổng. '
        'So với cái vây 8 nm ở trên: ngành không còn cách giới hạn bao xa.')

sc(5, 'GIAI ĐOẠN 5 · GIỚI HẠN', 'Lối thoát', 'Hết thu nhỏ thì ghép lại',
   'Máy quang khắc chỉ in được một khung, nên chip to hơn phải chia ra',
   'Lối thoát đầu tiên không phải thu nhỏ thêm, mà là ghép lại. '
   'Máy quang khắc chỉ in được một khung cố định, nên không ai làm được con chip to hơn thế. '
   'Nvidia nói thẳng về con chip Blackwell của họ: đó là hai miếng đã chạm trần khung in, '
   'nối với nhau, và để máy nhìn thấy như một. '
   'A M D đi đường này từ năm hai nghìn mười chín, tách phần vào ra sang một miếng riêng '
   'làm trên tiến trình cũ, rẻ hơn.',
   ['Trần một lần in: 26 × 33 mm',
    'Blackwell: 2 đế nối nhau, hệ thấy như một GPU',
    'AMD tách phần vào/ra sang tiến trình rẻ hơn, từ 2019'],
   ['c5_chiplet', 'c5_gpu'], 2026,
   show='Lối thoát đầu tiên không phải thu nhỏ thêm, mà là ghép lại. '
        'Máy quang khắc chỉ in được một khung cỡ 26 × 33 mm, nên không ai làm được con chip to hơn thế. '
        'Nvidia nói thẳng về con chip Blackwell của họ: đó là hai miếng đã chạm trần khung in, '
        'nối với nhau, và để máy nhìn thấy như một. '
        'AMD đi đường này từ năm 2019, tách phần vào/ra sang một miếng riêng làm trên tiến trình cũ, rẻ hơn.')

sc(5, 'GIAI ĐOẠN 5 · GIỚI HẠN', 'Phía trước', 'Không ai biết chắc',
   'Vật liệu mỏng bằng vài lớp nguyên tử, và một cỗ máy khác hẳn',
   'Còn sau đó thì sao? Không ai biết chắc, và đó là điều trung thực nhất có thể nói. '
   'Các viện nghiên cứu đã dựng được transistor từ vật liệu mỏng bằng vài lớp nguyên tử. '
   'Lộ trình của họ đặt kiểu transistor xếp tầng vào khoảng năm hai nghìn ba mươi ba. '
   'Còn máy tính lượng tử thì không thay thế con chip thường: nó giải một lớp bài toán khác. '
   'Ngày sớm nhất mà chính I B M đưa ra cho một cỗ máy lượng tử dùng được là năm hai nghìn hai mươi chín.',
   ['Vật liệu 2D: 94% transistor chạy được, wafer 300 mm',
    'Viện imec: transistor xếp tầng khoảng năm 2033',
    'IBM: máy lượng tử chịu lỗi, mục tiêu 2029'],
   ['c5_lab', 'c5_quantum'], 2033,
   show='Còn sau đó thì sao? Không ai biết chắc, và đó là điều trung thực nhất có thể nói. '
        'Các viện nghiên cứu đã dựng được transistor từ vật liệu mỏng bằng vài lớp nguyên tử. '
        'Lộ trình của viện imec đặt kiểu transistor xếp tầng vào khoảng năm 2033. '
        'Còn máy tính lượng tử thì không thay thế con chip thường: nó giải một lớp bài toán khác. '
        'Ngày sớm nhất mà chính IBM đưa ra cho một cỗ máy lượng tử dùng được là năm 2029.')

sc(5, 'GIAI ĐOẠN 5 · GIỚI HẠN', 'Câu hỏi', 'Định luật Moore chết chưa?',
   'Ba lãnh đạo lớn của ngành, ba câu trả lời khác nhau',
   'Vậy định luật Moore chết chưa? Tổng giám đốc Nvidia nói nó đã hết, không còn gì phải bàn. '
   'Cựu tổng giám đốc Intel nói đã đến lúc đánh thức nó. '
   'Một lãnh đạo của T S M C nói ông không quan tâm nó sống hay chết, miễn là còn thu nhỏ được. '
   'Sự thật đo được thì giản dị hơn: mật độ vẫn tăng, nhưng chậm hơn, và transistor không còn rẻ dần đi. '
   'Từ một cái bóng đèn thủy tinh tới một cái vây rộng bốn mươi nguyên tử, loài người đã đi tám mươi năm. '
   'Đoạn đường còn lại ngắn hơn rất nhiều. '
   'Vậy theo bạn, cái chặn con chip lại cuối cùng sẽ là vật lý, hay là tiền?',
   ['Nvidia: "định luật Moore đã hết"',
    'Cựu CEO Intel: "đã đến lúc đánh thức nó"',
    'Đo được: vẫn tăng, nhưng chậm và không còn rẻ đi'],
   ['c3_moore_law', 'c5_quantum2'], 2026,
   show='Vậy định luật Moore chết chưa? Tổng giám đốc Nvidia nói nó đã hết, không còn gì phải bàn. '
        'Cựu tổng giám đốc Intel nói đã đến lúc đánh thức nó. '
        'Một lãnh đạo của TSMC nói ông không quan tâm nó sống hay chết, miễn là còn thu nhỏ được. '
        'Sự thật đo được thì giản dị hơn: mật độ vẫn tăng, nhưng chậm hơn, và transistor không còn rẻ dần đi. '
        'Từ một cái bóng đèn thủy tinh tới một cái vây rộng 40 nguyên tử, loài người đã đi 80 năm. '
        'Đoạn đường còn lại ngắn hơn rất nhiều. '
        'Vậy theo bạn, cái chặn con chip lại cuối cùng sẽ là vật lý, hay là tiền?')

# ══════════ KẾT ══════════
outro('Nếu bạn có câu trả lời cho câu hỏi đó, hãy viết xuống phần bình luận. '
      'Hẹn gặp lại ở tập tiếp theo về lịch sử công nghệ.',
      title='Bạn nghĩ sao?',
      sub='Vật lý, hay là tiền — cái nào chặn con chip lại trước?',
      media=['c1_tube', 'c5_nano'])

# Phần nguồn tư liệu KHÔNG hiện trong phim. Nguồn đầy đủ ở research.md và assets/credits.json.

# -*- coding: utf-8 -*-
"""
Kịch bản phim tài liệu "Hành trình của bàn phím", 5 giai đoạn.
Mọi mốc thời gian và tên người trong lời đọc đều đã kiểm chứng (nguồn ở research.md).
Dựng bằng engine chung:  python doc/run.py keyboard
"""
from docfilm import conf, media, card, sc, outro

conf(
    title='HÀNH TRÌNH CỦA BÀN PHÍM',
    sub='Từ ngòi bút đến suy nghĩ',
    slug='lich-su-ban-phim',
    era=(1400, 2045),
    marks=[1450, 1600, 1750, 1874, 1961, 1985, 2010, 2026],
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
    "c1_gutenberg": ["File:PrintMus 038.jpg"],
    "c1_manuscript": ["File:Illuminated letter 'S'(whole page inc. text) Wellcome L0041108.jpg"],
    "c1_movable_type": ["File:Metal movable type.jpg"],
    "c1_quill": ["File:Letter to Lord Castlereagh, discussing Indian debt, trade, etc. - DPLA - 4796bb5ea31ef104272f8a795f412417 (page 14).jpg"],
    "c1_scribe": ["File:Jean Miélot, Brussels.jpg"],
    "c2_patent": ["File:Drawing for a Typewriter - NARA - 595503 (page 1).jpg"],
    "c2_qwerty_old": ["File:QWERTY 1878.png"],
    "c2_remington2": ["File:Remington 2 typewriter keyboard.jpg"],
    "c2_sholes": ["File:Emancipation, with Christopher Sholes at typewriter.jpg"],
    "c2_sholes_glidden": ["File:The Sholes & Glidden Typewriter of 1873.jpg"],
    "c2_typewriter_keys": ["File:Adler Typewriter Keyboard Close-up.jpg"],
    "c3_appleii": ["File:Apple II typical configuration 1977.png"],
    "c3_buckling": ["File:Buckling spring comparison.jpg"],
    "c3_keypunch": ["File:Keypunch code plates, 026, 029.agr.jpg"],
    "c3_modelm": ["File:IBM Model M Spanish layout Keyboard.jpg"],
    "c3_selectric": ["File:IBM Selectric Typewriter.jpg"],
    "c3_teletype": ["File:ASR-33 1.jpg"],
    "c3_typeball": ["File:IBM Selectric typeball.jpg"],
    "c4_ergo": ["File:Microsoft Natural Ergonomic Keyboard 4000 and mouse.jpg"],
    "c4_ergo2": ["File:Kinesis Advantage 360 Wired.jpg"],
    "c4_mech_switch": ["File:Cherry MX Blue.jpg"],
    "c4_membrane": ["File:Membrane keyboard inside.jpg"],
    "c4_rgb": ["File:Split keyboard (IMG 20210503 145935).jpg"],
    "c4_switches": ["File:Cherry MX keyboard.jpg"],
    # c4_virtual -> anh tu chup man hinh Windows, giu nguyen file trong assets/
    "c4_wireless": ["File:Apple Magic Keyboard.jpg"],
    "c5_bci": ["File:BrainGate.jpg"],
    "c5_gesture": ["File:Gesture control of PC in Intel Perceptual Computing Lab.jpg"],
    "c5_projection": ["File:ProjectionKeyboard 2.jpg"],
    "c5_vr": ["File:HTC Vive Virtual Reality Headset and Controllers.jpg"],
})

# ══════════ MỞ ĐẦU ══════════
card('title', 0,
     'Mỗi ngày, hàng tỷ con người đặt tay lên cùng một thứ. Một mặt phẳng phủ đầy những ô vuông nhỏ, '
     'xếp theo một trật tự kỳ lạ mà gần như không ai thắc mắc vì sao. '
     'Đây là câu chuyện của vật dụng quen thuộc nhất, và cũng ít được để ý nhất, trong đời sống số: chiếc bàn phím.',
     title='HÀNH TRÌNH\nCỦA BÀN PHÍM', kicker='PHIM TÀI LIỆU CÔNG NGHỆ',
     sub='Từ ngòi bút chép tay đến giao diện não – máy tính',
     era='1400 — 2026', year_pos=1400,
     media=['c1_scribe', 'c2_sholes_glidden', 'c2_remington2', 'c3_selectric', 'c3_modelm', 'c4_rgb'],
     show='Mỗi ngày, hàng tỷ con người đặt tay lên cùng một thứ. Một mặt phẳng phủ đầy những ô vuông nhỏ, '
          'xếp theo một trật tự kỳ lạ mà gần như không ai thắc mắc vì sao. '
          'Đây là câu chuyện của vật dụng quen thuộc nhất, và cũng ít được để ý nhất, trong đời sống số: chiếc bàn phím.')

# ══════════ GIAI ĐOẠN 1 ══════════
card('chapter', 1, 'Giai đoạn một. Thế giới trước khi có bàn phím.',
     title='Thế giới trước\nkhi có bàn phím', kicker='GIAI ĐOẠN MỘT',
     sub='Khi mỗi con chữ đều phải được vẽ ra bằng tay', era='TRƯỚC 1450',
     media=['c1_scribe', 'c1_manuscript', 'c1_quill'], year_pos=1420)

sc(1, 'GIAI ĐOẠN 1 · TRƯỚC BÀN PHÍM', 'Trước thế kỷ 15', 'Người chép sách',
   'Mỗi bản sao là một lần viết lại toàn bộ bằng tay',
   'Trong phần lớn lịch sử loài người, muốn giữ lại một ý nghĩ thì chỉ có một cách: viết nó ra bằng tay. '
   'Người chép sách ngồi hàng tháng trời bên một cuốn sách duy nhất. Ngòi bút lông, mực tự pha, giấy da hoặc giấy thủ công. '
   'Mỗi bản sao là một lần viết lại từ đầu, từng chữ một.',
   ['Tốc độ chép tay phụ thuộc hoàn toàn vào người viết',
    'Mỗi bản sao là một lần chép lại toàn bộ',
    'Sai sót của người chép đi theo bản sao đó mãi mãi'],
   ['c1_scribe', 'c1_manuscript'], 1420)

sc(1, 'GIAI ĐOẠN 1 · TRƯỚC BÀN PHÍM', 'Khoảng 1450', 'Máy in chữ rời',
   'Johannes Gutenberg đưa chữ rời vào châu Âu',
   'Bước nhảy đầu tiên đến từ nghề in. Khi chữ rời bằng kim loại được đưa vào châu Âu khoảng giữa thế kỷ mười lăm, '
   'một trang chữ không còn phải vẽ lại nữa, mà được xếp từ những con chữ có sẵn. '
   'Nhưng đó vẫn là công việc của xưởng in. Một người bình thường, ngồi tại bàn của mình, vẫn chưa có cách nào tạo ra chữ in.',
   ['Chữ rời giúp nhân bản, nhưng chưa giúp soạn thảo',
    'Việc in vẫn thuộc về xưởng in chuyên nghiệp',
    'Cá nhân vẫn chỉ có ngòi bút'],
   ['c1_gutenberg', 'c1_movable_type'], 1450)

sc(1, 'GIAI ĐOẠN 1 · TRƯỚC BÀN PHÍM', 'Thế kỷ 19', 'Khoảng trống của thời đại',
   'Công việc giấy tờ tăng vọt, tốc độ viết tay thì không',
   'Đến thế kỷ mười chín, thế giới thay đổi rất nhanh. Thương mại, đường sắt, báo chí và bộ máy hành chính sinh ra một khối lượng giấy tờ khổng lồ. '
   'Nhưng tốc độ của bàn tay con người thì vẫn như cũ. Giữa nhu cầu và khả năng xuất hiện một khoảng trống. '
   'Và chính khoảng trống đó đã gọi ra một phát minh.',
   ['Nhu cầu văn bản tăng theo cấp số nhân',
    'Chữ viết tay khó đọc và khó thống nhất',
    'Cần một cách tạo chữ in ngay tại bàn làm việc'],
   ['c1_quill', 'c1_manuscript'], 1850)

# ══════════ GIAI ĐOẠN 2 ══════════
card('chapter', 2, 'Giai đoạn hai. Chiếc bàn phím đầu tiên.',
     title='Chiếc bàn phím\nđầu tiên', kicker='GIAI ĐOẠN HAI',
     sub='Milwaukee, 1866 — một thợ in và một cỗ máy đánh số trang',
     era='1866 — 1878', year_pos=1870,
     media=['c2_sholes', 'c2_patent', 'c2_sholes_glidden'])

sc(2, 'GIAI ĐOẠN 2 · MÁY ĐÁNH CHỮ', '1866', 'Christopher Latham Sholes',
   'Một thợ in ở Milwaukee, khởi đầu từ máy đánh số trang',
   'Năm một nghìn tám trăm sáu mươi sáu, tại Milwaukee, một thợ in và chủ báo tên Christopher Latham Sholes bắt tay vào một cỗ máy khiêm tốn: '
   'thiết bị in số trang cho sách và số sê-ri cho vé. Cùng ông là Samuel Soule, cũng là thợ in, và Carlos Glidden, một người mê cơ khí. '
   'Từ cỗ máy đánh số đó, cả ba nhận ra một khả năng lớn hơn nhiều.',
   ['Sholes là thợ in và chủ báo, không phải kỹ sư',
    'Cộng sự: Samuel W. Soule và Carlos S. Glidden',
    'Khởi đầu từ máy in số trang, không phải máy chữ'],
   ['c2_sholes'], 1866)

sc(2, 'GIAI ĐOẠN 2 · MÁY ĐÁNH CHỮ', '23 · 6 · 1868', 'Bằng sáng chế số 79.265',
   'Máy đánh chữ của Sholes, Glidden và Soule',
   'Ngày hai mươi ba tháng sáu năm một nghìn tám trăm sáu mươi tám, bằng sáng chế số bảy mươi chín nghìn hai trăm sáu mươi lăm được cấp cho ba người. '
   'Cỗ máy trong bằng sáng chế đó còn rất thô sơ. Nó chưa có phím cách, chưa có phím chuyển chữ hoa. '
   'Nhưng lần đầu tiên, việc tạo ra một con chữ in chỉ còn là động tác nhấn một phím.',
   ['Bằng sáng chế Hoa Kỳ số 79.265, cấp ngày 23/6/1868',
    'Bản đầu chưa có phím cách và chưa có phím Shift',
    'Nhấn một phím: một con chữ in hiện ra'],
   ['c2_patent', 'c2_typewriter_keys'], 1868)

sc(2, 'GIAI ĐOẠN 2 · MÁY ĐÁNH CHỮ', '1874', 'Sholes & Glidden Type Writer',
   'Remington đưa máy đánh chữ ra thị trường',
   'Phát minh là một chuyện, bán được lại là chuyện khác. Nhà đầu tư James Densmore đã thuyết phục công ty Remington, '
   'khi đó nổi tiếng về súng trường, nhận sản xuất cỗ máy này. Năm một nghìn tám trăm bảy mươi tư, chiếc Sholes và Glidden Type Writer được bán ra. '
   'Trong bốn năm sau đó, khoảng năm nghìn chiếc đã đến tay người dùng.',
   ['James Densmore thuyết phục Remington sản xuất',
    'Bán ra thị trường từ năm 1874',
    'Khoảng 5.000 máy được bán trong các năm 1874–1878'],
   ['c2_sholes_glidden'], 1874)

sc(2, 'GIAI ĐOẠN 2 · MÁY ĐÁNH CHỮ', '1878', 'Remington No. 2 và phím Shift',
   'Lần đầu một máy có cả chữ hoa và chữ thường',
   'Chiếc máy đầu tiên chỉ gõ được chữ hoa. Phải đến năm một nghìn tám trăm bảy mươi tám, với chiếc Remington số hai, '
   'người ta mới có cả chữ hoa lẫn chữ thường trên cùng một máy, nhờ một phím mà đến hôm nay ta vẫn dùng mỗi ngày: phím Shift. '
   'Rất nhiều thói quen gõ phím của chúng ta đã được định hình từ thời điểm đó.',
   ['Remington No. 2 ra mắt năm 1878',
    'Phím Shift cho phép gõ cả chữ hoa và chữ thường',
    'Nhiều quy ước bàn phím hôm nay bắt đầu từ đây'],
   ['c2_remington2'], 1878)

sc(2, 'GIAI ĐOẠN 2 · MÁY ĐÁNH CHỮ', 'Thế kỷ 19', 'Bố cục QWERTY',
   'Vì sao các chữ cái lại xếp lộn xộn như vậy?',
   'Còn một câu hỏi mà hầu như ai cũng từng thắc mắc: vì sao các chữ cái lại xếp theo thứ tự kỳ lạ QWERTY? '
   'Cách giải thích phổ biến nhất là để làm chậm người gõ, tránh kẹt thanh chữ. '
   'Nhưng cần nói rõ: đây là một giả thuyết còn tranh cãi. Các nhà nghiên cứu lịch sử vẫn chưa thống nhất vì sao Sholes chọn đúng cách sắp xếp này.',
   ['QWERTY ra đời cùng máy đánh chữ thế kỷ 19',
    'Giả thuyết phổ biến: tránh kẹt thanh chữ khi gõ nhanh',
    'Nguyên nhân thật sự vẫn đang được tranh luận'],
   ['c2_qwerty_old'], 1878)

# ══════════ GIAI ĐOẠN 3 ══════════
card('chapter', 3, 'Giai đoạn ba. Từ cơ khí sang điện tử.',
     title='Từ cơ khí\nsang điện tử', kicker='GIAI ĐOẠN BA',
     sub='Khi phím bấm rời khỏi thanh chữ và bước vào máy tính', era='1961 — 1996',
     media=['c3_keypunch', 'c3_selectric', 'c3_modelm'], year_pos=1961)

sc(3, 'GIAI ĐOẠN 3 · ĐIỆN VÀ ĐIỆN TỬ', '31 · 7 · 1961', 'IBM Selectric',
   'Quả cầu chữ thay cho hàng thanh chữ cơ khí',
   'Gần một thế kỷ sau Sholes, chiếc máy đánh chữ bước sang trang mới. Ngày ba mươi mốt tháng bảy năm một nghìn chín trăm sáu mươi mốt, '
   'IBM giới thiệu chiếc Selectric. Thay cho hàng thanh chữ hay kẹt nhau, Selectric dùng một quả cầu chữ xoay và nghiêng để đánh đúng ký tự. '
   'Cỗ máy này mất khoảng bảy năm để phát triển.',
   ['IBM Selectric ra mắt ngày 31/7/1961',
    'Quả cầu chữ thay cho hàng thanh chữ, không còn kẹt phím',
    'Khoảng 7 năm phát triển trước khi ra mắt'],
   ['c3_selectric', 'c3_typeball'], 1961)

sc(3, 'GIAI ĐOẠN 3 · ĐIỆN VÀ ĐIỆN TỬ', '1961 — 1986', 'Hơn 13 triệu máy',
   'Nhóm của Horace Beattie và thiết kế của Eliot Noyes',
   'Quả cầu chữ do nhóm kỹ sư của Horace Beattie phát triển, còn dáng vẻ bên ngoài là công trình của nhà thiết kế Eliot Noyes. '
   'Chỉ cần thay quả cầu là đổi được kiểu chữ, điều không máy cơ khí nào làm nổi. '
   'Đến năm một nghìn chín trăm tám mươi sáu, khi dòng máy này khép lại, hơn mười ba triệu chiếc Selectric đã được bán ra.',
   ['Nhóm kỹ sư của Horace "Bud" Beattie làm quả cầu chữ',
    'Eliot Noyes phụ trách thiết kế tổng thể',
    'Hơn 13 triệu máy bán ra tính đến năm 1986'],
   ['c3_typeball', 'c3_selectric'], 1970)

sc(3, 'GIAI ĐOẠN 3 · ĐIỆN VÀ ĐIỆN TỬ', 'Thập niên 1960 – 1970', 'Phím bấm gặp máy tính',
   'Máy điện báo và máy đục thẻ: cửa ngõ vào máy tính',
   'Cùng lúc đó, phím bấm bắt đầu rời khỏi giấy. Máy điện báo đánh chữ và máy đục thẻ đưa bàn phím trở thành cửa ngõ để con người nói chuyện với máy tính. '
   'Khác biệt rất lớn: bàn phím không còn gõ chữ lên giấy nữa, mà gửi tín hiệu điện vào một cỗ máy. '
   'Từ đây, bàn phím trở thành một thiết bị nhập liệu đúng nghĩa.',
   ['Máy điện báo và máy đục thẻ dùng phím để nhập dữ liệu',
    'Phím không còn tác động lên giấy, mà tạo tín hiệu điện',
    'Bàn phím trở thành thiết bị nhập liệu của máy tính'],
   ['c3_teletype', 'c3_keypunch'], 1968)

sc(3, 'GIAI ĐOẠN 3 · ĐIỆN VÀ ĐIỆN TỬ', '1971', 'Cơ chế lò xo oằn',
   'IBM đăng ký sáng chế buckling spring',
   'Năm một nghìn chín trăm bảy mươi mốt, IBM đăng ký sáng chế cho một cơ chế phím mang tên lò xo oằn, do Richard Hunter Harris đứng tên. '
   'Khi nhấn, chiếc lò xo bên trong oằn gập đột ngột, tạo ra cảm giác và tiếng động rất đặc trưng. '
   'Đây là lúc câu chuyện bàn phím chuyển từ việc gõ được chữ sang việc gõ như thế nào cho sướng tay.',
   ['Sáng chế lò xo oằn của IBM, năm 1971',
    'Người đứng tên sáng chế: Richard Hunter Harris',
    'Bắt đầu thời kỳ quan tâm tới cảm giác gõ'],
   ['c3_buckling', 'c3_modelm'], 1971)

sc(3, 'GIAI ĐOẠN 3 · ĐIỆN VÀ ĐIỆN TỬ', '1985', 'IBM Model M',
   'Chiếc bàn phím định hình bố cục dùng đến hôm nay',
   'Năm một nghìn chín trăm tám mươi lăm, IBM ra mắt bàn phím Enhanced Keyboard, mà giới chơi phím quen gọi là Model M. '
   'Bố cục của nó, với hàng phím chức năng trên cùng và cụm phím mũi tên hình chữ T ngược, chính là bố cục mà đa số bàn phím hôm nay vẫn theo. '
   'IBM ngừng sản xuất Model M năm một nghìn chín trăm chín mươi sáu, nhưng rất nhiều chiếc vẫn còn chạy tốt đến tận bây giờ.',
   ['IBM Enhanced Keyboard (Model M) ra mắt năm 1985',
    'Bố cục phím chức năng và mũi tên chữ T ngược còn dùng đến nay',
    'IBM ngừng sản xuất Model M năm 1996'],
   ['c3_modelm', 'c3_appleii'], 1985)

# ══════════ GIAI ĐOẠN 4 ══════════
card('chapter', 4, 'Giai đoạn bốn. Bàn phím hiện đại.',
     title='Bàn phím\nhiện đại', kicker='GIAI ĐOẠN BỐN',
     sub='Khi một thiết bị tách thành hàng trăm hình dạng khác nhau', era='1994 — NAY',
     media=['c4_switches', 'c4_ergo', 'c4_rgb'], year_pos=2000)

sc(4, 'GIAI ĐOẠN 4 · HIỆN ĐẠI', 'Tháng 10 · 1994', 'Microsoft Natural Keyboard',
   'Bàn phím uốn cong theo bàn tay, không bắt tay uốn theo phím',
   'Tháng mười năm một nghìn chín trăm chín mươi tư, Microsoft bán ra chiếc Natural Keyboard với giá chín mươi chín đô la. '
   'Bàn phím được tách đôi và uốn cong, để cổ tay người dùng không phải vặn vào trong. '
   'Đến cuối năm một nghìn chín trăm chín mươi bảy, hơn hai triệu chín trăm nghìn chiếc đã được bán. Ý tưởng công thái học từ đó bước vào số đông.',
   ['Ra mắt tháng 10/1994, giá 99 đô la',
    'Thiết kế tách đôi và uốn cong để cổ tay đỡ vặn',
    'Hơn 2,9 triệu chiếc bán ra tính đến cuối năm 1997'],
   ['c4_ergo', 'c4_ergo2'], 1994)

sc(4, 'GIAI ĐOẠN 4 · HIỆN ĐẠI', 'Ngày nay', 'Switch cơ và bàn phím màng',
   'Hai triết lý khác nhau cho cùng một thao tác nhấn',
   'Bên trong bàn phím hiện đại có hai hướng đi. Bàn phím màng dùng một lớp màng cao su, rẻ, êm và mỏng, nên phổ biến ở máy tính xách tay và văn phòng. '
   'Bàn phím cơ dùng một công tắc riêng cho từng phím, chia thành nhóm nhấn êm, nhóm có khấc và nhóm kêu lách cách. '
   'Chọn loại nào là chuyện sở thích và môi trường làm việc, không có loại nào đúng cho tất cả.',
   ['Bàn phím màng: rẻ, êm, mỏng, rất phổ biến',
    'Bàn phím cơ: mỗi phím một công tắc riêng',
    'Switch chia nhóm theo cảm giác: êm, có khấc, có tiếng'],
   ['c4_mech_switch', 'c4_membrane'], 2010)

sc(4, 'GIAI ĐOẠN 4 · HIỆN ĐẠI', 'Ngày nay', 'Không dây và tự ráp',
   'Bluetooth, sóng 2.4 GHz, và bàn phím do người dùng tự dựng',
   'Sợi dây cũng dần biến mất. Kết nối Bluetooth và sóng hai phẩy bốn gigahertz cho phép một bàn phím chuyển qua lại giữa máy tính, máy tính bảng và điện thoại. '
   'Cùng lúc đó, bàn phím trở thành món đồ cá nhân. Người dùng tự chọn switch, tự thay nút, tự ráp bố cục riêng cho bàn tay mình, '
   'và thêm đèn nền nếu muốn. Nó không còn là thiết bị mặc định đi kèm máy tính nữa.',
   ['Bluetooth và sóng 2.4 GHz: một bàn phím, nhiều thiết bị',
    'Người dùng tự chọn switch, tự thay nút, tự ráp bố cục',
    'Bàn phím thành món đồ cá nhân, không còn mặc định'],
   ['c4_wireless', 'c4_rgb'], 2015)

sc(4, 'GIAI ĐOẠN 4 · HIỆN ĐẠI', '2007 — nay', 'Bàn phím trở thành phần mềm',
   'Khi phím không còn hình hài vật lý',
   'Thay đổi lớn nhất của thời hiện đại lại đến từ những thiết bị không có bàn phím. Khi màn hình cảm ứng phổ biến từ năm hai nghìn lẻ bảy, '
   'bàn phím lần đầu mất đi hình hài vật lý và trở thành phần mềm: đổi được ngôn ngữ, đổi được kích thước, đoán từ tiếp theo và tự sửa lỗi chính tả. '
   'Ngày nay bàn phím ảo có mặt trên cả điện thoại lẫn máy tính, và với hàng tỷ người, đây mới là chiếc bàn phím họ dùng nhiều nhất.',
   ['Màn hình cảm ứng phổ biến từ năm 2007',
    'Bàn phím trở thành phần mềm, không còn phần cứng',
    'Có mặt trên cả điện thoại lẫn máy tính'],
   ['c4_virtual'], 2007)

# ══════════ GIAI ĐOẠN 5 ══════════
card('chapter', 5, 'Giai đoạn năm. Tương lai của bàn phím.',
     title='Tương lai\ncủa bàn phím', kicker='GIAI ĐOẠN NĂM',
     sub='Cái gì đã có thật, cái gì còn trong phòng thí nghiệm', era='HÔM NAY — ?',
     media=['c5_projection', 'c5_gesture', 'c5_vr'], year_pos=2026)

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Cần phân biệt', 'Ba mức độ khác nhau',
   'Đã có thật · Đang thử nghiệm · Mới là dự đoán',
   'Trước khi nói về tương lai, cần tách bạch ba thứ hay bị trộn lẫn. '
   'Thứ nhất là công nghệ đã có trên thị trường, ai cũng mua được. '
   'Thứ hai là công nghệ đang trong phòng thí nghiệm hoặc thử nghiệm lâm sàng, đã có kết quả đo được nhưng chưa bán đại trà. '
   'Thứ ba là dự đoán. Phần sau đây sẽ nói rõ mỗi thứ thuộc nhóm nào.',
   ['Đã có trên thị trường: mua được ngay hôm nay',
    'Đang thử nghiệm: có kết quả đo được, chưa bán rộng',
    'Dự đoán: chưa có bằng chứng, chỉ là khả năng'],
   ['c5_projection'], 2026)

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Đã có thật', 'Gõ phím trong không gian ảo',
   'Bàn phím chiếu laser, bàn phím trong kính thực tế ảo',
   'Nhóm đã có thật gồm bàn phím chiếu bằng laser lên mặt bàn, và bàn phím ảo trong kính thực tế ảo và thực tế tăng cường. '
   'Cả hai đều hoạt động được, nhưng đều vướng chung một vấn đề: không có phản hồi xúc giác. '
   'Ngón tay không cảm nhận được mình vừa chạm vào đâu, nên tốc độ gõ và độ chính xác thường thấp hơn hẳn bàn phím vật lý.',
   ['Bàn phím chiếu laser: đã bán trên thị trường',
    'Bàn phím ảo trong kính VR/AR: đã dùng được',
    'Điểm yếu chung: thiếu phản hồi xúc giác'],
   ['c5_projection', 'c5_vr'], 2026)

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Đã có thật', 'Giọng nói, cử chỉ và AI gợi ý',
   'Nhập liệu không cần chạm vào phím',
   'Cũng đã có thật là nhập liệu bằng giọng nói, và nhận diện cử chỉ tay bằng cảm biến. '
   'Cùng với đó là lớp trí tuệ nhân tạo gợi ý từ, viết nốt câu và sửa lỗi ngay khi ta đang gõ. '
   'Điều đáng chú ý là hướng này không thay thế bàn phím, mà làm giảm số phím ta phải bấm. Bàn phím vẫn ở đó, chỉ là ta chạm vào nó ít hơn.',
   ['Nhập bằng giọng nói: đã phổ biến trên mọi hệ điều hành',
    'Nhận diện cử chỉ tay bằng cảm biến: đã có thiết bị thật',
    'AI gợi ý từ làm giảm số phím phải bấm'],
   ['c5_gesture'], 2026)

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Tháng 3 · 2026', 'Gõ chữ bằng suy nghĩ',
   'Thử nghiệm BrainGate: 22 từ mỗi phút',
   'Và đây là nhóm đang thử nghiệm, với một kết quả rất cụ thể. Tháng ba năm hai nghìn không trăm hai mươi sáu, nhóm nghiên cứu BrainGate công bố trên tạp chí Nature Neuroscience '
   'một hệ thống đọc tín hiệu não từ ý định cử động ngón tay, rồi dịch thành chữ trên bàn phím QWERTY ảo. '
   'Một người tham gia đạt một trăm mười ký tự mỗi phút, tức khoảng hai mươi hai từ, với tỷ lệ sai từ một phẩy sáu phần trăm.',
   ['Công bố tháng 3/2026 trên Nature Neuroscience',
    'Giải mã ý định cử động ngón tay thành chữ',
    '110 ký tự mỗi phút ≈ 22 từ, sai từ 1,6%'],
   ['c5_bci'], 2030,
   show='Và đây là nhóm đang thử nghiệm, với một kết quả rất cụ thể. Tháng 3/2026, nhóm nghiên cứu BrainGate công bố trên tạp chí Nature Neuroscience '
        'một hệ thống đọc tín hiệu não từ ý định cử động ngón tay, rồi dịch thành chữ trên bàn phím QWERTY ảo. '
        'Một người tham gia đạt 110 ký tự mỗi phút, tức khoảng 22 từ, với tỷ lệ sai từ 1,6%.')

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Cần nói rõ', 'Đây chưa phải sản phẩm',
   'Thiết bị thử nghiệm, dành cho người mất khả năng vận động',
   'Nhưng phải nói rõ vài điều. Nghiên cứu đó thực hiện trên hai người tham gia, một người mắc bệnh xơ cứng teo cơ một bên và một người bị tổn thương tủy sống. '
   'Thiết bị được chính nhóm nghiên cứu gọi là thiết bị đang thử nghiệm, chưa được cấp phép như một sản phẩm. '
   'Và hai mươi hai từ mỗi phút vẫn chậm hơn nhiều so với một người gõ bàn phím bình thường.',
   ['Thử nghiệm trên 2 người tham gia',
    'Nhóm nghiên cứu gọi đây là thiết bị đang thử nghiệm',
    '22 từ/phút vẫn chậm hơn gõ phím thông thường'],
   ['c5_bci'], 2032,
   show='Nhưng phải nói rõ vài điều. Nghiên cứu đó thực hiện trên 2 người tham gia, một người mắc bệnh xơ cứng teo cơ một bên và một người bị tổn thương tủy sống. '
        'Thiết bị được chính nhóm nghiên cứu gọi là thiết bị đang thử nghiệm, chưa được cấp phép như một sản phẩm. '
        'Và 22 từ mỗi phút vẫn chậm hơn nhiều so với một người gõ bàn phím bình thường.')

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Câu hỏi cuối', 'Liệu bàn phím có biến mất?',
   'Một trăm năm mươi năm, và vẫn chưa có thứ gì thay thế được',
   'Vậy nên câu hỏi đặt ra ở đầu phim vẫn còn bỏ ngỏ. Liệu trong tương lai, con người còn cần một chiếc bàn phím vật lý để nói chuyện với máy tính hay không? '
   'Lịch sử một trăm năm mươi năm qua cho thấy một điều thú vị: mỗi lần có công nghệ mới, bàn phím không biến mất, nó chỉ đổi hình dạng. '
   'Từ thanh chữ sang quả cầu, từ quả cầu sang công tắc, từ công tắc sang mặt kính.',
   ['Mỗi lần có công nghệ mới, bàn phím đổi hình dạng',
    'Từ thanh chữ → quả cầu → công tắc → mặt kính',
    'Chưa lần nào nó thật sự biến mất'],
   ['c2_sholes_glidden', 'c4_rgb'], 2035)

sc(5, 'GIAI ĐOẠN 5 · TƯƠNG LAI', 'Kết', 'Thứ khó thay thế nhất',
   'Không phải hàng phím, mà là cảm giác chắc chắn khi ngón tay chạm xuống',
   'Có lẽ thứ khó thay thế nhất không phải là hàng phím, mà là cảm giác chắc chắn khi ngón tay chạm xuống và biết chính xác điều gì vừa xảy ra. '
   'Chừng nào chưa có công nghệ nào mang lại cảm giác đó, chiếc bàn phím mà Christopher Latham Sholes để lại một trăm năm mươi năm trước '
   'vẫn sẽ còn nằm trên bàn làm việc của chúng ta.',
   ['Khó thay thế nhất là phản hồi xúc giác',
    'Ngón tay cần biết chắc thao tác đã được ghi nhận',
    'Di sản của Sholes vẫn còn trên mọi bàn làm việc'],
   ['c4_rgb', 'c2_sholes'], 2040)

# ══════════ KÊU GỌI TƯƠNG TÁC ══════════
outro('Nếu bạn có câu trả lời cho câu hỏi đó, hãy viết xuống phần bình luận. '
      'Hẹn gặp lại ở tập tiếp theo về lịch sử công nghệ.',
      title='Bạn nghĩ sao?',
      sub='Liệu con người còn cần một chiếc bàn phím vật lý?',
      media=['c2_sholes_glidden', 'c4_rgb'])

# Phần nguồn tư liệu KHÔNG hiện trong phim (chủ dự án yêu cầu bỏ 20 giây cuối).
# Nguồn đầy đủ ở research.md và assets/credits.json.

# -*- coding: utf-8 -*-
"""
Kịch bản "Câu chuyện camera điện thoại: cỗ máy đoán" — bản 2 (viết lại theo góp ý "chưa sâu sắc").
Câu hỏi xuyên suốt: một tấm ảnh là ĐO hay là ĐOÁN?
Bốn tầng: đếm hạt sáng → lấy màu → bức tường vật lý → cộng và vẽ.
Mỗi cảnh: vướng gì → ý tưởng đột phá → CƠ CHẾ chạy ra sao → để lại vấn đề gì.
Mọi dữ kiện có nguồn trong research.md.  Dựng:  cd doc && python run.py ../camera
Trạng thái: CHỜ CHỦ DỰ ÁN DUYỆT. Giọng chưa tạo, phim chưa dựng.
"""
import docfilm
from docfilm import conf, media, card, sc, outro

conf(
    title='CÂU CHUYỆN CAMERA ĐIỆN THOẠI',
    sub='Cỗ máy đoán trong túi bạn',
    slug='cau-chuyen-camera',
    era=(1905, 2030),
    marks=[1905, 1969, 1975, 2008, 2016, 2018, 2023],
    brand='Dealy',
    site='dealy.com.vn',
    logo='dealy-logo.svg',
)

# Tên file chính xác trên Wikimedia Commons.
media({
    'm0_module': ['File:SAMSUNG Galaxy S22 Ultra REAR CAMERA MODULES.jpg'],
    'm0_bayer': ['File:Colour Sensor Macro.jpg'],
    'm0_moon': ['File:FullMoon2010.jpg'],
    'c1_einstein': ['File:Albert Einstein 1921 by F Schmutzer.jpg'],
    'c1_ccd': ['File:Ccd-sensor.jpg'],
    'c1_ccd_module': ['File:Sony-CCD-V5000E-CCD-sensor-module-front-view.jpg'],
    'c1_nobel': ['File:Nobel Prize 2009-Press Conference KVA-19.jpg'],
    'c1_sasson': ['File:Kodak Sasson BL.jpg'],
    'c1_film': ['File:2015 04 08 009 Analogfilme.jpg'],
    'c2_prism': ['File:3CCD sensors and separation prism.jpg'],
    'c2_pixels': ['File:Пиксели матрицы видеорегистратора.jpg'],
    'c2_bayer_pattern': ['File:Bayer pattern on sensor.svg'],
    'c2_garden': ['File:Normal and Bayer Filter (120px-Colorful spring garden).png'],
    'c2_curves': ['File:Spectral sensitivity curves of human photoreceptors.jpg'],
    'c2_eye': ['File:Eye (Retina + Sclera).jpg'],
    'c3_noise': ['File:Strawberries ISO denoise test, ISO 12800 photo untouched JPEG from camera.jpg'],
    'c3_noise_cmp': ['File:Noise comparison NIND shells 200-5000-H2.jpg'],
    'c3_cmos': ['File:CMOS image sensor chip-scale package top.jpg'],
    'c3_sensor_edge': ['File:Edge of CMOS image sensor chip-scale package.jpg'],
    'c3_cmos_side': ['File:CMOS image sensor chip-scale package oblique.jpg'],
    'c3_n808': ['File:Nokia Lumia 1020 vs. Nokia 808 PureView.jpg'],
    'c3_n808_lens': ['File:FJM88NL Nokia 808 lens.JPG'],
    'c4_night': ['File:Ryerson Quad at night 1 (39072530211).jpg'],
    'c4_night2': ['File:Ryerson Quad at night 2 (39041657082).jpg'],
    'c4_pixel3': ['File:Google Logo on Pixel 3 XL Android Phone (46195395115).jpg'],
    'c4_moon_tele': ['File:Full Moon Luc Viatour.jpg'],
    'c4_s23': ['File:Back of the Samsung Galaxy S23.jpg'],
    'c4_leica': ['File:Leica M11 with Summicron-M 50mm F2 lens.jpg'],
    'c4_pixel9': ['File:Google Pixel 9 Pro XL (back).jpg'],
})

# ══════════ MỞ ĐẦU ══════════
card('title', 0,
     'Hai phần ba màu trong tấm ảnh bạn vừa chụp là do máy đoán ra. '
     'Không phải lỗi, mà là thiết kế. Và đó mới chỉ là lần đoán đầu tiên. '
     'Câu hỏi của phim này: một tấm ảnh là đo được, hay là đoán ra?',
     title='MÀU TRONG ẢNH\n<span style="color:#ffe600">2/3 LÀ ĐOÁN</span>', kicker='CAMERA ĐIỆN THOẠI CỦA BẠN',
     sub='Ảnh là đo, hay là đoán?', era='1905 — 2026', year_pos=1905,
     media=['m0_bayer', 'm0_module', 'm0_moon'])
docfilm.S[-1]['instant'] = True

# ══════════ TẦNG 1: ĐẾM HẠT SÁNG ══════════
card('chapter', 1, 'Tầng thứ nhất. Đếm hạt sáng.',
     title='Đếm hạt sáng', kicker='TẦNG THỨ NHẤT',
     sub='Biến ánh sáng thành những con số', era='1905 — 1975',
     media=['c1_einstein', 'c1_ccd', 'c1_sasson'], year_pos=1905)

sc(1, 'TẦNG 1 · ĐẾM HẠT SÁNG', '1905', 'Ánh sáng đến từng hạt',
   'Vì sao một điểm ảnh biết đếm',
   'Chiếu ánh sáng vào kim loại, electron bật ra. Lạ ở chỗ: ánh sáng đỏ rất mạnh vẫn không bật nổi một electron nào, '
   'còn ánh sáng xanh yếu ớt thì bật được ngay. Năm một nghìn chín trăm linh năm, Einstein giải thích: ánh sáng đến theo từng gói, '
   'mỗi gói đưa hết năng lượng cho một electron, và gói nào không đủ năng lượng thì dù đông đến mấy cũng vô ích. '
   'Giải Nobel của ông là cho phát hiện này, không phải cho thuyết tương đối. Miếng silic trong camera làm đúng điều ấy: '
   'một hạt sáng tới, một electron được giải phóng. Điểm ảnh, thực chất, là một cái máy đếm hạt sáng.',
   ['Ánh sáng đến theo từng gói năng lượng',
    'Mỗi gói đủ mạnh giải phóng một electron',
    'Điểm ảnh = máy đếm hạt sáng'],
   ['c1_einstein', 'c1_ccd'], 1905,
   show='Chiếu ánh sáng vào kim loại, electron bật ra. Lạ ở chỗ: ánh sáng đỏ rất mạnh vẫn không bật nổi một electron nào, '
        'còn ánh sáng xanh yếu ớt thì bật được ngay. Năm 1905, Einstein giải thích: ánh sáng đến theo từng gói, '
        'mỗi gói đưa hết năng lượng cho một electron, và gói nào không đủ năng lượng thì dù đông đến mấy cũng vô ích. '
        'Giải Nobel của ông là cho phát hiện này, không phải cho thuyết tương đối. Miếng silic trong camera làm đúng điều ấy: '
        'một hạt sáng tới, một electron được giải phóng. Điểm ảnh, thực chất, là một cái máy đếm hạt sáng.')

sc(1, 'TẦNG 1 · ĐẾM HẠT SÁNG', '1969', 'Bộ nhớ biến thành máy ảnh',
   'CCD ra đời để cạnh tranh về bộ nhớ, không phải để chụp ảnh',
   'Đếm được rồi, còn phải đọc ra. Hàng triệu ô, mà dây nối chỉ có hạn. Lời giải đến từ một chuyện bất ngờ: '
   'năm một nghìn chín trăm sáu mươi chín, phòng thí nghiệm Bell cần một loại bộ nhớ bằng bán dẫn để cạnh tranh với bộ nhớ từ tính. '
   'Willard Boyle và George Smith ngồi bên bảng đen cỡ một tiếng, và vẽ ra một hàng tụ điện tí hon trên silic. '
   'Mỗi tụ giữ một gói điện tích. Đổi điện áp theo nhịp, gói điện tích được chuyền sang tụ bên cạnh, như chuyền xô nước. '
   'Thứ làm ra để nhớ chữ số, hóa ra cũng nhớ được ánh sáng. Họ nhận giải Nobel bốn mươi năm sau.',
   ['Ban đầu: bộ nhớ bán dẫn, không phải máy ảnh',
    'Hàng tụ giữ điện tích, chuyền từng nhịp',
    'Nobel 2009 cho Boyle và Smith'],
   ['c1_nobel', 'c1_ccd_module'], 1969,
   show='Đếm được rồi, còn phải đọc ra. Hàng triệu ô, mà dây nối chỉ có hạn. Lời giải đến từ một chuyện bất ngờ: '
        'năm 1969, phòng thí nghiệm Bell cần một loại bộ nhớ bằng bán dẫn để cạnh tranh với bộ nhớ từ tính. '
        'Willard Boyle và George Smith ngồi bên bảng đen cỡ một tiếng, và vẽ ra một hàng tụ điện tí hon trên silic. '
        'Mỗi tụ giữ một gói điện tích. Đổi điện áp theo nhịp, gói điện tích được chuyền sang tụ bên cạnh, như chuyền xô nước. '
        'Thứ làm ra để nhớ chữ số, hóa ra cũng nhớ được ánh sáng. Họ nhận giải Nobel 40 năm sau.')

sc(1, 'TẦNG 1 · ĐẾM HẠT SÁNG', '1975', 'Cái máy nướng bánh biết chụp ảnh',
   'Máy ảnh số cầm tay đầu tiên, và công ty không muốn nó',
   'Năm một nghìn chín trăm bảy mươi lăm, kỹ sư trẻ Steve Sasson ở Kodak ghép cảm biến ấy thành một chiếc máy ảnh. '
   'Nó to cỡ cái máy nướng bánh, nặng ba ký sáu, ảnh đen trắng mỗi chiều một trăm điểm. '
   'Chụp mất một phần hai mươi giây, nhưng ghi vào băng cát-xét mất tới hai mươi ba giây. '
   'Lãnh đạo Kodak xem xong và nói họ không thấy thị trường. Công ty đang sống khỏe nhờ bán phim, và thứ này thì không cần phim. '
   'Gần bốn mươi năm sau, tháng một năm hai nghìn không trăm mười hai, Kodak nộp đơn xin bảo hộ phá sản.',
   ['Ảnh 100 × 100 điểm, máy nặng 3,6 kg',
    'Chụp 1/20 giây, ghi vào băng 23 giây',
    '1/2012: Kodak xin bảo hộ phá sản'],
   ['c1_sasson', 'c1_film'], 1975,
   show='Năm 1975, kỹ sư trẻ Steve Sasson ở Kodak ghép cảm biến ấy thành một chiếc máy ảnh. '
        'Nó to cỡ cái máy nướng bánh, nặng 3,6 kg, ảnh đen trắng mỗi chiều 100 điểm. '
        'Chụp mất một phần hai mươi giây, nhưng ghi vào băng cát-xét mất tới 23 giây. '
        'Lãnh đạo Kodak xem xong và nói họ không thấy thị trường. Công ty đang sống khỏe nhờ bán phim, và thứ này thì không cần phim. '
        'Gần 40 năm sau, tháng 1/2012, Kodak nộp đơn xin bảo hộ phá sản.')

# ══════════ TẦNG 2: LẤY MÀU ══════════
card('chapter', 2, 'Tầng thứ hai. Lấy màu.',
     title='Ba cách lấy màu', kicker='TẦNG THỨ HAI',
     sub='Điểm ảnh chỉ đếm, không biết màu', era='1975 — nay',
     media=['c2_prism', 'm0_bayer', 'c2_garden'], year_pos=1975)

sc(2, 'TẦNG 2 · LẤY MÀU', 'Ba con đường', 'Chọn cách nào để có màu',
   'Tách ánh sáng, xếp lớp, hay rải bộ lọc',
   'Có một vấn đề: điểm ảnh chỉ đếm hạt sáng, không biết hạt đó màu gì. Có ba cách để có màu. '
   'Cách một: ba cảm biến riêng cho ba màu, dùng lăng kính tách ánh sáng. Chuẩn nhất, nhưng to và đắt, hợp máy quay chuyên nghiệp hơn điện thoại. '
   'Cách hai: xếp ba lớp lên nhau, vì silic hút ánh sáng xanh ở nông, ánh sáng đỏ ở sâu. Hãng Foveon từng bán cảm biến kiểu này, màu hơi lẫn vào nhau. '
   'Cách ba, của Bryce Bayer ở Kodak, bằng sáng chế năm một nghìn chín trăm bảy mươi sáu: một cảm biến, phủ mảnh lọc đỏ, lục, lam xen kẽ. '
   'Cách này vứt bỏ phần lớn ánh sáng ở mỗi điểm, vậy mà thắng, vì rẻ và gọn.',
   ['Ba cảm biến + lăng kính: đắt, cồng kềnh',
    'Xếp ba lớp theo độ sâu: màu dễ lẫn',
    'Lưới Bayer (1976): một chip, rẻ, thắng'],
   ['c2_prism', 'c2_bayer_pattern'], 1976,
   show='Có một vấn đề: điểm ảnh chỉ đếm hạt sáng, không biết hạt đó màu gì. Có ba cách để có màu. '
        'Cách một: ba cảm biến riêng cho ba màu, dùng lăng kính tách ánh sáng. Chuẩn nhất, nhưng to và đắt, hợp máy quay chuyên nghiệp hơn điện thoại. '
        'Cách hai: xếp ba lớp lên nhau, vì silic hút ánh sáng xanh ở nông, ánh sáng đỏ ở sâu. Hãng Foveon từng bán cảm biến kiểu này, màu hơi lẫn vào nhau. '
        'Cách ba, của Bryce Bayer ở Kodak, bằng sáng chế năm 1976: một cảm biến, phủ mảnh lọc đỏ, lục, lam xen kẽ. '
        'Cách này vứt bỏ phần lớn ánh sáng ở mỗi điểm, vậy mà thắng, vì rẻ và gọn.')

sc(2, 'TẦNG 2 · LẤY MÀU', 'Cơ chế đoán', 'Hai màu còn lại từ đâu ra',
   'Demosaic: nhìn hàng xóm, đi theo hướng của cạnh',
   'Với lưới Bayer, mỗi ô chỉ đo một màu, một nửa số ô là lục vì mắt người nhạy nhất với màu ấy. Ô đỏ muốn biết lục và lam của mình thì phải hỏi hàng xóm. '
   'Cách ngây thơ là lấy trung bình bốn ô quanh nó, nhưng như thế sẽ làm nhòe mọi đường viền. '
   'Cách khôn hơn: xem trước đường viền chạy theo hướng nào, rồi chỉ lấy trung bình dọc theo nó, không bao giờ băng qua. '
   'Đo một, đoán hai: đó là hai phần ba ở đầu phim. Đoán được vì màu trong đời thường đổi từ từ. '
   'Gặp sọc quá mịn thì máy đoán trật, hiện lên vân cầu vồng không có thật, nên nhiều máy ảnh cố ý làm nhòe nhẹ ảnh để tránh.',
   ['Mỗi ô đo 1 màu, đoán 2 màu',
    'Lấy trung bình dọc theo cạnh, không băng qua',
    'Sọc quá mịn: sinh vân màu giả'],
   ['c2_garden', 'c2_pixels'], 1976, fx='bayer',
   show='Với lưới Bayer, mỗi ô chỉ đo một màu, một nửa số ô là lục vì mắt người nhạy nhất với màu ấy. Ô đỏ muốn biết lục và lam của mình thì phải hỏi hàng xóm. '
        'Cách ngây thơ là lấy trung bình bốn ô quanh nó, nhưng như thế sẽ làm nhòe mọi đường viền. '
        'Cách khôn hơn: xem trước đường viền chạy theo hướng nào, rồi chỉ lấy trung bình dọc theo nó, không bao giờ băng qua. '
        'Đo một, đoán hai: đó là hai phần ba ở đầu phim. Đoán được vì màu trong đời thường đổi từ từ. '
        'Gặp sọc quá mịn thì máy đoán trật, hiện lên vân cầu vồng không có thật, nên nhiều máy ảnh cố ý làm nhòe nhẹ ảnh để tránh.')

sc(2, 'TẦNG 2 · LẤY MÀU', 'Điều ít ai nghĩ tới', 'Mắt bạn cũng đoán',
   'Võng mạc cũng là một lưới lấy mẫu thưa',
   'Nghe có vẻ gian lận, nhưng mắt bạn cũng làm gần như thế. Võng mạc có ba loại tế bào cảm thụ màu, mỗi loại nhạy với một vùng ánh sáng, '
   'rải xen nhau. Ở chính giữa điểm nhìn rõ nhất, hai loại đỏ và lục nằm lẫn lộn ngẫu nhiên. '
   'Còn loại nhạy với màu lam thì chỉ chiếm vài phần trăm, có tài liệu nói là gần như vắng hẳn. '
   'Vậy mà bạn không thấy lỗ hổng màu lam nào trong thế giới. Máy ảnh không bịa nhiều hơn mắt. '
   'Điều khác là mắt có não lo phần còn lại, và máy ảnh phải có phần mềm.',
   ['Võng mạc: ba loại tế bào, rải xen kẽ',
    'Ở trung tâm, tế bào lam chỉ vài phần trăm',
    'Mắt cũng lấy mẫu thưa, rồi lấp chỗ trống'],
   ['c2_eye', 'c2_curves'], 2000,
   show='Nghe có vẻ gian lận, nhưng mắt bạn cũng làm gần như thế. Võng mạc có ba loại tế bào cảm thụ màu, mỗi loại nhạy với một vùng ánh sáng, '
        'rải xen nhau. Ở chính giữa điểm nhìn rõ nhất, hai loại đỏ và lục nằm lẫn lộn ngẫu nhiên. '
        'Còn loại nhạy với màu lam thì chỉ chiếm vài phần trăm, có tài liệu nói là gần như vắng hẳn. '
        'Vậy mà bạn không thấy lỗ hổng màu lam nào trong thế giới. Máy ảnh không bịa nhiều hơn mắt. '
        'Điều khác là mắt có não lo phần còn lại, và máy ảnh phải có phần mềm.')

# ══════════ TẦNG 3: BỨC TƯỜNG VẬT LÝ ══════════
card('chapter', 3, 'Tầng thứ ba. Bức tường vật lý.',
     title='Bức tường vật lý', kicker='TẦNG THỨ BA',
     sub='Khi điểm ảnh nhỏ hơn cả ánh sáng', era='2008 — nay',
     media=['c3_noise', 'c3_cmos', 'c3_sensor_edge'], year_pos=2008)

sc(3, 'TẦNG 3 · BỨC TƯỜNG VẬT LÝ', 'Giới hạn', 'Ánh sáng rơi như mưa',
   'Nhiễu hạt không phải lỗi máy, mà là thống kê',
   'Ảnh đêm đầy hạt, không hẳn vì máy dở. Ánh sáng đến theo từng hạt, và đến ngẫu nhiên, như mưa rơi. '
   'Hai cái cốc đặt cạnh nhau ngoài mưa phùn sẽ hứng số giọt khác nhau. Một ô hứng trung bình một trăm hạt sáng thì thường lệch cỡ mười, tức mười phần trăm. '
   'Hứng mười nghìn hạt, lệch cỡ một trăm, chỉ còn một phần trăm. Quy luật là căn bậc hai: muốn nhiễu giảm mười lần, phải hứng nhiều hơn một trăm lần ánh sáng. '
   'Điểm ảnh trên điện thoại thì bé, trời lại tối. Ít giọt, nên ô này sáng hơn ô kia dù cùng nhìn một bức tường.',
   ['Hạt sáng đến ngẫu nhiên như mưa',
    '100 hạt: lệch ~10%; 10.000 hạt: ~1%',
    'Giảm nhiễu 10 lần cần nhiều sáng gấp 100'],
   ['c3_noise', 'c3_noise_cmp'], 2008,
   show='Ảnh đêm đầy hạt, không hẳn vì máy dở. Ánh sáng đến theo từng hạt, và đến ngẫu nhiên, như mưa rơi. '
        'Hai cái cốc đặt cạnh nhau ngoài mưa phùn sẽ hứng số giọt khác nhau. Một ô hứng trung bình 100 hạt sáng thì thường lệch cỡ 10, tức 10 phần trăm. '
        'Hứng 10.000 hạt, lệch cỡ 100, chỉ còn 1 phần trăm. Quy luật là căn bậc hai: muốn nhiễu giảm 10 lần, phải hứng nhiều hơn 100 lần ánh sáng. '
        'Điểm ảnh trên điện thoại thì bé, trời lại tối. Ít giọt, nên ô này sáng hơn ô kia dù cùng nhìn một bức tường.')

sc(3, 'TẦNG 3 · BỨC TƯỜNG VẬT LÝ', '2021 → nay', 'Nhỏ hơn cả ánh sáng',
   'Điểm ảnh 0,56 µm và giới hạn nhiễu xạ',
   'Các hãng vẫn thu nhỏ điểm ảnh. Samsung công bố loại rộng chỉ không phẩy năm sáu micromet, ngang bước sóng của ánh sáng xanh lục. '
   'Nhưng ánh sáng qua ống kính không thể tụ thành một chấm vô cùng nhỏ: do nhiễu xạ, mỗi chấm sáng nhòe thành một vệt, '
   'tính ra với ống kính cỡ này rộng gấp mấy lần một điểm ảnh. Vì thế hai trăm triệu điểm không có nghĩa là hai trăm triệu chi tiết. '
   'Lối thoát là gộp bốn, hay mười sáu điểm làm một, để hứng nhiều ánh sáng hơn. Nokia đã làm trước từ năm hai nghìn không trăm mười hai: '
   'cảm biến bốn mươi mốt triệu điểm, ảnh xuất ra chỉ năm triệu.',
   ['Điểm ảnh 0,56 µm ≈ bước sóng ánh sáng lục',
    'Ống kính làm nhòe mỗi chấm sáng thành vệt',
    'Gộp 4–16 điểm: nhiều sáng hơn, đỡ nhiễu'],
   ['c3_cmos_side', 'c3_n808', 'c3_n808_lens'], 2021,
   show='Các hãng vẫn thu nhỏ điểm ảnh. Samsung công bố loại rộng chỉ 0,56 micromet, ngang bước sóng của ánh sáng xanh lục. '
        'Nhưng ánh sáng qua ống kính không thể tụ thành một chấm vô cùng nhỏ: do nhiễu xạ, mỗi chấm sáng nhòe thành một vệt, '
        'tính ra với ống kính cỡ này rộng gấp mấy lần một điểm ảnh. Vì thế 200 triệu điểm không có nghĩa là 200 triệu chi tiết. '
        'Lối thoát là gộp 4, hay 16 điểm làm một, để hứng nhiều ánh sáng hơn. Nokia đã làm trước từ năm 2012: '
        'cảm biến 41 triệu điểm, ảnh xuất ra chỉ 5 triệu.')

# ══════════ TẦNG 4: CỘNG, RỒI VẼ ══════════
card('chapter', 4, 'Tầng thứ tư. Cộng, rồi vẽ.',
     title='Cộng, rồi vẽ', kicker='TẦNG THỨ TƯ',
     sub='Khi phần mềm quan trọng hơn ống kính', era='2016 — nay',
     media=['c4_night', 'c4_pixel3', 'c4_s23'], year_pos=2016)

sc(4, 'TẦNG 4 · CỘNG, RỒI VẼ', '2016 → 2018', 'Cố ý chụp thiếu sáng',
   'HDR+ và Night Sight: nhiều khung tối thay cho một khung sáng',
   'Vật lý không nhường, thì cộng. Nhưng có một mẹo ngược đời: các kỹ sư Google cố ý chụp thiếu sáng. Lý do: nếu một vùng đã cháy trắng, thông tin mất vĩnh viễn, không cứu được. '
   'Còn nhiễu ở vùng tối thì có thể trừ đi bằng cách cộng nhiều khung. Đổi một vấn đề không cứu được lấy một vấn đề cứu được. '
   'Năm hai nghìn không trăm mười tám, Night Sight chụp tới mười lăm khung, mỗi khung tối đa một phần mười lăm giây. Phần mềm dịch từng khung cho khớp rồi trộn lại. '
   'Hạt nhiễu mỗi khung một kiểu nên triệt nhau, còn cảnh thật thì trùng nhau. Mười sáu khung giảm nhiễu bốn lần.',
   ['Cố ý chụp thiếu sáng: vùng cháy mất vĩnh viễn',
    'Nhiễu cứu được bằng cộng khung: giảm √N lần',
    '2018: Night Sight, tối đa 15 khung'],
   ['c4_night', 'c4_night2'], 2018, fx='stack',
   show='Vật lý không nhường, thì cộng. Nhưng có một mẹo ngược đời: các kỹ sư Google cố ý chụp thiếu sáng. Lý do: nếu một vùng đã cháy trắng, thông tin mất vĩnh viễn, không cứu được. '
        'Còn nhiễu ở vùng tối thì có thể trừ đi bằng cách cộng nhiều khung. Đổi một vấn đề không cứu được lấy một vấn đề cứu được. '
        'Năm 2018, Night Sight chụp tới 15 khung, mỗi khung tối đa 1/15 giây. Phần mềm dịch từng khung cho khớp rồi trộn lại. '
        'Hạt nhiễu mỗi khung một kiểu nên triệt nhau, còn cảnh thật thì trùng nhau. 16 khung giảm nhiễu 4 lần.')

sc(4, 'TẦNG 4 · CỘNG, RỒI VẼ', '2018', 'Tay run là bạn của máy ảnh',
   'Super Res Zoom: mỗi khung lệch một chút, lấp dần chỗ đoán',
   'Đây là chỗ thú vị nhất. Tay bạn không bao giờ đứng yên tuyệt đối, và mỗi khung chụp lệch nhau chưa tới một điểm ảnh. '
   'Google biến cái run đó thành tài nguyên. Một chỗ ở khung thứ nhất chỉ đo được màu đỏ, sang khung thứ hai ảnh dịch đi, '
   'chỗ ấy rơi vào ô lục, rồi ô lam. Gom đủ khung, mỗi điểm có cả ba màu đo thật, khỏi phải đoán. '
   'Pixel ba còn làm một điều nghe rất lạ: khi máy được giữ quá vững, nó cho bộ chống rung cố ý rung nhẹ. '
   'Cái đoán ở đầu phim đang được thay dần bằng cái đo.',
   ['Tay run làm mỗi khung lệch dưới 1 điểm',
    'Gom khung: mỗi điểm có đủ 3 màu đo thật',
    'Máy quá vững: bộ chống rung rung giả'],
   ['c4_pixel3', 'c4_night'], 2018,
   show='Đây là chỗ thú vị nhất. Tay bạn không bao giờ đứng yên tuyệt đối, và mỗi khung chụp lệch nhau chưa tới một điểm ảnh. '
        'Google biến cái run đó thành tài nguyên. Một chỗ ở khung thứ nhất chỉ đo được màu đỏ, sang khung thứ hai ảnh dịch đi, '
        'chỗ ấy rơi vào ô lục, rồi ô lam. Gom đủ khung, mỗi điểm có cả ba màu đo thật, khỏi phải đoán. '
        'Pixel 3 còn làm một điều nghe rất lạ: khi máy được giữ quá vững, nó cho bộ chống rung cố ý rung nhẹ. '
        'Cái đoán ở đầu phim đang được thay dần bằng cái đo.')

sc(4, 'TẦNG 4 · CỘNG, RỒI VẼ', '2023', 'Cái hố không ai đo',
   'Mặt Trăng: khi phần mềm thêm thứ chưa hề được ghi lại',
   'Nhưng đoán còn đi xa hơn. Năm hai nghìn không trăm hai mươi ba, một người dùng Reddit lấy ảnh Mặt Trăng, cố ý làm nhòe cho mất sạch chi tiết, '
   'hiện lên màn hình, rồi dùng điện thoại Samsung chụp lại. Ảnh ra lại có hố, có vân. '
   'Samsung nói họ không dán ảnh khác đè lên; máy nhận ra Mặt Trăng và dùng trí tuệ nhân tạo tăng chi tiết, và tính năng này tắt được. '
   'Khác biệt cốt lõi nằm ở đây: cộng khung là lấy lại cái đã đo. Cái hố trăng này thì chưa từng được đo. '
   'Có người gọi đó là làm nét, có người gọi là vẽ thêm.',
   ['Ảnh nhòe vào, ảnh có hố trăng ra',
    'Samsung: không dán đè, có AI tăng chi tiết',
    'Cộng khung: lấy lại cái đã đo; ở đây thì không'],
   ['c4_moon_tele', 'c4_s23'], 2023,
   show='Nhưng đoán còn đi xa hơn. Năm 2023, một người dùng Reddit lấy ảnh Mặt Trăng, cố ý làm nhòe cho mất sạch chi tiết, '
        'hiện lên màn hình, rồi dùng điện thoại Samsung chụp lại. Ảnh ra lại có hố, có vân. '
        'Samsung nói họ không dán ảnh khác đè lên; máy nhận ra Mặt Trăng và dùng trí tuệ nhân tạo tăng chi tiết, và tính năng này tắt được. '
        'Khác biệt cốt lõi nằm ở đây: cộng khung là lấy lại cái đã đo. Cái hố trăng này thì chưa từng được đo. '
        'Có người gọi đó là làm nét, có người gọi là vẽ thêm.')

sc(4, 'TẦNG 4 · CỘNG, RỒI VẼ', '2023 → 2025', 'Đo, đoán, và vẽ',
   'Content Credentials ghi nguồn gốc, không bảo đảm sự thật',
   'Vậy trong một tấm ảnh, đâu là đo, đâu là đoán, đâu là vẽ? Một hướng đang được thử: gắn cho ảnh tờ khai sinh có chữ ký số, ghi máy nào chụp, lúc nào, đã sửa những gì. '
   'Chuẩn này tên là C hai P A. Năm hai nghìn không trăm hai mươi ba, Leica ra máy ảnh đầu tiên gắn sẵn; năm hai nghìn không trăm hai mươi lăm, Google đưa nó vào Pixel mười. '
   'Nhưng nó cho biết ảnh từ đâu ra, không bảo đảm cảnh trong ảnh là thật. Còn nhãn "do AI chỉnh" ghi trong siêu dữ liệu thì dễ bị gỡ đi.',
   ['Chữ ký số: máy nào, lúc nào, sửa gì',
    '2023: Leica; 2025: Pixel 10',
    'Chứng minh nguồn gốc, không chứng minh sự thật'],
   ['c4_leica', 'c4_pixel9'], 2025,
   show='Vậy trong một tấm ảnh, đâu là đo, đâu là đoán, đâu là vẽ? Một hướng đang được thử: gắn cho ảnh tờ khai sinh có chữ ký số, ghi máy nào chụp, lúc nào, đã sửa những gì. '
        'Chuẩn này tên là C2PA. Năm 2023, Leica ra máy ảnh đầu tiên gắn sẵn; năm 2025, Google đưa nó vào Pixel 10. '
        'Nhưng nó cho biết ảnh từ đâu ra, không bảo đảm cảnh trong ảnh là thật. Còn nhãn "do AI chỉnh" ghi trong siêu dữ liệu thì dễ bị gỡ đi.')

# ══════════ TẦNG 5: PHÍA TRƯỚC ══════════
card('chapter', 5, 'Tầng cuối cùng. Phía trước.',
     title='Phía trước', kicker='TẦNG THỨ NĂM',
     sub='Cái đã có, cái đang làm, cái mới là dự đoán', era='2008 — ?',
     media=['c3_sensor_edge', 'c3_cmos', 'c4_pixel9'], year_pos=2008)

sc(5, 'TẦNG 5 · PHÍA TRƯỚC', '2008 → ?', 'Xếp tầng, rồi đếm từng hạt',
   'Sony tách điểm ảnh làm hai tầng; Fossum muốn đếm từng hạt sáng',
   'Tương lai gần nằm ngay trên con chip. Năm hai nghìn không trăm linh tám, người ta lật ngược nó cho dây dẫn khỏi che ánh sáng. '
   'Tháng mười hai năm hai nghìn không trăm hai mươi mốt, Sony công bố bước kế tiếp: tách điểm ảnh làm hai tầng, tầng trên chỉ để hứng sáng, '
   'tầng dưới chứa mạch khuếch đại, và hãng nói điều này nhân đôi lượng điện tích mỗi ô chứa được. '
   'Xa hơn là một ý của chính Eric Fossum: mỗi ô chỉ cần biết có hay không một hạt sáng, rồi lấy mẫu cả nghìn lần mỗi giây. '
   'Cái này vẫn ở phòng thí nghiệm. Nếu thành công, ta quay về đúng chỗ Einstein đã chỉ: đếm từng hạt.',
   ['Đã công bố: điểm ảnh hai tầng của Sony (2021)',
    'Đang nghiên cứu: ô đếm từng hạt sáng',
    'Dự đoán: ảnh đêm bớt hạt hơn nhiều'],
   ['c3_sensor_edge', 'c3_cmos'], 2021,
   show='Tương lai gần nằm ngay trên con chip. Năm 2008, người ta lật ngược nó cho dây dẫn khỏi che ánh sáng. '
        'Tháng 12/2021, Sony công bố bước kế tiếp: tách điểm ảnh làm hai tầng, tầng trên chỉ để hứng sáng, '
        'tầng dưới chứa mạch khuếch đại, và hãng nói điều này nhân đôi lượng điện tích mỗi ô chứa được. '
        'Xa hơn là một ý của chính Eric Fossum: mỗi ô chỉ cần biết có hay không một hạt sáng, rồi lấy mẫu cả nghìn lần mỗi giây. '
        'Cái này vẫn ở phòng thí nghiệm. Nếu thành công, ta quay về đúng chỗ Einstein đã chỉ: đếm từng hạt.')

sc(5, 'TẦNG 5 · PHÍA TRƯỚC', 'Những năm gần đây', 'Ống kính phẳng',
   'Metalens: thay chồng thấu kính bằng một tấm khắc cột nano',
   'Còn ống kính, bức tường dày. Một cách nghĩ khác: bỏ chồng thấu kính cong, thay bằng một tấm phẳng khắc những cột nano nhỏ hơn bước sóng ánh sáng, '
   'mỗi cột làm trễ ánh sáng một chút khác nhau để uốn nó về một điểm. Gọi là metalens, và làm được bằng dây chuyền sản xuất chip. '
   'Những năm gần đây, STMicroelectronics và Metalenz đã đưa kiểu thấu kính này vào module đo khoảng cách trong điện thoại. '
   'Nhưng chưa phải ống kính chụp ảnh: nó vẫn lệch màu, các màu khác nhau không hội tụ về cùng một chỗ. '
   'Chữa được chuyện đó thì cụm camera mới có thể mỏng đi.',
   ['Đã có: metalens trong module đo khoảng cách',
    'Chưa có: ống kính chụp ảnh (còn lệch màu)',
    'Dự đoán: cụm camera mỏng hơn'],
   ['m0_module', 'c3_n808_lens'], 2024,
   show='Còn ống kính, bức tường dày. Một cách nghĩ khác: bỏ chồng thấu kính cong, thay bằng một tấm phẳng khắc những cột nano nhỏ hơn bước sóng ánh sáng, '
        'mỗi cột làm trễ ánh sáng một chút khác nhau để uốn nó về một điểm. Gọi là metalens, và làm được bằng dây chuyền sản xuất chip. '
        'Những năm gần đây, STMicroelectronics và Metalenz đã đưa kiểu thấu kính này vào module đo khoảng cách trong điện thoại. '
        'Nhưng chưa phải ống kính chụp ảnh: nó vẫn lệch màu, các màu khác nhau không hội tụ về cùng một chỗ. '
        'Chữa được chuyện đó thì cụm camera mới có thể mỏng đi.')

sc(5, 'TẦNG 5 · PHÍA TRƯỚC', 'Dự đoán', 'Cuộc kéo co',
   'Phần cứng giảm cái phải đoán, phần mềm thêm cái vẽ',
   'Nhìn lại, hai xu hướng đang kéo ngược nhau. Phần cứng tốt dần: lật chip, xếp tầng, rồi đếm từng hạt, nghĩa là phần máy phải đoán sẽ thu hẹp. '
   'Phần mềm thì đi chiều khác: Pixel chín cho phép dựng lại cả một vật thể trong ảnh bằng trí tuệ nhân tạo. '
   'Đây là dự đoán, không phải điều đã có: một tấm ảnh sẽ chứa thật nhiều phần đo, và cả thật nhiều phần vẽ. '
   'Quan trọng nhất sẽ là biết phần nào là phần nào. '
   'Theo bạn, máy được phép đoán tới mức nào, trước khi tấm ảnh không còn là ảnh chụp?',
   ['Phần cứng: bớt phải đoán',
    'Phần mềm: thêm khả năng vẽ',
    'Dự đoán: ảnh sẽ trộn cả đo lẫn vẽ'],
   ['c4_pixel9', 'm0_bayer'], 2026,
   show='Nhìn lại, hai xu hướng đang kéo ngược nhau. Phần cứng tốt dần: lật chip, xếp tầng, rồi đếm từng hạt, nghĩa là phần máy phải đoán sẽ thu hẹp. '
        'Phần mềm thì đi chiều khác: Pixel 9 cho phép dựng lại cả một vật thể trong ảnh bằng trí tuệ nhân tạo. '
        'Đây là dự đoán, không phải điều đã có: một tấm ảnh sẽ chứa thật nhiều phần đo, và cả thật nhiều phần vẽ. '
        'Quan trọng nhất sẽ là biết phần nào là phần nào. '
        'Theo bạn, máy được phép đoán tới mức nào, trước khi tấm ảnh không còn là ảnh chụp?')

# ══════════ KẾT ══════════
outro('Ranh giới đó nằm ở đâu, bạn hãy viết xuống phần bình luận. '
      'Hẹn gặp lại ở tập tiếp theo về lịch sử công nghệ.',
      title='Bạn nghĩ sao?',
      sub='Máy được đoán tới đâu thì ảnh vẫn là ảnh?',
      media=['m0_bayer', 'm0_module'])

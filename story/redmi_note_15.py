# -*- coding: utf-8 -*-
"""
Kịch bản video "Năm triệu, một chiếc điện thoại" (Redmi Note 15), 9:16, 5 chương.
Bản 3: cảnh ít hơn nhưng DÀY hơn - mỗi cảnh 3 nhịp (beat), hình chuyển động suốt cảnh.
Mọi con số lấy từ trang sản phẩm dealy ngày 01/12/2026. "Minh" là NHÂN VẬT MINH HỌA.
  say  = chuỗi đưa cho giọng đọc (số viết bằng chữ)
  show = chuỗi hiện trên màn hình (số viết bằng chữ số)
"""

TITLE = 'NĂM TRIỆU, MỘT CHIẾC ĐIỆN THOẠI'
SUBTITLE = 'Câu chuyện của Minh và Xiaomi Redmi Note 15'
PRICE_DATE = '01/12/2026'
PRICES = [('FPT Shop', 4990000), ('CellphoneS', 5490000), ('VNSHOP', 5490000), ('Hoàng Hà Mobile', 5990000)]
BUDGET = 5500000

CHAPTERS = [
    ('C1', 'CÂU HỎI', 'Câu hỏi năm triệu', 'Minh cần gì ở một chiếc điện thoại?'),
    ('C2', 'ỨNG VIÊN', 'Ứng viên xuất hiện', 'Redmi Note 15 mạnh ở đâu?'),
    ('C3', 'ĐIỂM YẾU', 'Điều không ai nói trước', 'Hai thứ máy này không có'),
    ('C4', 'CUỘC ĐUA GIÁ', 'Cuộc đua giá', 'Cùng một máy, bốn mức giá'),
    ('C5', 'QUYẾT ĐỊNH', 'Quyết định của Minh', 'Mua hay không, và mua ở đâu?'),
]

S = []


def add(ch, label, title, say, module, points, take, show=None):
    S.append(dict(type='scene', ch=ch, label=label, title=title, say=say, show=show or say,
                  module=module, points=points, take=take))


def chapter(ch, say):
    S.append(dict(type='chapter', ch=ch, say=say, show=say))


# ───────── Chương 1 · Câu hỏi (4 cảnh) ─────────
chapter(1, 'Chương một. Câu hỏi năm triệu.')

add(1, 'MỞ ĐẦU', 'NĂM TRIỆU ĐỒNG MUA ĐƯỢC GÌ?',
    'Năm triệu đồng. Với Minh, một nhân vật minh họa của Dealy, đây là toàn bộ số tiền để đổi điện thoại. '
    'Tầm giá này có hàng chục mẫu cạnh tranh nhau từng trăm nghìn: chọn đúng thì dùng ba năm, chọn sai thì sáu tháng đã tiếc.',
    ('hero', dict(value=5000000, unit='đ', tag='NHÂN VẬT MINH HỌA · MINH, 24 TUỔI')),
    ['Minh là nhân vật minh họa, không phải người thật', 'Ngân sách đổi máy: khoảng 5 triệu đồng',
     'Tầm giá đông đúc nhất của thị trường'],
    'Năm triệu: chọn đúng dùng ba năm, chọn sai sáu tháng đã tiếc.'),

add(1, 'BỐI CẢNH', 'MỘT NGÀY CỦA CHIẾC MÁY CŨ',
    'Bảy giờ sáng, pin đầy một trăm phần trăm. Đến trưa chỉ còn khoảng mười tám phần trăm. '
    'Chiều chưa hết đã phải cắm sạc dự phòng. Minh đổi máy vì pin, không phải vì máy cũ chậm.',
    ('batteryday', dict()),
    ['Sáng 100%, trưa còn khoảng 18%', 'Chiều phải cắm sạc dự phòng',
     'Đổi máy vì pin, không phải vì máy chậm'],
    'Vấn đề của Minh là pin, không phải tốc độ.',
    show='7 giờ sáng, pin đầy 100 phần trăm. Đến trưa chỉ còn khoảng 18 phần trăm. '
         'Chiều chưa hết đã phải cắm sạc dự phòng. Minh đổi máy vì pin, không phải vì máy cũ chậm.'),

add(1, 'BA ĐIỀU KIỆN', 'BA ĐIỀU KIỆN CỦA MINH',
    'Minh đặt ra ba điều kiện. Một, pin tối thiểu năm nghìn mi-li-am-pe giờ. '
    'Hai, màn hình đẹp, vì tối nào cũng xem phim. Ba, giá không quá năm triệu rưỡi. '
    'Ba điều kiện này là thước đo cho cả câu chuyện.',
    ('cards', dict(items=[('1', 'Pin lớn', 'tối thiểu 5.000 mAh'), ('2', 'Màn hình đẹp', 'tối nào cũng xem phim'),
                          ('3', 'Giá tối đa 5,5 triệu', 'số tiền đã để dành')], accent='orange', numbered=True)),
    ['Điều kiện 1: pin tối thiểu 5.000 mAh', 'Điều kiện 2: màn hình xem phim đẹp',
     'Điều kiện 3: giá không quá 5.500.000đ'],
    'Ba điều kiện là thước đo cho cả câu chuyện.',
    show='Minh đặt ra ba điều kiện. Một, pin tối thiểu 5.000 mAh. '
         'Hai, màn hình đẹp, vì tối nào cũng xem phim. Ba, giá không quá 5,5 triệu. '
         'Ba điều kiện này là thước đo cho cả câu chuyện.'),

add(1, 'LỘ TRÌNH', 'CÂU CHUYỆN CÓ NĂM CHƯƠNG',
    'Câu chuyện có năm chương. Chương hai: ứng viên mạnh ở đâu. Chương ba: hai thứ máy này không có. '
    'Chương bốn, phần bất ngờ nhất: cùng một chiếc máy, bốn mức giá. Chương năm: quyết định cuối cùng.',
    ('roadmap', dict()),
    ['Chương 2 và 3: mạnh ở đâu, yếu ở đâu', 'Chương 4: bốn mức giá cho cùng một máy',
     'Chương 5: quyết định cuối cùng'],
    'Năm chương, một câu hỏi: mua hay không?'),

# ───────── Chương 2 · Ứng viên (5 cảnh) ─────────
chapter(2, 'Chương hai. Ứng viên xuất hiện.')

add(2, 'ỨNG VIÊN', 'XIAOMI REDMI NOTE 15',
    'Ứng viên là Xiaomi Redmi Note 15, bản sáu gi-ga-bai ram và một trăm hai mươi tám gi-ga-bai bộ nhớ, '
    'chạy chip MediaTek Helio G100-Ultra. Một cấu hình phổ thông: không dành cho game nặng, nhưng đủ để xem phim và lướt mạng.',
    ('product', dict(chips=['6 GB RAM', '128 GB', 'Helio G100-Ultra', 'HyperOS 2'])),
    ['Xiaomi Redmi Note 15, bản 6 GB / 128 GB', 'Chip MediaTek Helio G100-Ultra',
     'Cấu hình phổ thông, không dành cho game nặng'],
    'Một cấu hình phổ thông, đúng tầm giá.',
    show='Ứng viên là Xiaomi Redmi Note 15, bản 6 GB RAM và 128 GB bộ nhớ, '
         'chạy chip MediaTek Helio G100-Ultra. Một cấu hình phổ thông: không dành cho game nặng, nhưng đủ để xem phim và lướt mạng.'),

add(2, 'MÀN HÌNH', 'AMOLED 6,77 INCH · 3.200 NITS',
    'Điểm mạnh đầu tiên là màn hình: tấm nền AMOLED sáu phẩy bảy bảy inch. '
    'Độ sáng tối đa ba nghìn hai trăm nít, con số hiếm thấy ở tầm giá năm triệu. '
    'Nghĩa là xem phim tối rõ nét, ra nắng vẫn đọc được màn hình.',
    ('screen', dict(resolution='1080 × 2392', nits=3200)),
    ['Tấm nền AMOLED, 6,77 inch', 'Độ phân giải 1080 × 2392', 'Độ sáng tối đa 3.200 nits'],
    'Màn hình là điểm mạnh rõ nhất của máy.',
    show='Điểm mạnh đầu tiên là màn hình: tấm nền AMOLED 6,77 inch. '
         'Độ sáng tối đa 3.200 nits, con số hiếm thấy ở tầm giá 5 triệu. '
         'Nghĩa là xem phim tối rõ nét, ra nắng vẫn đọc được màn hình.'),

add(2, 'PIN', 'PIN 6.000 MAH',
    'Điểm mạnh thứ hai, thứ Minh cần nhất, là viên pin sáu nghìn mi-li-am-pe giờ. '
    'So với mức tối thiểu năm nghìn Minh đặt ra, con số này dư hai mươi phần trăm. Điều kiện số một: đạt.',
    ('battery', dict(value=6000, need=5000)),
    ['Dung lượng pin 6.000 mAh', 'Vượt điều kiện tối thiểu 5.000 mAh', 'Dư khoảng 20% so với yêu cầu'],
    'Điều kiện số một: đạt, và còn dư.',
    show='Điểm mạnh thứ hai, thứ Minh cần nhất, là viên pin 6.000 mAh. '
         'So với mức tối thiểu 5.000 Minh đặt ra, con số này dư 20 phần trăm. Điều kiện số một: đạt.'),

add(2, 'CAMERA', 'CAMERA CHÍNH 108 MP',
    'Camera chính một trăm linh tám mê-ga-pích-xen, camera phụ hai, camera trước hai mươi mê-ga-pích-xen. '
    'Minh không chụp ảnh chuyên nghiệp, nên phần này chỉ cần đủ dùng. Và nó đủ dùng.',
    ('camera', dict(main='108', sub='2', front='20')),
    ['Camera chính 108 MP, khẩu độ f/1.7', 'Camera phụ 2 MP, khẩu độ f/2.4', 'Camera trước 20 MP'],
    'Camera đủ dùng cho nhu cầu hằng ngày.',
    show='Camera chính 108 MP, camera phụ 2, camera trước 20 MP. '
         'Minh không chụp ảnh chuyên nghiệp, nên phần này chỉ cần đủ dùng. Và nó đủ dùng.'),

add(2, 'TỔNG KẾT', 'HAI TRÊN BA ĐIỀU KIỆN ĐÃ ĐẠT',
    'Tạm kết chương hai. Pin lớn: đạt. Màn hình đẹp: đạt. '
    'Còn giá thì phải chờ tới chương bốn, vì câu trả lời không chỉ có một con số.',
    ('ticks', dict(items=[('Pin lớn', 'ok', '6.000 mAh'), ('Màn hình đẹp', 'ok', 'AMOLED · 3.200 nits'),
                          ('Giá tối đa 5,5 triệu', 'wait', 'câu trả lời ở chương 4')])),
    ['Pin lớn: đạt', 'Màn hình đẹp: đạt', 'Giá: chưa trả lời được bằng một con số'],
    'Hai điều kiện đã đạt, còn lại là giá.',
    show='Tạm kết chương 2. Pin lớn: đạt. Màn hình đẹp: đạt. '
         'Còn giá thì phải chờ tới chương 4, vì câu trả lời không chỉ có một con số.'),

# ───────── Chương 3 · Điểm yếu (4 cảnh) ─────────
chapter(3, 'Chương ba. Điều không ai nói trước.')

add(3, 'HIỂU LẦM', 'MÁY NĂM TRIỆU THÌ GÌ CŨNG ĐỦ?',
    'Nhiều người nghĩ máy năm triệu bây giờ thì cái gì cũng có. Điều đó không đúng: '
    'ở tầm giá này, nhà sản xuất luôn phải cắt bớt vài thứ để giữ những thứ khác. '
    'Câu hỏi đúng không phải máy thiếu gì, mà là thứ bị thiếu có quan trọng với bạn không.',
    ('compare', dict(left=('HIỂU LẦM', 'Máy 5 triệu thì cái gì cũng có'),
                     right=('THỰC TẾ', 'Luôn phải cắt bớt vài thứ để giữ những thứ khác'))),
    ['Máy nào ở tầm giá này cũng bị cắt bớt', 'Câu hỏi đúng: thứ bị thiếu có quan trọng với bạn?',
     'Không có máy nào hoàn hảo ở mọi mặt'],
    'Hỏi "thiếu gì" chưa đủ, phải hỏi "thiếu có quan trọng không".',
    show='Nhiều người nghĩ máy 5 triệu bây giờ thì cái gì cũng có. Điều đó không đúng: '
         'ở tầm giá này, nhà sản xuất luôn phải cắt bớt vài thứ để giữ những thứ khác. '
         'Câu hỏi đúng không phải máy thiếu gì, mà là thứ bị thiếu có quan trọng với bạn không.'),

add(3, 'ĐIỂM YẾU 1', 'CHỈ HỖ TRỢ 4G, KHÔNG CÓ 5G',
    'Điểm yếu lớn nhất: máy chỉ hỗ trợ bốn G, không có năm G. '
    'Nếu bạn ở nơi đã phủ sóng năm G và hay xem video độ phân giải cao khi ra ngoài, '
    'đây là lý do đủ mạnh để nhìn sang mẫu máy khác.',
    ('signal', dict()),
    ['Mạng: chỉ hỗ trợ 4G', 'Không có 5G ở mọi phiên bản',
     'Thường xuyên dùng mạng tốc độ cao: nên xem máy khác'],
    'Không có 5G là điểm yếu lớn nhất của máy.',
    show='Điểm yếu lớn nhất: máy chỉ hỗ trợ 4G, không có 5G. '
         'Nếu bạn ở nơi đã phủ sóng 5G và hay xem video độ phân giải cao khi ra ngoài, '
         'đây là lý do đủ mạnh để nhìn sang mẫu máy khác.'),

add(3, 'ĐIỂM YẾU 2', 'RAM 6 GB · BỘ NHỚ 128 GB',
    'Điểm yếu thứ hai nhẹ hơn: ram và bộ nhớ đều ở mức cơ bản. '
    'Mở nhiều ứng dụng cùng lúc sẽ thấy máy phải tải lại, '
    'và một trăm hai mươi tám gi-ga-bai sẽ chật nếu bạn quay video nhiều.',
    ('memory', dict()),
    ['RAM 6 GB: mở nhiều ứng dụng sẽ phải tải lại', 'Bộ nhớ 128 GB: chật nếu quay video nhiều',
     'Cả hai đều ở mức cơ bản của tầm giá'],
    'RAM và bộ nhớ ở mức cơ bản, không dư dả.',
    show='Điểm yếu thứ hai nhẹ hơn: RAM và bộ nhớ đều ở mức cơ bản. '
         'Mở nhiều ứng dụng cùng lúc sẽ thấy máy phải tải lại, '
         'và 128 GB sẽ chật nếu bạn quay video nhiều.'),

add(3, 'ĐỐI CHIẾU', 'VỚI MINH, HAI ĐIỂM NÀY CÓ NẶNG KHÔNG?',
    'Đối chiếu lại với Minh: anh xem phim ở nhà, nơi đã có wi-fi, nên chưa cần năm G. '
    'Anh cũng không quay video, nên bộ nhớ vẫn đủ. '
    'Hai điểm yếu đó có thật, nhưng với riêng Minh thì không phải rào cản.',
    ('qa', dict(items=[('Minh có cần 5G không?', 'Chưa cần, chủ yếu dùng wi-fi ở nhà'),
                       ('Minh có cần nhiều bộ nhớ?', 'Chưa cần, không quay video')])),
    ['Minh dùng wi-fi ở nhà là chính', 'Minh không quay video, chỉ lưu ảnh',
     'Điểm yếu có thật, nhưng không cản Minh'],
    'Điểm yếu nặng hay nhẹ là tùy nhu cầu từng người.',
    show='Đối chiếu lại với Minh: anh xem phim ở nhà, nơi đã có wi-fi, nên chưa cần 5G. '
         'Anh cũng không quay video, nên bộ nhớ vẫn đủ. '
         'Hai điểm yếu đó có thật, nhưng với riêng Minh thì không phải rào cản.'),

# ───────── Chương 4 · Cuộc đua giá (5 cảnh) ─────────
chapter(4, 'Chương bốn. Cuộc đua giá.')

add(4, 'GIÁ', 'CÙNG MỘT MÁY, BỐN MỨC GIÁ',
    'Và đây là phần bất ngờ nhất. Cùng đúng một chiếc máy, cùng một phiên bản, '
    'nhưng bốn nơi bán đưa ra bốn mức giá khác nhau. '
    'Dealy ghi nhận ngày một tháng mười hai, và kẻ thêm vạch ngân sách năm triệu rưỡi của Minh.',
    ('race', dict(show=0, budget=True)),
    ['Cùng một sản phẩm, bốn nơi bán', 'Giá ghi nhận ngày 01/12/2026',
     'Vạch ngân sách của Minh: 5.500.000đ'],
    'Bốn nơi bán, bốn mức giá khác nhau.',
    show='Và đây là phần bất ngờ nhất. Cùng đúng một chiếc máy, cùng một phiên bản, '
         'nhưng bốn nơi bán đưa ra bốn mức giá khác nhau. '
         'Dealy ghi nhận ngày 01/12, và kẻ thêm vạch ngân sách 5,5 triệu của Minh.'),

add(4, 'THẤP NHẤT', 'FPT SHOP: 4.990.000Đ',
    'Thấp nhất là FPT Shop, bốn triệu chín trăm chín mươi nghìn đồng. '
    'Mức này còn dư năm trăm mười nghìn so với ngân sách, đủ mua thêm ốp lưng và dán màn hình.',
    ('race', dict(show=1, budget=True, focus=0)),
    ['FPT Shop: 4.990.000đ', 'Thấp nhất trong bốn nơi Dealy theo dõi',
     'Dư 510.000đ so với ngân sách của Minh'],
    'Rẻ nhất: 4.990.000đ, còn dư 510.000đ.',
    show='Thấp nhất là FPT Shop, 4.990.000 đồng. '
         'Mức này còn dư 510.000 so với ngân sách, đủ mua thêm ốp lưng và dán màn hình.'),

add(4, 'TẦM GIỮA VÀ CAO NHẤT', 'TỪ 5.490.000Đ ĐẾN 5.990.000Đ',
    'CellphoneS và VNSHOP cùng ở mức năm triệu bốn trăm chín mươi nghìn, chỉ còn dư mười nghìn. '
    'Hoàng Hà Mobile năm triệu chín trăm chín mươi nghìn, vượt ngân sách. Ba nơi mua được, một nơi thì không.',
    ('race', dict(show=4, budget=True, focus=3)),
    ['CellphoneS và VNSHOP: 5.490.000đ', 'Hoàng Hà Mobile: 5.990.000đ, vượt ngân sách',
     'Ba trong bốn nơi nằm trong ngân sách'],
    'Ba nơi mua được, một nơi vượt ngân sách.',
    show='CellphoneS và VNSHOP cùng ở mức 5.490.000, chỉ còn dư 10.000. '
         'Hoàng Hà Mobile 5.990.000, vượt ngân sách. Ba nơi mua được, một nơi thì không.'),

add(4, 'CHÊNH LỆCH', 'CHÊNH NHAU ĐÚNG MỘT TRIỆU ĐỒNG',
    'Khoảng cách giữa nơi rẻ nhất và đắt nhất là đúng một triệu đồng, cao hơn khoảng hai mươi phần trăm. '
    'Chỉ vì không so giá, một người có thể trả thêm một phần năm giá trị chiếc máy. '
    'Mà đây mới chỉ là bốn nơi bán, trong cùng một ngày.',
    ('diff', dict()),
    ['Rẻ nhất 4.990.000đ, đắt nhất 5.990.000đ', 'Chênh 1.000.000đ, khoảng 20%',
     'Không so giá: trả thêm 1/5 giá chiếc máy'],
    'Không so giá có thể mất thêm 1/5 giá máy.',
    show='Khoảng cách giữa nơi rẻ nhất và đắt nhất là đúng 1.000.000 đồng, cao hơn khoảng 20 phần trăm. '
         'Chỉ vì không so giá, một người có thể trả thêm một phần năm giá trị chiếc máy. '
         'Mà đây mới chỉ là bốn nơi bán, trong cùng một ngày.'),

add(4, 'LƯU Ý', 'NHƯNG RẺ NHẤT CHƯA CHẮC TỐT NHẤT',
    'Tuy vậy, đừng luôn chọn nơi rẻ nhất. Hãy xem thêm ba thứ: nơi đó còn hàng không, '
    'chính sách bảo hành đổi trả thế nào, và phí giao hàng bao nhiêu, '
    'vì một đơn giao xa có thể xóa sạch khoản vừa tiết kiệm.',
    ('checklist', dict(items=[('Tình trạng còn hàng', 'hết hàng thì giá rẻ cũng vô nghĩa'),
                              ('Chính sách bảo hành', 'đổi trả trong bao nhiêu ngày'),
                              ('Phí giao hàng', 'có thể xóa sạch khoản vừa tiết kiệm')])),
    ['Kiểm tra tình trạng còn hàng', 'Đọc chính sách bảo hành và đổi trả',
     'Tính cả phí giao hàng vào giá cuối'],
    'Giá rẻ nhất chưa chắc là lựa chọn tốt nhất.'),

# ───────── Chương 5 · Quyết định (4 cảnh) ─────────
chapter(5, 'Chương năm. Quyết định của Minh.')

add(5, 'ĐỐI CHIẾU', 'BA ĐIỀU KIỆN, BA LẦN ĐẠT',
    'Quay lại ba điều kiện ban đầu. Pin lớn: đạt, và còn vượt yêu cầu. Màn hình đẹp: đạt. '
    'Giá dưới năm triệu rưỡi: đạt, nếu chọn một trong ba nơi là FPT Shop, CellphoneS hoặc VNSHOP.',
    ('ticks', dict(items=[('Pin lớn', 'ok', '6.000 mAh, vượt yêu cầu'),
                          ('Màn hình đẹp', 'ok', 'AMOLED · 3.200 nits'),
                          ('Giá dưới 5,5 triệu', 'ok', 'FPT Shop · CellphoneS · VNSHOP')])),
    ['Pin lớn: đạt', 'Màn hình đẹp: đạt', 'Giá: đạt ở ba trong bốn nơi bán'],
    'Ba trên ba điều kiện đều đạt.',
    show='Quay lại ba điều kiện ban đầu. Pin lớn: đạt, và còn vượt yêu cầu. Màn hình đẹp: đạt. '
         'Giá dưới 5,5 triệu: đạt, nếu chọn một trong ba nơi là FPT Shop, CellphoneS hoặc VNSHOP.'),

add(5, 'QUYẾT ĐỊNH', 'MINH CHỌN MUA',
    'Vậy nên Minh mua, ở nơi có giá bốn triệu chín trăm chín mươi nghìn. '
    'Máy mạnh đúng thứ anh cần nhất, hai điểm yếu không chạm vào thói quen của anh, và giá còn dư.',
    ('decision', dict(text='REDMI NOTE 15', sub='Đúng nhu cầu · đúng ngân sách', price='4.990.000đ')),
    ['Mua, ở nơi có giá 4.990.000đ', 'Máy mạnh đúng thứ Minh cần nhất',
     'Điểm yếu không chạm vào thói quen của Minh'],
    'Hợp nhu cầu, hợp túi tiền: Minh mua.',
    show='Vậy nên Minh mua, ở nơi có giá 4.990.000 đồng. '
         'Máy mạnh đúng thứ anh cần nhất, hai điểm yếu không chạm vào thói quen của anh, và giá còn dư.'),

add(5, 'BẠN THÌ SAO', 'NHƯNG BẠN CÓ THỂ KHÔNG PHẢI LÀ MINH',
    'Điều quan trọng nhất không phải chiếc máy, mà là cách chọn. '
    'Nếu bạn cần năm G hoặc bộ nhớ lớn, cùng chiếc máy đó lại là lựa chọn sai. '
    'Hãy viết ra ba điều kiện của riêng bạn trước, rồi mới so máy và so giá.',
    ('compare', dict(left=('GIỐNG MINH', 'Cần pin lớn, màn hình đẹp, ngân sách khoảng 5 triệu'),
                     right=('KHÁC MINH', 'Cần 5G hoặc bộ nhớ lớn: hãy chọn máy khác'))),
    ['Viết ra ba điều kiện của riêng bạn trước', 'Sau đó mới so máy và so giá',
     'Cùng một máy có thể đúng với người này, sai với người kia'],
    'Chọn điều kiện trước, chọn máy sau.',
    show='Điều quan trọng nhất không phải chiếc máy, mà là cách chọn. '
         'Nếu bạn cần 5G hoặc bộ nhớ lớn, cùng chiếc máy đó lại là lựa chọn sai. '
         'Hãy viết ra ba điều kiện của riêng bạn trước, rồi mới so máy và so giá.'),

add(5, 'XEM GIÁ', 'BẢNG GIÁ CẬP NHẬT TRÊN DEALY',
    'Giá trong video là của ngày một tháng mười hai, và có thể đã đổi khi bạn xem. '
    'Bảng giá cập nhật nằm trên dealy chấm com chấm vi en, link ở bình luận đầu tiên. '
    'Video do AI tạo từ dữ liệu giá của Dealy, có chứa liên kết tiếp thị. Cảm ơn bạn đã xem.',
    ('url', dict()),
    ['Giá có thể đã đổi khi bạn xem video', 'Bảng giá cập nhật: dealy.com.vn',
     'Nội dung do AI tạo · có liên kết tiếp thị'],
    'Luôn kiểm tra lại giá trước khi mua.',
    show='Giá trong video là của ngày 01/12, và có thể đã đổi khi bạn xem. '
         'Bảng giá cập nhật nằm trên dealy.com.vn, link ở bình luận đầu tiên. '
         'Video do AI tạo từ dữ liệu giá của Dealy, có chứa liên kết tiếp thị. Cảm ơn bạn đã xem.'),

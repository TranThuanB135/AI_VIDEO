# -*- coding: utf-8 -*-
"""Video ngắn giải thích: vì sao bộ nhớ trong điện thoại, laptop đắt lên và IDC dự báo bao giờ giá mới ổn định
(mục tiêu 35-45 giây, dọc 9:16). Viết 21/12/2026 (chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit).
Chưa duyệt: phiên viết không tự duyệt; phiên duyệt riêng viết duyet.md.
Hình: tai-nguyen.json (5 clip Gemini đã tải về assets/gemini/, chưa cắt logo, chưa cắt khóa); mọi chữ do engine đè, KHÔNG nhãn "minh họa".
Ba điều kiện của phiên duyệt đề tài (de-tai.md): (1) không hứa "rẻ lại", nói "IDC dự báo"; (2) không nói giá Việt Nam đã tăng bao nhiêu;
(3) tối đa 2 con số + 1 mốc năm, "một nửa" nói bằng lời và chỉ nói "công suất bộ nhớ".
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='IDC cho biết hợp đồng nhiều năm và đơn hàng AI đã giữ khoảng một nửa công suất sản xuất bộ nhớ',
     slug='ram-dat-len',
     era=(2026, 2028),
     marks=[],
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'IDC công bố dự báo ngày 02/12/2026 (idc.com, bài "Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens"): '
                'giá bộ nhớ chưa ổn định trước nửa cuối 2028 chừng nào nguồn cung còn căng; hợp đồng nhiều năm và đơn hàng AI giữ khoảng một nửa công suất.',
         'vn': 'Giá bộ nhớ và thiết bị tăng theo cả thế giới (IDC, toàn cầu); GearVN 14/12/2026 niêm yết DDR5 16GB khoảng 5,5-6,5 triệu '
               '(một cửa hàng, một ngày, không có giá cũ để so) đã đọc nhưng KHÔNG dùng trong lời đọc. Lời đọc không nói giá ở Việt Nam đã tăng bao nhiêu.',
     },
     hook_q='Vì sao bộ nhớ điện thoại và laptop đắt lên, bao giờ giá mới ổn định?',
     ket='chot',
     mo_dau='doan',
     mo_dau_canh='giây 0: clip AI (Gemini) cô gái nhìn camera, tay trái giơ một thanh RAM trần, không nhãn, giữa-trái khung ngang ngực (bo mạch xanh, chip đen, chân vàng thấy rõ), '
                 'tay chuyển động nhẹ rồi nhìn xuống thanh RAM; khung đã chọn bằng cách bắt đầu clip từ giây 1,4 của video gốc vì ở giây 0 đến 1,2 thanh RAM mới nhấc từ góc dưới trái '
                 '(đã xem khung 0,05 giây, 0,5 giây và 1,0 giây của clip sau khi cắt, 21/12/2026); '
                 'chữ to hai nhịp "Bộ nhớ đắt lên" do engine đè từ khung 0 hết câu 1; phụ đề câu 1 từ 0,44 giây (lúc giọng bắt đầu).',
     payoff_2s='giây 0-2: thanh RAM giơ giữa khung rồi lật xem, đúng vật câu 1 nói (bộ nhớ); lý do và mốc giá do lời đọc và phụ đề nói')

# Lời đọc (sửa 21/12/2026 theo duyet.md): 6 câu + câu kết. Câu 1 chỉ hỏi "vì sao"; "bao giờ" được đáp ở câu 6.
# say không chữ số; show có thể có chữ số; số câu và số dấu chấm hai bên bằng nhau.
# Các hình nối tiếp liền nhau từ cùng một video gốc: không zoom riêng từng đoạn (frm = to) để chỗ nối không nhảy khung.
TINH = [0.5, 0.5, 1]

SAY = ('Chào các bạn, <#0.2#> vì sao bộ nhớ điện thoại và laptop đắt lên? '
       'Theo IDC, <#0.2#> giá chip nhớ quý hai tăng rất mạnh. '
       'Một nguyên nhân là tấm wafer, <#0.2#> tấm silicon làm ra chip nhớ. '
       'IDC nói: <#0.3#> mỗi tấm wafer dành làm bộ nhớ cho chip AI Nvidia là một tấm điện thoại và laptop không còn để dùng. '
       'Hợp đồng nhiều năm và đơn hàng AI đã giữ chỗ trước khoảng một nửa công suất sản xuất bộ nhớ. '
       'IDC dự báo: <#0.3#> chừng nào nguồn cung còn căng, <#0.2#> giá chip nhớ chưa ổn định, <#0.2#> sớm nhất cũng phải nửa cuối năm hai nghìn không trăm hai mươi tám.')

SHOW = ('Chào các bạn, vì sao bộ nhớ điện thoại và laptop đắt lên? '
        'Theo IDC, giá chip nhớ quý hai tăng rất mạnh. '
        'Một nguyên nhân là tấm wafer, tấm silicon làm ra chip nhớ. '
        'IDC nói: mỗi tấm wafer dành làm bộ nhớ cho chip AI Nvidia là một tấm điện thoại và laptop không còn để dùng. '
        'Hợp đồng nhiều năm và đơn hàng AI đã giữ chỗ trước khoảng một nửa công suất sản xuất bộ nhớ. '
        'IDC dự báo: chừng nào nguồn cung còn căng, giá chip nhớ chưa ổn định, sớm nhất cũng phải nửa cuối năm 2028.')

shot(SAY, show=SHOW,
     year_pos=2028,
     beats=[
         dict(k='mo', head='Bộ nhớ [[đắt lên]]',
              cuts=[dict(clip='r_lay_ram', frm=TINH, to=TINH, vat=True),
                    dict(clip='r_lat_ram', frm=TINH, to=TINH, at='bộ nhớ')]),
         dict(k='gia', head='Chip nhớ [[tăng mạnh]]',
              cuts=[dict(clip='r_the_gia', frm=TINH, to=TINH),
                    dict(clip='r_mo_laptop', at='quý hai')]),
         dict(k='wafer', head='Một tấm [[wafer]]',
              cuts=[dict(clip='r_wafer_xa', frm=TINH, to=TINH),
                    dict(clip='r_wafer_vien', frm=TINH, to=TINH, at='tấm silicon')]),
         dict(k='zero', head='Chip AI [[lấy phần]]',
              cuts=[dict(clip='r_mc_tien'),
                    dict(clip='r_wafer_dai', at='dành làm'),
                    dict(clip='r_cam_dt', at='Nvidia'),
                    dict(clip='r_wafer_cau_vong', at='laptop')]),
         dict(k='mot_nua', head='Một nửa [[công suất]]',
              cuts=[dict(clip='r_mc_den', frm=TINH, to=TINH),
                    dict(clip='r_mc_tran', frm=TINH, to=TINH, at='đơn hàng'),
                    dict(clip='r_mc_san', frm=TINH, to=TINH, at='khoảng một nửa'),
                    dict(clip='r_mc_cuoi', frm=TINH, to=TINH, at='sản xuất')]),
         dict(k='du_bao', head='Sớm nhất [[2028]]',
              cuts=[dict(clip='r_dat_lai'),
                    dict(clip='f_ke_thua', at='chừng nào'),
                    dict(clip='r_lac_dau', at='giá chip'),
                    dict(clip='r_wafer_ke', at='ổn định'),
                    dict(clip='r_mc_ket', at='2028')]),
     ])

outro('Tóm lại, <#0.2#> IDC dự kiến giá chip nhớ chưa dừng tăng, chỉ chậm lại, <#0.2#> còn mốc ổn định là dự báo của riêng một hãng.',
      title='', kicker='', sub='',
      show='Tóm lại, IDC dự kiến giá chip nhớ chưa dừng tăng, chỉ chậm lại, còn mốc ổn định là dự báo của riêng một hãng.',
      beats=[dict(k='chot', cuts=[dict(clip='r_nhin_hai_may'),
                                  dict(clip='f_gat_dau', at='chưa dừng'),
                                  dict(clip='f_wafer_lui', at='còn mốc')])])

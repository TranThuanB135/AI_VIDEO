# -*- coding: utf-8 -*-
"""Video ngắn tin + mẹo kiểm: AirPods Pro 3 làm iPhone đầy bộ nhớ vì tải đi tải lại một bản cập nhật (khoảng 49 giây, dọc 9:16). Viết 30/12/2026.
Chỉ nội dung: CHƯA thu giọng, CHƯA tạo hình, CHƯA tốn credit. Người viết không tự duyệt: subagent duyệt riêng ghi duyet.md.
Nguồn T: bài phân tích của một nhà phát triển trên Apple Developer Forums thread 865782 (danh mục ghi phiên bản 91 với phần phụ
3,431,000,029,700,000, tức 91.x lớn hơn bản 9.1.47.0 tai nghe đang chạy; mỗi lần kết nối 7–8 bản sao khoảng 18 MB bị từ chối; máy người viết
khoảng 120–137 GB Dữ liệu hệ thống sau bốn tuần), MacRumors 28/12/2026 trích lời đính chính của chính nhà phát triển: bản sao CÓ bị xóa nhưng rất chậm,
việc dọn ngừng khi tai nghe đang kết nối ("They are deleted, but very slowly.", "The pruner pauses whenever AirPods are connected"), MacRumors 28/12/2026 (18MB mỗi bản, "some devices", cách kiểm, quên thiết bị trong Bluetooth),
trang hỗ trợ Apple (Cài đặt > Cài đặt chung > Dung lượng; Bluetooth > nút thông tin (chữ i) > Quên thiết bị này). Kiểm 30/12/2026: Apple chưa sửa, chưa lên tiếng.
Sửa theo duyet.md và doi-chieu-truoc.md vòng 1 (30/12/2026).
Điều kiện duyệt đề tài (de-tai.md): AirPods Pro 3 ở câu 1; nguyên nhân là chẩn đoán của một nhà phát triển, Apple chưa lên tiếng;
"không phải máy nào cũng bị"; số chỉ mức T; câu bất ngờ ở câu 3; không hứa lấy lại dung lượng, không khuyên xóa máy; kiểm lại trước khi gen giọng.
Nhân vật: Nhi (chỉ ở cảnh người dùng, ít lộ mặt); cảnh nhà phát triển là bóng lưng không mặt.
"""
from docfilm import conf, shot, outro

conf(kind='short',
     title='AirPods Pro 3 làm iPhone đầy bộ nhớ vì một số phiên bản ghi sai',
     slug='airpods-pro-3-day-bo-nho',
     era=(2026, 2026),
     marks=[],
     khop_hinh=True,
     brand='Dealy',
     site='',
     logo='',
     cta=[],
     follow='',
     topic_why={
         'tin': 'MacRumors 28/12/2026 "Your AirPods Pro 3 Might Be Eating Your iPhone\'s Storage" (đọc 30/12/2026); kiểm 30/12/2026: Apple chưa sửa, chưa lên tiếng.',
         'sai': 'Người dùng xóa ảnh, xóa app mà bộ nhớ vẫn đầy, vì phần phình ra nằm ở Dữ liệu hệ thống, do iPhone chép đi chép lại bản cập nhật tai nghe (Apple Developer Forums thread 865782).',
     },
     hook_q='Dùng AirPods Pro 3 mà iPhone tự đầy bộ nhớ, mục Dữ liệu hệ thống to bất thường, là vì sao?',
     ket='viec',
     mo_dau='chuyen-cua-ban',
     mo_dau_canh='giây 0: clip AI bàn tay cầm điện thoại đang sáng, màn hình là thanh dung lượng gần đầy màu đỏ, bên cạnh hộp tai nghe trắng trơn mở nắp; '
                 'nhãn "Dữ liệu hệ thống tăng vọt" do engine chèn (không số GB ở 3 giây đầu); giây 1,3: ảnh chính thức AirPods Pro 3 của Apple đúng lúc đọc tên; '
                 'giây 2,6: cận thanh đỏ dâng gần kín; chữ to "iPhone [[đầy bộ nhớ]]" từ khung 0.',
     payoff_2s='giây 0-2: chính chiếc điện thoại sắp đầy bộ nhớ và hộp tai nghe là thứ câu 1 hỏi; câu 2 và 3 trả lời ngay: lỗi ở danh sách cập nhật tai nghe Apple đưa lên mạng, số phiên bản ghi sai lớn hơn bản đang chạy')

TINH = [0.5, 0.5, 1]


def c(k, at=None, vat=False):
    d = dict(clip=k, frm=TINH, to=TINH)
    if at:
        d['at'] = at
    if vat:
        d['vat'] = True
    return d


SAY = ('Chào các bạn, dùng AirPods Pro ba mà iPhone đầy bộ nhớ? '
       'Theo một nhà phát triển phân tích trên diễn đàn Apple, lỗi ở danh sách cập nhật tai nghe Apple đưa lên mạng; Apple chưa lên tiếng. '
       'Số phiên bản tai nghe bị ghi sai, có đoạn dài mười sáu chữ số, lớn hơn bản đang chạy, nên iPhone tưởng luôn có bản mới. '
       'Mỗi lần kết nối, iPhone tạo bảy, tám bản sao, mỗi bản mười tám MB; tai nghe từ chối, máy xóa rất chậm, ngừng hẳn khi đang kết nối. '
       'Trên máy nhà phát triển đó, Dữ liệu hệ thống lên tới một trăm ba mươi bảy gi ga bai sau bốn tuần. '
       'Không phải máy nào cũng bị; xem Cài đặt, Cài đặt chung, Dung lượng iPhone, Dữ liệu hệ thống.')

SHOW = ('Chào các bạn, dùng AirPods Pro 3 mà iPhone đầy bộ nhớ? '
        'Theo một nhà phát triển phân tích trên diễn đàn Apple, lỗi ở danh sách cập nhật tai nghe Apple đưa lên mạng; Apple chưa lên tiếng. '
        'Số phiên bản tai nghe bị ghi sai, có đoạn dài mười sáu chữ số, lớn hơn bản đang chạy, nên iPhone tưởng luôn có bản mới. '
        'Mỗi lần kết nối, iPhone tạo bảy, tám bản sao, mỗi bản 18 MB; tai nghe từ chối, máy xóa rất chậm, ngừng hẳn khi đang kết nối. '
        'Trên máy nhà phát triển đó, Dữ liệu hệ thống lên tới 137 GB sau bốn tuần. '
        'Không phải máy nào cũng bị; xem Cài đặt, Cài đặt chung, Dung lượng iPhone, Dữ liệu hệ thống.')

shot(SAY, show=SHOW,
     beats=[
         dict(k='mo', head='iPhone [[đầy bộ nhớ]]', label='Dữ liệu hệ thống tăng vọt',
              cuts=[c('a_mo', vat=True), c('o_hero', at='AirPods'), c('a_day', at='mà iPhone')]),
         dict(k='nguon', head='Lỗi ở [[danh sách]]',
              cuts=[c('a_dev'), c('a_log', at='phân tích'), c('v_nguon0', at='lỗi ở'), c('v_nguon1', at='Apple đưa'), c('v_nguon2', at='Apple chưa')]),
         dict(k='so', head='Phiên bản [[ghi sai]]',
              cuts=[c('s_so'), c('s_lon', at='lớn hơn'), c('a_tai', at='nên iPhone')]),
         dict(k='vong', head='Xóa [[không kịp]]',
              cuts=[c('a_deo'), c('s_vong', at='iPhone tạo'), c('a_hop0', at='máy xóa')]),
         dict(k='gb', head='Lên tới [[137 GB]]',
              cuts=[c('a_hop1'), c('v_gb0', at='Dữ liệu'), c('v_gb1', at='lên tới'), c('v_gb2', at='sau bốn')]),
         dict(k='kiem', head='Kiểm [[ngay]]',
              cuts=[c('o_tap'), c('o_tau', at='nào cũng'), c('s_duong', at='xem Cài')]),
     ])

outro('Nếu mục này tăng nhanh, tạm vào Cài đặt, Bluetooth, bấm chữ i cạnh tên tai nghe, chọn Quên thiết bị này; kết nối lại là lặp lại. <#0.3#> Hẹn gặp lại các bạn nhé.',
      title='', kicker='', sub='',
      show='Nếu mục này tăng nhanh, tạm vào Cài đặt, Bluetooth, bấm chữ i cạnh tên tai nghe, chọn Quên thiết bị này; kết nối lại là lặp lại. Hẹn gặp lại các bạn nhé.',
      beats=[dict(k='quen', cuts=[c('a_tang'), c('s_bt', at='tạm vào'), c('a_hop2', at='kết nối lại')]),
             dict(k='chao', cuts=[dict(clip='a_chao')])])

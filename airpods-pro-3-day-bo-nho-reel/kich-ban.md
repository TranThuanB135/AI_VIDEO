# Kịch bản: AirPods Pro 3 làm iPhone đầy bộ nhớ vì một số phiên bản ghi sai (30/12/2026)

Câu hỏi của người xem: Dùng AirPods Pro 3 mà iPhone tự đầy bộ nhớ, mục Dữ liệu hệ thống to bất thường, là vì sao?
Kiểu kết: viec (một việc làm ngay: thấy Dữ liệu hệ thống tăng nhanh thì tạm Quên thiết bị này trong Bluetooth, biết rằng kết nối lại là lặp lại) + lời chào kết chuẩn "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
Kỹ thuật dùng: 1 (câu hỏi người xem, câu 1, có "AirPods Pro 3" ngay sau lời chào), 2 (đi từ chỗ người xem bực: bộ nhớ tự đầy), 7 (lý do bất ngờ: một số phiên bản ghi sai dài mười sáu chữ số làm iPhone tưởng luôn có bản mới, câu 3), 5 (số từ việc thật: bảy, tám bản khoảng 18 MB mỗi lần kết nối; máy một người khoảng 137 GB sau bốn tuần, câu 4, 5), 3 (một hình so sánh xuyên bài bằng hình: chồng thùng giấy cao dần trong kho, câu 4, 5, 7), 8 (kết bằng việc làm ngay).
Độ dài: 6 câu thân bài, câu kết và câu chào (8 câu). `check.py` đếm 134 từ đọc, ước khoảng 42 giây theo nhịp đọc của máy (cùng cách đếm đã cho reel pin-silicon-carbon 153 từ, khoảng 48 giây); theo 0,296 giây mỗi tiếng của `kich-ban-ngan.md` thì khoảng 38 đến 39 giây cộng các dấu ngắt. Chưa thu giọng: đo lại khi có giọng. Câu bất ngờ là câu 3, ước bắt đầu khoảng giây 10, chữ "mười sáu chữ số" khoảng giây 12 (điều kiện 4 của `de-tai.md`).

| Câu | Phần | Lời đọc (show) | Giọng |
|---|---|---|---|
| 1 | Mở | Chào các bạn, dùng AirPods Pro 3 mà iPhone đầy bộ nhớ? | thân mật, hơi lo giùm người xem; lời chào ngắn rồi vào ngay; nhấn "AirPods Pro 3" và "đầy bộ nhớ"; lên giọng hỏi ở cuối |
| 2 | Nguồn | Theo một nhà phát triển phân tích trên diễn đàn Apple, lỗi ở danh mục cập nhật; Apple chưa lên tiếng. | đều, rõ, như kể lại lời người khác; nhấn "nhà phát triển"; dừng tự nhiên ở dấu chấm phẩy, hạ giọng ở "Apple chưa lên tiếng" |
| 3 | Bất ngờ | Số phiên bản tai nghe bị ghi sai thành mười sáu chữ số, nên iPhone tưởng luôn có bản mới. | ngạc nhiên, chậm lại; nhấn "ghi sai" và "mười sáu chữ số"; nói nhanh hơn ở vế "nên iPhone tưởng..." như vừa hiểu ra |
| 4 | Cơ chế | Mỗi lần kết nối, iPhone tạo bảy, tám bản khoảng 18 MB; tai nghe từ chối, máy không xóa. | nhịp đều như đếm; nhấn "bảy, tám bản"; dừng ngắn ở dấu chấm phẩy; nhấn "không xóa" ở cuối |
| 5 | Số | Máy nhà phát triển đó lên khoảng 137 GB sau bốn tuần. | chậm, rõ từng số; nhấn "một trăm ba mươi bảy"; nhấn nhẹ "bốn tuần" |
| 6 | Kiểm | Không phải máy nào cũng bị; xem Cài đặt, Cài đặt chung, Dung lượng iPhone, Dữ liệu hệ thống. | trấn an ở vế đầu; dừng tự nhiên ở dấu chấm phẩy; đọc đường dẫn chậm, ngắt nhẹ sau mỗi dấu phẩy như chỉ từng bước |
| 7 | Kết (viec) | Nếu tăng nhanh, tạm vào Bluetooth, chọn Quên thiết bị này; kết nối lại là lặp lại. | dặn dò, chắc chắn; nhấn "tạm" và "Quên thiết bị này"; vế cuối nói nhẹ như lời nhắc |
| 8 | Chào kết | Hẹn gặp lại các bạn nhé. | ấm, nhẹ; ngắt 0,3 giây trước câu |

Đọc số và chữ: "AirPods Pro 3" trong lời đọc viết "AirPods Pro ba"; "18 MB" = "mười tám MB" (`doc/phat_am.json` đã có MB = "mê ga bai"); "137 GB" viết thẳng trong lời đọc "một trăm ba mươi bảy gi ga bai" vì `phat_am.json` chưa có GB (đề xuất thêm GB = "gi ga bai", không tự sửa tệp dùng chung). "mười sáu chữ số" không đọc nguyên con số (điều kiện 4). Giọng 11max có thể đọc lạ "AirPods", "iPhone", "Bluetooth": nghe ở lần thu đầu, sai thì viết theo âm ("e pót", "ai phôn", "blu tút").
Ngắt trong `say`: chỉ còn `<#0.3#>` trước lời chào kết; các dấu `<#0.2#>` khác đã bỏ để reel ngắn lại, chỗ ngắt dựa vào dấu phẩy, dấu chấm phẩy (nhấn "mười sáu chữ số", "không xóa" bằng cách đặt ở cuối vế). Không dùng `cam=` (chưa biết 11max có chuyển tiếp cảm xúc không).
Nhân vật: chỉ Nhi ở cảnh người dùng, không nói; giọng đọc 11max là giọng duy nhất.
Chưa duyệt: người viết không tự duyệt.

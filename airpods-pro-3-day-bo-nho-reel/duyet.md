# Duyệt kịch bản: airpods-pro-3-day-bo-nho (AirPods Pro 3 làm iPhone đầy bộ nhớ), VÒNG 1

Mã kịch bản: 4db110e445
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 30/12/2026 18:06 UTC, vòng 1. Không viết kịch bản này, không viết `de-tai.md`.
Đã đọc: skill `duyet-kich-ban` (toàn bộ) và `references/so-lieu-trang.md`; `video-ngan` mục 0b, 0c, 2, 3, 4; `prompt-video-chi-tiet`; `tieu-de` mục 2; `de-tai.md`, `research.md`, `script.py`, `kich-ban.md`, `title.txt`, `tieu-de-de-xuat.md`, `tai-nguyen.json`, `giao-may.md`, kết quả `check.py` (0 HỎNG về kịch bản; 5 HỎNG còn lại là clip chưa tạo, giấy phép, bảng ảnh, kế hoạch hình chưa duyệt: bình thường ở bước này).

Nguồn tự mở ngày 30/12/2026 (không dựa vào ghi chú người viết):
- N1 Apple Developer Forums thread 865782 (bản lưu): "FirmwareVersionMajor = 91 and a FirmwareVersionMinor of about 3.4 quadrillion (3,431,000,029,700,000)"; "the earbuds themselves report 9.1.47.0"; "firmware version 91.x is "available on MobileAsset""; "uarpd stages an expanded ~18 MB copy ... the accessory rejects it ... and the copy is never deleted"; "7–8 copies per connection"; "~120–137 GB of System Data in four weeks". Không có trả lời của nhân viên Apple.
- N2 MacRumors 28/12/2026 (Juli Clover): "each one is 18MB"; "on some devices"; "Some AirPods Pro 3 users aren't affected at all"; Settings > General > iPhone Storage > System Data; "forget the device in Settings > Bluetooth"; "Reconnecting the AirPods Pro 3 will cause affected iPhones to start unpacking firmware copies again"; "Until Apple fixes the problem". **Bài trích lời đính chính của chính nhà phát triển: "One correction to my original post: the copies are not "never deleted"." "They are deleted, but very slowly."; "The pruner pauses whenever AirPods are connected, and even when it runs, most attempts fail."; và số đo "116 copies were removed and 468 were added" trong 37 giờ.** `research.md` chưa ghi đính chính này.
- Kiểm Apple đã sửa chưa (điều kiện 6): **chưa**. iTechify 30/12/2026 12:01 UTC: "As of December 29, Apple hadn't publicly acknowledged the problem.", "There's no announced date for a fix.", và "Apple Support escalated the case that day, but the catalog was still wrong". EDMTunes 30/12/2026 17:50 UTC: "Until Apple issues a server-side catalog correction or software patch". MacRumors không có dòng cập nhật.
- Tên mục tiếng Việt: trang Apple VN chưa mở được chữ "Dữ liệu hệ thống"; báo Việt (FPT Shop, Báo Hà Tĩnh, Viettel Store, Quản Trị Mạng) đều gọi mục này là "Dữ liệu hệ thống" trong "Cài đặt > Cài đặt chung > Dung lượng iPhone". Chấp nhận; người dựng đối chiếu máy thật nếu có.

## Kiểm điều kiện của `de-tai.md`
1. "AirPods Pro 3" ngay sau lời chào: ĐẠT.
2. Chủ thể: ĐẠT. "Theo một nhà phát triển phân tích trên diễn đàn Apple", "Apple chưa lên tiếng", "Không phải máy nào cũng bị".
3. Số chỉ mức T: ĐẠT ở lời đọc (18 MB, bảy tám bản, 137 GB của một máy). **LỆCH ở hình**: nhãn mở đầu "Dữ liệu hệ thống: 137 GB" gắn số của một máy vào điện thoại "của người xem" từ giây 0 (xem câu 1 bảng dưới).
4. Bất ngờ ở câu 3, khoảng giây 10 đến 12, không đọc nguyên số: ĐẠT về vị trí; **sai một phần về nội dung** (câu 3 bảng dưới).
5. Việc làm ngay chỉ nói điều nguồn ghi: ĐẠT về phạm vi (không hứa lấy lại dung lượng, không khuyên xóa máy); **thiếu bước bấm** ở câu 7.
6. Kiểm lại Apple đã sửa chưa: ĐẠT, chưa sửa ở 30/12/2026 18:06 UTC. **Phải kiểm lại lần nữa ngay trước khi thu giọng.**
7 đến 11 (hình): duyệt ở `doi-chieu-truoc.md`.

## Cả bài
1. Câu hỏi của người xem: rõ ở câu 1, đúng `hook_q` ("Dùng AirPods Pro 3 mà iPhone tự đầy bộ nhớ ... là vì sao?").
2. Bất ngờ ở câu: câu 3, số phiên bản ghi sai làm iPhone tưởng luôn có bản mới (kỹ thuật 7). Có thật, nhưng cách nói hiện tại sai một phần (bảng dưới).
3. Đặc thù: có. AirPods Pro 3, số phiên bản 16 chữ số, 18 MB, bảy tám bản mỗi lần kết nối, 137 GB sau bốn tuần, đường dẫn Dung lượng iPhone, Quên thiết bị này. Thay đề tài khác thì không đọc được.
4. Hình ảnh so sánh: một ẩn dụ chồng thùng giấy trong kho (câu 4, 5, 7), chỉ bằng hình, không nói thành lời. Không có ẩn dụ thứ hai.
5. Một mạch (câu bỏ được): hỏi (1) → nguồn và chỗ lỗi (2) → vì sao (3) → cơ chế (4) → hậu quả trên một máy (5) → ai bị, cách kiểm (6) → cách tạm (7) → chào (8). Không câu nào bỏ được.
6. Kết: `ket='viec'` đúng: câu 7 là việc làm ngay, câu 8 "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "Một số iPhone đi cùng AirPods Pro 3 bị đầy bộ nhớ vì chép mãi bản cập nhật tai nghe" đúng sự thật ("some devices"; MacRumors tự thử thấy chép lặp), khớp câu 1, 4, 6; 82 ký tự trước hashtag, 3 hashtag. Chỗ chưa tự nhiên: "đi cùng" (gợi ý dưới). Thân mô tả đúng. `tieu-de-de-xuat.md` phương án B ("mà không xóa") nay **sai sự thật** theo đính chính ở N2: không được chọn B như đang viết.

Tám kỹ thuật: 1 (câu 1), 2 (bộ nhớ tự đầy), 3 (thùng giấy, bằng hình), 5 (số, câu 4, 5), 7 (câu 3), 8 (việc làm ngay, câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, dùng AirPods Pro 3 mà iPhone đầy bộ nhớ?" Một ý, không liệt kê; 13 tiếng, đọc khoảng 3,5 giây.
2. Chữ trên hình: dòng lớn "iPhone đầy bộ nhớ" (4 chữ, đọc được trong một giây, không trùng y lời đọc), cộng nhãn "Dữ liệu hệ thống: 137 GB". Tắt tiếng vẫn hiểu. Nhãn 137 GB phải sửa (bảng dưới).
3. Hình 0,1s / 1,5s / 3s: tay cầm điện thoại sáng, thanh dung lượng gần đầy màu đỏ, hộp tai nghe trắng mở nắp bên cạnh (a_mo) / ảnh chính thức AirPods Pro 3 của Apple lúc đọc tên (o_hero) / cận thanh đỏ dâng gần kín (a_day). **Chưa xem hình thật, chỉ đọc `script.py` và prompt g_may.** Hình 0,1 giây cho thấy chính điều câu 1 nói, đang chuyển động.
4. Nghe và nhìn cùng một ý: có (tai nghe, điện thoại đầy bộ nhớ).
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, dùng AirPods Pro 3 mà iPhone đầy bộ nhớ?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu. Từ chỉ trỏ đã soát: "đó" (câu 5 "nhà phát triển đó": trỏ câu 2, chỉ có một nhà phát triển nên hiểu được), "này" (câu 7 "Quên thiết bị này" là tên nút, không chỉ trỏ). Không có "thế này", "cái này", "như vậy", "ở đây".
Câu phải nhìn hình hoặc phải biết trước mới hiểu: **câu 2** ("danh mục cập nhật" là danh mục gì, của ai), **câu 4** ("bảy, tám bản khoảng 18 MB": bản gì, 18 MB mỗi bản hay cả bảy tám bản), **câu 5** ("lên khoảng 137 GB": cái gì lên; người chỉ nghe có thể hiểu là máy 137 GB). Ghi HỎNG trong bảng "Từng câu".

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: "Gõ hai cái vào lưng iPhone" (tay cầm iPhone ở 0,1 giây, 44% qua 3 giây) và "Giọt nước lên màn hình" (tay cầm điện thoại, 27%); khác ở chỗ đây là tay trong clip AI và có chữ lớn từ khung đầu như "Quên bật chế độ máy bay" (39%). Không giống các bài thấp (hình vẽ, người lạ, khung tối, câu 1 liệt kê ba thứ).
2. Độ dài: 134 từ đọc, `check.py` ước khoảng 42 giây; trong khung 35 đến 45 giây (bộ B). Các sửa dưới thêm khoảng 10 đến 15 tiếng: vẫn dưới 45 giây nếu giữ câu gọn.
3. Bất ngờ ở khoảng giây: câu 3, khoảng giây 10 đến 12, đúng khuyến nghị 8 đến 12 (bộ B).
4. Kết hợp dạng: tin có việc kiểm ngay, các bước bấm hiện bằng sơ đồ (s_duong, s_bt): dạng được lưu nhiều nhất (bộ B). Không xin chia sẻ, bình luận.
5. Số đã cũ chưa: **bộ A và B đọc 16/12/2026, hôm nay 30/12/2026 là 14 ngày: đã tới hạn cũ.** Không phải lỗi chặn; nhắc chủ gửi ảnh số liệu mới trong Meta Business Suite (cách ở cuối tệp số liệu).

## Giọng
Cột Giọng đủ 8 câu, hợp nghĩa (câu 3 chậm lại, ngạc nhiên; câu 6 trấn an rồi đọc đường dẫn chậm). Chỉ có `<#0.3#>` trước câu chào; các chỗ ngắt khác dựa vào dấu phẩy, chấp nhận. Khi sửa câu 4, đổi ghi chú "nhấn 'không xóa'" theo chữ mới.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 4 | **Sai sự thật**: "máy không xóa". Chính nhà phát triển đã đính chính (MacRumors N2): bản sao có bị xóa nhưng rất chậm, việc dọn dừng khi tai nghe đang kết nối. Kèm theo: đầu đề beat `head='Tải mãi [[không xóa]]'` cũng sai (và "tải" sai: máy giải nén bản sao, không tải lại). | Lời: "Mỗi lần kết nối, iPhone tạo bảy, tám bản sao, mỗi bản khoảng 18 MB; tai nghe từ chối, còn máy xóa rất chậm." (hoặc "...máy xóa không kịp"). Head: "Xóa [[không kịp]]" hoặc "Bản sao [[chất đống]]". Ghi đính chính vào `research.md` N1, N2 (mức T, trích nguyên câu MacRumors). Sửa `tieu-de-de-xuat.md` phương án B (bỏ "mà không xóa"). |
| 4 | Chỉ nghe thì mơ hồ: "bảy, tám bản khoảng 18 MB" (bản gì; 18 MB mỗi bản hay tổng). | Đã gộp trong câu sửa trên: "bảy, tám bản sao, mỗi bản khoảng 18 MB". |
| 3 | Sai một phần: nguồn ghi phiên bản 91 cộng phần phụ khoảng 3,4 triệu tỷ (16 chữ số); "số phiên bản bị ghi sai thành mười sáu chữ số" làm người nghe hiểu cả số phiên bản chỉ là một số 16 chữ số. Lý do iPhone tưởng có bản mới là số ghi sai lớn hơn bản tai nghe đang chạy (91.x so với 9.1.47.0). | "Số phiên bản tai nghe bị ghi sai thành một con số khổng lồ, có đoạn dài mười sáu chữ số, lớn hơn bản đang chạy, nên iPhone tưởng luôn có bản mới." Hình s_so sửa theo (xem `doi-chieu-truoc.md`). |
| 2 | Chỉ nghe thì mơ hồ: "lỗi ở danh mục cập nhật" (danh mục gì, của ai; người 35 tuổi trở lên không biết khái niệm này). | "...lỗi nằm ở danh sách bản cập nhật tai nghe mà Apple đưa lên mạng; Apple chưa lên tiếng công khai." ("công khai" vì nhà phát triển kể bộ phận hỗ trợ Apple đã chuyển vụ việc lên cấp trên, iTechify 30/12). Thẻ v_nguon0 đổi chữ "lỗi ở danh mục cập nhật" theo. |
| 5 | Chỉ nghe thì mơ hồ: "Máy nhà phát triển đó lên khoảng 137 GB" (cái gì lên 137 GB). Nguồn ghi "~120–137 GB": 137 là mức cao. | "Trên máy nhà phát triển đó, mục Dữ liệu hệ thống lên tới khoảng 137 GB sau bốn tuần." (nêu "Dữ liệu hệ thống" ở đây cũng giúp câu 6, 7 dễ hiểu). |
| 7 | Đường vào menu thiếu bước (lỗi đã gặp ở bảng 7 lỗi mơ hồ): trong Bluetooth phải bấm nút thông tin cạnh tên tai nghe mới thấy "Quên thiết bị này" (N4: "Tap the More Info button"). "Nếu tăng nhanh": cái gì tăng. | "Nếu mục này tăng nhanh, tạm vào Cài đặt, Bluetooth, bấm chữ i cạnh tên tai nghe, chọn Quên thiết bị này; kết nối lại là lặp lại." Sơ đồ s_bt thêm bước "chữ i cạnh tên tai nghe". |
| 1 (hình) | Nhãn `label='Dữ liệu hệ thống: 137 GB'` ở giây 0: số của một máy (N1) hiện như số trên máy người xem, trước khi lời đọc nói đó là một máy; người rời ở giây 3 mang đi ý "đầy tới 137 GB" (điều kiện 3 cấm nói như nhiều người bị). | Bỏ số: `label='Dữ liệu hệ thống tăng vọt'` hoặc chỉ `'Dữ liệu hệ thống'`. Số 137 GB chỉ ở thẻ v_gb câu 5. |

Gợi ý không chặn (sửa chữ lời đọc nào thì mã đổi, phải duyệt lại):
1. `title.txt` dòng 1: "đi cùng" nghe dịch; tự nhiên hơn: "Một số iPhone dùng với AirPods Pro 3 bị đầy bộ nhớ vì chép mãi bản cập nhật tai nghe".
2. Câu 6: "để kiểm, vào Cài đặt, Cài đặt chung, Dung lượng iPhone, xem mục Dữ liệu hệ thống" rõ hơn "xem Cài đặt, ...".
3. `research.md` N3: ghi nguồn tiếng Việt đã thấy cho chữ "Dữ liệu hệ thống" (báo Việt), hoặc đối chiếu máy thật.
4. Ngay trước khi thu giọng: mở lại MacRumors, diễn đàn Apple thread 865782 và tìm "AirPods Pro 3 storage fix"; Apple sửa danh mục thì đổi câu 2, câu 7 hoặc dừng reel (điều kiện 6). Tin hết hạn nhanh: đăng sớm.
5. Khi nghe bản giọng: "AirPods Pro ba", "iPhone", "Bluetooth", "MB", "gi ga bai".

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

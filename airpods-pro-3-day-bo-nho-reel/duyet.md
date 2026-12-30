# Duyệt kịch bản: airpods-pro-3-day-bo-nho (AirPods Pro 3 làm iPhone đầy bộ nhớ), VÒNG 2

Mã kịch bản: b1a8bb513e
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 30/12/2026, vòng 2. Không viết kịch bản này, không viết `de-tai.md`, không ghi vòng 1. Đã đọc `duyet.md` vòng 1 (mã 4db110e445, SỬA) rồi kiểm từng lỗi; đọc lại toàn bộ skill `duyet-kich-ban` và `references/so-lieu-trang.md`; `video-ngan` mục 0b, 0c, 2, 3, 4; `prompt-video-chi-tiet`; `tieu-de` mục 2; `de-tai.md`, `research.md`, `script.py`, `kich-ban.md`, `title.txt`, `tieu-de-de-xuat.md`, `tai-nguyen.json`, `giao-may.md`, `dung_anh.py`, `doc/canh/airpods_bo_nho.py`; kết quả `check.py` (mã b1a8bb513e; HỎNG còn lại là kế hoạch hình chờ duyệt, clip chưa tạo, giấy phép, bảng ảnh: bình thường ở bước này).

Nguồn tự mở ngày 30/12/2026 (không dựa vào ghi chú người viết):
- N1 Apple Developer Forums thread 865782 (bản lưu): "FirmwareVersionMajor = 91 and a FirmwareVersionMinor of about 3.4 quadrillion (3,431,000,029,700,000)"; "the earbuds themselves report 9.1.47.0 over UARP"; "uarpd stages an expanded ~18 MB copy"; "7–8 copies per connection."; "~120–137 GB of System Data in four weeks"; "Erasing the iPhone does not fix it". Không có trả lời của nhân viên Apple, không nói có bản sửa. Khớp câu 2, 3, 4, 5.
- N2 MacRumors 28/12/2026 1:43 pm PST (Juli Clover): "each one is 18MB"; "some devices"; "Settings > General > iPhone Storage > System Data"; "forget the device in Settings > Bluetooth"; kết nối lại "start unpacking firmware copies again"; đính chính của nhà phát triển: "They are deleted, but very slowly.", "The pruner pauses whenever AirPods are connected." (đo trên iOS 27.4 beta: "116 copies were removed and 468 were added"); "Until Apple fixes the problem"; không có dòng cập nhật, không có lời Apple. Khớp câu 4, 6, 7.
- Apple đã sửa chưa (điều kiện 6): **chưa**. Trang hỗ trợ Apple "About firmware updates for AirPods" (support.apple.com/en-us/106340, bản lưu 30/12/2026): bản mới nhất của AirPods Pro 3 vẫn là 9B47, ghi chú chỉ "Bug fixes and other improvements". iTechify 30/12/2026 12:01 UTC: "As of December 29, Apple hadn't publicly acknowledged the problem.", "There's no announced date for a fix.", "Apple Support escalated the case that day, but the catalog was still wrong when checked again." BigGo 29/12/2026: "Apple has not announced a fix", Apple không trả lời yêu cầu bình luận. it-boltwise 29/12/2026: "Eine offizielle Stellungnahme von Apple liegt in den Berichten nicht vor." "Apple chưa lên tiếng" (câu 2) vẫn đúng.
- Ảnh Newsroom (N6, bản tiếng Anh): `lifestyle-01` "a user wearing AirPods Pro 3 during a workout"; `lifestyle-02` "a user wearing AirPods Pro 3 while commuting on a train". Khớp o_tap, o_tau.

## Kiểm lỗi vòng 1
1. Câu 4 "máy không xóa" (sai sự thật): ĐÃ SỬA, nay "máy xóa rất chậm, ngừng hẳn khi đang kết nối" đúng N2; head đổi "Xóa [[không kịp]]"; `research.md` N1, N2 ghi đính chính; `tieu-de-de-xuat.md` B bỏ "mà không xóa". Đúng.
2. Câu 4 "bảy, tám bản khoảng 18 MB" mơ hồ: ĐÃ SỬA "bảy, tám bản sao, mỗi bản 18 MB". Đúng.
3. Câu 3 số phiên bản: ĐÃ SỬA "có đoạn dài mười sáu chữ số, lớn hơn bản đang chạy". Đúng N1 (91 lớn hơn 9; 16 chữ số là phần phụ).
4. Câu 2 "danh mục cập nhật": ĐÃ SỬA "danh sách cập nhật tai nghe Apple đưa lên mạng". Bỏ chữ "công khai" mà vòng 1 gợi ý: chấp nhận, "lên tiếng" đã là nói công khai, và việc bộ phận hỗ trợ chuyển vụ việc lên cấp trên cho một người không phải lên tiếng.
5. Câu 5 "lên khoảng 137 GB": ĐÃ SỬA "Dữ liệu hệ thống lên tới 137 GB sau bốn tuần". Đúng (mức cao của khoảng 120–137 nguồn ghi, nói rõ một máy).
6. Câu 7 thiếu bước: ĐÃ SỬA "bấm chữ i cạnh tên tai nghe" (N4 "Tap the More Info button"); "Nếu mục này tăng nhanh" trỏ "Dữ liệu hệ thống" ở câu liền trước. Đúng.
7. Nhãn 137 GB ở giây 0: ĐÃ SỬA `label='Dữ liệu hệ thống tăng vọt'`. Đúng.
Gợi ý vòng 1 đã làm: "đi cùng" thành "dùng với" trong `title.txt`.

## Kiểm điều kiện của `de-tai.md`
1. "AirPods Pro 3" ngay sau lời chào: ĐẠT.
2. Chủ thể: ĐẠT ("Theo một nhà phát triển phân tích trên diễn đàn Apple", "Apple chưa lên tiếng", "Không phải máy nào cũng bị").
3. Số chỉ mức T: ĐẠT (18 MB mỗi bản, bảy tám bản mỗi lần kết nối, 137 GB của một máy); nhãn 3 giây đầu không còn số.
4. Câu bất ngờ ở câu 3, không đọc nguyên số: ĐẠT; ước bắt đầu khoảng giây 12,7 (câu 2 dài thêm sau sửa), "mười sáu chữ số" khoảng giây 15: lệch nhẹ khỏi khung 8–12 (xem "So với số liệu").
5. Việc làm ngay chỉ nói điều nguồn ghi: ĐẠT (không hứa lấy lại dung lượng, không khuyên xóa máy, không hạ cấp).
6. Apple đã sửa chưa: ĐẠT, chưa sửa ở 30/12/2026. **Máy local phải kiểm lại lần nữa ngay trước khi thu giọng.**
7 đến 11 (hình): `doi-chieu-truoc.md`.

## Cả bài
1. Câu hỏi của người xem: rõ ngay câu 1, đúng `hook_q` (dùng AirPods Pro 3 mà iPhone tự đầy bộ nhớ, vì sao).
2. Bất ngờ ở câu: câu 3, số phiên bản ghi sai lớn hơn bản đang chạy nên iPhone tưởng luôn có bản mới (kỹ thuật 7); câu 4 thêm một ý không ngờ: chính lúc đang kết nối máy ngừng dọn.
3. Đặc thù: AirPods Pro 3, số phiên bản có đoạn 16 chữ số, 18 MB mỗi bản, bảy tám bản mỗi lần kết nối, 137 GB sau bốn tuần, đường Cài đặt, Cài đặt chung, Dung lượng iPhone, Dữ liệu hệ thống, nút chữ i, Quên thiết bị này. Thay đề tài khác thì không đọc được.
4. Hình ảnh so sánh: một ẩn dụ thùng giấy trong kho (câu 4, 5, 7), chỉ bằng hình; không ẩn dụ thứ hai.
5. Một mạch (câu bỏ được): hỏi (1) → ai nói, lỗi ở đâu, Apple chưa lên tiếng (2) → vì sao (3) → cơ chế chất đống (4) → hậu quả trên một máy (5) → không phải ai cũng bị, cách kiểm (6) → cách tạm (7) → chào (8). Không câu nào bỏ được trọn; mỗi câu mang một điều kiện của `de-tai.md`.
6. Kết: `ket='viec'` đúng, câu 7 là việc làm ngay, câu 8 "Hẹn gặp lại các bạn nhé."; không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "Một số iPhone dùng với AirPods Pro 3 bị đầy bộ nhớ vì chép mãi bản cập nhật tai nghe": đúng độ chắc ("some devices"), khớp câu 1, 4, 6; tự nhiên khi đọc to; không lộ chi tiết số phiên bản. Thân mô tả ("xóa rất chậm", "Apple chưa lên tiếng") đúng nguồn.

Tám kỹ thuật: 1 (câu 1), 2 (bộ nhớ tự đầy), 3 (thùng giấy, bằng hình), 5 (số, câu 4, 5), 7 (câu 3), 8 (việc làm ngay, câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: một ý (dùng AirPods Pro 3 mà iPhone đầy bộ nhớ), không liệt kê; 13 tiếng, đọc khoảng 3,8 giây.
2. Chữ trên hình: dòng lớn "iPhone đầy bộ nhớ" (4 chữ, đọc trong một giây, không trùng y lời đọc) và nhãn "Dữ liệu hệ thống tăng vọt" (không số). Tắt tiếng vẫn hiểu.
3. Hình 0,1s / 1,5s / 3s: tay cầm điện thoại sáng thanh dung lượng đỏ gần đầy, hộp tai nghe trắng mở nắp bên cạnh (a_mo, chuyển động) / ảnh chính thức AirPods Pro 3 lúc đọc tên (o_hero, khoảng 1,3 đến 2,2 giây) / đẩy gần màn hình, thanh đỏ dâng gần kín (a_day). **Chưa xem hình thật** (clip chưa tạo); chỉ đọc `script.py`, prompt g_may và dựng thử khung cảnh code.
4. Nghe và nhìn cùng một ý: có (tai nghe và điện thoại đầy bộ nhớ).
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, dùng AirPods Pro 3 mà iPhone đầy bộ nhớ?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu: không câu nào phải nhìn hình mới hiểu. Câu 2 nói rõ ai (một nhà phát triển), ở đâu (diễn đàn Apple), lỗi ở đâu (danh sách cập nhật tai nghe Apple đưa lên mạng). Câu 3 "ghi sai" trỏ danh sách ở câu 2. Câu 4 nói rõ bản sao, mỗi bản 18 MB, cái gì từ chối, cái gì xóa chậm. Câu 5 nói rõ máy nào, mục nào, bao nhiêu, bao lâu. Câu 6, 7 đủ đường bấm từ điểm bắt đầu (Cài đặt).
Từ chỉ trỏ đã soát: "đó" (câu 5 "nhà phát triển đó", chỉ có một nhà phát triển ở câu 2), "mục này" (câu 7, trỏ "Dữ liệu hệ thống" vừa đọc ở cuối câu 6), "này" trong "Quên thiết bị này" là tên nút. Không có "thế này", "cái này", "như vậy", "ở đây".

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: "Gõ hai cái vào lưng iPhone" (tay cầm iPhone ở 0,1 giây, 44% qua 3 giây) và "Giọt nước lên màn hình" (27%); có chữ lớn từ khung đầu như "Quên bật chế độ máy bay" (39%). Không giống các bài thấp (hình vẽ, người lạ, khung tối, câu 1 liệt kê ba thứ).
2. Độ dài: 167 tiếng, khe ước của `check.py` cộng lại khoảng 49 giây; `check.py` ước theo số từ khoảng 54 giây. Dài hơn khung giải thích 35–45 giây (bộ B), dưới mức 60 giây. Giữ, không chặn, vì: mỗi câu mang một điều kiện bắt buộc của `de-tai.md` (nguồn và "Apple chưa lên tiếng" ở câu 2, "không phải máy nào cũng bị" ở câu 6, "kết nối lại là lặp lại" ở câu 7) hoặc một chỗ vòng 1 bắt phải nói rõ; bài dài thứ hai của trang (55 giây, "Quên bật chế độ máy bay") vẫn giữ 39% qua 3 giây; cỡ mẫu mỗi bài 200–400 lượt nên chưa có số cho thấy 49 giây làm hỏng giữ chân. Nếu chủ muốn gọt: vế bỏ được nhẹ nhất là "ngừng hẳn khi đang kết nối" ở câu 4 (khoảng 1,8 giây; đổi chữ là phải duyệt lại).
3. Bất ngờ ở khoảng giây: câu 3 bắt đầu khoảng giây 12,7, "lớn hơn" khoảng giây 17: muộn hơn khuyến nghị 8–12 khoảng 1 đến 2 giây (bộ B), vì câu 2 dài 30 tiếng (khoảng 9 giây) và rơi đúng điểm rơi thứ hai giây 6–8. Khác số liệu nhưng giữ: câu 2 là chỗ điều kiện 2 bắt buộc (nguồn, Apple chưa lên tiếng), hình câu 2 đổi 5 lần (khoảng 1,2 đến 2,4 giây một hình). Ghi để chủ biết.
4. Kết hợp dạng: tin có việc kiểm ngay, các bước bấm hiện bằng sơ đồ (s_duong, s_bt): dạng được lưu nhiều nhất (bộ B). Không xin chia sẻ, bình luận.
5. Số đã cũ chưa: bộ A và B đọc 16/12/2026, hôm nay 30/12/2026 là 14 ngày: **đã tới hạn cũ**. Không chặn; nhắc chủ gửi ảnh số liệu mới trong Meta Business Suite (cách ở cuối tệp số liệu).

## Giọng
Cột Giọng đủ 8 câu, hợp nghĩa (câu 3 ngạc nhiên, chậm lại, nhấn "lớn hơn"; câu 4 nhịp đếm, nhấn "rất chậm"; câu 6 trấn an rồi đọc đường dẫn chậm). Chỉ có `<#0.3#>` trước câu chào; chỗ ngắt khác dựa vào dấu phẩy, dấu chấm phẩy: chấp nhận. Không dùng `cam=`. `phat_am` đang bật (build/phat_am.json `bat: true`), "MB" sẽ đọc "mê ga bai"; `doc/phat_am.json` nay đã có cả "GB" (dòng trong `kich-ban.md` nói chưa có là cũ, không ảnh hưởng vì lời đọc viết thẳng "gi ga bai").

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

(Không còn lỗi chặn.)

Gợi ý không chặn (đổi chữ lời đọc nào thì mã đổi, phải duyệt lại; chỉ làm nếu chủ muốn):
1. Câu 4: "ngừng hẳn" có thể nghe như ngừng luôn; nguồn ghi "pauses". "tạm ngừng khi đang kết nối" sát nguồn hơn, cùng số tiếng. Câu hiện tại không sai vì đã giới hạn "khi đang kết nối".
2. Câu 6: thêm "lúc đang kết nối tai nghe" (MacRumors bảo xem con số khi kết nối) giúp người xem biết cách thấy "tăng nhanh"; đổi lại câu dài thêm khoảng 2 giây, nên chỉ làm nếu đồng thời gọt câu 4.
3. `kich-ban.md` dòng "Sơ đồ code và thẻ chữ ... không đè nhau": đúng về chữ, nhưng khung tối của thẻ v_nguon, v_gb bắt đầu ở y 410, nằm sau chữ to (y 376–461) (xem `doi-chieu-truoc.md`).

Việc máy local phải làm (không thuộc lời đọc):
1. Ngay trước khi thu giọng: mở lại MacRumors (bài 28/12 và tin mới), thread 865782, trang support.apple.com/en-us/106340 (bản firmware AirPods Pro 3 khác 9B47 là dấu hiệu đã sửa) và tìm "AirPods Pro 3 storage fix". Apple sửa hoặc lên tiếng thì dừng, không gen giọng (điều kiện 6).
2. Nghe lần thu đầu: "AirPods Pro ba", "iPhone", "Bluetooth", "mê ga bai", "gi ga bai", "chữ i".
3. Đo thời lượng thật; nếu quá 55 giây thì báo chủ trước khi dựng (gợi ý 1 ở mục So với số liệu).
4. Ảnh Newsroom: đọc thông báo pháp lý trong gói tải; chủ quyết việc dùng cho trang Dealy (`dung_anh.py` đã ghi).

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

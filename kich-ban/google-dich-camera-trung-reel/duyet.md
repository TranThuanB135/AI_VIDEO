# Duyệt kịch bản: google-dich-camera-trung-reel (viết và duyệt 19/12/2026)

Mã kịch bản: 41d4869525
Ngày duyệt: 19/12/2026
Người duyệt: Claude Code, **cùng phiên với người viết** (hai vòng đọc riêng, nhưng không phải phiên khác; độc lập thấp). Chưa có Claude mây duyệt: `run.py` sẽ chặn bước giọng cho tới khi có dòng "Người duyệt: Claude mây" từ một phiên khác.

Kết luận: ĐẠT, kèm điều kiện trước khi tạo hình (mục "Điều kiện" cuối tệp). Chủ nên nghe và xem bản giao.

Máy kiểm đã chạy lên script.py, kich-ban.md, de-tai.md, title.txt (`check.short_rules`, `bait_rules`, `goi_y_rules`, `giong_rules`, `de_tai_rules`, `quydinh`): không còn mục HỎNG ở phần kịch bản. Còn 2 loại LƯU Ý (không chặn): câu 1 dài 17 từ (gợi ý dưới 16); câu 1 đến 6 chỉ có hình chung (hình giao diện vẽ lại, hình AI minh họa; không có ảnh chính thức nào để chứng minh, vì chủ không quay chụp và không có trang cho phép lấy ảnh màn hình Google).

## Vòng 1: tự duyệt (kiểm nguồn từng câu, mở đầu, độ dài, câu kết)

Bản nháp 1 có 7 câu, khoảng 113 từ đọc, ước 40 giây. Lỗi tìm được và cách sửa:

| Câu | Lỗi | Sửa |
|---|---|---|
| 2 | bản nháp ghi "nút bên trái, nút bên phải": từ chỉ trỏ, giao diện app đổi theo bản | viết tên nút: "Phát hiện ngôn ngữ", "Tiếng Việt" |
| 1 | "chữ Trung dịch được bằng camera sang tiếng Việt" chưa có nguồn chính nào đọc được nói cặp này (xem Điều kiện 1) | sau tìm thêm vẫn không có nguồn chính: đổi lời đọc thành "chữ nước ngoài" (đúng điều trang Google nói); chữ Trung chỉ còn làm mẫu trong hình vẽ code, ghi ở `research.md` giới hạn 1 |
| 6 | một câu trộn "chữ nhỏ, mờ có thể dịch sai" (Google nói) với "thuốc, mỹ phẩm, đồ điện đừng chỉ tin" (lời khuyên của Dealy) như thể Google nói cả hai | tách bằng dấu hai chấm: vế đầu theo Google (mức T), vế sau là lời khuyên (mức K), ghi rõ ở `research.md` giới hạn 5; không nói "Google cảnh báo thuốc, mỹ phẩm" |
| mới | thiếu cách dùng không mạng, trong khi người xem hàng hóa ở nơi sóng yếu hay cần | thêm câu 5: tải sẵn ngôn ngữ (Google nói "To use camera translations offline, download the languages") |
| 5 | không nói "lúc còn mạng": người xem làm không được vì phải có mạng để tải | thêm "lúc còn mạng" (suy từ việc phải tải, mức S, ghi ở giới hạn 4) |
| 4 | "bấm nút chụp" nhưng nguồn gọi là nút "Shutter" (vi: "Chụp") | giữ "nút chụp"; ghi tên nút ở giới hạn 2 |
| kết | chỉ thị đòi kết bằng câu hỏi trả lời một số hoặc một từ; luật chủ 16/12/2026 và `check.py` chặn câu mồi tương tác | kết `luu` + chào có tên Dealy, không hỏi (xem `kich-ban.md`, ghi chú cuối) |
| độ dài | 113 từ, ước 40 giây, vượt 25 đến 35 giây | cắt tiếp ở vòng 2 |

## Vòng 2: nghe lần đầu như người xem 35–64 tuổi, rồi sửa tiếp

Đọc bản đã sửa ở vòng 1, chỉ nghe, không nhìn hình:

| Điểm vướng của người nghe | Xử lý |
|---|---|
| "Phát hiện ngôn ngữ" nghe lạ: để làm gì? | giữ tên nút trong lời đọc (đây là nút thật để bấm); phần giải thích "app tự đoán tiếng đang chĩa vào" để ở hình cd_o_phat_hien, không nhồi thêm vào lời đọc |
| Câu 5 "tải ngôn ngữ cần dịch": người nghe không biết làm ở đâu | giữ đường bấm "Máy ảnh, bộ chọn ngôn ngữ" ngay trong câu; hình cd_bo_chon_ngon_ngu chỉ vào đúng chỗ |
| Câu 5 dài nhất, 3 cụm ngắt | giữ, vì là phần người xem phải làm theo |
| Tên "Google Dịch" đọc lạ trong giọng 11max | ghi ở `kich-ban.md` để thử trước; sai thì viết theo âm |
| Cảnh báo kết thúc nghe như dọa | giữ ngắn, giọng nghiêm nhưng không dọa; chỉ nói "đừng chỉ tin", không nói "nguy hiểm" |
| Tổng số từ còn cao | cắt "ngay" ở câu 1, đổi "tải tiếng Trung và tiếng Việt" thành "tải ngôn ngữ cần dịch": còn 95 từ đọc, ước 32,7 đến 35 giây (số đo thật khi có giọng) |
| Chữ lớn ở khung đầu | máy chặn chữ tiêu đề ở khung đầu; chữ "Chĩa camera / ra tiếng Việt" đưa vào hình vẽ code của khung đầu; tiêu đề beat ≤4 chữ |

## Cả bài
1. Câu hỏi của người xem: "Cầm hộp hàng hay biển hiệu toàn chữ nước ngoài mà không biết tiếng đó thì đọc bằng cách nào?" Câu 1 trả lời ngay: chĩa camera, ba bước.
2. Bất ngờ: câu 3, bản dịch hiện ngay trên chữ thật, và câu 5, tải sẵn thì dùng cả khi không có mạng; đối trọng ở câu 6, Google tự ghi chữ nhỏ, mờ có thể dịch sai.
3. Đặc thù: tên đúng từng nút (Phát hiện ngôn ngữ, Máy ảnh, nút chụp, bộ chọn ngôn ngữ), đường tải ngôn ngữ để dùng không mạng, nhóm hàng dặn riêng (thuốc, mỹ phẩm, đồ điện).
4. Hình ảnh so sánh: không có ẩn dụ; chỉ giải thích và hướng dẫn.
5. Một mạch: câu 1 hứa; câu 2 đến 4 là ba bước và mẹo giữ hình; câu 5 dùng không mạng; câu 6 cảnh báo; câu 7 kết. Không câu thừa; câu 4 (giữ lại để đọc) là câu mỏng nhất, bỏ được nếu quá dài.
6. Kết: `ket='luu'`, "Lưu video lại, Dealy hẹn gặp lại các bạn." Không hỏi, không xin thích, bình luận, chia sẻ.
7. Tiêu đề khớp nội dung: "Chĩa camera vào chữ nước ngoài, Google Dịch cho ra tiếng Việt" khớp câu 1; mô tả nhắc đúng các nút, tải sẵn, và lời Google về chữ nhỏ, mờ.
8. Điểm yếu nói thẳng: chưa có nguồn chính cho cặp Trung → Việt nên lời đọc bỏ "chữ Trung" (làm đề tài nhạt hơn chỉ thị gốc); tên nút lấy từ trang tiếng Việt do máy dịch; góc hàng Trung Quốc ở Việt Nam là giả định; sát trần 35 giây.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, chỉ ba bước." (17 từ, khoảng 5 giây đọc cả ngắt).
2. Chữ trên hình: "Chĩa camera / ra tiếng Việt", chữ lớn nằm trong hình vẽ code, từ khung 0 đến hết giây 3; tối đa bốn chữ mỗi dòng; không số liệu (đề tài không có số). Engine không cho `head`/`kick` ở beat 1 nên chữ nằm trong hình.
3. Hình 0,1 s / 1,5 s / 3 s: màn dịch camera vẽ code (khung điện thoại, mẫu chữ Trung với bản dịch "Lối ra" đè lên, nhãn Ảnh minh họa) / cùng hình / clip AI tay chĩa điện thoại vào hộp hàng (từ "chữ nước ngoài"). **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo hình.
4. Nghe và nhìn cùng một ý: câu 1 nói chĩa camera vào chữ, hình là chính cảnh đó.
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, chỉ ba bước."

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (6 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ mơ hồ: đã soát "ngay", "này", "đó", "vậy", "ở đây", không còn từ nào. Có hai tên nút người nghe chỉ nghe sẽ thấy lạ ("Phát hiện ngôn ngữ", "bộ chọn ngôn ngữ") nhưng đó là tên nút thật; hình nêu rõ chỗ bấm.

## So với số liệu (`so-lieu-trang.md`, bộ A đọc 16/12/2026, cỡ mẫu 200 đến 400 lượt xem; đã quá 14 ngày, cũ)
1. Mở đầu giống bài: bài giữ tốt nhất (44% giữ 3 giây, "Gõ hai cái vào lưng iPhone") mở bằng tay thật cầm điện thoại. Reel này mở bằng hình vẽ code, rồi chuyển sang clip AI tay cầm điện thoại ở giây 3 (hình AI, không phải tay thật). **Chưa có số cho kiểu mở này**; hai bài thấp nhất (17%, 21%) mở bằng hình vẽ phẳng không thấy vật. Rủi ro đã nêu: hình vẽ code có thể bị coi là hình phẳng.
2. Độ dài: ước 32,7 đến 35 giây, sát trần 35 giây của chỉ thị; trong khoảng 35 đến 45 giây trang giữ tốt.
3. Bất ngờ ở khoảng giây 9 đến 12 (câu 3, bản dịch hiện ngay): trong khoảng 8 đến 12 giây gợi ý.
4. Kết hợp dạng: mẹo có các bước bấm rõ trên hình để người xem lưu lại; kết mời lưu.
5. Số đã cũ: số bộ A đọc 16/12/2026, hơn 14 ngày một chút; chưa có số mới cho nhóm "mẹo làm theo".

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 1 | cặp Trung → Việt chưa có nguồn chính | đã sửa: đổi lời đọc sang "chữ nước ngoài"; xem Điều kiện 1 |
| 2 | tên nút "Phát hiện ngôn ngữ" lấy từ trang tiếng Việt do máy dịch | giữ; xem Điều kiện 2 |
| 5 | "lúc còn mạng" là mức S; chỉ Android được nói rõ dùng không mạng sau khi tải | giữ; lời đọc không hứa riêng cho iPhone; xem Điều kiện 3 |
| 6 | "thuốc, mỹ phẩm, đồ điện" là lời khuyên của Dealy, không phải của Google | giữ như lời khuyên (mức K); không nói Google cảnh báo |

## Hình
Chưa có hình nào (CHƯA tạo hình theo chỉ thị). Kế hoạch ở `tai-nguyen.json`: 12 hình code, 5 clip AI Flow (tay chĩa điện thoại, chĩa vào hàng, kệ thuốc, hộp đồ điện, người cầm điện thoại). Phải làm: không logo Google, nhãn "Ảnh minh họa", **clip AI không có chữ Trung hay chữ đọc được** (chữ AI vẽ sai); chữ Trung chỉ trong hình vẽ code, bằng phông CJK thật, mẫu 出口 thành "Lối ra" chỉ để minh họa (không phải kết quả thật của Google). Clip Flow cắt khung bỏ dấu sao rồi mở xem từng clip. Khi đăng bật nhãn "Thông tin về AI".

## Điều kiện trước khi tạo hình
1. Thử trên máy thật: Google Dịch, ngôn ngữ nguồn tiếng Trung, đích tiếng Việt, mở Máy ảnh. Chạy tốt thì có thể đổi câu 1 lại thành "chữ Trung" (duyệt lại, mã mới). Nhớ trang Google ghi dịch camera chỉ có trên "some devices".
2. Đối chiếu tên nút tiếng Việt ("Phát hiện ngôn ngữ", "Máy ảnh", bộ chọn ngôn ngữ, nút chụp) với app thật hoặc ảnh màn hình trong trang trợ giúp Google; nếu khác thì sửa lời đọc và hình.
3. Kiểm lại câu 5 trên iPhone: trang Google chỉ nói rõ cho Android việc dùng không mạng sau khi tải xong.
4. Chủ xác nhận góc "hàng Trung Quốc bán nhiều ở Việt Nam" và nhóm "thuốc, mỹ phẩm, đồ điện" là ý của kênh.

Người duyệt: Claude Code (phiên viết); chưa phải Claude mây

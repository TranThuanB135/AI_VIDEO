# Duyệt kịch bản: google-dich-camera-trung-reel (viết và duyệt 19/12/2026; bản 3 sau số liệu Facebook 19/12)

Mã kịch bản: b302de0077
Ngày duyệt: 19/12/2026
Người duyệt: Claude Code, **cùng phiên với người viết** (ba vòng đọc riêng, nhưng không phải phiên khác; độc lập thấp). Chưa có Claude mây duyệt: `run.py` sẽ chặn bước giọng cho tới khi có dòng "Người duyệt: Claude mây" từ một phiên khác.

Kết luận: ĐẠT, kèm điều kiện trước khi tạo hình (mục "Điều kiện" cuối tệp). Chủ nên nghe và xem bản giao.

Máy kiểm (`check.py`: short_rules, bait_rules, goi_y_rules, giong_rules, de_tai_rules, quydinh) đã chạy lên bản 3: phần kịch bản không còn mục HỎNG. Chỉ còn LƯU Ý: câu 1 đến 5 chỉ có hình chung (giao diện vẽ lại, hình AI minh họa; không có ảnh chính thức nào dùng được).

## Vòng 3: sửa theo số liệu Facebook 19/12 (bản 3)

Số liệu Facebook đọc ngày 19/12/2026, **do phiên gửi chuyển lại**; tôi chưa tự mở Business Suite đọc số gốc, nên ghi là lời chuyển:
- Mỗi reel được Facebook thử với khoảng 200 người rồi dừng; người xem bỏ ở giây 4–5.
- Reel USB 16 TB tốt nhất: 38% qua 3 giây, xem trung bình 16 giây. Remote, Quay TV, ChatGPT: 22–27% qua 3 giây, xem trung bình 4–7 giây. Bluetooth (lịch sử): 7 lượt xem.
- 10 reel gần nhất: 6 thích, 1 bình luận, 0 chia sẻ, 0 lưu.
- Khung đầu reel USB và Remote để trống, phụ đề nhỏ đến giây 1,5 mới chạy.
- Meta AI khuyên: mở bằng kết quả, chữ to cho người tắt tiếng, 25–35 giây, 1 mẹo + 1 cách kiểm tra.
- Chủ chọn **giữ** câu kết "Lưu video lại, Dealy hẹn gặp lại các bạn." cho cả hai reel (không dùng câu hỏi), dù 10 reel gần nhất 0 lượt lưu.

| Việc cần sửa | Đã làm |
|---|---|
| Cắt dưới 35 giây | bỏ câu "Muốn giữ lại để đọc, bấm nút chụp" (câu mỏng nhất, đã ghi ở vòng 2): còn 87 từ đọc, ước **30,2 đến 32,2 giây** (bản 2: 32,7 đến 35); số đo thật khi có giọng |
| Khung mở đầu: tay thật cầm điện thoại, màn hình vẽ code lồng vào, chữ lớn có kết quả từ giây 0 | cảnh đầu là clip AI tay cầm điện thoại chĩa màn hình về người xem; màn dịch camera vẽ code lồng vào; chữ lớn "Chĩa camera / ra tiếng Việt" từ khung 0 giữ hết giây 3; cut 2 (khoảng giây 1,5) là màn vẽ code phóng to cùng chữ lớn |
| Giữ câu kết "Lưu video lại" | giữ nguyên, ghi `ket='luu'` |
| Meta AI khuyên "1 mẹo + 1 cách kiểm tra" | bài còn 3 phần (mẹo camera, tải để dùng không mạng, cảnh báo): đã bỏ phần giữ hình; phần không mạng và phần cảnh báo giữ lại vì là điều người xem dễ gặp; nói thẳng ở "Điểm yếu" |
| Việc nhắc riêng reel A: đưa bất ngờ lên sớm | reel B có bất ngờ ở câu 3 (bản dịch hiện ngay), câu 3 bắt đầu khoảng giây 8 đến 9, "hiện ngay" khoảng giây 10 đến 11: sát giây 10, chưa trước; giữ vì câu 2 là bước bắt buộc |

## (Lịch sử) Vòng 1 và 2, viết trên bản 1 và bản 2 của kịch bản; câu số trong hai bảng này theo các bản cũ

### Vòng 1: tự duyệt (kiểm nguồn từng câu, mở đầu, độ dài, câu kết)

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

### Vòng 2: nghe lần đầu như người xem 35–64 tuổi, rồi sửa tiếp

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
2. Bất ngờ: câu 3, bản dịch hiện ngay trên chữ thật; câu 4, tải sẵn thì dùng cả khi không có mạng; đối trọng ở câu 5, Google tự ghi chữ nhỏ, mờ có thể dịch sai.
3. Đặc thù: tên đúng từng nút (Phát hiện ngôn ngữ, Máy ảnh, bộ chọn ngôn ngữ), đường tải ngôn ngữ để dùng không mạng, nhóm hàng dặn riêng (thuốc, mỹ phẩm, đồ điện).
4. Hình ảnh so sánh: không có ẩn dụ; chỉ giải thích và hướng dẫn.
5. Một mạch: câu 1 hứa; câu 2 và 3 là ba bước; câu 4 dùng không mạng; câu 5 cảnh báo; câu 6 kết. Không câu thừa.
6. Kết: `ket='luu'`, "Lưu video lại, Dealy hẹn gặp lại các bạn." Không hỏi, không xin thích, bình luận, chia sẻ. Chủ chọn giữ (19/12/2026).
7. Tiêu đề khớp nội dung: "Chĩa camera vào chữ nước ngoài, Google Dịch cho ra tiếng Việt" khớp câu 1; mô tả nhắc đúng các nút, tải sẵn, và lời Google về chữ nhỏ, mờ. Tiêu đề không còn giữ ý "bấm nút chụp" (mô tả không nhắc nút chụp).
8. Điểm yếu nói thẳng: chưa có nguồn chính cho cặp Trung → Việt nên lời đọc bỏ "chữ Trung" (đề tài nhạt hơn chỉ thị gốc); còn 3 phần, nhiều hơn "1 mẹo + 1 cách kiểm tra"; tên nút lấy từ trang tiếng Việt do máy dịch; góc hàng Trung Quốc ở Việt Nam là giả định; clip AI "tay thật" có thể trông giả.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, chỉ ba bước." (17 từ, khoảng 5 giây đọc cả ngắt).
2. Chữ trên hình: "Chĩa camera / ra tiếng Việt", chữ lớn nằm trong hình, từ khung 0 đến hết giây 3; tối đa bốn chữ mỗi dòng; tắt tiếng vẫn hiểu kết quả là ra tiếng Việt. Engine không cho `head`/`kick` ở beat 1 nên chữ nằm trong hình.
3. Hình 0,1 s / 1,5 s / 3 s: clip AI tay cầm điện thoại chĩa màn hình về người xem, màn dịch camera vẽ code lồng vào / màn vẽ code phóng to cùng chữ lớn (máy tính hình 2 bắt đầu khoảng giây 1,5) / hình ba bước (từ "chỉ ba bước"). **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo hình.
4. Nghe và nhìn cùng một ý: câu 1 nói chĩa camera vào chữ, hình là chính cảnh đó.
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, chỉ ba bước."

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (5 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ mơ hồ: đã soát "này", "đó", "vậy", "ở đây", không còn từ nào. Có hai tên nút người nghe chỉ nghe sẽ thấy lạ ("Phát hiện ngôn ngữ", "bộ chọn ngôn ngữ") nhưng đó là tên nút thật; hình nêu rõ chỗ bấm.

## So với số liệu (số 19/12 do phiên gửi chuyển; số 16/12 trong `so-lieu-trang.md`, đã cũ)
1. Mở đầu: giống phần A: tay cầm điện thoại (AI) cộng chữ lớn từ khung 0, đúng khuyến nghị Meta AI; **chưa có số cho kiểu mở này với clip AI**; rủi ro clip AI trông giả.
2. Độ dài: ước 30,2 đến 32,2 giây, nằm trong 25 đến 35 giây Meta AI khuyên.
3. Bất ngờ ở khoảng giây 8 đến 11 (câu 3), sau chỗ người xem hay bỏ (giây 4 đến 5): câu 1 và câu 2 phải giữ được người xem; câu 2 là bước bắt buộc nên khó kéo bất ngờ lên sớm hơn.
4. Kết hợp dạng: mẹo có các bước bấm rõ; nhưng ba phần thay vì "1 mẹo + 1 cách kiểm tra".
5. Số cũ: số 16/12 hơn 14 ngày; số 19/12 mới nhưng chỉ có lời chuyển, cỡ mẫu khoảng 200 người mỗi reel.
6. Lời mời lưu: 10 reel gần nhất 0 lượt lưu; chủ vẫn chọn giữ.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 1 | cặp Trung → Việt chưa có nguồn chính | đã sửa: lời đọc "chữ nước ngoài"; xem Điều kiện 1 |
| 2 | tên nút "Phát hiện ngôn ngữ" lấy từ trang tiếng Việt do máy dịch | giữ; xem Điều kiện 2 |
| 4 | "lúc còn mạng" là mức S; chỉ Android được nói rõ dùng không mạng sau khi tải | giữ; lời đọc không hứa riêng cho iPhone; xem Điều kiện 3 |
| 5 | "thuốc, mỹ phẩm, đồ điện" là lời khuyên của Dealy, không phải của Google | giữ như lời khuyên (mức K); không nói Google cảnh báo |

## Hình
Chưa có hình nào (CHƯA tạo hình theo chỉ thị). Kế hoạch ở `tai-nguyen.json`: 10 hình code, 5 clip AI Flow (tay cầm điện thoại ở khung mở, chĩa vào hàng, kệ thuốc, hộp đồ điện, người cầm điện thoại). Phải làm: không logo Google, nhãn "Ảnh minh họa", **clip AI không có chữ Trung hay chữ đọc được** (chữ AI vẽ sai); chữ Trung chỉ trong hình vẽ code, bằng phông CJK thật, mẫu 出口 thành "Lối ra" chỉ để minh họa (không phải kết quả thật của Google). Clip Flow cắt khung bỏ dấu sao rồi mở xem từng clip. Khi đăng bật nhãn "Thông tin về AI".

## Điều kiện trước khi tạo hình
1. Thử trên máy thật: Google Dịch, ngôn ngữ nguồn tiếng Trung, đích tiếng Việt, mở Máy ảnh. Chạy tốt thì có thể đổi câu 1 lại thành "chữ Trung" (duyệt lại, mã mới). Nhớ trang Google ghi dịch camera chỉ có trên "some devices".
2. Đối chiếu tên nút tiếng Việt ("Phát hiện ngôn ngữ", "Máy ảnh", bộ chọn ngôn ngữ) với app thật hoặc ảnh màn hình trong trang trợ giúp Google; nếu khác thì sửa lời đọc và hình.
3. Kiểm lại câu 4 trên iPhone: trang Google chỉ nói rõ cho Android việc dùng không mạng sau khi tải xong.
4. Chủ xác nhận góc "hàng Trung Quốc bán nhiều ở Việt Nam" và nhóm "thuốc, mỹ phẩm, đồ điện" là ý của kênh.
5. Lấy số liệu gốc ngày 19/12 từ Business Suite để thay lời chuyển.

Người duyệt: Claude Code (phiên viết); chưa phải Claude mây

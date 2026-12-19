# Duyệt kịch bản: iphone-chu-ky-pin-reel (viết và duyệt 19/12/2026)

Mã kịch bản: dc745c1810
Ngày duyệt: 19/12/2026
Người duyệt: Claude Code, **cùng phiên với người viết** (hai vòng đọc riêng, nhưng không phải phiên khác; độc lập thấp). Chưa có Claude mây duyệt: `run.py` sẽ chặn bước giọng cho tới khi có dòng "Người duyệt: Claude mây" từ một phiên khác.

Kết luận: ĐẠT, kèm 3 việc phải xác nhận trước khi tạo hình (mục "Điều kiện" cuối tệp). Chủ nên nghe và xem bản giao.

Máy kiểm đã chạy lên script.py, kich-ban.md, de-tai.md, title.txt (`check.short_rules`, `bait_rules`, `goi_y_rules`, `giong_rules`, `de_tai_rules`, `quydinh`): không còn mục HỎNG. Còn 3 LƯU Ý (không chặn): câu 1 dài 20 từ (gợi ý dưới 16); 8 con số (gợi ý tối đa 6); số lớn "1.000" chưa quy ra vật quen thuộc. Giữ cả ba vì mỗi số đều là số Apple nêu và đều có chữ trên hình; quy 1.000 chu kỳ ra "hơn ba năm sạc mỗi ngày" là suy diễn Apple không nêu nên không thêm. Bản nháp 1 đã làm máy báo thêm: chữ tiêu đề ở khung đầu, tiêu đề beat 5 đến 6 tiếng, thiếu hình, lặp hình, nhịp cắt chậm; đã sửa trong vòng 2.

## Vòng 1: tự duyệt (kiểm nguồn từng câu, mở đầu, độ dài, câu kết)

Bản nháp 1 có 5 câu, 146 từ đọc, ước 48 giây. Lỗi tìm được và cách sửa:

| Câu | Lỗi | Sửa |
|---|---|---|
| 3 (bản 1 câu 4) | "Apple thiết kế ... còn 80% ... sau 1.000 chu kỳ" thiếu "trong điều kiện lý tưởng"; cả N1 và N2 đều có cụm này | thêm "trong điều kiện lý tưởng" |
| 1 | "sạc bao nhiêu chu kỳ" gượng; tiêu đề chỉ thị ghi "bao nhiêu lần" mà Apple đếm chu kỳ | đổi thành "đã dùng bao nhiêu chu kỳ"; thêm câu định nghĩa; tiêu đề bài đăng dùng "chu kỳ" |
| 6 (bản 1) | "mở màn hình này" là từ chỉ trỏ phải nhìn hình mới hiểu | viết tên mục: "mở mục Tình trạng pin" (sau đó cả câu bị cắt vì độ dài, xem vòng 2) |
| 2 | nhãn "Số chu kỳ" chưa xác minh (trang Apple tiếng Việt không có chữ này) | đọc thêm FPT Shop (N3): "Số chu kỳ (Cycle Count)", "Dung lượng tối đa"; N3 ghi đường vào khác (Giới thiệu); giữ đường của Apple, ghi ở `research.md` giới hạn 1, 2 |
| 4 | "không hiện số chu kỳ" ở iPhone 14 trở về trước: Apple không nói thẳng | N3: "Apple không hỗ trợ xem cycle count trực tiếp"; giữ, ghi mức S ở giới hạn 4 |
| mở | chữ lớn "1.000 chu kỳ, pin còn 80%" có thể bị hiểu là kết quả máy của người xem, trong khi là mốc Apple thiết kế | lời đọc nói "Apple thiết kế"; hình ghi "Apple thiết kế" và để trống chỗ số trên máy |
| kết | chỉ thị đòi kết bằng một câu hỏi trả lời bằng số; luật chủ 16/12/2026 và `check.py` chặn câu mồi tương tác | kết `luu` + chào có tên Dealy, không hỏi (xem `kich-ban.md`, ghi chú cuối) |
| độ dài | 146 từ, ước 48 giây, vượt 25 đến 35 giây; số đọc thành chữ ("một nghìn", "tám mươi phần trăm") làm dài | cắt xuống 117 từ, rồi vòng 2 cắt tiếp |

## Vòng 2: nghe lần đầu như người xem 35–64 tuổi, rồi sửa tiếp

Đọc bản đã sửa ở vòng 1, chỉ nghe, không nhìn hình:

| Điểm vướng của người nghe | Xử lý |
|---|---|
| "chu kỳ" là từ lạ, người xem tưởng là lần cắm sạc | giữ câu định nghĩa ngay trước mốc 1.000; không đổi thứ tự |
| Nghe câu 1 xong người đang dùng iPhone cũ hơn (14 trở về trước) thấy không phải việc của mình | đưa góc "iPhone 15 cũ dịp Tết" vào câu 1 để người mua máy cũ ở lại; câu 4 nói thẳng máy cũ hơn không hiện số. Chưa nói được người dùng iPhone 14 xem gì khác (Dung lượng tối đa vẫn xem được, nhưng nguồn đọc không nêu rõ ở bản iOS mới), nên không thêm |
| Câu 5 cũ "nhờ người bán mở mục Tình trạng pin" hữu ích nhưng quá dài | bỏ câu, góc Tết đã nằm ở câu 1; lời nhắc "nên xem Tình trạng pin trước khi trả tiền" để ở `title.txt` |
| Quá nhiều số (15, 100, 80, 1.000, 17.4, 14, 500) | bỏ "iOS ... trở lên" thành "Cần iOS 17.4"; bỏ "dung lượng ban đầu"; từng số hiện lớn trên màn hình ở đúng câu (`head`: "1.000 chu kỳ / 80%", "iOS 17.4 / iPhone 15+") |
| "Dung lượng tối đa" không ai giải thích | câu 3 nối thẳng "còn 80%" với mốc, nhãn hình ghi "Dung lượng tối đa = pin còn bao nhiêu %" khi dựng |
| Câu 5 gốc "để lúc đi mua có sẵn" thừa | bỏ, câu kết còn 9 từ |
| Độ dài còn ước 38 giây | cắt "bấm", "rồi", "trở lên", câu Tết: còn 101 từ, ước 34 đến 36,5 giây (số đo thật khi có giọng) |
| Hình: máy báo thiếu hình, lặp hình, nhịp cắt chậm, chữ tiêu đề ở khung đầu | kế hoạch hình thành 18 hình khác nhau, nhịp 1,5 đến 2 giây, không lặp; chữ lớn đưa vào trong hình vẽ code của khung đầu; tiêu đề beat rút còn 4 tiếng |

## Cả bài
1. Câu hỏi của người xem: "Pin chiếc iPhone tôi đang dùng (hoặc sắp mua cũ dịp Tết) đã dùng bao nhiêu chu kỳ, xem ở đâu?" Câu 1 trả lời ngay ("xem được ... chỉ ba bước").
2. Bất ngờ: câu 3, một chu kỳ là dùng hết 100% pin, không phải một lần cắm sạc; và câu 4, chỉ iPhone 15 trở lên với iOS 17.4 mới có dòng này.
3. Đặc thù: mốc 1.000 và 500 chu kỳ, 80%, iOS 17.4, ba lần chạm. Thay "iPhone" bằng "Android" là sai ngay.
4. Hình ảnh so sánh: không có ẩn dụ; chỉ giải thích và hướng dẫn.
5. Một mạch: câu 1 hứa, câu 2 chỉ đường, câu 3 giải nghĩa số, câu 4 nêu giới hạn, câu 5 kết. Không câu thừa.
6. Kết: `ket='luu'`, "Lưu video lại, Dealy hẹn gặp lại các bạn." Không hỏi, không xin thích, bình luận, chia sẻ.
7. Tiêu đề khớp: "iPhone 15 trở lên xem được pin đã dùng bao nhiêu chu kỳ" khớp câu 1 và câu 4; mô tả nhắc đúng 1.000, 500, 80%.
8. Điểm yếu nói thẳng: sát trần 35 giây; hình giao diện vẽ lại không phải ảnh màn hình thật; góc Tết là giả định; chưa có nguồn nói số xem thế nào là "tốt" hay "xấu".

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, iPhone 15 cũ dịp Tết, xem được pin đã dùng bao nhiêu chu kỳ, chỉ ba bước." (20 từ, khoảng 5,5 giây đọc cả ngắt).
2. Chữ trên hình: "1.000 chu kỳ / pin còn 80%", chữ lớn trong hình vẽ code, từ khung 0 đến hết giây 3; hình ghi "Apple thiết kế". Một dòng có số. Engine không cho `head`/`kick` ở beat 1 nên chữ nằm trong hình.
3. Hình 0,1 s / 1,5 s / 3 s: màn Tình trạng pin vẽ code (ngón tay chạm dòng số chu kỳ) / cùng hình / clip AI cửa hàng máy cũ ngày Tết (từ "dịp Tết"). **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo hình.
4. Nghe và nhìn cùng một ý: câu 1 nói xem số chu kỳ, hình là chính màn hình có dòng đó.
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, iPhone 15 cũ dịp Tết, ...".

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (4 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ mơ hồ: máy không báo; tôi cũng không thấy. "Một chu kỳ" ở câu 3 được định nghĩa ngay trong câu. "Dung lượng tối đa" chỉ nêu tên (người nghe chưa biết nghĩa), nghĩa được nối bằng "còn 80%" ở câu 3.

## So với số liệu (`so-lieu-trang.md`, bộ A đọc 16/12/2026, cỡ mẫu 200 đến 400 lượt xem; đã quá 14 ngày, cũ)
1. Mở đầu giống bài: "Gõ hai cái vào lưng iPhone" (44% giữ 3 giây, 30 giây, tay thật cầm iPhone). Reel này mở bằng hình vẽ code có chữ lớn và số: **chưa có số cho kiểu này**; hai bài thấp nhất (17%, 21%) mở bằng hình vẽ phẳng không thấy vật. Rủi ro: màn hình vẽ code có thể bị coi là "hình vẽ phẳng". Giảm bằng cách đặt nó trong khung iPhone có ngón tay chạm, chuyển cảnh sang clip AI ở giây 3.
2. Độ dài: ước 34 đến 36,5 giây, bằng hoặc hơn gợi ý 25 đến 35 giây của chỉ thị.
3. Bất ngờ ở khoảng giây 12 đến 14 (câu 3): trong khoảng 8 đến 12 giây gợi ý, hơi muộn; câu định nghĩa nằm đầu câu 3.
4. Kết hợp dạng: mẹo có ba bước bấm rõ, kết mời lưu.
5. Số đã cũ: số bộ A đọc 16/12/2026, hơn 14 ngày một chút; chưa có số mới cho nhóm "mẹo có số".

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 2 | nhãn "Số chu kỳ" chỉ có ở nguồn phụ | giữ; xem Điều kiện 1 |
| 4 | "không hiện số chu kỳ" ở iPhone 14 trở về trước là mức S | giữ; xem Điều kiện 2 |
| 3 | "mỗi chu kỳ là dùng hết 100% pin" lấy từ bản chép của trợ lý tải trang, chưa nguyên văn | xem Điều kiện 3 |

## Hình
Chưa có hình nào (CHƯA tạo hình theo chỉ thị). Kế hoạch ở `tai-nguyen.json`: 13 hình code, 5 clip AI Flow (cửa hàng, tay cầm điện thoại, điện thoại trên bàn, người bán, người mua). Phải làm: không logo Apple, nhãn "Ảnh minh họa", số trên máy để trống, điện thoại AI mặt lưng trơn không chữ; clip Flow cắt khung bỏ dấu sao rồi mở xem từng clip. Hình AI chỉ minh họa; khi đăng bật nhãn "Thông tin về AI".

## Điều kiện trước khi tạo hình
1. Đối chiếu nhãn "Số chu kỳ" (và đường Cài đặt > Pin > Tình trạng pin) với ảnh màn hình trong trang trợ giúp Apple hoặc iPhone 15 thật; N3 ghi đường khác.
2. Đối chiếu "iPhone 14 trở về trước không hiện số chu kỳ" với trang Apple có ảnh màn hình iPhone 14; nếu không chắc, đổi câu 4 thành "iPhone 14 trở về trước mốc 500" và bỏ vế "không hiện".
3. Đọc nguyên văn chú thích 1 của trang Apple tiếng Việt để chắc "dùng hết lượng pin bằng 100%".

Người duyệt: Claude Code (phiên viết); chưa phải Claude mây

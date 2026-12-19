# Duyệt kịch bản: google-dich-camera-trung-reel (viết và duyệt 19/12/2026; bản 5: toàn bộ clip AI, chữ to ở beat 1)

Mã kịch bản: b302de0077
Ngày duyệt: 19/12/2026
Người duyệt: Claude mây (phiên chat chính, khác phiên viết; duyệt độc lập ngày 19/12/2026, lời chuyển qua phiên gửi, xem mục "Duyệt độc lập")

Kết luận: ĐẠT, kèm điều kiện trước khi tạo clip, và chữ to ở beat 1 đã được phép (chủ sửa luật 19/12/2026) (mục "Điều kiện" cuối tệp). Chủ nên nghe và xem bản giao.

Máy kiểm (`check.py`: short_rules, bait_rules, goi_y_rules, giong_rules, de_tai_rules, quydinh) đã chạy lên bản 3: phần kịch bản không còn mục HỎNG. Chỉ còn LƯU Ý: câu 1 đến 5 chỉ có hình chung (hình AI minh họa; không có ảnh chính thức nào dùng được), kế hoạch 16 hình (nên ~18). Ba mục HỎNG còn lại đều là "chưa có clip" (đúng vì chưa tạo clip).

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
| Khung mở đầu: tay thật cầm điện thoại, màn hình vẽ code lồng vào, chữ lớn có kết quả từ giây 0 | (bản 3, **đã thay ở vòng 4**: bỏ hình vẽ code và chữ lớn giây 0, xem "Luật chặn") cảnh đầu là clip AI tay cầm điện thoại chĩa màn hình về người xem; màn dịch camera vẽ code lồng vào; chữ lớn "Chĩa camera / ra tiếng Việt" từ khung 0 giữ hết giây 3; cut 2 (khoảng giây 1,5) là màn vẽ code phóng to cùng chữ lớn |
| Giữ câu kết "Lưu video lại" | giữ nguyên, ghi `ket='luu'` |
| Meta AI khuyên "1 mẹo + 1 cách kiểm tra" | bài còn 3 phần (mẹo camera, tải để dùng không mạng, cảnh báo): đã bỏ phần giữ hình; phần không mạng và phần cảnh báo giữ lại vì là điều người xem dễ gặp; nói thẳng ở "Điểm yếu" |
| Việc nhắc riêng reel A: đưa bất ngờ lên sớm | reel B có bất ngờ ở câu 3 (bản dịch hiện ngay), câu 3 bắt đầu khoảng giây 8 đến 9, "hiện ngay" khoảng giây 10 đến 11: sát giây 10, chưa trước; giữ vì câu 2 là bước bắt buộc |

## Vòng 4: chuyển toàn bộ hình sang clip AI (19/12/2026, theo ý chủ)

Chủ nói (qua phiên gửi, lời nguyên văn của chủ): "chỗ này vẫn còn, tôi chưa hiểu nguyên nhân vì sao SKILL lại sai step này, mong muốn chuyển qua AI làm hết". Chủ chỉ vào mục hình trong `de-tai.md` còn nêu hình vẽ bằng code.

**Nguyên nhân skill báo sai bước này (đây là lỗi của người viết, không phải của skill):** kế hoạch bản 2 và 3 dùng 10 đến 13 hình vẽ bằng code mỗi reel. Skill `video-ngan` mục 5 và `nguon_hinh.py` giới hạn hình vẽ bằng code tối đa 1 đến 2 cảnh mỗi video (chủ chốt 17/12/2026 chiều; reel ChatGPT 17/12 làm 15 cảnh vẽ code bị chê "máy làm"), và luật 18/12/2026 không cho hình chủ yếu là chữ làm hình chính. Hai mục còn khai thiếu "canh" (tên cảnh trong `doc/canh/*.py`), `check.py` sẽ báo HỎNG tới khi viết cảnh. Tôi đã chọn hướng vẽ code vì skill cho mockup giao diện app, nhưng làm quá hạn mức.

**Đã làm:** bỏ toàn bộ khóa `cd_*`; mỗi reel 16 clip AI Google Flow (khóa `aiv_*`, khai theo mẫu `modem-quay-so-reel`: `loai: clip`, `nguon: gemini`, `video: {tep, tu, den}`); `script.py` và `tai-nguyen.json` viết lại; lời đọc không đổi (mã kịch bản không đổi). Màn hình điện thoại trong clip luôn mờ hoặc không thấy, không chữ, không logo. Chữ (tên bước, số, nhãn "Ảnh minh họa") do engine đè bằng `head` và `label` từ beat 2.

## Luật khung đầu: chủ sửa ngày 19/12/2026 ("Sửa luật")

Bản 4 ghi nhận `check.py` chặn chữ ở beat 1 và hỏi chủ; chủ trả lời "Sửa luật" (19/12/2026, 06:07 theo đồng hồ máy). Đã làm:
- `doc/check.py`: bỏ luật "khung đầu không có chữ tiêu đề (beat 1 không head/kick/label)" (luật 13/12/2026) trong `viral_rules`; thêm vào `goi_y_rules` một LƯU Ý (không chặn) khi beat 1 không có `head`; luật "tiêu đề beat tối đa 4 tiếng" vẫn chặn, kể cả beat 1.
- `doc/docfilm.py`: sửa ghi chú trong `shot()`.
- `.claude/skills/video-ngan/references/dung-hinh.md` và `luat-chu-chot.md`: ghi luật mới, ngày, lý do (số liệu Facebook 19/12 do phiên gửi chuyển lại).
- Kiểm: `check.py` chạy lại trên hai reel này và trên `modem-quay-so-reel` (0 HỎNG; chỉ thêm LƯU Ý "không có head"). Các reel cũ không bị chặn thêm.

Tôi sửa engine và skill theo lời chủ; việc sửa nằm trong cây `D:\AI_VIDEO` (chưa commit trên nhánh chính). Bản đẩy lên nhánh `nhap-xem/huong-dan-pin-dich-20261219` chỉ gồm hai thư mục `kich-ban/`; phần sửa engine đẩy trên nhánh riêng `nhap-xem/sua-luat-khung-dau-20261219`, ghi ở báo cáo.

Còn lại cần quyết, từ bản 4 (không chặn): xem các hàng "Giao diện app", "Nhãn", "Chữ Trung", "Nhịp" ở bảng bên dưới.

| Yêu cầu | Luật liên quan | Cách xử lý |
|---|---|---|
| Giao diện app (Cài đặt, Pin, Tình trạng pin, Google Dịch) bằng clip AI | `SKILL.md` mục 4 và `luat-chu-chot.md` (17/12/2026): không dùng hình AI giả làm giao diện app có thật; `check.py` chỉ nhắc LƯU Ý | clip AI chỉ quay tay và điện thoại với màn hình mờ; tên bước nằm ở chữ đè. Người duyệt xem từng clip khi có. |
| Nhãn "Ảnh minh họa" | `label` của beat; không còn bị chặn ở beat 1 | gắn `label='Ảnh minh họa'` ở beat 1 đến 4 hoặc 5; không gắn ở câu cảnh báo (reel B) và câu kết. Chưa kiểm được cách nhãn đè lên tiêu đề khi dựng (chưa có clip). |
| Chữ Trung → tiếng Việt đè lên clip (reel B) | engine chỉ có `head` theo beat (không theo từng cắt) | mẫu "出口 → Lối ra" làm `head` của beat 3, kèm nhãn; không phải kết quả thật của Google; cặp Trung → Việt vẫn chưa kiểm (Điều kiện 1) |
| Nhịp và số hình | `nguon_hinh.py` LƯU Ý: 16 hình, nên ~18 | không chặn; có thể thêm 2 clip nếu chủ muốn nhịp dày hơn |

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
2. Chữ trên hình: chữ to một dòng "Chĩa camera → tiếng Việt" (đọc được trong một giây, 4 tiếng; kết quả nằm ngay chữ) và nhãn "Ảnh minh họa", từ khung 0 đến hết câu 1, cộng phụ đề (chính là câu 1). Tắt tiếng vẫn hiểu.
3. Hình 0,1 s / 1,5 s / 3 s: clip AI tay thật cầm điện thoại chĩa camera vào hộp hàng (chữ in mờ) / (từ "vào chữ", khoảng giây 1,5) người giơ điện thoại về biển hiệu mờ / (từ "chỉ ba") tay giơ ba ngón. **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo clip.
4. Nghe và nhìn cùng một ý: câu 1 nói chĩa camera vào chữ, hình là chính cảnh đó; không thấy bản dịch tiếng Việt trên màn hình (màn hình không thấy, bản dịch chỉ có ở chữ đè từ beat 3).
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, chĩa camera vào chữ nước ngoài là đọc được tiếng Việt, chỉ ba bước."

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (5 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ mơ hồ: đã soát "này", "đó", "vậy", "ở đây", không còn từ nào. Có hai tên nút người nghe chỉ nghe sẽ thấy lạ ("Phát hiện ngôn ngữ", "bộ chọn ngôn ngữ") nhưng đó là tên nút thật; hình nêu rõ chỗ bấm.

## So với số liệu (số 19/12 do phiên gửi chuyển; số 16/12 trong `so-lieu-trang.md`, đã cũ)
1. Mở đầu: giống phần A: tay cầm điện thoại (AI) chữ to một dòng chứa kết quả và phụ đề từ khung 0, đúng khuyến nghị Meta AI; **chưa có số cho kiểu mở này với clip AI**; rủi ro clip AI trông giả.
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
Chưa có clip nào (CHƯA tạo theo chỉ thị). Kế hoạch ở `tai-nguyen.json` (cập nhật 19/12/2026 theo quy định AI): 12 clip AI Google Flow (ảnh thật, không 3D) và 4 clip kho Pixabay, **không hình vẽ bằng code**. Phải làm: tải clip kho đã chọn, tạo clip Flow, cắt khung bỏ dấu sao rồi mở xem từng clip.

## Điều kiện trước khi tạo clip
1. Thử trên máy thật: Google Dịch, ngôn ngữ nguồn tiếng Trung, đích tiếng Việt, mở Máy ảnh. Chạy tốt thì có thể đổi câu 1 lại thành "chữ Trung" (duyệt lại, mã mới). Nhớ trang Google ghi dịch camera chỉ có trên "some devices".
2. Đối chiếu tên nút tiếng Việt ("Phát hiện ngôn ngữ", "Máy ảnh", bộ chọn ngôn ngữ) với app thật hoặc ảnh màn hình trong trang trợ giúp Google; nếu khác thì sửa lời đọc và hình.
3. Kiểm lại câu 4 trên iPhone: trang Google chỉ nói rõ cho Android việc dùng không mạng sau khi tải xong.
4. Chủ xác nhận góc "hàng Trung Quốc bán nhiều ở Việt Nam" và nhóm "thuốc, mỹ phẩm, đồ điện" là ý của kênh.
5. Lấy số liệu gốc ngày 19/12 từ Business Suite để thay lời chuyển.

## Vòng 6: quy định AI hình và video của chủ (19/12/2026)
Chủ ban hành "Quy định sử dụng AI trong quy trình sản xuất hình ảnh và video" (nguyên văn ở `.claude/skills/video-ngan/references/quy-dinh-ai-hinh-video.md`, nhánh `nhap-xem/quy-dinh-ai-20261219`) và dặn: AI phải tạo hình thật, không 3D, không tranh vẽ; Flow tối đa 90 credit mỗi ngày. Rà `tai-nguyen.json` theo đó:
- **Hình có sẵn trước (mục 1.1)**: tìm clip kho Pixabay bằng `tai_nguyen.py --xem` (bảng ứng viên, chưa tải), chọn clip khớp thì dùng, không thì AI. 4 clip kho (st_ngon_cai_mo_app, st_chon_danh_sach, st_router, st_cham_bo_chon) thay cho 4 clip AI; kệ thuốc, đồ điện, nheo mắt, chĩa camera: Pixabay không có cảnh khớp nên giữ AI.
- **Prompt AI (mục 3.1)**: viết lại cả 12 prompt đủ sáu ý (mục đích, bối cảnh, đối tượng và hành động, góc quay, ánh sáng, điều cần có và KHÔNG được có), có dòng STYLE "photorealistic live-action, không 3D, không CGI, không hoạt hình, không tranh vẽ" và dòng MUST NOT; một nhân vật cố định cho cả reel (mục 3.2).
- **Flow**: model Omni Flash 1.2, 360p 3 giây = 3 credit mỗi clip (bảng giá ở tệp quy định, nguồn trang trợ giúp Google, đọc 19/12/2026). Reel này 33 credit; hai reel cộng lại 72 credit (aiv_ba_ngon_tay dùng chung, tạo một lần), còn 18 credit đệm cho khoảng sáu lần tạo lại, dưới trần 90. Không phần nào cần chuyển Gemini Pro (đặt sẵn đường dự phòng nếu phải tạo lại nhiều).
- **Chưa kiểm được**: (1) bước "nâng 720p" miễn phí chỉ có ở gói AI Plus, Pro, Ultra theo trang Google; chưa biết gói của chủ. Nếu không có thì tạo thẳng 720p tốn 9 credit mỗi clip, 10 clip mỗi ngày: khi đó phải chia ngày hoặc dùng Gemini Pro. Cần chủ xác nhận gói trước khi tạo. (2) Clip kho mới xem ảnh thu nhỏ, chưa tải, chưa xem khung ở đoạn dùng. (3) Commons chưa tìm riêng cho từng cảnh.
- `check.py`: còn đúng các mục HỎNG chờ clip (chưa có clip, giấy phép, bảng ảnh); clip kho chiếm dưới 33% trong giới hạn một phần ba thời lượng.

## Vòng 7: clip kho và prompt Flow (19/12/2026)
Chủ đồng ý (06:57:52Z) để tải 7 clip Pixabay, xem khung, và ghi `flow-prompts.md` trong từng reel; chưa tạo clip Flow, chưa thu giọng.
- **Clip kho Pixabay đã tải và xem khung (19/12/2026, chỉ chạy `tai_nguyen.py --chon`)**: 4 clip. Tệp ở `assets/clips/` (không đưa lên git). đã thay st_ngon_cai_mo_app: id-214736 chỉ thấy ngón tay nền mờ, id-735 chỉ thấy tay cầm máy; chọn id-169445 (ngón tay chạm màn hình sáng, nội dung mờ). st_chon_danh_sach, st_router, st_cham_bo_chon dùng được; chữ trên màn hình điện thoại nhỏ và mờ, kiểm lại khi dựng.
- `flow-prompts.md`: 11 clip Flow riêng, 33 credit; `aiv_ba_ngon_tay` lấy từ reel iPhone.

## Vòng 8: thu giọng và dựng (19/12/2026)
Chủ đồng ý thu giọng ("Đồng ý thu giọng", 07:51:14Z, khoảng 1.209 credit cho hai reel). Đã thu giọng 11max Cừu Ngộ Đạo: tốn khoảng 580 credit cho reel này. Độ dài thật: 33,3 giây (dưới 35). 24 clip Flow (cắt khung bỏ dấu sao, 1080x1920, tắt tiếng) và 7 clip Pixabay đã vào `assets/clips/`; `check.py` và `fbcheck.py` không còn mục HỎNG. Chưa đăng Facebook. Còn phải tự xem trên điện thoại: không có hình mờ, bật nhãn "Thông tin về AI" khi đăng.

## Vòng 9: bỏ nhãn "Ảnh minh họa" (19/12/2026)
Chủ thấy chữ "Ảnh minh họa" giữa khung và yêu cầu bỏ khỏi video, cập nhật SKILL không còn nhãn này. Đã bỏ `label='Ảnh minh họa'` ở mọi beat của `script.py` (hàng "Nhãn" ở bảng bên trên không còn hiệu lực), dựng lại bằng giọng đã thu (dùng bộ nhớ giọng, không tốn thêm credit), `check.py` và `fbcheck.py` không còn mục HỎNG. Hình AI chỉ báo bằng nhãn "Thông tin về AI" của Facebook khi đăng. Bản dựng mới giao vào `output/<reel>-20261219-2`; bản cũ còn nhãn giữ nguyên ở `output/<reel>-20261219` (không bị ghi đè).

## Duyệt độc lập (19/12/2026)
Theo lời phiên gửi (ghi 07:45Z, sau khi chủ nói "Làm luôn" lúc 07:44:53Z): Claude mây (phiên chat chính, khác phiên viết kịch bản này) đã đọc nguyên văn hai kịch bản lúc 13:55 ngày 19/12/2026; reel này: thấy đạt, không đề nghị sửa. **Tôi (phiên viết) chưa đọc bản duyệt gốc của phiên chat chính; bước này ghi theo lời chuyển.** Kết luận ĐẠT áp dụng cho mã kịch bản ghi ở đầu tệp; sửa chữ nào thì phải duyệt lại.

Người duyệt: Claude mây (phiên chat chính, khác phiên viết; theo lời chuyển của phiên gửi 19/12/2026)

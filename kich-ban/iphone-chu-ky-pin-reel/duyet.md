# Duyệt kịch bản: iphone-chu-ky-pin-reel (viết và duyệt 19/12/2026; bản 5: toàn bộ clip AI, chữ to ở beat 1)

Mã kịch bản: c1ed8eb347
Ngày duyệt: 19/12/2026
Người duyệt: Claude mây (phiên chat chính, khác phiên viết; duyệt độc lập ngày 19/12/2026, lời chuyển qua phiên gửi, xem mục "Duyệt độc lập")

Kết luận: ĐẠT, kèm điều kiện trước khi tạo clip, và chữ to ở beat 1 đã được phép (chủ sửa luật 19/12/2026) (mục "Điều kiện" cuối tệp). Chủ nên nghe và xem bản giao.

Máy kiểm (`check.py`: short_rules, bait_rules, goi_y_rules, giong_rules, de_tai_rules, quydinh) đã chạy lên bản 3: phần kịch bản không còn mục HỎNG. Chỉ còn LƯU Ý: 8 con số (gợi ý tối đa 6; mỗi số là số Apple nêu và hiện chữ trên hình), số 1.000 chưa quy ra vật quen thuộc (quy ra "hơn ba năm sạc mỗi ngày" là suy diễn Apple không nêu nên không thêm), và câu 1 đến 5 chỉ có hình chung (hình AI minh họa; không có ảnh chính thức nào dùng được); kế hoạch 16 hình (nên ~18). Ba mục HỎNG còn lại đều là "chưa có clip" (đúng vì chưa tạo clip).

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
| Cắt dưới 35 giây | bỏ "cũ dịp Tết", bỏ "và Dung lượng tối đa", gộp cụm: còn 92 từ đọc, ước **31,1 đến 33,3 giây** (bản 2: 34 đến 36,5); số đo thật khi có giọng |
| Bất ngờ lên trước giây 10 | đưa định nghĩa "Mỗi chu kỳ là dùng hết 100% pin" lên câu 2 (khoảng giây 5 đến 8), trước các bước bấm; không dùng vế "không phải một lần cắm sạc" vì chỉ là suy ra (mức S) |
| Khung mở đầu: tay thật cầm điện thoại, màn hình vẽ code lồng vào, chữ lớn có kết quả từ giây 0 | (bản 3, **đã thay ở vòng 4**: bỏ hình vẽ code và chữ lớn giây 0, xem "Luật chặn") cảnh đầu là clip AI tay thật cầm iPhone chĩa màn hình về người xem; màn "Tình trạng pin" vẽ code lồng vào; chữ lớn "1.000 chu kỳ / pin còn 80%" từ khung 0 giữ hết giây 3; cut 2 (khoảng giây 1,6) là màn vẽ code phóng to cùng chữ lớn |
| Giữ câu kết "Lưu video lại" | giữ nguyên, ghi `ket='luu'` |
| Mới (vòng đọc 3, người nghe) | "còn 80%" thiếu "của cái gì" khi đã bỏ "Dung lượng tối đa": thêm "dung lượng" ("còn 80% dung lượng sau 1.000 chu kỳ") |

Lưu ý khi sửa: chữ lớn "1.000 chu kỳ / pin còn 80%" là số Apple thiết kế, **không phải kết quả trên máy người xem**; Meta AI khuyên mở bằng "kết quả", ở đề tài này kết quả của người xem phải để trống ("Số chu kỳ: ___"), nên chữ lớn dùng số của Apple. Điều này nói rõ trong lời đọc ("Apple thiết kế").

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

### Vòng 2: nghe lần đầu như người xem 35–64 tuổi, rồi sửa tiếp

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
1. Câu hỏi của người xem: "Pin chiếc iPhone tôi đang dùng (hoặc sắp mua cũ) đã dùng bao nhiêu chu kỳ, xem ở đâu?" Từ bản 6 (19/12/2026) câu 1 chính là câu hỏi đó, câu 2 hứa "Ba bước là biết".
2. Bất ngờ ở câu 3: "Mỗi chu kỳ là dùng đủ 100% pin, cộng dồn qua nhiều lần sạc" (không phải mỗi lần cắm sạc); và câu 6 và 7: chỉ iPhone 15 trở lên với iOS 17.4 mới có dòng này.
3. Đặc thù: mốc 1.000 và 500 chu kỳ, 80%, iOS 17.4, ba lần chạm. Thay "iPhone" bằng "Android" là sai ngay.
4. Hình ảnh so sánh: không có ẩn dụ; chỉ giải thích và hướng dẫn.
5. Một mạch: câu 1 hỏi; câu 2 hứa ba bước; câu 3 giải nghĩa "chu kỳ"; câu 4 chỉ đường; câu 5 nêu mốc; câu 6 và 7 nêu giới hạn; câu 8 kết. Không câu thừa.
6. Kết: `ket='luu'`, "Lưu video lại, Dealy hẹn gặp lại các bạn." Không hỏi, không xin thích, bình luận, chia sẻ. Chủ chọn giữ (19/12/2026).
7. Tiêu đề khớp: "iPhone 15 trở lên xem được pin đã dùng bao nhiêu chu kỳ" khớp câu 1 và câu 5; mô tả nhắc đúng 1.000, 500, 80%. Dòng cuối tiêu đề còn nhắc "mua iPhone cũ dịp Tết" (góc giả định của người viết, không có trong lời đọc nữa).
8. Điểm yếu nói thẳng: hình AI không phải ảnh màn hình thật (màn hình mờ, tên bước là chữ đè); clip AI "tay thật" có thể trông giả; chữ to giây 0 là số của Apple, không phải số của người xem; chưa có nguồn nói số xem thế nào là "tốt" hay "xấu"; chữ lớn ở giây 0 là số Apple, không phải số của người xem.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, iPhone của bạn đã dùng bao nhiêu chu kỳ pin?" (12 từ, khoảng 4 giây đọc cả ngắt), câu 2 "Ba bước là biết." Câu 1 là câu hỏi, chưa nêu kết quả; chủ đã đồng ý cách mở này (19/12/2026). Điểm yếu nói thẳng: kết quả (số 1.000 và 80%) dời xuống câu 5.
2. Chữ trên hình: chữ to một dòng "Số chu kỳ pin?" (4 tiếng, đọc được trong một giây) và nhãn "Ảnh minh họa", từ khung 0 đến hết câu 1, cộng phụ đề (chính là câu 1). Câu 2 "Ba bước" nằm ở beat riêng. Tắt tiếng vẫn hiểu.
3. Hình 0,1 s / 1,5 s / 3 s: clip AI tay thật cầm iPhone chĩa màn hình mờ về người xem / (từ "đã dùng") ngón tay chạm màn hình / (câu 2, sau khoảng giây 4) tay giơ ba ngón. **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo clip.
4. Nghe và nhìn cùng một ý: câu 1 nói xem số trên iPhone, hình là tay cầm iPhone chạm màn hình; không thấy dòng số chu kỳ (màn hình mờ).
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, iPhone của bạn đã dùng bao nhiêu chu kỳ pin?"

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (7 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ: câu 7 có "số này" nhưng trỏ về "số chu kỳ" ở câu 4 và câu 7 nói "máy không hiện số này" liền sau "500 chu kỳ"; đã soát "đó", "vậy", "ở đây", "thế này", không còn. "Một chu kỳ" được định nghĩa ở câu 3; "còn 80% dung lượng" nói rõ cái gì còn 80%.

## So với số liệu (số 19/12 do phiên gửi chuyển; số 16/12 trong `so-lieu-trang.md`, đã cũ)
1. Mở đầu: số 19/12 cho thấy reel tốt nhất (USB 16 TB, 38%) hơn hẳn nhóm 22–27%; khung đầu để trống và phụ đề chạy muộn là điểm yếu đã biết. Bản 5 mở bằng tay cầm điện thoại (AI), chữ to một dòng và phụ đề từ khung 0, đúng cách mở của bài 44% hôm 16/12 (tay thật cầm iPhone). **Chưa có số cho kiểu mở này với clip AI**; rủi ro: clip AI trông giả.
2. Độ dài: ước 34,7 đến 37,2 giây (bản 6, 104 từ). **Cận trên vượt 35 giây Meta AI khuyên**; chưa đo thật. Nếu giọng thật dài hơn 35 giây thì cắt tiếp (ví dụ "Pin" đầu câu 5, hoặc gộp câu 6 vào câu 7).
3. Bất ngờ ở khoảng giây 8 đến 12 (câu 3, "cộng dồn qua nhiều lần sạc"), lùi sau do thêm câu 2; câu 1 và câu 2 phải giữ người xem qua giây 4 đến 5.
4. Kết hợp dạng: một mẹo (xem số chu kỳ) cộng cách kiểm tra (so với mốc 1.000 và 500). Đúng dạng "1 mẹo + 1 cách kiểm tra".
5. Số cũ: số 16/12 hơn 14 ngày; số 19/12 mới nhưng chỉ có lời chuyển, cỡ mẫu khoảng 200 người mỗi reel, chênh vài phần trăm có thể là ngẫu nhiên.
6. Lời mời lưu: 10 reel gần nhất 0 lượt lưu; chủ vẫn chọn giữ. Ghi nhận: lời mời lưu chưa có bằng chứng giúp có lượt lưu.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 3 | "mỗi chu kỳ là dùng đủ 100% pin, cộng dồn qua nhiều lần sạc" lấy từ bản chép của trợ lý tải trang (T-), chưa nguyên văn | giữ; xem Điều kiện 3 |
| 4 | nhãn "Số chu kỳ" chỉ có ở nguồn phụ | giữ; xem Điều kiện 1 |
| 7 | "máy không hiện số này" ở iPhone 14 trở về trước là mức S | giữ; xem Điều kiện 2 |
| cả bài | ước 34,7 đến 37,2 giây, có thể vượt 35 giây | đo khi có giọng; cắt tiếp nếu vượt (xem Điều kiện, Vòng 7) |

## Hình
Chưa có clip nào (CHƯA tạo theo chỉ thị). Kế hoạch ở `tai-nguyen.json` (cập nhật 19/12/2026 theo quy định AI): 13 clip AI Google Flow (ảnh thật, không 3D) và 3 clip kho Pixabay, **không hình vẽ bằng code**. Phải làm: tải clip kho đã chọn, tạo clip Flow, cắt khung bỏ dấu sao rồi mở xem từng clip.

## Vòng 7: sửa kịch bản theo chỉ thị của chủ (19/12/2026, qua phiên gửi)
Chủ đồng ý ba chỗ sửa ("Đồng ý" 06:57:52Z): (1) câu 1 thành câu hỏi "iPhone của bạn đã dùng bao nhiêu chu kỳ pin? Ba bước là biết."; (2) câu 2 nói rõ một chu kỳ là dùng đủ 100% pin cộng dồn qua nhiều lần sạc, không phải mỗi lần cắm sạc; (3) câu 5 thành "Máy cần iOS 17.4. iPhone 14 trở về trước thì mốc là 500 chu kỳ, và máy không hiện số này."
- **Nguồn cho (2):** tìm được câu Apple nói thẳng ở N4, trang https://www.apple.com/batteries/why-lithium-ion/ ("...an amount that represents 100% of your battery's capacity — but not necessarily all from one charge", kèm ví dụ 75% và 25%). Mức T-: chỉ có bản chép của trợ lý tải trang, chỉ tiếng Anh; hai trang hỗ trợ N1 và N2 không có vế "không nhất thiết một lần sạc". Lời đọc chỉ nói "cộng dồn qua nhiều lần sạc", không nói ví dụ.
- **Hệ quả:** lời đọc 7 câu và câu kết (trước đó 5 và câu kết): thêm beat `ba_buoc`, `ios`, tách `gioi_han`. Chữ to câu 1 đổi từ "1.000 chu kỳ: 80%" sang "Số chu kỳ pin?" vì câu 1 không còn nêu kết quả. Số hình giữ 16 clip (13 AI, 3 kho).
- **Độ dài:** ước 34,7 đến 37,2 giây; có thể vượt 35 giây chủ dặn giữ. Chưa đo thật; xem Từng câu: cần quyết sau khi có giọng hoặc cắt thêm ngay.
- `check.py`: mã mới c1ed8eb347, còn đúng 3 mục HỎNG chờ clip.

## Điều kiện trước khi tạo clip
1. Đối chiếu nhãn "Số chu kỳ" (và đường Cài đặt > Pin > Tình trạng pin) với ảnh màn hình trong trang trợ giúp Apple hoặc iPhone 15 thật; nguồn phụ ghi đường khác.
2. Đối chiếu "iPhone 14 trở về trước không hiện số chu kỳ" với trang Apple có ảnh màn hình iPhone 14; nếu không chắc, đổi câu 5 thành "iPhone 14 trở về trước mốc 500" và bỏ vế "không hiện".
3. Đọc nguyên văn chú thích 1 của trang Apple tiếng Việt để chắc "dùng hết lượng pin bằng 100%".
4. Lấy số liệu gốc ngày 19/12 từ Business Suite để thay lời chuyển.

## Vòng 6: quy định AI hình và video của chủ (19/12/2026)
Chủ ban hành "Quy định sử dụng AI trong quy trình sản xuất hình ảnh và video" (nguyên văn ở `.claude/skills/video-ngan/references/quy-dinh-ai-hinh-video.md`, nhánh `nhap-xem/quy-dinh-ai-20261219`) và dặn: AI phải tạo hình thật, không 3D, không tranh vẽ; Flow tối đa 90 credit mỗi ngày. Rà `tai-nguyen.json` theo đó:
- **Hình có sẵn trước (mục 1.1)**: tìm clip kho Pixabay bằng `tai_nguyen.py --xem` (bảng ứng viên, chưa tải), chọn clip khớp thì dùng, không thì AI. 3 clip kho (st_ngon_tay_cham, st_dt_sac, st_cam_sac) thay cho 3 clip AI; cảnh điện thoại để trên bàn (aiv_dien_thoai_ban) thử thay bằng clip kho nhưng vượt 33% thời lượng nên giữ AI.
- **Prompt AI (mục 3.1)**: viết lại cả 13 prompt đủ sáu ý (mục đích, bối cảnh, đối tượng và hành động, góc quay, ánh sáng, điều cần có và KHÔNG được có), có dòng STYLE "photorealistic live-action, không 3D, không CGI, không hoạt hình, không tranh vẽ" và dòng MUST NOT; một nhân vật cố định cho cả reel (mục 3.2).
- **Flow**: model Omni Flash 1.2, 360p 3 giây = 3 credit mỗi clip (bảng giá ở tệp quy định, nguồn trang trợ giúp Google, đọc 19/12/2026). Reel này 39 credit; hai reel cộng lại 72 credit (aiv_ba_ngon_tay dùng chung, tạo một lần), còn 18 credit đệm cho khoảng sáu lần tạo lại, dưới trần 90. Không phần nào cần chuyển Gemini Pro (đặt sẵn đường dự phòng nếu phải tạo lại nhiều).
- **Chưa kiểm được**: (1) bước "nâng 720p" miễn phí chỉ có ở gói AI Plus, Pro, Ultra theo trang Google; chưa biết gói của chủ. Nếu không có thì tạo thẳng 720p tốn 9 credit mỗi clip, 10 clip mỗi ngày: khi đó phải chia ngày hoặc dùng Gemini Pro. Cần chủ xác nhận gói trước khi tạo. (2) Clip kho mới xem ảnh thu nhỏ, chưa tải, chưa xem khung ở đoạn dùng. (3) Commons chưa tìm riêng cho từng cảnh.
- `check.py`: còn đúng các mục HỎNG chờ clip (chưa có clip, giấy phép, bảng ảnh); clip kho chiếm dưới 33% trong giới hạn một phần ba thời lượng.

- **Clip kho Pixabay đã tải và xem khung (19/12/2026, chỉ chạy `tai_nguyen.py --chon`)**: 3 clip. Tệp ở `assets/clips/` (không đưa lên git). st_dt_sac: khung đầu đen nên dùng ss=1.5; st_cam_sac: cắm dây ở giây 4 đến 6, dây sát mép phải nên dùng ss=3.5, cx=0.85, có biểu tượng pin nhỏ ở giây 6 trở đi cần kiểm khi dựng; st_ngon_tay_cham dùng được. Cả ba không thấy chữ hay logo ở khung giữa.
- `flow-prompts.md`: 13 clip Flow, 39 credit (hai reel cộng 72, dưới trần 90).

## Vòng 8: thu giọng và dựng (19/12/2026)
Chủ đồng ý thu giọng ("Đồng ý thu giọng", 07:51:14Z, khoảng 1.209 credit cho hai reel). Đã thu giọng 11max Cừu Ngộ Đạo: tốn khoảng 629 credit cho reel này. Độ dài thật: 35,3 giây (ước tính khi viết 34,7 đến 37,2; xem thử không tiếng 29,3). **Vượt 35 giây 0,3 giây**; chưa thu lại vì cắt tiếp cần thu lại cả đoạn (khoảng 629 credit) ngoài mức chủ đồng ý. Cách cắt đã ghi: bỏ "Pin" đầu câu 5. 24 clip Flow (cắt khung bỏ dấu sao, 1080x1920, tắt tiếng) và 7 clip Pixabay đã vào `assets/clips/`; `check.py` và `fbcheck.py` không còn mục HỎNG. Chưa đăng Facebook. Còn phải tự xem trên điện thoại: không có hình mờ, bật nhãn "Thông tin về AI" khi đăng.

## Vòng 9: bỏ nhãn "Ảnh minh họa" (19/12/2026)
Chủ thấy chữ "Ảnh minh họa" giữa khung và yêu cầu bỏ khỏi video, cập nhật SKILL không còn nhãn này. Đã bỏ `label='Ảnh minh họa'` ở mọi beat của `script.py` (hàng "Nhãn" ở bảng bên trên không còn hiệu lực), dựng lại bằng giọng đã thu (dùng bộ nhớ giọng, không tốn thêm credit), `check.py` và `fbcheck.py` không còn mục HỎNG. Hình AI chỉ báo bằng nhãn "Thông tin về AI" của Facebook khi đăng. Bản dựng mới giao vào `output/<reel>-20261219-2`; bản cũ còn nhãn giữ nguyên ở `output/<reel>-20261219` (không bị ghi đè).

## Duyệt độc lập (19/12/2026)
Theo lời phiên gửi (ghi 07:45Z, sau khi chủ nói "Làm luôn" lúc 07:44:53Z): Claude mây (phiên chat chính, khác phiên viết kịch bản này) đã đọc nguyên văn hai kịch bản lúc 13:55 ngày 19/12/2026; reel này: đề nghị ba chỗ sửa (câu mở, câu chu kỳ cộng dồn, câu iOS 17.4 và mốc 500); đã áp đủ ở vòng 7 (mã c1ed8eb347). **Tôi (phiên viết) chưa đọc bản duyệt gốc của phiên chat chính; bước này ghi theo lời chuyển.** Kết luận ĐẠT áp dụng cho mã kịch bản ghi ở đầu tệp; sửa chữ nào thì phải duyệt lại.

Người duyệt: Claude mây (phiên chat chính, khác phiên viết; theo lời chuyển của phiên gửi 19/12/2026)

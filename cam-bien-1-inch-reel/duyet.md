# Duyệt kịch bản: cam-bien-1-inch (Cảm biến camera "1 inch" không rộng 1 inch), VÒNG 1

Mã kịch bản: 546aa151a8
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 30/12/2026 18:10, vòng 1. Không viết đề tài hay kịch bản này.
Đã đọc toàn bộ: `de-tai.md` (điều kiện 1 đến 11), `research.md`, `script.py`, `kich-ban.md`, `title.txt`, `tieu-de-de-xuat.md`, `tai-nguyen.json`, `giao-may.md`, `canh-cam-bien-1-inch.py` (giống hệt `doc/canh/cam_bien_1inch.py`), kết quả `check.py` (mã 546aa151a8; 6 HỎNG đều thuộc bước chưa tạo hình: chưa có `doi-chieu-truoc.md`, chưa tải ảnh, chưa cắt clip, chưa có bảng ảnh) và `kiem_tieu_de.py` (0 HỎNG).

Nguồn tự mở lại ngày 30/12/2026 bằng công cụ tải trang (không dựa vào ghi chú người viết):
- Sony DSC-RX100, trang thông số sony.co.uk: "1.0" type (13.2 x 8.8mm) Exmor CMOS sensor". Khớp câu 3. Tự tính chéo căn(13,2² + 8,8²) ≈ 15,86 mm, bằng 0,62 inch: "khoảng 16 mm", "chưa tới hai phần ba" đúng.
- DPReview "Making (some) sense out of sensor sizes": "originates back in the 1950's and the time of Vidicon tubes"; "the outer diameter of the long glass envelope of the tube"; "approximately two thirds of the designated size"; bảng "1″ | 3:2 | 25.400 | 15.700 | 13.200 | 8.800". Khớp câu 4, 5.
- Tài liệu Oxford (Vojnovic, 12/2012): vidicon, orthicon "operated in a vacuum", "16 mm diagonal", "18 mm internal diameter glass tube, which had an outside diameter of 1" (25.4 mm)", "a '1-inch' CCD has a diagonal of 16 mm and sensor dimensions of 12.8 x 9.6 mm". Khớp câu 2, 5.
- Wikipedia "Video camera tube": "The size of video camera tubes is simply the overall outside diameter of the glass envelope."; "A one-inch camera tube has a sensitive area of approximately two thirds of an inch on the diagonal or about 16 mm."; "The optical format is approximately the true diagonal of the sensor multiplied by 3⁄2."
- Samsung Semiconductor, trang ISOCELL HPU: có tên "ISOCELL HPU", "pixel pitch of 0.7 μm", "36% increase in sensitivity" so với HPC, ngày đăng 2026-12-28. Trang **không** ghi khổ 1/1.1 inch, không ghi 200 MP. Trang vẫn còn dòng "As of July 31, 2025, this page is no longer available" (mâu thuẫn ngày đăng) và "All images shown are provided for illustrative purposes only", "Copyright© Samsung. All rights reserved."
- 9to5Google 28/12/2026 (Nicholas Sutrich): "1/1.1-inch", "16,384 x 12,288 (200MP)", "near-1-inch sensor", "40% larger than ISOCELL HPC", HPC "in the Galaxy S26 Ultra", HPU "is rumored to be in the upcoming Vivo X500 Ultra", "Samsung just unveiled".
- Wikimedia Commons `File:Vidicon_tube.jpg`: **không mở được** (trang báo không tìm thấy). Tác giả, giấy phép vẫn chưa biết (xem `doi-chieu-truoc.md`).

## Kiểm điều kiện của `de-tai.md` (phần lời)
1. Số dẫn Sony, "khoảng 16 mm", "chưa tới hai phần ba": ĐẠT ở câu 2, 3. `research.md` có phép tính 15,86 mm và số lệch DPReview 15,7, Oxford 16.
2. Ống thu hình nói như lời giới nhiếp ảnh, không năm, không hãng: ĐẠT (câu 4 "Giới nhiếp ảnh giải thích, ..."). Câu 5 nói về chính ống thu hình (cỡ ống là đường kính ngoài): ba nguồn cùng chữ, không cần rào thêm.
3. 1/1.1 inch chỉ theo báo: lời đọc ĐẠT ("theo báo công nghệ"), **nhưng chữ to của beat câu 6 ghi "Samsung: 1/1,1 inch"**, tức gán con số cho Samsung trong khi trang Samsung không ghi: LỆCH trên hình (bảng Từng câu, câu 6).
4. Không gọi tên điện thoại nào là "máy 1 inch": ĐẠT. Sony chỉ là nơi ghi thông số, nhưng lời đọc chưa nói đó là máy ảnh (câu 3).
5. Không nói "lừa đảo", nói việc làm được: phần "tên gọi, không phải thước đo" ĐẠT; phần "so số mi li mét" chưa làm theo được (câu 7).

## Cả bài
1. Câu hỏi của người xem: rõ ngay câu 1, đúng `hook_q` ("cảm biến 1 inch ... có to đúng 1 inch không?"), trả lời ngay câu 2.
2. Bất ngờ ở câu: câu 2 "đường chéo chỉ khoảng 16 mm, chưa tới hai phần ba inch" (kỹ thuật 6), và lý do không ngờ ở câu 4, 5 (tên gọi từ ống thủy tinh, đo cả cái ống; kỹ thuật 7). Có bất ngờ thật.
3. Đặc thù: có (16 mm, 13,2 x 8,8 mm của Sony, ống thu hình, ISOCELL HPU tuần này). Thay đề tài khác thì bài không đọc được.
4. Hình ảnh so sánh: không có ẩn dụ bằng lời; có một mô-típ hình xuyên bài là cái thước (đặt cạnh camera ở câu 1, rút đi ở câu 7). Đủ, không có ẩn dụ lẫn nhau.
5. Một mạch (câu bỏ được): hỏi (1) → không, 16 mm (2) → số Sony (3) → vì tên từ ống (4) → đo cả ống (5) → Samsung cũng vậy (6) → kết (7) → chào (8). **Câu 6 hiện là câu bỏ được**: nó đưa thêm một con số khó nghe (1/1,1 inch) mà không nói con số đó cho thấy điều gì, nên không đẩy mạch. Sửa như bảng dưới thì câu 6 thành câu khép vòng "tin tuần này". Giữa câu 5 và 6 còn thiếu một vế nối "cảm biến bây giờ to cỡ phần thu hình đó nên mượn tên một inch" (gợi ý 2, không chặn: người nghe kỹ tự suy được).
6. Kết: `ket='chot'` đúng kiểu (câu 7 nhắc kết luận, câu 8 "Hẹn gặp lại các bạn nhé."). Không hỏi mở, không xin bình luận. Nhưng vế việc làm "so số mi li mét" chưa làm theo được (câu 7).
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "Cảm biến camera 1 inch chỉ có đường chéo khoảng 16 mm, chưa tới hai phần ba inch" đúng sự thật (Sony, phép tính 0,62), khớp câu 2, nghe tự nhiên, 80 ký tự, chủ thể trong 60 ký tự đầu. Thân mô tả: câu "Thông số của Sony ghi khổ 1 inch ..." nên nói là máy ảnh Sony RX100; câu cuối "hãy so số milimét" vướng cùng lỗi câu 7.

Kỹ thuật dùng: 1 (câu 1), 5 (số thật, câu 2, 3), 6 (câu 2), 7 (câu 4, 5), 8 (câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, cảm biến 1 inch trên điện thoại có to đúng 1 inch không?", một ý, không liệt kê. 16 từ, đọc khoảng 4,5 đến 5 giây.
2. Chữ trên hình: "Cảm biến 1 inch?" (4 chữ), từ khung 0 suốt beat đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu video hỏi về cảm biến 1 inch. ĐẠT.
3. Hình 0,1s / 1,5s / 3s: tay hạ thước thép chỉ có vạch mm xuống cạnh cụm camera lớn của điện thoại úp lưng (a_thuoc) / thước đã nằm sát cụm camera, vạch mm rõ (cuối a_thuoc, khe ước khoảng 1,7 giây) / máy quay lướt thấp dọc vạch mm sát ống kính (a_vach); chip trên khay vào khoảng giây 3,3 đến 3,8 (c_nhac). **Chưa xem hình thật, chỉ đọc `script.py` và prompt k_thuoc.** Rủi ro lớn nhất của 3 giây đầu là AI vẽ chữ số lên thước (prompt đã cấm ba lần; xem `doi-chieu-truoc.md`).
4. Nghe và nhìn cùng một ý: có (hỏi "có to đúng 1 inch không", hình là cái thước đặt cạnh camera điện thoại).
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, cảm biến 1 inch trên điện thoại có to đúng 1 inch không?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu. Từ chỉ trỏ mơ hồ ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có. "tên này" (câu 4) trỏ cách gọi "một inch" ở câu 3 ngay trước: rõ. "cả cái ống" (câu 5) trỏ "ống thủy tinh" câu 4: rõ.
Câu HỎNG khi chỉ nghe:
- Câu 6: "một phần một phẩy một inch" nghe riêng không biết lớn hay nhỏ hơn một inch, và "cũng ghi" không nói "cũng" giống điều gì; người chỉ nghe không rút ra được gì từ câu này.
- Câu 3: "Thông số Sony" không rõ thông số của cái gì (Sony làm cả điện thoại, máy ảnh và cảm biến).
Câu nặng số cho người chỉ nghe: `check.py` đếm 8 con số; số dữ kiện thật là 16 mm, hai phần ba (hai lần), 13,2 và 8,8, 1/1,1. Câu 2 dễ nghe. Câu 3 dồn hai số liền nhau ("mười ba phẩy hai nhân tám phẩy tám") ngay sau 16 mm, người nghe khó nối với 16 mm, nhưng có thẻ chữ đỡ. Câu 6 thêm số phân số khó nhất. Sửa câu 6 (bỏ phân số) là đủ; bỏ thêm "8,8" là tùy người viết.
Lệch nhẹ khi nghe liền: câu 2 "chưa tới hai phần ba", câu 5 "khoảng hai phần ba". Không sai (hai vật khác nhau, nguồn đều ghi "approximately"), không chặn.

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (vật thật đúng đề tài ở 0,1 giây, 44% qua 3 giây, bộ A); khác ở chỗ đây là tay và điện thoại trong clip AI. Không giống các bài thấp (hình vẽ, người lạ, khung tối đứng yên, câu 1 liệt kê ba thứ).
2. Độ dài: 132 từ đọc, `check.py` ước khoảng 41 giây (bảng khe của máy cộng lại khoảng 36 giây chưa tính ngắt). Trong khung 35 đến 45 giây (bộ B) và 38 đến 45 giây của `de-tai.md`. Sửa câu 6 theo gợi ý dưới không làm dài thêm.
3. Bất ngờ ở khoảng giây: câu 2 bắt đầu khoảng giây 5,5 đến 6, vế "chưa tới hai phần ba inch" rơi khoảng giây 8,5 đến 10,5: đúng khuyến nghị 8 đến 12 (bộ B).
4. Kết hợp dạng: giải thích có tin, kết `chot`; không phải video mẹo nên không cần bước bấm. Không xin chia sẻ, bình luận. Tin (Samsung tuần này) nằm ở câu 6, khoảng giây 26 đến 31, sau điểm rơi giây 3 đến 8 của trang: cái "tin tuần này" chỉ tới người đã ở lại (không chặn, ghi để chủ biết).
5. Số đã cũ chưa: **bộ A và B đọc 16/12/2026, hôm nay 30/12/2026 là đủ 14 ngày: coi là đã cũ.** Không phải lỗi chặn. Nhắc chủ gửi ảnh số liệu mới từ Meta Business Suite (cách cập nhật ở cuối `so-lieu-trang.md`).

## Giọng
Cột Giọng đủ 8 câu, ghi chú hợp nghĩa (câu 2 dứt khoát ở "Không", câu 4 kể chuyện cũ, câu 6 báo tin). Ngắt trong bảng chủ yếu "dấu phẩy ngắt tự nhiên", chỉ một dấu `<#0.3#>` trước câu chào, khớp bảng. Không dùng `cam=`: chấp nhận. Phát âm: "ISOCELL" đề xuất "ai xô xeo" và "HPU" "hát pê u" đã có trong `doc/phat_am.json`, chưa nghe thử; "inch" chưa có cách đọc riêng: nghe ở lần thu đầu như `kich-ban.md` đã dặn.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 6 | (a) Chỉ nghe thì "một phần một phẩy một inch" không biết to hay nhỏ, "cũng ghi" không nói cũng giống điều gì: câu không cho người xem điều gì mang đi, thành câu bỏ được. (b) Chữ to beat `samsung` là "Samsung: [[1/1,1 inch]]": gán con số cho Samsung, trái điều kiện 3 của `de-tai.md` (trang Samsung không ghi khổ; chỉ báo ghi). (c) "vừa ra" nghe như đã bán; nguồn nói "just unveiled". | Viết lại để câu khép vòng tin tuần này, bỏ phân số, giữ rào "theo báo". Ví dụ: "Cảm biến ISOCELL HPU Samsung vừa công bố, báo công nghệ gọi là gần một inch, cũng là cách gọi tên đó." ("near-1-inch sensor" có nguyên văn ở 9to5Google; vế "cách gọi tên đó" dẫn Wikipedia "The optical format is approximately the true diagonal of the sensor multiplied by 3⁄2" và bảng DPReview, ghi vào `research.md` dòng câu 6). Đổi chữ to beat `samsung` thành "Báo ghi: [[gần 1 inch]]" hoặc bỏ hẳn (xem dòng bố cục dưới); sửa thẻ `v_hpu` cho khớp (ví dụ dòng "gần 1 inch" thay "khổ 1/1,1 inch"). |
| 7 | "so số mi li mét" chưa làm theo được ngay: người mua xem thông số điện thoại thường chỉ thấy khổ ghi bằng inch, và `research.md` không có nguồn nào cho thấy họ tìm được số mm (chính `research.md` xếp vế này là K suy luận). Lời khuyên thiếu chỗ tìm, dễ làm người xem đi tìm một con số không có. | Giữ vế đúng, đổi việc làm thành việc làm được. Ví dụ: "Nên chữ inch chỉ là tên gọi chung, không phải thước đo: muốn biết camera nào chụp tốt hơn, hãy so ảnh chụp mẫu." Hoặc nếu giữ mm thì nói điều kiện: "so số mi li mét nếu hãng có ghi, hoặc so ảnh chụp mẫu." Sửa theo cả thẻ `v_mm` (`tai-nguyen.json` mục `phu`) và dòng cuối thân `title.txt` ("Muốn so camera, hãy so số milimét hoặc ảnh chụp mẫu."). |
| 3 | "Thông số Sony" không rõ thông số của cái gì; người nghe dễ hiểu là cảm biến trên điện thoại Sony, trong khi 13,2 x 8,8 mm là của máy ảnh RX100 (khổ 3:2; tài liệu Oxford ghi khổ 1 inch 4:3 là 12,8 x 9,6 mm). Hai số liền "nhân" khó nghe. | "Thông số máy ảnh Sony RX100 ghi khổ 1 inch chỉ rộng 13,2, cao 8,8 mi li mét." (trang đã mở, mức T; điều kiện 4 chỉ cấm gọi tên điện thoại). Sửa theo chữ to beat `sony`, thẻ `v_sony` ("Thông số máy ảnh Sony RX100") và câu đầu thân `title.txt`. |
| 2, 3, 5, 6 | Chữ to (`head`) của beat `cheo`, `sony`, `duong_kinh`, `samsung` nằm ở y 376 đến khoảng 460 (`player.html` `.rlhead`), đè đúng dòng tiêu đề trong hai sơ đồ code (y 440: "Khổ "1 inch" thật to cỡ nào", "Đầu ống, nhìn thẳng") và mép trên thẻ chữ `phu_hinh.py` (khung từ y 410). Reel chong-nuoc-ip68 và amd-hoan-tang-gia đã bị đúng lỗi "chữ beat đè mép trên thẻ" trong `khop-hinh.md`. Thêm nữa, beat `sony` hiện cùng số 13,2 x 8,8 ba lần (chữ to, thẻ, phụ đề), beat `cheo` hiện "khoảng 16 mm" ba lần. | Bỏ `head` ở bốn beat này (beat `mo` giữ "Cảm biến [[1 inch?]]"; `dung-hinh.md`: "phần lớn beat không cần head"), hoặc giữ head nhưng bỏ dòng tiêu đề y 440 trong `cb_khung`, `cb_ong` và hạ thẻ. Sửa xong chạy `preview.py --video` xem khung giây giữa mỗi beat. Chi tiết ở `doi-chieu-truoc.md`. |

Gợi ý không bắt buộc (sửa chữ nào của lời đọc thì mã đổi và phải duyệt lại):
1. Câu 4: "máy quay dùng ống thủy tinh" nghe riêng có thể tưởng là ống kính; "máy quay dùng ống thu hình bằng thủy tinh" rõ hơn cho người chỉ nghe.
2. Thêm vế nối sau câu 5 (khoảng 8 từ): "cảm biến bây giờ to cỡ phần đó nên vẫn mang tên một inch". Nếu thêm thì bỏ "8,8" ở câu 3 để giữ độ dài.
3. Phát âm "ISOCELL": Samsung đọc gần "ai-xô-xen"; "ai xô xeo" có thể nghe lạ, nghe thử ở lần thu đầu.
4. Trang Samsung còn dòng "this page is no longer available" mâu thuẫn ngày đăng; `giao-may.md` đã dặn mở lại trước khi tải ảnh. Ảnh của trang ghi "illustrative purposes only", "All rights reserved": dùng như ảnh sản phẩm chính thức theo tiền lệ các reel trước, chủ biết.
5. Video Facebook, YouTube, TikTok tiếng Việt cùng đề tài vẫn chưa kiểm được (`research.md` N7).

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

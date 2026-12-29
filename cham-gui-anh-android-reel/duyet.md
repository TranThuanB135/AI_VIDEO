# Duyệt kịch bản: cham-gui-anh-android (Chạm hai điện thoại Android để gửi ảnh, tấm ảnh đi bằng đường nào), VÒNG 2

Mã kịch bản: 4dd9c70c70
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 29/12/2026, vòng 2. Không viết kịch bản này; đọc lại `duyet.md` vòng 1, `de-tai.md`, `research.md`, `kich-ban.md`, `script.py`, `title.txt`, `tieu-de-de-xuat.md` trong bối cảnh mới.

Nguồn T tự mở lại ngày 29/12/2026 bằng công cụ tải trang (không tin ghi chú người viết):
- N1 support.google.com/android/answer/17161144 (bản lưu 05/12/2026): "Pixel 6 and newer phones", "Xiaomi 18 Pro & Pro Max, 17 & 17 Ultra", "Oppo Find X10 & X10 Pro", "Motorola Signature 27"; "Overlap the top of both unlocked phones with their screens facing up", "Keep phones together until they glow"; "Make sure that both devices have Near Field Communication (NFC) turned on". Khớp câu 2 và câu 7.
- N2 android.com/updates: "Tap two Android phones together to send photos, videos, contact info, and more in seconds", "no need to search for contacts or wait to pair devices"; chú thích: "Requires Android 17+. Bluetooth, Wi-Fi, and NFC must be enabled.", "Availability varies by device, market, and manufacturer". Khớp câu 4, câu 7 (Android 17) và câu 8.
- N3 android.com/intl/vi_vn/quick-share/with-android/: "sử dụng Bluetooth để tìm các thiết bị ở gần", "chuyển tệp trực tiếp giữa các thiết bị thông qua kết nối Wi-Fi cục bộ tốc độ cao", "bạn không cần phải dùng chung mạng Wi-Fi hay sử dụng dữ liệu di động". Khớp câu 5 và câu 6 (câu 6 nay nói "không cần", đúng chữ nguồn).
- N4 nfc-forum.org, "Feb 02, 2026": "the current rate of 106 kilobits per second (kbps) available for NFC-A/B, increase up to a rate of 848kbps". Khớp câu 2, đúng chủ thể (chuẩn NFC loại A và B).
- Phép tính câu 3: 4 MB = 32 megabit, chia 0,106 megabit mỗi giây khoảng 302 giây, tức khoảng năm phút. Đúng; lời đọc nói "Tính nhẩm" và nói giả định 4 MB.

`check.py` (mã 4dd9c70c70): 152 từ đọc, ước ~48 giây theo số từ, 22 hình trong ~43 giây theo khe. Các HỎNG còn lại thuộc loại bình thường ở bước này (clip chưa tạo, nguồn và giấy phép, bảng ảnh, `doi-chieu-truoc.md` cần ghi lại theo mã mới). LƯU Ý: câu 1 dài 19 từ; câu 6, 7 chỉ có hình chung; q_anh, b_ban ngắn hơn khe ước 0,3 đến 0,4 giây.

## Lỗi vòng 1: đã sửa chưa
1. Câu 7 thiếu điều kiện máy (Android 17): **ĐÃ SỬA.** Câu 7 nay là "Muốn thử, hai máy cần Android 17 trở lên: mở khóa, ngửa màn hình, chạm mép trên, giữ tới khi máy sáng." (`say` viết "mười bảy"); `research.md` dòng câu 7 dẫn N1, N2 mức T; `kich-ban.md` đã cập nhật; có thêm thẻ chữ `v_and` "Muốn thử / hai máy cần / Android 17 / trở lên"; mô tả `title.txt` thêm "Cần hai máy chạy Android 17 trở lên." Đã đối chiếu N2: đúng chữ "Requires Android 17+".
2. Câu 6 nói mạnh hơn nguồn ("không dùng dữ liệu di động"): **ĐÃ SỬA.** Câu 6 nay "Hai máy không cần chung mạng Wi-Fi, cũng không cần dữ liệu di động.", đúng N3; head beat đổi thành "Không cần [[4G]]"; nhãn trong `cg_noi` đổi thành "không cần dữ liệu di động" (đã dựng ảnh xem); mô tả `title.txt` ghi "không cần dữ liệu di động".

Gợi ý vòng 1: gợi ý 1 (rút câu 1) làm một phần, câu 1 từ 21 xuống 19 từ; gợi ý 3 ("đi qua NFC") đã làm; gợi ý 2 (nói NFC giống chạm thẻ) và gợi ý 4 (câu 8 "tìm người nhận") không làm, người viết được quyền không làm.

## Cả bài
1. Câu hỏi của người xem: rõ ngay ở câu 1, đúng `hook_q` ("Chạm hai máy Android vào nhau là ảnh bay sang, vậy tấm ảnh đi đường nào?").
2. Bất ngờ ở câu: câu 2 và 3. Cú chạm dùng NFC, mà chuẩn NFC loại A và B chỉ 106 kilobit mỗi giây; tính nhẩm một tấm ảnh 4 MB mất khoảng năm phút. Người xem tưởng ảnh "bay" qua cú chạm, hóa ra cú chạm quá chậm để chở ảnh (kỹ thuật 7, kèm kỹ thuật 5).
3. Đặc thù: có. NFC Forum, 106 kilobit, ảnh 4 MB, năm phút, ba thứ phải bật, Bluetooth tìm máy và Wi-Fi cục bộ chuyển ảnh theo trang tiếng Việt của Google, Android 17. Đổi đề tài khác thì bài không đọc được.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài; chấp nhận cho reel giải thích ngắn.
5. Một mạch (câu bỏ được): hỏi (1), cú chạm là NFC (2), NFC quá chậm (3), vì vậy phải bật ba sóng (4), Bluetooth tìm, Wi-Fi chuyển (5), không cần chung Wi-Fi, không cần 4G (6), cách thử và điều kiện máy (7), kết luận (8), chào (9). Không câu nào bỏ được mà không mất ý.
6. Kết: `ket='chot'` đúng. Câu 8 nhắc lại kết luận mang đi được, câu 9 "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "Chạm hai điện thoại Android để gửi ảnh, tấm ảnh không đi qua cú chạm mà qua Wi-Fi" khớp câu 1, 3, 5, 8; mọi vế là dữ kiện mức T. Mô tả khớp câu 2, 5, 6, 7. Phương án B, C trong `tieu-de-de-xuat.md` cũng khớp nội dung (B có rủi ro đã ghi: "5 phút" là tính nhẩm).

Tám kỹ thuật: 1 (câu 1), 5 (câu 2, 3), 7 (câu 2, 3), 2 (gỡ lo ở câu 6), 8 (câu 8). Đủ mức tối thiểu (1; một trong 4, 6, 7; 8).

Điều kiện của `de-tai.md` (kiểm từng điều):
1. Bỏ vế tốn dữ liệu, bỏ mẹo "Use mobile data": ĐẠT. Không còn câu nào nói tốn dữ liệu; câu 6 nói "không cần dữ liệu di động", đúng N3.
2. 106 kbps đúng chủ thể, "tính nhẩm", giả định 4 MB, chữ trên hình có "Tính nhẩm" cạnh "khoảng 5 phút", `research.md` ghi 106 và 848: ĐẠT (câu 2 "theo NFC Forum, chuẩn NFC loại A và B"; thẻ `v_5phut` tiêu đề "Tính nhẩm" cùng dòng "khoảng 5 phút"; N4 trong `research.md`).
3. Bluetooth tìm máy, Wi-Fi cục bộ chuyển ảnh dẫn N3; vai trò NFC nói là nối ý: ĐẠT ("Theo Google, ..." ở câu 5; câu 4 "Vì vậy Google đòi bật ..."). N5 không vào lời đọc.
4. Không nói "mới ra", không nói máy bán ở Việt Nam: ĐẠT. Câu 7 nay nói điều kiện Android 17 trở lên.
5. Câu bất ngờ ở câu 3 đến 4, giây 8 đến 12: GẦN ĐẠT. Ước theo khe, "106 kilobit" khoảng giây 10 đến 11,8 (trong khung), "khoảng năm phút" khoảng giây 15 đến 16 (trễ hơn khung khoảng 3 giây). Không chặn vì số ước trước giọng; xem gợi ý 1.
6 đến 10 (hình): kiểm ở `doi-chieu-truoc.md`.
11. `research.md` ghi chưa kiểm được video Facebook, YouTube, TikTok tiếng Việt: ĐẠT (dòng N8).

## 3 giây đầu
1. Câu 1 nói: chạm hai máy Android là ảnh bay sang, vậy tấm ảnh đi đường nào. Một ý, đúng câu người xem tự hỏi. 19 từ, đọc khoảng 5,6 giây; phần "chạm hai máy Android vào nhau là ảnh bay sang" rõ từ giây 1 đến 3. Không trượt.
2. Chữ trên hình: "Ảnh đi đường nào?" (4 chữ), từ khung 0 suốt 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu khi đi cùng hình hai máy chạm nhau. Không trượt.
3. Hình 0,1s / 1,5s / 3s: hai bàn tay đưa hai điện thoại trơn lại gần, màn hình ngửa, đang sáng (b_dua) / mép trên hai máy chồng lên nhau, viền màn hình sáng (b_sang, từ khoảng giây 0,9) / tấm ảnh bắt đầu trượt sang máy nhận (b_anh, từ khoảng giây 3,0). **Chưa xem hình thật, chỉ đọc `script.py` và prompt trong `tai-nguyen.json`.**
4. Nghe và nhìn cùng một ý: có. Lời nói chạm hai máy, ảnh bay sang; hình đúng hai máy chạm nhau và tấm ảnh hiện sang.
5. Câu 1 bắt đầu bằng lời chào người xem: có, ngắn, gộp cùng câu: "Chào các bạn, chạm hai máy Android vào nhau là ảnh bay sang, vậy tấm ảnh đi đường nào?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 9 câu. Từ chỉ trỏ đã soát ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có. Câu 3 nay nói thẳng "đi qua NFC" (vòng 1 là "đi đường đó"). "Vì vậy" ở câu 4 nối với câu 3: hiểu được. Câu 7 nghe riêng biết máy nào làm được (Android 17 trở lên) và bốn bước. Không câu nào phải nhìn hình mới hiểu.

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: giống kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (tay cầm điện thoại ở 0,1 giây, 44% qua 3 giây, bộ A); khác ở chỗ đây là clip AI. Không giống các bài thấp (hình vẽ, người không liên quan, khung tối).
2. Độ dài: ~48 giây theo số từ (152 từ), ~43 giây theo khe hình. Khung giải thích 35 đến 45 giây (bộ B): có thể dài hơn khoảng 3 giây vì câu 7 thêm điều kiện Android 17 (sửa bắt buộc của vòng 1); vẫn dưới 60 giây. Giữ, đo lại khi có giọng; muốn vào khung thì làm gợi ý 1.
3. Bất ngờ ở khoảng giây: "106 kilobit" khoảng giây 10 đến 11,8 (trong khung 8 đến 12 của bộ B); "khoảng năm phút" khoảng giây 15 đến 16. Không để cuối.
4. Kết hợp dạng: giải thích, có một bước làm được kèm điều kiện máy (câu 7), kết `chot`. Không xin chia sẻ, bình luận.
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, đến nay 13 ngày, mai là quá 14 ngày. Nhắc chủ gửi ảnh số liệu mới (cách cập nhật ở cuối tệp số liệu) trước lô sau.

Giọng (`kich-ban.md` cột Giọng): mỗi câu có ghi chú hợp nghĩa (câu 3 "ngạc nhiên vừa phải, nhấn năm phút"; câu 6 "nhẹ, yên tâm"). Ngắt `<#0.2#>` có trong `say` ở câu 1, 3, 5, 8, `<#0.3#>` trước câu 9. Câu 7: `kich-ban.md` ghi ngắt sau "Muốn thử" nhưng `say` đặt `<#0.2#>` sau "trở lên:" (gợi ý 3).

Hình (chỉ đọc prompt, chưa có hình thật): xem `doi-chieu-truoc.md` vòng 2. Logo ngôi sao Gemini và từng hình AI phải xem khi có hình thật.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

(Không còn lỗi chặn. Hai lỗi vòng 1 đã sửa đúng.)

Gợi ý không bắt buộc (người viết quyết; sửa chữ nào của lời đọc thì mã đổi và phải duyệt lại):
1. Câu 1 còn 19 từ; rút thêm ("Chào các bạn, chạm hai máy Android là ảnh bay sang, vậy ảnh đi đường nào?") sẽ đưa "khoảng năm phút" sớm hơn khoảng 1 giây và kéo tổng độ dài về gần 45 giây.
2. Câu 5: N3 viết "sử dụng Bluetooth để tìm các thiết bị ở gần", không có chữ "chỉ". Bỏ "chỉ" ("Theo Google, Bluetooth để tìm máy ở gần, còn ảnh đi thẳng qua Wi-Fi cục bộ") thì sát nguồn hơn, vì blog Nearby Share (N5) có kể Bluetooth cũng là một đường chuyển. Không chặn vì ý chung vẫn đúng như trang Google mô tả.
3. Câu 7: thống nhất chỗ ngắt giữa `kich-ban.md` (sau "Muốn thử") và `say` (sau "trở lên:").
4. `kich-ban.md` ghi câu 3 bắt đầu khoảng giây 10; ước theo khe là khoảng giây 11,8. Ghi lại số sau khi có giọng.
5. `script.py` beat `khong_4g`: cut q_anh còn `at='không dùng'`, nhưng lời câu 6 không còn chữ "không dùng", nên máy chia đôi câu thay vì bám chữ. Đổi thành `at='cũng không'` (ghi thêm ở `doi-chieu-truoc.md`).

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

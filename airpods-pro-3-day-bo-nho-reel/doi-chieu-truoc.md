# Đối chiếu kế hoạch hình trước khi tạo clip (airpods-pro-3-day-bo-nho-reel), VÒNG 2

Mã kế hoạch: 4e34f7cf84

Vòng 2, 30/12/2026. Người duyệt không viết kế hoạch này, không ghi vòng 1, đọc trong bối cảnh mới.
Đã đọc: `doi-chieu-truoc.md` vòng 1 (mã 04a3d2e0ee, SỬA) và kiểm từng lỗi; `video-ngan` mục 0b, 0c (luật 1 đến 9), 2, 3, 4 và `references/dung-hinh.md` mục 4C; `prompt-video-chi-tiet`; `de-tai.md` (điều kiện 1 đến 11); `script.py` (mã kịch bản b1a8bb513e, `duyet.md` vòng 2 ĐẠT); `tai-nguyen.json` (prompt đầy đủ g_may, g_dev, g_kho; `video.tu/den` từng khóa; `phu` v_nguon, v_gb); `doc/canh/airpods_bo_nho.py` (giống hệt bản trong thư mục reel, đã `diff`); `doc/phu_hinh.py` (`khung`, `canh_chu`); `dung_anh.py`; `doc/player.html` (vị trí chữ to y 376, nhãn y 990, phụ đề đáy cách 430); `doi-chieu-truoc-bang.md` (mã 4e34f7cf84); `giao-may.md`.
Khe ước lấy từ `check.visuals()` (0,296 giây mỗi tiếng, tổng khoảng 49,4 giây). **Chưa xem clip thật** (chưa tạo). Đã dựng thử bằng `mockup.py` khung ap_so_dai (4,0 s), ap_so_lon (1,8 s), ap_vong_tai (4,5 s), ap_buoc_bt (5,3 s) và thẻ `canh_chu` của v_nguon, v_gb (3,0 s), chồng vùng chữ to (y 376–462) và vùng phụ đề hai dòng (y 1329–1490) lên để kiểm đè chữ.

## Kiểm lỗi vòng 1
1. a_hop2 lặp a_hop0: ĐÃ SỬA. a_hop0 nay là tay găng nhấc rất chậm một thùng đi (khớp "máy xóa rất chậm"), a_hop2 là băng chuyền đưa thùng tới, không tay, không người (khớp "kết nối lại là lặp lại"). Khác hành động, khác vật chính.
2. s_so sai số: ĐÃ SỬA. Dựng thử thấy "tai nghe đang chạy 9.1.47.0" rồi "danh sách Apple đưa lên mạng ghi" 91.3431000029700000 ("91." đỏ), ngoặc "16 chữ số" đúng dưới phần sau; thêm s_lon "91 > 9 (9.1.47.0)", "lớn hơn bản đang chạy", "iPhone tưởng có bản mới". Đúng N1.
3. v_gb thiếu nguồn: ĐÃ SỬA. Nền v_gb chuyển sang g_kho từ 5,0, `cham` 1,4: cần (3,44 + 0,4) / 1,4 ≈ 2,75 giây, tới khoảng 7,75, trước mốc a_hop2 7,8. Nền v_nguon g_dev từ 3,3, `cham` 1,1: cần (4,73 + 0,4) / 1,1 ≈ 4,66, tới khoảng 7,96, trước mốc a_tang 8,1.
4. s_bt thiếu bước: ĐÃ SỬA, bốn bước Cài đặt → Bluetooth → Chữ i cạnh tên tai nghe → Quên thiết bị này, khác màu s_duong (nền xanh than, viền hổ phách).
5. v_nguon0 chữ và nền: ĐÃ SỬA, chữ "lỗi ở danh sách cập nhật" / "tai nghe Apple đưa lên mạng" / "Apple: chưa lên tiếng"; prompt g_dev ghi "There is NO phone and NO earbud case anywhere on this desk or in this clip" và lặp lại ở đoạn 3,3–8,1.
6. Head 'Tải mãi không xóa', nhãn 137 GB, PURPOSE g_kho: ĐÃ SỬA ("Xóa [[không kịp]]", "Dữ liệu hệ thống tăng vọt", PURPOSE "máy xóa bản sao rất chậm").
Gợi ý vòng 1 đã làm: g_may tả chuyển động nối giữa các đoạn ("every change of position is a visible smooth camera move in the same room"); ap_vong_tai mây chỉ tải một lần, từ vòng 2 điện thoại tự "chép lại"; nền v_gb không còn điện thoại thanh đỏ; s_bt khác màu s_duong; a_day đẩy gần tới khi màn hình chiếm gần hết khung.

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_mo | Câu 1: "Chào các bạn, dùng" | g_may 0–1,6: tay Nhi cầm điện thoại sáng, thanh dung lượng đỏ gần đầy, hộp tai nghe trắng trơn mở nắp ngay bên cạnh | ĐẠT | Đúng điều kiện 7, có chuyển động từ khung 0, màn hình sáng không chữ số, không logo. Khe ước 1,28, nguồn 1,6 |
| o_hero | Câu 1: "AirPods Pro ba" | Ảnh Newsroom Apple-AirPods-Pro-3-hero-250909 trên nền tự vẽ (`dung_anh.py`) | ĐẠT | Ảnh chính thức đúng lúc đọc tên (điều kiện 8); dùng 1 lần |
| a_day | Câu 1: "mà iPhone đầy bộ nhớ?" | g_may 1,6–3,5: đẩy gần từ góc thấp tới khi màn hình chiếm gần hết khung, thanh đỏ dâng gần kín | ĐẠT | Đúng "đầy bộ nhớ"; liền đoạn nguồn với a_mo, o_hero xen giữa nên không nhảy cóc |
| a_dev | Câu 2: "Theo một nhà phát triển" | g_dev 0–1,5: qua vai người không lộ mặt, cuộn dòng nhật ký trên máy tính ban đêm | ĐẠT | Đúng chủ thể, không mặt, không tên; màn hình sáng, dòng mờ không đọc được |
| a_log | Câu 2: "phân tích trên diễn đàn Apple," | g_dev 1,5–3,3: cận màn hình, dòng tô đỏ, đầu ngón tay chỉ | ĐẠT | Đúng "phân tích"; liền a_dev (1,5) |
| v_nguon0 | Câu 2: "lỗi ở danh sách cập nhật tai nghe" | Thẻ `canh_chu`: "Theo một nhà phát triển", "trên diễn đàn của Apple", "lỗi ở danh sách cập nhật"; nền g_dev 3,3 trở đi (bàn đêm, cốc, sổ, đèn), không điện thoại, không hộp tai nghe | ĐẠT | Chữ khớp lời; nền không có vật có thể bị hiểu là sản phẩm Apple |
| v_nguon1 | Câu 2: "Apple đưa lên mạng;" | Thêm dòng "tai nghe Apple đưa lên mạng" | ĐẠT | Khớp lời |
| v_nguon2 | Câu 2: "Apple chưa lên tiếng." | Thêm dòng "Apple: chưa lên tiếng" | ĐẠT | Khớp lời, đúng N5 (kiểm lại 30/12/2026) |
| s_so | Câu 3: "Số phiên bản tai nghe bị ghi sai, có đoạn dài mười sáu chữ số," | Code ap_so_dai (4,8 s, khe ước 4,44): 9.1.47.0 rồi 91.3431000029700000, phần sau nhấp nháy, ngoặc "16 chữ số" | ĐẠT | Đúng N1, đúng điều kiện 4; dòng thứ hai hiện ở 1,7 s, "16 chữ số" ở 3,1 s, khớp nhịp đọc ước. Chữ từ y 600 đến 1104: không đụng chữ to, không đụng phụ đề |
| s_lon | Câu 3: "lớn hơn bản đang chạy," | Code ap_so_lon (2,0 s, khe 1,48): 91 > 9 (9.1.47.0), "lớn hơn bản đang chạy", "iPhone tưởng có bản mới" | ĐẠT | Đúng phép so; chữ y 620–1180 |
| a_tai | Câu 3: "nên iPhone tưởng luôn có bản mới." | g_may 3,5–5,6: Nhi đặt máy nằm, máy quay lên cao, vòng tải xanh đầy rồi về không, chạy lại | ĐẠT | Đúng "tưởng luôn có bản mới" |
| a_deo | Câu 4: "Mỗi lần kết nối," | g_may 5,6–7,1: cận tai, ngón tay đeo tai nghe trắng trơn | ĐẠT | Đúng "kết nối"; câu 4 không gọi tên hãng (điều kiện 8); liền a_tai |
| s_vong | Câu 4: "iPhone tạo bảy, tám bản sao, mỗi bản 18 MB; tai nghe từ chối," | Code ap_vong_tai (4,8 s, khe 4,29): mây "tải 1 lần", điện thoại "chép lại", mũi tên sang tai nghe, X "từ chối", khối "18 MB" chồng tới 8, "bản sao thứ 8" | ĐẠT | Đúng N1, N2 và điều kiện 10; khối 18 MB y 913–1235, phụ đề từ y 1329: không đè |
| a_hop0 | Câu 4: "máy xóa rất chậm, ngừng hẳn khi đang kết nối." | g_kho 0–3,1: tay găng nhấc rất chậm một thùng khỏi đỉnh đống lớn, đống gần như nguyên | ĐẠT | Đúng "xóa rất chậm"; khe 3,07, nguồn 3,1 |
| a_hop1 | Câu 5: "Trên máy nhà phát triển đó," | g_kho 3,1–5,0: lùi và ngước dọc cột thùng gần trần, không tay | ĐẠT | Đúng ý "rất nhiều"; liền a_hop0 và liền nền v_gb (5,0) |
| v_gb0 | Câu 5: "Dữ liệu hệ thống" | Thẻ `canh_chu`: "Máy của nhà phát triển đó", "Dữ liệu hệ thống"; nền g_kho 5,0 trở đi (cột thùng giữ gần yên), chậm 1,4 | ĐẠT | Nói rõ một máy (điều kiện 3); nền đủ giây (mục Kiểm lỗi 3) |
| v_gb1 | Câu 5: "lên tới 137 GB" | Thêm "lên tới", "137 GB" (110 px, hổ phách) | ĐẠT | Khớp lời, mức T |
| v_gb2 | Câu 5: "sau bốn tuần." | Thêm "sau 4 tuần" | ĐẠT | Khớp lời |
| o_tap | Câu 6: "Không phải máy" | Ảnh Newsroom lifestyle-01 (người đeo khi tập luyện, alt text Apple đã đọc) | ĐẠT | Ý "nhiều người vẫn dùng bình thường"; ảnh chính thức, dùng 1 lần |
| o_tau | Câu 6: "nào cũng bị;" | Ảnh Newsroom lifestyle-02 (người đeo trên tàu, alt text Apple: "while commuting on a train") | ĐẠT | Đúng nội dung khai; dùng 1 lần |
| s_duong | Câu 6: "xem Cài đặt, Cài đặt chung, Dung lượng iPhone, Dữ liệu hệ thống." | `so_do_buoc` nền sáng (4,4 s, khe 3,85): 4 hộp đánh số sáng lần lượt (khoảng 0,9 s một bước) | ĐẠT | Đúng đường dẫn N2, N3; không chép giao diện iOS (điều kiện 9) |
| a_tang | Câu 7: "Nếu mục này tăng nhanh," | g_dev 8,1–10: màn hình máy tính ban đêm, biểu đồ cột tăng nhanh, cột cuối đỏ, không chữ số | ĐẠT | Đúng "tăng nhanh"; cùng máy tính với a_dev, a_log nhưng nội dung màn hình khác và cách khoảng 30 giây: không lặp |
| s_bt | Câu 7: "tạm vào Cài đặt, Bluetooth, bấm chữ i cạnh tên tai nghe, chọn Quên thiết bị này;" | Code ap_buoc_bt (5,6 s, khe 5,03): tiêu đề "Nếu mục này tăng nhanh", 4 hộp tối viền hổ phách sáng ở 0,5 / 1,1 / 1,7 / 3,6 s | ĐẠT | Đúng N4; mốc khớp nhịp đọc ước. Tiêu đề ở y 470 không đè gì vì thẻ cuối không có chữ to |
| a_hop2 | Câu 7: "kết nối lại là lặp lại." | g_kho 7,8–10: băng chuyền con lăn đưa từng thùng giống hệt rơi lên đống, không tay, không người | ĐẠT | Đúng "lặp lại"; khác hẳn a_hop0 |
| a_chao | Câu 8: "Hẹn gặp lại các bạn nhé." | g_may 7,1–10: Nhi tựa ghế cạnh cửa sổ, đeo tai nghe, nhắm mắt nghe nhạc, ba phần tư lưng | ĐẠT | Hình kết thư thái; không lộ mặt; nguồn 2,9 cho khe 1,78 cộng 1,2 giây đuôi thẻ cuối |

Danh sách mọi hình theo nội dung (kiểm lặp, theo thứ tự chiếu): (1) tay cầm điện thoại thanh đỏ + hộp tai nghe mở, ban ngày [a_mo]; (2) ảnh Apple hộp và hai tai [o_hero]; (3) cận màn hình thanh đỏ [a_day, nối tiếp cú máy của 1]; (4) qua vai người trước máy tính ban đêm [a_dev]; (5) cận dòng đỏ trên máy tính [a_log]; (6) thẻ chữ nguồn trên nền bàn đêm [v_nguon0–2, một thẻ hiện thêm dòng]; (7) sơ đồ hai số phiên bản [s_so]; (8) sơ đồ 91 > 9 [s_lon]; (9) điện thoại nằm phẳng, vòng tải [a_tai]; (10) tai, đeo tai nghe [a_deo]; (11) sơ đồ vòng chép bản sao [s_vong]; (12) tay găng nhấc một thùng đi [a_hop0]; (13) cột thùng gần trần [a_hop1]; (14) thẻ số 137 GB trên nền cột thùng [v_gb0–2]; (15) ảnh Apple người tập [o_tap]; (16) ảnh Apple người trên tàu [o_tau]; (17) sơ đồ bước nền sáng [s_duong]; (18) biểu đồ cột tăng trên máy tính [a_tang]; (19) sơ đồ bước nền tối [s_bt]; (20) băng chuyền thùng [a_hop2]; (21) Nhi tựa ghế nghe nhạc [a_chao].
Ảnh Newsroom Apple: 3 ảnh khác nhau, **mỗi ảnh dùng 1 lần** (o_hero câu 1, o_tap và o_tau câu 6). Điện thoại thanh đỏ: **2 khóa** (a_mo, a_day), là một cú máy liền bị ảnh Apple xen giữa, chỉ trong 3,8 giây đầu; không xuất hiện lại (nền v_gb vòng 1 là lần thứ ba, nay đã chuyển sang cột thùng). Thùng giấy: 4 cảnh khác hành động (nhấc đi, ngước cột, nền thẻ, băng chuyền). Máy tính ban đêm: 3 khóa khác nội dung màn hình (dòng nhật ký, dòng đỏ, biểu đồ cột). Không hai khóa cắt chồng cùng đoạn nguồn (`check.py` kiểm, 0 lưu ý). 21 nội dung khác nhau, trên 15.

Quy định chung đã kiểm cho 3 prompt Gemini: đủ PURPOSE, SCENE, SUBJECT AND ACTION, SEGMENTS (mốc trùng tu/den từng khóa: g_may 0/1,6/3,5/5,6/7,1/10; g_dev 0/1,5/3,3/8,1/10; g_kho 0/3,1/5,0/7,8/10), CAMERA, LIGHT AND COLOR, STYLE photorealistic live-action (không 3D, CGI, hoạt hình), khối tay năm ngón, da, vải; BRANDS và MUST NOT APPEAR cấm logo (nói riêng logo quả táo) trên điện thoại, hộp, tai nghe, máy tính, cốc, băng chuyền, thùng; cấm chữ giả, chữ số đọc được, chữ Trung, watermark, ngón thừa, người thừa; màn hình đang dùng sáng và có nội dung (thanh đỏ, vòng tải, dòng nhật ký mờ, biểu đồ cột), chữ số chèn khi dựng; không chép giao diện app thật (chỉ thanh màu, vòng tròn, dòng mờ, cột); Nhi ít lộ mặt, người g_dev không bao giờ lộ mặt; không đính ảnh tham chiếu. Cảnh code: điện thoại và tai nghe chỉ là nét đơn giản, không dáng sản phẩm hãng nào, không logo.

## Chữ to, nhãn, phụ đề có đè chữ không
- s_so, s_lon, s_vong, s_duong: không dòng tiêu đề riêng, chữ từ y 600 trở xuống, đáy cao nhất y 1235: không đụng chữ to (y 376 đến khoảng 462, một dòng) và phụ đề (từ y 1329). Đã dựng thử và xem.
- s_bt: có tiêu đề ở y 470 nhưng nằm ở thẻ cuối, không có chữ to: không đè.
- v_nguon, v_gb (`canh_chu`): chữ trong thẻ từ y 690 đến khoảng 1066 (v_nguon) và 1130 (v_gb): không đè chữ to hay phụ đề. Riêng **khung tối của thẻ bắt đầu ở y 410**, nên chữ to "Lỗi ở [[danh sách]]" và "Lên tới [[137 GB]]" nằm vắt qua mép trên của thẻ (dựng thử thấy rõ). Không phải chữ đè chữ, đây là cách `phu_hinh.khung` dựng chung cho mọi reel: không chặn (gợi ý 2).
- Nhãn "Dữ liệu hệ thống tăng vọt" (`player.html` `.rllabel` top 990, nền trắng) hiện suốt beat 1: phủ dải giữa khung (khoảng y 990–1060) trên a_mo, o_hero, a_day. Có thể che thanh đỏ trên màn hình (a_mo) hoặc che hộp tai nghe trong ảnh Apple (o_hero, ảnh đặt tâm y 860). Chưa xem được hình thật: máy local phải kiểm ở `preview.py` (mục cuối).

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| g_may.mp4 | 10,0 (a_mo 0–1,6; a_day 1,6–3,5; a_tai 3,5–5,6; a_deo 5,6–7,1; a_chao 7,1–10) | 0 | ĐẠT. Khe ước cộng lại 9,16 giây (gồm 1,2 giây đuôi thẻ cuối), phần còn lại là 0,3 giây chồng mờ ở các chỗ đổi sang nguồn khác. Không còn lề (xem gợi ý 1) |
| g_dev.mp4 | 10,0 (a_dev 0–1,5; a_log 1,5–3,3; nền v_nguon 3,3–7,96; a_tang 8,1–10) | khoảng 0,14 (7,96–8,1, đoạn lướt bàn dưới thẻ) | ĐẠT |
| g_kho.mp4 | 10,0 (a_hop0 0–3,1; a_hop1 3,1–5,0; nền v_gb 5,0–7,75; a_hop2 7,8–10) | khoảng 0,05 | ĐẠT |

Không đoạn nguồn nào ngắn hơn khe ước (`check.py` "đoạn nguồn phủ khe": 0 lưu ý; v_gb1 khai 1,2 với khe 1,25 nhưng tu/den của thẻ `phu` do `phu_hinh.py` ghi lại theo khe thật). Cảnh code dài hơn khe ước 8 đến 35%. Tổng 3 video Gemini Pro 10 giây, 0 credit Flow dự kiến; 3 ảnh Apple; 5 cảnh code (vượt gợi ý 1–2 nhưng `de-tai.md` bắt buộc ở điều kiện 4, 9, 10: chấp nhận).

## Điều kiện hình của de-tai.md
- Điều kiện 4: ĐẠT, s_so là code (ap_so_dai), 16 chữ số nhấp nháy, nhãn "16 chữ số"; lời đọc không đọc nguyên số (không thuộc prompt AI, kiểm trên mã cảnh).
- Điều kiện 7: ĐẠT, prompt g_may (a_mo, a_day): "holds the LIT phone upright toward the camera", "nearly full red storage bar", "NO letters, NO digits, NO labels, NO app interface (the label 'Dữ liệu hệ thống tăng vọt' is added in the edit; AI draws no letters or numbers)", "RIGHT BESIDE the phone ... the plain white earbud case sits with its lid OPEN ... from the very first frame", "NO apple logo or any apple-shaped mark ... on the phone, the earbud case, the earbuds"; g_dev và g_kho cũng cấm logo quả táo.
- Điều kiện 8: ĐẠT, câu duy nhất gọi tên "AirPods Pro 3" là câu 1, cut o_hero `at='AirPods'`; tai nghe AI ở a_mo hiện trước chữ "AirPods" (điều kiện 7 bắt buộc), a_deo (câu 4), a_chao (câu 8) không gọi tên; prompt g_may ghi "generic, NO logo, NO apple logo, NO text" cho hộp và tai nghe; prompt g_dev ghi "NO phone and NO earbud case anywhere" vì thẻ v_nguon có chữ "Apple".
- Điều kiện 9: ĐẠT, s_duong (`so_do_buoc`) và s_bt (ap_buoc_bt) chỉ là hộp bo góc đánh số và chữ đường dẫn tiếng Việt lớn, không bố cục, biểu tượng, phông iOS; chữ i vẽ trong vòng tròn đơn giản (không thuộc prompt AI, kiểm trên mã cảnh).
- Điều kiện 10: ĐẠT, ap_vong_tai có mây tải xuống điện thoại, tai nghe bật lại dấu X, mỗi vòng thêm một khối "18 MB"; prompt g_kho ghi "identical plain brown corrugated cardboard boxes, closed, with NO printed text, NO labels, NO stickers, NO barcodes, NO logos", băng chuyền "NO text, NO labels, NO logos"; một ẩn dụ duy nhất (PURPOSE ghi "hình so sánh DUY NHẤT xuyên bài").
- Điều kiện 11: ĐẠT (KHÔNG thuộc chữ prompt, là việc lập kế hoạch): 25 khóa, 21 nội dung khác nhau, mỗi câu có cảnh khớp lời; 3 clip Gemini 10 giây, mỗi clip dùng đủ 10 giây (bảng trên).

## Gợi ý (không chặn)
1. **Không còn lề giây ở g_may.** Khe ước tính bằng 0,296 giây mỗi tiếng (49,4 giây cả bài) trong khi `check.py` ước theo số từ khoảng 54 giây. Nếu giọng thật dài hơn khoảng 9%, mỗi đoạn g_may thiếu 0,1 đến 0,25 giây (đứng khung cuối dưới chỗ chồng mờ). Sau khi thu giọng, chạy `kiem_chuyen_dong.py` (và `--xep-lien`) trước khi dựng. Cách gỡ không tốn credit, theo thứ tự: tăng `cham` của v_nguon (1,1 lên khoảng 1,5) và v_gb (1,4 lên khoảng 2,0) để trả giây cho g_dev, g_kho; với g_may thì xếp lại tu/den theo khe thật, phần thiếu dồn về a_chao (cảnh gần đứng yên, ít lộ đứng hình nhất); không thu lại giọng, không tạo lại clip khi chưa báo chủ.
2. Mép trên khung thẻ `canh_chu` (y 410) nằm sau chữ to: nếu muốn gọn, cho `phu_hinh.khung` nhận `y0` từ `tham_so` (ví dụ 500) cho reel này; sửa tệp dùng chung nên hỏi trước.
3. Tiêu đề s_bt "Nếu mục này tăng nhanh": đứng riêng trên hình thì "mục này" không rõ; "Nếu Dữ liệu hệ thống tăng nhanh" rõ hơn khi tắt tiếng (đổi tham số cảnh code, không đổi mã kịch bản).
4. Ba cảnh code s_so, s_lon, s_vong cùng nền xanh than `_ap_nen` gần nhau (câu 3, 4): khác nội dung nên không lặp, nhưng s_vong có thể đổi tông nền một chút để người xem thấy đã sang ý mới.
5. a_tai (2,1 giây) đòi vòng tải đầy rồi về không: Gemini có thể không vẽ kịp một vòng; nếu clip chỉ cho vòng chạy một chiều thì vẫn khớp "tưởng có bản mới", chấp nhận, không tạo lại.

## Máy local phải kiểm khi tạo clip và dựng
- g_may giây 0–1,6: thấy cùng lúc điện thoại sáng thanh đỏ và hộp tai nghe trắng mở nắp, không logo quả táo, không chữ số trên màn hình; các chỗ chuyển 3,5 / 5,6 / 7,1 là máy quay di chuyển liền trong cùng phòng, không vật biến hình; Nhi không lộ mặt rõ.
- g_dev: không có điện thoại hay hộp tai nghe ở bất kỳ giây nào; người không lộ mặt; logo trên nắp máy tính không có; dòng nhật ký không đọc được.
- g_kho: thùng và băng chuyền không chữ, không nhãn; đoạn 0–3,1 tay nhấc thùng ĐI (không đặt thêm), đoạn 7,8–10 không có tay.
- Mỗi clip: cắt logo ngôi sao Gemini (x 0,07–0,93, y 0–0,86), đo rớt khung `lam_muot_clip.py --do`; mỗi prompt tạo đúng một lần, trượt thì báo, không tự tạo lại.
- `preview.py`: xem nhãn "Dữ liệu hệ thống tăng vọt" (y 990) có che thanh đỏ ở a_mo hay che hộp tai nghe trong ảnh o_hero không; nếu che o_hero, dời ảnh lên bằng `TAM_RIENG = {'o_hero': 760}` trong `dung_anh.py` (không đổi mã kịch bản).
- Sau khi thu giọng: đo mốc "AirPods" (o_hero phải hiện đúng lúc đọc tên), chạy `kiem_chuyen_dong.py`, dựng lại cảnh code với `giay` không ngắn hơn khe thật cộng 0,3 giây (s_so đang chỉ hơn khe ước 0,36 giây).
- Ảnh Newsroom: mở gói tải, đọc thông báo pháp lý; o_tau phải đúng ảnh người trên tàu.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

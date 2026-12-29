# Đối chiếu kế hoạch hình trước khi tạo clip (cham-gui-anh-android-reel), VÒNG 2

Mã kế hoạch: b1df735fe2

Vòng 2, 29/12/2026. Đã đọc: `doi-chieu-truoc.md` vòng 1; SKILL video-ngan mục 0c (luật 1 đến 9); `references/quy-dinh-ai-hinh-video.md`; `de-tai.md` (mục Điều kiện); `script.py` (SAY, SHOW, cut, `at=`); `tai-nguyen.json` (prompt đầy đủ bốn clip Gemini c_cham, c_thu, c_the, c_quan, `video.tu/den`, toàn bộ `phu`, hai cảnh code); `doc/canh/cham_gui_anh.py` (đã dựng `cg_noi` ở giây 0,8, 1,6, 2,2, 3,0, 4,5 và `cg_caidat` ở 0,5, 1,5, 2,5 bằng `mockup.py` và xem ảnh); `doi-chieu-truoc-bang.md` (vừa chạy `khop_hinh.py --ke-hoach`, mã b1df735fe2); kết quả `check.py`.
Cột "Khe ước / nguồn" lấy từ `check.visuals()` (khe ước trước giọng, tạm) và `video.tu/den` hoặc độ dài cảnh code.

## Lỗi và ghi chú vòng 1: đã sửa chưa

1. **Lỗi 1, s_noi lệch lời (câu 5) và điều kiện 8: ĐÃ SỬA phần chặn.** Người viết bỏ q_gan, cho s_noi phủ cả câu 5 (khe ước 5,0 giây, cảnh code 5,0 giây), sửa `cg_noi`: vòng sóng và chữ "Bluetooth: tìm máy ở gần" từ 0,1 giây, đường "Wi-Fi cục bộ, nối thẳng hai máy" từ 1,3 giây, nhãn "không cần dữ liệu di động" từ 2,4 giây (đã đổi chữ "không dùng" thành "không cần"). Cả ba phần nay đều lên hình trong câu 5, đúng thứ tự lời. Còn lại: mốc chuyển sang Wi-Fi sớm hơn lời khoảng 1,3 giây (ghi chú 1), không chặn vì đây là cảnh code, không tốn lượt Gemini, chỉnh được bất cứ lúc nào và còn kiểm lại ở `khop-hinh.md` sau khi có giọng.
2. Ghi chú 1 (chia lại c_thu khi câu 7 dài thêm): đã xử lý theo cách khác, thêm thẻ chữ `v_and` (nền c_quan 0 đến 2,4) cho vế "hai máy cần Android 17 trở lên". Hệ quả mới ở b_mokhoa: ghi chú 2.
3. Ghi chú 2 (khe tạm, khớp lại tu/den sau giọng): chưa làm được, đúng thứ tự (sau giọng).
4. Ghi chú 3 (`cg_caidat` bật công tắc sớm): đã dời từ 0,35 lên 0,6, 1,3, 2,0 giây; vẫn sớm hơn tên được đọc khoảng 0,7 đến 1 giây (ghi chú 3).
5. Ghi chú 4: c_thu đã thêm "the lock screen is only a plain soft color with NO clock, NO digits, NO text" (đã sửa). Prompt c_quan chưa thêm "no icons of real apps" (vẫn là ghi chú, MUST NOT APPEAR đã cấm logo thương hiệu thật).
6. Ghi chú 5 (`v_chot0` nên vào ở "thay cho"): chưa đổi, vẫn ở "còn tấm ảnh"; không chặn.
7. Ghi chú 6 (`cg_noi` màn hình đen lúc đầu): vẫn đen 0 đến 1,3 giây rồi sáng dần; chấp nhận cho sơ đồ.

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Khe ước / nguồn (giây) | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|---|
| b_dua | Câu 1: "Chào các bạn, chạm" | 0,89 / 1,6 | c_cham 0–1,6: nhìn từ trên, hai tay đưa hai điện thoại trơn lại gần, màn hình ngửa, đang sáng | ĐẠT | Giây 0 có chuyển động, đúng việc câu 1 nói; máy không logo, không tên hãng; chữ "Ảnh đi đường nào?" do engine |
| b_sang | Câu 1: "chạm hai máy Android vào nhau là" | 2,07 / 2,0 | c_cham 1,6–3,6: mép trên hai máy chồng lên nhau, ánh sáng chạy quanh viền hai màn hình | ĐẠT | Đúng "chạm vào nhau" |
| b_anh | Câu 1: "ảnh bay sang, vậy tấm ảnh đi" | 2,07 / 3,0 | c_cham 3,6–6,6: tấm ảnh bữa cơm (không mặt, không chữ) trượt từ máy gửi sang, hiện đầy màn hình máy nhận | ĐẠT | Đúng "ảnh bay sang" |
| b_quay | Câu 1: "đường nào?" | 0,59 / 1,4 | c_cham 6,6–8,0: cận máy nhận trên tay, tấm ảnh đầy màn hình | ĐẠT | Kết câu hỏi bằng tấm ảnh đã sang |
| t_the | Câu 2: "Cú chạm dùng NFC, mà" | 1,55 / 2,6 | c_the 0–2,6: tay đặt thẻ trơn xanh mòng két lên đầu đọc trơn, đèn xanh nháy | ĐẠT | Kiểu chạm NFC quen thuộc; thẻ, đầu đọc không logo, không chữ, không biểu tượng không tiếp xúc |
| t_mep | Câu 2: "theo NFC Forum," | 0,93 / 2,0 | c_cham 8,0–10: cận chậm dọc mép trên một điện thoại, chỗ hai máy chạm | ĐẠT | Đúng chỗ ăng-ten NFC (N1); không biểu tượng NFC |
| v_nfc0 | Câu 2: "chuẩn NFC loại A và B" | 1,86 / 2,0 | Thẻ chữ "Theo NFC Forum" + "chuẩn NFC loại A và B"; nền c_the 2,6–4,6 (điện thoại trơn trên quầy, màn hình xanh dịu) | ĐẠT | Chữ khớp lời và N4, đúng chủ thể (điều kiện 2) |
| v_nfc1 | Câu 2: "chỉ chạy 106 kilobit mỗi giây." | 1,86 / 3,0 | Thêm "106 kilobit" + "mỗi giây"; nền c_the 4,6–7,6 | ĐẠT | Số khớp lời, vẽ bằng code |
| v_5phut0 | Câu 3: "Tính nhẩm, một tấm ảnh 4 MB đi qua NFC" | 3,17 / 3,2 | Thẻ chữ "Tính nhẩm" + "một ảnh 4 MB" + "đi qua NFC"; nền c_the 7,6–9,2 chiếu chậm 2 lần | ĐẠT | Chữ khớp lời, có "Tính nhẩm" (điều kiện 2) |
| v_5phut1 | Câu 3: "mất khoảng năm phút." | 1,27 / 1,6 | Thêm "khoảng 5 phút"; nền c_the 9,2–10 chiếu chậm | ĐẠT | "Tính nhẩm" và "khoảng 5 phút" cùng một thẻ |
| s_caidat | Câu 4: "Vì vậy Google đòi bật cả Bluetooth, Wi-Fi và NFC." | 2,96 / 4,0 (code) | `cg_caidat`: khung "Kết nối", ba dòng chữ thường Bluetooth, Wi-Fi, NFC, công tắc chung bật ở 0,6, 1,3, 2,0 giây; "bật cả ba" từ 2,7 | ĐẠT | Đúng ba thứ N2 đòi; không chữ B lồng, không chữ N, không Quick Share, không chép cài đặt thật (đã xem ảnh giây 2,5). Công tắc còn sớm hơn tên được đọc (ghi chú 3) |
| s_noi | Câu 5: cả câu "Theo Google, Bluetooth chỉ để tìm máy ở gần, còn ảnh đi thẳng qua Wi-Fi cục bộ." | 5,03 / 5,0 (code) | `cg_noi`: 0,1–1,35 vòng sóng và chữ "Bluetooth: tìm máy ở gần"; từ 1,3 đường xanh nối thẳng hai máy, chấm vàng chạy dọc, chữ "Wi-Fi cục bộ / nối thẳng hai máy"; từ 2,4 nhãn "không cần dữ liệu di động"; không cột sóng, không bộ phát | ĐẠT | Đúng hai bước của câu, đúng thứ tự, nhãn đúng N3 (đã xem ảnh giây 0,8, 2,2, 3,0). Mốc Wi-Fi sớm hơn vế "còn ảnh" (khoảng giây 2,7 của câu) chừng 1,3 giây (ghi chú 1) |
| q_cham | Câu 6: "Hai máy không cần chung mạng Wi-Fi," | 2,07 / 2,4 | c_quan 2,4–4,8: Nhi và Khoa mỗi người cầm một máy, chạm mép trên vào nhau | ĐẠT | Hai người gửi ảnh tại chỗ, đúng tình huống; nhân vật hợp vì câu nói về người dùng (điều kiện 10) |
| q_anh | Câu 6: "cũng không cần dữ liệu di động." | 2,07 / 1,8 | c_quan 4,8–6,6: tấm ảnh hiện trên máy Khoa, Khoa mỉm cười | ĐẠT | Ảnh đã sang dù hai người ngồi quán; head "Không cần 4G" do engine. `at='không dùng'` không còn trong lời, máy đang chia đôi câu (ghi chú 4) |
| v_and | Câu 7: "Muốn thử, hai máy cần Android 17 trở lên:" | 2,79 / 3,0 | Thẻ chữ "Muốn thử" + "hai máy cần" + "Android 17" + "trở lên"; nền c_quan 0–2,4 chiếu chậm 1,25 lần (Nhi, Khoa ngồi bàn, hai máy sáng trước mặt) | ĐẠT | Chữ khớp lời và N2; số "17" vẽ bằng code (điều kiện 10) |
| b_mokhoa | Câu 7: "mở khóa," | 0,62 / 2,4 | c_thu 0–2,4: ngón cái bấm nút cạnh rồi vuốt lên, màn hình khóa chỉ một màu trơn, không đồng hồ, rồi màn hình chủ sáng | ĐẠT | Đúng bước 1 (N1). Khe ước chỉ 0,62 giây nên chỉ thấy phần đầu động tác (ghi chú 2) |
| b_mep | Câu 7: "ngửa màn hình, chạm mép trên," | 1,86 / 2,4 | c_thu 2,4–4,8: hai máy cầm phẳng, màn hình ngửa, mép trên trượt chồng lên nhau | ĐẠT | Đúng bước 2, 3 |
| b_giu | Câu 7: "giữ tới khi máy sáng." | 1,55 / 2,6 | c_thu 4,8–7,4: tay giữ yên, ánh sáng chạy quanh viền hai màn hình | ĐẠT | Đúng bước 4 ("Keep phones together until they glow") |
| b_ban | Câu 8: "Cú chạm thay cho bước tìm và ghép đôi máy," | 2,96 / 2,6 | c_thu 7,4–10: hai máy nằm cạnh nhau trên bàn, cùng một tấm ảnh | ĐẠT | Kết quả của cú chạm; nguồn ngắn hơn khe ước 0,4 giây (khớp lại sau giọng) |
| v_chot0 | Câu 8: "còn tấm ảnh đi qua Wi-Fi" | 1,78 / 1,6 | Thẻ chữ "Tóm lại" + "cú chạm = khỏi tìm, ghép đôi máy"; nền c_quan 6,6–7,3 chiếu chậm 2,2 lần | ĐẠT | Chữ khớp câu 8; vào sau vế đầu (ghi chú vòng 1 số 5) |
| v_chot1 | Câu 8: "nối thẳng hai máy." | 1,18 / 2,4 | Thêm "tấm ảnh = Wi-Fi nối thẳng hai máy"; nền c_quan 7,3–8,4 | ĐẠT | Chữ khớp lời |
| q_chao | Chào: "Hẹn gặp lại các bạn nhé." | 1,78 / 1,6 | c_quan 8,4–10: hai người mỉm cười, Nhi cất máy vào túi, Khoa cầm ly cà phê | ĐẠT | Kết tự nhiên |

Quy định chung đã kiểm cho bốn prompt Gemini (c_cham, c_thu, c_the, c_quan): đủ sáu ý (PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE) và MUST NOT APPEAR; đều ghi "photorealistic live-action ... NOT 3D, NOT CGI, NOT animation"; máy "NO logo, NO brand name, NO brand mark"; cấm "readable letters or digits", chữ Trung Quốc, watermark, ngón tay thừa; màn hình đang dùng đều "LIT" và tả nội dung (ảnh bữa cơm, màn hình chủ ô màu trơn, hình nền xanh dịu); không cấm dáng máy thật (đúng luật 8); không nhãn "minh họa". SEGMENTS khớp đúng tu/den: c_cham 0–1,6 / 1,6–3,6 / 3,6–6,6 / 6,6–8,0 / 8,0–10 (b_dua, b_sang, b_anh, b_quay, t_mep); c_thu 0–2,4 / 2,4–4,8 / 4,8–7,4 / 7,4–10 (b_mokhoa, b_mep, b_giu, b_ban); c_the 0–2,6 / 2,6–7,6 / 7,6–10 (t_the, nền v_nfc, nền v_5phut); c_quan 0–2,4 / 2,4–4,8 / 4,8–6,6 / 6,6–8,4 / 8,4–10 (nền v_and, q_cham, q_anh, nền v_chot, q_chao). Nhi, Khoa chỉ ở c_quan, có ảnh tham chiếu 10-nhi.png, 5-khoa.png, bộ đồ riêng reel, không nói "same outfit", cấm môi mấp máy. Thẻ chữ v_* là đồ họa code chồng lên nền clip đã có prompt photorealistic (LƯU Ý của `check.py` về v_* không phải lỗi). Chỗ AI dễ vẽ sai đã chặn: màn hình khóa (không đồng hồ, không số), thẻ và đầu đọc (không logo, không chữ, không biểu tượng không tiếp xúc), ly cà phê và tường (không chữ).

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| c_cham.mp4 | 10,0 (b_dua, b_sang, b_anh, b_quay, t_mep) | 0 | ĐẠT |
| c_thu.mp4 | 10,0 (b_mokhoa, b_mep, b_giu, b_ban) | 0 | ĐẠT (theo tu/den; khe ước b_mokhoa chỉ 0,62 giây, xem ghi chú 2) |
| c_the.mp4 | 10,0 (0–2,6 t_the; 2,6–7,6 nền v_nfc; 7,6–10 nền v_5phut chiếu chậm 2 lần) | 0 | ĐẠT (máy ghi 2,6–8,0 vì cộng dư 0,4 giây) |
| c_quan.mp4 | 10,0 (0–2,4 nền v_and chiếu chậm 1,25 lần; 2,4–6,6 q_cham, q_anh; 6,6–8,4 nền v_chot chiếu chậm 2,2 lần; 8,4–10 q_chao) | 0 | ĐẠT (máy ghi 0–2,8 và 6,6–8,8 vì cộng dư 0,4 giây) |

## Điều kiện hình của de-tai.md

- Điều kiện 2: ĐẠT, lời đọc câu 2 "theo NFC Forum, chuẩn NFC loại A và B", câu 3 "Tính nhẩm, một tấm ảnh 4 MB"; thẻ `phu` v_5phut ghi tiêu đề "Tính nhẩm" cùng dòng "khoảng 5 phút"; `research.md` N4 ghi 106 và 848 kbps mức T.
- Điều kiện 6: ĐẠT, prompt c_cham (b_dua, b_sang, b_anh) ghi hai bàn tay, "screens facing up", "top edges overlapping", "both screens glow", "a photo appears on the receiving phone", và "NO logo, NO brand name, NO brand mark on either phone".
- Điều kiện 7: ĐẠT, s_caidat vẽ bằng code (`cg_caidat`, đã xem ảnh): ba dòng chữ thường Bluetooth, Wi-Fi, NFC, công tắc chung, không chữ B lồng, không dấu chữ N, không chữ hay biểu tượng Quick Share; prompt c_cham, c_thu thêm "NO Bluetooth symbol, NO NFC symbol, NO share icon of any real app".
- Điều kiện 8: ĐẠT, không cảnh công tắc dữ liệu di động; s_noi (`cg_noi`, đã xem ảnh) vẽ đường sáng nối thẳng hai máy, không qua cột sóng hay bộ phát, nhãn "không cần dữ liệu di động" vẽ bằng code và nay lên hình trong khe (từ giây 2,4 của cảnh 5 giây). Chữ nhãn theo đúng N3 ("không cần") thay cho "không dùng 4G" như vòng 1 đề nghị.
- Điều kiện 9: ĐẠT, prompt c_the (t_the) ghi "plain matte dark-teal card with NO logo, NO chip pattern of a real brand, NO numbers, NO text", đầu đọc "NO brand name, NO logo, NO symbols", MUST NOT APPEAR "NO logo of any bank or card network, NO contactless symbol".
- Điều kiện 10: ĐẠT, mọi số và chữ (106 kilobit, Tính nhẩm, 4 MB, khoảng 5 phút, Android 17) nằm trong `phu` hoặc cảnh code; bốn prompt Gemini đều cấm "readable letters or digits"; Nhi và Khoa chỉ ở prompt c_quan, cảnh hai người gửi ảnh cho nhau.

## Ghi chú (nên sửa, không chặn)

1. `cg_noi`: vế Bluetooth của câu 5 dài khoảng 2,7 giây ("Theo Google, Bluetooth chỉ để tìm máy ở gần" cộng ngắt 0,2), nhưng chữ Bluetooth tắt ở 1,35 giây và đường Wi-Fi lên ở 1,3 giây. Nên dời: chữ và vòng sóng Bluetooth tới khoảng 2,5 giây, `lien = ease((t - 2.6) / 0.5)`, nhãn dữ liệu di động khoảng 4,0 giây. Chỉnh sau giọng theo mốc thật của chữ "còn ảnh" là tốt nhất.
2. c_thu, b_mokhoa: thẻ `v_and` chiếm tới chữ "mở khóa", nên b_mokhoa chỉ còn khoảng 0,6 giây trong đoạn nguồn 2,4 giây; người xem chỉ thấy ngón cái bấm nút, chưa thấy mở khóa, và gần 1,8 giây nguồn bị bỏ. Trước khi tạo c_thu, có thể rút SEGMENT mở khóa trong prompt xuống 0–1,2 giây (động tác nhanh hơn) và dồn thời gian cho b_giu, b_ban (hai khe này đang thiếu nguồn); hoặc sau giọng cắt b_mokhoa ở phần cuối động tác.
3. `cg_caidat`: công tắc bật ở 0,6, 1,3, 2,0 giây; tên "Bluetooth", "Wi-Fi", "NFC" được đọc khoảng 1,8, 2,1, 2,7 giây của câu. Có thể dời mốc thêm khoảng 0,8 giây (ví dụ 1,4, 2,0, 2,6) và "bật cả ba" sau 2,9.
4. `script.py` beat `khong_4g`: đổi `at='không dùng'` thành `at='cũng không'` để q_anh vào đúng vế "cũng không cần dữ liệu di động". PURPOSE của prompt c_quan còn ghi "không dùng dữ liệu di động": nên sửa thành "không cần" cho thống nhất (không ảnh hưởng hình; sửa prompt thì mã kế hoạch đổi, phải chạy lại `--ke-hoach` và đối chiếu lại).
5. Prompt c_quan: thêm "no icons of real apps" cho màn hình chủ như c_cham, c_thu đã có.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

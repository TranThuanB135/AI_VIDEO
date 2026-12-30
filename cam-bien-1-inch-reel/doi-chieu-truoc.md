# Đối chiếu kế hoạch hình trước khi tạo clip (cam-bien-1-inch-reel), VÒNG 3

Mã kế hoạch: 6bc491e4e8

Vòng 3, 30/12/2026. Người duyệt không viết kế hoạch này, không ghi vòng 1 hay vòng 2, đọc trong bối cảnh mới.
Đã đọc: `doi-chieu-truoc.md` vòng 2 (mã c3d8861b7d, SỬA: lỗi A, B, C và gợi ý 1 đến 3) và kiểm từng mục; SKILL `video-ngan` mục 0b, 0c (luật 1 đến 9); SKILL `prompt-video-chi-tiet`; `video-ngan/references/dung-hinh.md` mục 4B (cắt logo Gemini: giữ x 0,07 đến 0,93, y 0 đến 0,86) và 4C (luật 3 và 8: hình kề nhau cùng video gốc phải nối tiếp đúng khe thật); `doc/reel.js` (cut chiếu clip từ khung đầu của đoạn tu/den; khe = tới lúc cut sau vào; cut đầu tiên gồm 0,4 giây lặng đầu; chồng mờ 0,3 giây); `doc/kiem_chuyen_dong.py` hàm `xep_lien` (giữ `tu` của hình đầu chuỗi, các hình sau nối tiếp **đúng khe thật**, phần dư dồn về cuối chuỗi; bắt buộc vì `check.py` sau dựng báo HỎNG khi lệch quá 0,10 giây); `doc/phu_hinh.py`; `de-tai.md` (điều kiện 1 đến 11); `script.py` (cuts, `at=`, head; mã kịch bản 8302c6e0d5, `duyet.md` ĐẠT); `tai-nguyen.json` (prompt đầy đủ 4 clip Gemini k_thuoc, k_chip, k_ong, k_dem; tu/den; `phu` v_sony, v_hpu; c_hpu); `doi-chieu-truoc-bang.md` (mã 6bc491e4e8, khớp `khop_hinh.py --ma-kh`); `giao-may.md`; `research.md` (mục Hình); `doc/canh/cam_bien_1inch.py` (giống hệt `canh-cam-bien-1-inch.py`, đã `diff`).
Khe ước: tự mô phỏng `reel.js` ở hai nhịp, 0,296 giây một tiếng (`check.py`) và 0,318 (nhịp đo được trên reel RAM đã thu, gồm cả ngắt câu); đếm tiếng theo `say`. **Chưa xem clip thật** (chưa tạo).

## Lỗi vòng 2: đã sửa chưa
| Lỗi vòng 2 | Trạng thái vòng 3 |
|---|---|
| A. Bỏ ảnh Commons cm_vidicon (CC BY-SA 3.0), k_ong phủ cả câu 4 | ĐÃ SỬA phần ảnh: không còn khóa cm_vidicon; `giao-may.md` ghi "không tải"; `research.md` ghi không dùng. Người viết tách thành d_kinh 3,0 đến 5,2 và d_ong 5,2 đến 7,6 (hợp lý, giữ nhịp cắt). **Nhưng** kế hoạch tu/den vẫn dựa trên "phần dư dồn về cuối" mà quên rằng `xep_lien` dời cả nội dung: xem lỗi 1. |
| B. Nền thẻ Samsung không có điện thoại | ĐÃ SỬA: `phu` v_hpu nền k_dem từ 7,4, `cham` 2,5; prompt k_dem tách "6.6-7.2 s the phone is lowered out of frame; 7.2-10 s ... NO phone, NO hands, NO chip"; e_chup 4,1 đến 7,4. Mô phỏng: nền dùng tới khoảng 9,7 đến 9,8 giây, không vượt 10. |
| C. Ảnh Samsung là vật hình thấu kính | ĐÃ SỬA: `minh_hoa`, `can` của c_hpu, `giao-may.md`, `research.md` đều ghi đúng; ảnh chính thức của chính sản phẩm câu 6 (điều kiện 9). |
| Gợi ý 1 (a_cum 4,2 đến 7,2, a_nhac 7,2 đến 10) | ĐÃ LÀM, nhưng sau `xep_lien` a_nhac vẫn bắt đầu sớm khoảng 0,4 đến 0,6 giây: gợi ý 1 dưới. |
| Gợi ý 2 (s_khung 5,4; c_hpu 3,0) | ĐÃ LÀM. |
| Gợi ý 3 (`research.md` ghi c_hpu là vật hình thấu kính) | ĐÃ LÀM. |
| Câu FRAMING ở 4 prompt | ĐÃ CHÈN trước STYLE ở cả 4 prompt. Ở k_chip và k_ong câu này nhắc "hands, thumbs, phone screens" trong khi hai clip cấm điện thoại (k_ong cấm cả tay): lỗi 2. |

## Bảng từng khóa

Cột "Mô phỏng sau xep_lien" là đoạn nguồn thật sự chiếu (nhịp 0,296 / 0,318 giây một tiếng).

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_thuoc | Câu 1: "Chào các bạn, cảm biến" | k_thuoc 0 đến 2,2: tay hạ thước thép chỉ có vạch mm sát cụm camera lớn của điện thoại úp lưng | ĐẠT | Điều kiện 6; chuyển động từ khung 0. Khe gồm 0,4 giây lặng đầu: 1,8 đến 2,0 giây |
| a_vach | Câu 1: "1 inch trên điện thoại" | k_thuoc 2,2 đến 4,2 (sau xep_lien khoảng 1,8 đến 3,3): macro dọc vạch mm sát ống kính lớn | ĐẠT | 0,4 giây đầu còn là cuối động tác đặt thước, cùng cảnh: chấp nhận |
| c_nhac | Câu 1: "có to đúng 1 inch không?" | k_chip 0 đến 2,4: nhíp gắp chip trơn khỏi khay | ĐẠT | Điều kiện 10 |
| c_soi | Câu 2: "Không, đường chéo" | k_chip 2,4 đến 3,9 (sau xep_lien khoảng 1,7 đến 2,9): chip giơ sát, nghiêng, ánh cầu vồng | ĐẠT | Nửa đầu là lúc nhấc chip lên, chip vẫn rõ: chấp nhận |
| s_khung | Câu 2: "chỉ khoảng 16 mm, chưa tới hai phần ba inch." | Code cb_khung (5,4 giây) | ĐẠT | Điều kiện 7; khe khoảng 3,6 đến 3,9 cộng 0,3 |
| c_mat | Câu 3: "Thông số máy ảnh" | k_chip 3,9 đến 5,5: đặt chip xuống tấm lót cạnh khung camera rỗng | ĐẠT | Đầu chuỗi mới (sau s_khung) nên `tu` giữ 3,9 |
| v_sony0 | Câu 3: "Sony RX100 ghi khổ 1 inch" | Thẻ "Thông số máy ảnh Sony RX100", "khổ 1 inch" trên nền k_chip từ 5,5, chậm 2,1 | ĐẠT | Nền dùng tới khoảng 8,4 đến 8,6 |
| v_sony1 | Câu 3: "chỉ rộng 13,2, cao 8,8 mm." | Thêm "rộng 13,2 mm", "cao 8,8 mm" | ĐẠT | Số đúng N1 |
| d_may | Câu 4: "Giới nhiếp ảnh giải thích, tên này" | k_ong 0 đến 3,0: lướt dọc máy quay truyền hình cổ không nhãn | ĐẠT | Khe khoảng 2,1 đến 2,3 |
| d_kinh | Câu 4: "có từ thời máy quay" | k_ong 3,0 đến 5,2; **sau xep_lien khoảng 2,1 đến 3,6 / 2,3 đến 3,9** | LỆCH | Khe chỉ 1,5 đến 1,6 giây; đoạn chiếu thật bắt đầu khi máy quay còn lướt dọc thân máy (SEGMENTS 0 đến 3,0). Còn chấp nhận được, nhưng kéo theo lỗi ở d_ong. Sửa ở lỗi 1 |
| d_ong | Câu 4: "dùng ống thu hình bằng thủy tinh." | k_ong 5,2 đến 7,6; **sau xep_lien khoảng 3,6 đến 5,6 / 3,9 đến 6,0** | LỆCH | Trong đoạn chiếu thật, SEGMENTS cho thấy ống kính máy quay (3,0 đến 5,2) rồi cú nghiêng (5,2 đến 5,7); ống thủy tinh chỉ hiện từ 5,7, tức 0 đến 0,3 giây cuối khe. Khung giữa của d_ong là **ống kính**, lặp nội dung d_kinh, trong lúc lời nói "ống thu hình bằng thủy tinh": trượt luật 1, `khop-hinh.md` sau dựng sẽ trượt. Gỡ sau khi tạo chỉ có cách bỏ 1,5 giây đầu k_ong (trái luật 9). Sửa ở lỗi 1 |
| d_mat | Câu 5: "Một inch là đường kính ngoài" | k_ong 7,6 đến 10 (sau xep_lien khoảng 5,6 đến 7,7 / 6,0 đến 8,2): nhìn thẳng đầu ống, thấy trọn vành ngoài | ĐẠT | Dù dời sớm vẫn rơi vào đoạn nhìn thẳng đầu ống (từ 5,7) |
| s_ong | Câu 5: "cả cái ống, phần thu hình chỉ khoảng hai phần ba." | Code cb_ong (4,6 giây) | ĐẠT | Điều kiện 8 (khoanh phần thu hình); khe khoảng 3,2 đến 3,5 cộng 0,3 |
| c_hpu | Câu 6: "Cảm biến Samsung vừa công bố," | Ảnh key visual Samsung (vật hình thấu kính phát sáng), 3,0 giây | ĐẠT | Điều kiện 9 |
| v_hpu0 | Câu 6: "báo công nghệ gọi là" | Thẻ "Báo công nghệ gọi", "ISOCELL HPU"; nền k_dem từ 7,4, chậm 2,5 (đèn phố nhòe, không điện thoại) | ĐẠT | Điều kiện 3, 9 |
| v_hpu1 | Câu 6: "gần 1 inch," | Thêm "gần 1 inch" | ĐẠT | Đúng nguyên văn báo |
| v_hpu2 | Câu 6: "cũng là cách gọi theo ống thu hình." | Thêm "cách gọi theo ống thu hình" | ĐẠT | Khớp lời |
| a_cum | Câu 7: "Nên chữ inch chỉ là tên gọi chung," | k_thuoc 4,2 đến 7,2: cầm máy xoay cụm camera bắt sáng | ĐẠT | Khe khoảng 2,4 đến 2,6 |
| a_nhac | Câu 7: "không phải thước đo:" | k_thuoc 7,2 đến 10 (sau xep_lien khoảng 6,6 đến 8,1 / 6,8 đến 8,4): góc ngang, rút thước đi trong 1,0 giây đầu | ĐẠT | Thước rời khung (7,2 đến 8,2) vẫn nằm phần lớn trong khe; nên chỉnh mốc (gợi ý 1) |
| e_so | Câu 7: "muốn so camera, hãy so ảnh chụp mẫu." | k_dem 0 đến 4,1: hai máy hai ảnh phố đêm, ngón tay chỉ qua lại | ĐẠT | Màn hình sáng, không chữ, không giao diện app thật |
| e_chup | Câu 8: "Hẹn gặp lại các bạn nhé." | k_dem 4,1 đến 7,4 (sau xep_lien bắt đầu khoảng 2,3 đến 2,6): cuối cảnh hai máy rồi tay giơ máy chụp phố | ĐẠT | Câu chào không đòi hình riêng; cùng một cú máy liền |

Lặp hình theo nội dung: 18 cảnh khác nhau trên 21 khóa (thẻ v_sony, v_hpu là một cảnh liên tục mỗi thẻ; ống thủy tinh AI là một cú máy liền, sơ đồ s_ong là đồ họa). Không lặp, **trừ** chỗ d_ong chiếu lại ống kính của d_kinh (lỗi 1). Không logo, không chữ hãng trên máy (BRANDS, MUST NOT APPEAR ở cả 4 prompt); màn hình đang dùng (k_dem) sáng, chỉ ảnh phố, không giao diện app thật. Chữ to chỉ ở beat `mo`, `ong`, nằm trên clip; sơ đồ và thẻ không có chữ to đè (đã dựng thử ở vòng 2, vòng này không đổi cảnh code, thẻ hay `head`).

Rủi ro cắt khung (14% đáy, 7% hai mép): a_thuoc thước 20 cm đặt cạnh cụm camera, góc ba phần tư từ trên: cụm camera và đoạn thước sát nó nằm giữa khung, đầu thước có thể bị cắt, không mất ý; a_vach, c_soi, c_mat, d_kinh là cận, macro giữa khung; e_so hai máy cạnh nhau nhìn từ trên: hai màn hình cần nằm trong 0,07 đến 0,93 bề ngang (câu FRAMING đã ghi "away from the left and right edges"), máy local kiểm.

## Mỗi clip 10 giây có dùng hết không

| Clip | Giao theo kế hoạch | Cần theo mô phỏng (0,296 / 0,318) | Kết quả |
|---|---|---|---|
| k_thuoc.mp4 | 10,0 | khoảng 7,5 / 8,0 (phần dư ở cuối a_nhac, máy nằm yên) | ĐẠT |
| k_chip.mp4 | 9,9 | khoảng 8,4 / 8,9 (nền v_sony tới khoảng 8,4 đến 8,6) | ĐẠT |
| k_ong.mp4 | 10,0 | khoảng 7,8 / 8,3 | LỆCH về nội dung: không thiếu giây, nhưng khoảng 1,7 đến 2,2 giây dư nằm **giữa** các mốc SEGMENTS (d_may dư 0,7 đến 0,9; d_kinh dư 0,6 đến 0,7), nên sau `xep_lien` d_ong chiếu ống kính thay cho ống thủy tinh. Sau lỗi 1: dư khoảng 1,5 đến 2,0 giây, toàn bộ ở cuối (đuôi d_mat, vẫn nhìn thẳng đầu ống) |
| k_dem.mp4 | 10,0 | khoảng 8,0 / 8,4 (nền v_hpu 7,4 đến khoảng 9,7 / 9,8) | ĐẠT |

Không đoạn nguồn nào ngắn hơn khe ước quá 0,2 giây (`check.py`: "đoạn nguồn phủ khe" 0 lưu ý). Tổng 4 video Gemini Pro 10 giây, 0 credit Flow.

## Điều kiện hình của de-tai.md
- Điều kiện 2: ĐẠT, prompt k_ong (d_may, d_kinh, d_ong, d_mat) ghi "không chữ năm, không tên hãng, không tiêu chuẩn nào hiện trên hình (cả trên máy quay cổ)", "no year or date anywhere", "NO brand plate, NO badge, NO emblem, NO printed or engraved text, NO numbers"; lời câu 4 "Giới nhiếp ảnh giải thích", không năm, không hãng.
- Điều kiện 6: ĐẠT, prompt k_thuoc (a_thuoc, a_vach, a_cum, a_nhac): tay đặt thước thẳng sát cụm camera lớn ở lưng điện thoại, "engraved with ONLY evenly spaced millimeter tick marks", "NO digits, NO numbers, NO letters, NO logo" trên thước, "NO logo, NO brand name, NO printed text or numbers anywhere on the back or around the lenses", nhắc lại cuối prompt.
- Điều kiện 7: ĐẠT, s_khung vẽ code (cb_khung): ô vuông 25,4 mm và hình chữ nhật 13,2 x 8,8 mm cùng tỉ lệ 600 px một inch, chồng chung góc, đường chéo tô vàng, nhãn số bằng code.
- Điều kiện 8: LỆCH, phần chữ đạt (prompt k_ong: ống "about 16 cm long ... lying on the wooden table", "like a careful photograph of antiques in a museum", "NO printed text, NO numbers, NO labels, NO stickers, NO brand marks"; ảnh Commons đã bỏ; s_ong khoanh phần thu hình), nhưng ống thủy tinh chỉ được quay nhìn thẳng đầu ống nên không thấy "ống thủy tinh dài", và sau `xep_lien` hình ống hiện muộn hơn vế "dùng ống thu hình bằng thủy tinh" (lỗi 1).
- Điều kiện 9: ĐẠT, c_hpu là ảnh chính thức Samsung; prompt k_chip ghi chip "KHÔNG được dùng ở câu nói về Samsung ISOCELL HPU"; prompt k_dem ghi "phần nền thẻ câu 6 không có chip AI, không có điện thoại" và "7.2-10 s ... NO phone, NO hands, NO chip"; nền v_hpu từ 7,4.
- Điều kiện 10: ĐẠT, prompt k_chip (c_nhac, c_soi, c_mat, nền v_sony): chip "NO printed text, NO numbers, NO logo, NO brand marks anywhere on it", găng nitrile xanh, "NO label, NO sticker, NO printed text or numbers on the chip, tray, mat or housing".
- Điều kiện 11: KHÔNG ÁP DỤNG, việc lập kế hoạch, không phải chữ trong prompt; đã kiểm thay: 21 khóa, 18 cảnh khác nhau, mỗi câu có cảnh khớp lời (trừ d_ong, lỗi 1), 4 clip Gemini 10 giây đều được giao đủ 10 giây.

## Lỗi phải sửa (sửa đúng chữ dưới đây; sửa xong chạy `python khop_hinh.py ../cam-bien-1-inch-reel --ke-hoach` rồi giao người duyệt mới; `say`, `show`, `script.py` không đổi, mã kịch bản 8302c6e0d5 giữ nguyên)

**1. k_ong: đặt mốc SEGMENTS theo khe thật, phần dư dồn hết về cuối; cho thấy trọn chiều dài ống ở vế "dùng ống thu hình bằng thủy tinh".**
Prompt k_ong là một chuỗi chép giống nhau ở 4 mục d_may, d_kinh, d_ong, d_mat: sửa đủ cả 4, giữ 4 bản giống hệt.
(a) Trong tiêu đề, thay `then tilts down to an antique glass camera tube lying on the table in front of it and looks straight at the tube's flat round glass end.` bằng `then tilts down to an antique glass camera tube lying on the table in front of it, glides along its long glass body and looks straight at its flat round glass end.`
(b) Trong PURPOSE, thay `Chỉ MỘT cảnh ống thủy tinh trong clip này (đoạn cuối), không lặp cảnh ống.` bằng `Chỉ MỘT cú máy liền quanh MỘT ống thủy tinh trong clip này (đoạn cuối: dọc thân ống rồi nhìn thẳng đầu ống), không lặp cảnh ống.`
(c) Thay nguyên đoạn SEGMENTS từ `0-3.0 s slow dolly` tới `until the very end of the take.` bằng:
`0-2.2 s slow dolly at medium distance along the side of the vintage studio camera on its pedestal, the whole camera body visible, warm light gliding over the grey metal; 2.2-3.7 s the camera moves in close to the front of the studio camera: its big round lens fills the frame, soft reflections moving across the glass; 3.7-4.1 s a quick smooth tilt down from the lens to the wooden table just in front of it; 4.1-6.0 s low three-quarter view of the glass tube lying on the table: its WHOLE length is visible in one view, from the flat round glass front end to the row of short metal pins at the back, clearly a long clear glass cylinder with thin metal electrodes inside, the whole tube well inside the frame and away from the left and right edges, the camera arcing slowly around toward its front end; 6.0-10 s straight end-on view of the glass tube lying on the table: its flat round glass end centered in frame with the WHOLE outer glass rim clearly visible all the way around, the small dark rectangular target plate visible inside behind the glass (much smaller than the round end), then a very slow gentle push-in toward the target plate, the WHOLE outer glass rim staying fully in frame until the very end of the take.`
(d) `tai-nguyen.json`: `d_may` `"video": {"tep": "k_ong.mp4", "tu": 0.0, "den": 2.2}`; `d_kinh` `{"tep": "k_ong.mp4", "tu": 2.2, "den": 3.7}`; `d_ong` `{"tep": "k_ong.mp4", "tu": 3.7, "den": 6.0}`; `d_mat` `{"tep": "k_ong.mp4", "tu": 6.0, "den": 10.0}`.
(e) `d_ong` `minh_hoa` = "nghiêng nhanh từ ống kính xuống bàn, rồi góc thấp ba phần tư thấy trọn chiều dài ống thủy tinh nằm trên bàn, từ đầu kính tròn tới hàng chân kim loại (vế \"dùng ống thu hình bằng thủy tinh\"); cùng cú máy liền với d_kinh và d_mat". `d_mat` `minh_hoa` thêm vào cuối: " (khoảng 2 giây cuối clip là lề, vẫn nhìn thẳng đầu ống, đẩy vào chậm)".
(f) Cho khớp (không ảnh hưởng mã): `ghi_chu` của `tai-nguyen.json` đổi "MỘT cảnh ống thủy tinh (nhìn thẳng đầu ống)" thành "MỘT cú máy liền quanh ống thủy tinh (dọc thân ống, rồi nhìn thẳng đầu ống)" và mốc "d_kinh 3,0-5,2 ... d_ong 5,2-7,6 ... d_mat 7,6-10" thành "d_may 0-2,2, d_kinh 2,2-3,7, d_ong 3,7-6,0, d_mat 6,0-10"; `giao-may.md` mục 2 dòng k_ong thay "nghiêng xuống bàn: nhìn thẳng đầu ống thủy tinh nằm trên bàn gỗ" bằng "nghiêng xuống bàn: góc ba phần tư thấy trọn chiều dài ống thủy tinh nằm trên bàn gỗ, rồi nhìn thẳng đầu ống", và mục Lưu ý thay "d_may 0-3,0, d_kinh 3,0-5,2 (cận ống kính), d_ong 5,2-7,6 (nghiêng xuống đầu ống, vế \"dùng ống thu hình bằng thủy tinh\"), d_mat 7,6-10" bằng "d_may 0-2,2, d_kinh 2,2-3,7 (cận ống kính), d_ong 3,7-6,0 (nghiêng xuống, thấy trọn chiều dài ống thủy tinh, vế \"dùng ống thu hình bằng thủy tinh\"), d_mat 6,0-10 (nhìn thẳng đầu ống; khoảng 2 giây cuối là lề)"; `research.md` câu 4 cột hình d_ong ghi "thấy trọn chiều dài ống thủy tinh AI".
Kiểm sau sửa (mô phỏng): d_kinh bắt đầu 2,1 / 2,3 (đúng lúc vào cận ống kính); d_ong 3,6 đến 5,6 / 3,9 đến 6,0, thân ống hiện từ 4,1, khung giữa là ống thủy tinh; d_mat bắt đầu 5,6 / 6,0, khung giữa nhìn thẳng đầu ống; mọi đoạn nguồn không ngắn hơn khe `check.py` (d_kinh 1,5 so với 1,48).

**2. Câu FRAMING ở k_chip và k_ong nhắc vật mà clip cấm.**
k_chip ghi "NO phone in this shot", k_ong ghi "no people, no hands" và "NO phone in this shot", nhưng câu FRAMING bảo giữ "the hands, thumbs, phone screens" trong khung: lệnh mâu thuẫn, dễ làm AI vẽ thêm điện thoại (k_chip là nền thẻ "Sony RX100"; điện thoại AI dưới chữ hãng là lỗi luật 8) hoặc bàn tay vào phòng bảo tàng. Sửa cùng lượt với lỗi 1:
- Prompt k_chip (cùng chuỗi ở c_nhac, c_soi, c_mat): thay `FRAMING (always): keep the hands, thumbs, phone screens and every object that matters inside` bằng `FRAMING (always): keep the gloved hands, the tweezers, the chip and every object that matters inside`.
- Prompt k_ong (4 mục ở lỗi 1): thay `FRAMING (always): keep the hands, thumbs, phone screens and every object that matters inside` bằng `FRAMING (always): keep the studio camera, its lens, the glass tube and every object that matters inside`.
Phần sau của câu FRAMING giữ nguyên.

## Gợi ý (không chặn; nên làm cùng lượt vì đằng nào cũng phải duyệt lại)
1. k_thuoc: sau `xep_lien` a_nhac bắt đầu khoảng 6,6 đến 6,8 trong khi thước rời khung ở 7,2 đến 8,2. Đổi `a_cum` thành `tu` 4.2 `den` 6.8, `a_nhac` thành `tu` 6.8 `den` 10.0, và trong prompt k_thuoc (4 mục) thay `4.2-7.2 s the left hand picks the phone up` bằng `4.2-6.8 s the left hand picks the phone up`, `7.2-10 s side view at table level from the opposite side` bằng `6.8-10 s side view at table level from the opposite side`.
2. Cùng lý do, nếu muốn c_soi bắt đầu đúng lúc chip nghiêng: k_chip `c_nhac` 0 đến 1,9, `c_soi` 1,9 đến 3,4, `c_mat` 3,4 đến 5,0, `phu` v_sony `nen.tu` 5.0, và mốc SEGMENTS k_chip `0-1.9 s`, `1.9-3.4 s`, `3.4-5.0 s`, `5.0-10 s`. Hiện tại c_soi chiếu khoảng 0,7 giây cảnh nhấc chip rồi mới nghiêng: vẫn khớp lời, nên không bắt buộc.
3. `giao-may.md` đầu tệp còn câu cũ "Chưa duyệt kịch bản (`duyet.md` chưa có)": nên xóa cho máy local khỏi hiểu lầm.

## Máy local phải kiểm khi tạo clip và tải ảnh (ghi vào `gemini-tai-ve.md`)
- Chỉ tạo clip sau khi `doi-chieu-truoc.md` mới ghi ĐẠT với mã kế hoạch mới.
- k_thuoc: thước không có chữ số, chữ cái ở bất kỳ khung nào (điều kiện 6); lưng máy và cụm camera không logo, không chữ; cụm camera và thước sát nó còn trọn sau khi cắt x 0,07 đến 0,93, y 0 đến 0,86; ở đoạn cuối thước phải rời khung.
- k_chip: chip, khay, tấm lót không chữ, không số, không logo; **không có điện thoại** ở bất kỳ giây nào (nền thẻ Sony).
- k_ong: máy quay cổ không bảng tên, huy hiệu, chữ, số, năm; ống thủy tinh không nhãn; đoạn ba phần tư thấy trọn chiều dài ống, đoạn cuối thấy trọn vành ngoài và tấm thu hình nhỏ; không người, không tay, không điện thoại. Nếu Gemini không giữ đúng mốc, dời tu/den nối tiếp cho d_ong rơi vào đoạn có thân ống, d_mat vào đoạn nhìn thẳng đầu ống, không tạo lại.
- k_dem: hai màn hình sáng suốt, chỉ ảnh phố đêm, không chữ, không biểu tượng; hai máy còn trọn sau khi cắt hai mép; từ 7,4 giây trở đi không còn điện thoại, tay, chip; nếu máy chưa ra khỏi khung tới 7,4 thì dời `nen.tu` tới khung đầu tiên không còn máy và tăng `cham` cho (10 − tu) × cham vẫn từ 6,2 trở lên.
- Mọi clip: cắt logo ngôi sao (x 0,07 đến 0,93, y 0 đến 0,86), đo rớt khung `lam_muot_clip.py <clip> --do`, xem khung đầu, giữa, cuối mỗi đoạn tu/den so với SEGMENTS.
- c_hpu: mở lại trang Samsung trước khi tải; tải ảnh key visual, cắt bỏ hết chữ; không dùng ảnh khác của trang. Không tải `File:Vidicon tube.jpg`.
- Sau khi thu giọng: `kiem_chuyen_dong.py ../cam-bien-1-inch-reel` rồi `--xep-lien`; `phu_hinh.py` không báo "nền vượt 10 giây" (v_hpu đang sát: tăng `cham` nếu báo); khung giữa từng thẻ và sơ đồ không có chữ đè chữ.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

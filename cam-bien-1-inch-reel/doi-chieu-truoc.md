# Đối chiếu kế hoạch hình trước khi tạo clip (cam-bien-1-inch-reel), VÒNG 4

Mã kế hoạch: 0d75bffca1

Vòng 4, 30/12/2026. Người duyệt không viết kế hoạch này, không ghi vòng 1, 2 hay 3, đọc trong bối cảnh mới. Lời đọc không đổi (mã kịch bản 8302c6e0d5, `duyet.md` ĐẠT); không duyệt lại lời.
Đã đọc: `doi-chieu-truoc.md` vòng 3 (mã 6bc491e4e8, SỬA: lỗi 1 k_ong, lỗi 2 câu FRAMING, gợi ý 1 đến 3) và kiểm từng mục; SKILL `video-ngan` mục 0c (luật 1 đến 9); SKILL `prompt-video-chi-tiet`; `video-ngan/references/dung-hinh.md` mục 4B (cắt logo Gemini: giữ x 0,07 đến 0,93, y 0 đến 0,86) và 4C; `doc/reel.js` (cut chiếu từ khung đầu đoạn tu/den, khe = tới lúc cut sau vào, chồng mờ 0,3 giây; `head` ở y 376 px của khung 1920, phụ đề cách đáy 430 px); `doc/kiem_chuyen_dong.py` (`danh_sach_cat`, `xep_lien`); `doc/build_audio.py` và `tts_11max.map_display` (vo_start 0,4 / 0,15; mốc từ neo theo từng tiếng đọc); `de-tai.md` (điều kiện 1 đến 11); `script.py` (cuts, `at=`, head); `tai-nguyen.json` (prompt đủ 4 clip Gemini, tu/den, `phu` v_sony, v_hpu, c_hpu); `doi-chieu-truoc-bang.md` (mã 0d75bffca1, khớp `khop_hinh.py --ma-kh`); `giao-may.md`; `research.md`; `doc/canh/cam_bien_1inch.py` (giống hệt `canh-cam-bien-1-inch.py`, đã `diff`).
Khe ước: tự mô phỏng bằng chính `danh_sach_cat` và luật `xep_lien` của `kiem_chuyen_dong.py`, mốc từ theo số tiếng của `say` (như `map_display` của 11max), hai nhịp 0,296 giây một tiếng (`check.py`) và 0,318. Kết quả hai nhịp viết "a / b". **Chưa xem clip thật** (chưa tạo).

## Lỗi vòng 3: đã sửa chưa
| Lỗi vòng 3 | Trạng thái vòng 4 |
|---|---|
| 1 (a) tiêu đề k_ong "glides along its long glass body" | ĐÃ SỬA, có ở cả 4 bản prompt d_may, d_kinh, d_ong, d_mat (đã so chuỗi). |
| 1 (b) PURPOSE "Chỉ MỘT cú máy liền quanh MỘT ống thủy tinh" | ĐÃ SỬA, 4 bản. |
| 1 (c) SEGMENTS k_ong 0-2,2 / 2,2-3,7 / 3,7-4,1 / 4,1-6,0 / 6,0-10 | ĐÃ SỬA đúng nguyên văn, 4 bản. |
| 1 (d) tu/den d_may 0-2,2, d_kinh 2,2-3,7, d_ong 3,7-6,0, d_mat 6,0-10 | ĐÃ SỬA. |
| 1 (e), (f) minh_hoa, ghi_chu, giao-may.md, research.md | ĐÃ SỬA, khớp mốc mới. |
| Kiểm lại lỗi 1 sau `--xep-lien` (mô phỏng) | ĐẠT. d_kinh chiếu 2,13-3,61 / 2,29-3,88 (cận ống kính); d_ong chiếu 3,61-5,62 / 3,88-6,04: nghiêng xuống tới 4,1 rồi thân ống trọn chiều dài, **khung giữa (4,6 / 5,0) là ống thủy tinh**, ống hiện từ khoảng tiếng "ống thu" của vế "dùng ống thu hình bằng thủy tinh"; d_mat chiếu 5,62-7,46 / 6,04-8,01, khung giữa nhìn thẳng đầu ống. Không còn chiếu lại ống kính ở d_ong. |
| 2 câu FRAMING k_chip, k_ong | ĐÃ SỬA: k_chip "keep the gloved hands, the tweezers, the chip" (3 bản), k_ong "keep the studio camera, its lens, the glass tube" (4 bản); không còn nhắc điện thoại hay tay trong hai clip cấm điện thoại. |
| Gợi ý 1 a_cum 4,2-6,8, a_nhac 6,8-10 và mốc prompt k_thuoc | ĐÃ LÀM (tu/den và 4 bản prompt). Mô phỏng: a_nhac chiếu 6,63-7,81 / 6,80-8,08, thước rút đi 6,8-7,8 nằm trong khe. |
| Gợi ý 2 dời mốc k_chip | CHƯA LÀM (không bắt buộc): xem gợi ý 1 dưới. |
| Gợi ý 3 câu cũ "Chưa duyệt kịch bản" | ĐÃ XÓA. |

## Bảng từng khóa

Cột "chiếu thật" là đoạn nguồn sau `--xep-lien` theo mô phỏng.

| Khóa | Lời đang đọc lúc hình hiện | Cảnh (đoạn giây prompt hoặc đồ họa); chiếu thật | Kết quả | Lý do |
|---|---|---|---|---|
| a_thuoc | Câu 1: "Chào các bạn, cảm biến" | k_thuoc 0-2,2: tay hạ thước thép chỉ có vạch mm sát cụm camera lớn của điện thoại úp lưng; chiếu 0-1,82 / 0-1,93 | ĐẠT | Điều kiện 6; chuyển động từ khung 0, thước cạnh camera trong 2 giây đầu |
| a_vach | Câu 1: "1 inch trên điện thoại" | k_thuoc 2,2-4,2 macro dọc vạch mm sát ống kính lớn; chiếu 1,82-3,30 / 1,93-3,52 | ĐẠT | 0,3 đến 0,4 giây đầu còn là cuối động tác đặt thước, cùng cảnh |
| c_nhac | Câu 1: "có to đúng 1 inch không?" | k_chip 0-2,4 nhíp gắp chip trơn khỏi khay; chiếu 0-1,72 / 0-1,85 | ĐẠT | Điều kiện 10 |
| c_soi | Câu 2: "Không, đường chéo" | k_chip 2,4-3,9 chip giơ sát, nghiêng, ánh cầu vồng; chiếu 1,72-2,66 / 1,85-2,86 | ĐẠT | Khe chỉ khoảng 1,0 giây nên chiếu phần lớn lúc nhấc chip, chỉ 0,3 đến 0,5 giây nghiêng; chip trong nhíp vẫn rõ, khớp lời. Xem gợi ý 1 |
| s_khung | Câu 2: "chỉ khoảng 16 mm, chưa tới hai phần ba inch." | Code cb_khung 5,4 giây (khe 3,79 / 4,07) | ĐẠT | Điều kiện 7, đúng tỉ lệ 600 px một inch |
| c_mat | Câu 3: "Thông số máy ảnh" | k_chip 3,9-5,5 đặt chip xuống tấm lót cạnh khung camera rỗng (khe 1,24 / 1,33, nguồn 1,6) | ĐẠT | Đầu chuỗi mới sau s_khung, `tu` giữ 3,9 |
| v_sony0 | Câu 3: "Sony RX100 ghi khổ 1 inch" | Thẻ "Thông số máy ảnh Sony RX100", "khổ 1 inch" trên nền k_chip từ 5,5, chậm 2,1 | ĐẠT | Nền không có điện thoại (prompt cấm), nên chữ hãng không nằm trên máy AI (luật 8) |
| v_sony1 | Câu 3: "chỉ rộng 13,2, cao 8,8 mm." | Thêm "rộng 13,2 mm", "cao 8,8 mm" | ĐẠT | Số đúng trang Sony; nền dùng tới 8,57 / 8,80, dưới 10 |
| d_may | Câu 4: "Giới nhiếp ảnh giải thích, tên này" | k_ong 0-2,2 lướt dọc máy quay truyền hình cổ không nhãn; chiếu 0-2,13 / 0-2,29 | ĐẠT | Khe khớp mốc |
| d_kinh | Câu 4: "có từ thời máy quay" | k_ong 2,2-3,7 cận ống kính tròn lớn; chiếu 2,13-3,61 / 2,29-3,88 | ĐẠT | Vế "máy quay" thấy ống kính máy quay cổ |
| d_ong | Câu 4: "dùng ống thu hình bằng thủy tinh." | k_ong 3,7-4,1 nghiêng xuống, 4,1-6,0 góc ba phần tư thấy trọn chiều dài ống thủy tinh; chiếu 3,61-5,62 / 3,88-6,04 | ĐẠT | Khung giữa là ống thủy tinh trọn chiều dài (điều kiện 8 "ống thủy tinh dài"), không lặp ống kính |
| d_mat | Câu 5: "Một inch là đường kính ngoài" | k_ong 6,0-10 nhìn thẳng đầu ống, trọn vành ngoài, tấm thu hình nhỏ; chiếu 5,62-7,46 / 6,04-8,01 | ĐẠT | Khung giữa nhìn thẳng đầu ống; phần dư 2,0 đến 2,5 giây ở cuối clip |
| s_ong | Câu 5: "cả cái ống, phần thu hình chỉ khoảng hai phần ba." | Code cb_ong 4,6 giây (khe 3,20 / 3,44) | ĐẠT | Điều kiện 8 (khoanh phần thu hình so với cả đường kính) |
| c_hpu | Câu 6: "Cảm biến Samsung vừa công bố," | Ảnh key visual chính thức Samsung (vật hình thấu kính phát sáng), 3,0 giây (khe 1,84 / 1,97) | ĐẠT | Điều kiện 9 |
| v_hpu0 | Câu 6: "báo công nghệ gọi là" | Thẻ "Báo công nghệ gọi", "ISOCELL HPU"; nền k_dem từ 7,4 (đèn phố nhòe, không điện thoại), chậm 2,5 | ĐẠT | Điều kiện 3, 9 |
| v_hpu1 | Câu 6: "gần 1 inch," | Thêm "gần 1 inch" | ĐẠT | Đúng nguyên văn báo |
| v_hpu2 | Câu 6: "cũng là cách gọi theo ống thu hình." | Thêm "cách gọi theo ống thu hình"; nền dùng tới 9,51 / 9,65 | ĐẠT | Dưới 10 nhưng sát: máy local kiểm |
| a_cum | Câu 7: "Nên chữ inch chỉ là tên gọi chung," | k_thuoc 4,2-6,8 cầm máy xoay cụm camera bắt sáng; chiếu 4,20-6,63 / 4,20-6,80 | ĐẠT | Gọi lại hình mở đầu, khác góc và khác việc |
| a_nhac | Câu 7: "không phải thước đo:" | k_thuoc 6,8-10 góc ngang, rút thước đi trong 1,0 giây đầu; chiếu 6,63-7,81 / 6,80-8,08 | ĐẠT | Thước rời khung đúng vế "không phải thước đo" |
| e_so | Câu 7: "muốn so camera, hãy so ảnh chụp mẫu." | k_dem 0-4,1 hai máy hai ảnh phố đêm, ngón tay chỉ qua lại; chiếu 0-2,61 / 0-2,78 | ĐẠT | Màn hình sáng, ảnh phố, không chữ, không giao diện app thật (luật 3, 8) |
| e_chup | Câu 8: "Hẹn gặp lại các bạn nhé." | k_dem 4,1-7,4 giơ máy chụp phố; chiếu 2,61-5,70 / 2,78-6,01 (cuối cảnh hai máy rồi tay giơ máy, màn hình sáng khung ngắm) | ĐẠT | Câu chào không đòi hình riêng; cùng một cú máy liền với e_so, không lặp |

Lặp hình theo nội dung: 21 khóa, 18 cảnh khác nhau; các cặp cùng nguồn kề nhau (a_thuoc/a_vach, c_nhac/c_soi, d_may đến d_mat, v_sony, v_hpu, a_cum/a_nhac, e_so/e_chup) là một cú máy liền chiếu nối tiếp, không cảnh nào hiện lại. Ống thủy tinh AI chỉ một cú máy (d_ong, d_mat) cộng sơ đồ s_ong.
Logo, chữ hãng: cả 4 prompt có "NO logo, NO brand name" và MUST NOT APPEAR; máy quay cổ có riêng "NO brand plate, NO badge, NO emblem, NO printed or engraved text, NO numbers" và nhắc lại "no brand plate on the studio camera"; thước, chip, ống, khay đều cấm chữ số. Chữ "Sony", "Samsung", "ISOCELL HPU" chỉ nằm trên thẻ code đặt trên nền không có điện thoại.
Chữ to: chỉ beat `mo` ("Cảm biến 1 inch?") trên k_thuoc và beat `ong` ("Từ ống thu hình") trên k_ong; không đè thẻ chữ hay sơ đồ (các beat có thẻ, sơ đồ không có `head`). Chữ to nằm khoảng y 0,17 đến 0,25 của khung Gemini gốc: máy local kiểm cụm camera và ống không nằm dưới chữ.
Vùng cắt logo: câu FRAMING ở cả 4 prompt đặt vật quan trọng trong 80% trên, xa hai mép; k_ong đoạn 4,1-6,0 ghi thêm "the whole tube well inside the frame and away from the left and right edges".
Prompt cùng một clip: 4 bản k_thuoc, 3 bản k_chip, 4 bản k_ong, 2 bản k_dem giống hệt nhau từng ký tự (đã so).

## Mỗi clip 10 giây có dùng hết không

| Clip | Giao theo kế hoạch | Chiếu thật theo mô phỏng (0,296 / 0,318) | Kết quả |
|---|---|---|---|
| k_thuoc.mp4 | 10,0 | 0-3,30 / 0-3,52 và 4,20-7,81 / 4,20-8,08; khoảng 6,9 / 7,4 giây | ĐẠT |
| k_chip.mp4 | 9,9 | 0-2,66 / 0-2,86, 3,9-5,14 / 3,9-5,23, nền v_sony 5,5-8,57 / 5,5-8,80; khoảng 7,0 / 7,4 giây | ĐẠT |
| k_ong.mp4 | 10,0 | 0-7,46 / 0-8,01 liền một chuỗi | ĐẠT |
| k_dem.mp4 | 10,0 | 0-5,70 / 0-6,01 và nền v_hpu 7,4-9,51 / 7,4-9,65; khoảng 7,8 / 8,3 giây | ĐẠT |

Kế hoạch giao đủ 10 giây mỗi clip (luật 9, `check.py` đo trên kế hoạch). Theo khe ước, mỗi clip chiếu thật khoảng 7 đến 8 giây; phần chưa chiếu nằm ở cuối chuỗi hoặc giữa hai chuỗi **không kề nhau trên phim** (k_thuoc 3,3-4,2 macro; k_chip 2,7-3,9 lúc nghiêng; đuôi các clip), nên không gây nhảy cảnh hay đứng hình, và là lề cho giọng thật chậm hơn ước. Trong mỗi chuỗi kề nhau, sau `--xep-lien` các đoạn nối liền, không phần dư giữa hai cut liền nhau. Không đoạn nguồn nào ngắn hơn khe (`check.py`: "đoạn nguồn phủ khe" 0 lưu ý; mô phỏng: mọi đoạn nguồn dài hơn khe ít nhất 0,3 giây). Tổng 4 video Gemini Pro 10 giây, 0 credit Flow.

## Điều kiện hình của de-tai.md
- Điều kiện 2: ĐẠT, prompt k_ong (d_may, d_kinh, d_ong, d_mat) ghi "không chữ năm, không tên hãng, không tiêu chuẩn nào hiện trên hình (cả trên máy quay cổ)", "no year or date anywhere", "NO brand plate, NO badge, NO emblem, NO printed or engraved text, NO numbers"; lời câu 4 "Giới nhiếp ảnh giải thích", không năm, không hãng.
- Điều kiện 6: ĐẠT, prompt k_thuoc (a_thuoc, a_vach, a_cum, a_nhac): tay đặt thước thẳng sát cụm camera lớn ở lưng điện thoại, "engraved with ONLY evenly spaced millimeter tick marks", "NO digits, NO numbers, NO letters, NO logo" trên thước, "NO logo, NO brand name, NO printed text or numbers anywhere on the back or around the lenses", nhắc lại "absolutely no digits or numbers on the ruler; no text on the camera bump".
- Điều kiện 7: ĐẠT, s_khung vẽ code (cb_khung): ô vuông 25,4 mm và hình chữ nhật 13,2 x 8,8 mm cùng tỉ lệ 600 px một inch, chồng chung góc, đường chéo tô màu, nhãn số bằng code.
- Điều kiện 8: ĐẠT, prompt k_ong (4 bản): ống "about 16 cm long", "lying on the wooden table", đoạn 4,1-6,0 "its WHOLE length is visible ... clearly a long clear glass cylinder", "like a careful photograph of antiques in a museum", "NO printed text, NO numbers, NO labels, NO stickers, NO brand marks"; ảnh Commons đã bỏ; s_ong khoanh phần thu hình nhỏ ở đầu ống so với cả đường kính.
- Điều kiện 9: ĐẠT, c_hpu là ảnh chính thức Samsung; prompt k_chip ghi chip "KHÔNG được dùng ở câu nói về Samsung ISOCELL HPU"; prompt k_dem ghi "phần nền thẻ câu 6 không có chip AI, không có điện thoại" và "7.2-10 s ... NO phone, NO hands, NO chip"; nền v_hpu từ 7,4.
- Điều kiện 10: ĐẠT, prompt k_chip (c_nhac, c_soi, c_mat, nền v_sony): chip "NO printed text, NO numbers, NO logo, NO brand marks anywhere on it", găng nitrile xanh, "NO label, NO sticker, NO printed text or numbers on the chip, tray, mat or housing".
- Điều kiện 11: KHÔNG ÁP DỤNG, việc lập kế hoạch, không phải chữ trong prompt; đã kiểm thay: 21 khóa, 18 cảnh khác nhau, mỗi câu có cảnh khớp lời, 4 clip Gemini 10 giây đều được giao đủ 10 giây.

## Lỗi phải sửa
Không có.

## Gợi ý (không chặn; làm thì mã kế hoạch đổi, phải chạy lại `--ke-hoach` và duyệt lại)
1. k_chip: khe c_soi chỉ khoảng 1,0 giây nên cảnh nghiêng ánh cầu vồng (2,4-3,9) gần như không lên hình và khoảng 1,2 giây bị bỏ. Muốn dùng: SEGMENTS `0-1.8 s`, `1.8-3.0 s`, `3.0-4.6 s`, `4.6-10 s`; tu/den c_nhac 0-1,8, c_soi 1,8-3,0, c_mat 3,0-4,6; `phu` v_sony `nen.tu` 4.6.
2. k_thuoc: câu FRAMING còn "the hands, thumbs, phone screens" trong khi điện thoại úp lưng, không màn hình nào đang dùng; có thể thay bằng "the hands, the ruler, the phone's camera bump" cho Gemini khỏi lật máy khoe màn hình.
3. k_ong: khối STYLE chung còn "real people" và MUST NOT APPEAR nhắc ngón tay trong clip không người; vô hại vì đã có "no people, no hands", chỉ nên bỏ ở reel sau.

## Máy local phải kiểm khi tạo clip và tải ảnh (ghi vào `gemini-tai-ve.md`)
- Tạo đúng 4 video theo tệp (k_thuoc, k_chip, k_ong, k_dem), mỗi tệp MỘT lần, dán nguyên prompt của tệp đó; `tai_nguyen.py --gemini` liệt kê theo khóa (18 dòng) nhưng các khóa cùng tệp dùng chung một video.
- k_thuoc: thước không có chữ số, chữ cái ở bất kỳ khung nào (điều kiện 6); lưng máy, cụm camera không logo, không chữ; cụm camera và đoạn thước sát nó còn trọn sau khi cắt x 0,07-0,93, y 0-0,86 và không nằm dưới chữ to "Cảm biến 1 inch?" (khoảng y 0,17-0,25 khung gốc); trong 2 giây đầu thước đã nằm cạnh camera; ở đoạn cuối thước phải rời khung.
- k_chip: chip, khay, tấm lót không chữ, không số, không logo; không có điện thoại ở bất kỳ giây nào (nền thẻ Sony); không găng tay biến dạng.
- k_ong: máy quay cổ không bảng tên, huy hiệu, chữ, số, năm (máy quay cổ thật hay có bảng tên hãng: thấy là báo lại); ống thủy tinh không nhãn; không người, không tay, không điện thoại. Sau `--xep-lien`, khung giữa d_ong phải là ống thủy tinh thấy trọn chiều dài (không phải ống kính máy quay), khung giữa d_mat là đầu ống nhìn thẳng thấy trọn vành ngoài; ống không nằm dưới chữ to "Từ ống thu hình". Gemini lệch mốc thì dời tu/den nối tiếp (chỉ đổi `tu` của d_may hoặc mốc trong chuỗi) cho đúng, không tạo lại.
- k_dem: hai màn hình sáng suốt, chỉ ảnh phố đêm, không chữ, không biểu tượng; hai máy còn trọn sau khi cắt hai mép; từ 7,4 giây trở đi không còn điện thoại, tay, chip; nếu máy chưa ra khỏi khung tới 7,4 thì dời `nen.tu` tới khung đầu tiên không còn máy và tăng `cham` cho (10 − tu) × cham vẫn từ 6,2 trở lên.
- Mọi clip: cắt logo ngôi sao (x 0,07-0,93, y 0-0,86), đo rớt khung `lam_muot_clip.py <clip> --do`, xem khung đầu, giữa, cuối mỗi đoạn tu/den so với SEGMENTS; tay đủ 5 ngón.
- c_hpu: mở lại trang Samsung trước khi tải; tải ảnh key visual, cắt bỏ hết chữ; không dùng ảnh khác của trang. Không tải `File:Vidicon tube.jpg`.
- Sau khi thu giọng: `kiem_chuyen_dong.py ../cam-bien-1-inch-reel` rồi `--xep-lien`; `phu_hinh.py` không báo "nền vượt 10 giây" (v_hpu đang sát 9,5 đến 9,7: báo thì tăng `cham`); khung giữa từng thẻ và sơ đồ không có chữ đè chữ.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

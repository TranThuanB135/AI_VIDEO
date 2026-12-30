# Đối chiếu kế hoạch hình trước khi tạo clip (whatsapp-hau-luong-tu-reel), VÒNG 2

Mã kế hoạch: 813465bcdd

Vòng 2, 30/12/2026. Người duyệt không viết kịch bản hay kế hoạch này, không ghi vòng 1. Đã đọc `doi-chieu-truoc.md` vòng 1 (mã af0b433814, SỬA), rồi duyệt lại toàn bộ như mới.
Đã đọc: SKILL video-ngan mục 0b, 0c (luật 1 đến 9), 1 đến 4; `references/dung-hinh.md` mục 4B (cắt logo Gemini: giữ x 0,07 đến 0,93, y 0 đến 0,86; "yêu cầu chủ thể nằm trong 80% phía trên"); skill `prompt-video-chi-tiet`; `de-tai.md` (điều kiện 1 đến 11); `script.py` (SAY, SHOW, cut, `at=`, mã kịch bản 6357d1ac7a, `duyet.md` vòng 2 ĐẠT); `tai-nguyen.json` (prompt đầy đủ 4 clip Gemini g_dien_thoai, g_hop, g_kho, g_may_tinh; `video.tu/den` từng khóa; `phu` v_giai, v_muon, v_chot); `doc/canh/whatsapp_hau_luong_tu.py` (giống hệt `canh-de-xuat/`); `doi-chieu-truoc-bang.md` (mã 813465bcdd, khớp `khop_hinh.py --ma-kh`); `giao-may.md`; `doc/reel.js` (cách chiếu cut: clip chạy từ khung đầu của đoạn tu/den tại mốc `at`, bỏ phần dài hơn khe, giữ khung cuối nếu ngắn hơn; chồng mờ 0,3 giây dùng tiếp hình cũ), `doc/phu_hinh.py` (nền thẻ dùng `tu` + (khe + 0,4)/`cham`), `doc/player.html` (chữ to ở top 376, cỡ 76; phụ đề đáy 430).
Đã tự dựng thử: khe từng cut theo luật của `reel.js` (0,4 giây lặng đầu, 0,296 giây một tiếng, ngắt trong `say`, 0,3 giây lặng cuối câu, 0,6 giây trước mục kết, 1,2 giây cuối phim; thử thêm nhịp chậm 0,32 giây một tiếng); khung wa_chat_khoa ở giây 0,2, 0,6, 1,2 và wa_chep_tu ở 0,3, 0,9, 1,5, 2,2, 3,0 có lớp tối của engine, chữ to và phụ đề đè lên; ba thẻ `phu` (canh_chu) ở giây 3 có chữ to của câu đè lên. Commons không mở được từ máy mây (proxy chặn commons.wikimedia.org và upload.wikimedia.org): hai ảnh máy lượng tử chưa xem bằng mắt.

## Lỗi vòng 1: đã sửa chưa
| Lỗi vòng 1 | Trạng thái vòng 2 |
|---|---|
| 1. d_dem sai chủ thể ở câu 4 | ĐÃ SỬA. Thứ tự cut: d_may, d_cham ("máy tính thường"), d_dem ("bó tay"), cm_ibm ("lượng tử đủ"), v_giai ("một ngày"). Máy thường bế tắc ở "bó tay"; hình máy lượng tử ở "máy tính lượng tử đủ mạnh"; d_may, d_cham, d_dem liền nhau đúng thứ tự nguồn (0 đến 1,5, 1,5 đến 2,4, 2,4 đến 4,4). |
| 2. c_bui lặp hình với b_khoa, b_kep | ĐÃ SỬA. Prompt g_kho 2,4 đến 4,5: góc thấp từ sàn nhìn lên cả kệ, hộp nhỏ trong khung, vệt nắng trượt, "NO close-up of any padlock"; CONTINUITY ghi "seen here at medium and wide distance only". Bỏ hẳn b_kep (macro ổ khóa bạc). |
| 3. a_go có thể ra chữ méo trên bàn phím ở khung 0,1 giây | SỬA CHƯA ĐÚNG (lỗi 1 dưới đây). Bàn phím đã ra khỏi khung, nhưng câu thay vào đặt hai ngón cái "at the bottom edge of the frame": đúng phần đáy bị cắt khi bỏ logo Gemini. |
| 4. Thẻ v_chot chép câu 7 đang lỗi | ĐÃ SỬA. Thẻ "Nên nhớ / ứng dụng phải / đổi khóa ngay / tin nhắn bị chép hôm nay / có thể bị mở mai sau", `at='vì tin nhắn'` khớp lời câu 7 mới. |
| 5. cm_tulanh có thể là hình dựng 3D | ĐÃ SỬA phần chữ: `research.md`, `minh_hoa`, `giao-may.md` ghi "chưa rõ ảnh chụp hay hình dựng 3D", dòng hiện đổi thành "Hình: ...". Việc mở trang Commons để kết luận còn cho máy local (mục cuối). |
| Gợi ý 1 a_gui đổi góc | ĐÃ LÀM: góc thấp bên cạnh ngang mặt bàn. |
| Gợi ý 2 g_may_tinh "night" | ĐÃ LÀM: "dusk". |
| Gợi ý 3 nét vẽ wa_chep_tu | ĐÃ LÀM. Khung dựng thử: đường chấm đi phía trên, dừng ở miệng ngăn, không cắt nhãn "Chép: 2026" hay mặt ngăn đóng; thư nằm trong lòng ngăn (x 658 đến 922); ngăn kéo ra thẳng phía trước. Còn một chỗ nhỏ không chặn: nhãn "bản chép" bị vài chấm của đường chấm chạy qua ở giây 0,7 đến 0,9. |
| Gợi ý 4 bỏ tiếng Việt, số điều kiện khỏi prompt | ĐÃ LÀM: 4 prompt toàn tiếng Anh, không "condition N". |
| Gợi ý 5 tìm kho Pixabay, Pexels | Ghi ở `tim_co_san` là chưa mở được; để máy local tìm trước khi tạo (không chặn). |

## Bảng từng khóa

Khe tính theo luật `reel.js` ở nhịp 0,296 giây một tiếng (số trong ngoặc: khe ước; đoạn nguồn).

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_go | Câu 1: "Chào các bạn," (0 đến 1,4; nguồn 1,8) | g_dien_thoai 0 đến 1,8: cận từ trên, hai ngón cái gõ, bàn phím ra khỏi khung | LỆCH | Khớp lời và điều kiện 7 trên giấy, nhưng prompt đặt "the thumbs move as if typing at the bottom edge of the frame". Engine cắt bỏ 14% đáy mọi khung Gemini (y 0,86 đến 1) để bỏ logo, phần còn lại ở đáy nằm dưới phụ đề và lớp tối: ngón cái gần như chắc bị cắt hoặc bị che. Khung 0,1 giây thành màn hình bong bóng không có tay, gần đứng yên: trượt mục 3.3 của `duyet-kich-ban` và điều kiện 7 ("tay người đang nhắn tin"); tạo lại thì tốn lượt. Sửa prompt (lỗi 1) |
| s_khoa | Câu 1: "tin nhắn đã mã hóa," (1,5; cảnh 1,9) | Code wa_chat_khoa: nền xám nhạt, bong bóng trắng xám, ổ khóa xanh bật lên ở 0,3 giây, viên "đã mã hóa đầu cuối" ở 0,6 giây | ĐẠT | Đã xem khung có lớp tối, chữ to "Đã mã hóa rồi?" (y 376 đến 461) và phụ đề: không chữ đè chữ, bong bóng từ y 560, viên chữ y 1150 đến 1240, phụ đề từ y 1330; không logo, không giống WhatsApp |
| a_gui | Câu 1: "sao WhatsApp còn mã hóa chống" (1,8; nguồn 2,1) | g_dien_thoai 1,8 đến 3,9: góc thấp bên cạnh, ngón cái bấm vùng gửi tròn xám trơn, bong bóng mới trượt lên | ĐẠT | Khớp ý gửi tin, khác góc a_go. Vùng gửi trên điện thoại thật ở thấp: câu khung chung của lỗi 1 giữ nó trong 80% phía trên |
| cm_tulanh | Câu 1: "máy tính lượng tử?" (1,4) | Commons `Dilution Fridge with Quantum Processors Enclosed 008 8K.png`, OJB Quantum, CC BY 4.0, dòng "hien" | ĐẠT (kiểm khi tải) | Đúng chữ "máy tính lượng tử", không tên hãng, ảnh tĩnh dưới 1,5 giây có zoom. Chưa xem bằng mắt; ảnh vuông 7860 cắt dọc 9:16 giữ dải giữa |
| b_thu | Câu 2: "Tin nhắn mã hóa" (1,2; nguồn 1,2) | g_hop 0 đến 1,2: tay đưa lá thư giấy kem vào hộp thép trơn | ĐẠT | Đúng ẩn dụ; nối liền b_khoa, đoạn bằng khe |
| b_khoa | Câu 2: "giống lá thư khóa kín." (1,7; nguồn 2,1) | g_hop 1,2 đến 3,3: cận mặt trước, đóng nắp, bấm ổ khóa đồng | ĐẠT | Đúng "khóa kín"; 0,3 giây đuôi cho chồng mờ |
| a_ban | Câu 3: "Theo Meta, công ty của WhatsApp," (2,0; nguồn 2,2) | g_dien_thoai 7,8 đến 10: đẩy chậm từ trên xuống điện thoại nằm cạnh laptop, màn hình sáng bong bóng trung tính | ĐẠT | Lời nói về Meta, công ty của ứng dụng; hình là ứng dụng nhắn tin trung tính (không được vẽ logo, nên đây là cách khớp hợp lý). Cùng bàn, cùng máy với a_web nhưng cách 24 giây, khác hành động (nằm yên, nhìn từ trên so với tay đặt máy xuống, thấy cả hai màn hình): chấp nhận |
| s_tu | Câu 3: "thư khóa kín vẫn có thể bị chép hôm nay," (3,0; cảnh 3,4) | Code wa_chep_tu: thư có ổ khóa, bản chép bay vào ngăn tủ, nhãn "Chép: 2026", "Ngày mở: ?" | ĐẠT | Đúng "chép hôm nay, chờ ngày mở"; điều kiện 10. Khung dựng thử với chữ to "Chép trước, mở sau" và phụ đề: không đè chữ (hình y 535 đến 1250) |
| c_ke | Câu 3: "cất đi, chờ ngày mở được." (2,0; nguồn 2,4) | g_kho 0 đến 2,4: cảnh trung, tay đặt hộp khóa lên kệ giữa các hộp giống hệt | ĐẠT | Đúng "cất đi, chờ" |
| d_may | Câu 4: "Ổ khóa là bài toán" (1,5; nguồn 1,5) | g_may_tinh 0 đến 1,5: máy tính bàn ban ngày, màn hình xanh đậm, ổ khóa trắng, thanh tiến độ gần trống | ĐẠT | Màn hình sáng, có nội dung, không chữ; nối liền d_cham |
| d_cham | Câu 4: "máy tính thường" (0,9; nguồn 0,9) | g_may_tinh 1,5 đến 2,4: cận thanh tiến độ nhích rất chậm | ĐẠT | Đúng chữ; nối liền d_dem |
| d_dem | Câu 4: "bó tay, nhưng máy tính" (1,7; nguồn 2,0) | g_may_tinh 2,4 đến 4,4: góc bên cửa sổ, chạng vạng, thanh vẫn gần trống | ĐẠT | Đúng "bó tay". Ba chữ "nhưng máy tính" rơi trên máy thường, hình máy lượng tử vào ở "lượng tử đủ": chấp nhận (dời sớm hơn thì ảnh tĩnh quá 1,5 giây) |
| cm_ibm | Câu 4: "lượng tử đủ mạnh," (1,2) | Commons `IBM Quantum System One.jpg`, OJB Quantum, CC BY 4.0, "Photo of an IBM Quantum System One", zoom vào lõi | ĐẠT (kiểm khi tải) | Đúng chữ; lời không nói máy của ai. Phải xem khung dọc sau cắt không còn chữ "IBM" (điều kiện 9) và không trông giống cm_tulanh |
| v_giai | Câu 4: "một ngày nào đó, có thể giải." (2,3) | Thẻ chữ "Một ngày nào đó / máy tính lượng tử / đủ mạnh / có thể giải", nền g_may_tinh từ 4,4 | ĐẠT | Đúng lời, đúng độ chắc ("someday"), không năm. Dựng thử: thẻ tối che gần hết nền (x 48 đến 1032, y 410 đến 1250); chữ to "Khóa là bài toán" nằm ngang mép trên thẻ, không đè chữ trong thẻ (chữ thẻ từ y 690), giống bố cục các reel trước |
| c_bui | Câu 5: "Tin nhắn đã bị chép thì" (1,8; nguồn 2,1) | g_kho 2,4 đến 4,5: góc thấp từ sàn nhìn lên cả kệ hộp khóa, vệt nắng trượt, bụi bay, không cận ổ khóa | ĐẠT | Khác cỡ cảnh với b_khoa, b_them, c_ke; đúng "tin nhắn đã bị chép nằm đó, thời gian trôi" |
| v_muon0 | Câu 5: "nâng cấp sau" (0,9) | Thẻ chữ "tin nhắn đã bị chép / nâng cấp sau", nền g_may_tinh từ 7,2 | ĐẠT | Đúng N1 |
| v_muon1 | Câu 5: "không gỡ lại được." (1,4) | Thêm dòng "không gỡ lại được" | ĐẠT | Đúng N1. Nền cùng cảnh màn hình chạng vạng với v_giai (cách 1,8 giây) nhưng thẻ tối che gần hết nền: không thành lặp hình |
| b_them | Câu 6: "WhatsApp giữ khóa cũ, gắn thêm khóa chống lượng tử," (3,2; nguồn 3,5) | g_hop 3,3 đến 6,8: cảnh trung góc thấp bên cạnh, tay gắn ổ khóa bạc vào móc thứ hai cạnh ổ đồng | ĐẠT | Một hành động cho "giữ khóa cũ, gắn thêm khóa"; khác cỡ cảnh với b_khoa |
| a_rieng | Câu 6: "trước hết cho chat riêng trên" (1,8; nguồn 1,8) | g_dien_thoai 3,9 đến 5,7: qua vai, cuộc chat hai người, bong bóng trái phải | ĐẠT | Đúng "chat riêng" (one-to-one); nối liền a_web |
| a_web | Câu 6: "điện thoại và web." (2,0; nguồn 2,1) | g_dien_thoai 5,7 đến 7,8: đặt điện thoại xuống cạnh laptop mở cửa sổ chat trơn trong khung trình duyệt chung | ĐẠT | Đúng phạm vi N1; không logo. Đuôi chồng mờ thiếu khoảng 0,2 giây theo ước: dưới ngưỡng, đo lại sau giọng |
| v_chot0 | Câu 7: "Ứng dụng phải đổi khóa ngay," (1,8) | Thẻ "Nên nhớ / ứng dụng phải / đổi khóa ngay", nền g_kho từ 4,5, chậm 1,2 | ĐẠT | Khớp lời mới; dựng thử: chữ vừa thẻ, không đè |
| v_chot1 | Câu 7: "vì tin nhắn bị chép hôm nay có thể bị mở mai sau." (4,4) | Thêm "tin nhắn bị chép hôm nay / có thể bị mở mai sau" | ĐẠT | Khớp lời |
| b_chao | Câu 8: "Hẹn gặp lại các bạn nhé." (3,1; nguồn 3,2) | g_hop 6,8 đến 10: máy nâng lên nhìn thẳng từ trên xuống, hộp hai ổ khóa nằm yên | ĐẠT | Khép ẩn dụ; góc từ trên khác mọi cảnh hộp khác |

Quy định chung đã kiểm cho cả 4 prompt Gemini: đủ TITLE, PURPOSE, SCENE, SUBJECT AND ACTION, SEGMENTS, CAMERA, LIGHT AND COLOR, STYLE (photorealistic live-action, không 3D, CGI, hoạt hình), REALISM (5 ngón, da, thiết bị không logo, kim loại, giấy), RULES FOR EVERY FRAME, MUST NOT APPEAR (logo thật, chữ giả, chữ số đọc được, chữ Trung, watermark, ngón thừa); một cảnh quay liền 10 giây; mốc SEGMENTS trùng đúng tu/den từng khóa (g_dien_thoai 0/1,8/3,9/5,7/7,8/10; g_hop 0/1,2/3,3/6,8/10; g_kho 0/2,4/4,5/10; g_may_tinh 0/1,5/2,4/4,4/10). Màn hình đang dùng sáng suốt và có nội dung. Không nhân vật Nhi, Khoa (không câu nào nói về một người dùng; chỉ bàn tay): đúng 0b. Không logo, chữ hãng; không chép giao diện WhatsApp. Không ép dáng máy (luật 8).

## Lặp hình theo nội dung (liệt kê đủ 23 hình)
1 a_go tay gõ, cận từ trên; 2 s_khoa màn chat vẽ code có ổ khóa; 3 a_gui góc thấp bấm gửi; 4 cm_tulanh tủ lạnh pha loãng (Commons); 5 b_thu đưa thư vào hộp; 6 b_khoa cận bấm ổ đồng; 7 a_ban điện thoại nằm cạnh laptop, nhìn từ trên; 8 s_tu sơ đồ chép vào tủ; 9 c_ke tay đặt hộp lên kệ; 10 d_may máy tính bàn ban ngày; 11 d_cham cận thanh tiến độ; 12 d_dem chạng vạng góc bên; 13 cm_ibm IBM Quantum System One (Commons); 14 v_giai thẻ chữ; 15 c_bui góc thấp cả kệ, vệt nắng; 16, 17 v_muon0, v_muon1 thẻ chữ; 18 b_them cảnh trung gắn ổ thứ hai; 19 a_rieng qua vai chat hai người; 20 a_web đặt máy cạnh laptop; 21, 22 v_chot0, v_chot1 thẻ chữ; 23 b_chao từ trên xuống hộp hai ổ.
- Hộp thép có ổ khóa còn 6 cảnh (b_thu, b_khoa, c_ke, c_bui, b_them, b_chao) cộng nền mờ v_chot: khác nhau rõ về hành động và cỡ cảnh: cận đưa thư vào hộp mở / cận mặt trước bấm ổ đồng / cảnh trung tay đặt hộp lên kệ / góc thấp cả kệ, hộp nhỏ, không cận ổ / cảnh trung góc bên gắn ổ bạc / toàn cảnh từ trên, hộp nằm yên. Không còn hai cảnh macro ổ khóa nào (vòng 1 có ba). ĐẠT.
- Điện thoại có bong bóng: a_go, s_khoa (vẽ), a_gui (câu 1), a_ban (câu 3), a_rieng, a_web (câu 6): khác góc từng cảnh. a_ban và a_web cùng bàn, cùng laptop, cách 24 giây, khác hành động và góc: chấp nhận.
- Máy tính thường: d_may, d_cham, d_dem liền nhau một chuỗi, khác cỡ cảnh; nền v_giai, v_muon là cùng màn hình chạng vạng nhưng bị thẻ tối che gần hết: chấp nhận.
- Hai ảnh máy lượng tử Commons: cm_tulanh (tủ lạnh pha loãng để trần, các tầng mạ vàng, dây ruy băng; có thể là hình dựng 3D) ở câu 1 và cm_ibm (ảnh chụp System One, khối kính, khung đen, có lõi bên trong) ở câu 4, cách khoảng 15 giây. Theo mô tả là khác hình; zoom 1,1 lên 1,25 của cm_ibm vào lõi có thể làm nó giống "chùm vàng" của cm_tulanh: máy local xem cạnh nhau khi tải (mục cuối).
- `check.py`: không hai khóa dùng chồng một đoạn nguồn, 0 lưu ý chỗ nối.

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

Đã tự tính lại theo khe ước thật (`reel.js` chiếu từ `tu`, bỏ phần dài hơn khe; nền thẻ dùng `tu` + (khe + 0,4)/`cham` theo `phu_hinh.py`). Hình liền nhau cùng video gốc (b_thu-b_khoa, d_may-d_cham-d_dem, a_rieng-a_web) có đoạn bằng khe, không phần dư giữa hai cut; hình cuối chuỗi có 0,3 giây đuôi cho chồng mờ, không cảnh nào lặp. Không đoạn nguồn nào ngắn hơn khe quá 0,4 giây (lớn nhất: a_ban, a_web thiếu khoảng 0,1 đến 0,2 giây ở đuôi chồng mờ).

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| g_dien_thoai.mp4 | 10,0 (a_go 0 đến 1,8; a_gui 1,8 đến 3,9; a_rieng 3,9 đến 5,7; a_web 5,7 đến 7,8; a_ban 7,8 đến 10) | 0 (a_go dư khoảng 0,1 giây) | ĐẠT |
| g_hop.mp4 | 10,0 (b_thu, b_khoa, b_them, b_chao) | 0 (b_khoa, b_them dư dưới 0,1 giây) | ĐẠT |
| g_kho.mp4 | 10,0 (c_ke, c_bui; 4,5 đến khoảng 10,0 nền v_chot ở chậm 1,2) | 0 | ĐẠT |
| g_may_tinh.mp4 | 10,0 (d_may, d_cham, d_dem; 4,4 đến khoảng 7,1 nền v_giai; 7,2 đến khoảng 9,9 nền v_muon) | khoảng 0,1 đến 0,2 | ĐẠT |

Tổng 4 video Gemini Pro 10 giây, 0 credit Flow dự kiến. Ở nhịp chậm hơn (0,32 giây một tiếng) nền v_muon và v_chot vượt 10 giây khoảng 0,1 giây (đứng khung dưới thẻ tối) và vài đuôi chồng mờ thiếu 0,1 đến 0,3 giây: đo lại sau giọng, không tạo clip mới.

## Điều kiện hình của de-tai.md
- Điều kiện 1: KHÔNG ÁP DỤNG, việc nguồn trong `research.md` (N1 mức T), không thuộc prompt; đã kiểm ở `duyet.md`: ĐẠT.
- Điều kiện 2: KHÔNG ÁP DỤNG, điều kiện về lời câu 1; đã kiểm ở `duyet.md`: ĐẠT.
- Điều kiện 3: KHÔNG ÁP DỤNG, điều kiện về lời; hình a_rieng (cuộc chat hai người) và a_web (điện thoại cạnh laptop) đúng phạm vi, không hình nhóm chat, cuộc gọi.
- Điều kiện 4: KHÔNG ÁP DỤNG, điều kiện về lời; trên hình không có năm máy lượng tử phá mã (v_giai "Một ngày nào đó", s_tu "Ngày mở: ?"; "Chép: 2026" là năm chép).
- Điều kiện 5: ĐẠT, cả 4 prompt (g_dien_thoai: a_go, a_gui, a_rieng, a_web, a_ban; g_hop: b_thu, b_khoa, b_them, b_chao; g_kho: c_ke, c_bui; g_may_tinh: d_may, d_cham, d_dem) có "this video EXPLAINS a mechanism calmly, it is NOT a hacker warning ... NO threatening mood"; một ẩn dụ (hộp thép, ổ khóa; ổ thứ hai là khóa lai).
- Điều kiện 7: LỆCH, prompt g_dien_thoai (a_go) có đủ màn hình sáng, nền xám trơn, bong bóng trắng và xám, "NO green bubbles", "NO app logo", ổ khóa và chữ thêm bằng code (s_khoa); nhưng "tay người đang nhắn tin" đặt ở "the bottom edge of the frame", phần bị cắt khi bỏ logo Gemini, nên điều kiện này không thấy được trên hình 0,1 giây. Sửa theo lỗi 1.
- Điều kiện 8: ĐẠT, cả 4 prompt ghi "NO WhatsApp logo, NO Meta logo, NO logo of any messaging app" và "Do NOT copy the WhatsApp interface: NO green chat bubbles, NO doodle or patterned chat wallpaper, NO top bar with contact name, round avatar and call icons, NO green send button"; màn chat vẽ bằng code s_khoa bố cục chung (đã xem khung).
- Điều kiện 9: ĐẠT phần prompt, cả 4 prompt ghi "Do NOT show any quantum computer in this video"; máy lượng tử chỉ là ảnh Commons đúng tệp (cm_tulanh, cm_ibm, tên tệp, OJB Quantum, CC BY 4.0, dòng "hien"); lời đọc không nói máy của ai. Còn phải làm khi tải: cm_ibm sau cắt không còn chữ "IBM".
- Điều kiện 10: ĐẠT, cả 4 prompt cấm "hooded person, skull, masked figure, thief, green 'matrix' code rain, scrolling hacker code, red alarm lights"; cảnh "ghi lại" là đồ họa code s_tu (thư khóa kín bay vào tủ lưu trữ, nhãn năm "Chép: 2026" bằng code), đã xem khung.
- Điều kiện 11: KHÔNG ÁP DỤNG, việc lập kế hoạch, không phải chữ trong prompt; đã kiểm thay: 23 hình khác nhau (`check.py` cần từ 17), mỗi câu có cảnh khớp lời, 4 clip Gemini 10 giây đều dùng đủ theo khe ước.

## Lỗi phải sửa
1. **a_go: ngón cái nằm trong vùng bị cắt** (`tai-nguyen.json`, prompt của g_dien_thoai; prompt này chép giống nhau ở cả 5 mục a_go, a_gui, a_rieng, a_web, a_ban: sửa đủ cả 5, giữ 5 bản giống hệt).
   (a) Thay nguyên đoạn
   `0-1.8 s close-up from slightly above, framed on the upper two thirds of the lit screen and the two thumbs: the thumbs move as if typing at the bottom edge of the frame, the on-screen keyboard area is cropped out of the frame or very softly out of focus (no keys and no letters visible), only the neutral bubbles are sharp;`
   bằng
   `0-1.8 s close-up from slightly above on the lit screen and the two thumbs: the two thumbs are clearly visible in the MIDDLE of the frame, just below the chat bubbles, moving as if typing; the on-screen keyboard below the thumbs is very softly out of focus (no keys and no letters visible), only the neutral bubbles and the thumbs are sharp;`
   (b) Chèn ngay trước chữ `STYLE (always):` của prompt này câu
   `FRAMING (always): keep the hands, thumbs, phone screens and every object that matters inside the upper 80% of the frame and away from the left and right edges; the bottom 15% and the side edges of every frame are cropped away in the edit. `
   (Nên chèn đúng câu đó vào cả 3 prompt còn lại g_hop, g_kho, g_may_tinh trong cùng lượt sửa, theo `dung-hinh.md` mục 4B; với ba prompt đó là gợi ý, không chặn.)
   (c) Sửa `minh_hoa` a_go thành "cận từ trên: hai ngón cái thấy rõ ở giữa khung ngay dưới bong bóng, đang gõ; bàn phím nhòe hẳn bên dưới (không thấy phím, không chữ); bong bóng trắng và xám trung tính (giây 0 của reel; khe ước 1,5 giây; 0,3 giây cuối đoạn, 1,5 đến 1,8, là đuôi cho chồng mờ)" và câu tương ứng trong `script.py` `mo_dau_canh`, `research.md` mục Hình, `giao-may.md` mục 2 (dòng g_dien_thoai và dòng kiểm "giây 0 đến 1,8") cho khớp. Sửa `mo_dau_canh` không đổi mã kịch bản (mã chỉ tính từ `say`), `duyet.md` vòng 2 vẫn hiệu lực; không sửa chữ nào của `say`/`show`.
   Rồi chạy `python khop_hinh.py ../whatsapp-hau-luong-tu-reel --ke-hoach` (mã kế hoạch mới) và giao subagent mới duyệt `doi-chieu-truoc.md` vòng 3. Không đổi tu/den, không đổi số giây dùng.

## Gợi ý (không chặn; sửa prompt thì mã kế hoạch đổi, phải chạy lại `--ke-hoach` và duyệt lại)
1. Prompt g_dien_thoai 3,9 đến 5,7 "over-the-shoulder view from behind": AI có thể vẽ gáy, tóc, tai; chấp nhận nếu không thấy mặt. Có thể thêm "only the shoulder and the hand are in frame, no head".
2. Gemini thường không giữ đúng mốc 5 đoạn trong 10 giây. Khi tải về, nếu một đoạn lệch mốc thì dời tu/den trong clip (xep_lien) cho khớp lời, không tạo lại.
3. wa_chep_tu: nhãn "bản chép" bị vài chấm của đường chấm chạy qua ở giây 0,7 đến 0,9; có thể vẽ nhãn sau đường chấm hoặc dời nhãn xuống 20 px.
4. `tim_co_san`: máy local có mạng nên tìm Pixabay, Pexels (tay nhắn tin, kệ lưu trữ) trước khi tạo, theo quy định.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

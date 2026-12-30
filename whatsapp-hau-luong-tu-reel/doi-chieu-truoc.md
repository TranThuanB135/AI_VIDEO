# Đối chiếu kế hoạch hình trước khi tạo clip (whatsapp-hau-luong-tu-reel), VÒNG 3

Mã kế hoạch: 3429ad0f83

Vòng 3, 30/12/2026. Người duyệt không viết kịch bản hay kế hoạch này, không ghi vòng 1 hay vòng 2, đọc trong bối cảnh mới.
Đã đọc: `doi-chieu-truoc.md` vòng 2 (mã 813465bcdd, SỬA: lỗi 1 a_go, gợi ý 1 đến 4) và kiểm từng mục; SKILL `video-ngan` mục 0b, 0c (luật 1 đến 9); SKILL `prompt-video-chi-tiet`; `video-ngan/references/dung-hinh.md` mục 4B (cắt logo Gemini: giữ x 0,07 đến 0,93, y 0 đến 0,86) và 4C; `doc/reel.js` (cut chiếu clip từ khung đầu của đoạn tu/den; khe = tới lúc cut sau vào; cut đầu gồm 0,4 giây lặng đầu; chồng mờ 0,3 giây); `doc/kiem_chuyen_dong.py` (`xep_lien`); `doc/phu_hinh.py`; `de-tai.md` (điều kiện 1 đến 11); `script.py` (cuts, `at=`, head, `mo_dau_canh`; mã kịch bản 6357d1ac7a, `duyet.md` ĐẠT); `tai-nguyen.json` (prompt đầy đủ 4 clip Gemini g_dien_thoai, g_hop, g_kho, g_may_tinh; tu/den; `phu` v_giai, v_muon, v_chot); `doi-chieu-truoc-bang.md` (mã 3429ad0f83, khớp `khop_hinh.py --ma-kh`); `giao-may.md`; `research.md` mục Hình; `doc/canh/whatsapp_hau_luong_tu.py` (giống hệt `canh-de-xuat/`, đã `diff`).
Khe ước: tự mô phỏng `reel.js` ở 0,296 và 0,318 giây một tiếng (nhịp đo trên reel RAM đã thu); đối chiếu với bảng khe của vòng 2. **Chưa xem clip thật** (chưa tạo).

## Lỗi vòng 2: đã sửa chưa
| Lỗi vòng 2 | Trạng thái vòng 3 |
|---|---|
| 1(a). a_go: ngón cái "at the bottom edge of the frame" (vùng bị cắt) | ĐÃ SỬA đúng chữ: đoạn 0-1.8 nay là "close-up from slightly above on the lit screen and the two thumbs: the two thumbs are clearly visible in the MIDDLE of the frame, just below the chat bubbles, moving as if typing; the on-screen keyboard below the thumbs is very softly out of focus (no keys and no letters visible), only the neutral bubbles and the thumbs are sharp;". Đủ ở cả 5 mục a_go, a_gui, a_rieng, a_web, a_ban (một chuỗi giống hệt). |
| 1(b). Câu FRAMING | ĐÃ CHÈN trước STYLE ở cả 4 prompt (g_dien_thoai bắt buộc; g_hop, g_kho, g_may_tinh làm luôn theo gợi ý). |
| 1(c). `minh_hoa` a_go, `mo_dau_canh`, `research.md`, `giao-may.md` | ĐÃ SỬA, khớp nhau ("hai ngón cái thấy rõ ở giữa khung ngay dưới bong bóng ... bàn phím nhòe hẳn bên dưới"); `giao-may.md` thêm dòng kiểm "sau khi cắt 14% đáy và hai mép ... vẫn còn trọn hai ngón cái". `say`, `show` không đổi (mã kịch bản 6357d1ac7a). tu/den không đổi. |
| Gợi ý 1 đến 4 | Không làm (không chặn); vẫn còn hiệu lực ở mục Gợi ý. |

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_go | Câu 1: "Chào các bạn," | g_dien_thoai 0 đến 1,8: cận từ trên, hai ngón cái ở GIỮA khung ngay dưới bong bóng trung tính, đang gõ; bàn phím nhòe | ĐẠT | Điều kiện 7 ("tay người đang nhắn tin") nay nằm giữa khung, ngoài vùng cắt 14% đáy; chuyển động từ khung 0; khe khoảng 1,2 đến 1,5 giây, đoạn 1,8 (0,3 đuôi chồng mờ) |
| s_khoa | Câu 1: "tin nhắn đã mã hóa," | Code wa_chat_khoa: bong bóng trung tính, ổ khóa bật lên, viên "đã mã hóa đầu cuối" | ĐẠT | Điều kiện 7, 8; đã dựng thử ở vòng 2, không đổi |
| a_gui | Câu 1: "sao WhatsApp còn mã hóa chống" | g_dien_thoai 1,8 đến 3,9: góc thấp bên cạnh, ngón cái bấm vùng gửi tròn xám trơn | ĐẠT | Khác góc a_go; FRAMING giữ vùng gửi trong 80% trên |
| cm_tulanh | Câu 1: "máy tính lượng tử?" | Ảnh Commons tủ lạnh pha loãng (OJB Quantum, CC BY 4.0) | ĐẠT (kiểm khi tải) | Điều kiện 9; chưa rõ ảnh chụp hay hình dựng (máy local mở trang tệp) |
| b_thu | Câu 2: "Tin nhắn mã hóa" | g_hop 0 đến 1,2: tay đưa lá thư kem vào hộp thép trơn | ĐẠT | Đúng ẩn dụ; liền b_khoa |
| b_khoa | Câu 2: "giống lá thư khóa kín." | g_hop 1,2 đến 3,3: cận mặt trước, đóng nắp, bấm ổ khóa đồng | ĐẠT | Đúng "khóa kín" |
| a_ban | Câu 3: "Theo Meta, công ty của WhatsApp," | g_dien_thoai 7,8 đến 10: điện thoại nằm cạnh laptop, nhìn từ trên, màn hình bong bóng trung tính | ĐẠT | Ứng dụng nhắn tin trung tính, không logo; khác hành động với a_web |
| s_tu | Câu 3: "thư khóa kín vẫn có thể bị chép hôm nay," | Code wa_chep_tu: bản chép bay vào ngăn tủ, "Chép: 2026", "Ngày mở: ?" | ĐẠT | Điều kiện 10 |
| c_ke | Câu 3: "cất đi, chờ ngày mở được." | g_kho 0 đến 2,4: tay đặt hộp khóa lên kệ giữa các hộp giống hệt | ĐẠT | Đúng "cất đi, chờ" |
| d_may | Câu 4: "Ổ khóa là bài toán" | g_may_tinh 0 đến 1,5: máy tính bàn ban ngày, ổ khóa trắng, thanh tiến độ gần trống | ĐẠT | Màn hình sáng, không chữ; liền d_cham |
| d_cham | Câu 4: "máy tính thường" | g_may_tinh 1,5 đến 2,4: cận thanh tiến độ nhích rất chậm | ĐẠT | Liền d_dem |
| d_dem | Câu 4: "bó tay, nhưng máy tính" | g_may_tinh 2,4 đến 4,4: góc bên cửa sổ, chạng vạng, thanh vẫn gần trống | ĐẠT | Đúng "bó tay" |
| cm_ibm | Câu 4: "lượng tử đủ mạnh," | Ảnh Commons IBM Quantum System One (CC BY 4.0), zoom vào lõi | ĐẠT (kiểm khi tải) | Khung dọc sau cắt không còn chữ "IBM" (điều kiện 9) |
| v_giai | Câu 4: "một ngày nào đó, có thể giải." | Thẻ chữ, nền g_may_tinh từ 4,4 | ĐẠT | Không năm (điều kiện 4) |
| c_bui | Câu 5: "Tin nhắn đã bị chép thì" | g_kho 2,4 đến 4,5: góc thấp từ sàn nhìn lên cả kệ, vệt nắng trượt, không cận ổ khóa | ĐẠT | Khác cỡ cảnh với các cảnh hộp khác |
| v_muon0 | Câu 5: "nâng cấp sau" | Thẻ chữ, nền g_may_tinh từ 7,2 | ĐẠT | Khớp lời |
| v_muon1 | Câu 5: "không gỡ lại được." | Thêm "không gỡ lại được" | ĐẠT | Khớp lời |
| b_them | Câu 6: "WhatsApp giữ khóa cũ, gắn thêm khóa chống lượng tử," | g_hop 3,3 đến 6,8: cảnh trung góc thấp, tay gắn ổ bạc vào móc thứ hai cạnh ổ đồng | ĐẠT | Một hành động cho "giữ khóa cũ, gắn thêm khóa" |
| a_rieng | Câu 6: "trước hết cho chat riêng trên" | g_dien_thoai 3,9 đến 5,7: qua vai, cuộc chat hai người | ĐẠT | Đúng phạm vi (điều kiện 3); liền a_web |
| a_web | Câu 6: "điện thoại và web." | g_dien_thoai 5,7 đến 7,8: đặt điện thoại cạnh laptop mở cửa sổ chat trơn | ĐẠT | Đúng phạm vi; không logo |
| v_chot0 | Câu 7: "Ứng dụng phải đổi khóa ngay," | Thẻ "Nên nhớ / ứng dụng phải / đổi khóa ngay", nền g_kho từ 4,5, chậm 1,2 | ĐẠT | Khớp lời |
| v_chot1 | Câu 7: "vì tin nhắn bị chép hôm nay có thể bị mở mai sau." | Thêm hai dòng | ĐẠT | Khớp lời |
| b_chao | Câu 8: "Hẹn gặp lại các bạn nhé." | g_hop 6,8 đến 10: nhìn thẳng từ trên xuống hộp hai ổ khóa nằm yên | ĐẠT | Khép ẩn dụ |

Lặp hình theo nội dung: như vòng 2 (23 hình khác nhau; 6 cảnh hộp thép khác hành động và cỡ cảnh; điện thoại có bong bóng ở 6 cảnh khác góc; hai ảnh máy lượng tử khác vật). Không lặp. Không logo WhatsApp, Meta, không chép giao diện WhatsApp (RULES FOR EVERY FRAME ở cả 4 prompt: không bong bóng xanh lá, không nền hoa văn, không thanh trên có tên, ảnh đại diện, nút gọi, không nút gửi xanh). Không nhân vật Nhi, Khoa (không câu nào nói về một người dùng): đúng 0b. Chữ to không đè chữ: như vòng 2 (cảnh code, thẻ và `head` không đổi).

Rủi ro cắt khung (14% đáy, 7% hai mép): a_go hai ngón cái ở giữa khung (đã sửa); a_gui vùng gửi trên điện thoại thật nằm thấp, câu FRAMING giữ nó trong 80% trên; a_web cần cả điện thoại và laptop trong bề ngang 0,07 đến 0,93; b_them hai ổ khóa treo ở móc phía trước hộp, cảnh trung nên nằm giữa khung; b_chao, c_bui, d_may là cảnh rộng, chủ thể giữa khung. Câu FRAMING ở g_hop, g_kho, g_may_tinh có nhắc "thumbs, phone screens" dù ba clip không có điện thoại; ba prompt này vốn đã có khối DEVICES chung và không có chữ hãng nào trên hình, nên một điện thoại lạc vào cũng không gây lỗi luật 8: không chặn.

## Mỗi clip 10 giây có dùng hết không

Hình liền nhau cùng video gốc (b_thu-b_khoa, d_may-d_cham-d_dem, a_rieng-a_web) có đoạn bằng khe, không phần dư giữa hai cut; mô phỏng `xep_lien` dời mốc dưới 0,1 giây ở nhịp 0,296 và dưới 0,2 giây ở nhịp 0,318: nội dung từng đoạn không trượt.

| Clip | Dùng | Mô phỏng (0,296 / 0,318) | Kết quả |
|---|---|---|---|
| g_dien_thoai.mp4 | 10,0 (a_go 0 đến 1,8; a_gui 1,8 đến 3,9; a_rieng 3,9 đến 5,7; a_web 5,7 đến 7,8; a_ban 7,8 đến 10) | vừa đủ ở 0,296; thiếu vài phần mười giây đuôi chồng mờ ở nhịp chậm (a_web, a_ban) | ĐẠT; đo lại sau giọng |
| g_hop.mp4 | 10,0 (b_thu, b_khoa, b_them, b_chao) | khoảng 9,7 / 10,2 (b_chao gồm 1,2 giây cuối phim) | ĐẠT; đuôi b_chao là cảnh tĩnh từ trên |
| g_kho.mp4 | 10,0 (c_ke, c_bui, nền v_chot 4,5 trở đi, chậm 1,2) | nền v_chot tới khoảng 9,5 / 9,9 | ĐẠT |
| g_may_tinh.mp4 | 10,0 (d_may, d_cham, d_dem; nền v_giai 4,4 đến khoảng 6,8; nền v_muon 7,2 đến khoảng 9,6 / 9,8) | không chồng, không vượt 10 | ĐẠT |

Không đoạn nguồn nào ngắn hơn khe ước quá 0,2 giây (`check.py`: "đoạn nguồn phủ khe" 0 lưu ý). Tổng 4 video Gemini Pro 10 giây, 0 credit Flow.

## Điều kiện hình của de-tai.md
- Điều kiện 1: KHÔNG ÁP DỤNG, việc nguồn trong `research.md` (N1 mức T), không thuộc prompt; đã kiểm ở `duyet.md`.
- Điều kiện 2: KHÔNG ÁP DỤNG, điều kiện về lời câu 1; đã kiểm ở `duyet.md`.
- Điều kiện 3: KHÔNG ÁP DỤNG, điều kiện về lời; hình a_rieng (cuộc chat hai người) và a_web (điện thoại cạnh laptop) đúng phạm vi, không hình nhóm chat hay cuộc gọi.
- Điều kiện 4: KHÔNG ÁP DỤNG, điều kiện về lời; trên hình không có năm máy lượng tử phá mã (v_giai "Một ngày nào đó", s_tu "Ngày mở: ?").
- Điều kiện 5: ĐẠT, cả 4 prompt (g_dien_thoai: a_go, a_gui, a_rieng, a_web, a_ban; g_hop: b_thu, b_khoa, b_them, b_chao; g_kho: c_ke, c_bui; g_may_tinh: d_may, d_cham, d_dem) có "this video EXPLAINS a mechanism calmly, it is NOT a hacker warning ... NO threatening mood"; một ẩn dụ (hộp thép, ổ khóa; ổ thứ hai là khóa lai).
- Điều kiện 7: ĐẠT, prompt g_dien_thoai (a_go): "the two thumbs are clearly visible in the MIDDLE of the frame, just below the chat bubbles, moving as if typing", màn hình "lit, a PLAIN light-grey background", bong bóng "white ... and light-grey", "NO green bubbles", "NO app logo", "NO padlock icon on the screen (the padlock icon and all text are added later in the edit by code)"; câu FRAMING giữ "thumbs, phone screens" trong 80% trên; ổ khóa vẽ code ở s_khoa.
- Điều kiện 8: ĐẠT, cả 4 prompt ghi "NO WhatsApp logo, NO Meta logo, NO logo of any messaging app" và "Do NOT copy the WhatsApp interface: NO green chat bubbles, NO doodle or patterned chat wallpaper, NO top bar with contact name, round avatar and call icons, NO green send button"; màn chat vẽ code s_khoa bố cục chung.
- Điều kiện 9: ĐẠT, cả 4 prompt ghi "Do NOT show any quantum computer in this video"; máy lượng tử chỉ là ảnh Commons đúng tệp (cm_tulanh, cm_ibm); lời không nói máy của ai. Khi tải: cm_ibm sau cắt không còn chữ "IBM".
- Điều kiện 10: ĐẠT, cả 4 prompt cấm "hooded person, skull, masked figure, thief, green 'matrix' code rain, scrolling hacker code, red alarm lights"; cảnh "ghi lại" là đồ họa code s_tu, nhãn năm bằng code.
- Điều kiện 11: KHÔNG ÁP DỤNG, việc lập kế hoạch, không phải chữ trong prompt; đã kiểm thay: 23 hình khác nhau, mỗi câu có cảnh khớp lời, 4 clip Gemini 10 giây đều dùng đủ.

## Gợi ý (không chặn; sửa prompt thì mã kế hoạch đổi, phải chạy lại `--ke-hoach` và duyệt lại)
1. Prompt g_dien_thoai 3,9 đến 5,7 "over-the-shoulder view from behind": AI có thể vẽ gáy, tóc, tai; chấp nhận nếu không thấy mặt.
2. wa_chep_tu: nhãn "bản chép" bị vài chấm của đường chấm chạy qua ở giây 0,7 đến 0,9 (đổi cảnh code không tốn lượt Gemini).
3. Câu FRAMING ở g_hop, g_kho, g_may_tinh có thể bỏ "thumbs, phone screens" nếu sau này còn sửa prompt vì lý do khác.

## Máy local phải kiểm khi tạo clip và dựng
- g_dien_thoai giây 0 đến 1,8 (giây 0 của reel, điều kiện 7): **hai ngón cái còn trọn sau khi cắt** x 0,07 đến 0,93, y 0 đến 0,86, nằm ngay dưới bong bóng; màn hình sáng nền xám trơn, bong bóng trắng và xám, không xanh lá, không chữ đọc được, không thấy phím có chữ. Ngón cái sát đáy hay bị cắt mất thì không dùng, báo lại.
- g_dien_thoai: không logo trên máy và laptop; không thanh trên có tên, ảnh đại diện, nút gọi; vùng gửi trơn không biểu tượng; a_web thấy cả hai màn hình sau khi cắt hai mép.
- g_hop: hộp, ổ khóa không chữ, không khắc; ở b_them ổ đồng vẫn ở chỗ cũ, ổ bạc gắn vào móc thứ hai; cả hai ổ còn trong khung sau khi cắt.
- g_kho: hộp không nhãn, không số; không người ngoài bàn tay ở đoạn đầu; không cận ổ khóa ở 2,4 đến 4,5.
- g_may_tinh: màn hình sáng suốt, chỉ ổ khóa trắng và thanh tiến độ, không chữ, không mã chạy.
- Mọi clip: cắt logo ngôi sao (x 0,07 đến 0,93, y 0 đến 0,86), đo rớt khung `lam_muot_clip.py <clip> --do`, xem khung đầu, giữa, cuối mỗi đoạn tu/den so với SEGMENTS; Gemini lệch mốc thì dời tu/den nối tiếp cho khớp lời, không tạo lại; mỗi prompt tạo đúng một lần.
- Ảnh Commons: mở trang tệp cm_tulanh (ảnh chụp hay hình dựng 3D) và cm_ibm (khung dọc không còn chữ "IBM"), xem hai ảnh cạnh nhau cho khỏi giống nhau.
- Sau khi thu giọng: `kiem_chuyen_dong.py` rồi `--xep-lien`; `phu_hinh.py` không báo nền vượt 10 giây (v_muon, v_chot sát nhất: tăng `cham` nếu báo); đuôi chồng mờ a_web, a_ban đo lại.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

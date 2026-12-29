# Đối chiếu kế hoạch hình trước khi tạo clip (pin-silicon-carbon-reel), VÒNG 2

Mã kế hoạch: 650b0dd476

Vòng 2, 29/12/2026. Người duyệt không viết kế hoạch này và không ghi vòng 1. Đã đọc `doi-chieu-truoc.md` vòng 1 (mã b1b28efbc4, SỬA), rồi duyệt lại toàn bộ như mới.
Đã đọc: SKILL video-ngan mục 0c (luật hình 1 đến 9); `references/quy-dinh-ai-hinh-video.md`; `de-tai.md` (điều kiện 7 đến 12); `script.py` (SAY, SHOW, cut, `at=`, mã kịch bản 1dcc82a60f, `duyet.md` vòng 2 ĐẠT); `tai-nguyen.json` (prompt đầy đủ 4 clip Gemini p_may, p_lab, p_bot, p_bb; `video.tu/den` từng khóa; `phu` v_so, v_honor, v_mah); `doc/canh/pin_silicon.py` và ảnh mockup si_cucam, si_phong ở giây 2,5; `doi-chieu-truoc-bang.md` (vừa chạy `khop_hinh.py --ke-hoach`, mã 650b0dd476).
Cột "Lời đang đọc" là phần chữ SHOW rơi vào hình đó theo `at=` của cut. Tu/den còn tạm (chưa có giọng).

## Lỗi vòng 1: đã sửa chưa
| Lỗi vòng 1 | Trạng thái vòng 2 |
|---|---|
| Lỗi 1, điều kiện 8: thẻ Honor đặt trên nền điện thoại AI (p_dem) | ĐÃ SỬA. Bỏ hẳn clip p_dem. `phu[v_honor.mp4].nen` nay là p_bot.mp4 từ 6,8 giây; prompt p_bot đoạn 6,8 đến 10 là "calm macro of the mixed powder resting in the dish ... (this part becomes the blurred backdrop for a text card)", PURPOSE p_bot ghi câu 6 và nền thẻ Honor. Không còn chữ Honor hay Magic V3 cạnh điện thoại AI. `research.md` Giới hạn 7 và `ghi_chu` khớp. |
| Lỗi 2: "the screen lights up" ở p_may đoạn 1,8 đến 3,6 | ĐÃ SỬA. Nay là "the screen stays lit with the large battery icon and a small charging bolt appears beside it". |
| Ghi chú 1: chia lại khe sau khi sửa lời, chạy lại `--ke-hoach` | ĐÃ LÀM. Bỏ câu 7 cũ: a_dat chuyển sang câu kết (vì sao số lớn mà máy mỏng), a_mong sang câu chào; 4 clip đều dùng 10,0 giây. |
| Ghi chú 2: a_la có thể bị vẽ cảnh xé cục pin túi | Chưa sửa. Không chặn (gợi ý 2 dưới). |
| Ghi chú 3: nền v_so là bọt biển đã phồng, hiện trước câu 5 | Giữ nguyên, và nay hợp lý: điều kiện 11 yêu cầu dùng cùng hình bọt biển cho ý "giữ được nhiều" (câu 4). Không chặn. |
| Ghi chú 4: chữ DEVICES và "Any phone screen ..." thừa ở p_bb, p_bot, p_lab | Chưa sửa. Không chặn, nhưng nên làm (gợi ý 1 dưới). |
| Ghi chú 5: tìm Pixabay, Pexels trước khi tạo | Chưa làm được (`tim_co_san` ghi máy mây không vào được). Nhắc lại. |

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_xoay | Câu 1: "Chào các bạn, pin" | p_may 0 đến 1,8: tay xoay điện thoại trơn rất mỏng sang cạnh bên, màn hình sáng biểu tượng pin | ĐẠT | Đúng vật câu 1 hỏi, chuyển động từ khung 0; không logo, không chữ số; chỉ bàn tay |
| a_sac | Câu 1: "silicon-carbon trên điện thoại mới" | p_may 1,8 đến 3,6: tay kia cắm dây sạc, màn hình vẫn sáng, hiện tia sạc cạnh biểu tượng pin | ĐẠT | Khớp lời; đã bỏ chữ "lights up" |
| a_pin | Câu 1: "khác pin thường ở chỗ nào?" | p_may 3,6 đến 5,4: cận thanh xanh trong biểu tượng pin đầy dần | ĐẠT | Đúng "pin"; màn hình sáng có nội dung, không số |
| a_cell | Câu 2: "Khác" | p_lab 0 đến 2,4: tay đeo găng nâng cục pin túi bạc trơn | ĐẠT | Dẫn vào bên trong pin; pin trơn, găng nitrile (điều kiện 10) |
| a_la | Câu 2: "ở cực âm, nơi xưa nay làm bằng than chì." | p_lab 2,4 đến 5,0: macro lá đồng phủ lớp đen mờ | ĐẠT | Đúng cực âm than chì. Rủi ro nhỏ ở gợi ý 2 |
| a_la2 | Câu 3: "Pin này vẫn là pin lithium-ion, chỉ" | p_lab 5,0 đến 7,4: nâng lá đồng phủ đen ra ánh sáng | ĐẠT | Giữ hình cực âm khi nói "vẫn là lithium-ion" |
| s_cucam | Câu 3: "thay một phần than chì bằng silicon." | Code si_cucam: "Cực âm", chú giải "than chì" (hạt đen), "silicon" (hạt xám viền vàng), 54 hạt đen, 6 hạt xám, "lá đồng" | ĐẠT | Đã xem mockup giây 2,5: đúng "thay một phần", khoảng một phần mười, chữ bằng code |
| a_xuc | Câu 4: "Trên lý thuyết, mỗi gam silicon nguyên chất" | p_bot 0 đến 2,4: thìa xúc bột xám đưa về máy quay | ĐẠT | Đúng "silicon nguyên chất"; đĩa không nhãn |
| v_so0 | Câu 4: "giữ được 4.200 mAh," | Thẻ thanh code "Trên lý thuyết, mỗi gam" + "silicon nguyên chất 4.200 mAh"; nền p_bb 7,6 đến 10 (bọt biển phồng nổi yên) | ĐẠT | Số khớp lời và N1; nền bọt biển "giữ được nhiều" đúng điều kiện 11 |
| v_so1 | Câu 4: "gấp hơn mười lần" | Thêm thanh "than chì 372 mAh" (frac 0,089) và huy hiệu "hơn 10 lần" | ĐẠT | Khớp lời; tỉ lệ thanh đúng 372/4.200 |
| a_den | Câu 4: "than chì." | p_bot 2,4 đến 4,2: đẩy gần đĩa bột than chì đen | ĐẠT | Đúng chữ "than chì" |
| a_bb0 | Câu 5: "Nhưng silicon như miếng bọt biển:" | p_bb 0 đến 2,6: thả bọt biển khô nén vào nước | ĐẠT | Đúng ẩn dụ; bọt biển không in chữ |
| a_bb1 | Câu 5: "giữ càng nhiều điện càng phồng," | p_bb 2,6 đến 5,0: bọt biển hút nước phồng to | ĐẠT | Đúng "càng phồng" |
| s_phong | Câu 5: "thể tích tăng khoảng 300 đến 400% khi nạp." | Code si_phong: "Khi nạp điện", hạt xám phồng to, hạt đen giữ nguyên, nhãn "thể tích tăng khoảng 300 đến 400%" | ĐẠT | Đã xem mockup giây 2,5: đúng số, đúng điều kiện 9 |
| a_bb2 | Câu 6: "Silicon phồng co mãi thì nhanh mất dung lượng," | p_bb 5,0 đến 7,6: bóp bọt biển co lại, thả ra lại phồng | ĐẠT | Đúng "phồng co mãi"; cùng một ẩn dụ. `check.py`: thiếu 0,2 giây so với khe ước, xem lại khi có giọng |
| a_tron | Câu 6: "nên hãng chỉ trộn ít:" | p_bot 4,2 đến 6,8: đổ thìa nhỏ bột xám vào đống bột đen lớn rồi trộn | ĐẠT | Đúng "chỉ trộn ít" |
| v_honor0 | Câu 6: "Honor ghi pin thế hệ ba trên máy gập Magic V3" | Thẻ chữ code "Honor ghi", "pin thế hệ ba", "máy gập Magic V3"; nền p_bot 6,8 đến 10: macro hỗn hợp bột đen lác đác hạt xám | ĐẠT | Điều kiện 8: thẻ chữ code trên nền vật liệu, không có điện thoại; nền cho thấy chính "ít silicon trong nhiều than chì" |
| v_honor1 | Câu 6: "có tới 10% silicon." | Thêm "tới 10% silicon", "ở cực âm" | ĐẠT | Đúng N2 và điều kiện 1 của `de-tai.md` |
| v_mah0 | Câu 7: "Khi xem máy, số mAh mới là lượng điện," | Thẻ chữ code "Khi xem máy", "số mAh", "= lượng điện"; nền p_may 7,8 đến 10: máy nằm trên bàn, màn hình sáng biểu tượng pin | ĐẠT | Chữ khớp lời; thẻ không có tên hãng nên nền điện thoại AI không phạm điều kiện 8 |
| v_mah1 | Câu 7: "còn silicon-carbon chỉ giải thích" | Thêm "silicon-carbon", "= số lớn mà máy vẫn mỏng" | ĐẠT | Khớp lời |
| a_dat | Câu 7: "vì sao số đó lớn mà máy vẫn mỏng." | p_lab 7,4 đến 10: tay đặt cục pin túi trơn vào khung máy mở, vừa khít, mỏng | ĐẠT | Đúng "số lớn mà máy vẫn mỏng"; khung máy trơn không logo, không chữ |
| a_mong | Câu 8: "Hẹn gặp lại các bạn nhé." | p_may 5,4 đến 7,8: máy nằm trên bàn, máy quay trượt thấp cho thấy thân rất mỏng | ĐẠT | Hình kết khép lại bằng chính chiếc máy mỏng ở câu 1 |

Quy định chung đã kiểm cho cả 4 prompt Gemini: đủ sáu ý (PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE photorealistic live-action, không 3D, CGI, hoạt hình), MUST NOT APPEAR có logo thật, chữ giả, chữ số đọc được, chữ Trung, watermark, ngón tay thừa; màn hình đang dùng (p_may) sáng suốt và có nội dung (biểu tượng pin), không chữ số; chữ và số vẽ bằng code (`phu_hinh.py`, `pin_silicon.py`); không nhân vật Nhi, Khoa (không câu nào nói về một người dùng, chỉ bàn tay); không sản phẩm thật; không nhãn "minh họa". Các mốc SEGMENTS trùng đúng tu/den từng khóa (p_may 0/1,8/3,6/5,4/7,8/10; p_lab 0/2,4/5,0/7,4/10; p_bot 0/2,4/4,2/6,8/10; p_bb 0/2,6/5,0/7,6/10). Ba thẻ `phu` có thời lượng chia `cham` vừa khớp phần nền còn lại (v_so 3,6/1,5 = 2,4 giây từ 7,6; v_honor 6,0/1,9 ≈ 3,2 giây từ 6,8; v_mah 5,0/2,3 ≈ 2,2 giây từ 7,8).

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| p_may.mp4 | 10,0 (a_xoay, a_sac, a_pin, a_mong; 7,8 đến 10 nền v_mah) | 0 | ĐẠT |
| p_lab.mp4 | 10,0 (a_cell, a_la, a_la2, a_dat) | 0 | ĐẠT |
| p_bot.mp4 | 10,0 (a_xuc, a_den, a_tron; 6,8 đến 10 nền v_honor) | 0 | ĐẠT |
| p_bb.mp4 | 10,0 (a_bb0, a_bb1, a_bb2; 7,6 đến 10 nền v_so) | 0 | ĐẠT |

Tổng 4 video Gemini Pro 10 giây (vòng 1 là 5), 0 credit Flow dự kiến.

## Điều kiện hình của de-tai.md
- Điều kiện 7: ĐẠT, prompt p_may (a_xoay, a_sac, a_pin, a_mong, nền v_mah) ghi tay xoay điện thoại "very thin" sang "edge view", màn hình "lit" chỉ hiện "a large simple battery icon", "NO digits, NO percentage, NO letters", "NO logo and NO brand name anywhere on it", "stays lit"; chữ mở đầu do engine vẽ, số mAh chỉ trên thẻ code.
- Điều kiện 8: ĐẠT, thẻ chữ v_honor0, v_honor1 vẽ bằng code (`phu[v_honor.mp4]`) trên nền p_bot.mp4 từ 6,8 giây; prompt p_bot đoạn 6,8 đến 10 ghi "calm macro of the mixed powder resting in the dish ... becomes the blurred backdrop for a text card"; không thẻ nào có chữ Honor hay Magic V3 đặt trên điện thoại AI.
- Điều kiện 9: ĐẠT, sơ đồ code s_cucam (si_cucam: đa số hạt đen than chì, 6 trên 60 hạt xám silicon, nhãn "Cực âm", "than chì", "silicon", "lá đồng" bằng code) và s_phong (si_phong: hạt xám phồng, hạt đen giữ nguyên, nhãn "thể tích tăng khoảng 300 đến 400%"); đã xem mockup.
- Điều kiện 10: ĐẠT, prompt p_lab (a_cell, a_la, a_la2, a_dat) ghi "plain silver pouch with NO label, NO printed text, NO logo, NO brand name", "light-blue nitrile gloves", "NO label, NO sticker, NO printed text or numbers on the battery, foil or chassis".
- Điều kiện 11: ĐẠT, prompt p_bb (a_bb0, a_bb1, a_bb2, nền v_so) ghi bọt biển khô nén "no print, no brand" thả vào nước phồng to, bóp co lại rồi phồng lại; cùng hình đó làm nền thẻ số câu 4 (giữ được nhiều) và cho câu 5, 6 (phồng nên chỉ trộn ít); không ẩn dụ thứ hai.
- Điều kiện 12: KHÔNG ÁP DỤNG, đây là việc lập kế hoạch, không phải chữ trong prompt; đã kiểm thay: 22 hình khác nhau (`check.py` cần từ 19), mỗi câu một cảnh khớp lời (bảng trên), 4 clip Gemini 10 giây đều dùng 10,0 giây.

## Lỗi phải sửa
Không còn lỗi chặn.

## Gợi ý (không chặn; sửa prompt thì mã kế hoạch đổi, phải chạy lại `--ke-hoach` và duyệt lại)
1. p_bot, p_bb, p_lab còn dòng "DEVICES: phones look like real modern smartphones ..." và "Any phone screen that is in use is LIT ..." dù cảnh không có điện thoại. Riêng p_bot là nền thẻ Honor: nên bỏ hai dòng đó và thêm "NO phone or any electronic device anywhere in this shot" để AI không tự thêm một điện thoại vào cạnh thẻ Honor (điều kiện 8). Nếu không sửa trước khi tạo, khi xem clip p_bot phải kiểm kỹ đoạn 6,8 đến 10 không có điện thoại.
2. p_lab đoạn 2,4 đến 5,0: "peels back a strip of the copper foil" chưa nói lá lấy từ đâu; nên viết "a separate black-coated copper electrode sheet lying on the bench next to the pouch cell" để AI không vẽ cảnh xé cục pin túi vừa nâng.
3. PURPOSE của p_may ("câu 9", "câu 8") và p_lab ("câu 8") còn đánh số câu cũ; p_bb còn chữ "hút càng nhiều càng phồng". Không ảnh hưởng hình, sửa cho khớp lời mới khi tiện.
4. `tim_co_san`: nếu có máy vào được Pixabay, Pexels thì tìm cảnh bọt biển nén nở và cảnh phòng thí nghiệm pin trước khi tạo (quy định 1.1).

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

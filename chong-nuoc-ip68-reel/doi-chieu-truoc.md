# Đối chiếu kế hoạch hình trước khi tạo clip (chong-nuoc-ip68-reel), vòng 2

Mã kế hoạch: 6135d60934

Vòng 2, ngày 22/12/2026. Bản vòng 1 (mã cũ 7a02ece4e8) kết luận SỬA vì hai lỗi: (a) `n_ngam.mp4` không có prompt; (b) `n_lau1` xếp "lau tay rồi lau máy" vào một cut 1,6 giây. Kèm hai việc nên sửa: dời `n_lau1` về 1,9 giây, và chỉnh đoạn giây prompt `n_cot` cho trùng ranh cut.

Đã đọc: SKILL video-ngan mục 0b, 0c, 3b, 5; `references/quy-dinh-ai-hinh-video.md`; `references/nhan-vat.md`; skill `prompt-video-chi-tiet`; `de-tai.md` (Duyệt đề tài, điều kiện 1 đến 10); `script.py` (SAY/SHOW đã sửa: câu 3 chỉ nói số 8, câu 4 thêm "để yên, không cử động"; cut và `at=`); `tai-nguyen.json` (prompt năm clip Gemini, `tu`/`den`, `phu`); `doi-chieu-truoc-bang.md` do `khop_hinh.py --ke-hoach` ghi lại hôm nay; kết quả `check.py`. Giây "khe ước" bên dưới lấy từ `check.visuals` (ước theo số chữ, chưa có giọng).

## Kiểm các lỗi vòng 1

| Lỗi vòng 1 | Đã sửa chưa |
|---|---|
| `n_ngam.mp4` không có prompt | **Đã sửa.** Có prompt đủ sáu ý, kiểu ảnh thật, khối DEVICES (không logo, một ống kính tròn nhỏ), màn hình sáng hình nền nhiều màu, chia đoạn 0–2 / 2–4,5 / 4,5–10 s trùng ranh dùng (v_6m 0–4,5; n_ngam0 4,5–7,2; v_ip 7,2–10), không vạch độ sâu trong hình, có `tim_co_san`. |
| `n_lau1` hai việc trong 1,6 s | **Đã sửa.** Prompt đoạn 1,9–3,6 s chỉ còn "his hand, already dry, wipes the phone carefully with a soft lint-free cloth"; `tu` dời về 1,9; `n_lau.mp4` dùng 10,0/10. |
| Nên sửa: đoạn giây prompt `n_cot` | **Sửa một nửa.** Đoạn 1,8–7 s nay là máy nằm yên (đúng nền thẻ 1,5 mét, "để yên"), nhưng cú lia máy sang giá phun được xếp đúng vào 7–8,2 s, tức là nằm trọn trong cut `n_cot1` 1,2 giây. Xem dòng `n_cot1`. |

## Bảng từng hình

| Khóa | Lời đang đọc (khe ước) | Cảnh dự định (đoạn giây clip / đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| n_tam0 | Câu 1: "Chào các bạn, điện thoại..." (0–1,6 s) | n_tam 0–1,7: cận tay Nhi cầm máy trơn sáng màn hình (video nhiều màu) sát vòi sen đang chảy; chữ to "IP68 đi tắm?" từ khung 0 | ĐẠT | Đúng điều kiện 8 (cận tay, màn hình sáng, vòi sen, chữ ngắn không trùng lời). Câu nói về thói quen người xem nên có Nhi, chỉ tay. Chuyển động từ khung đầu. |
| n_tam0b | Câu 1: "...chống nước IP68 có" (1,6–2,8 s) | n_tam 1,7–3,0: tay đặt máy sáng màn hình lên kệ gạch sát vòi sen, giọt nước đọng | ĐẠT | Máy đặt cạnh nước đúng lúc nói "chống nước". Nối liền cut trước (cùng clip, frm = to). |
| n_tam1 | Câu 1: "...mang đi tắm, đi bơi được không?" (2,8–5,0 s) | n_tam 3,0–5,6: tay đặt xong máy, rồi Nhi quay lưng bước về vòi sen, máy sáng trên kệ ở tiền cảnh | ĐẠT | Đúng "mang đi tắm"; không lộ mặt. |
| n_bien2 | Câu 2: "Apple khuyên là không, dù" (5,0–6,8 s) | n_bien 2,4–4,4: máy sáng màn hình (ảnh bãi biển) trên khăn sọc ở mép hồ bơi, dính nước bắn; chữ beat "Apple khuyên không" | ĐẠT | Cho thấy đúng tình huống Apple khuyên tránh (máy gặp nước hồ bơi); chữ beat nói ý "khuyên không". Không người. |
| v_6m0 | Câu 2: "iPhone từ đời 12 chịu được nước" (6,8–9,2 s) | Thẻ "iPhone 12 trở về sau", "IP68" trên nền n_ngam 0–2,3 (bàn tay hạ máy sáng màn hình vào bể nước trong) | ĐẠT | Chữ khớp lời và nguồn Apple. Nền nay có prompt; tay trơn tay áo xám, không phải nhân vật, không phải phòng thử của hãng. |
| v_6m1 | Câu 2: "sâu 6 mét trong 30 phút." (9,2–11,3 s) | Thẻ "sâu 6 mét", "trong 30 phút", huy hiệu "Apple: tránh bơi, tắm" trên nền n_ngam 2,3–4,5 (máy chìm dần, bọt khí) | ĐẠT | Số khớp lời; máy đang chìm hợp ý "chịu nước sâu". Không vạch số trong hình (số do code chèn). Khe ước dài hơn đoạn 0,3 s (check.py LƯU Ý, đã có 0,4 s dự phòng tới 4,5). |
| n_ngam0 | Câu 3: "Vì số 8 trong IP68 chỉ nói máy" (11,3–14,0 s) | n_ngam 4,5–7,2: máy nằm yên dưới đáy bể, màn hình vẫn sáng; chữ beat "Số 8 là ngâm" | ĐẠT | Máy đang ngâm yên trong nước là đúng nghĩa số 8 câu đọc nói. Nối liền nền v_6m (4,5). |
| v_ip0 | Câu 3: "chịu được khi ngâm trong nước." (14,0–16,0 s) | Thẻ "IP68 / số 8 / = ngâm trong nước" trên nền n_ngam 7,2–10 (máy nằm yên, đẩy máy chậm) | ĐẠT | Chữ khớp câu 3 đã sửa (chỉ nói số 8). Nối liền n_ngam0. |
| n_cot0 | Câu 4: "Samsung ghi rõ cách thử:" (16,0–17,6 s) | n_cot 0–1,8: máy sáng màn hình rơi vào miệng cột nước trong trên bàn thử chung, không người | ĐẠT | Đúng ý phép thử ngâm; bàn thử chung, không gắn hãng (điều kiện 7). Máy trơn một ống kính tròn. |
| v_15m0 | Câu 4: "ngâm Galaxy trong nước ngọt," (17,6–19,2 s) | Thẻ "Samsung ghi cách thử", "ngâm nước ngọt" trên nền n_cot 1,8–3,4 (máy nằm yên dưới đáy cột) | ĐẠT | Chữ gán cho lời Samsung ghi, không nói bàn thử là của Samsung. |
| v_15m1 | Câu 4: "sâu 1,5 mét, 30 phút," (19,2–21,2 s) | Thẻ "sâu 1,5 mét, 30 phút" (nền 3,4–5,2) | ĐẠT | Số khớp lời. Ghi chú 3: prompt tả cột "about one metre high" trong khi thẻ ghi 1,5 mét. |
| v_15m2 | Câu 4: "và để yên, không cử động." (21,2–22,8 s) | Thẻ "để yên, không cử động" trên nền máy nằm im dưới đáy cột (5,2–7,0) | ĐẠT | Đúng ý "để yên": nền máy hoàn toàn bất động. Khe ước dài hơn đoạn 0,2 s, nằm trong 0,4 s dự phòng tới 7,0. |
| n_bien0 | Câu 5: "Samsung dặn tránh nước biển," (22,8–24,3 s) | n_bien 0–1,6: sóng biển sủi bọt tràn lên cát ướt; chữ beat "Nên tránh" | ĐẠT | Đúng "nước biển"; gán cho Samsung đúng điều kiện 2. |
| n_bien1 | Câu 5: "hồ bơi," (24,3–24,9 s) | n_bien 1,6–2,4: nước hồ bơi xanh bắn qua mép gạch | ĐẠT | Đúng "hồ bơi". Cut chỉ khoảng 0,6 s (ghi chú 4). |
| n_lau0 | Câu 5: "xà phòng và nước" (24,9–26,1 s) | n_lau 0–1,9: tay Khoa đầy bọt xà phòng, nước xà phòng bắn lên máy ở mép bồn rửa | ĐẠT | Đúng "xà phòng"; chỉ tay Khoa, là tình huống của người dùng. Máy nằm, không đang dùng nên màn hình chưa sáng là được. |
| **n_cot1** | Câu 5: "áp lực mạnh, còn" (26,1–27,2 s, chỉ khoảng 1,2 s) | n_cot 7,0–8,2; prompt: "7-8.2 s the camera pans to the stand next to it where the metal nozzle shoots a strong high-pressure jet", "one gentle pan at 7 s" | **LỆCH** | Cú lia máy (gentle pan) bắt đầu đúng ở khung đầu của cut. Trong cut 1,2 giây, phần đầu sẽ là cột nước trượt ngang rồi mới tới giá phun, nên lúc đọc "áp lực mạnh" người xem chưa chắc thấy tia nước. Vòng 1 đã nhắc chỗ này. Bản sửa chỉ dời cú lia từ 6 s sang 7 s, nên cú lia giờ nằm trọn trong cut. Đoạn 1,8–7,0 s đã dùng làm nền thẻ "để yên" nên không đẩy cú lia về trước được. Cách sửa: ghi chú 1. |
| n_tam3 | Câu 5: "Apple dặn tránh nước áp lực như vòi sen." (27,2–29,9 s) | n_tam 5,6–8,3: tia vòi sen mạnh đập xuống gạch, bắn tung tóe lên máy trên kệ | ĐẠT | Đúng "vòi sen" (Apple: "high velocity water, such as when showering"). Ghi chú 4: 0,3 s cuối có thể đã là tay chộp máy. |
| n_bien3 | Câu 6: "Apple còn ghi: khả năng chống nước" (29,9–32,0 s) | n_bien 4,4–6,5: thêm một vệt nước hồ bơi tràn qua khăn quanh chiếc máy sáng màn hình | ĐẠT | Câu dẫn; máy đang gặp nước mở ý chống nước. Không gắn phòng thử, không người. |
| **n_cot2** | Câu 6: "giảm dần khi dùng," (32,0–33,5 s) | n_cot 8,2–10: máy kẹp trên giá nhỏ nước sau khi tia phun tắt; **không có đồ họa** | **LỆCH** | Lúc đọc ý chính của Apple ("chống nước giảm dần khi dùng") thì hình chỉ là một máy ướt đang nhỏ nước. Cảnh đó không cho thấy "giảm dần khi dùng". Dòng chữ "chống nước giảm dần khi dùng" chỉ hiện ở v_bh0, tức là sau khi câu đã đọc xong. Vòng 1 có thẻ đúng đoạn lời này; bản sửa gộp thẻ vào chữ "hỏng" nên mất phần khớp. |
| v_bh0 | Câu 6: "hỏng do chất lỏng thì không được bảo hành." (33,5–36,1 s) | Thẻ "Apple ghi / chống nước giảm dần khi dùng / hỏng do chất lỏng / không bảo hành" (cả ba dòng hiện cùng lúc), nền n_bien 6,5–9,6 (cận màn hình ướt) | ĐẠT (kèm sửa ở ghi chú 2) | Hai dòng cuối khớp lời. Chuyện bảo hành chỉ gán cho Apple (điều kiện 1). Dòng "giảm dần" hiện trễ: xem n_cot2. |
| n_tam4 | Kết: "Lỡ máy bị ướt," (36,1–37,7 s) | n_tam 8,3–10: tay Nhi chộp chiếc máy ướt khỏi chỗ nước bắn | ĐẠT | Đúng "máy bị ướt"; câu nói về người dùng nên có nhân vật, chỉ tay. |
| n_lau1 | Kết: "bạn lau bằng vải mềm," (37,7–38,9 s) | n_lau 1,9–3,6: tay Khoa (đã khô) lau máy cẩn thận bằng vải mềm không xơ | ĐẠT | Đã sửa đúng yêu cầu vòng 1: chỉ một hành động, đúng lời. |
| v_5h0 | Kết: "để trước quạt mát," (38,9–41,1 s) | Thẻ "Để khô trước quạt mát" trên nền n_lau 3,6–5,7 (Khoa đặt máy trước quạt, dây sạc rút ra bên cạnh) | ĐẠT | Chữ và nền đúng lời; không máy sấy, không gạo (điều kiện 6). Nối liền n_lau1. |
| v_5h1 | Kết: "và theo Apple, chờ ít nhất 5 tiếng mới cắm sạc." (41,1–43,5 s) | Thẻ "chờ ít nhất / 5 tiếng / mới cắm sạc", huy hiệu "theo Apple"; nền máy khô trước quạt, dây sạc rút | ĐẠT | Số 5 tiếng gán Apple và gắn với cắm sạc (điều kiện 5). |
| n_lau4 | Kết: "Hẹn gặp lại các bạn nhé." (43,5–45,3 s) | n_lau 8,4–10: Khoa cầm máy đã khô, màn hình sáng ảnh nhiều màu, mỉm cười nhẹ | ĐẠT | Cảnh kết hợp lời chào; màn hình sáng có nội dung. Nối liền nền v_5h (8,4). |

## Mỗi clip 10 giây dùng bao nhiêu (bảng cuối của doi-chieu-truoc-bang.md)

| Clip | Dùng | Nhận xét |
|---|---|---|
| n_tam.mp4 | 10,0 / 10 | Đạt. |
| n_ngam.mp4 | 10,0 / 10 | Đạt, nay có prompt. |
| n_cot.mp4 | 10,0 / 10 | Đạt về số giây. Theo cách sửa 1a thì còn 9,6/10, vẫn trên ngưỡng 9,5. |
| n_bien.mp4 | 9,6 / 10 (bỏ 9,6–10) | Trên ngưỡng 9,5. Được, vì đuôi clip hay hỏng. |
| n_lau.mp4 | 10,0 / 10 | Đạt (đã dời n_lau1 về 1,9). |

## Kiểm chung

- **Prompt năm clip Gemini** (n_tam, n_ngam, n_cot, n_bien, n_lau): đủ sáu ý (PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE kiểu ảnh thật không 3D/CGI/hoạt hình), có REALISM DETAILS, DEVICES, WATER, MUST NOT APPEAR, DURATION 10 giây, chia đoạn giây cho cả 10 giây. Mỗi clip có `tim_co_san`.
- **Không logo, không dáng iPhone hay Galaxy:** điện thoại trơn, mặt lưng phẳng, một ống kính tròn nhỏ, không logo. Chữ "Apple", "Samsung", "iPhone 12" chỉ có trên đồ họa và chữ beat, không có hình logo nào. Bàn thử và bể ngâm là cảnh chung, không gắn hãng (điều kiện 7).
- **Màn hình:** mọi máy đang dùng đều sáng, có nội dung (video, hình nền, ảnh, không chữ đọc được). Ở n_lau, máy chỉ sáng ở đoạn cuối vì trước đó là máy ướt, không ai đang dùng. `check.py` mục màn hình: ĐẠT.
- **Nhân vật:** Nhi (n_tam), Khoa (n_lau) chỉ ở câu nói về người dùng (mang máy đi tắm, xà phòng, máy bị ướt, lau, chào kết). Có đính ảnh tham chiếu, bộ đồ riêng của reel, không viết "same outfit". Cảnh n_ngam, n_cot, n_bien không có nhân vật: đúng mục 0b.

## Ghi chú (cách sửa)

1. **Sửa n_cot1 (bắt buộc), chọn một trong hai cách:**
   a. Lia nhanh rồi bỏ đoạn lia. Prompt `n_cot` đổi thành: "7-7.4 s a quick pan to the stand next to the column; 7.4-8.4 s the metal nozzle shoots a strong high-pressure jet of water onto a second plain phone clamped upright, the jet clearly visible in frame the whole segment; 8.4-10 s the jet stops, the clamped phone drips water, its screen still lit". Sửa `CAMERA` cho khớp ("one quick pan at 7 s, finished by 7.4 s"). Trong `tai-nguyen.json` đặt `n_cot1` `tu` 7.4, `den` 8.4 và `n_cot2` `tu` 8.4, `den` 10.0. Khi đó n_cot dùng 9,6/10, trên ngưỡng 9,5; n_cot1 1,0 s so với khe ước 1,18 s chỉ thiếu dưới 0,2 s, ở mức LƯU Ý.
   b. Bỏ hẳn cú lia: tả cột nước và giá phun cùng nằm trong khung từ đầu (cột ở nửa trái, giá có vòi và máy kẹp ở nửa phải). 1,8–7 s chỉ đẩy máy rất chậm, không cắt mất giá phun. 7–8,2 s vòi bắn tia nước áp lực mạnh vào máy kẹp, thấy tia ngay từ khung đầu của đoạn. Giữ nguyên `tu`/`den`.
2. **Sửa n_cot2 / v_bh0 (bắt buộc)** để lúc đọc "khả năng chống nước giảm dần khi dùng" thì có chữ đó trên hình:
   - Thêm một mục `phu` mới, ví dụ `v_gd.mp4`, nền `n_cot.mp4` `tu` 8.2 (hoặc 8.4 nếu theo cách 1a), `cat` `["v_gd0"]`. Thẻ ghi "Apple ghi" và "chống nước giảm dần khi dùng". Mục `muc` `v_gd0` có `nguon: ["gemini","phu"]`, `video` `tu` 0, `den` khoảng 1,6.
   - Trong `script.py`, cut `at='giảm'` đổi `clip='n_cot2'` thành `clip='v_gd0'`; trong `cau` câu 6 thay `n_cot2` bằng `v_gd0`.
   - Bỏ dòng "chống nước giảm dần khi dùng" khỏi thẻ v_bh, chỉ giữ "hỏng do chất lỏng" và "không bảo hành", để thẻ không lặp lại câu đã đọc.
   - n_cot vẫn dùng đủ giây, vì đoạn 8,2/8,4–10 giờ là nền thẻ.
   Cách khác cũng chấp nhận được: tách v_bh thành hai cut (`v_bh0` ở "giảm", `v_bh1` ở "hỏng"), miễn là chữ "giảm dần khi dùng" hiện đúng lúc đọc và mọi clip vẫn dùng từ 9,5 giây trở lên.
3. **Nên sửa cùng lúc (không chặn):** bỏ cụm "about one metre high" trong prompt `n_cot`, thay bằng "a tall clear glass water column". Thẻ ghi "sâu 1,5 mét", nên hình đừng tả cột ngắn hơn con số.
4. **Không chặn, để ý khi tạo và dựng:**
   - `n_bien1` chỉ khoảng 0,6 s ("hồ bơi,"): kiểm sau khi thu giọng, đừng để thành chớp hình.
   - Prompt `n_tam` chia 2 giây đều, còn cut là 0–1,7 / 1,7–3,0 / 3,0–5,6 / 5,6–8,3 / 8,3–10. Có thể đổi đoạn giây prompt cho trùng ranh cut (6–8,3 s vòi sen bắn vào máy; 8,3–10 s tay chộp máy), để cuối `n_tam3` không lộ tay chộp máy trước lời "Lỡ máy bị ướt".
   - `n_cot0` tả máy "drops ... from above" mà không có tay. Có thể ghi rõ "released from a small metal clamp above the column", để AI không vẽ máy rơi từ chỗ trống hay tự thêm tay.
5. **Sau khi dựng:** chữ beat (`head`) đứng suốt câu cùng với thẻ phủ ở câu 2, 3, 4, 6 và kết (câu 3 cả hai cùng nói "số 8 là ngâm"). Bước `khop-hinh.md` phải kiểm chữ không đè nhau và nằm trong vùng y 420–1250.
6. **Ngoài phạm vi kế hoạch hình nhưng chặn bước giọng:** `script.py` đã đổi lời sau `duyet.md` (`check.py`: mã trong `duyet.md` 3742fe0602, mã hiện tại fc88c6a44b; chưa có dòng "Kết luận: ĐẠT"). Phải cho subagent duyệt kịch bản mới duyệt lại trước khi thu giọng.
7. `tim_co_san` vẫn ghi là chưa mở được Pixabay, Pexels từ máy mây. Không chặn kế hoạch hình (nhân vật cố định, điện thoại trơn không hãng), nhưng nên tìm nếu có truy cập trước khi bấm tạo.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), vòng 2

# Đối chiếu kế hoạch hình trước khi tạo clip (chong-nuoc-ip68-reel), vòng 3

Mã kế hoạch: 848c286d27

Vòng 3 (vòng cuối), ngày 22/12/2026. Người duyệt là subagent riêng, bối cảnh mới, không lập kế hoạch này. Bản vòng 2 (mã 6135d60934) kết luận SỬA vì hai lỗi: (1) `n_cot1` lúc đọc "áp lực mạnh" là cú lia máy, chưa chắc thấy tia nước; (2) câu 6 lúc đọc "chống nước giảm dần khi dùng" không có chữ (`n_cot2` chỉ là máy nhỏ nước, dòng chữ hiện trễ ở `v_bh0`).

Đã đọc: SKILL `video-ngan` mục 0b, 0c, 3b, 5; `references/quy-dinh-ai-hinh-video.md`; `references/nhan-vat.md`; skill `prompt-video-chi-tiet`; `de-tai.md` (Duyệt đề tài, điều kiện 1 đến 10); `script.py` (SAY/SHOW, cut, `at=`); `tai-nguyen.json` (prompt năm clip Gemini, `tu`/`den`, `phu`); `doi-chieu-truoc-bang.md` do `khop_hinh.py --ke-hoach` ghi lại hôm nay (mã 848c286d27); `check.py` (ĐẠT 63, LƯU Ý 11, HỎNG 4: clip chưa tạo, nguồn ảnh, bảng ảnh, doi-chieu-truoc.md mã cũ, đều bình thường ở bước này). Lời đọc không đổi so với vòng 2 (mã kịch bản fc88c6a44b, `duyet.md` ĐẠT). Giây "khe ước" bên dưới lấy từ `check.visuals` (ước theo số chữ, chưa có giọng).

## Kiểm các lỗi vòng 2

| Lỗi vòng 2 | Đã sửa chưa |
|---|---|
| (1) `n_cot1`: cú lia nằm trọn trong cut 1,2 s, lúc đọc "áp lực mạnh" chưa chắc thấy tia nước | **Đã sửa.** Prompt `n_cot` nay: "7-7.4 s a quick pan to the small stand right next to the column; 7.4-8.4 s the metal nozzle shoots a strong high-pressure jet of water onto a second plain phone clamped upright; the jet is clearly visible in frame the whole time; 8.4-10 s the jet stops; the clamped phone drips water". `n_cot1` `tu` 7,4, `den` 8,4: cut bắt đầu sau khi lia xong, cả đoạn là tia nước. Khe ước 1,18 s, đoạn 1,0 s, thiếu 0,18 s (dưới ngưỡng LƯU Ý). `n_cot.mp4` dùng 9,6/10 (bỏ 7,0–7,4 là đoạn lia), trên ngưỡng 9,5. Kèm theo, cụm "about one metre high" đã đổi thành "a tall clear glass water column" (ghi chú 3 vòng 2). |
| (2) Câu 6: lúc đọc "chống nước giảm dần khi dùng" không có chữ | **Đã sửa.** Thêm thẻ `v_gd0` (`phu` `v_gd.mp4`, nền `n_cot.mp4` từ 8,4: máy kẹp trên giá nhỏ nước sau khi tia tắt), chữ "Apple ghi / chống nước / giảm dần khi dùng", hiện từ cut 0. `script.py` cut `at='giảm'` nay là `v_gd0` (thay `n_cot2`); `cau` câu 6 là `n_bien3`, `v_gd0`, `v_bh0`. Thẻ `v_bh` đã bỏ dòng giảm dần, chỉ còn "hỏng do chất lỏng / không bảo hành". Nền 8,4 + 1,2 + 0,4 = 10,0 nên `n_cot` không bỏ phí; còn 1,6 s nền cho khe ước 1,48 s. |

## Bảng từng hình

| Khóa | Lời đang đọc (khe ước) | Cảnh dự định (đoạn giây clip / đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| n_tam0 | Câu 1: "Chào các bạn, điện thoại..." (1,57 s) | n_tam 0–1,7: cận tay Nhi cầm máy trơn sáng màn hình (video nhiều màu) sát vòi sen đang chảy; chữ to "IP68 đi tắm?" từ khung 0 | ĐẠT | Đúng điều kiện 8 đề tài (cận tay, màn hình sáng, vòi sen, chữ ngắn không trùng lời). Câu nói về thói quen người xem nên có Nhi, chỉ tay. Chuyển động từ khung đầu. |
| n_tam0b | Câu 1: "...chống nước IP68 có" (1,26 s) | n_tam 1,7–3,0: tay đặt máy sáng màn hình lên kệ gạch sát vòi sen, giọt nước đọng | ĐẠT | Máy đặt cạnh nước đúng lúc nói "chống nước"; nối liền cut trước. |
| n_tam1 | Câu 1: "...mang đi tắm, đi bơi được không?" (2,20 s) | n_tam 3,0–5,6: tay đặt xong máy, Nhi quay lưng bước về vòi sen, máy sáng trên kệ ở tiền cảnh | ĐẠT | Đúng "mang đi tắm"; không lộ mặt. |
| n_bien2 | Câu 2: "Apple khuyên là không, dù" (1,73 s) | n_bien 2,4–4,4: máy sáng màn hình (ảnh bãi biển) trên khăn sọc ở mép hồ bơi, dính nước bắn; chữ beat "Apple khuyên không" | ĐẠT | Đúng tình huống Apple khuyên tránh; không người. |
| v_6m0 | Câu 2: "iPhone từ đời 12 chịu được nước" (2,42 s) | Thẻ "iPhone 12 trở về sau", "IP68" trên nền n_ngam 0–2,3 (tay hạ máy sáng màn hình vào bể nước trong) | ĐẠT | Chữ khớp lời và nguồn Apple. Tay trơn tay áo xám, không phải nhân vật, không gắn phòng thử của hãng. |
| v_6m1 | Câu 2: "sâu 6 mét trong 30 phút." (2,07 s) | Thẻ "sâu 6 mét", "trong 30 phút", huy hiệu "Apple: tránh bơi, tắm" trên nền n_ngam 2,3–4,5 (máy chìm dần) | ĐẠT | Số khớp lời; số do code chèn, không vạch số trong hình. Thiếu 0,3 s khe ước nằm trong 0,4 s dự phòng tới 4,5 (LƯU Ý của check.py). |
| n_ngam0 | Câu 3: "Vì số 8 trong IP68 chỉ nói máy" (2,71 s) | n_ngam 4,5–7,2: máy nằm yên dưới đáy bể, màn hình vẫn sáng; chữ beat "Số 8 là ngâm" | ĐẠT | Máy ngâm yên trong nước đúng nghĩa số 8. |
| v_ip0 | Câu 3: "chịu được khi ngâm trong nước." (2,03 s) | Thẻ "IP68 / số 8 / = ngâm trong nước" trên nền n_ngam 7,2–10 | ĐẠT | Chữ khớp câu 3. Nối liền n_ngam0. |
| n_cot0 | Câu 4: "Samsung ghi rõ cách thử:" (1,62 s) | n_cot 0–1,8: máy sáng màn hình rơi vào miệng cột nước trong trên bàn thử chung, không người, không tay | ĐẠT | Đúng ý phép thử ngâm; bàn thử chung, không gắn hãng (điều kiện 7). |
| v_15m0 | Câu 4: "ngâm Galaxy trong nước ngọt," (1,62 s) | Thẻ "Samsung ghi cách thử", "ngâm nước ngọt" trên nền n_cot 1,8–3,4 (máy nằm yên dưới đáy cột) | ĐẠT | Chữ gán cho lời Samsung ghi, không nói bàn thử là của Samsung. |
| v_15m1 | Câu 4: "sâu 1,5 mét, 30 phút," (1,95 s) | Thẻ "sâu 1,5 mét, 30 phút" (nền 3,4–5,2) | ĐẠT | Số khớp lời; prompt nay tả cột "tall", không còn "about one metre high" mâu thuẫn với 1,5 mét. |
| v_15m2 | Câu 4: "và để yên, không cử động." (1,62 s) | Thẻ "để yên, không cử động" trên nền máy nằm im dưới đáy cột (5,2–7,0, "nothing moves") | ĐẠT | Đúng ý "để yên". Thiếu 0,2 s khe ước nằm trong dự phòng tới 7,0. |
| n_bien0 | Câu 5: "Samsung dặn tránh nước biển," (1,48 s) | n_bien 0–1,6: sóng biển sủi bọt tràn lên cát ướt; chữ beat "Nên tránh" | ĐẠT | Đúng "nước biển"; gán Samsung đúng điều kiện 2. |
| n_bien1 | Câu 5: "hồ bơi," (0,59 s) | n_bien 1,6–2,4: máy quay sang mép hồ, nước hồ bơi xanh bắn qua mép gạch | ĐẠT (nên sửa, ghi chú 1) | Đúng "hồ bơi". Cut rất ngắn và prompt để cú quay máy trong cùng đoạn 1,6–2,4 s. |
| n_lau0 | Câu 5: "xà phòng và nước" (1,18 s) | n_lau 0–1,9: tay Khoa đầy bọt xà phòng, nước xà phòng bắn lên máy ở mép bồn rửa | ĐẠT | Đúng "xà phòng"; chỉ tay Khoa, tình huống người dùng. Máy nằm, không ai dùng nên màn hình chưa sáng là hợp lệ. |
| n_cot1 | Câu 5: "áp lực mạnh, còn" (1,18 s) | n_cot 7,4–8,4: vòi kim loại bắn tia nước áp lực mạnh vào máy kẹp đứng, tia thấy rõ suốt đoạn | ĐẠT | Lỗi vòng 2 đã sửa: cú lia kết thúc ở 7,4, cut chỉ lấy đoạn tia nước. Không người, không gắn hãng. |
| n_tam3 | Câu 5: "Apple dặn tránh nước áp lực như vòi sen." (2,66 s) | n_tam 5,6–8,3: tia vòi sen mạnh đập xuống gạch, bắn lên máy trên kệ | ĐẠT (nên sửa, ghi chú 2) | Đúng "vòi sen" (Apple: "high velocity water, such as when showering"). |
| n_bien3 | Câu 6: "Apple còn ghi: khả năng chống nước" (2,07 s) | n_bien 4,4–6,5: vệt nước hồ bơi tràn qua khăn quanh chiếc máy sáng màn hình | ĐẠT | Câu dẫn; máy đang gặp nước mở ý chống nước. |
| v_gd0 | Câu 6: "giảm dần khi dùng," (1,48 s) | Thẻ "Apple ghi / chống nước / giảm dần khi dùng" trên nền n_cot 8,4–10 (máy kẹp nhỏ nước sau khi tia tắt) | ĐẠT | Lỗi vòng 2 đã sửa: chữ hiện đúng lúc đọc, gán đúng Apple (N1 "resistance might decrease as a result of normal wear"). Nền máy vừa chịu nước hợp ý "dùng". Thiếu 0,3 s khe ước nhưng nền còn tới 10,0. |
| v_bh0 | Câu 6: "và hỏng do chất lỏng thì không được bảo hành." (2,66 s) | Thẻ "Apple ghi / hỏng do chất lỏng / không bảo hành", nền n_bien 6,5–9,6 (cận màn hình ướt) | ĐẠT | Chữ khớp lời, không còn dòng lặp; bảo hành chỉ gán Apple (điều kiện 1). |
| n_tam4 | Kết: "Lỡ máy bị ướt," (1,54 s) | n_tam 8,3–10: tay Nhi chộp chiếc máy ướt khỏi chỗ nước bắn | ĐẠT | Đúng "máy bị ướt"; câu về người dùng, chỉ tay. |
| n_lau1 | Kết: "bạn lau bằng vải mềm," (1,23 s) | n_lau 1,9–3,6: tay Khoa (đã khô) lau máy bằng vải mềm không xơ | ĐẠT | Một hành động, đúng lời. |
| v_5h0 | Kết: "để trước quạt mát," (2,16 s) | Thẻ "Để khô trước quạt mát" trên nền n_lau 3,6–5,7 (Khoa đặt máy trước quạt, dây sạc rút ra) | ĐẠT | Không máy sấy, không gạo (điều kiện 6). |
| v_5h1 | Kết: "và theo Apple, chờ ít nhất 5 tiếng mới cắm sạc." (2,47 s) | Thẻ "chờ ít nhất / 5 tiếng / mới cắm sạc", huy hiệu "theo Apple"; nền máy khô trước quạt, dây sạc rút | ĐẠT | 5 tiếng gán Apple và gắn với cắm sạc (điều kiện 5). |
| n_lau4 | Kết: "Hẹn gặp lại các bạn nhé." (1,78 s) | n_lau 8,4–10: Khoa cầm máy đã khô, màn hình sáng ảnh nhiều màu, mỉm cười nhẹ | ĐẠT | Cảnh kết hợp lời chào; màn hình sáng có nội dung. |

## Mỗi clip 10 giây dùng bao nhiêu (bảng cuối của doi-chieu-truoc-bang.md)

| Clip | Dùng | Nhận xét |
|---|---|---|
| n_tam.mp4 | 10,0 / 10 | Đạt. |
| n_ngam.mp4 | 10,0 / 10 | Đạt. |
| n_cot.mp4 | 9,6 / 10 (bỏ 7,0–7,4, đoạn lia nhanh) | Đạt, trên ngưỡng 9,5; phần bỏ có lý do (đoạn lia không dùng được làm hình). |
| n_bien.mp4 | 9,6 / 10 (bỏ 9,6–10) | Đạt, trên ngưỡng 9,5; đuôi clip hay hỏng. |
| n_lau.mp4 | 10,0 / 10 | Đạt. |

## Kiểm chung

- **Prompt năm clip Gemini** (n_tam, n_ngam, n_cot, n_bien, n_lau): đủ sáu ý (PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE kiểu ảnh thật, không 3D/CGI/hoạt hình), có REALISM DETAILS, DEVICES, WATER, MUST NOT APPEAR, DURATION 10 giây, chia đoạn giây phủ cả 10 giây. Mỗi mục có `tim_co_san`. LƯU Ý "prompt chưa ghi photorealistic" của `check.py` chỉ rơi vào các thẻ `v_*` (đồ họa code), không phải clip AI.
- **Không logo, không dáng iPhone hay Galaxy:** mọi điện thoại trơn, mặt lưng phẳng, một ống kính tròn nhỏ, không logo. Chữ "Apple", "Samsung", "iPhone 12" chỉ có trên thẻ và chữ beat. Bàn thử và bể ngâm là cảnh chung, không người, không gắn hãng (không có phòng thí nghiệm của hãng).
- **Màn hình:** máy đang dùng đều sáng, có nội dung (video, hình nền, ảnh, không chữ đọc được). Ở n_lau máy chỉ sáng ở đoạn cuối vì trước đó là máy ướt, không ai dùng. `check.py` mục màn hình: ĐẠT.
- **Nhân vật:** Nhi (n_tam), Khoa (n_lau) chỉ ở câu nói về người dùng; có đính ảnh tham chiếu, bộ đồ riêng của reel, không viết "same outfit". n_ngam, n_cot, n_bien không có nhân vật: đúng mục 0b.
- **Gemini 10 giây, dùng từ 9,5 giây:** cả năm clip đạt (9,6 đến 10,0).

## Ghi chú (nên sửa, không chặn)

1. `n_bien1` ("hồ bơi,", khe ước chỉ 0,59 s): prompt để "the camera turns to the pool edge" và cú bắn nước cùng trong đoạn 1,6–2,4 s, nên đầu cut có thể còn là cú quay máy. Nên ghi rõ "a very quick turn, the pool edge fully in frame by 1.7 s", hoặc sau khi tạo chọn `tu` lúc mép hồ đã vào khung. Sau khi thu giọng kiểm cut này không thành chớp hình.
2. `n_tam`: prompt chia đều 2 giây (6–8 s vòi sen, 8–10 s chộp máy) còn cut là 5,6–8,3 / 8,3–10, nên 0,3 s cuối `n_tam3` có thể đã là tay chộp máy và 0,4 s đầu là cảnh bước đi. Nên đổi đoạn giây prompt cho trùng ranh cut (5,6–8,3 s vòi sen bắn vào máy; 8,3–10 s tay chộp máy), hoặc chỉnh `tu`/`den` theo clip thật khi cắt.
3. `n_cot`: dòng CAMERA ghi "one quick pan at 7 s"; nên thêm "finished by 7.4 s" cho trùng đoạn giây. `n_cot0` có thể ghi "released from a small metal clamp above the column" để AI không vẽ máy rơi từ chỗ trống hay tự thêm tay.
4. `research.md` (dòng câu 6 và dòng Hình) vẫn ghi `n_cot2` và thẻ `v_bh0` có dòng "giảm dần" (máy báo LƯU Ý "câu 6: hình chưa được mô tả trong cột chứng minh v_gd0"). Nên cập nhật cho khớp kế hoạch mới; kiểm lại `check.py` sau khi sửa vì đổi `research.md` có thể làm đổi mã kịch bản.
5. Sau khi tạo clip (năm câu hỏi mục 3.3): xem đúng giây n_cot 7,4–8,4 có tia nước rõ, 8,4–10 máy nhỏ nước; Gemini không chắc bám đúng từng mốc giây, lệch thì dời `tu`/`den` trong clip đã có, không tạo lại.
6. Sau khi dựng (bước `khop-hinh.md`): chữ beat (`head`) đứng cùng thẻ phủ ở câu 2, 3, 4, 6 và kết; riêng câu 6 chữ beat "Không bảo hành" hiện từ đầu câu, trước lúc đọc tới bảo hành và cùng lúc thẻ "giảm dần khi dùng". Kiểm chữ không đè nhau, nằm trong y 420–1250.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), vòng 3

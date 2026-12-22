# Đối chiếu kế hoạch hình trước khi tạo clip (chong-nuoc-ip68-reel)

Mã kế hoạch: 7a02ece4e8

Đã đọc: SKILL video-ngan mục 0b, 0c, 5; `references/quy-dinh-ai-hinh-video.md`; `references/nhan-vat.md`; `de-tai.md` (Duyệt đề tài, điều kiện 7 và 8); `doi-chieu-truoc-bang.md` (máy ghi 22/12/2026); `script.py` (SHOW, cut, `at=`); `tai-nguyen.json` (prompt, tu/den, `phu`).

## Bảng từng hình

| Khóa | Câu (lời đang đọc) | Cảnh dự định (đoạn giây của clip / đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| n_tam0 | Câu 1: "Chào các bạn, điện thoại ghi chống nước IP68..." | n_tam 0–2 s: cận tay Nhi cầm điện thoại trơn sáng màn hình (video nhiều màu) sát vòi sen đang chảy; chữ to "IP68 đi tắm?" từ 0,0 s | ĐẠT | Đúng điều kiện 8 của đề tài (cận tay, màn hình sáng, vòi sen, chữ 3 tiếng không trùng lời). Câu nói về thói quen người xem nên có Nhi (chỉ tay). Chuyển động từ khung đầu. |
| n_tam0b | Câu 1: "...chống nước IP68..." | n_tam 2–3,4 s: tay đặt máy sáng màn hình lên kệ gạch sát vòi sen, giọt nước đọng | ĐẠT | Máy ở cạnh nước, đúng chuyện "chống nước". Màn hình đang sáng có nội dung. |
| n_tam1 | Câu 1: "...mang đi tắm, đi bơi được không?" | n_tam 3,4–5,9 s: Nhi quay lưng bước vào vòi sen, máy sáng trên kệ ở tiền cảnh | ĐẠT | Đúng "mang đi tắm"; không lộ mặt; không phải khung đầu nên cảnh rộng hơn chấp nhận được. |
| n_bien2 | Câu 2: "Apple khuyên là không, ..." | n_bien 4,0–5,9 s: máy sáng màn hình (ảnh bãi biển) trên khăn cạnh hồ bơi, dính nước bắn; chữ beat "Apple khuyên không" | ĐẠT | Cho thấy đúng tình huống Apple khuyên tránh (máy gặp nước hồ bơi), chữ beat nói rõ ý "khuyên không". Không người. |
| v_6m0 | Câu 2: "...dù iPhone từ đời 12 chịu được nước..." | Đồ họa: "iPhone 12 trở về sau", "IP68" trên nền n_ngam 0–2,4 s (máy thả vào bể) | ĐẠT (đồ họa) | Chữ đúng câu đọc và nguồn Apple. Nền thì chưa có prompt: xem dòng n_ngam.mp4. |
| v_6m1 | Câu 2: "...sâu 6 mét trong 30 phút." | Đồ họa: "sâu 6 mét", "trong 30 phút", huy hiệu "Apple: tránh bơi, tắm" trên nền n_ngam | ĐẠT (đồ họa) | Số 6 mét, 30 phút khớp lời đọc; huy hiệu đúng lời Apple ("swimming or bathing"). Nền: xem dòng n_ngam.mp4. |
| v_ip0 | Câu 3: "Vì IP68 chỉ là hai phép thử:" | Đồ họa hai cột, tiêu đề "IP68 là hai phép thử" trên nền n_ngam 4,5 s trở đi (máy nằm đáy bể) | ĐẠT (đồ họa) | Chữ đúng câu đọc. Nền: xem dòng n_ngam.mp4. |
| v_ip1 | Câu 3: "số 6 kín bụi," | Cột trái hiện ở "số 6": "Số 6 / Bụi / kín bụi" | ĐẠT (đồ họa) | Khớp chữ và thời điểm (`at='số 6'`). |
| v_ip2 | Câu 3: "số 8 ngâm liên tục trong nước." | Cột phải hiện ở "số 8": "Số 8 / Nước / ngâm liên tục" | ĐẠT (đồ họa) | Khớp chữ và thời điểm (`at='số 8'`). |
| **n_ngam.mp4** (nền của v_6m0, v_6m1, v_ip0, v_ip1, v_ip2; dùng 0–4,5 s và 4,5–10 s) | Câu 2 nửa sau, cả câu 3 | Chỉ có mô tả một dòng ("máy được thả vào bể nước", "máy nằm dưới đáy bể") trong `minh_hoa`; **không có prompt nào** trong `tai-nguyen.json` (không có mục `muc` nào dùng tệp này, `phu.nen` chỉ có tep/nguon/tu) | **LỆCH** | Clip phải tạo mà không có prompt: thiếu cả sáu ý, thiếu dòng kiểu ảnh thật, thiếu luật điện thoại trơn không logo/không dáng iPhone, Galaxy, thiếu màn hình sáng, thiếu chia đoạn giây để dùng đủ 10 giây, thiếu `tim_co_san`. Không thể so cảnh với lời, không được tạo clip (luật 5). |
| n_cot0 | Câu 4: "Độ sâu mỗi hãng tự ghi:" | n_cot 0–2,1 s: tay đeo găng giữ máy sáng màn hình trên miệng cột nước trong phòng thử chung | ĐẠT | Đúng ý phép thử độ sâu; phòng thử chung, không gắn hãng (điều kiện 7). Máy trơn, một ống kính tròn nhỏ. |
| v_15m0 | Câu 4: "Samsung thử Galaxy bằng cách..." | Đồ họa tiêu đề "Samsung ghi cho Galaxy" trên nền n_cot 2,1 s trở đi (hạ máy vào cột, máy chìm) | ĐẠT | Chữ gán con số cho lời Samsung ghi, không nói phòng thử là của Samsung (giữ điều kiện 7). |
| v_15m1 | Câu 4: "...ngâm nước ngọt," | "ngâm nước ngọt" hiện ở "ngâm"; nền máy đang chìm trong cột nước | ĐẠT | Khớp chữ, thời điểm và cảnh nền. |
| v_15m2 | Câu 4: "sâu 1,5 mét, trong 30 phút." | "sâu 1,5 mét", "30 phút" hiện ở "sâu"; nền n_cot tới 6,8 s | ĐẠT | Số khớp lời đọc. Ghi chú: theo prompt, từ 6 s máy quay đã lia sang vòi phun, nên 6,0–6,8 s nền có tia nước áp lực sau thẻ "ngâm 1,5 mét" (nền tối, nhòe nên không chặn; nên sửa cùng n_cot, xem ghi chú). |
| n_bien0 | Câu 5: "Samsung dặn tránh nước biển," | n_bien 0–1,8 s: sóng biển sủi bọt tràn lên cát ướt; chữ beat "Nên tránh" | ĐẠT | Đúng "nước biển". Không người, không máy là hợp (câu kể loại nước). |
| n_bien1 | Câu 5: "hồ bơi," | n_bien 1,8–4,0 s: nước hồ bơi xanh bắn qua mép gạch | ĐẠT | Đúng "hồ bơi". |
| n_lau0 | Câu 5: "xà phòng" | n_lau 0–1,9 s: tay Khoa đầy bọt xà phòng, nước xà phòng bắn lên máy ở mép bồn rửa | ĐẠT | Đúng "xà phòng"; chỉ tay Khoa, là tình huống của người dùng. Máy nằm, không đang dùng nên màn hình chưa sáng là được. |
| n_cot1 | Câu 5: "và nước áp lực mạnh," | n_cot 6,8–8,1 s: vòi kim loại xịt tia nước áp lực mạnh vào máy kẹp trên giá | ĐẠT | Đúng "áp lực mạnh". Rủi ro nhỏ: prompt để đoạn 6–8 s vừa lia máy vừa phun, đầu cut có thể còn đang lia; nên chỉnh giây prompt (ghi chú). |
| n_tam3 | Câu 5: "còn Apple dặn tránh cả vòi sen." | n_tam 5,9–8,1 s: tia vòi sen mạnh bắn tung tóe sát chiếc máy trên kệ | ĐẠT | Đúng "vòi sen" (Apple: "high velocity water, such as when showering"). |
| n_cot2 | Câu 6: "Apple còn ghi:" | n_cot 8,1–10 s: máy trên giá nhỏ nước sau khi tia nước tắt, màn hình vẫn sáng; chữ beat "Không bảo hành" | ĐẠT | Câu dẫn ngắn; máy ướt sau khi gặp nước mở ý "giảm dần, không bảo hành". Lời nói Apple ghi (trên trang), không nói phòng thử của Apple. |
| v_bh0 | Câu 6: "khả năng chống nước giảm dần khi dùng," | "Apple ghi / chống nước / giảm dần khi dùng" trên nền n_bien 5,9 s trở đi (cận màn hình ướt trên khăn) | ĐẠT | Chữ khớp câu đọc và nguồn Apple. |
| v_bh1 | Câu 6: "và hỏng do chất lỏng thì không được bảo hành." | "hỏng do chất lỏng / không bảo hành" hiện ở "hỏng"; nền nước tràn quanh máy | ĐẠT | Chữ khớp; bảo hành chỉ gán Apple (điều kiện 1). |
| n_tam4 | Kết: "Lỡ máy bị ướt," | n_tam 8,1–10 s: tay Nhi chộp chiếc máy ướt khỏi chỗ nước bắn | ĐẠT | Đúng "máy bị ướt"; câu nói về người dùng nên có nhân vật (chỉ tay). |
| **n_lau1** | Kết: "bạn lau bằng vải mềm," | n_lau 2,0–3,6 s; prompt đoạn 2–4 s: "he dries his hands **and** wipes the phone with a soft lint-free cloth" | **LỆCH** | Cut chỉ 1,6 s nhưng prompt xếp hai việc, việc đầu là lau tay. Gemini làm theo thứ tự thì phần lớn cut là cảnh lau tay, không phải lau máy bằng vải mềm như câu đọc nói. |
| v_5h0 | Kết: "để trước quạt mát," | Đồ họa tiêu đề "Để khô trước quạt mát" trên nền n_lau 3,6 s trở đi (máy đặt trước quạt, dây sạc rút ra) | ĐẠT | Chữ và nền đúng lời. Không máy sấy, không gạo (điều kiện 6). |
| v_5h1 | Kết: "và theo Apple, chờ ít nhất 5 tiếng mới cắm sạc." | "chờ ít nhất / 5 tiếng / mới cắm sạc", huy hiệu "theo Apple", hiện ở "chờ"; nền máy khô trước quạt, dây sạc rút | ĐẠT | Số 5 tiếng khớp, gán Apple và gắn với cắm sạc (điều kiện 5). |
| n_lau4 | Kết: "Hẹn gặp lại các bạn nhé." | n_lau 8,4–10 s: Khoa cầm máy đã khô, màn hình sáng ảnh nhiều màu, mỉm cười nhẹ | ĐẠT | Cảnh kết hợp lời chào; màn hình sáng có nội dung. |

## Mỗi clip 10 giây dùng bao nhiêu (bảng cuối của doi-chieu-truoc-bang.md)

| Clip | Dùng | Nhận xét |
|---|---|---|
| n_tam.mp4 | 10,0 / 10 | Đạt. |
| n_ngam.mp4 | 10,0 / 10 (chỉ làm nền phủ) | Số giây đạt, nhưng clip không có prompt (LỆCH ở trên). |
| n_cot.mp4 | 10,0 / 10 | Đạt. |
| n_bien.mp4 | 10,0 / 10 | Đạt. |
| n_lau.mp4 | 9,9 / 10 (bỏ 1,9–2,0 s) | Trên ngưỡng 9,5; nên dời n_lau1 `tu` về 1,9 cho đủ 10. |

## Ghi chú

1. **Prompt các clip có prompt (n_tam, n_cot, n_bien, n_lau):** đủ sáu ý (PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE kiểu ảnh thật không 3D/CGI/hoạt hình, MUST NOT APPEAR, DURATION), chia đoạn 2 giây cho cả 10 giây. Điện thoại trơn, không logo, một ống kính tròn nhỏ, nên không ra dáng iPhone (cụm vuông ba ống kính) hay Galaxy (hàng ống kính dọc): giữ điều kiện 7. Màn hình đang dùng đều sáng có nội dung (video, hình nền, ảnh). Nhân vật Nhi, Khoa có đính ảnh tham chiếu, ghi bộ đồ riêng của reel, không nói "same outfit". Phòng thử là cảnh chung, không gắn hãng.
2. **Không logo thật:** chữ "Apple", "Samsung", "iPhone 12" chỉ là chữ trên đồ họa và chữ beat, không phải logo; không có hình logo hãng nào.
3. **Sửa n_ngam.mp4 (bắt buộc trước khi tạo):** thêm prompt đủ sáu ý theo mẫu của bốn clip kia, ghi vào `tai-nguyen.json` (thêm `prompt` vào `phu[].nen` hoặc một mục `muc` riêng có `tim_co_san`), ví dụ: PURPOSE câu 2 (chịu nước sâu) và câu 3 (ngâm liên tục), nền tối nhòe cho thẻ chữ; SCENE một bể kính nước trong, sâu, đáy gạch sáng, ánh sáng dịu; SEGMENTS 0–2 s một bàn tay (chỉ tay, không nhân vật) thả chiếc điện thoại trơn sáng màn hình xuống mặt nước, 2–4,5 s máy chìm dần qua làn nước trong, bọt khí kéo theo, 4,5–7 s máy chạm và nằm yên dưới đáy, màn hình vẫn sáng, 7–10 s máy nằm yên dưới đáy, ánh nước lăn tăn, máy quay đẩy chậm; giữ nguyên khối STYLE, DEVICES (không logo, không dáng iPhone/Galaxy, một ống kính tròn nhỏ), WATER, MUST NOT APPEAR, màn hình sáng có nội dung (hình nền nhiều màu, không chữ), DURATION 10 giây. Đoạn 0–4,5 s (máy thả xuống, chìm) khớp v_6m "chịu nước sâu 6 mét"; đoạn 4,5–10 s (nằm yên dưới đáy) khớp v_ip "ngâm liên tục". Không vẽ vạch số độ sâu trong hình (chữ số do code chèn).
4. **Sửa n_lau1:** đổi đoạn giây của prompt n_lau cho trùng ranh cut: "0–1.9 s soapy water splashes the phone at the sink edge, his soapy hands; 1.9–3.6 s his hands (already rinsed and dry) wipe the phone carefully with a soft lint-free cloth, close-up on the cloth and phone; 3.6–8.4 s he lays the phone on the wooden table in front of the small fan blowing cool air, an unplugged charging cable beside it, his hand moves away, the fan blades turn; 8.4–10 s he picks up the dry phone, its screen lights up with a colorful photo, he smiles slightly." Bỏ hẳn việc "dries his hands". Dời `tu` của n_lau1 từ 2.0 về 1.9 để clip dùng đủ 10 giây.
5. **Nên sửa cùng lúc (không chặn):** đổi đoạn giây prompt n_cot cho trùng ranh cut: 0–2.1 s giữ máy trên miệng cột; 2.1–6.8 s hạ máy vào cột và máy chìm chậm, bọt khí (nền thẻ 1,5 mét, không có tia phun); 6.8–8.1 s cảnh đã ở giá thử, vòi phun tia nước áp lực mạnh vào máy kẹp (lia máy xong trước 6,8 s hoặc cắt hẳn sang); 8.1–10 s tia tắt, máy nhỏ nước, màn hình vẫn sáng. Như vậy n_cot1 thấy tia nước ngay từ đầu cut và nền v_15m2 không lẫn tia phun.
6. **Sau khi dựng cần để ý:** chữ beat (`head`) đứng suốt câu cùng lúc với thẻ phủ (tiêu đề thẻ, cột, huy hiệu) ở câu 2, 3, 4, 6 và kết; bước duyệt sau dựng (`khop-hinh.md`) phải kiểm chữ không đè nhau, và chữ nằm trong vùng y 420–1250.
7. `tim_co_san` của các mục AI ghi chưa mở được Pixabay, Pexels từ máy mây; quy định 1.1 muốn tìm hình có sẵn trước. Không chặn kế hoạch hình (cảnh có nhân vật cố định và máy trơn không hãng khó có ở kho), nhưng nên tìm nếu có truy cập trước khi chủ bấm tạo.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

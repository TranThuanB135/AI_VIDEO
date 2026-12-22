# Đối chiếu kế hoạch hình trước khi tạo clip (tiktok-eu-phat-reel)

Mã kế hoạch: edc9f0f26c

Đã đọc: SKILL video-ngan mục 0b, 0c, 5; `references/quy-dinh-ai-hinh-video.md`; `references/nhan-vat.md`; `de-tai.md` (mục Duyệt đề tài, điều kiện 5); `doi-chieu-truoc-bang.md` (chạy lại `khop_hinh.py --ke-hoach` ngày 22/12/2026); `script.py` (SHOW, cut, `at=`); `tai-nguyen.json` (prompt, tu/den, `phu`).
Lời ở cột "Câu" là phần lời đọc rơi vào hình đó, tính theo `at=` của cut (tu/den hiện là tạm, chưa thu giọng).

| Khóa | Câu (lời đang đọc lúc hình hiện) | Cảnh dự định (đoạn giây của prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| t_luot0 | Câu 1: "Chào các bạn, vì sao…" | t_luot 0–1,7: cận ngón cái vuốt lên, video dọc mới hiện ngay; chữ "Khó dừng lướt?" do engine | ĐẠT | Giây 0 cho thấy đúng chuyện lướt khó dừng, có chuyển động từ khung đầu; chỉ tay Khoa, câu nói về người dùng |
| t_luot1 | Câu 1: "lướt TikTok" | t_luot 1,7–2,5: vuốt tiếp, video khác | ĐẠT | Đúng hành động "lướt"; màn hình là bảng tin dọc chung, không logo, không cột nút |
| t_luot2 | Câu 1: "khó dừng tay, đến mức châu Âu vừa" | t_luot 2,5–5,6: vuốt lần nữa rồi qua vai Khoa nằm sofa phòng tối lướt mãi | ĐẠT | Đúng "khó dừng tay"; ít lộ mặt, bộ đồ riêng của reel |
| t_co0 | Câu 1: "phạt 1,91 tỷ euro?" | t_co 8–10: cờ EU, kéo lùi thấy cả lá cờ trên nền trời, không chữ | LỆCH | Lời đang đọc con số 1,91 tỷ euro mà hình chỉ là lá cờ chung, không thấy án phạt hay con số. SKILL mục 5 và luật 1: dòng có con số phải có đồ họa số, không để cảnh chung |
| t_luot3 | Câu 2: "Theo trang giải thích của TikTok," | t_luot 5,6–7,6: ngón cái dừng, video chạy, vạch tiến trình đầy | ĐẠT | Mở đầu ý "xem hết" của câu; xem ghi chú 2 về mốc giây trong prompt |
| v_het0 | Câu 2: "xem hết một video dài là" | Đồ họa: "Theo trang giải thích của TikTok" + "xem hết một video dài"; nền t_ban 0–1,7 (máy tự chạy, vạch tiến trình đầy) | ĐẠT | Chữ đúng lời; nền đúng ý xem hết |
| v_het1 | Câu 2: "dấu hiệu bạn thích," | Đồ họa: thêm dòng "= dấu hiệu bạn thích"; nền t_ban 1,7–2,8 | ĐẠT | Chữ khớp lời |
| v_het2 | Câu 2: "được tính nặng hơn khi chọn video tiếp theo." | Đồ họa: thêm dòng "được tính nặng hơn"; nền t_ban 2,8–5,6 (video sau tự bắt đầu) | ĐẠT | Chữ khớp lời; nền cho thấy video tiếp theo được chọn |
| t_tim0 | Câu 3: "Máy còn dựa vào video bạn thích," | t_tim 0–2: ngón cái chạm hai lần giữa màn hình, trái tim trơn hiện rồi mờ | ĐẠT | Đúng "video bạn thích"; trái tim giữa màn hình là cử chỉ chung (lưu ý chung prompt với t_tim1, t_tim2) |
| t_tim1 | Câu 3: "chia sẻ và" | t_tim 2–3: chạm mũi tên chia sẻ cong, hàng biểu tượng tròn trượt lên | LỆCH | Nội dung đúng lời, nhưng prompt không nói nút nằm ở đâu: AI gần như chắc sẽ xếp mũi tên chia sẻ (cùng nút theo dõi) thành cột mép phải, đúng thứ điều kiện 5 của duyệt đề tài cấm (giao diện giống TikTok) |
| t_tim2 | Câu 3: "tài khoản bạn theo dõi." | t_tim 3–4,5: chạm dấu cộng trên ảnh đại diện tròn (mèo), dấu cộng thành dấu tích | LỆCH | Nội dung đúng lời, nhưng ảnh đại diện tròn có dấu cộng đính dưới là nút theo dõi đặc trưng của TikTok, nhìn ra TikTok dù không logo; trái điều kiện 5 của duyệt đề tài |
| v_phat0 | Câu 4: "Ngày 17/12, Ủy ban châu Âu" | Đồ họa tiêu đề "Ủy ban châu Âu, 17/12/2026"; nền t_co 0–1,75 (cờ EU cận) | ĐẠT | Ngày khớp lời (thêm năm đúng nguồn N1); cờ chỉ quay cận, không tòa nhà |
| v_phat1 | Câu 4: "phạt TikTok vì bốn thiết kế:" | Đồ họa: "phạt TikTok" + "1,91 tỷ euro"; nền t_co 1,75–3,5 | ĐẠT | "phạt TikTok" khớp lời; số 1,91 tỷ euro đúng số đã đọc ở câu 1 và nguồn N1; "bốn thiết kế" có ở chữ đầu beat. Xem ghi chú 3 |
| v_phat2 | Câu 4: "cuộn vô tận, tự phát," | Đồ họa: thêm "cuộn vô tận, tự phát"; nền t_co 3,5–5,0 | ĐẠT | Chữ khớp lời |
| v_phat3 | Câu 4: "video ngắn và đề xuất cá nhân hóa cao." | Đồ họa: thêm "video ngắn", "đề xuất cá nhân hóa cao"; nền t_co 5,0–8,0 | ĐẠT | Chữ khớp lời, đủ bốn thiết kế đúng nguồn |
| t_tu0 | Câu 5: "Cuộn vô tận là kéo mãi vẫn còn video," | t_tim 4,5–7,2: ngón cái vuốt lên liên tục, mỗi lần một video mới | ĐẠT | Đúng cơ chế cuộn vô tận; chỉ tay, áo hoodie của reel |
| t_tu1 | Câu 5: "tự phát là video sau tự chạy," | t_ban 5,6–7,7: máy trên bàn, video sau tự bắt đầu, không tay | ĐẠT | Đúng cơ chế tự phát; màn hình sáng có nội dung |
| t_tu2 | Câu 5: "không cần bấm." | t_ban 7,7–10: kéo lùi, máy một mình vẫn chạy | ĐẠT | Đúng "không cần bấm", không có tay |
| t_luot4 | Câu 6: "Theo dữ liệu Ủy ban dẫn, người dùng" | t_luot 7,6–10: vuốt nhanh liên tục, video nối video | ĐẠT | Câu nói về người dùng nên có Khoa (chỉ tay) |
| v_500 | Câu 6: "dễ dàng xem hơn 500 video một ngày." | Đồ họa: "Theo dữ liệu Ủy ban châu Âu dẫn" + "hơn 500 video" + "mỗi ngày"; nền t_tim 7,2–10 (vuốt tiếp) | ĐẠT | Số 500 khớp lời và nguồn N1, đúng chủ thể "dữ liệu Ủy ban dẫn" |
| t_dem0 | Kết: "Tóm lại, Ủy ban châu Âu" | t_dem 0–1,9: qua vai Khoa nằm giường lướt lúc khuya | ĐẠT | Câu kết nói chuyện người dùng khó dừng, hình cho thấy chính tình huống đó; 1,9 giây chuyển ý |
| t_dem1 | Kết: "cho rằng chính thiết kế làm người dùng" | t_dem 1,9–4,3: ngón cái lưỡng lự trên màn hình | ĐẠT | Đúng ý thiết kế giữ người dùng |
| t_dem1b | Kết: "khó dừng," | t_dem 4,3–5,2: vẫn vuốt thêm một lần | ĐẠT | Đúng "khó dừng" |
| v_sua0 | Kết: "và buộc TikTok tắt cuộn vô tận," | Đồ họa: "Ủy ban châu Âu buộc TikTok" + "tắt cuộn vô tận"; nền t_dem 5,2–6,8 (màn hình thẻ đồng hồ cát, không chữ) | ĐẠT | Chữ khớp lời và nguồn N1; chữ do phu_hinh.py, AI không vẽ chữ |
| v_sua1 | Kết: "thêm quãng nghỉ." | Đồ họa: thêm "thêm quãng nghỉ"; nền t_dem 6,8–8,0 (đồng hồ cát) | ĐẠT | Chữ khớp lời; nền đồng hồ cát đúng ý quãng nghỉ |
| t_dem2 | Chào: "Hẹn gặp lại các bạn nhé." | t_dem 8–10: Khoa úp máy lên tủ đầu giường, tắt đèn | ĐẠT | Kết tự nhiên, người dùng dừng lướt |

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| t_luot.mp4 | 10,0 | 0 | ĐẠT |
| t_ban.mp4 | 10,0 | 0 | ĐẠT |
| t_tim.mp4 | 10,0 | 0 | ĐẠT |
| t_co.mp4 | 10,0 | 0 | ĐẠT |
| t_dem.mp4 | 10,0 | 0 | ĐẠT |

## Ghi chú

1. **Prompt đủ sáu ý và kiểu ảnh thật:** cả năm prompt Gemini (t_luot, t_ban, t_tim, t_co, t_dem) có PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE (ảnh thật, không 3D, CGI, hoạt hình), MUST NOT APPEAR, chia đoạn 2 giây và thời lượng 10 giây. Màn hình đang dùng đều sáng và có nội dung (bảng tin video dọc chung, đồng hồ cát), không màn hình đen. Điện thoại trơn, không logo; không tòa nhà; cờ EU chỉ cận trên nền trời. Chữ và số đều chèn bằng `phu_hinh.py`. Khoa có ảnh tham chiếu 5-khoa.png, bộ đồ riêng (hoodie xám than, jogger xanh đậm), không nói "same outfit", chỉ xuất hiện ở câu nói về người lướt.
2. **Mốc giây t_luot (không làm LỆCH, nên chỉnh khi sửa):** cut t_luot3 là 5,6–7,6 nhưng đoạn "vạch tiến trình đầy tới cuối" trong prompt là 6–8 giây, nên khoảnh khắc đầy vạch có thể rơi vào t_luot4 (câu 6), và 0,4 giây đầu t_luot3 là cảnh qua vai. Nên đổi SEGMENTS của prompt t_luot cho trùng cut: 4–5,6 qua vai; 5,6–7,6 ngón cái dừng, vạch đầy hẳn trước giây 7,5; 7,6–10 vuốt nhanh. Tương tự t_ban: đặt lần video tự chuyển thứ hai vào khoảng 6–7 giây (trong cut t_tu1 5,6–7,7).
3. **v_phat1:** đạt vì số đúng, nhưng nếu sửa t_co0 như dưới (đưa 1,91 tỷ euro lên câu 1) thì nên đổi dòng "1,91 tỷ euro" ở v_phat1 thành "vì 4 thiết kế" cho chữ khớp đúng lời lúc đó và khỏi lặp.
4. **Tu/den là tạm:** sau khi thu giọng phải khớp lại tu/den theo thời lượng thật, chạy lại `khop_hinh.py --ke-hoach`; mã kế hoạch đổi thì phải duyệt lại.
5. Liên tục bối cảnh: t_tim là phòng ngủ, t_luot là phòng khách sofa; v_500 (nền t_tim, phòng ngủ) nối ngay sau t_luot4 (sofa). Chấp nhận được vì t_tim chỉ thấy tay và nền nhòe, nhưng có thể đổi SCENE t_tim sang cùng sofa phòng khách cho liền mạch.
6. Đoạn mẫu chung trong prompt cờ EU (t_co) còn các dòng HANDS, DEVICES, WATER không liên quan; nên bỏ để AI khỏi thêm tay hay điện thoại vào cảnh cờ.

## Cách sửa các hình LỆCH (không tạo thêm clip, không tốn thêm giây)

- **t_co0:** chuyển thành mục đồ họa `nguon: ["gemini","phu"]`: thêm một khối `phu` (`canh: "chu"`, `nen: {tep: "t_co.mp4", tu: 8.0}`, tiêu đề "Châu Âu phạt TikTok", dòng "1,91 tỷ euro" màu vàng, `hien_cut: 0`). Nền vẫn dùng đúng t_co 8–10 nên bảng giây không đổi.
- **t_tim1, t_tim2 (một prompt chung cho t_tim.mp4, sửa ở mọi bản chép trong t_tim0, t_tim1, t_tim2, t_tu0):** thêm vào prompt: "Each icon appears alone, large, in the CENTER of the screen, then fades; nothing is ever placed along the right edge and there is no vertical column of buttons." Đổi đoạn theo dõi 3–4,5 giây thành: "a small profile card slides up in the center of the screen with a round photo of a cat and one plain rounded button below it; the thumb taps the button and it turns into a check mark" (bỏ dấu cộng đính trên ảnh đại diện). Đoạn chia sẻ 2–3 giây: "a plain curved share arrow appears in the center, the thumb taps it, a row of colorful round icons slides up from the bottom and away". Thêm vào MUST NOT APPEAR: "a column of icons on the right edge, a round avatar with a plus badge, any layout resembling a real short-video app".

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

# Duyệt hình khớp lời (qualcomm-chip-ai-phu-reel)

Mã dựng: b11365959e

Người duyệt: Claude mây (subagent duyệt hình riêng)

Đã mở từng ảnh trong `khop-hinh/` theo đúng tên trong bảng (25 ảnh), và tách khung từ bản dựng `doc_qualcomm-chip-ai-phu/qualcomm-chip-ai-phu-doc.mp4` (mỗi 0,5 giây, khung giữa mỗi hình ở cỡ 1080x1920 và quanh vài chỗ nối). Mã dựng đã chạy lại bằng `khop_hinh.py --ma`, khớp với `khop-hinh-bang.md`.

Duyệt lại sau khi dựng lại (đổi khung cắt hình 12 và 19; mã dựng không tính khung cắt nên giữ nguyên): mở lại hai hình ở cỡ 1080x1920 và xem nhiều khung trong hai đoạn đó, lướt `_bang.jpg`. So điểm ảnh khung giữa bản cũ và bản mới thì chỉ hình 12 và 19 đổi.

| # | Giây | Clip | Lời đang đọc | Kết quả | Ghi chú |
|---|---|---|---|---|---|
| 1 | 0.0–1.1 | g_mic0 | Chào các bạn, | ĐẠT | Phụ nữ đeo tai nghe dây nói vào điện thoại, chữ "Thêm chip riêng?"; hợp câu mở. |
| 2 | 1.1–3.2 | u_chip0 | sao Qualcomm còn định làm thêm chip riêng | ĐẠT | Cận một chip đen không nhãn trên bo mạch xanh, minh họa "chip riêng"; yếu vì là kiểu chip có chân, không phải chip điện thoại. |
| 3 | 3.2–4.8 | g_pho0 | cho AI trên điện thoại? | ĐẠT | Phụ nữ nhìn từ sau giơ điện thoại đang mở máy ảnh trên phố; hợp "trên điện thoại", không thấy gì riêng về AI. |
| 4 | 4.8–8.0 | k_t1 | CEO Qualcomm, ông Amon, kể lý do: | ĐẠT | Hai tay sơn móng đỏ cầm điện thoại, thấy mặt lưng. Hình chung; yếu vì không có gì cho thấy Qualcomm hay ông Amon, lại kéo dài 3,2 giây. |
| 5 | 8.0–8.9 | k_t2 | có hãng AI muốn | ĐẠT | Hai tay gõ điện thoại; hình chung, không cho thấy hãng AI nào. |
| 6 | 8.9–11.7 | v_100a | đến năm 2028, điện thoại chạy được | ĐẠT | Thẻ "Hãng AI muốn, theo lời CEO Qualcomm, Năm 2028" trên nền tay cầm điện thoại đang chạy thanh tiến trình; đúng số. |
| 7 | 11.7–14.7 | v_100b | mô hình AI rất lớn, cỡ 100 tỷ tham số, mà | ĐẠT | Thẻ thêm "100 tỷ tham số", đúng số đang đọc. |
| 8 | 14.7–16.4 | v_100c | pin vẫn dùng cả ngày. | ĐẠT | Thẻ thêm "pin dùng cả ngày", đúng lời. |
| 9 | 16.4–17.6 | k_t3 | Muốn vậy, điện thoại | ĐẠT | Cô gái nằm dùng điện thoại; hợp chữ "điện thoại". |
| 10 | 17.6–19.6 | v_can0 | vừa phải tính rất nhiều, vừa phải | ĐẠT | Thẻ "Điện thoại cần: Tính toán rất nhiều / Dữ liệu thật nhanh / Tốn ít điện"; đúng ý (ba dòng hiện cùng lúc). |
| 11 | 19.6–22.3 | q_xa | đưa dữ liệu giữa bộ nhớ và chip thật nhanh, | ĐẠT | Sơ đồ "Bộ nhớ" và "Chip tính toán", các chấm dữ liệu chạy giữa hai khối; đúng lời. |
| 12 | 22.3–23.8 | k_pin0 | lại còn phải tiết kiệm điện. | ĐẠT | Thấy rõ bàn tay cầm dây sạc trắng cắm vào đáy điện thoại, hợp chuyện pin, điện. Yếu: phụ đề đè lên đầu cắm, màn hình đen, cận và mờ, gợi việc sạc hơn là tiết kiệm điện. |
| 13 | 23.8–25.3 | r_wafer0 | Cách của Qualcomm: | ĐẠT | Các tấm wafer silicon, chữ "Chồng bộ nhớ"; cảnh chung về làm chip. |
| 14 | 25.3–26.7 | k_vi0 | làm một con chip riêng, | ĐẠT | Cận bo mạch nhiều chip nhỏ; yếu vì không chip nào được làm nổi, giữa khung là một linh kiện nhỏ ghi "306", và đây không phải bo điện thoại. |
| 15 | 26.7–31.1 | q_chong | chồng bộ nhớ tiết kiệm điện ngay lên trên, để dữ liệu đỡ phải đi xa. | ĐẠT | Sơ đồ ba lớp "Bộ nhớ" chồng lên "Chip tính toán", nhãn "đường đi ngắn lại"; đúng lời. |
| 16 | 31.1–33.5 | v_phu0 | Theo ông Amon, con chip đó rất nhỏ, | ĐẠT | Thẻ "Chip phụ rất nhỏ, theo lời CEO Qualcomm": điện thoại có chip chính lớn và chip phụ nhỏ. |
| 17 | 33.5–34.8 | v_phu1 | sẽ làm bộ xử lý phụ | ĐẠT | Thẻ thêm nhãn "bộ xử lý phụ", trùng lời. |
| 18 | 34.8–36.1 | k_dt0 | cho điện thoại hoặc | ĐẠT | Người đàn ông dùng điện thoại ở bàn cà phê; đúng chữ "điện thoại" (vẻ gãi đầu hơi bối rối). |
| 19 | 36.1–37.9 | k_tab0 | máy tính bảng. | ĐẠT | Tay cầm máy tính bảng nhìn từ sau, thấy góc trên bên trái và cạnh máy nên nhận ra ngay; hình gần như đứng yên. |
| 20 | 37.9–40.5 | k_t0 | Tóm lại: Qualcomm muốn thêm chip phụ để | ĐẠT | Cận tay cầm điện thoại; hình chung cho câu tóm lại, quá cận, kéo dài 2,6 giây. |
| 21 | 40.5–41.6 | s_cs0 | điện thoại tự chạy được | ĐẠT | Người bên cửa sổ chạm điện thoại đặt trên bậu; hợp chữ "điện thoại", màn hình sáng nhưng gần như trắng trơn. |
| 22 | 41.6–42.7 | u_ban0 | mô hình AI lớn hơn | ĐẠT | Phụ nữ cầm điện thoại, laptop bên cạnh; hình chung, không cho thấy mô hình AI. Không thấy logo. |
| 23 | 42.7–44.8 | t_dem0 | mà vẫn tiết kiệm điện, và sẽ | ĐẠT | Người đàn ông trên giường buổi tối cầm điện thoại rồi đặt xuống tủ đầu giường; minh họa yếu: giữa hình điện thoại gần khuất khỏi khung, lúc đầu màn hình hiện đồng hồ cát (dễ hiểu là đang chờ). |
| 24 | 44.8–48.1 | v_mwc0 | công bố chip tại triển lãm di động MWC. | ĐẠT | Thẻ "Còn chờ công bố tại triển lãm MWC" đúng lời; yếu vì nền là nhà ga có khách kéo vali, không phải triển lãm. |
| 25 | 48.1–50.6 | s_bc0 | Hẹn gặp lại các bạn nhé. | ĐẠT | Phụ nữ đứng nhìn bầu trời buổi tối, hợp lời chào kết; sau đó là thẻ Dealy "Hẹn gặp lại". |

## Kiểm chung

- Hình lặp: không có cảnh nào dùng hai lần. Thẻ chữ hình 6–8 và 16–17 đổi trạng thái theo cụm từ, không tính là lặp. Gần giống nhau (không tính là lặp): hình 4, 5, 20 đều là cận tay cầm điện thoại; hình 4 và 19 là cùng kiểu tay móng đỏ (một điện thoại, một máy tính bảng).
- Chữ "minh họa": không thấy.
- Logo Gemini hoặc Flow: soát góc dưới phải khung giữa cả 25 hình (có tăng tương phản), không thấy. Tệp gốc `t_dem.mp4` có ngôi sao Gemini nhưng bản dựng đã cắt mất.
- Logo, tên hãng thật: không đọc được cái nào. Hình 4 có mép trên chữ tên hãng ló ra trên ngón tay, không đọc được.
- Tay, mặt: không thấy lỗi.
- Chữ đè hoặc bị cắt: không thấy ngoài hai chỗ chuyển mờ thoáng qua (khoảng 19,5 và 48,0 giây), không tính là lỗi. Ở hình 11 và 15, chữ "Chip tính toán" mờ, dòng "nơi xử lý" khó đọc trên điện thoại.
- Số trên đồ họa: 2028 và 100 tỷ trùng số đang đọc.
- Đứng hình: `freezedetect` (ngưỡng 0,7 giây) báo một đoạn 0,83 giây từ giây 36,75 (hình 19, cảnh quay gần như tĩnh). Bộ quét của dự án (`kiem_chuyen_dong`, `check_motion`) trên cùng bản dựng đạt cả năm mục, và phép đo chuyển động thấp nhất theo cách của `check.py` là 2,06 (cần > 0,8). Không tính là lỗi khớp hình.

## Nhắc khi đăng (không tính vào kết luận)

- Có clip AI trông như thật: bật nhãn "Thông tin về AI" khi đăng.

Kết luận: ĐẠT

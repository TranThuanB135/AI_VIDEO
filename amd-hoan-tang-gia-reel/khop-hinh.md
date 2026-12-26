# Duyệt khớp hình–lời (amd-hoan-tang-gia-reel), vòng 3

Mã dựng: 67fdcb7235
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 26/12/2026

Phạm vi: phim đã dựng `C:\Users\trant\AppData\Local\Temp\doc_amd-hoan-tang-gia\amd-hoan-tang-gia-doc.mp4` (1080x1920, 24 fps, 1265 khung, 52,7 giây). Đã đọc script.py, research.md, de-tai.md (điều kiện hình), khop-hinh-bang.md, SKILL.md mục 0c và 5; mở đủ 25 ảnh khop-hinh/. Tự trích bằng ffmpeg: đầu, giữa, cuối mỗi hình; cả phim mỗi 0,25 giây; khung liền nhau quanh mọi chỗ đổi hình; khung cỡ đầy đủ và cắt phóng (card, thùng máy, chip, bàn tay, thẻ, góc phải dưới); đối chiếu khung nền với clip gốc để tìm nhảy đoạn; đo độ chênh khung để tìm đứng, lặp. `khop_hinh.py --ma` in đúng 67fdcb7235.

KHÔNG kiểm được: không nghe tiếng (chưa kiểm phát âm, giọng, nhạc, độ khớp tiếng với chữ bằng tai; chỉ đo máy được -14,4 LUFS, đỉnh -1,1 dBFS, không có khoảng lặng dài ngoài đoạn logo cuối); không xem phát liên tục theo thời gian thực (chỉ xem khung); không xem trên điện thoại thật, không xem lớp giao diện Facebook đè lên.

| # | Clip | Giây | Lời đang đọc | Kết quả | Ghi chú |
|---|---|---|---|---|---|
| 1 | g_card0 | 0.0–1.1 | Chào các bạn, | ĐẠT | Card đen trơn hai quạt trên tay, đèn bàn, cây thông mờ; "Radeon tăng giá?" có từ khung 0; hình chuyển động. |
| 2 | g_card1 | 1.1–2.5 | giá card đồ họa Radeon | ĐẠT | Cùng card đang xoay, thấy cạnh. Dấu linh kiện li ti ở cạnh không đọc được. |
| 3 | g_card2 | 2.5–4.2 | có còn tăng nữa không? | ĐẠT | Xoay sang mặt lưng; tối hơn hai hình trước nhưng vẫn tách khỏi nền. |
| 4 | g_noel0 | 4.2–5.5 | Theo PC Gamer, | ĐẠT | Thùng máy có card bên trong, đèn dây; chữ to "Được cho là hoãn". |
| 5 | v_hoan0 | 5.5–9.1 | đợt tăng giá card Radeon dự kiến trong tháng 12 | ĐẠT | Thẻ "Đợt tăng tháng mười hai / giá card Radeon". Nền chạy nối tiếp hình 4. |
| 6 | v_hoan1 | 9.1–10.8 | được cho là hoãn. | ĐẠT | Dòng vàng "được cho là hoãn" hiện đúng lúc đọc. |
| 7 | g_ke0 | 10.8–12.9 | Nhưng hoãn chưa phải hết tăng: | ĐẠT | Tay chạm hộp đen trơn trên kệ; "Hoãn, chưa hết tăng". Tay đủ ngón. |
| 8 | v_dau0 | 12.9–13.9 | đầu năm sau giá | ĐẠT | Mốc "Tháng mười hai" và "Đầu năm sau" khớp câu. Nền nối tiếp hình 7, mép hộp không còn bóng đôi. |
| 9 | v_dau1 | 13.9–16.4 | vẫn được cho là sẽ tăng, và PC Gamer | ĐẠT | "vẫn được cho là tăng" đúng độ chắc. Nền phóng chậm, không nhảy. |
| 10 | v_dau2 | 16.4–19.7 | nhận định mức tăng có thể mạnh hơn đợt vừa hoãn. | ĐẠT | "↑ Có thể mạnh hơn" màu đỏ, kèm "so với đợt vừa hoãn"; không kèm con số. |
| 11 | g_chip0 | 19.7–21.8 | Lý do, theo PC Gamer, | ĐẠT | Cận bo mạch, chip vuông và chip nhớ; "Chip nhớ tăng giá". |
| 12 | g_chip1 | 21.8–22.9 | là giá chip nhớ | ĐẠT | Vẫn cận chip nhớ; vân chữ mờ trên chip không đọc được, không logo. |
| 13 | v_nho0 | 22.9–25.1 | GDDR6 đang tăng lại, | ĐẠT | "Chip nhớ GDDR6 / giá đang tăng lại". Nền nối tiếp hình 12, không lặp đoạn. |
| 14 | v_nho1 | 25.1–27.8 | gần mức cao nhất hồi tháng ba. | ĐẠT | Thêm "gần mức cao nhất hồi tháng ba", đúng lời, đọc được. |
| 15 | g_card3 | 27.8–29.9 | Còn giá card đang bán vẫn tăng: | ĐẠT | Mặt lưng card trên tay; "Giá bán vẫn tăng". |
| 16 | v_gia0 | 29.9–32.4 | theo NoobFeed, ở nhiều thị trường, giá nói chung | ĐẠT | Thẻ "Giá card đồ họa nói chung", "Ở nhiều thị trường", "+6%". Nền nối tiếp hình 15, không còn bóng tay đôi. |
| 17 | v_gia1 | 32.4–34.9 | tháng này tăng thêm khoảng 6%, | ĐẠT | "Tháng này, khoảng +6%" đúng lời và nguồn. |
| 18 | v_gia2 | 34.9–36.9 | cả năm nay khoảng 50%. | ĐẠT | "Cả năm nay, khoảng +50%" hiện đúng lúc; hai thanh đúng tỉ lệ, không đè chữ. |
| 19 | g_ke1 | 36.9–39.5 | Riêng giá card nói chung, NoobFeed cho là | ĐẠT | Dãy hộp đen trơn trên kệ, không chữ, không nhãn giá; đoạn nguồn mới chạy bình thường. |
| 20 | v_giam0 | 39.5–40.6 | đầu năm sau có thể | ĐẠT | "Giá card đồ họa nói chung / đầu năm sau" đúng đối tượng; nền bo mạch trung tính. |
| 21 | v_giam1 | 40.6–42.0 | dịu bớt. | ĐẠT | "↓ có thể dịu bớt" hiện đúng lúc đọc. |
| 22 | v_ket0 | 42.0–44.7 | Tóm lại: tin hoãn tăng giá Radeon | ĐẠT | "Tóm lại / Tin hoãn tăng giá Radeon" khớp từng chữ. |
| 23 | v_ket1 | 44.7–47.7 | chưa được xác nhận, còn theo hai trang tin, giá | ĐẠT | "chưa được xác nhận" hiện đúng lúc đọc. |
| 24 | v_ket2 | 47.7–50.1 | chip nhớ vẫn đẩy giá card lên. | ĐẠT | "Giá chip nhớ vẫn đẩy giá card lên" đúng lời. |
| 25 | g_noel1 | 50.1–52.7 | Hẹn gặp lại các bạn nhé. | ĐẠT | Tay đặt yên trên thùng máy, nối liền từ nền thẻ trước (không còn nhấc lên đặt xuống lại); cuối là thẻ logo Dealy, mờ về đen. |

## Ba khung đầu (điều kiện 17)

- 0,1 giây: card hai quạt trên tay, sáng, thấy rõ; chữ to "Radeon tăng giá?" đã có; đèn cây thông chỉ là điểm sáng phía sau; đang chuyển động. ĐẠT.
- 1,5 giây: card đang xoay, thấy cạnh và quạt; chữ to và phụ đề không che card quá mức, không đè nhau. ĐẠT.
- 3,0 giây: mặt lưng card; tối nhất trong ba khung nhưng vẫn tách khỏi nền. ĐẠT.

## Kiểm riêng

- Không thấy logo hay chữ thương hiệu thật trên card, chip, hộp, thùng máy; không thấy dấu sao của Gemini ở góc phải dưới. Nhãn li ti ở cạnh card (1,2–2,5 giây), vân chữ trên chip nhớ (19,7–22,9 giây) và tấm bạc nhỏ trong thùng máy (4,2–10,8 giây) không đọc được. Không mặt người; không thấy ngón tay thừa hay méo ở các khung đã xem.
- Chữ trên thẻ không sai chính tả, khớp research.md (6%, 50%, GDDR6, Radeon, "được cho là", "có thể", "khoảng"); không có tên nguồn trên thẻ (tên nguồn chỉ ở phụ đề lời đọc). Không khung nào chủ yếu là chữ.
- Các chỗ sửa từ vòng 2 đã kiểm trên phim: nền v_hoan, v_dau, v_nho, v_gia, v_ket chạy nối tiếp hình liền trước; nền v_dau phóng chậm, không nhảy; g_ke1 và g_noel1 đoạn mới ổn; thẻ tóm lại có "Radeon"; "↑ Có thể mạnh hơn" màu đỏ. Đạt cả.
- Không thấy hình đứng, lặp khung hay giật trong các hình và nền thẻ; đoạn đứng duy nhất là thẻ logo cuối (khoảng 51,9–52,2 giây).

## Lưu ý (không chặn)

1. "Tháng này", "Cả năm nay", "đầu năm sau" (giọng, thẻ, phụ đề) chỉ đúng khi đăng trước 31/12/2026.
2. Khi đăng Facebook phải bật nhãn "Thông tin về AI".
3. 42,0–50,1 giây: khoảng 8 giây nền thùng máy tối, chuyển động rất nhẹ, gần như cảm giác đứng.
4. 30,1–36,9 giây: "+6%" hiện trước khi giọng đọc tới khoảng 3,8 giây; nửa dưới thẻ trống chờ hàng +50%; dòng "Ở nhiều thị trường" nhỏ, xám, khó đọc trên điện thoại.
5. Chữ to "Hoãn, chưa hết tăng" (10,8–19,7 giây) không có "được cho là" (thẻ ngay dưới có). Dòng cuối thẻ tóm lại (47,7–50,1 giây) bỏ "theo hai trang tin"; phụ đề có nói nên người tắt tiếng vẫn đọc được.
6. 5,5–10,8, 13,1–19,7, 23,1–27,8, 30,1–36,9 và 39,5–42,0 giây: chữ to đầu nhịp nằm đè lên viền trên của thẻ, sát tên thẻ. Đọc được; là kiểu chung của các reel kênh.
7. Chữ to tắt khoảng 0,1 giây trước mỗi lần sang nhịp (10,8; 19,75; 27,8; 36,9; 42,0 giây); chồng mờ ngắn làm chữ hai lớp chồng nhau thoáng qua (ví dụ 42,0–42,2 giây).
8. Hộp đen trơn (10,8–19,7 và 36,9–39,5 giây) không tự đọc ra là hộp card; nền bo mạch ở "dịu bớt" (39,5–42,0 giây) là nền chung, không diễn tả gì thêm.
9. Điều kiện 2 ghi chip "không in chữ": chip nhớ vẫn có vân mờ giống chữ khắc, không đọc được, cỡ điện thoại gần như không thấy.
10. Dấu logo xoay ở góc phải trên có lúc trông như chữ "p" hoặc "q" (hoạt ảnh thương hiệu của engine).

Kết luận: ĐẠT

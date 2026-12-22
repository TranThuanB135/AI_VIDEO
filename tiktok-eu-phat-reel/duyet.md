# Duyệt kịch bản: tiktok-eu-phat (Vì sao lướt TikTok khó dừng tay, bốn thiết kế châu Âu nêu tên)

Mã kịch bản: f2515179e9
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 22/12/2026. Không viết kịch bản này. Đã tự mở ba nguồn T ngày 22/12/2026:
- N1 PDF IP/26/2854: "Brussels, 17 December 2026"; "€1.91 billion"; "design features such as infinite scroll, autoplay, short videos and highly personalised feeds"; "Publicly available data suggests that users can easily watch more than 500 videos per day"; phải "change the design of its service", gồm "disabling key addictive features such as infinite scroll", "effective 'screen time breaks'", ngăn trẻ vị thành niên dùng ban đêm. Không nói "lần đầu", "lớn nhất".
- N2 digital-strategy (17/12/2026): cùng bốn thiết kế, "reinforce the excessive and compulsive use of its service"; "TikTok must now adapt its design and set effective usage boundaries and safeguards". Không có số 500 video.
- N3 newsroom.tiktok.com (18/06/2020): "the videos you like or share, accounts you follow, comments you post, and content you create"; "A strong indicator of interest, such as whether a user finishes watching a longer video from beginning to end" được tính nặng hơn "a weak indicator, such as whether the video's viewer and creator are both in the same country"; cài đặt máy "receive lower weight".
Mọi câu khẳng định trong kịch bản đều tìm thấy trong ba nguồn trên, trừ chỗ câu 6 bỏ mất chữ "có thể" (xem bảng).

`check.py`: các HỎNG còn lại đều về clip chưa tạo, `doi-chieu-truoc.md`, bảng ảnh (bình thường ở bước này). LƯU Ý đáng kể: câu 1 dài 19 từ; ước **~53 giây** (170 từ), trong khi `kich-ban.md` ghi "khoảng 150 từ, ước 45 giây".

## Cả bài
1. Câu hỏi của người xem: rõ ngay ở câu 1, đúng `hook_q` ("vì sao lướt TikTok khó dừng tay"). Nhưng câu trả lời trực tiếp ("chính thiết kế làm khó dừng") để tận câu 7; câu 2–3 nói về cách chọn video mà không nối lại với câu hỏi "khó dừng".
2. Bất ngờ ở câu: câu 2 là ứng viên (xem hết một video dài = dấu hiệu mạnh). Nhưng viết như câu thông tin, chưa nói ra điều người xem không để ý: **không cần bấm thích, chỉ xem hết là đã "khai" mình quan tâm** (kỹ thuật 4). Câu 6 (hơn 500 video) là bất ngờ thứ hai nhưng ở khoảng giây 33–37. Bất ngờ hiện có là yếu: SỬA (bảng, câu 2).
3. Đặc thù: có. Tên TikTok, số 1,91 tỷ euro, ngày 17/12, bốn thiết kế đúng chữ Ủy ban, tín hiệu "xem hết video dài" đúng chữ TikTok, 500 video. Thay đề tài khác vào thì không đọc được.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài (câu "máy đánh bạc" đã bỏ). Chấp nhận được với reel giải thích ngắn, không bắt buộc.
5. Một mạch (câu bỏ được): mạch nhảy ở câu 4. Câu 2–3 giải thích "trang đề xuất" trước khi tên gọi đó xuất hiện; câu 4 đọc tên bốn thiết kế mà không nối "đề xuất cá nhân hóa cao" với cách chọn video vừa kể, nên người nghe thấy như hai bài ghép. Câu 4 lặp lại việc phạt đã nói ở câu 1 ("Ủy ban châu Âu phạt TikTok"), phần lặp đó bỏ được để rút thời lượng. Không câu nào bỏ hẳn được.
6. Kết: `ket='chot'` đúng kiểu: câu 7 nhắc kết luận, câu 8 "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận. Nhưng câu chốt nói về Ủy ban, không phải điều người xem mang đi; `title.txt` có sẵn câu mang đi được ("Khó dừng lướt không chỉ do thói quen, mà nằm ở thiết kế"), nên đưa ý đó vào câu 7. "thêm quãng nghỉ" mơ hồ (bảng).
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "TikTok bị EU phạt 1,91 tỷ euro vì cuộn vô tận và video tự chạy tiếp" khớp câu 1, 4, 5. Video giữ lời hứa. Lưu ý: tiêu đề nêu hai trong bốn thiết kế (không sai, Ủy ban dùng "such as"); thân mô tả dùng "tự phát" (xem lỗi câu 4–5). Mục "Chủ dự án chọn" trong `tieu-de-de-xuat.md` còn trống: tiêu đề cuối do chủ chọn, chọn xong thì kiểm lại khớp nội dung đã sửa.

Tám kỹ thuật: có 1 (câu 1), 4 (câu 5 nhẹ; câu 2 chưa nói ra), 5 (500 video, câu 6), 8 (câu 7). Kỹ thuật 7 mà `kich-ban.md` khai ở câu 2 chưa thành "lý do bất ngờ" vì câu không có vế "không cần bấm thích". Kỹ thuật 6 (cãi ý quen "khó dừng là do mình thiếu ý chí") có sẵn trong `title.txt`, chưa vào lời đọc. Đủ mức tối thiểu khi câu 2 được sửa.

Điều kiện của `de-tai.md`:
1. Tin phạt ở câu 1 và câu 4 (câu nguồn); câu 6, 7 cũng là lời Ủy ban (số liệu, kết luận, yêu cầu sửa). Không nói DSA chi tiết, hạn 5/2027, phạt theo ngày, kháng cáo, đúng sai: ĐẠT. Thân bài 2–6 có 3/5 câu cơ chế (2, 3, 5), có câu từ trang TikTok: ĐẠT, sát mức.
2. Chủ thể: Virkkunen đã bỏ. "500 video": có "theo dữ liệu Ủy ban dẫn" nhưng **mất chữ "có thể"**: CHƯA ĐẠT (bảng, câu 6).
3. Bất ngờ ở giây 8–12: câu 2 bắt đầu khoảng giây 6, ý "xem hết = dấu hiệu" rơi khoảng giây 9–12: ĐẠT về vị trí, nhưng cần nói ra cho rõ (bảng).
4. Chỉ bốn thiết kế, không "thông báo đẩy", không "lần đầu": ĐẠT. Câu 4 nói "phạt vì bốn thiết kế" như danh sách đóng, nguồn dùng "such as": nên đổi "nêu tên".
5. Hình: bỏ tòa nhà, cờ EU quay cận, màn hình chung, chữ số bằng `phu_hinh.py`, Khoa chỉ ở t_luot và t_dem, thẻ đồng hồ cát không chữ: ĐẠT. Còn một rủi ro ở t_tim (bảng, câu 3).
6. 26 hình, 5 clip dùng đủ 10 giây: ĐẠT (check.py).
7. Giọng trung lập: chỉ gọi TikTok khi nói về quyết định và trang của TikTok: ĐẠT.
8. `research.md` **chưa ghi** dòng "chưa kiểm được video Facebook, YouTube, TikTok tiếng Việt cùng đề tài": CHƯA ĐẠT (bảng).

## 3 giây đầu
1. Câu 1 nói: "vì sao lướt TikTok khó dừng tay", một ý, rồi lý do ở lại (bị phạt 1,91 tỷ euro). Đọc mất khoảng 5,5–6 giây (19 từ + ngắt 0,2). Phần câu hỏi xong ở khoảng giây 3,5; con số 1,91 tỷ euro đến khoảng giây 5, đúng lúc trang hay mất người (0:04–0:05). Không trượt, nhưng nên gọn (xem bảng, câu 1, gợi ý).
2. Chữ trên hình: "Khó dừng lướt?" (3 chữ, đọc trong một giây, không trùng y lời đọc "khó dừng tay"), từ khung 0 suốt 3 giây đầu. Tắt tiếng vẫn hiểu. Không trượt. Nhưng `danh-gia-fb-2026-12-19.md` mục 5.1 khuyên chữ to khung đầu có con số hoặc điều bất ngờ; nên cân nhắc "Phạt 1,91 tỷ euro" (4 chữ) hoặc ghép số vào dòng nhỏ phía dưới từ khung 0.
3. Hình 0,1s / 1,5s / 3s: cận ngón cái vuốt trên điện thoại sáng, video dọc mới hiện ngay (t_luot0) / chuyển sang t_luot1 khoảng 1,6s, lại vuốt, video khác / t_luot2 (cuối lần vuốt thứ hai, rồi cảnh qua vai Khoa ngả trên sofa phòng tối). **Chưa xem hình thật, chỉ đọc `script.py` và prompt trong `tai-nguyen.json`.** Rủi ro khi xem hình thật: cảnh phòng tối ban đêm; khung 0,1s phải là cận tay và màn hình sáng rõ, không được thành khung tối.
4. Nghe và nhìn cùng một ý: có. Câu 1 nói "lướt khó dừng tay", hình là ngón cái vuốt liên tục; cờ EU vào đúng chữ "phạt".
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp trong cùng câu, ngắn: "Chào các bạn, vì sao lướt TikTok khó dừng tay, đến mức châu Âu vừa phạt 1,91 tỷ euro?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu. Không câu nào dùng từ chỉ trỏ ("thế này", "cái này", "như vậy", "ở đây"): đã soát, không có. Không câu nào phải nhìn hình mới hiểu. Nhưng chỉ nghe thì có bốn chỗ mơ hồ hoặc nghe nhầm, ghi ở bảng "Từng câu":
- câu 2 "được tính nặng hơn" (nặng hơn cái gì?);
- câu 3 "Máy" (điện thoại của mình hay hệ thống của TikTok?);
- câu 4–5 "tự phát" (nghe như "tự phát" là tự nảy sinh, không phải "tự động phát");
- câu 7 "thêm quãng nghỉ" (nghỉ gì, lúc nào?).

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026; danh-gia-fb-2026-12-19.md, số đọc ngày 19/12/2026)
1. Mở đầu giống bài: giống kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (tay thật cầm iPhone ở 0,1s, 44% qua 3s) và "USB 16 TB" (tay cắm USB, 38% qua 3s, TB 16s). Khác ở chỗ đây là tay trong clip AI, không phải cảnh thật, và chủ đề là tin (tin AI "ChatGPT trả lời cụt" 22% qua 3s, TB 4s; Lyria 23%). Đề tài có dáng tin nên khả năng giữ người dự kiến thấp hơn kiểu "kiểm món đồ đang cầm"; `de-tai.md` đã nêu, chủ đã chọn.
2. Độ dài: check.py ước ~53 giây (170 từ), ngoài khoảng 35–45 giây cho video giải thích (bộ B), dưới 60. `kich-ban.md` ghi 45 giây là sai, phải sửa. Rút khoảng 8 giây: bỏ phần lặp "Ngày 17/12, ... phạt TikTok" ở câu 4 (ngày và số tiền đã có trên thẻ v_phat), gọn câu 1 và câu 7 (cách sửa ở bảng). Mục tiêu dưới khoảng 150 từ.
3. Bất ngờ ở khoảng giây: câu 2, khoảng giây 6–14 (ý chính khoảng 9–12): đúng khuyến nghị giây 8–12. Câu 6 (500 video) khoảng giây 33–37.
4. Kết hợp dạng: dạng giải thích có tin, kết `chot`, không xin chia sẻ hay bình luận: hợp luật. Không phải video mẹo nên không cần các bước bấm. Không có việc người xem làm được ngay.
5. Số đã cũ chưa: bộ A, B đọc 16/12 (6 ngày), đánh giá FB 19/12 (3 ngày): chưa cũ quá 14 ngày.

Hình (đọc prompt, chưa có hình thật): không tòa nhà, không logo, màn hình video dọc chung, chữ số chèn bằng code, thẻ đồng hồ cát không chữ, mọi prompt cảnh người có "photorealistic live-action". Các LƯU Ý "prompt chưa nói rõ ảnh chụp thật" của check.py là về thẻ chữ v_* (đồ họa code trên nền clip AI có sẵn prompt photorealistic), không phải lỗi. Chỗ nối và khe: các đoạn cùng clip liền nhau, không chồng; v_het2 thiếu 0,3 giây so với khe ước (xem lại sau khi có giọng). Logo Gemini và mỗi hình AI phải xem lại khi có hình thật.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 6 | Sai độ chắc của số, trái điều kiện 2 của `de-tai.md`: nguồn viết "Publicly available data **suggests** that users **can** easily watch more than 500 videos per day", lời đọc "người dùng dễ dàng xem hơn 500 video một ngày" thành như số đo. | "Theo dữ liệu công khai mà Ủy ban dẫn, người dùng **có thể** dễ dàng xem hơn 500 video một ngày." Sửa cả thẻ v_500 ("có thể xem hơn 500 video mỗi ngày"). |
| 3 | Chủ thể mơ hồ và lệch sự thật: "Máy còn dựa vào..." nghe như điện thoại của người xem tự làm; thật ra là hệ thống đề xuất của TikTok. Câu cũng thiếu "để làm gì" khi nghe riêng. | "TikTok còn dựa vào video bạn thích, chia sẻ và tài khoản bạn theo dõi để chọn video cho bạn." Đổi head "Máy [[đọc bạn]]" thành "TikTok [[đọc bạn]]" hoặc tương tự. |
| 2 | (a) "được tính nặng hơn" thiếu vế so sánh, người nghe không biết nặng hơn cái gì (nguồn: nặng hơn tín hiệu yếu như người xem và người đăng ở cùng nước). (b) Bất ngờ chưa nói ra: người xem không nhận ra mình đã "khai" sở thích mà không bấm gì (kỹ thuật 4). (c) Trang viết năm 2020, câu dùng thì hiện tại. | Ví dụ: "Theo trang giải thích TikTok viết năm 2020, dù bạn không bấm thích, chỉ cần xem hết một video dài là dấu hiệu mạnh cho thấy bạn quan tâm, và được dùng để chọn video tiếp theo." ("strong indicator of interest" là T; vế "dù không bấm thích" ghi mức K trong `research.md` vì chỉ là giải thích.) Cập nhật thẻ v_het theo câu mới. |
| 4, 5 | "tự phát" chỉ nghe thì hiểu là "tự nảy sinh" (phong trào tự phát), không phải autoplay. Câu 5 giải thích nhưng câu 4 đã đọc trước. | Viết "tự động phát" ở câu 4, câu 5, thẻ v_phat2 và thân `title.txt`. |
| 4 | (a) Lặp việc phạt của câu 1, tốn khoảng 3 giây. (b) "phạt TikTok vì bốn thiết kế" như danh sách đóng, nguồn viết "such as". (c) "đề xuất cá nhân hóa cao" cụt, không nối với câu 2–3 nên mạch đứt. | "Ủy ban châu Âu nêu tên bốn thiết kế: cuộn vô tận, tự động phát, video ngắn và trang đề xuất cá nhân hóa cao, chính là cách chọn video vừa kể." Ngày 17/12 và 1,91 tỷ euro giữ trên thẻ v_phat. |
| 7 | (a) "thêm quãng nghỉ" mơ hồ: nghỉ gì, lúc nào? (nguồn: "screen time breaks"). (b) Câu chốt nói về Ủy ban, chưa phải điều người xem mang đi. | "Tóm lại, khó dừng lướt không chỉ tại bạn: Ủy ban châu Âu cho rằng chính thiết kế làm người dùng khó dừng, và buộc TikTok tắt cuộn vô tận, thêm quãng nghỉ khi dùng lâu." (Vế đầu là tóm ý N2 "reinforce the excessive and compulsive use", ghi mức trong `research.md`.) Sửa thẻ v_sua1 cho khớp. |
| cả bài | Dài ~53 giây (check.py), ngoài 35–45 giây; `kich-ban.md` ghi sai "150 từ, 45 giây". | Rút như câu 4 ở trên; câu 1 có thể gọn thành "Chào các bạn, vì sao lướt TikTok khó dừng tay, đến mức châu Âu phạt 1,91 tỷ euro?" (bỏ "vừa"). Chạy lại check.py, ghi đúng số từ và giây vào `kich-ban.md`. |
| 3 (hình t_tim) | Prompt cho trái tim, mũi tên chia sẻ và **dấu cộng trên ảnh đại diện tròn**: bộ ba này là cột nút đặc trưng của TikTok; Gemini dễ xếp dọc mép phải, trái điều kiện 5 của `de-tai.md`. | Ghi rõ trong prompt: các biểu tượng hiện ở giữa màn hình, từng cái một rồi mờ đi, không xếp thành cột mép phải; bỏ "ảnh đại diện tròn có dấu cộng", thay bằng dấu cộng trơn lớn đổi thành dấu tích ở giữa màn hình. Xem lại khi có hình thật. |
| research.md | Thiếu dòng điều kiện 8 của `de-tai.md` (chưa kiểm video Facebook, YouTube, TikTok tiếng Việt cùng đề tài). Bảng từng câu phải cập nhật theo lời mới (câu 2, 3, 4, 6, 7). `tai-nguyen.json` "cau" có 7 mục, check.py báo lệch với 6 câu của shot (thẻ cuối tính riêng): kiểm lại cho khớp. | Thêm dòng; cập nhật bảng và "cau". |

Gợi ý không bắt buộc (người viết quyết, ghi lý do nếu không làm):
- Chữ to khung đầu có con số ("Phạt 1,91 tỷ euro"), theo `danh-gia-fb-2026-12-19.md` mục 5.1.
- Câu 6 có thể dùng `cam='surprised'` (tách shot riêng) cho đúng ghi chú giọng "ngạc nhiên vừa phải". Các dấu ngắt ghi trong cột Giọng đều đã có `<#0.2#>`/`<#0.3#>` trong `say`.
- 1,91 tỷ euro chưa quy ra tiền Việt (check.py LƯU Ý); chỉ quy nếu có tỷ giá nguồn chính, ghi ngày.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

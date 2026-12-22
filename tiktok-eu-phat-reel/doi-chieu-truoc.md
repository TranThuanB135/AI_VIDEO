# Đối chiếu kế hoạch hình trước khi tạo clip (tiktok-eu-phat-reel), VÒNG 3

Mã kế hoạch: ee92928909

Vòng 3 (vòng cuối), 22/12/2026. Vòng 2 (mã 46736e94d0) kết luận SỬA vì clip `t_co.mp4` không có prompt; tệp này ghi đè bản vòng 2.
Đã đọc: SKILL video-ngan mục 0b, 0c, 5 và mục 3 bước 3b; `references/quy-dinh-ai-hinh-video.md`; `references/nhan-vat.md`; skill `prompt-video-chi-tiet`; `de-tai.md` (mục Duyệt đề tài, điều kiện 5 và 7); `script.py` (SAY, SHOW, cut, `at=`); `tai-nguyen.json` (prompt từng clip, `video.tu/den`, toàn bộ `phu` kể cả `nen.prompt`); `research.md` (bảng câu, N1, N2); `doi-chieu-truoc-bang.md` (vừa chạy lại `khop_hinh.py --ke-hoach`, mã ee92928909); kết quả `check.py`.
Cột "Lời đang đọc" là phần chữ SHOW rơi vào hình đó, tính theo `at=` của cut. Cột "Khe ước / nguồn" lấy từ `check.visuals()` và `kiem_chuyen_dong.cua_so()` (khe ước trước giọng). Tu/den là tạm.

## Kiểm các chỗ vòng 2 yêu cầu sửa và các thay đổi lời đọc

| Hạng mục | Kết quả | Ghi chú |
|---|---|---|
| Prompt `t_co.mp4` (lỗi duy nhất vòng 2) | ĐÃ SỬA | Nằm ở `phu[v_phat.mp4].nen.prompt` (trong mã kế hoạch); `phu[v_co.mp4].nen.prompt` trỏ về đó; `minh_hoa` của `v_co0`, `v_phat0` ghi rõ phải tạo bằng Gemini Pro, máy không tự liệt kê. Prompt đủ sáu ý: PURPOSE (câu 1 và câu 4), SCENE ngoài trời ban ngày, **không tòa nhà** (đúng điều kiện 5 duyệt đề tài), cờ EU 12 sao vàng; SEGMENTS 0–8 cận vải cờ bay có cơn gió quanh giây 5 (nền thẻ không đứng), 8–10 kéo lùi thấy cả cờ trên cột; đã bỏ HANDS, DEVICES, WATER, câu "Any phone screen"; MUST NOT APPEAR có buildings, glass facades, people, phones, text, sai số sao |
| Lời câu 2 "TikTok từng viết: ..." | ĐẠT | Cut `t_luot3` không `at`, rồi `v_het0` ở "không cần"; thẻ "Trang TikTok viết năm 2020" khớp ý "TikTok từng viết" |
| Câu 3 thêm "để chọn video tiếp theo", cut mới `t_tim3` | ĐẠT | `t_tim3` `at='để chọn'`, t_tim 4,6–6,8 vuốt một lần, video tiếp theo trượt vào và tự chạy: đúng lời |
| Kết bỏ "Tóm lại" | ĐẠT | `t_dem0` nay mở bằng "Ủy ban cho rằng" |
| Mốc giây trong prompt chia lại theo tu/den mới | ĐẠT | t_luot 0–1,6 / 1,6–2,2 / 2,2–4,1 / 4,1–5,0 / 5,0–10; t_tim 0–2,2 / 2,2–3,0 / 3,0–4,6 / 4,6–6,8 / 6,8–10; t_ban 0–2 / 2–4 / 4–6,1 / 6,1–8,5 (tự chuyển "at about 7 seconds") / 8,5–10; t_dem 0–1,4 / 1,4–2,4 / 2,4–4,0 / 4,0–7,9 (đồng hồ cát) / 7,9–10; t_co 0–8 / 8–10. Đều trùng tu/den các cut và `nen.tu` |
| Nền `v_500` chuyển sang t_luot | ĐẠT | `nen` t_luot từ 6,8 (đoạn "swiping quickly again and again"), nối liền ngay sau `t_luot4` (t_luot 5,0–6,8): cùng cảnh Khoa vuốt, thẻ hiện lên trên, không nhảy bối cảnh (ghi chú 5 vòng 2 đã hết) |
| t_tim bỏ hàng biểu tượng chia sẻ | ĐẠT | 2,2–3,0 chỉ còn "a large plain curved share arrow appears alone in the center and the thumb taps it" (ghi chú 2 vòng 2 đã xong) |
| t_ban bỏ dòng về bàn tay | ĐẠT | Đã bỏ HANDS, SKIN AND HAIR, DEVICES, WATER; có "No person and no hand anywhere in the frame" và "No hands and no people anywhere in the frame for the whole take" (ghi chú 3 vòng 2 đã xong; còn sót chữ nhỏ, xem ghi chú 3 dưới) |

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Khe ước / nguồn (giây) | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|---|
| t_luot0 | Câu 1: "Chào các bạn, vì sao" | 1,57 / 1,6 | t_luot 0–1,6: cận ngón cái vuốt lên, video dọc mới hiện ngay; chữ "Khó dừng lướt?" do engine | ĐẠT | Giây 0 cho thấy đúng chuyện lướt khó dừng, chuyển động từ khung đầu; Khoa có ảnh tham chiếu 5-khoa.png, bộ đồ riêng reel, không nói "same outfit" |
| t_luot1 | Câu 1: "lướt TikTok" | 0,63 / 0,6 | t_luot 1,6–2,2: vuốt tiếp, video khác | ĐẠT | Đúng hành động lướt; bảng tin dọc chung, không logo, không cột nút, không thanh điều hướng (điều kiện 5) |
| t_luot2 | Câu 1: "khó dừng, đến mức châu Âu" | 1,88 / 1,9 | t_luot 2,2–4,1: qua vai Khoa ngả trên sofa phòng tối, vẫn lướt | ĐẠT | Đúng "khó dừng"; ít lộ mặt |
| v_co0 | Câu 1: "phạt 1,91 tỷ euro?" | 1,25 / 1,6 | Đồ họa "Châu Âu phạt TikTok" + "1,91 tỷ euro"; nền t_co 8,0–9,6 (kéo lùi thấy cả lá cờ EU trên cột, không tòa nhà) | ĐẠT | Chữ và số khớp lời, đúng N1; nền nay có prompt, đúng đoạn 8–10 của prompt |
| t_luot3 | Câu 2: "TikTok từng viết:" | 0,89 / 0,9 | t_luot 4,1–5,0: ngón cái để yên không bấm, vạch tiến trình chạy tới cuối | ĐẠT | Dẫn vào ý "xem hết"; mốc giây prompt trùng cut |
| v_het0 | Câu 2: "không cần bấm thích, chỉ" | 1,48 / 1,5 | Đồ họa "Trang TikTok viết năm 2020" + "không cần bấm thích"; nền t_ban 0–1,5 (máy tự chạy, vạch tiến trình đầy) | ĐẠT | Chữ khớp lời |
| v_het1 | Câu 2: "xem hết một video dài đã là" | 2,07 / 2,1 | Thêm "chỉ xem hết một video dài"; nền t_ban 1,5–3,6 (video hết, video sau tự chạy) | ĐẠT | Chữ khớp lời; nền đúng ý xem hết |
| v_het2 | Câu 2: "dấu hiệu mạnh rằng bạn quan tâm." | 2,07 / 2,1 | Thêm "= dấu hiệu mạnh" + "rằng bạn quan tâm"; nền t_ban 3,6–5,7 | ĐẠT | Chữ khớp lời |
| t_tim0 | Câu 3: "TikTok còn dựa vào video bạn thích," | 2,07 / 2,2 | t_tim 0–2,2: chạm hai lần giữa màn hình, trái tim trơn lớn hiện giữa rồi mờ | ĐẠT | Đúng "video bạn thích"; cử chỉ chung, không bố cục TikTok |
| t_tim1 | Câu 3: "chia sẻ," | 0,59 / 0,8 | t_tim 2,2–3,0: mũi tên chia sẻ cong lớn một mình giữa màn hình, ngón cái chạm | ĐẠT | Đúng lời; một hành động trong 0,8 giây, không còn hàng biểu tượng lấn sang câu sau |
| t_tim2 | Câu 3: "tài khoản bạn theo dõi," | 1,48 / 1,6 | t_tim 3,0–4,6: thẻ hồ sơ nhỏ giữa màn hình, ảnh mèo tròn, nút bo tròn thành dấu tích | ĐẠT | Đúng "theo dõi"; cấm ảnh đại diện có dấu cộng và cột nút mép phải |
| t_tim3 | Câu 3: "để chọn video tiếp theo." | 1,48 / 2,2 | t_tim 4,6–6,8: vuốt một lần, video tiếp theo trượt vào và tự chạy | ĐẠT | Đúng "chọn video tiếp theo" |
| v_phat0 | Câu 4: "Ủy ban châu Âu nêu tên bốn thiết kế:" | 2,66 / 2,9 | Đồ họa "Ủy ban châu Âu, 17/12/2026" + "nêu tên 4 thiết kế"; nền t_co 0–2,9 (cận vải cờ EU bay) | ĐẠT | Chữ khớp lời, ngày đúng N1; nền có prompt |
| v_phat1 | Câu 4: "cuộn vô tận, tự động phát," | 1,78 / 1,9 | Thêm "cuộn vô tận", "tự động phát"; nền t_co 2,9–4,8 | ĐẠT | Chữ khớp lời |
| v_phat2 | Câu 4: "video ngắn," | 0,59 / 0,8 | Thêm "video ngắn"; nền t_co 4,8–5,6 (cơn gió quanh giây 5) | ĐẠT | Chữ khớp lời |
| v_phat3 | Câu 4: "đề xuất cá nhân hóa cao." | 1,78 / 2,0 | Thêm "đề xuất cá nhân hóa cao"; nền t_co 5,6–7,6 | ĐẠT | Chữ khớp lời, đủ bốn thiết kế đúng N1 ("infinite scroll, autoplay, short videos and highly personalised feeds") |
| t_tu0 | Câu 5: "Cuộn vô tận là kéo mãi vẫn còn video," | 2,66 / 3,2 | t_tim 6,8–10: vuốt lên nhanh liên tục, mỗi lần một video mới | ĐẠT | Đúng cơ chế cuộn vô tận |
| t_tu1 | Câu 5: "tự động phát là video sau tự chạy," | 2,37 / 2,4 | t_ban 6,1–8,5: máy trên bàn, khoảng giây 7 video hết, video sau tự chạy, không tay | ĐẠT | Đúng cơ chế tự phát; lần tự chuyển nằm trong cut |
| t_tu2 | Câu 5: "không cần bấm." | 0,89 / 1,5 | t_ban 8,5–10: kéo lùi, máy một mình trên bàn vẫn chạy | ĐẠT | Đúng "không cần bấm"; liền tu/den với t_tu1 (8,5) |
| t_luot4 | Câu 6: "Theo dữ liệu Ủy ban dẫn," | 1,89 / 1,8 | t_luot 5,0–6,8: vuốt nhanh liên tục, video nối video | ĐẠT | Báo trước ý xem rất nhiều video; câu nói về người dùng nên có Khoa (chủ yếu tay) |
| v_500 | Câu 6: "người dùng có thể xem hơn 500 video một ngày." | 3,15 / 2,8 | Đồ họa "Theo dữ liệu công khai Ủy ban dẫn" + "có thể xem" + "hơn 500 video" + "mỗi ngày"; nền t_luot 6,8–9,6 (Khoa vẫn vuốt) | ĐẠT | Số 500 khớp lời và N1, đúng chủ thể (dữ liệu công khai Ủy ban dẫn). Thiếu 0,35 giây so với khe ước, dưới ngưỡng 0,4 (ghi chú 1) |
| t_dem0 | Kết: "Ủy ban cho rằng" | 1,18 / 1,4 | t_dem 0–1,4: qua vai Khoa nằm giường lướt lúc khuya | ĐẠT | Chính tình huống khó dừng |
| t_dem1 | Kết: "chính thiết kế" | 0,89 / 1,0 | t_dem 1,4–2,4: ngón cái lưỡng lự trên màn hình | ĐẠT | Gợi ý thiết kế giữ người dùng; chấp nhận cho cụm 0,9 giây |
| t_dem1b | Kết: "làm bạn khó dừng, và" | 1,48 / 1,6 | t_dem 2,4–4,0: vẫn vuốt thêm một lần, video mới hiện | ĐẠT | Đúng "khó dừng" |
| v_sua0 | Kết: "buộc TikTok tắt cuộn vô tận," | 1,78 / 1,9 | Đồ họa "Ủy ban châu Âu buộc TikTok" + "tắt cuộn vô tận"; nền t_dem 4,0–5,9 (thẻ xanh navy, đồng hồ cát trắng, không chữ) | ĐẠT | Chữ khớp lời và N1; màn hình sáng, có nội dung |
| v_sua1 | Kết: "thêm quãng nghỉ màn hình." | 1,48 / 1,6 | Thêm "thêm quãng nghỉ màn hình"; nền t_dem 5,9–7,5 (đồng hồ cát) | ĐẠT | Chữ khớp lời; nền đúng ý quãng nghỉ |
| t_dem2 | Chào: "Hẹn gặp lại các bạn nhé." | 1,78 / 2,1 | t_dem 7,9–10: úp máy lên tủ đầu giường, tắt đèn | ĐẠT | Kết tự nhiên |
| t_co.mp4 (clip gốc, nền của v_co0, v_phat0–3) | Câu 1 "phạt 1,91 tỷ euro?" và câu 4 | — | Prompt ở `phu[v_phat.mp4].nen.prompt` (xem mục trên) | ĐẠT | Đã có prompt đủ sáu ý; không tòa nhà, không người, không chữ; cờ EU là quốc kỳ khối, không phải logo thương hiệu, đúng điều kiện 5 duyệt đề tài ("chỉ cận lá cờ EU bay không có tòa nhà") |

Quy định chung đã kiểm cho mọi prompt clip: đúng mẫu quy định 19/12/2026 (ảnh quay thật, không 3D, CGI, hoạt hình); không logo thật; điện thoại trơn một ống kính; bảng tin dọc chung, cấm cột nút mép phải, thanh điều hướng, ảnh đại diện có dấu cộng (không nhận ra là TikTok); mọi màn hình đang dùng đều sáng và có nội dung, không cảnh màn hình tối/trống; chữ và số đều chèn bằng `phu_hinh.py`, không nhãn "minh họa"; Khoa chỉ ở cảnh nói về người lướt (t_luot, t_dem, tay ở t_tim), có ảnh tham chiếu và bộ đồ riêng (hoodie xám than, jogger xanh đậm); mỗi clip Gemini 10 giây.

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| t_luot.mp4 | 10,0 (0–6,8 trực tiếp; 6,8–10 nền v_500) | 0 | ĐẠT |
| t_ban.mp4 | 10,0 (0–6,1 nền v_het; 6,1–10 trực tiếp) | 0 | ĐẠT |
| t_tim.mp4 | 10,0 | 0 | ĐẠT |
| t_co.mp4 | 10,0 (0–8,0 nền v_phat; 8,0–10 nền v_co) | 0 | ĐẠT (theo cách máy tính nền: tổng cut + 0,4 giây; tính sát theo cut là 9,2, chấp nhận vì tu/den còn tạm) |
| t_dem.mp4 | 10,0 (0–4,0 trực tiếp; 4,0–7,9 nền v_sua; 7,9–10 trực tiếp) | 0 | ĐẠT |

## Lỗi phải sửa

Không có.

## Ghi chú (nên sửa, không chặn)

1. **v_500 ngắn hơn khe ước 0,35 giây** (khe 3,15, nguồn 2,8; `check.py` LƯU Ý). Dưới ngưỡng 0,4 nhưng nếu khe thật như ước, engine sẽ giữ khung cuối khoảng 0,35 giây (sát ngưỡng đứng hình 0,25). Khi khớp lại sau giọng, nâng `den` của `v_500` lên khoảng 3,1 (nền t_luot 6,8 + 3,1 + 0,1 vẫn dưới 10).
2. **Cổng máy không thấy t_co.mp4:** `check.py` mục KẾ HOẠCH HÌNH chỉ liệt kê "clip chưa tạo: t_ban, t_dem, t_luot, t_tim". Người tạo clip phải tạo **5** clip Gemini, clip thứ năm lấy prompt ở `phu[v_phat.mp4].nen.prompt` (đã ghi ở `v_co0`, `v_phat0`). Nên ghi luôn vào `ghi_chu` đầu tệp danh sách 5 tệp kèm chỗ lấy prompt.
3. Chữ thừa trong prompt (không đổi cảnh): t_luot, t_tim, t_dem còn dòng `WATER: real water physics...` không liên quan, nên bỏ cho khỏi gợi AI thêm nước; t_ban PURPOSE còn ghi "lời chào kết" (nay chào kết là t_dem2) và MUST NOT APPEAR còn "extra... fingers, twisted wrists" dù cảnh không có tay; t_co STYLE còn "real people" trong khi cấm người, nên đổi thành "real materials".
4. **t_luot là một cảnh liền đổi cận → qua vai → cận trong 10 giây:** AI có thể không đổi khung đúng mốc 2,2 và 4,1. Sau khi tạo, xem khung quanh 2,2 và 4,1 trước khi cắt; lệch thì dời tu/den trong clip (miễn phí), không tạo lại.
5. Tu/den là tạm: sau khi thu giọng chạy `kiem_chuyen_dong.py`, khớp lại, chạy `khop_hinh.py --ke-hoach`; mã kế hoạch đổi thì duyệt lại.
6. Ngoài phạm vi bảng này: `duyet.md` (duyệt nội dung) đang ở mã kịch bản f9b9bd8b07, hiện tại 1969c96112, chưa ĐẠT (đang duyệt song song). Nếu duyệt nội dung làm đổi SAY/SHOW thì mã kế hoạch đổi và phải duyệt kế hoạch hình lại trước khi tạo clip.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), vòng 3

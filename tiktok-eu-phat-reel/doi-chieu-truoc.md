# Đối chiếu kế hoạch hình trước khi tạo clip (tiktok-eu-phat-reel), VÒNG 2

Mã kế hoạch: 46736e94d0

Vòng 2, 22/12/2026. Vòng 1 (mã edc9f0f26c) kết luận SỬA; tệp này ghi đè bản vòng 1.
Đã đọc: SKILL video-ngan mục 0b, 0c, 5; `references/quy-dinh-ai-hinh-video.md`; `references/nhan-vat.md`; skill `prompt-video-chi-tiet`; `de-tai.md` (mục Duyệt đề tài, điều kiện 5 và 7); `script.py` (SAY, SHOW, cut, `at=`); `tai-nguyen.json` (prompt từng mục, `video.tu/den`, `phu`); `doi-chieu-truoc-bang.md` (vừa chạy lại `khop_hinh.py --ke-hoach`); kết quả `check.py`.
Cột "Lời đang đọc" là phần chữ SHOW rơi vào hình đó, tính theo `at=` của cut. Tu/den là tạm (chưa thu giọng).

## Kiểm các chỗ vòng 1 yêu cầu sửa

| Yêu cầu vòng 1 | Đã sửa chưa | Ghi chú |
|---|---|---|
| t_co0 thành đồ họa số tiền | ĐÃ SỬA | Thành `v_co0` (`nguon: ["gemini","phu"]`), thẻ "Châu Âu phạt TikTok" + "1,91 tỷ euro" màu vàng, cut `at='phạt'` |
| t_tim: biểu tượng ở giữa màn hình, không cột nút mép phải | ĐÃ SỬA | Prompt có "Each icon appears ALONE, LARGE, in the CENTER… no vertical column of buttons" và MUST NOT APPEAR "a column of icons on the right edge… any layout resembling a real short-video app" |
| Thẻ hồ sơ thay ảnh đại diện có dấu cộng | ĐÃ SỬA | 2,8–4,2 giây: thẻ hồ sơ nhỏ giữa màn hình, ảnh mèo tròn, nút bo tròn thành dấu tích; cấm "round avatar with a plus badge" |
| Mốc giây t_luot, t_ban | ĐÃ SỬA | SEGMENTS t_luot (0–1,7 / 1,7–2,4 / 2,4–4,6 / 4,6–7,1 / 7,1–10) trùng đúng tu/den các cut; t_ban đặt lần tự chuyển thứ hai "at about 7 seconds", nằm trong cut t_tu1 6,1–8,5 |
| v_phat1 đổi dòng 1,91 tỷ euro | ĐÃ SỬA | Thẻ câu 4 giờ là "nêu tên 4 thiết kế" + bốn tên, không lặp số tiền |
| Prompt cờ EU bỏ các dòng tay, điện thoại, nước | **CHƯA, VÀ NẶNG HƠN** | Prompt cờ EU (clip `t_co.mp4`) **không còn ở đâu trong `tai-nguyen.json`**: mục `t_co0` (nơi chứa prompt cũ) đã bị thay bằng `v_co0` (mục đồ họa) mà prompt không được chuyển đi. Xem dòng `t_co.mp4` và mục Lỗi phải sửa |

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| t_luot0 | Câu 1: "Chào các bạn, vì sao" | t_luot 0–1,7: cận ngón cái vuốt lên, video dọc mới hiện ngay; chữ "Khó dừng lướt?" do engine | ĐẠT | Giây 0 cho thấy đúng chuyện lướt khó dừng, chuyển động từ khung đầu; Khoa có ảnh tham chiếu, bộ đồ riêng |
| t_luot1 | Câu 1: "lướt TikTok" | t_luot 1,7–2,4: vuốt tiếp, video khác | ĐẠT | Đúng hành động lướt; bảng tin dọc chung, không logo, không cột nút, không thanh điều hướng |
| t_luot2 | Câu 1: "khó dừng tay, đến mức châu Âu" | t_luot 2,4–4,6: qua vai Khoa nằm sofa phòng tối, vẫn lướt | ĐẠT | Đúng "khó dừng tay"; ít lộ mặt |
| v_co0 | Câu 1: "phạt 1,91 tỷ euro?" | Đồ họa "Châu Âu phạt TikTok" + "1,91 tỷ euro"; nền t_co 7,4–9,8 (cờ EU) | ĐẠT (phần đồ họa) | Chữ và số khớp đúng lời, đúng nguồn N1. Phần nền phụ thuộc prompt t_co đang thiếu (xem dòng `t_co.mp4`) |
| t_luot3 | Câu 2: "Theo trang giải thích TikTok viết năm 2020," | t_luot 4,6–7,1: ngón cái để yên, video chạy, vạch tiến trình đầy tới cuối | ĐẠT | Mở ý "xem hết" của câu; mốc giây prompt nay trùng cut |
| v_het0 | Câu 2: "không cần bấm thích, chỉ" | Đồ họa "Trang TikTok viết năm 2020" + "không cần bấm thích"; nền t_ban 0–1,5 (máy tự chạy, vạch đầy) | ĐẠT | Chữ khớp lời |
| v_het1 | Câu 2: "xem hết một video dài đã là" | Thêm dòng "chỉ xem hết một video dài"; nền t_ban 1,5–3,6 (video tới cuối, video sau tự bắt đầu) | ĐẠT | Chữ khớp lời; nền đúng ý xem hết |
| v_het2 | Câu 2: "dấu hiệu mạnh rằng bạn quan tâm." | Thêm "= dấu hiệu mạnh" + "rằng bạn quan tâm"; nền t_ban 3,6–6,1 | ĐẠT | Chữ khớp lời |
| t_tim0 | Câu 3: "TikTok còn dựa vào video bạn thích," | t_tim 0–2: chạm hai lần giữa màn hình, trái tim trơn lớn hiện giữa rồi mờ | ĐẠT | Đúng "video bạn thích"; cử chỉ chung, không bố cục TikTok |
| t_tim1 | Câu 3: "chia sẻ và" | t_tim 2–2,8: mũi tên chia sẻ cong lớn giữa màn hình, chạm, hàng biểu tượng tròn trượt lên | ĐẠT | Đúng lời, đã ở giữa màn hình; lưu ý ghi chú 2 (0,8 giây nhồi ba việc) |
| t_tim2 | Câu 3: "tài khoản bạn theo dõi." | t_tim 2,8–4,2: thẻ hồ sơ nhỏ giữa màn hình, ảnh mèo tròn, nút thành dấu tích | ĐẠT | Đúng "theo dõi"; bỏ được ảnh đại diện có dấu cộng đặc trưng TikTok |
| v_phat0 | Câu 4: "Ủy ban châu Âu nêu tên bốn thiết kế:" | Đồ họa "Ủy ban châu Âu, 17/12/2026" + "nêu tên 4 thiết kế"; nền t_co 0–2,5 | ĐẠT (phần đồ họa) | Chữ khớp lời, ngày đúng nguồn N1. Nền chờ prompt t_co |
| v_phat1 | Câu 4: "cuộn vô tận, tự động phát," | Thêm "cuộn vô tận", "tự động phát"; nền t_co 2,5–4,2 | ĐẠT (phần đồ họa) | Chữ khớp lời. Nền chờ prompt t_co |
| v_phat2 | Câu 4: "video ngắn và" | Thêm "video ngắn"; nền t_co 4,2–5,05 | ĐẠT (phần đồ họa) | Chữ khớp lời. Nền chờ prompt t_co |
| v_phat3 | Câu 4: "trang đề xuất cá nhân hóa cao." | Thêm "đề xuất cá nhân hóa cao"; nền t_co 5,05–7,4 | ĐẠT (phần đồ họa) | Chữ khớp lời, đủ bốn thiết kế đúng nguồn. Nền chờ prompt t_co |
| t_tu0 | Câu 5: "Cuộn vô tận là kéo mãi vẫn còn video," | t_tim 4,2–6,7: ngón cái vuốt lên liên tục, mỗi lần một video mới | ĐẠT | Đúng cơ chế cuộn vô tận |
| t_tu1 | Câu 5: "tự động phát là video sau tự chạy," | t_ban 6,1–8,5: máy trên bàn, khoảng giây 7 video hết, video sau tự chạy, không tay | ĐẠT | Đúng cơ chế tự phát; mốc tự chuyển nằm trong cut |
| t_tu2 | Câu 5: "không cần bấm." | t_ban 8,5–10: kéo lùi, máy một mình trên bàn vẫn chạy | ĐẠT | Đúng "không cần bấm" (xem ghi chú 3 về dòng HANDS) |
| t_luot4 | Câu 6: "Theo dữ liệu công khai mà Ủy ban dẫn," | t_luot 7,1–10: vuốt nhanh liên tục, video nối video | ĐẠT | Báo trước ý xem rất nhiều video; câu nói về người dùng nên có Khoa (chỉ tay) |
| v_500 | Câu 6: "người dùng có thể xem hơn 500 video một ngày." | Đồ họa "Theo dữ liệu công khai Ủy ban dẫn" + "có thể xem" + "hơn 500 video" + "mỗi ngày"; nền t_tim 6,7–10 (vuốt tiếp) | ĐẠT | Số 500 khớp lời và nguồn N1, đúng chủ thể |
| t_dem0 | Kết: "Tóm lại, Ủy ban châu Âu" | t_dem 0–1,8: qua vai Khoa nằm giường lướt lúc khuya | ĐẠT | Chuyển ý, cho thấy chính tình huống khó dừng |
| t_dem1 | Kết: "cho rằng chính thiết kế" | t_dem 1,8–3,3: ngón cái lưỡng lự trên màn hình | ĐẠT | Đúng ý thiết kế giữ người dùng |
| t_dem1b | Kết: "làm bạn khó dừng, và" | t_dem 3,3–4,8: vẫn vuốt thêm một lần | ĐẠT | Đúng "khó dừng" |
| v_sua0 | Kết: "buộc TikTok tắt cuộn vô tận," | Đồ họa "Ủy ban châu Âu buộc TikTok" + "tắt cuộn vô tận"; nền t_dem 4,8–6,5 (thẻ đồng hồ cát xanh, không chữ) | ĐẠT | Chữ khớp lời; chữ do phu_hinh.py |
| v_sua1 | Kết: "thêm quãng nghỉ màn hình." | Thêm "thêm quãng nghỉ màn hình"; nền t_dem 6,5–8,2 (đồng hồ cát) | ĐẠT | Chữ khớp lời; nền đúng ý quãng nghỉ |
| t_dem2 | Chào: "Hẹn gặp lại các bạn nhé." | t_dem 8,2–10: úp máy lên tủ đầu giường, tắt đèn | ĐẠT | Kết tự nhiên |
| **t_co.mp4** (clip gốc, nền của v_co0, v_phat0–3) | Câu 1 "phạt 1,91 tỷ euro?" và cả câu 4 | Dự định: cờ EU quay cận trên nền trời (theo `minh_hoa` và `research.md`) | **LỆCH** | **Không có prompt nào cho clip này** trong `tai-nguyen.json` (không mục `muc` nào trỏ `t_co.mp4` với `nguon: "gemini"`; `phu[].nen` chỉ có `tep`, `tu`). Hệ quả: (1) người tạo clip không có câu lệnh để dán vào Gemini; (2) `tai_nguyen.py --gemini` không liệt kê clip này; (3) `check.py` mục KẾ HOẠCH HÌNH ghi "clip chưa tạo: t_ban, t_dem, t_luot, t_tim", bỏ sót t_co nên cổng không giữ được nó; (4) không kiểm được điều kiện 5 của duyệt đề tài (chỉ cờ cận, không tòa nhà) và yêu cầu vòng 1 (bỏ HANDS, DEVICES, WATER). 4,85 trên 9,8 giây đồ họa của câu 1 và câu 4 nằm trên clip chưa có mô tả |

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| t_luot.mp4 | 10,0 | 0 | ĐẠT |
| t_ban.mp4 | 10,0 | 0 | ĐẠT |
| t_tim.mp4 | 10,0 | 0 | ĐẠT |
| t_dem.mp4 | 10,0 | 0 | ĐẠT |
| t_co.mp4 | 9,8 | 0,2 | ĐẠT về số giây (≥ 9,5), nhưng chưa có prompt (LỆCH ở trên) |

## Lỗi phải sửa (1 lỗi)

1. **Thêm lại prompt đầy đủ cho `t_co.mp4`** vào `tai-nguyen.json`, ở chỗ nằm trong mã kế hoạch: ví dụ thêm khóa `"prompt"` vào `nen` của khối `phu` `v_phat.mp4` (nền dùng t_co trước, 0–7,4) và ở `nen` của khối `v_co.mp4` ghi `"prompt": "cùng clip t_co.mp4, xem nen của v_phat.mp4"`; ghi thêm vào `ghi_chu` và `hinh_lay_tu` của `v_phat0`, `v_co0` rằng **phải tạo `t_co.mp4` bằng Gemini Pro, máy không tự liệt kê clip này**. Prompt cần đủ sáu ý, theo mẫu của các clip kia, nội dung:
   - PURPOSE: nền tối mờ cho thẻ chữ câu 4 (bốn thiết kế) và câu 1 (1,91 tỷ euro).
   - SCENE: ban ngày, trời xanh trong, một lá cờ Liên minh châu Âu (nền xanh lam, vòng tròn 12 ngôi sao vàng năm cánh) trên cột cờ; KHÔNG tòa nhà, không mặt kính, không người.
   - SEGMENTS: 0–7,4 giây cận vải cờ bay chậm phủ gần kín khung (luôn có chuyển động, vì nền dưới thẻ chữ dễ bị máy quét đứng hình); 7,4–10 giây kéo lùi chậm thấy cả lá cờ trên cột giữa nền trời, vẫn không tòa nhà.
   - CAMERA, LIGHT AND COLOR, STYLE như các clip kia (ảnh quay thật, không 3D, CGI, hoạt hình).
   - BỎ các dòng HANDS, SKIN AND HAIR, DEVICES, WATER và câu "Any phone screen…"; MUST NOT APPEAR thêm: buildings, glass facades, any real building, people, hands, phones, text, logos, wrong number of stars.
   - DURATION: 10 giây, mỗi đoạn đều được dùng.
   Sửa xong chạy lại `khop_hinh.py --ke-hoach` (mã kế hoạch sẽ đổi) và giao một subagent mới duyệt vòng 3.

## Ghi chú (không làm LỆCH, nên làm cùng lúc)

1. **Tu/den là tạm:** sau khi thu giọng phải khớp lại theo khe thật (`check.py` đã nhắc v_500 thiếu khoảng 0,2 giây), chạy lại `khop_hinh.py --ke-hoach`; mã đổi thì duyệt lại.
2. **t_tim 2–2,8 giây nhồi ba việc** (mũi tên hiện, ngón chạm, hàng biểu tượng trượt lên) trong 0,8 giây. Nếu AI làm chậm, hàng biểu tượng chia sẻ sẽ lấn sang t_tim2 lúc đang đọc "tài khoản bạn theo dõi". Nên rút đoạn này còn "a large curved share arrow appears in the center and the thumb taps it" (bỏ hàng biểu tượng), hoặc nhích đoạn theo dõi bắt đầu muộn hơn 0,2 giây khi khớp lại sau giọng.
3. **t_ban còn dòng HANDS** ("exactly five fingers… relaxed natural grip") trong khi cảnh phải không có tay; dòng này có thể gợi AI thêm tay, trái lời "không cần bấm" (t_tu1, t_tu2). Nên bỏ HANDS và SKIN AND HAIR khỏi prompt t_ban (giữ câu "No person and no hand anywhere in the frame").
4. **Ngoài phạm vi bảng này:** `duyet.md` (duyệt nội dung) đang ghi mã kịch bản f2515179e9, hiện tại f9b9bd8b07, kết luận SỬA; người viết cần cho duyệt nội dung lại trước bước giọng. Nếu lời SAY/SHOW đổi tiếp thì mã kế hoạch cũng đổi và phải duyệt kế hoạch lại.
5. Liên tục bối cảnh (ghi chú vòng 1): v_500 nền t_tim (phòng ngủ) nối sau t_luot4 (sofa); chấp nhận được vì nền tối mờ dưới thẻ chữ.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), vòng 2

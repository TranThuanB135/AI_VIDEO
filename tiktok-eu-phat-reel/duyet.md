# Duyệt kịch bản: tiktok-eu-phat (Vì sao lướt TikTok khó dừng tay, bốn thiết kế châu Âu nêu tên), VÒNG 2

Mã kịch bản: f9b9bd8b07
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 22/12/2026, vòng 2. Không viết kịch bản này; đọc `duyet.md` vòng 1 (mã f2515179e9, SỬA) rồi kiểm từng mục đã yêu cầu.

Nguồn T tự mở lại ngày 22/12/2026:
- N1 PDF IP/26/2854 (https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-2854_en.pdf): "Brussels, 17 December 2026"; "€1.91 billion"; "design features such as infinite scroll, autoplay, short videos and highly personalised feeds"; "Publicly available data suggests that users can easily watch more than 500 videos per day"; "For this, TikTok must change the design of its service. This includes disabling key addictive features such as infinite scroll, implementing effective 'screen time breaks' and preventing minors from using the service at night." Không có chữ "first", "largest".
- N2 digital-strategy.ec.europa.eu (ghi "Publication 17 December 2026"): cùng bốn thiết kế; "reinforce the excessive and compulsive use of its service"; "TikTok must now adapt its design and set effective usage boundaries and safeguards". Không có số 500 video, không nhắc "screen time breaks".
- N3 newsroom.tiktok.com "How TikTok recommends videos #ForYou" ("June 18, 2020"): "User interactions such as the videos you like or share, accounts you follow, comments you post, and content you create"; "A strong indicator of interest, such as whether a user finishes watching a longer video from beginning to end" nhận "greater weight than a weak indicator"; "The system recommends content by ranking videos based on a combination of factors".
Mọi câu khẳng định trong lời đọc hiện tại đều tìm thấy trong ba nguồn trên, đúng chủ thể và độ chắc.

`check.py` (mã f9b9bd8b07): 4 HỎNG đều thuộc loại bình thường ở bước này (`doi-chieu-truoc.md` mã cũ và kết luận SỬA, clip chưa tạo, nguồn + giấy phép, bảng ảnh). LƯU Ý đáng kể: **174 từ đọc, ước ~55 giây** (vòng 1: 170 từ, ~53 giây); câu 1 18 từ.

## Kiểm các mục vòng 1 đã yêu cầu
| Mục vòng 1 | Đã sửa? |
|---|---|
| Câu 6 mất chữ "có thể" | ĐÃ SỬA: "người dùng có thể xem hơn 500 video một ngày"; thẻ v_500 "có thể xem hơn 500 video mỗi ngày". Đúng N1. |
| Câu 3 chủ thể "Máy" | ĐÃ SỬA chủ thể ("TikTok còn dựa vào..."). **Chưa sửa** vế "để làm gì" (xem bảng, câu 3). |
| Câu 2 thiếu vế so sánh, bất ngờ chưa nói ra, thì 2020 | ĐÃ SỬA: "Theo trang giải thích TikTok viết năm 2020, không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm." Bỏ "nặng hơn", nói ra "không cần bấm thích" (mức K đã ghi), có năm 2020. |
| "tự phát" ở câu 4, 5, thẻ, `title.txt` | ĐÃ SỬA thành "tự động phát" trong lời đọc, thẻ, thân `title.txt`. (Còn "tự phát" trong `topic_why` của `script.py`, không đọc, không hiện: không bắt buộc.) |
| Câu 4 lặp việc phạt, danh sách đóng | ĐÃ SỬA: "Ủy ban châu Âu nêu tên bốn thiết kế: ...". **Chưa sửa** phần nối "trang đề xuất" với cách chọn video ở câu 2–3 (xem bảng, câu 3). |
| Câu 7 "thêm quãng nghỉ" mơ hồ, chốt chưa mang đi được | ĐÃ SỬA phần lớn: "Ủy ban châu Âu cho rằng chính thiết kế làm bạn khó dừng" (có "bạn", tóm đúng N2), "thêm quãng nghỉ màn hình" (dịch "screen time breaks", nghe hiểu được). |
| Cả bài dài ~53 giây, `kich-ban.md` ghi sai "150 từ, 45 giây" | **CHƯA SỬA, còn dài hơn**: ~55 giây; `kich-ban.md` vẫn ghi "khoảng 150 từ đọc, ước 45 giây theo `check.py`" (sai); docstring `script.py` tự đổi mục tiêu thành "45-52 giây" mà không ghi lý do (xem bảng, cả bài). |
| Prompt t_tim (cột nút, ảnh đại diện có dấu cộng) | ĐÃ SỬA: biểu tượng lớn giữa màn hình, từng cái rồi mờ; MUST NOT APPEAR có "a column of icons on the right edge, a round avatar with a plus badge". |
| `research.md` thiếu dòng điều kiện 8, bảng cũ, "cau" lệch | ĐÃ SỬA: có N5 "chưa kiểm được"; bảng từng câu theo lời mới; "cau" 6 mục khớp 6 câu của shot (check.py không còn báo lệch). |

## Cả bài
1. Câu hỏi của người xem: rõ ở câu 1, đúng `hook_q` ("vì sao lướt TikTok khó dừng tay").
2. Bất ngờ ở câu: câu 2, "không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm" (kỹ thuật 4: việc người xem đã làm mà không để ý). Câu 6 (hơn 500 video) là bất ngờ thứ hai, đến muộn (khoảng giây 40).
3. Đặc thù: có. TikTok, 1,91 tỷ euro, bốn thiết kế đúng chữ Ủy ban, tín hiệu "xem hết video dài" đúng chữ TikTok năm 2020, 500 video. Thay đề tài khác thì không đọc được.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài. Chấp nhận với reel giải thích ngắn.
5. Một mạch (câu bỏ được): còn một chỗ hở: câu 2 và 3 kể các tín hiệu (xem hết, thích, chia sẻ, theo dõi) nhưng **không câu nào nói TikTok dùng chúng để chọn video tiếp theo cho bạn**, nên người nghe không nối được "tín hiệu" với "khó dừng" và với "trang đề xuất cá nhân hóa cao" ở câu 4. Đây đúng là phần cơ chế mà duyệt đề tài đòi ("máy học từ việc bạn xem gì... rồi chọn video kế tiếp"). Sửa ở bảng, câu 3. Câu bỏ được nếu cần rút thời lượng: câu 5 (giải thích hai tên thiết kế mà người xem đã quen tay) hoặc câu 6 (số 500 đến muộn, độ chắc thấp); bỏ một trong hai vẫn giữ được nửa thân bài là cơ chế (câu 2, 3).
6. Kết: `ket='chot'` đúng: câu 7 nhắc kết luận, có "bạn"; câu 8 "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "TikTok bị EU phạt 1,91 tỷ euro vì cuộn vô tận và video tự chạy tiếp" khớp câu 1, 4, 5. Thân mô tả khớp câu 2, 4 và ý câu 7. Nếu bỏ câu 5 thì tiêu đề vẫn đúng (cuộn vô tận, tự động phát còn ở câu 4). Mục "Chủ dự án chọn" trong `tieu-de-de-xuat.md` còn trống (chủ chọn sau; chọn xong kiểm lại khớp nội dung).

Tám kỹ thuật: 1 (câu 1), 4 (câu 2, câu 5), 5 (câu 6), 7 (câu 2), 8 (câu 7). Đủ mức tối thiểu.

Điều kiện của `de-tai.md`:
1. Tin phạt chỉ ở câu 1 và câu 4 (câu nguồn); câu 6, 7 là số liệu và kết luận của Ủy ban, không nói DSA chi tiết, hạn 5/2027, kháng cáo, đúng sai: ĐẠT. Thân bài 2–6 có 3/5 câu cơ chế (2, 3, 5), có câu từ trang TikTok: ĐẠT.
2. "500 video": "Theo dữ liệu công khai mà Ủy ban dẫn, người dùng có thể...": ĐẠT. Câu Virkkunen đã bỏ.
3. Bất ngờ ở giây 8–12: câu 2 bắt đầu khoảng giây 6, ý "không cần bấm thích, chỉ xem hết" rơi khoảng giây 9–13: ĐẠT.
4. Chỉ bốn thiết kế, không "thông báo đẩy", không "lần đầu", "lớn nhất": ĐẠT.
5. Hình: không tòa nhà, cờ EU cận, màn hình chung không cột nút, chữ số bằng `phu_hinh.py`, Khoa chỉ ở t_luot và t_dem: ĐẠT (theo prompt; chưa có hình thật).
6. Mỗi clip dùng đủ 10 giây: ĐẠT (check.py).
7. Giọng trung lập: chỉ gọi tên TikTok khi nói về quyết định và trang của TikTok: ĐẠT.
8. `research.md` có dòng N5 "chưa kiểm được": ĐẠT.
Điều kiện "40 đến 45 giây" ở mục 5 của `de-tai.md`: CHƯA ĐẠT (~55 giây).

## 3 giây đầu
1. Câu 1 nói: "vì sao lướt TikTok khó dừng tay", một ý, rồi lý do ở lại (châu Âu phạt 1,91 tỷ euro). 18 từ (đọc "một phẩy chín mốt" thành 20 tiếng), đọc khoảng 5,5–6 giây; phần câu hỏi xong khoảng giây 3,5. Không trượt.
2. Chữ trên hình: "Khó dừng lướt?" (3 chữ), từ khung 0 suốt 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu. Không trượt.
3. Hình 0,1s / 1,5s / 3s: cận ngón cái Khoa vuốt lên, video dọc màu mới hiện ngay (t_luot0, đoạn 0–1,7 của prompt) / vẫn t_luot0, sắp sang t_luot1 (vuốt lần nữa, video khác) khoảng giây 1,6 / t_luot2 (vuốt rồi qua vai Khoa trên sofa phòng tối). **Chưa xem hình thật, chỉ đọc `script.py` và prompt trong `tai-nguyen.json`.** Khi có hình: khung 0,1s phải là tay và màn hình sáng rõ, không thành khung tối.
4. Nghe và nhìn cùng một ý: có (lướt khó dừng tay / ngón cái vuốt liên tục; thẻ cờ EU và 1,91 tỷ euro vào đúng chữ "phạt").
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp trong cùng câu, ngắn: "Chào các bạn, vì sao lướt TikTok khó dừng tay, đến mức châu Âu phạt 1,91 tỷ euro?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu. Từ chỉ trỏ mơ hồ ("thế này", "cái này", "như vậy", "ở đây", "việc này"): đã soát, không có. Không câu nào phải nhìn hình mới hiểu. Một chỗ thiếu khi chỉ nghe: câu 3 "TikTok còn dựa vào video bạn thích, chia sẻ và tài khoản bạn theo dõi" không nói dựa vào để làm gì (ghi ở bảng). Câu 6 "có thể xem hơn 500 video" nghe đúng nguồn nhưng nhẹ hơn "can easily" (gợi ý, không bắt buộc).

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026; danh-gia-fb-2026-12-19.md, số đọc ngày 19/12/2026)
1. Mở đầu giống bài: giống kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (tay cầm iPhone ở 0,1s, 44% qua 3s); khác ở chỗ là tay trong clip AI và đề tài có dáng tin (tin AI "ChatGPT" 22% qua 3s, TB 4s, theo `danh-gia-fb-2026-12-19.md`). `de-tai.md` đã nêu, chủ đã chọn.
2. Độ dài: check.py ước ~55 giây (174 từ theo cách đếm của check.py; đếm cả số đọc thành chữ là 182 tiếng × 0,296 giây ≈ 54 giây, cộng 9 chỗ ngắt khoảng 2 giây). Ngoài khoảng 35–45 giây cho video giải thích (bộ B, 16/12), dưới 60. Dài hơn bản vòng 1 (~53 giây). Câu bỏ hoặc rút: xem bảng, cả bài.
3. Bất ngờ ở khoảng giây: câu 2, khoảng giây 6–14 (ý chính 9–13): đúng khuyến nghị 8–12. Câu 6 khoảng giây 38–43.
4. Kết hợp dạng: giải thích có tin, kết `chot`, không xin chia sẻ hay bình luận. Không phải video mẹo nên không cần bước bấm.
5. Số đã cũ chưa: bộ A, B đọc 16/12 (6 ngày), đánh giá FB 19/12 (3 ngày): chưa quá 14 ngày.

Hình (chỉ đọc prompt, chưa có hình thật): prompt t_tim đã sửa đúng yêu cầu vòng 1; mọi prompt cảnh có "photorealistic live-action"; các LƯU Ý "prompt chưa nói rõ ảnh chụp thật" của check.py là thẻ chữ v_* (đồ họa code trên nền clip đã có prompt photorealistic), không phải lỗi. Chỗ nối và khe: v_500 thiếu 0,2 giây so với khe ước (xem lại sau khi có giọng). `doi-chieu-truoc.md` còn mã cũ và kết luận SỬA, tả lời đọc cũ ("tự phát", "Máy còn dựa vào", "Ngày 17/12... phạt TikTok"): phải đối chiếu lại theo lời mới trước khi tạo clip (đúng quy trình, không thuộc duyệt này). Logo Gemini và từng hình AI phải xem khi có hình thật.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| cả bài | Quá dài so với quy định và sai số trong tệp: check.py ước ~55 giây (174 từ), ngoài 35–45 giây (bộ B) và ngoài "40 đến 45 giây" mà `de-tai.md` đã duyệt; vòng 1 yêu cầu rút về dưới khoảng 150 từ nhưng bản này còn dài hơn (170 → 174). `kich-ban.md` ghi "khoảng 150 từ đọc, ước 45 giây theo `check.py`" là sai; docstring `script.py` tự đổi mục tiêu thành "45-52 giây" không lý do. | Rút về **khoảng 150 từ trở xuống theo dòng "số mục" của check.py** (khoảng 45–47 giây). Cách rút (chọn đủ để đạt): (a) bỏ hẳn câu 5 (−19 từ) hoặc câu 6 (−18 từ, kèm v_500 và t_luot4; nếu bỏ câu 6 thì bỏ "hơn 500 video" khỏi mọi nơi); (b) câu 2: đưa năm lên thẻ v_het, lời đọc thành "TikTok từng giải thích: không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm." (bớt 6 tiếng đọc "năm hai nghìn không trăm hai mươi" và "Theo trang"); (c) câu 7 bỏ vế "thêm quãng nghỉ màn hình" (−6 từ, thẻ v_sua1 đổi theo). Rồi chạy lại check.py và ghi **đúng** số từ, số giây vào `kich-ban.md` và docstring. Nếu người viết vẫn giữ trên 45 giây thì phải ghi số thật và lý do trong `kich-ban.md` để chủ quyết; không được ghi số sai. |
| 3 | Thiếu "để làm gì" khi chỉ nghe, và vì thế mạch câu 2 → 3 → 4 hở: không câu nào nói TikTok dùng các tín hiệu này để chọn video tiếp theo, nên người nghe không nối được với "khó dừng" và "trang đề xuất cá nhân hóa cao". Đây là cơ chế chính duyệt đề tài đòi. | Thêm vế cuối: "TikTok còn dựa vào video bạn thích, chia sẻ và tài khoản bạn theo dõi, để chọn video tiếp theo cho bạn." Nguồn T: N3 "The system recommends content by ranking videos based on a combination of factors"; ghi câu trích đó vào dòng câu 3 của `research.md`. (Thêm 6 từ, tính vào phần rút ở dòng trên.) Cập nhật "cau" trong `tai-nguyen.json` và cột Lời đọc của `kich-ban.md`. |
| 2 (giọng) | Cột Giọng ghi "ngắt 0,2 giây ... sau 'bấm thích'" nhưng `say` chỉ có dấu phẩy sau "bấm thích", không có `<#0.2#>` (SKILL mục 6: chỗ ngắt ghi trong bảng phải có dấu trong `say`). | Thêm `<#0.2#>` sau "không cần bấm thích," trong `say`, hoặc bỏ chỗ ngắt đó khỏi cột Giọng. Nếu sửa câu 2 theo (b) ở dòng "cả bài" thì cập nhật ghi chú giọng cho câu mới. |

Gợi ý không bắt buộc (người viết quyết):
- Câu 6 (nếu giữ): "có thể dễ dàng xem hơn 500 video một ngày" sát nguồn "can easily" hơn và giữ được độ bất ngờ; "có thể xem" một mình nghe như điều ai cũng làm được.
- `topic_why` trong `script.py` còn chữ "tự phát" (không đọc, không hiện), đổi cho thống nhất.
- Chữ to khung đầu có con số ("Phạt 1,91 tỷ euro") theo `danh-gia-fb-2026-12-19.md` mục 5.1; hiện "Khó dừng lướt?" vẫn đạt.
- 1,91 tỷ euro chưa quy ra tiền Việt (check.py LƯU Ý); chỉ quy nếu có tỷ giá nguồn chính, ghi ngày.
- Sửa xong mọi chữ của lời đọc thì mã kịch bản đổi: phải duyệt vòng 3; `doi-chieu-truoc.md` cũng phải làm lại theo lời mới.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

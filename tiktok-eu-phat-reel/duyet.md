# Duyệt kịch bản: tiktok-eu-phat (Vì sao lướt TikTok khó dừng tay, bốn thiết kế châu Âu nêu tên), VÒNG 3 (vòng cuối)

Mã kịch bản: 1969c96112
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 22/12/2026, vòng 3. Không viết kịch bản này; đọc `duyet.md` vòng 2 (mã f9b9bd8b07, SỬA) rồi kiểm từng lỗi đã yêu cầu và cả bài.

Nguồn T tự mở lại ngày 22/12/2026 (bằng công cụ tải trang; `curl` thẳng tới europa.eu bị proxy của máy mây chặn, công cụ tải trang trả bản lưu: PDF lưu 17/12/2026, trang digital-strategy lưu 20/12/2026, trang TikTok lưu 25/10/2026):
- N1 PDF IP/26/2854 (https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-2854_en.pdf): "Brussels, 17 December 2026"; "fined TikTok €1.91 billion"; "design features such as infinite scroll, autoplay, short videos and highly personalised feeds"; "Publicly available data suggests that users can easily watch more than 500 videos per day"; "This includes disabling key addictive features such as infinite scroll, implementing effective 'screen time breaks'"; "reinforce the excessive and compulsive use of its service". Không có chữ "first", "largest".
- N2 digital-strategy.ec.europa.eu/en/news/commission-fines-tiktok-eur191-billion-breaching-digital-services-act ("Publication 17 December 2026"): cùng số tiền, cùng bốn thiết kế; các thiết kế "reinforce the excessive and compulsive use" và làm nhiều người khó dừng; "TikTok must now adapt its design and set effective usage boundaries and safeguards". Không có số 500 video, không nhắc "screen time breaks" (hai ý này chỉ ở N1, `research.md` đã ghi đúng nguồn).
- N3 newsroom.tiktok.com "How TikTok recommends videos #ForYou" ("June 18, 2020"): "User interactions such as the videos you like or share, accounts you follow, comments you post, and content you create"; "A strong indicator of interest, such as whether a user finishes watching a longer video from beginning to end, would receive greater weight than a weak indicator"; "The system recommends content by ranking videos based on a combination of factors"; video được xếp hạng rồi "delivered to each unique For You feed". Trang **không** viết câu nào kiểu "không cần bấm thích".

`check.py` (mã 1969c96112): **153 từ đọc, ước ~48 giây** (check.py đếm cả 3 dấu ngắt `<#..#>` như từ, nên lời thật khoảng 150 từ); "27 hình trong ~44 giây". 4 HỎNG đều thuộc loại bình thường ở bước này (`doi-chieu-truoc.md` mã cũ và kết luận SỬA, clip chưa tạo, nguồn + giấy phép, bảng ảnh). LƯU Ý: câu 1 17 từ; câu 3 chỉ có hình chung; v_500 thiếu 0,3 giây so với khe ước; prompt thẻ chữ v_* (đồ họa code trên nền clip photorealistic, không phải lỗi).

## Kiểm ba lỗi vòng 2
| Lỗi vòng 2 | Đã sửa? |
|---|---|
| Quá dài (~55 giây, 174 từ), `kich-ban.md` ghi sai độ dài | ĐÃ SỬA: còn 153 từ theo check.py, ~48 giây (rút 21 từ: năm 2020 lên thẻ v_het0, câu 2 thành "TikTok từng viết: ...", bỏ "Tóm lại", bỏ chữ thừa). `kich-ban.md` ghi **đúng** số của check.py (153 từ, ~48 giây theo số từ, ~44 giây theo khe hình) và ghi rõ có thể dài hơn khung 45 giây khoảng 3 giây vì thêm vế câu 3, đo lại khi có giọng để chủ quyết. Đúng điều vòng 2 cho phép; không còn là lỗi chặn. Docstring `script.py` ghi "khoảng 45 giây": khớp mức. |
| Câu 3 thiếu vế nối với việc chọn video tiếp theo | ĐÃ SỬA: "TikTok còn dựa vào video bạn thích, chia sẻ, tài khoản bạn theo dõi, để chọn video tiếp theo." Có nguồn: N3 "recommends content by ranking videos based on a combination of factors" và "delivered to each unique For You feed" (bảng tin là chuỗi video đề xuất nối tiếp, nên "chọn video tiếp theo" là cách nói thường đúng ý). `research.md` dòng câu 3 đã ghi câu trích; t_tim3 (vuốt, video tiếp theo trượt vào) vào đúng chữ "để chọn". Mạch câu 2 → 3 → 4 giờ liền: tín hiệu → chọn video → "đề xuất cá nhân hóa cao". |
| Cột Giọng câu 2 ghi ngắt mà `say` không có dấu ngắt | ĐÃ SỬA: câu 2 mới, cột Giọng "ngắt 0,2 giây sau 'từng viết'", `say` có `<#0.2#>` ngay sau "TikTok từng viết:". Soát cả bảng: câu 5 ("ngắt 0,2 giây trước 'tự động phát'") có `<#0.2#>`; câu 8 ("ngắt 0,3 giây trước câu") có `<#0.3#>` trong `outro`. Không còn chỗ lệch. |

## Kiểm riêng câu 2 với trang TikTok
"TikTok từng viết: không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm."
- "xem hết một video dài" = "finishes watching a longer video from beginning to end": đúng. "dấu hiệu mạnh rằng bạn quan tâm" = "strong indicator of interest": đúng. "từng viết" (thì quá khứ) và thẻ v_het0 "Trang TikTok viết năm 2020": đúng ngày N3, không nói "hiện nay".
- "không cần bấm thích": **không phải chữ của TikTok**; là suy luận (mức K, `research.md` đã ghi) từ việc N3 kể tín hiệu xem hết riêng, ngang hàng với lượt thích, và cho nó trọng số lớn. Ý mang đi của người xem (xem hết mà không bấm gì cũng là tín hiệu mạnh) đúng với nguồn, không thổi phồng. Vì vậy **không chặn**. Nhưng dấu hai chấm sau "từng viết" làm cả vế nghe như trích nguyên văn: xem gợi ý 1.

## Cả bài
1. Câu hỏi của người xem: rõ ở câu 1, đúng `hook_q` ("vì sao lướt TikTok khó dừng").
2. Bất ngờ ở câu: câu 2, "không cần bấm thích, chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm" (kỹ thuật 4: việc người xem đã làm mà không để ý). Câu 6 (hơn 500 video một ngày) là bất ngờ thứ hai, khoảng giây 36–40.
3. Đặc thù: có. TikTok, 1,91 tỷ euro, bốn thiết kế đúng chữ Ủy ban, tín hiệu "xem hết video dài" đúng chữ TikTok, 500 video, hai yêu cầu sửa (tắt cuộn vô tận, quãng nghỉ màn hình). Thay đề tài khác thì không đọc được.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài (câu máy đánh bạc đã bỏ). Chấp nhận với reel giải thích ngắn.
5. Một mạch (câu bỏ được): mạch liền: hỏi (1) → TikTok đọc tín hiệu xem hết (2) và thích, chia sẻ, theo dõi để chọn video tiếp (3) → Ủy ban gọi tên bốn thiết kế (4) → nghĩa hai thiết kế người xem đã quen tay (5) → hệ quả 500 video (6) → kết luận và yêu cầu sửa (7). Nếu đo giọng thật vượt xa 45 giây, câu bỏ được là câu 5 (hai tên thiết kế đã quen, câu 4 vẫn nêu tên).
6. Kết: `ket='chot'` đúng: câu 7 nhắc kết luận, có "bạn", đúng N2 + N1; câu 8 "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "TikTok bị EU phạt 1,91 tỷ euro vì cuộn vô tận và video tự chạy tiếp" khớp câu 1, 4, 5. Thân mô tả khớp câu 2 (không gán "không cần bấm thích" cho TikTok), câu 4. Mục "Chủ dự án chọn" trong `tieu-de-de-xuat.md` còn trống (chủ chọn sau).

Tám kỹ thuật: 1 (câu 1), 4 (câu 2, câu 5), 5 (câu 6), 8 (câu 7). Kỹ thuật 7 mà `kich-ban.md` ghi ("xem hết được tính nặng hơn") không còn trong lời đọc (gợi ý 3). Đủ mức tối thiểu.

Điều kiện của `de-tai.md`:
1. Tin phạt chỉ ở câu 1 và câu 4 (câu nguồn): ĐẠT. Câu 6 là số liệu, câu 7 là kết luận và yêu cầu sửa thiết kế của Ủy ban (không nói Đạo luật Dịch vụ số chi tiết, hạn 5/2027, phạt theo ngày, kháng cáo, đúng sai). Thân bài 2–6 có 3/5 câu cơ chế (2, 3, 5), có câu từ trang TikTok (2, 3): ĐẠT.
2. "500 video" là dữ liệu Ủy ban dẫn: "Theo dữ liệu Ủy ban dẫn, người dùng có thể xem hơn 500 video một ngày"; thẻ v_500 ghi "dữ liệu công khai": ĐẠT. Câu Virkkunen đã bỏ.
3. Bất ngờ ở giây 8–12: câu 1 xong khoảng giây 5; ý "không cần bấm thích, chỉ xem hết" khoảng giây 6–11: ĐẠT.
4. Chỉ bốn thiết kế, không "thông báo đẩy", "lần đầu", "lớn nhất": ĐẠT.
5. Hình: không tòa nhà, cờ EU cận, màn hình chung không cột nút, chữ số bằng `phu_hinh.py`, Khoa chỉ ở t_luot và t_dem: ĐẠT theo prompt (chưa có hình thật).
6. Mỗi clip dùng đủ 10 giây: ĐẠT (check.py).
7. Giọng trung lập trong lời đọc: chỉ gọi tên TikTok khi nói về quyết định và trang của TikTok: ĐẠT. (Một câu trong mô tả `title.txt`: gợi ý 2.)
8. `research.md` có dòng N5 "chưa kiểm được": ĐẠT.
Mục 5 `de-tai.md` "40 đến 45 giây": ~48 giây theo số từ (~44 giây theo khe hình), nhỉnh hơn khung khoảng 3 giây; số thật và lý do đã ghi trong `kich-ban.md` để chủ quyết: không chặn.

## 3 giây đầu
1. Câu 1 nói: "vì sao lướt TikTok khó dừng", một ý, rồi lý do ở lại (châu Âu phạt 1,91 tỷ euro). 17 từ (đọc "một phẩy chín mốt" thành khoảng 19 tiếng), đọc khoảng 5–5,5 giây; phần câu hỏi xong khoảng giây 3. Không trượt.
2. Chữ trên hình: "Khó dừng lướt?" (3 chữ), từ khung 0 suốt 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu. Không trượt.
3. Hình 0,1s / 1,5s / 3s: cận ngón cái Khoa vuốt lên, video dọc màu mới hiện ngay (t_luot0) / vẫn t_luot0, sang t_luot1 (vuốt lần nữa, video khác) khoảng giây 1,6 / t_luot2 (qua vai Khoa trên sofa phòng tối, đang lướt). **Chưa xem hình thật, chỉ đọc `script.py` và prompt trong `tai-nguyen.json`.** Khi có hình: khung 0,1s phải là tay và màn hình sáng rõ, không thành khung tối.
4. Nghe và nhìn cùng một ý: có (lướt khó dừng / ngón cái vuốt liên tục; thẻ cờ EU và 1,91 tỷ euro vào đúng chữ "phạt").
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp trong cùng câu, ngắn: "Chào các bạn, vì sao lướt TikTok khó dừng, đến mức châu Âu phạt 1,91 tỷ euro?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu. Từ chỉ trỏ mơ hồ ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): đã soát, không có. "Ủy ban" ở câu 6, 7 trỏ về "Ủy ban châu Âu" đã nói đủ ở câu 4: rõ. Câu 3 giờ nói rõ dựa vào để làm gì ("để chọn video tiếp theo"). Không câu nào phải nhìn hình mới hiểu. Chỉ nghe thì không biết trang TikTok viết năm nào, nhưng "từng viết" đủ cho biết là chuyện đã viết trước đây; năm 2020 có trên thẻ v_het0.

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026; danh-gia-fb-2026-12-19.md đọc ngày 19/12/2026)
1. Mở đầu giống bài: giống kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (tay thật cầm iPhone ở 0,1s, 44% qua 3s, bộ A); khác ở chỗ tay trong clip AI và đề tài có dáng tin (tin AI "ChatGPT" 22% qua 3s theo `danh-gia-fb-2026-12-19.md`). `de-tai.md` đã nêu, chủ đã chọn.
2. Độ dài: ~48 giây theo số từ (153 từ check.py, gồm 3 dấu ngắt), ~44 giây theo khe hình. Nhỉnh hơn 35–45 giây cho video giải thích (bộ B), dưới 60. Đã ghi số thật và lý do; nếu giọng thật vượt 50 giây thì bỏ câu 5 (xem Cả bài mục 5).
3. Bất ngờ ở khoảng giây: câu 2, khoảng giây 5–12 (ý chính 6–11): đúng khuyến nghị 8–12. Câu 6 khoảng giây 36–40.
4. Kết hợp dạng: giải thích có tin, kết `chot`, không xin chia sẻ hay bình luận. Không phải video mẹo nên không cần bước bấm.
5. Số đã cũ chưa: bộ A, B 6 ngày, đánh giá FB 3 ngày: chưa quá 14 ngày.

Hình (chỉ đọc prompt, chưa có hình thật): t_tim đã có vế "để chọn video tiếp theo" ở PURPOSE và đoạn 4,6–6,8 s (video tiếp theo trượt vào); prompt cảnh đều có "photorealistic live-action", màn hình chung không cột nút, không logo. Chỗ nối và khe: v_500 thiếu 0,3 giây so với khe ước (xem lại khi có giọng). `doi-chieu-truoc.md` còn mã cũ và kết luận SỬA: phải đối chiếu lại theo lời mới trước khi tạo clip (đúng quy trình, không thuộc duyệt này). Logo Gemini và từng hình AI phải xem khi có hình thật.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

(Không còn lỗi chặn.)

Gợi ý không bắt buộc (người viết quyết; sửa chữ nào của lời đọc thì mã đổi và phải duyệt lại):
1. Câu 2: để phần suy luận không nghe như chữ TikTok, có thể đổi thành "TikTok từng viết: chỉ xem hết một video dài đã là dấu hiệu mạnh rằng bạn quan tâm, dù bạn không bấm thích." hoặc bỏ dấu hai chấm ("Theo TikTok, không cần bấm thích, ..."). Thẻ v_het0 "Trang TikTok viết năm 2020, không cần bấm thích" cũng nên tách: "Trang TikTok, 2020" rồi "không cần bấm thích" ở thẻ sau. Hiện tại ý vẫn đúng nguồn nên không chặn.
2. Mô tả `title.txt` "Khó dừng lướt không chỉ do thói quen, mà nằm ở thiết kế." là kết luận của Ủy ban (TikTok phản đối) nhưng viết bằng giọng của kênh; thêm "theo Ủy ban châu Âu" cho đúng điều kiện 7 (giọng trung lập). Không phải lời đọc, không đổi mã kịch bản.
3. Tệp ghi chú còn chữ cũ: `research.md` mục Giới hạn 4 ("lời đọc nói 'theo trang giải thích của TikTok'") và 6 ("làm người dùng khó dừng"); `kich-ban.md` dòng Kỹ thuật dùng còn "7 (xem hết được tính nặng hơn)"; docstring `script.py` còn "câu máy đánh bạc là lời bà Virkkunen" (câu đã bỏ). Cập nhật cho khớp lời đọc hiện tại.
4. Câu 6: "có thể dễ dàng xem hơn 500 video một ngày" sát "can easily" hơn (gợi ý từ vòng 2, vẫn còn).
5. Câu 1 17 từ (check.py nhắc dưới 16): "Chào các bạn, vì sao lướt TikTok khó dừng, đến mức châu Âu phạt 1,91 tỷ euro?" vẫn một ý, nghe được; chỉ rút nếu đo giọng thật quá dài.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

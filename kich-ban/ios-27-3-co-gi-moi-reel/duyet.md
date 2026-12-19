# Duyệt kịch bản: ios-27-3-co-gi-moi-reel (viết và tự duyệt 19/12/2026; bốn vòng, vòng 4 sau khi chủ bỏ câu Tuổi sức khỏe)

Mã kịch bản: 2e9a5721ef
Ngày: 19/12/2026
Người duyệt: chưa có phiên duyệt độc lập. Hai vòng dưới đây do phiên viết tự đọc lại (nghỉ rồi đọc như người lạ); skill duyet-kich-ban đòi người duyệt khác người viết, nên bước giọng của `run.py` vẫn bị chặn cho tới khi phiên khác duyệt và ghi dòng người duyệt của họ.
Kết luận: ĐẠT theo người viết sau hai vòng sửa (mọi lỗi trong bảng "Từng câu" đã sửa; còn các điều kiện ở cuối tệp). Chưa phải kết luận của người duyệt độc lập.

Máy kiểm (`check.py`) đã chạy: phần kịch bản không còn mục HỎNG; còn đúng ba mục chờ hình (chưa có clip, chưa có nguồn và giấy phép, chưa ghép bảng ảnh) vì chưa tạo hình theo chỉ thị. LƯU Ý còn lại: các con số (27.3, 15, 11, 27.3; mỗi số là số Apple nêu và hiện chữ trên hình), câu 2 đến 6 chỉ có hình chung (hình AI minh họa), kế hoạch hình 15 (nên ~18).

## Vòng 1: tự duyệt nguồn, độ dài, hình (bản nháp 1, 105 từ, ước 34,1–36,6 giây)

| Câu | Lỗi | Sửa |
|---|---|---|
| cả bài | 105 từ, ước 34,1–36,6 giây (`est.py`): có thể vượt 35 giây (reel hướng dẫn pin: ước 34,7–37,2, đo thật 35,3 giây) | bỏ "và" (câu 3), "mới" (câu 4), "iPhone" thứ hai (câu 4), "có", "đồng hồ" (câu 6), "đều" (câu 7): còn 99 từ, ước 32,3–34,7 |
| 1 | bản đầu "Siri trên iPhone nói được tiếng Việt chưa?" sai: Siri bản cũ đã có tiếng Việt từ iOS 18.4 (theo nghiên cứu nội bộ cũ, mục N8 ở `research.md`: ghi VnExpress 4/2025; tôi chưa đọc lại nguồn này) | "Siri AI mới của iPhone dùng được tiếng Việt chưa?" |
| 4 | ghi chú của phiên gửi nói "tuổi sức khỏe (iPhone 15 Pro trở lên)" mà thiếu "cần Apple Watch"; bản tin Apple 9/2026: "Health Age requires Apple Watch" | thêm "cần Apple Watch" vào lời đọc; ghi giới hạn 6 ở `research.md` |
| 4 | app Sức khỏe thiết kế lại "bắt đầu từ tiếng Anh Mỹ" (Apple 9/2026): chưa biết iPhone tiếng Việt có hiện không | lời đọc chỉ nói "iOS 27.3 có", không nói "đã có tiếng Việt"; ghi vào danh sách đối chiếu máy thật |
| (bỏ) | ghi chú phiên gửi có "Safari tab dọc": không trang Apple nào kèm giới hạn máy, 9to5Mac nói iPhone Duo thêm tab dọc trên màn hình trong, không hướng dẫn bật trên iPhone thường | bỏ khỏi lời đọc; ghi `research.md` giới hạn 3 |
| 3, 4 | "từ iPhone 15 Pro trở lên" gọn nhưng danh sách Apple là 15 Pro, 15 Pro Max, mọi 16 trở lên, Air, Duo; iPhone 15 thường không có | giữ cách nói gọn (đúng danh sách), ghi giới hạn 5 |
| 7 | mức ban đầu S (nguồn MacRumors) | đọc thêm trang Apple "iPhone models compatible with iOS 27": nâng lên T- (chỉ có bản tóm tắt danh sách) |
| 2 | hai trang Apple cùng ngày 14/12 mâu thuẫn về tiếng Việt (149076 có, 127893 liệt kê sáu ngôn ngữ không có) | theo 149076 (trang phát hành bản 27.3, khớp báo Việt 15/12 và MacRumors), ghi giới hạn 1 |
| check.py | HỎNG "tiêu đề beat tối đa 4 tiếng": `Chế độ chờ / mặt mới` 5 tiếng | `Chế độ chờ / mới` |

## Vòng 2: nghe lần đầu như người xem 35 tuổi trở lên (che hình, đọc từng câu), rồi sửa tiếp

| Câu | Điểm vướng của người nghe | Xử lý |
|---|---|---|
| 3 | "Máy cần từ iPhone 15 Pro trở lên": nghe một mình không biết máy đó để làm gì | đổi thành "Siri AI cần từ iPhone 15 Pro trở lên, ..." (thêm một từ; mã kịch bản đổi, ước 32,3–34,7 giây) |
| 4 | "cũng từ 15 Pro" nghe dính câu 3; nếu quên câu 3 thì thiếu "iPhone" | giữ, vì câu 3 ngay trước có "iPhone 15 Pro" và chữ to "Tuổi sức khỏe" nằm trên hình; ghi điểm yếu |
| 6 | "Chế độ chờ" là tên Apple Việt Nam của StandBy, người ít dùng có thể không biết | giữ tên của Apple (nguyên văn trang Apple Việt Nam); chữ to "Chế độ chờ" cùng câu |
| 7 | iPhone 12 nghe "cài được iOS 27.3" có thể tưởng có luôn Siri AI | câu 3 đã nói rõ "Siri AI cần từ iPhone 15 Pro" bốn câu trước; không thêm vế "nhưng Siri AI thì không" vì +7 từ làm vượt 35 giây; ghi điểm yếu |
| 5 | "tự làm tối trang web không có chế độ tối" đủ nghĩa khi chỉ nghe | giữ |
| cả bài | thứ tự: kết quả mở ở câu 1 và 2, điều kiện ở câu 3 (giây khoảng 8 đến 11), rồi ba mục thêm, rồi lưu ý cài được | giữ; không câu nào bỏ được mà không mất ý |

## Vòng 3: rà lại nội dung (19/12/2026, theo lời chủ "nhớ review lại nội dung"; đọc lại từng câu đối với nguồn trong `research.md`)

| Câu | Điểm | Xử lý |
|---|---|---|
| 3 | Apple (N2) ghi "Giới hạn sử dụng Siri AI hằng ngày khá cao."; lời đọc "mỗi ngày có giới hạn lượt dùng" bỏ chữ "khá cao", nghe như lời cảnh báo, lệch ý nguồn | thêm "khá cao" (+2 từ); giọng ghi chú: không đọc như cảnh báo |
| 5 | Apple (N1 bản tiếng Anh) viết Safari "can automatically apply Dark Mode"; trang hướng dẫn Safari (bản tóm tắt) ghi mặc định tắt, phải bật. "Safari tự làm tối" nghe như tự chạy không cần làm gì | đổi thành "Safari có thể tự làm tối..." (+2 từ); cách bật nằm ở reel Safari |
| 2 | cần chỗ cho hai sửa trên mà vẫn dưới 35 giây | bỏ "vừa ra" (−2 từ); "vừa ra" vẫn ở tiêu đề và mô tả |
| 4 | khớp nguồn (tiêu đề mục: N1; Apple Watch: N4); chưa chắc app Sức khỏe thiết kế lại hiện tiếng Việt không | giữ, vẫn cần đối chiếu máy thật; đề xuất bỏ cả câu này đang chờ chủ quyết |
| 6, 7 | khớp nguồn (N1 bản tiếng Việt; N5 và MacRumors) | giữ |

Nghe một lần (che hình): câu 3 và 5 sau sửa vẫn một ý mỗi câu, không từ chỉ trỏ. Độ dài lúc đó: giữ câu 4 (Tuổi sức khỏe) thì 101 từ, ước 32,9–35,3 giây; bỏ thì 84 từ, ước 27,7–29,7 giây. Chủ chọn bỏ: xem vòng 4.

## Vòng 4: chủ bỏ câu Tuổi sức khỏe (19/12/2026, chủ trả "Bỏ câu đó" cho câu hỏi "Câu Tuổi sức khỏe bạn muốn bỏ hay giữ?")

| Thay đổi | Chi tiết |
|---|---|
| Bỏ câu | "App Sức khỏe có chỉ số Tuổi sức khỏe, cũng từ 15 Pro, cần Apple Watch."; các câu sau dồn lên: Safari là câu 4, Chế độ chờ câu 5, máy cài được câu 6, kết câu 7 |
| Bỏ hình đi kèm | video `suc_khoe.mp4` và 3 khóa aiv_di_bo, aiv_dong_ho, aiv_xem_dt (người đi bộ, đồng hồ thông minh, xem điện thoại); khóa aiv_vay_tay (từng nằm trong suc_khoe) nay là cảnh người phụ nữ vẫy tay ở cuối `siri_goc.mp4` (kéo dài 8 thành 10 giây) cho câu kết |
| Thêm một hình | aiv_standby_xa ở cuối `dem_cuoi.mp4` (kéo dài 8 thành 10 giây, bốn khóa mỗi khóa 2,5 giây) để cho nhịp cắt 1,5–2 giây khi bài ngắn lại |
| Đặt lại "vừa ra" | câu 2 là "Rồi, từ iOS 27.3 vừa ra." vì đã có chỗ (vòng 3 bỏ chỉ để nhường chỗ) |
| Tiêu đề, mô tả | "kèm 2 thay đổi nữa"; mô tả bỏ vế Tuổi sức khỏe và Apple Watch |
| Rà thêm | aiv_dt_dat_ban từng tả "hết lượt trong ngày", mâu thuẫn với "khá cao" ở câu 3: đổi tả thành tay đặt điện thoại xuống bàn |
| Gemini Pro | 3 video (siri_goc 10 giây, dt_cac_doi 10 giây, dem_cuoi 10 giây) thay vì 4 |
| Kết quả | 86 từ, ước 28,3–30,3 giây (khoảng 28,8 giây); 384 ký tự, khoảng 442 credit giọng; `check.py`: nhịp cắt TB 1,58 giây, 15 hình; mã kịch bản đổi nên các mục dưới đã viết lại theo bản mới |

## Cả bài
1. Câu hỏi của người xem: "Siri AI mới trên iPhone của tôi dùng được tiếng Việt chưa, và bản iOS vừa ra còn thêm gì?" Câu 1 hỏi, câu 2 đáp ngay.
2. Bất ngờ ở câu 3 (khoảng giây 6 đến 10): có tiếng Việt rồi nhưng Siri AI cần iPhone 15 Pro trở lên, mỗi ngày có giới hạn lượt dùng khá cao.
3. Đặc thù: Siri AI, tiếng Việt, 15 Pro, Chế độ chờ Lịch và Thời tiết. Thay "iPhone" bằng "Android" là sai ngay.
4. Hình ảnh so sánh: không có ẩn dụ; là danh sách tin.
5. Một mạch: câu 1 hỏi; 2 đáp; 3 điều kiện; 4 và 5 hai mục thêm; 6 máy nào cài được; 7 kết. Không câu thừa.
6. Kết: `ket='luu'`, "Lưu video lại, Dealy hẹn gặp lại các bạn." Không hỏi, không xin thích, bình luận, chia sẻ.
7. Tiêu đề khớp: "Siri AI dùng được tiếng Việt, kèm 2 thay đổi nữa" khớp lời đọc (Safari tối, Chế độ chờ); mô tả nhắc đúng "iPhone 15 Pro", "iPhone 11 trở lên".
8. Điểm yếu nói thẳng: dạng tin (ít được lưu hơn mẹo); hình AI không phải giao diện thật; 2 mục thêm chỉ nói một vế, người xem không thấy chúng trông ra sao; chưa kiểm trên máy thật (xem Điều kiện).

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, Siri AI mới của iPhone dùng được tiếng Việt chưa?" (13 từ, khoảng 4,3 giây đọc cả ngắt); câu 2 "Rồi, từ iOS 27.3 vừa ra." trả lời ngay.
2. Chữ trên hình: "Siri AI / tiếng Việt" (4 tiếng) từ khung 0, cộng phụ đề (chính là câu 1). Tắt tiếng vẫn hiểu.
3. Hình 0,1 s / 1,5 s / 3 s: clip AI người phụ nữ cầm điện thoại nói với nó (màn hình mờ) / cùng người, cận mặt đang lắng nghe (từ "Siri AI", khoảng giây 1) / vẫn cận mặt lắng nghe (hết câu 1 ở khoảng giây 4,3; câu 2 gật đầu). **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo clip.
4. Nghe và nhìn cùng một ý: câu 1 hỏi về Siri AI tiếng Việt; hình người nói với điện thoại. Hình không cho thấy Siri hiểu tiếng Việt (minh họa).
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, Siri AI mới của iPhone dùng được tiếng Việt chưa?"

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (6 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ đã soát ("thế này", "cái này", "như vậy", "ở đây", "việc này", "bản này"): không còn (bản nháp đầu từng có "bản này", đã thay bằng "iOS 27.3"). Điểm cần chú ý: câu 6 ("iPhone 11 trở lên cài được") đứng ngay sau câu 3 nói Siri AI cần 15 Pro; người nghe có thể lẫn hai con số, nhưng nội dung đúng và đã chữ to "iPhone 11 trở lên" trên hình.

## So với số liệu (references/so-lieu-trang.md, bộ số đọc 16/12/2026, chưa quá 14 ngày)
1. Mở đầu giống bài: hai bài giữ tốt nhất (44%) mở bằng vật thật hoặc cảnh thật đúng đề tài ở 0,1 giây ("Gõ hai cái vào lưng iPhone": tay thật cầm iPhone). Reel này mở bằng clip AI người nói với điện thoại: đúng đề tài nhưng không phải vật thật; **chưa có số cho kiểu mở bằng clip AI**; rủi ro: clip trông giả.
2. Độ dài: 86 từ, ước 28,3–30,3 giây (khoảng 28,8 giây theo tỉ lệ đo ở reel trước), dưới 35 giây; ngắn hơn khoảng 35 đến 45 giây bộ B gợi ý cho bài giải thích, nhưng đây là bài tin gói lại, không kéo dài cho đủ.
3. Bất ngờ ở khoảng giây 6 đến 10 (câu 3), sớm hơn một chút so với khoảng 8 đến 12 bộ B gợi ý.
4. Kết hợp dạng: tin gói lại. Dạng được lưu nhiều nhất là mẹo có bước bấm; reel `safari-toi-trang-web-reel` đi cùng để có dạng đó.
5. Số đã cũ chưa: bộ A đọc 16/12 (3 ngày). Số 19/12 do phiên gửi chuyển không có trong tệp số liệu nên không trích.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| (không còn lỗi chặn) | các lỗi ở vòng 1 đến 4 đã sửa | điểm yếu còn lại ghi ở "Cả bài" mục 8 và "Điều kiện" |

## Hình
Chưa có clip nào (CHƯA tạo theo chỉ thị). Kế hoạch ở `tai-nguyen.json` và `gemini-prompts.md`: 14 khóa AI cắt từ 3 video Gemini Pro (siri_goc 10 giây, dt_cac_doi 10 giây, dem_cuoi 10 giây) và 1 clip kho Pixabay (st_dem_choi_mat, id-61298); 0 credit Flow. Đã tìm sẵn trước theo quy định AI: Pixabay đã xem bảng ứng viên cho nói với điện thoại, máy ba camera, người nằm giường đêm, đồng hồ đầu giường, nhiều điện thoại (chỉ khóa st_dem_choi_mat khớp). Phải làm khi chủ cho phép: tạo ba video Gemini Pro, tải clip kho và xem khung, cắt khung bỏ dấu sao, xem từng clip rồi ghi vào đây.

### Kiểm chi tiết bằng AI từng clip (chủ 19/12/2026: hình AI tổng thể ổn, chi tiết chưa giống thật; cách làm ở `gemini-prompts.md` mục D)
Điền sau khi tạo clip; mỗi khóa một dòng, mỗi ô ghi đạt hoặc không đạt kèm vùng trượt; một ô trượt là cả khóa không đạt, sửa prompt và tạo lại (tối đa 2 lần mỗi video).

| Khóa | Bàn tay (5 ngón, móng, nếp da, cách cầm) | Mặt và tóc (lỗ chân lông, sợi tóc) | Điện thoại, đồng hồ (đúng đời, cạnh thẳng, số ống kính) | Chữ, logo, giao diện | Vải, ánh sáng, bóng đổ | Đầu, giữa, cuối khung | Kết luận |
|---|---|---|---|---|---|---|---|
| (chưa có clip nào để kiểm) | | | | | | | |


## Điều kiện trước khi thu giọng (chưa làm, cần chủ cho phép)
1. Một phiên khác (không phải phiên viết này) đọc lại và ghi dòng người duyệt của chính họ; sửa một chữ thì mã đổi và phải duyệt lại.
2. Đối chiếu máy thật theo danh sách cuối `research.md` (Siri AI tiếng Việt trên iPhone 15 Pro, mặt Lịch và Thời tiết trên iPhone 11).
3. Tạo hình bằng Gemini Pro, xem từng clip và kiểm chi tiết bằng AI theo bảng ở mục Hình (bàn tay, mặt, điện thoại, chữ, vải và ánh sáng, đồng nhất đầu giữa cuối); clip trượt thì sửa prompt và tạo lại, tối đa 2 lần mỗi video trong ngân sách (hạn mức Gemini Pro chưa biết, dự phòng Flow khoảng 12 credit). Không hình nào làm bằng chứng cho giao diện thật.
4. Thu giọng 11max Cừu Ngộ Đạo: 86 từ, 384 ký tự, khoảng 442 credit; chỉ sau khi chủ đồng ý.

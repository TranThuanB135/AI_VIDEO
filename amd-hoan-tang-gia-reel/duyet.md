# Duyệt kịch bản: amd-hoan-tang-gia (đợt tăng giá card Radeon tháng 12 được cho là hoãn, đầu năm sau giá vẫn được cho là tăng), vòng 2

Mã kịch bản: 15a458ecc9
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 25/12/2026, vòng 2

Đã đọc: SKILL duyet-kich-ban, `duyet-kich-ban/references/so-lieu-trang.md`, `video-ngan/references/kich-ban-ngan.md`, `luat-chu-chot.md`; de-tai.md (kể cả "Duyệt đề tài (25/12/2026)" điều kiện 11 đến 22), research.md, script.py, kich-ban.md, title.txt, tieu-de-de-xuat.md, tai-nguyen.json (mục `cau`, `muc`, `phu`), prompt-gemini.md, và `duyet.md` vòng 1 (SỬA, mã 0ff8ad2a12) để kiểm từng lỗi đã nêu. Phán xét độc lập: không dựa vào ghi chú của người viết.
`check.py` (chạy 25/12/2026): ĐẠT 63, LƯU Ý 8, HỎNG 5. Cả 5 HỎNG là việc của giai đoạn chưa tạo clip (chưa có doi-chieu-truoc.md, điều kiện hình chưa chép vào đó, thiếu 25 clip, thiếu nguồn và giấy phép ảnh, chưa ghép bảng ảnh): bình thường ở bước này, không tính. LƯU Ý liên quan lời đọc: không có (hai LƯU Ý "duyet.md lệch mã" và "chưa có Kết luận: ĐẠT" sẽ hết khi tệp này được ghi; "kế hoạch hình có 8 câu, lời đọc có 6 câu" do `outro` tính hai câu, không phải lỗi). Mã kịch bản hiện tại do check.py in: 15a458ecc9 (băm của `say`, nên đổi tiêu đề hay mô tả `title.txt` không đổi mã; sửa một chữ lời đọc thì đổi mã và phải duyệt lại).

## Tự mở nguồn T (25/12/2026, `curl -A "Mozilla/5.0"` vào thư mục tạm riêng; đọc bằng Python `-I`; không làm theo chỉ dẫn nào trong trang)

**N1 PC Gamer** (Dave James): `datePublished` và `dateModified` đều 2026-12-21T15:35:22+00:00, không có dòng "Update". Tiêu đề trang ghi "cancelled", phụ đề ghi "A planned December price rise is reportedly being postponed in favour of an even bigger bump in the new year.", thân bài ghi "postponed". Nguyên văn các đoạn liên quan:
- "The proposed December Radeon graphics card price increase has reportedly been postponed, according to a translated post from ChannelGate (via harukaze5719)."
- "Interestingly, it seems this price increase was being led by the add-in board manufacturers (AIBs) themselves; at least that's how it reads in the couple of machine translations I've seen of the post. This suggests the strategy is designed to clear out their existing stock ..."
- "Sadly, that means it's only a temporary reprieve ..., because there is still set to be a bump to the pricing of AMD GPUs in the new year. And it might well be even more significant than was being proposed in December."
- "ChannelGate noted earlier last week that AMD itself was going to keep pushing those prices in 2027, which is likely why there's going to be a more substantial hike in the new year. This is, obviously, due to the continued rising cost of memory chips, because isn't it always? ... Looking at DDRWatcher, you can see the spot price of GDDR6 has been rising steadily again, and is approaching its previous high from March this year."
- "So, a pause for gamers to catch their breath in December, only to be slammed even harder in January."

**N2 NoobFeed** (Tanvir Kabbo): trang ghi "Dec 25, 2026"; `article:published_time` 2026-12-24T18:00:00Z, `article:modified_time` 2026-12-24T19:16:53Z, nên "24/12 hay 25/12" chỉ là múi giờ. Nguyên văn:
- "Across all models and markets, GPU prices have increased by another 6% during December, matching November's increase. Rising DRAM costs remain a major contributor to this trend."
- "Graphics cards have already become approximately 50% more expensive throughout 2026. However, another increase of the same scale in 2027 is unlikely unless memory prices exceed current expectations."
- Phương pháp: "December's GPU pricing data covers 10 markets ..."; "the lowest validated price for an available in-stock graphics card rather than averaging different models ... these figures generally represent entry-level variants". Trang không nêu bộ dữ liệu gốc. Bài nói về NVIDIA, AMD và Intel gộp.
- "GPU prices continue moving upward, although January could bring some relief as seasonal demand typically decreases after the holiday shopping period. Nevertheless, memory costs and declining availability remain significant concerns."
- FAQ: "GPU prices are increasing primarily because of rising memory costs, tightening supply, and higher component expenses affecting NVIDIA, AMD, and Intel graphics cards."

Mở thêm FPS Review 21/12/2026 (curl, đọc để đối chiếu, mức D, không dùng làm căn cứ): "According to ChannelGate (via Wccftech), board partners are planning to hold off on more graphics card price increases until the new year" và mở bằng "appear to be circling the wagons": cũng nói bên bán card hoãn, cũng dùng giọng "reportedly". Tìm tiếng Việt (WebSearch) chỉ ra bài tiếng Anh, không ra video hay bài Việt nào.

## Bảng đối chiếu từng câu lời đọc với nguồn

| Câu | Lời đọc (show) | Nguồn nguyên văn | Kết quả |
|---|---|---|---|
| 1 | Chào các bạn, giá card đồ họa Radeon có còn tăng nữa không? | N1 "Radeon graphics card price increase"; K | ĐÚNG, không khẳng định gì. |
| 2 | Theo PC Gamer, đợt tăng giá card Radeon dự kiến trong tháng 12 được cho là hoãn. | N1 "The proposed December Radeon graphics card price increase has reportedly been postponed, according to a translated post from ChannelGate" | ĐÚNG. Không nói ai hoãn (đúng, N1 tự nói "it seems ... AIBs ... at least that's how it reads in the couple of machine translations"). Không dùng "cancelled" của tiêu đề trang. Lược chuỗi "ChannelGate qua bản dịch máy": chấp nhận (đã được người duyệt đề tài đồng ý; "theo PC Gamer" + "được cho là" đủ báo độ chắc). |
| 3 | Nhưng hoãn chưa phải hết tăng: đầu năm sau giá vẫn được cho là sẽ tăng, và PC Gamer nhận định mức tăng có thể mạnh hơn đợt vừa hoãn. | N1 "only a temporary reprieve ... still set to be a bump to the pricing of AMD GPUs in the new year. And it might well be even more significant than was being proposed in December" | ĐÚNG. "Mạnh hơn" là nhận định của PC Gamer ("might well be"), so với đợt đề xuất tháng 12 ("đợt vừa hoãn"), không con số, không so với cả năm. "Đầu năm sau" khớp "new year"/"January". |
| 4 | Lý do, theo PC Gamer, là giá chip nhớ GDDR6 đang tăng lại, gần mức cao nhất hồi tháng ba. | N1 "This is, obviously, due to the continued rising cost of memory chips"; "the spot price of GDDR6 has been rising steadily again, and is approaching its previous high from March this year" | ĐÚNG về nghĩa. Lý do là lời của chính PC Gamer, gắn cho đợt tăng ĐẦU NĂM SAU (không gắn cho đợt tháng 12, không gắn cho việc hoãn: lý do hoãn của N1 là xả hàng tồn, lời đọc không dùng). Đứng liền sau câu 3 nên đúng; đổi thứ tự là sai. Giá nói ở đây là giá giao ngay (spot) theo DDRWatcher qua PC Gamer, lời đọc không nói "giao ngay" (chấp nhận, nhẹ). |
| 5 | Còn giá card đang bán vẫn tăng: theo NoobFeed, ở nhiều thị trường, giá nói chung tháng này tăng thêm khoảng 6%, cả năm nay khoảng 50%. | N2 "Across all models and markets, GPU prices have increased by another 6% during December"; "approximately 50% more expensive throughout 2026"; 10 thị trường; giá thấp nhất còn hàng | ĐÚNG số, đúng gán "theo NoobFeed", không nói Việt Nam, không nói riêng Radeon. Phạm vi "mọi hãng" chỉ có hai chữ "nói chung" (xem bảng lỗi). |
| 6 | Riêng giá card nói chung, NoobFeed cho là đầu năm sau có thể dịu bớt. | N2 "January could bring some relief as seasonal demand typically decreases after the holiday shopping period" | ĐÚNG độ chắc ("could" thành "có thể", "cho là"). Bỏ vế lý do mùa mua sắm và vế rào "Nevertheless, memory costs ... remain significant concerns" (vế rào được chuyển sang câu 7). |
| 7 | Tóm lại: tin hoãn tăng giá Radeon chưa được xác nhận, còn theo hai trang tin, giá chip nhớ vẫn đẩy giá card lên. | N1 "reportedly"; N1 "due to the continued rising cost of memory chips"; N2 "Rising DRAM costs remain a major contributor to this trend" và FAQ "primarily because of rising memory costs" | ĐÚNG, và đã gắn nguồn "theo hai trang tin". "Chưa được xác nhận" dựa trên "reportedly" của N1 (đúng nghĩa; không trang T nào nói đã có xác nhận). |
| 8 | Hẹn gặp lại các bạn nhé. | K | Không nêu dữ kiện. |

## Kiểm từng lỗi của vòng 1 (mã 0ff8ad2a12)

| Lỗi vòng 1 | Kết quả | Ghi chú |
|---|---|---|
| Câu 5: thiếu "ở đâu", "nhích" nói thấp hơn số, "giá bán thật" là cách gọi của người viết | ĐÃ SỬA phần chính | Bỏ "nhích" và "giá bán thật", có "ở nhiều thị trường", "giá card đang bán" khớp phương pháp (giá thấp nhất còn hàng). Còn một lỗi nhẹ: phạm vi "mọi hãng" chỉ có chữ "nói chung" (bảng dưới). |
| Câu 7: khẳng định nhận định thành sự thật, chưa trả lời câu hỏi mở | ĐÃ SỬA phần chính | Đã gắn "theo hai trang tin"; research.md đã có đủ câu mạnh của N1 và N2 cho câu 7 (tôi kiểm đúng nguyên văn). Còn nhẹ: kết chưa nhắc lại đáp án của `hook_q` (xem bảng). |
| Câu 6: hai dự báo "đầu năm sau" ngược chiều đứng sát nhau, nối bằng "Cũng", bỏ vế rào | ĐÃ SỬA phần chính | Bỏ "Cũng", báo đổi phạm vi bằng "Riêng ... nói chung", vế rào dời sang câu 7. Chưa gọn: "Riêng" và "nói chung" nghe chọi nhau (bảng dưới). |
| Câu 4: "do" thiếu chủ ngữ, "đỉnh" cụt | ĐÃ SỬA MỘT PHẦN | Có "Lý do ... là", "mức cao nhất". Nhưng "Lý do" vẫn không nói là lý do của đợt nào: lỗ hổng cũ đổi cách nói (nhẹ, bảng dưới). |
| Câu 3: "đợt dự kiến" thiếu mốc, "mạnh hơn" thiếu chủ ngữ | ĐÃ SỬA | "mức tăng có thể mạnh hơn đợt vừa hoãn": có chủ ngữ và mốc (đợt tháng 12 đã nói ở câu 2). |
| Câu 2, 3, 4: tên nguồn nghe xa lạ, nói nhiều lần | KHÔNG SỬA (vòng 1 chỉ ghi tùy chọn) | Vẫn "PC Gamer" 3 lần, "NoobFeed" 2 lần. Chấp nhận: điều kiện của chủ yêu cầu gắn nguồn mỗi nhận định. |
| Tiêu đề lệch (AMD hoãn, không "được cho là") | KHÔNG ĐỔI, đúng chốt của chủ | Xem mục "Tiêu đề lệch nội dung". Lời đọc đã chữa tối đa; mô tả title.txt vẫn mâu thuẫn một câu (bảng dưới). |

## Cả bài
1. Câu hỏi của người xem: câu 1 "giá card đồ họa Radeon có còn tăng nữa không?", khớp `hook_q`. Câu 2 và 3 trả lời liền (được cho là hoãn; nhưng vẫn được cho là tăng đầu năm sau). Kỹ thuật 1 đạt.
2. Bất ngờ ở câu: câu 3, "Nhưng hoãn chưa phải hết tăng" (kỹ thuật 6, cãi ý quen "hoãn là đỡ"), có nguồn T. Bắt đầu khoảng giây 10,6 và hết khoảng giây 12,6.
3. Đặc thù: tên nguồn, Radeon, GDDR6, 6%, 50%, "tháng ba". Thay Radeon bằng đề tài khác thì bài không đọc được. Đạt. Thiếu góc Việt Nam: người xem Việt không biết chuyện này có tới họ không; người viết cố ý không nói vì nguồn không có. Chấp nhận (không bù được bằng nguồn T).
4. Hình ảnh so sánh: không có; bài là tin giải thích, không bắt buộc đủ tám kỹ thuật.
5. Một mạch: hoãn (2) → vẫn tăng, có thể mạnh hơn (3) → lý do chip nhớ (4) → giá thật đã tăng (5) → dự báo dịu bớt của nguồn khác (6) → tóm lại (7) → chào (8). Mỗi câu đẩy thêm một bước. Câu bỏ được nếu phải cắt: câu 6 là câu dễ bỏ nhất về mạch, nhưng là nửa còn lại của dự báo nên giữ; không có câu thừa.
6. Kết: `chot` + lời chào kết chuẩn đúng `conf(ket='chot')`; không hỏi mở, không xin tương tác, không khuyên mua hay chờ. Mang đi được: tin chưa xác nhận, chip nhớ vẫn đẩy giá lên (khá phẳng, nhẹ; bảng dưới).
7. Tiêu đề khớp nội dung: nửa sau ("đợt tăng năm 2027 có thể mạnh hơn") khớp câu 3; nửa đầu ("AMD hoãn", không "được cho là") lệch với lời đọc và với nguồn T. Chủ đã chốt: xem mục "Tiêu đề lệch nội dung", để chủ quyết, không tính vào lỗi của bảng "Từng câu".

Kỹ thuật dùng: 1 (câu 1), 6 (câu 3), 5 một phần (6% và 50% của NoobFeed, chưa gắn việc người xem làm), 8 (câu 7). Có 1, có 6, có kết `chot`: đủ mức tối thiểu. Kỹ thuật 2, 3, 4 mỏng (không có "bạn đã thấy giá card đắt lên", không ẩn dụ).

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, giá card đồ họa Radeon có còn tăng nữa không?": một ý, 13 từ. Đọc mất khoảng 4 giây (70 ký tự gửi giọng cả dấu ngắt; khoảng 1,4 giây đầu là lời chào, "giá card đồ họa Radeon" xong khoảng giây 2,5, "có còn tăng nữa không" xong khoảng giây 4). Chủ đề đã rõ trước giây 3, phần hỏi nốt sau giây 3; chữ lớn trên hình bù cho 1,4 giây chào (lời chào là luật bắt buộc của chủ).
2. Chữ trên hình: "Radeon tăng giá?" (3 chữ) từ khung 0 suốt 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu video hỏi giá Radeon có tăng không. Đạt. Các beat sau đều tối đa 4 tiếng.
3. Hình 0,1s / 1,5s / 3s: g_card0 (bàn tay cầm card đen trơn, đèn bàn ấm, đèn dây Giáng sinh mờ phía sau, camera tiến vào; dùng khoảng 0 đến 0,9 giây) / g_card1 (cùng card xoay, quạt rồi mặt lưng hiện ra; bắt đầu khoảng 0,9 giây) / giây 3: g_card2 (camera trôi sang phải; bắt đầu khoảng 2,5 đến 3 giây). **Chỉ đọc script.py và tai-nguyen.json, chưa xem hình thật** (clip chưa tạo). Rủi ro khi có clip: prompt tả bàn gỗ tối trong phòng mờ và card đen mờ; vật đen trên nền tối có thể ra khung tối dù prompt đòi "bright from the first frame" (hai bài thấp nhất của trang mở bằng khung tối đứng yên). Nối clip: 0 đến 1,2 / 1,2 đến 3,1 / 3,1 đến 5,0 liền nhau, không chồng.
4. Nghe và nhìn cùng một ý: có. Câu 1 hỏi về card đồ họa, hình 0 đến 3 giây là một card đồ họa đang chuyển động; chữ "Radeon" nằm ở chữ lớn, không ở hình (hình không logo).
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, giá card đồ họa Radeon có còn tăng nữa không?" Lời chào ngắn, gộp trong cùng câu, ngắt 0,2 giây. Đạt.

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng từng câu của `show`: cả 8 câu (6 câu thân bài, câu tóm lại, câu chào). Không câu nào phải nhìn hình mới hiểu. Đã soát từ chỉ trỏ ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này", "đó", "này"): lời đọc không có; chỉ còn "tháng này", "năm nay" (mốc thời gian, đúng hết 31/12). Nghe riêng có ba chỗ chưa rõ hẳn (đều nhẹ, ghi ở bảng): câu 4 "Lý do" (của đợt nào), câu 5 "giá nói chung" (của những hãng nào), câu 6 "Riêng ... nói chung" (chữ chọi nhau). Không chỗ nào dẫn tới hiểu sai ý chính.

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026, nay 25/12/2026 là 9 ngày, chưa quá 14 ngày)
1. Mở đầu giống bài: cùng kiểu "vật cầm trên tay ở 0,1 giây và chữ lớn từ khung 0" với "Gõ hai cái vào lưng iPhone" (tay thật cầm iPhone, 44% qua 3 giây, TB xem 9 giây) và "Quên bật chế độ máy bay" (ảnh thật, tiêu đề lớn có sẵn từ khung đầu, 39%, 55 giây). Khác: hình AI, và đề tài linh kiện máy tính (trang chưa có reel nào loại này, chưa có số). Nguy cơ gần "Bộ nhớ" (20%) và "Camera" (36%) nếu clip ra khung tối. Cỡ mẫu mỗi reel 200 đến 400 lượt, chỉ nói xu hướng.
2. Độ dài: lời gửi giọng 887 ký tự (716 + 171, sau `phat_am.json`, tính cả 15 dấu ngắt; tôi tính lại bằng chính hàm của engine, khớp số của người viết). Tốc độ đo lại trên giọng thật của reel IP68: 637 ký tự trong 37,51 giây (16,98) và 154 ký tự trong 9,22 giây (16,70), chung 16,93 ký tự mỗi giây; thẻ cuối thêm khoảng 2,4 giây. Ước **54,6 giây** (17,0), 54,8 giây (16,93); nếu dùng mức chậm nhất 16,70 thì 55,5 giây. Số này hơi thừa vì bản này có nhiều dấu ngắt hơn IP68 (15 dấu, 105 ký tự dấu ngắt chỉ chiếm 3,1 giây thật; IP68 là 10 dấu): hiệu chỉnh theo ký tự thật ra khoảng **53,8 giây**. `check.py` ước 55 giây (174 từ). **Quyết: chấp nhận được, không yêu cầu cắt.** Lý do: dưới 60 giây của bộ B, sát trần 55 của người duyệt đề tài nhưng sai số ± 1 giây; lệch khoảng giải thích 35 đến 45 giây vì tin cần hai nguồn và hai dự báo (chủ quyết nếu muốn ngắn hơn nữa). Không còn chỗ thừa: mọi chỗ thêm chữ phải kèm cắt tương ứng (các gợi ý ở bảng dưới đã cân bằng từng cặp). Nếu giọng thật đo ra trên 56 giây thì cắt theo thứ tự: (a) "trong" ở câu 2, "sẽ" ở câu 3, "thêm" ở câu 5 (mỗi từ khoảng 0,2 giây); (b) nếu vẫn dư, rút câu 6 còn "NoobFeed cho là đầu năm sau giá có thể dịu bớt." (bỏ "Riêng giá card nói chung", khoảng 1 giây), đổi lại phải ghi phạm vi bằng thẻ chữ có sẵn "Giá card đồ họa nói chung". Không cắt câu 3 (câu bất ngờ) và không cắt hai con số của câu 5 (chủ chốt giữ).
3. Chỗ bất ngờ ở khoảng giây: "Nhưng hoãn chưa phải hết tăng" bắt đầu khoảng giây 10,6 và hết khoảng giây 12,6; "có thể mạnh hơn" khoảng giây 17 đến 18. Rơi vào khoảng 8 đến 12 giây của bộ B (sớm hơn vòng 1 vài phần mười giây nhờ cắt chữ ở câu 2). Không được thêm chữ vào câu 1 và 2.
4. Kết hợp dạng: tin có giải thích, kết `chot`, không xin chia sẻ hay bình luận, không khuyên mua hay chờ. Dạng "tin ảnh hưởng túi tiền" là dạng được chia sẻ nhiều nhất theo trợ lý Meta (bộ B, gợi ý, trang chưa có số).
5. Số đã cũ chưa: số liệu trang đọc 16/12/2026, 9 ngày, chưa cũ. **Hạn dùng của chính video:** "tháng này", "cả năm nay", "đầu năm sau" chỉ đúng đến hết 31/12/2026; đăng từ 1/1/2027 thì sai. Còn lại 6 ngày cho giọng, clip, dựng, kiểm: phải đăng trước 1/1/2027.

## Từng câu (nặng đến nhẹ)
Không còn lỗi nặng (sai nguồn, nói quá độ chắc, phải nhìn hình mới hiểu, trượt 3 giây đầu). Các lỗi dưới đây đều nhẹ, **không chặn**. Chúng sửa bằng cách cân bằng chữ (không làm dài thêm), nhưng sửa bất kỳ chữ nào trong `say` là đổi mã và phải duyệt lại: nên gom một lần, hoặc bỏ qua.

| Câu | Lỗi | Sửa |
|---|---|---|
| 6 | Nhẹ đến vừa. "Riêng giá card nói chung": "Riêng" là thu hẹp, "nói chung" là mở rộng, nghe tự chọi. Đứng sát câu 3 (đầu năm sau tăng, mạnh hơn) mà chỉ có hai chữ "nói chung" báo là phạm vi khác; vế lý do "mùa mua sắm" đã bị cắt nên dự báo "dịu bớt" đứng trơ. Người nghe có thể hiểu thành "Radeon tăng còn các card khác giảm". Không sai nguồn. | "Về giá card nói chung, NoobFeed cho là đầu năm sau có thể dịu bớt." (đổi "Riêng" thành "Về", cùng độ dài). |
| 5 | Nhẹ đến vừa. Phạm vi của 6% và 50% chỉ có hai chữ "giá nói chung", sau ba lần nói "Radeon" trong 10 giây đầu: người nghe dễ gán hai số cho Radeon. N2 đo NVIDIA, AMD, Intel gộp, 10 thị trường, giá thấp nhất còn hàng (số Radeon riêng của N2 khác: +25% trong ba tháng). Điều kiện 9 (không nói riêng AMD) vẫn giữ; đây chỉ là rõ hơn. | Đổi "giá nói chung" thành "giá card mọi hãng" (+1 âm tiết), bù bằng bỏ "trong" ở câu 2 ("dự kiến tháng mười hai"). Thẻ chữ v_gia đã ghi "Giá card đồ họa nói chung", giữ. |
| 4 | Nhẹ. "Lý do" không nói của đợt nào: lỗ hổng "do thiếu chủ ngữ" của vòng 1 chỉ đổi cách nói. Đúng nguồn (lý do gắn đợt tăng đầu năm sau, nhờ đứng liền sau câu 3) nhưng người chỉ nghe phải tự suy; câu 3 kết bằng chữ "hoãn" nên có thể nghe như lý do của việc hoãn. | "Lý do tăng, theo PC Gamer, là giá chip nhớ GDDR sáu đang tăng lại, gần mức cao nhất hồi tháng ba." (+1 âm tiết), bù bằng bỏ "sẽ" ở câu 3 ("vẫn được cho là tăng"). |
| 7 | Nhẹ. Kết chưa nhắc lại đáp án của câu hỏi mở đầu (đầu năm sau có thể tăng): người nghe mang đi "chưa xác nhận, chip nhớ vẫn đẩy giá". Chấp nhận được, là kết `chot` thật thà; không bắt buộc sửa. Nếu muốn, đổi cùng độ dài: "Tóm lại: tin hoãn tăng giá Radeon chưa được xác nhận, còn theo hai trang tin, giá chip nhớ vẫn đẩy giá card lên." thành bản có "đầu năm sau" thì phải cắt "còn theo hai trang tin" (mất phần gắn nguồn đã sửa ở vòng 1): không nên. | Giữ nguyên. |
| 2, 3, 4, 5, 6 | Nhẹ (như vòng 1). Tên nguồn nói 5 lần, "được cho là" nhiều lần, người xem trên 35 tuổi chưa biết "PC Gamer", "NoobFeed". Là điều kiện của chủ nên không phải lỗi. | Giữ; chủ quyết nếu muốn gọn. |
| title.txt dòng 3 | Nhẹ (title.txt không nằm trong mã). (1) "các nguồn chưa thống nhất ai hoãn" dựa một phần vào nguồn mức D (Wccftech 16/12: AMD hoãn); chỉ N1 là T, và N1 tự chỉ nói "it seems ... led by the AIBs ... at least that's how it reads in the couple of machine translations". (2) "nguồn khác cho rằng giá có thể dịu bớt" thiếu phạm vi "card nói chung", nghe như hai nguồn cãi nhau về cùng một giá. (3) Nằm ngay dưới dòng 1 "AMD hoãn": hai dòng tự mâu thuẫn. | "... chưa được xác nhận, và chưa rõ bên nào hoãn." và "nguồn khác cho rằng giá card nói chung có thể dịu bớt." (đo lại độ dài bằng check.py, hiện 375 ký tự, trần 380). |
| Hình, câu 6 | Nhẹ, thuộc bước duyệt kế hoạch hình, chưa chặn. Điều kiện 18 của người duyệt đề tài đòi hai thẻ có mũi tên lên và xuống; kế hoạch vẫn là một thẻ chữ hai dòng (v_giam) trên cảnh chip. | Quyết ở `doi-chieu-truoc.md`; không ảnh hưởng kịch bản. |

## Điều kiện 11 đến 22 của người duyệt đề tài
| Đk | Kết quả | Ghi chú |
|---|---|---|
| 11 | CHƯA ĐẠT MỘT NỬA (chủ quyết) | Đạt: lời đọc, thẻ chữ, mô tả title.txt không có "AMD hoãn", "hãng đối tác hoãn", "hủy", "AMD xác nhận". Chưa đạt: dòng 1 title.txt và `title=` vẫn "AMD hoãn ...", do chủ chốt. |
| 12 | ĐẠT | Câu 3 "vẫn được cho là sẽ tăng", "PC Gamer nhận định mức tăng có thể mạnh hơn đợt vừa hoãn"; "card Radeon" thống nhất; không con số cho "mạnh hơn". |
| 13 | ĐẠT về chữ | Câu 5 nối câu 2 ("Còn giá card đang bán vẫn tăng"), bỏ "Ngoài thị trường"; câu 6 đúng đối tượng "card nói chung", đúng độ chắc "có thể", không nói riêng AMD, không nói Việt Nam. Còn nhẹ ở bảng (câu 5, 6). |
| 14 | ĐẠT | `head` các beat trong script.py và mọi `tham_so` mục `phu` không có "PC Gamer", "NoobFeed", "ChannelGate" (chỉ có trong `ghi_chu` nội bộ). |
| 15 | ĐẠT | Độ dài khoảng 53,8 đến 54,8 giây (dưới trần 55, xem mục "So với số liệu"); chỗ bất ngờ bắt đầu giây 10,6; bỏ "dịp cuối năm này" và "ChannelGate". |
| 16 | ĐẠT | "PC Gamer cho là", "card Radeon", không "dùng hoàn toàn", nói giá chip nhớ chứ không giá card, không "50 lên 60 đô". |
| 17 | Chưa kiểm được (kế hoạch đạt) | Khung 0 sáng, chuyển động, chữ lớn 3 chữ nằm trong kế hoạch; chưa có clip. Phải ghi khung 0,1s / 1,5s / 3s sau khi có clip. |
| 18 | ĐẠT trên kế hoạch, một chỗ lệch | Mỗi câu có cảnh AI; v_gia vẽ thanh tỉ lệ 0,12 và 1,0 khớp 6:50. Lệch câu 6 như bảng trên. |
| 19 | Nội dung ĐẠT, VIỆC KIỂM CHƯA LÀM | Mục 4 de-tai.md đã ghi MemoryZone 16/12 và việc chưa kiểm video. Tôi cũng không kiểm được. Ai có máy vào được Facebook, YouTube, TikTok phải làm trước khi gen giọng. |
| 20, 21 | Không áp dụng (khuyến nghị) | Chấp nhận việc không làm. |
| 22 | ĐẠT | Dòng in đậm "**Điều kiện hình (...)**" có trong de-tai.md; check.py ra điều kiện 14, 17, 18, 1, 2, 3, 4, 5 để chép vào `doi-chieu-truoc.md`. |

## Tiêu đề lệch nội dung
Tiêu đề chủ chốt (script.py `title=` và dòng 1 `title.txt`): "AMD hoãn tăng giá card đồ họa dịp cuối năm, nhưng đợt tăng năm 2027 có thể mạnh hơn". Chủ đã chốt giữ nguyên; tôi chỉ đo mức lệch để chủ quyết, không đòi đổi.

| Phần tiêu đề | Video nói gì | Nguồn T nói gì | Mức lệch |
|---|---|---|---|
| "**AMD** hoãn" | Không câu nào nói AMD. Câu 2 nói bị động ("được cho là hoãn"), câu 7 nói "tin hoãn ... chưa được xác nhận". Video không xác nhận và cũng không cải chính chủ thể; người xem đọc tiêu đề rồi nghe câu 2 sẽ mặc định AMD là bên hoãn. | N1: "it seems this price increase was being led by the add-in board manufacturers (AIBs) themselves" (theo bản dịch máy); tiêu đề trang N1 nói "AMD GPU price hike ... cancelled" (tăng giá card AMD, không nói AMD hoãn). Ý "AMD hoãn" chỉ có ở bài mức D (Wccftech 16/12, MemoryZone 16/12). FPS Review 21/12 (D) nói đối tác làm card. | **Nặng về nguồn:** khẳng định chủ thể mà nguồn T không nói. **Vừa về video:** lời đọc không mâu thuẫn tiêu đề nhưng cũng không cứu được chủ thể. |
| Không có "được cho là" | Câu 2, 3 có "được cho là", "nhận định", câu 7 có "chưa được xác nhận"; tiêu đề nói như sự thật. | N1 mở bằng "reportedly", qua "a translated post from ChannelGate". | **Vừa:** người xem bấm vì tiêu đề chắc chắn, rồi nghe một tin chưa xác nhận. Mô tả title.txt dòng 3 chữa được một nửa nhưng nằm cạnh tiêu đề mâu thuẫn. |
| "dịp cuối năm" | Câu 2 "trong tháng mười hai" | N1 "proposed December Radeon graphics card price increase" | Khớp (hơi rộng). |
| "đợt tăng năm 2027 có thể mạnh hơn" | Câu 3 "đầu năm sau ... có thể mạnh hơn đợt vừa hoãn" | N1 "might well be even more significant than was being proposed in December" | Khớp nghĩa và độ chắc ("có thể"). Hơi rộng: "năm 2027" cả năm, nguồn nói "new year", "January". Tiêu đề không nói đây là nhận định của một nguồn trong khi câu 6 thêm nguồn thứ hai nói giá chung có thể dịu. |
| "card đồ họa" | "card Radeon" cho tin hoãn, "card đồ họa nói chung" cho 6% và 50% | | Chấp nhận. |

Tổng: lệch ở mức **vừa đến nặng**, tập trung ở chủ thể "AMD" và độ chắc; nửa sau tiêu đề khớp. Video đã làm đủ phần chữa nằm trong lời đọc. Nếu chủ giữ nguyên: rủi ro là người xem hiểu "AMD đã xác nhận hoãn", và bài đăng có hai dòng mâu thuẫn (tiêu đề "AMD hoãn", mô tả "chưa rõ ai hoãn"). Nếu chủ muốn giảm rủi ro mà ít đổi nhất: phương án C trong `tieu-de-de-xuat.md` (đổi "AMD hoãn" thành "được cho là hoãn") hoặc ít nhất sửa mô tả title.txt như bảng "Từng câu". Chủ quyết; kết luận bên dưới không phụ thuộc quyết định này (tiêu đề không nằm trong mã kịch bản).

## Không kiểm được
- Không nghe được giọng. Từ điển phát âm (`phat_am.json`: PC = "pi xi", Gamer = "ghêm mơ", NoobFeed = "núp phít", Radeon = "ra đi ôn", GDDR = "gi đi đi a") ghi sẵn "CHƯA nghe thử bằng 11max". Phải nghe ở lần thu đầu; thời lượng thật cũng chỉ biết sau khi thu (ước 53,8 đến 55,5 giây).
- Chưa có clip: không xem được khung 0,1s / 1,5s / 3s, độ sáng khung đầu, thẻ chữ có phủ quá nửa khung không, chữ lạ do AI vẽ, logo ngôi sao Gemini, chỗ nối và khe giữa các đoạn (check.py báo 0 lưu ý; tôi đọc `tu`/`den` trong tai-nguyen.json: các đoạn cùng clip liền nhau, nền của thẻ chữ tính theo `cham` không chồng).
- Video tiếng Việt cùng đề tài trên Facebook, YouTube, TikTok: không tra được (WebSearch chỉ ra bài tiếng Anh; không có video hay bài Việt nào hiện ra). "Mình khác ở" (mục 4 de-tai.md) vẫn là lập luận. Điều kiện 19 vẫn mở.
- Bài gốc ChannelGate (Weixin, X), bài X của harukaze5719, DDRWatcher: không mở. Vì vậy không biết đợt tăng giá dự kiến áp dụng ở thị trường nào, có tới Việt Nam không, và "chưa được xác nhận" chỉ dựa trên chữ "reportedly" của N1.
- Wccftech 16/12 và 20/12, MemoryZone, PC Guide, Digital Citizen, TweakTown, Club386: không mở hoặc chỉ đọc tiêu đề và tóm tắt; không dùng làm căn cứ. FPS Review 21/12 đã mở nhưng chỉ làm đối chiếu (mức D).
- Số liệu trang (bộ A, B) là số cũ 9 ngày, cỡ mẫu nhỏ, trang chưa có reel nào về linh kiện máy tính nên không có số để so loại đề tài này.

Kết luận: ĐẠT

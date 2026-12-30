# Duyệt kịch bản: whatsapp-hau-luong-tu (Tin nhắn đã mã hóa, sao WhatsApp còn đổi sang mã hóa chống máy tính lượng tử), VÒNG 1

Mã kịch bản: 7f90d58d48
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 30/12/2026, vòng 1. Không viết đề tài, kịch bản hay kế hoạch hình của reel này. Đã đọc toàn bộ `de-tai.md` (11 điều kiện), `research.md`, `script.py`, `kich-ban.md`, `title.txt`, `tieu-de-de-xuat.md`, `tai-nguyen.json`, `giao-may.md`, kết quả `check.py` (mã 7f90d58d48: 133 từ, ước ~42 giây; 0 HỎNG về kịch bản; 6 HỎNG còn lại đều thuộc loại bình thường ở bước này: kế hoạch hình chờ duyệt, clip và ảnh chưa tải, bảng ảnh chưa ghép).

Nguồn T tự mở lại ngày 30/12/2026 bằng công cụ tải trang (không dựa vào ghi chú người viết):
- N1 Engineering at Meta, "Accelerating Meta's Migration to Post-Quantum Cryptography", "Posted December 21, 2026", Rafael Misoczki, Forrest Mertens. Thấy đúng chữ: "We've also begun rolling out hybrid post-quantum protection in WhatsApp's end-to-end encryption", "starting with one-to-one messages on mobile and web, with more surfaces and platforms to follow in the first half of 2027"; "an attacker can collect encrypted traffic today and try to decrypt it later, in an attack known as a store now, decrypt later (SNDL) attack"; "That exposure cannot be undone simply by upgrading the system after the data has been recorded."; "It's suspected that, someday, a sufficiently capable quantum computer will be able to break the classical public-key algorithms ..."; "A reviewed hybrid combines classical and post-quantum algorithms"; "complete our planned mitigations by the end of 2027, focusing on critical systems and products immediately". Bài **không** ghi bật mặc định hay không, **không** nhắc Messenger, nhóm chat, cuộc gọi, iPhone; **không** dùng chữ "bài toán khó" (chữ đó chỉ có ở N2). Chú ý: Meta viết "encrypted traffic", không dùng hình ảnh lá thư.
- N2 NIST, "NIST Releases First 3 Finalized Post-Quantum Encryption Standards", "August 13, 2024". Thấy đúng chữ: "Encryption tools rely on complex math problems that conventional computers find difficult or impossible to solve."; "A sufficiently capable quantum computer, though, would be able to sift through a vast number of potential solutions"; chuẩn mới "based on different math problems that would stymie both conventional and quantum computers"; có câu "could appear within a decade" (lời đọc đúng là không dùng). NIST không nói đến kiểu "ghi trước, mở sau".
- Commons (`File:Dilution Fridge with Quantum Processors Enclosed 008 8K.png`, `File:IBM Quantum System One.jpg`): **không mở được** từ máy mây (trang báo không tìm thấy, proxy chặn commons.wikimedia.org). Chỉ đọc được bản chép metadata trong `chip/assets/credits.json` (xem mục hình ở `doi-chieu-truoc.md`).

## Kiểm điều kiện của `de-tai.md` (phần lời đọc)
1. Nguồn chính Meta 21/12/2026: ĐẠT. `research.md` N1 mức T; không còn câu "chưa có thông báo chính thức".
2. Câu 1 hỏi về tin nhắn mã hóa nói chung, không nói Zalo, Messenger: ĐẠT.
3. Phạm vi: ĐẠT. Câu 6 "trước hết cho chat riêng trên điện thoại và web" đúng N1; không "chỉ iPhone", không nhóm chat, cuộc gọi, không "không cần bật gì".
4. Câu bất ngờ ở câu 3, không năm máy lượng tử: ĐẠT. Câu 1 và 2 cộng 26 từ, câu 3 bắt đầu khoảng giây 8; lời đọc không có năm.
5. Không dọa, không "hacker", không bảo người xem làm gì, một ẩn dụ: ĐẠT một phần. Không có chữ "hacker", ẩn dụ lá thư khóa kín xuyên bài. **Nhưng câu 7 "Nên nhớ: đổi khóa hôm nay ..." nghe như lời bảo người xem tự đổi khóa** (xem bảng "Từng câu").
6. Không iMessage PQ3, Signal: ĐẠT.
7 đến 11 (hình): duyệt ở `doi-chieu-truoc.md`.

Phạm vi `video-ngan` mục 1 (không cảnh báo hacker, không mẹo bảo mật chung): ĐẠT về mạch bài: kể cơ chế mã hóa, máy tính lượng tử và khóa lai, là công nghệ tương lai. Chỗ duy nhất trượt sang giọng "mẹo bảo mật" là câu kết (lỗi 1).

## Cả bài
1. Câu hỏi của người xem: rõ ở câu 1, khớp `hook_q` ("Tin nhắn đã mã hóa rồi, sao còn phải mã hóa chống máy tính lượng tử?").
2. Bất ngờ ở câu: câu 3 "thư khóa kín vẫn có thể bị chép hôm nay, cất đi, chờ ngày mở được" (kỹ thuật 6, cãi ý "đã mã hóa là an toàn mãi"); lý do bất ngờ thứ hai ở câu 5 "nâng cấp sau không gỡ lại được" (kỹ thuật 7).
3. Đặc thù: có. WhatsApp, Meta, khóa lai giữ khóa cũ gắn thêm khóa mới, chat riêng trên điện thoại và web, kiểu "ghi trước, mở sau". Thay đề tài khác thì bài không đọc được.
4. Hình ảnh so sánh: một ẩn dụ xuyên bài, lá thư khóa kín bằng ổ khóa (câu 2 đến 7); khóa lai là ổ khóa thứ hai. Câu 4 trộn ẩn dụ với nghĩa đen ("Ổ khóa là bài toán"): chấp nhận được, có gợi ý câu chữ bên dưới.
5. Một mạch (câu bỏ được): hỏi (1) → so sánh lá thư (2) → bị chép, chờ ngày mở (3) → vì sao mở được: máy lượng tử giải bài toán (4) → chép rồi thì nâng cấp sau là muộn (5) → WhatsApp gắn thêm khóa, phạm vi (6) → kết (7) → chào (8). Không câu bỏ được.
6. Kết: `ket='chot'` đúng kiểu, có lời chào "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận. **Nhưng câu chốt thiếu chủ thể và nghe như mệnh lệnh cho người xem** (lỗi 1).
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "WhatsApp bắt đầu gắn thêm khóa chống máy tính lượng tử cho tin nhắn chat riêng" (78 ký tự, `kiem_tieu_de.py` không HỎNG): đúng sự thật (N1 "begun rolling out", "one-to-one messages"), có "bắt đầu", không nói quá, không lộ sẵn câu bất ngờ, khớp câu 1 và 6. Thân mô tả khớp câu 3, 5, 6; dòng cuối thân mô tả "Đổi khóa hôm nay để tin nhắn hôm nay không bị mở mai sau." mắc cùng lỗi câu 7, sửa theo câu 7.

Tám kỹ thuật: 1 (câu 1), 3 (lá thư khóa kín), 6 (câu 3), 7 (câu 5), 8 (câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: "tin nhắn đã mã hóa rồi, sao WhatsApp còn phải chống máy tính lượng tử", một ý, không liệt kê. 18 từ, đọc khoảng 5,5 giây (`check.py` LƯU Ý trên 16 từ, không chặn).
2. Chữ trên hình: "Đã mã hóa rồi?" (bốn chữ), từ khung 0 suốt 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu video hỏi về tin nhắn đã mã hóa. Lúc 1,5 đến 3 giây có thêm viên chữ nhỏ "đã mã hóa đầu cuối" của cảnh s_khoa: hai lớp chữ cùng nghĩa, chấp nhận.
3. Hình 0,1s / 1,5s / 3s: hai ngón cái gõ tin trên điện thoại trơn, bong bóng trắng xám (a_go, clip AI) / màn chat vẽ bằng code, ổ khóa bật lên trên bong bóng (s_khoa) / s_khoa rồi ngón cái bấm gửi (a_gui). **Chưa xem hình thật của clip AI**, chỉ đọc `script.py` và prompt; đã dựng thử khung s_khoa ở giây 0,5, 1,5, 2,8 trên máy mây (nền sáng, ổ khóa xanh rõ, không chữ thừa). Rủi ro: prompt cho cận bàn phím trên màn hình ở 0 đến 2 giây, AI hay vẽ chữ cái sai trên phím, đúng khung 0,1 giây (ghi ở `doi-chieu-truoc.md`).
4. Nghe và nhìn cùng một ý: có (tin nhắn đang gõ, ổ khóa trên bong bóng, chữ "Đã mã hóa rồi?"); ảnh máy lượng tử hiện đúng chữ "máy tính lượng tử".
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, tin nhắn đã mã hóa rồi, sao WhatsApp còn phải chống máy tính lượng tử?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu, đặt mình vào người nghe 35 tuổi trở lên không biết gì về mã hóa. Từ chỉ trỏ mơ hồ đã soát ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có.
- Câu 1, 2, 4, 6, 8: hiểu được khi chỉ nghe. "máy tính lượng tử" người nghe chưa biết là gì, nhưng câu 4 nói ngay đó là loại máy giải được bài toán mà máy tính thường bó tay: đủ cho người không chuyên. "chat riêng" hiểu được là tin nhắn hai người.
- Câu 3 "Meta viết: thư khóa kín vẫn có thể bị chép...": người nghe lớn tuổi không chắc Meta liên quan gì tới WhatsApp; và dạng "Meta viết:" làm như Meta dùng chữ "thư khóa kín" (Meta viết "encrypted traffic"). Ghi vào bảng.
- Câu 5 "nên phải đổi khóa ngay": ai đổi? Câu 6 trả lời ngay là WhatsApp, nên tạm hiểu được (gợi ý).
- **Câu 7 HỎNG:** "Nên nhớ: đổi khóa hôm nay để thư hôm nay không bị mở mai sau." Nghe riêng: không có chủ thể, động từ đứng đầu như mệnh lệnh, người nghe hiểu là chính họ phải đổi khóa, rồi không biết đổi ở đâu, bằng cách nào; người lỡ câu 2 cũng không biết "thư" là tin nhắn. Trái điều kiện 5 ("không bảo người xem ... làm gì").

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: gần các bài giữ tốt nhất bộ A: "Gõ hai cái vào lưng iPhone" (tay cầm máy ở 0,1 giây, 44%) và "Quên bật chế độ máy bay" (tiêu đề lớn có từ khung đầu, 39%); khác ở chỗ tay trong clip AI, không phải cảnh quay thật. Không giống các bài thấp (hình vẽ phẳng ở 0,1 giây, người lạ, khung tối đứng yên, câu 1 liệt kê ba thứ); hình vẽ code s_khoa chỉ vào từ giây 1,5.
2. Độ dài: ~42 giây theo số từ, ~37 giây theo khe hình: trong khung 35 đến 45 giây (bộ B). Sửa câu 3 theo đề nghị thêm khoảng 4 từ (~1,3 giây), vẫn trong khung.
3. Bất ngờ ở khoảng giây: câu 3, khoảng giây 8 đến 12, đúng khuyến nghị (bộ B).
4. Kết hợp dạng: giải thích có tin, kết `chot`. Không phải video mẹo, không xin chia sẻ, bình luận. Bộ B: dạng được lưu nhiều nhất là mẹo làm được ngay; reel này không có việc làm ngay nên khó được lưu, đã ghi ở `de-tai.md`.
5. Số đã cũ chưa: **bộ A, B đọc 16/12/2026, hôm nay 30/12/2026 là 14 ngày: đã hết hạn 14 ngày, coi là số cũ.** Không phải lỗi chặn. Nhắc chủ gửi ảnh số liệu mới (48 giờ sau mỗi reel, theo cách ở cuối tệp số liệu) trước reel kế tiếp.

## Giọng
Cột Giọng đủ 8 câu, ghi chú hợp nghĩa (câu 3 hạ giọng kể, không dọa; câu 4 ngắt trước "nhưng"; câu 6 sáng giọng kể tin). Chỗ ngắt trong bảng đều có trong `say` (`<#0.2#>` sau lời chào, sau "Meta viết", trước "nhưng", sau "không gỡ lại được", sau "chống lượng tử", sau "Nên nhớ"; `<#0.3#>` trước câu chào). Không dùng `cam=`: chấp nhận. "WhatsApp", "Meta" chưa có trong `doc/phat_am.json`: phải nghe kỹ lần thu đầu.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 7 | HỎNG khi chỉ nghe, và trái điều kiện 5: "Nên nhớ: đổi khóa hôm nay để thư hôm nay không bị mở mai sau." không có chủ thể, nghe như bảo người xem tự đổi khóa (họ không phải làm gì, cũng không biết làm ở đâu); người lỡ câu 2 không biết "thư" là tin nhắn | Đưa chủ thể vào câu, giữ ý N1, ví dụ: "Nên nhớ: ứng dụng phải đổi khóa từ hôm nay, vì tin nhắn bị chép hôm nay có thể bị mở mai sau." Sửa theo cùng ý: `say`/`show` của `outro`, thẻ `phu[v_chot.mp4]` ("đổi khóa hôm nay" / "để thư hôm nay" / "không bị mở mai sau"), `minh_hoa` v_chot0, v_chot1, dòng cuối thân `title.txt`, `kich-ban.md` câu 7, `research.md` câu 7 |
| 3 | Dạng trích "Meta viết: thư khóa kín vẫn có thể bị chép..." gán hình ảnh "thư khóa kín" cho Meta (N1 viết "collect encrypted traffic today and try to decrypt it later"); người nghe lớn tuổi không biết Meta liên quan gì WhatsApp | Đổi sang lời thuật và nói rõ Meta là ai, ví dụ: "Theo Meta, công ty của WhatsApp, lá thư khóa kín ấy vẫn có thể bị chép hôm nay, cất đi, chờ ngày mở được." Sửa `say`, `show`, `kich-ban.md`, `research.md` câu 3; đo lại giây bắt đầu câu 3 |

Gợi ý không bắt buộc (sửa chữ nào của lời đọc thì mã đổi và phải duyệt lại):
1. Câu 5: "nên phải đổi khóa ngay" thiếu chủ thể; có thể "nên khóa phải đổi ngay từ bây giờ" để không nghe như lời bảo người xem (câu 6 đã nói WhatsApp làm).
2. Câu 4: "Ổ khóa là bài toán máy tính thường bó tay" hơi cụt; dễ nghe hơn: "Ổ khóa ấy thật ra là một bài toán mà máy tính thường bó tay, nhưng máy tính lượng tử đủ mạnh, một ngày nào đó, có thể giải." Dùng thống nhất "máy tính lượng tử" (câu 4 và câu 6 đang nói "máy lượng tử", "chống lượng tử").
3. Câu 1: "sao WhatsApp còn phải chống máy tính lượng tử" nghe như WhatsApp chống lại một cái máy; điều kiện 2 gợi ý "đổi sang kiểu mã hóa chống máy tính lượng tử". Câu đã 18 từ nên chỉ đổi nếu không dài thêm.
4. `title.txt` dòng 1: "tin nhắn chat riêng" lặp nghĩa; "cho tin nhắn riêng giữa hai người" tự nhiên hơn (vẫn đúng N1 "one-to-one messages").
5. Thêm "WhatsApp" = "oát xáp", "Meta" = "mê ta" vào `doc/phat_am.json` trước khi thu (người viết đã đề xuất); hoặc nghe bản thu đầu rồi quyết.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

# Duyệt kịch bản: whatsapp-hau-luong-tu (Tin nhắn đã mã hóa, sao WhatsApp còn mã hóa chống máy tính lượng tử), VÒNG 2

Mã kịch bản: 6357d1ac7a
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 30/12/2026, vòng 2. Không viết đề tài, kịch bản hay kế hoạch hình của reel này, không ghi vòng 1. Đã đọc `duyet.md` vòng 1 (mã 7f90d58d48, SỬA), rồi đọc lại toàn bộ `de-tai.md` (11 điều kiện), `research.md`, `script.py`, `kich-ban.md`, `title.txt`, `tieu-de-de-xuat.md`, `tai-nguyen.json`, `giao-may.md`, kết quả `check.py` (mã 6357d1ac7a: 8 câu, 136 từ đọc, ước ~43 giây; 0 HỎNG về kịch bản; 5 HỎNG còn lại đều thuộc loại bình thường ở bước này: kế hoạch hình chờ duyệt, ảnh và clip chưa tải, nguồn và giấy phép chưa có, bảng ảnh chưa ghép).

Nguồn T tự mở lại ngày 30/12/2026 bằng công cụ tải trang (không dựa vào ghi chú người viết):
- N1 Engineering at Meta, "Accelerating Meta's Migration to Post-Quantum Cryptography", "POSTED ON DECEMBER 21, 2026", Rafael Misoczki, Forrest Mertens. Thấy đúng chữ: "We've also begun rolling out hybrid post-quantum protection in WhatsApp's end-to-end encryption", "starting with one-to-one messages on mobile and web, with more surfaces and platforms to follow in the first half of 2027"; "store now, decrypt later (SNDL) attack"; "That exposure cannot be undone simply by upgrading the system after the data has been recorded."; "It's suspected that, someday, a sufficiently capable quantum computer will be able to break"; "A reviewed hybrid combines classical and post-quantum algorithms so protection can survive"; "focusing on critical systems and products immediately". Bài không ghi bật mặc định, không đưa năm máy lượng tử phá mã ("someday", "a distant quantum milestone"). Bài không viết thẳng "Meta sở hữu WhatsApp" nhưng nói "our apps and our messaging servers on WhatsApp": "Meta, công ty của WhatsApp" là sự thật ai cũng biết, khớp N1, chấp nhận.
- N2 NIST, "NIST Releases First 3 Finalized Post-Quantum Encryption Standards", "August 13, 2024". Thấy đúng chữ: "Encryption tools rely on complex math problems that conventional computers find difficult or impossible to solve."; "A sufficiently capable quantum computer, though, would be able to sift through a vast number of potential solutions ... thereby defeating current encryption"; "could break the current encryption that provides security and privacy for just about everything we do online"; chuẩn mới "based on different math problems that would stymie both conventional and quantum computers".

## Lỗi vòng 1: đã sửa chưa
| Lỗi vòng 1 | Trạng thái vòng 2 |
|---|---|
| Câu 7 HỎNG khi chỉ nghe, trái điều kiện 5 ("Nên nhớ: đổi khóa hôm nay để thư hôm nay không bị mở mai sau.") | ĐÃ SỬA. Nay: "Ứng dụng phải đổi khóa ngay, vì tin nhắn bị chép hôm nay có thể bị mở mai sau." Có chủ thể (ứng dụng), nói "tin nhắn" thay "thư", không còn nghe như bảo người xem làm gì. Ý đúng N1 (chép rồi thì nâng cấp sau không gỡ được; Meta làm "immediately"); "có thể bị mở" giữ độ chắc "try to decrypt it later". Đã sửa theo ở thẻ `phu[v_chot.mp4]`, `minh_hoa` v_chot0, v_chot1, dòng cuối thân `title.txt`, `kich-ban.md` câu 7, `research.md` câu 7. |
| Câu 3 dạng trích "Meta viết:" gán chữ "thư khóa kín" cho Meta; người nghe không biết Meta là ai | ĐÃ SỬA. Nay lời thuật "Theo Meta, công ty của WhatsApp, thư khóa kín vẫn có thể bị chép hôm nay, cất đi, chờ ngày mở được." `research.md` câu 3 ghi rõ là lời thuật, Meta viết "encrypted traffic". |
| Gợi ý 1: câu 5 "nên phải đổi khóa ngay" thiếu chủ thể | ĐÃ SỬA. Bỏ vế đó (trùng câu 7); câu 5 nay "Tin nhắn đã bị chép thì nâng cấp sau không gỡ lại được." |
| Gợi ý 2: câu 4 cụt, thống nhất "máy tính lượng tử" | Một phần: đã thống nhất "máy tính lượng tử" ở câu 1, 4; câu 4 vẫn "Ổ khóa là bài toán máy tính thường bó tay". Đọc to vẫn hiểu. Không chặn. |
| Gợi ý 3: câu 1 nghe như "chống một cái máy" | ĐÃ SỬA: "sao WhatsApp còn mã hóa chống máy tính lượng tử?", vẫn 18 từ. |
| Gợi ý 4: `title.txt` "tin nhắn chat riêng" lặp nghĩa | ĐÃ SỬA: "cho tin nhắn riêng giữa hai người" (88 ký tự, `kiem_tieu_de.py` không HỎNG). |
| Gợi ý 5: phát âm "WhatsApp", "Meta" | ĐÃ CÓ trong `doc/phat_am.json` ("oát xáp", "mê ta"); `kich-ban.md` dòng "Đọc chữ" còn ghi "chưa có" là ghi chú cũ, không ảnh hưởng. |

## Kiểm điều kiện của `de-tai.md` (phần lời đọc)
1. Nguồn chính Meta 21/12/2026: ĐẠT (`research.md` N1 mức T; không còn "chưa có thông báo chính thức").
2. Câu 1 hỏi về tin nhắn mã hóa nói chung, không nói Zalo, Messenger: ĐẠT.
3. Phạm vi: ĐẠT. Câu 6 "trước hết cho chat riêng trên điện thoại và web" đúng N1; không "chỉ iPhone", không nhóm chat, cuộc gọi, không "không cần bật gì".
4. Câu bất ngờ ở câu 3, không năm máy lượng tử: ĐẠT. Ước theo khe (0,4 giây lặng đầu, 0,296 giây một tiếng, ngắt trong `say`): câu 3 bắt đầu khoảng giây 9, vế "thư khóa kín vẫn có thể bị chép" khoảng giây 11. Lời đọc không có năm.
5. Không dọa, không "hacker", không bảo người xem làm gì, một ẩn dụ: ĐẠT. Câu 7 nay có chủ thể "ứng dụng". Một ẩn dụ xuyên bài: lá thư khóa kín, ổ khóa là bài toán, khóa lai là ổ khóa thứ hai.
6. Không iMessage PQ3, Signal: ĐẠT.
7 đến 11 (hình): duyệt ở `doi-chieu-truoc.md`.

Phạm vi `video-ngan` mục 1: ĐẠT. Bài kể cơ chế mã hóa, máy tính lượng tử, khóa lai (công nghệ tương lai), không thành cảnh báo hacker hay mẹo bảo mật; câu kết không còn giọng "mẹo".

## Cả bài
1. Câu hỏi của người xem: rõ ở câu 1, khớp `hook_q` ("Tin nhắn đã mã hóa rồi, sao còn phải mã hóa chống máy tính lượng tử?").
2. Bất ngờ ở câu: câu 3 "thư khóa kín vẫn có thể bị chép hôm nay, cất đi, chờ ngày mở được" (kỹ thuật 6, cãi ý "đã mã hóa là an toàn mãi"); lý do bất ngờ thứ hai ở câu 5 "Tin nhắn đã bị chép thì nâng cấp sau không gỡ lại được" (kỹ thuật 7).
3. Đặc thù: có. WhatsApp, Meta, khóa lai giữ khóa cũ gắn thêm khóa mới, chat riêng trên điện thoại và web, kiểu "ghi trước, mở sau". Thay đề tài khác thì bài không đọc được.
4. Hình ảnh so sánh: một ẩn dụ xuyên bài, lá thư khóa kín (câu 2 đến 6); máy tính lượng tử là ngày "mở được"; khóa lai là ổ khóa thứ hai.
5. Một mạch (câu bỏ được): hỏi (1) → so sánh lá thư (2) → bị chép, chờ ngày mở (3) → vì sao mở được (4) → chép rồi thì nâng cấp sau là muộn (5) → WhatsApp gắn thêm khóa, phạm vi (6) → kết (7) → chào (8). Không câu bỏ được.
6. Kết: `ket='chot'` đúng kiểu; câu 7 là kết luận mang đi, có chủ thể; lời chào "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "WhatsApp bắt đầu gắn thêm khóa chống máy tính lượng tử cho tin nhắn riêng giữa hai người" đúng N1 ("begun rolling out", "one-to-one messages"), không nói quá, không lộ sẵn câu bất ngờ, khớp câu 1 và 6. Thân mô tả khớp câu 3, 5, 6, 7.

Tám kỹ thuật: 1 (câu 1), 3 (lá thư khóa kín), 6 (câu 3), 7 (câu 5), 8 (câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: "tin nhắn đã mã hóa rồi, sao WhatsApp còn mã hóa chống máy tính lượng tử", một ý, không liệt kê. 18 từ, đọc khoảng 5,5 giây kể cả ngắt (`check.py` LƯU Ý trên 16 từ, không chặn).
2. Chữ trên hình: "Đã mã hóa rồi?" (bốn chữ) từ khung 0 suốt câu 1, không trùng y lời đọc; tắt tiếng vẫn hiểu video hỏi về tin nhắn đã mã hóa. Từ khoảng giây 1,7 thêm viên chữ nhỏ "đã mã hóa đầu cuối" của s_khoa (cùng nghĩa, ở y 1150 đến 1240, không đè chữ to, không đè phụ đề: đã dựng thử khung có lớp tối của engine, chữ to và phụ đề).
3. Hình 0,1s / 1,5s / 3s: hai ngón cái gõ tin trên điện thoại trơn, bong bóng trắng xám (a_go, clip AI) / màn chat vẽ bằng code, ổ khóa bật lên trên bong bóng ở khoảng giây 1,7 (s_khoa) / góc thấp bên cạnh, ngón cái bấm gửi (a_gui). **Chưa xem hình thật của clip AI**, chỉ đọc `script.py`, prompt và dựng thử khung code. Rủi ro hình 0,1 giây (ngón cái nằm ở mép dưới khung, phần bị cắt khi bỏ logo Gemini) ghi ở `doi-chieu-truoc.md` lỗi 1: thuộc kế hoạch hình, sửa prompt, không đổi lời đọc.
4. Nghe và nhìn cùng một ý: có (tin nhắn đang gõ, ổ khóa trên bong bóng, chữ "Đã mã hóa rồi?"); hình tủ lạnh pha loãng Commons hiện đúng chữ "máy tính lượng tử".
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, tin nhắn đã mã hóa, sao WhatsApp còn mã hóa chống máy tính lượng tử?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu như người nghe 35 tuổi trở lên không biết gì về mã hóa. Từ chỉ trỏ mơ hồ đã soát ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có. Không câu nào phải nhìn hình mới hiểu.
- Câu 1: hiểu được; "máy tính lượng tử" chưa giải thích nhưng câu 4 nói ngay nó giải được bài toán máy thường bó tay.
- Câu 2: so sánh rõ.
- Câu 3: "Theo Meta, công ty của WhatsApp" nói rõ Meta là ai; "thư khóa kín" nối câu 2; vế bị động "bị chép" không nêu ai chép, đúng điều kiện 5.
- Câu 4: "Ổ khóa là bài toán máy tính thường bó tay" hơi gọn nhưng nghe hiểu (ổ khóa của lá thư là một bài toán); "một ngày nào đó, có thể giải" giữ độ chắc N1.
- Câu 5: "Tin nhắn đã bị chép thì nâng cấp sau không gỡ lại được": hiểu được nhờ câu 3, 4 liền trước.
- Câu 6: chủ thể WhatsApp, việc làm, phạm vi rõ.
- Câu 7: chủ thể "ứng dụng", lý do có "vì"; nghe riêng vẫn hiểu là app phải đổi khóa, không phải người xem.
- Câu 8: lời chào kết.

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: gần các bài giữ tốt nhất bộ A: "Gõ hai cái vào lưng iPhone" (tay cầm máy ở 0,1 giây, 44%) và "Quên bật chế độ máy bay" (tiêu đề lớn có từ khung đầu, 39%); khác ở chỗ tay trong clip AI, không phải cảnh quay thật. Không giống các bài thấp (hình vẽ phẳng ở 0,1 giây, người lạ, khung tối đứng yên, câu 1 liệt kê ba thứ); hình vẽ code s_khoa chỉ vào từ khoảng giây 1,4.
2. Độ dài: ~43 giây theo số từ (`check.py`), ~44 giây theo khe ước có khoảng lặng: trong khung 35 đến 45 giây (bộ B).
3. Bất ngờ ở khoảng giây: câu 3, khoảng giây 9 đến 15, đúng khuyến nghị giây 8 đến 12 (bộ B) ở phần đầu câu.
4. Kết hợp dạng: giải thích có tin, kết `chot`. Không phải video mẹo, không xin chia sẻ, bình luận. Bộ B: dạng được lưu nhiều nhất là mẹo làm được ngay; reel này không có việc làm ngay nên khó được lưu (đã ghi ở `de-tai.md`, chủ biết).
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, hôm nay 30/12/2026, đúng 14 ngày: coi là cũ. Không chặn. Nhắc chủ gửi ảnh số liệu mới (48 giờ sau mỗi reel, theo cách ở cuối tệp số liệu).

## Giọng
Cột Giọng đủ 8 câu, ghi chú hợp nghĩa (câu 3 hạ giọng kể, không dọa; câu 4 ngắt trước "nhưng"; câu 6 sáng giọng kể tin; câu 7 chậm, chắc). Chỗ ngắt trong bảng đều có trong `say` (`<#0.2#>` sau lời chào, sau "công ty của WhatsApp", trước "nhưng", sau "chống lượng tử"; `<#0.3#>` trước câu chào). Không dùng `cam=`: chấp nhận. "WhatsApp", "Meta" đã có trong `doc/phat_am.json`; vẫn nghe lần thu đầu.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

Không còn lỗi chặn ở lời đọc.

Gợi ý không chặn (sửa chữ nào của lời đọc thì mã kịch bản đổi và phải duyệt lại; không cần làm để tạo clip):
1. Câu 7: "Ứng dụng nhắn tin phải đổi khóa ngay, ..." rõ hơn "Ứng dụng" trơn (thêm hai từ, vẫn trong 45 giây).
2. `script.py` `conf(title=...)` còn "WhatsApp gắn thêm khóa ..." (thiếu "bắt đầu") khác dòng 1 `title.txt`; nên chép cho giống (chỉ thông tin, không vào lời đọc; mã kịch bản chỉ tính từ `say` nên sửa `conf` không đổi mã).
3. `kich-ban.md` dòng "Đọc chữ" còn ghi `phat_am.json` chưa có "WhatsApp", "Meta": đã có, sửa ghi chú cho khỏi lẫn.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

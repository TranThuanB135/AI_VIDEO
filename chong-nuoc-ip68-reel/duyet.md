# Duyệt kịch bản: chong-nuoc-ip68 (Điện thoại chống nước IP68 có mang đi tắm, đi bơi được không), vòng 2

Mã kịch bản: fc88c6a44b
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 22/12/2026, vòng 2 (vòng 1: mã 3742fe0602, kết luận SỬA)

Đã đọc: SKILL duyet-kich-ban, `video-ngan/references/kich-ban-ngan.md`, `so-lieu-trang.md`; de-tai.md (ĐẠT, 10 điều kiện), research.md, script.py, kich-ban.md, title.txt, tieu-de-de-xuat.md, tai-nguyen.json (mục `cau`, `muc`, `phu`). `check.py` (chạy 22/12/2026): ĐẠT 61, LƯU Ý 12, HỎNG 4; cả 4 HỎNG là clip chưa tạo, nguồn + giấy phép ảnh, bảng ảnh, doi-chieu-truoc.md (bình thường ở bước này, không tính). LƯU Ý đáng kể: câu 1 có 16 từ, 7 con số, câu 5 chỉ có hình chung, prompt thẻ v_* chưa ghi photorealistic.

Nguồn T người duyệt tự mở lại ngày 22/12/2026 (WebFetch, bản lưu của công cụ):
- support.apple.com/en-us/HT207043: "rating of IP68 under IEC standard 60529 (maximum depth of 6 meters up to 30 minutes)" cho iPhone 12 đến iPhone 18 Pro Max, Duo; tránh "Swimming or bathing with your iPhone", "pressurized water or high velocity water" (ví dụ tắm vòi sen); "resistance might decrease as a result of normal wear"; "Liquid damage is not covered under warranty, but you might have rights under consumer law"; khi ướt: vải mềm không xơ, quạt "blowing cool air" có thể giúp, không dùng nguồn nhiệt, "Allow at least 5 hours before charging with a Lightning or USB-C cable or connecting an accessory" (sạc không dây không có mốc 5 tiếng). Trang không nhắc nước biển, hồ bơi, nước ngọt; xà phòng chỉ ở câu "lau ngay khi dính".
- samsung.com/uk/support/mobile-devices/galaxy-phone-water-resistance/: "submerging the device in 1.5m of fresh water for 30 minutes", "leaving it still, without any movement"; tránh "salt water, pool water, soapy water" và nước áp lực mạnh; không cắm sạc "until the product is completely dry"; "may be naturally weakened over time"; không nói bảo hành.
- samsung.com/uk/support/mobile-devices/ip-ratings-guide-for-samsung/: số thứ hai đo chống nước 0–8; 8 = "Protected against the effects of continuous immersion in water"; mức nước 6 = "Protected against powerful water jets". Trang gọi là "rating", không gọi là phép thử.

Mọi câu khẳng định trong lời đọc khớp đúng nguồn trên, gán đúng hãng.

## Kiểm các lỗi vòng 1
| Lỗi vòng 1 | Đã sửa chưa |
|---|---|
| Câu 3–4: lý do không thành lý do, "phép thử" không nguồn, thiếu "để yên" | Đã sửa. Câu 3 "Vì số 8 trong IP68 chỉ nói máy chịu được khi ngâm trong nước." (đúng bảng N2, bỏ chữ "phép thử", bỏ vế số 6); câu 4 "Samsung ghi rõ cách thử: ngâm Galaxy trong nước ngọt, sâu 1,5 mét, 30 phút, và để yên, không cử động." (đúng nguyên văn N3). research.md N3 đã có "leaving it still, without any movement". Thẻ v_ip đổi thành "số 8 = ngâm trong nước". |
| Câu 4: "Độ sâu mỗi hãng tự ghi" mơ hồ | Đã bỏ. |
| Câu 5: chữ "cả" gán nhầm danh sách nước cho Apple | Đã bỏ: "…còn Apple dặn tránh nước áp lực như vòi sen." Đúng N1, giữ điều kiện 2. |
| Cả bài dài, 8 con số | Đỡ hơn: còn 7 con số; ước 45 giây (`check.py`, theo số tiếng) đến khoảng 48 giây nếu cộng 10 chỗ ngắt. Xem mục So với số liệu. |
| title.txt: "phép thử", 5 tiếng không ghi Apple, không ghi cắm dây | Đã sửa: "Số 8 trong IP68 nói về ngâm nước", "theo Apple, chờ ít nhất 5 tiếng mới cắm sạc bằng dây". |
| Hình câu 4: phòng thử có tay đeo găng dưới chữ "Samsung" | Sửa theo cách khác cách gợi ý: n_cot giờ là bàn thử chung, không người, không tay, không logo; thẻ ghi "Samsung ghi cách thử", không ghi "phòng thử của Samsung". Chấp nhận: hình minh họa cách thử Samsung mô tả, chữ không gán hãng cho phòng thử (điều kiện 7 giữ). |

## Cả bài
1. Câu hỏi của người xem: rõ ngay câu 1, khớp `hook_q`; câu 2 trả lời liền ("Apple khuyên là không"). Kỹ thuật 1 đạt.
2. Bất ngờ ở câu: câu 2 ("Apple khuyên là không, dù iPhone từ đời 12 chịu được nước sâu 6 mét trong 30 phút"), cãi ý quen bằng chính lời hãng (kỹ thuật 6); câu 4 ("và để yên, không cử động") là lý do người xem không ngờ (kỹ thuật 7), nay nối được: số 8 chỉ nói ngâm, hãng thử khi để yên, còn bơi, tắm thì có cử động và nước áp lực (câu 5).
3. Đặc thù: tên hãng, đời máy, 6 mét / 1,5 mét / 30 phút / 5 tiếng, nước ngọt, để yên, danh sách nước cần tránh; không thay được bằng đề tài khác. Đạt.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài; bài dựa vào đối chiếu "lời hãng vs ý quen". Chấp nhận cho reel 45 giây.
5. Một mạch (câu bỏ được): 1 hỏi → 2 đáp và bất ngờ → 3 lý do (số 8 chỉ là ngâm) → 4 cách thử để yên → 5 những loại nước cần tránh → 6 chống nước giảm dần, không bảo hành → 7 việc làm khi ướt → 8 chào. Mỗi câu đẩy thêm một bước; không câu nào bỏ được mà không mất ý.
6. Kết: câu 7 là việc làm ngay khi máy ướt (đúng `ket='viec'`), "theo Apple" gắn đúng cho 5 tiếng, "cắm sạc" đúng phạm vi cáp; câu 8 "Hẹn gặp lại các bạn nhé." đúng kết chuẩn. Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "iPhone chịu được nước sâu 6 mét trong 30 phút, nhưng hỏng vì nước thì không được bảo hành" khớp câu 2 và câu 6, bảo hành chỉ gán Apple (điều kiện 1). Mô tả khớp lời đọc và nguồn. Đạt. (`tieu-de-de-xuat.md` mục "Chủ dự án chọn" còn trống; không chặn duyệt.)

Điều kiện duyệt đề tài: 1 (bảo hành chỉ Apple) giữ; 2 (danh sách nước của Samsung) giữ; 3 (nước ngọt 1,5 mét, để yên là Samsung) giữ; 4 (không IP69/HONOR) giữ; 5 (5 tiếng là Apple, cắm sạc dây) giữ ở lời đọc và mô tả; 6 (việc làm theo trang Apple, không ngâm gạo, không máy sấy) giữ; 7 (điện thoại trơn, phòng thử chung) giữ; 8 (chữ lớn từ 0,0 giây, cận tay cầm máy cạnh vòi sen, lời chào ở câu 1) giữ; 9, 10 đã làm.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, điện thoại chống nước IP68 có mang đi tắm, đi bơi được không?": một ý, nói rõ video về cái gì. 16 từ (đọc "ai pi sáu tám"), khoảng 5,3 giây kể cả ngắt 0,2 giây; phần câu hỏi trọn vẹn sau giây 3 nhưng chữ lớn trên hình đã nói ý từ khung 0. Chấp nhận.
2. Chữ trên hình: "IP68 đi tắm?" (3 chữ) từ khung 0, giữ 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu. Đạt.
3. Hình 0,1s / 1,5s / 3s: cận tay Nhi cầm điện thoại trơn màn hình sáng cạnh vòi sen đang chảy, có chuyển động (n_tam0, `vat=True`) / vẫn n_tam0, sang n_tam0b (đặt máy lên kệ cạnh vòi sen) ở khoảng 1,6 giây / n_tam0b, sang n_tam1 (Nhi bước vào vòi sen, máy ở tiền cảnh) ở khoảng 3,4 giây. **Chỉ đọc script.py và tai-nguyen.json, chưa xem hình thật** (clip chưa tạo).
4. Nghe và nhìn cùng một ý: có; câu 1 nói "mang đi tắm", hình là điện thoại cạnh vòi sen đang chảy.
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp trong cùng câu hỏi: "Chào các bạn, điện thoại chống nước IP68 có mang đi tắm, đi bơi được không?" Đạt.

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu của `show`. Không câu nào phải nhìn hình mới hiểu: mỗi câu tự nói chủ thể (Apple, Samsung, số 8 trong IP68, máy bị ướt) và việc. Từ chỉ trỏ mơ hồ đã soát ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có. Hai lỗi mơ hồ nghĩa của vòng 1 (câu 3 "ngâm liên tục" nghe như ủng hộ đi bơi; câu 4 "Độ sâu mỗi hãng tự ghi") đã hết.

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026)
1. Mở đầu giống bài: gần nhất là "Giọt nước lên màn hình" (27% qua 3s, TB 6s: tay cầm điện thoại, nước, tiêu đề câu hỏi) và hướng tới "Gõ hai cái vào lưng iPhone" (44% qua 3s: tay cầm điện thoại đúng đề tài ở 0,1 giây), khác ở chỗ hình là AI chứ không phải tay thật. Hình 0,1 giây đúng câu 1, có chuyển động, không người lạ, không khung tối: không trượt mục 3.3.
2. Độ dài: `check.py` ước khoảng 45 giây theo số tiếng; cộng 10 chỗ ngắt (khoảng 2,3 giây) thì khoảng 47–48 giây, nhỉnh hơn khung giải thích 35–45 giây (bộ B), còn xa mức 60 giây. Giữ vì mỗi câu đều mang một ý cần cho mạch (mục Cả bài 5); chủ quyết sau khi có giọng thật. Nếu giọng thật quá 48 giây, câu bớt được nhẹ nhất là vế "khả năng chống nước giảm dần khi dùng" ở câu 6.
3. Bất ngờ ở khoảng giây: "Apple khuyên là không" khoảng giây 5,5–7; "6 mét trong 30 phút" khoảng giây 9–11; "để yên, không cử động" khoảng giây 21–23. Bất ngờ chính rơi đúng khoảng 8–12 giây của bộ B.
4. Kết hợp dạng: giải thích + một việc làm ngay; các bước khi máy ướt có thẻ chữ trên hình (v_5h: "Để khô trước quạt mát", "chờ ít nhất 5 tiếng mới cắm sạc", huy hiệu "theo Apple"). Không xin chia sẻ, bình luận.
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, 6 ngày tuổi, chưa cũ (mốc 14 ngày). Mẫu nhỏ (200–400 lượt mỗi reel), chỉ để thấy xu hướng.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

(Không còn lỗi chặn. Mọi câu khẳng định có dòng mức T trong research.md và khớp nguồn người duyệt tự mở; không câu nào phải nhìn hình mới hiểu.)

Ghi chú không chặn (người viết có thể sửa khi tiện; sửa lời đọc thì phải duyệt lại vì đổi mã):
- Câu 3, chữ "Vì": nối lời khuyên của Apple với nghĩa số 8 là suy luận của người viết (Apple không tự nêu lý do). Suy luận có căn cứ: bảng IP của Samsung ghi chịu tia nước mạnh là mức khác ("6 = Protected against powerful water jets"), số 8 chỉ là ngâm, và Samsung thử khi để yên. Nên chép câu "Protected against powerful water jets" vào N2 của research.md và ghi rõ chữ "Vì" là suy luận (S) dựa trên N1, N2, N3.
- Câu 6: Apple viết "might decrease" (có thể giảm), Samsung "may be naturally weakened"; lời đọc "giảm dần khi dùng" chắc hơn nguồn một chút. Nếu sửa lại lời thì "có thể giảm dần khi dùng" sát nguồn hơn; không bắt buộc.
- research.md mục "Giới hạn" còn chữ cũ: mục 2 vẫn chép "còn Apple dặn tránh cả vòi sen", mục 3 vẫn chép "Độ sâu thì mỗi hãng tự ghi". Sửa cho khớp lời đọc hiện tại (không ảnh hưởng video).
- kich-ban.md: câu 5 vẫn ghi Phần "Tự nhận ra" và kỹ thuật 4, nhưng câu chỉ là danh sách loại nước, chưa có khoảnh khắc tự nhận ra (bài đã có kỹ thuật 6, 7 nên không thiếu). Nên đổi nhãn thành "Lý do (nước cần tránh)". Dòng "Giới hạn số" thiếu 12 và 8.
- Hình câu 4: prompt n_cot tả cột nước "about one metre high" trong khi thẻ ghi "sâu 1,5 mét"; để vòng doi-chieu-truoc xem có nên đổi thành khoảng 1,5 mét cho khớp.
- Giọng: cột Giọng đủ 8 câu, ghi chú hợp nghĩa (câu 2 dứt khoát rồi ngạc nhiên, câu 4 chậm nhấn "để yên"); mọi chỗ ngắt ghi trong bảng đều có `<#0.2#>`/`<#0.3#>` trong `say`; chưa dùng `cam=` (tùy chọn). Nghe thử cách đọc "IP", "iPhone", "Galaxy", "Samsung" ở lần thu đầu như kich-ban.md đã ghi.
- Hình AI (25 khóa, `check.py` liệt kê): mọi điện thoại trơn, một ống kính tròn, không logo, không dáng iPhone hay Galaxy; bàn thử không người, không gắn hãng; số và chữ vẽ bằng code. Prompt thẻ v_* chưa ghi photorealistic nhưng nền của chúng là clip Gemini đã ghi. Chưa xem hình thật; logo Gemini, chỗ nối và khe để vòng doi-chieu-truoc.md và khop-hinh.md.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

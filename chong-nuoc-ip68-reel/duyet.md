# Duyệt kịch bản: chong-nuoc-ip68 (Điện thoại chống nước IP68 có mang đi tắm, đi bơi được không)

Mã kịch bản: 3742fe0602
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 22/12/2026

Đã đọc: de-tai.md (ĐẠT có 10 điều kiện), research.md, script.py, kich-ban.md, title.txt, tieu-de-de-xuat.md, tai-nguyen.json; số liệu `so-lieu-trang.md` (bộ A, B đọc 16/12/2026) và `danh-gia-fb-2026-12-19.md`. `check.py`: 4 HỎNG đều về clip chưa tạo, nguồn ảnh, bảng ảnh và doi-chieu-truoc.md (bình thường lúc này, không tính); 11 LƯU Ý (câu 1 17 từ, 8 con số, câu 5 chỉ có hình chung, prompt đồ họa chưa ghi photorealistic...).

Nguồn T người duyệt tự mở ngày 22/12/2026 (WebFetch):
- support.apple.com/HT207043: "IP68 under IEC standard 60529 (maximum depth of 6 meters up to 30 minutes)" cho iPhone 12 đến 18 Pro Max, Duo; tránh "Swimming or bathing", "pressurized water or high velocity water, such as when showering"; "resistance might decrease as a result of normal wear"; "Liquid damage is not covered under warranty, but you might have rights under consumer law"; vải mềm không xơ, quạt gió mát "might help", không nguồn nhiệt; "Allow at least 5 hours before charging with a Lightning or USB-C cable or connecting an accessory". Trang KHÔNG nhắc nước biển, hồ bơi, nước ngọt. Đúng như research.md ghi.
- samsung.com/uk ... galaxy-phone-water-resistance: thử bằng cách "submerging the device in 1.5m of fresh water for 30 minutes" và **"leaving it still, without any movement"** (research.md bỏ sót vế này); tránh "salt water, pool water, soapy water, oils, perfumes, sunscreen..." và "high water pressure"; không cắm sạc đến khi "completely dry"; chống nước "may be naturally weakened over time"; thân bài không nói bảo hành.
- samsung.com/uk ... ip-ratings-guide-for-samsung: 6 = "Dust-tight", 8 = "Protected against the effects of continuous immersion in water". Trang trình bày đây là **mức bảo vệ**, không gọi là "phép thử".

## Cả bài
1. Câu hỏi của người xem: rõ ngay câu 1, khớp `hook_q` ("Điện thoại ghi chống nước IP68 thì mang đi tắm, đi bơi được không?"); câu 2 trả lời liền ("Apple khuyên là không"). Đạt kỹ thuật 1.
2. Bất ngờ ở câu: câu 2 ("Apple khuyên là không, dù iPhone từ đời 12 chịu được nước sâu 6 mét trong 30 phút"): cãi ý quen bằng chính lời hãng (kỹ thuật 6). Đạt. Nhưng **lý do** (kỹ thuật 7, câu 3–4) chưa thành lý do: xem lỗi 1.
3. Đặc thù: có tên hãng, số đời máy, 6 mét / 1,5 mét / 30 phút / 5 tiếng, nước ngọt, danh sách nước cần tránh: chỉ đề tài này có. Đạt.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài; bài dựa vào đối chiếu "lời hãng vs ý quen". Chấp nhận được cho reel 45 giây, không bắt buộc.
5. Một mạch (câu bỏ được): mạch câu 1 → 2 → 3 → 4 bị gãy ở câu 3: "số 8 ngâm liên tục trong nước" nghe như mạnh hơn cả đi bơi, nên không giải thích được vì sao Apple khuyên không. Vế "số 6 kín bụi" bỏ được (bụi không liên quan câu hỏi, thêm một con số). Câu 5, 6, 7 mỗi câu đẩy thêm một bước.
6. Kết: câu 7 là việc làm khi máy bị ướt (đúng `ket='viec'`), có "theo Apple" cho 5 tiếng, chỉ nói "cắm sạc" (đúng phạm vi cáp); câu 8 "Hẹn gặp lại các bạn nhé." đúng kết chuẩn. Không hỏi mở, không xin bình luận. Đạt.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "iPhone chịu được nước sâu 6 mét trong 30 phút, nhưng hỏng vì nước thì không được bảo hành" khớp câu 2 và câu 6, bảo hành chỉ gán cho Apple (điều kiện 1). Phần mô tả có hai chỗ lệch nguồn: xem lỗi 5. `tieu-de-de-xuat.md` mục "Chủ dự án chọn" còn trống: chủ chưa chọn tiêu đề.

Điều kiện duyệt đề tài: 1 (bảo hành chỉ Apple) giữ; 2 (danh sách nước của Samsung) gần như giữ nhưng chữ "cả" ở câu 5 làm lệch (lỗi 2); 3 (nước ngọt 1,5 mét là Samsung) giữ; 4 (không IP69/HONOR) giữ; 5 (5 tiếng là Apple, chỉ khi cắm sạc dây) giữ ở lời đọc, lệch ở mô tả `title.txt` (lỗi 5); 6 (việc làm theo trang Apple, không ngâm gạo, không máy sấy) giữ; 7 (phòng thử chung) lệch ở hình beat câu 4 (lỗi 6); 8 (chữ lớn từ 0,0 giây, cận tay cầm máy cạnh vòi sen, câu 1 có lời chào) giữ; 9, 10 đã làm (tai-nguyen.json có, research.md ghi VietNamNet, Di Động Việt).

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, điện thoại ghi chống nước IP68 thì mang đi tắm, đi bơi được không?": một ý, rõ video về cái gì. 17 từ, đọc mất khoảng 5,2 giây (kể cả ngắt 0,2 giây), hơi dài: câu hỏi chỉ trọn vẹn sau giây 3. Gợi ý (không bắt buộc): "Chào các bạn, điện thoại chống nước IP68 có mang đi tắm, đi bơi được không?" (15 từ).
2. Chữ trên hình: "IP68 đi tắm?" (3 chữ) từ khung 0, giữ 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn hiểu. Đạt. (Đánh giá 19/12 mục 5.1 gợi ý chữ khung đầu nêu kết quả hoặc con số; đây là câu hỏi. Là gợi ý, không bắt buộc.)
3. Hình 0,1s / 1,5s / 3s: cận tay Nhi cầm điện thoại trơn màn hình sáng cạnh vòi sen đang chảy, có chuyển động (n_tam0, `vat=True`) / đặt máy lên kệ cạnh vòi sen (n_tam0b, ở "chống nước") / Nhi bước vào vòi sen, máy ở tiền cảnh (n_tam1, ở "mang"). **Chỉ đọc script.py và tai-nguyen.json, chưa xem hình thật** (clip chưa tạo).
4. Nghe và nhìn cùng một ý: có, câu 1 nói "mang đi tắm", hình là điện thoại cạnh vòi sen.
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp trong cùng câu hỏi: "Chào các bạn, điện thoại ghi chống nước IP68 thì mang đi tắm, đi bơi được không?" Đạt.

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu của `show`. Không có từ chỉ trỏ mơ hồ ("thế này", "cái này", "như vậy", "ở đây"...). Không câu nào phải nhìn hình mới hiểu. Hai câu nghe riêng còn mơ hồ về nghĩa (không phụ thuộc hình, ghi ở bảng "Từng câu"): câu 3 ("số 8 ngâm liên tục" nghe như ủng hộ đi bơi) và câu 4 ("Độ sâu mỗi hãng tự ghi": độ sâu gì, so với cái gì).

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026; danh-gia-fb-2026-12-19.md đọc 19/12/2026)
1. Mở đầu giống bài: người viết so với "Gõ hai cái vào lưng iPhone" (44% qua 3s, tay thật cầm iPhone). Thực ra gần nhất là **"Giọt nước lên màn hình"** (27% qua 3s, TB 6s): tay cầm điện thoại, nước, tiêu đề dạng câu hỏi; khác bài 44% ở chỗ hình là AI chứ không phải tay thật. Hình 0,1 giây đúng câu 1, có chuyển động, không phải người lạ hay khung tối đứng yên: không trượt mục 3.3. Lưu ý cho chủ, không bắt SỬA.
2. Độ dài: khoảng 145 từ, ước 47–49 giây (`check.py`, chưa thu giọng). Dài hơn khung giải thích 35–45 giây (bộ B) và gợi ý 35–45 giây (đánh giá 19/12 mục 5.4). Bỏ vế "số 6 kín bụi" và gọn câu 4 (lỗi 1, 3, 4) sẽ về khoảng 44–45 giây.
3. Bất ngờ ở khoảng giây: "Apple khuyên là không" khoảng giây 5–6, "6 mét trong 30 phút" khoảng giây 8–10: đúng khoảng 8–12 giây của bộ B.
4. Kết hợp dạng: giải thích + một việc làm ngay; các bước khi máy ướt có thẻ chữ trên hình (v_5h: "Để khô trước quạt mát", "chờ ít nhất 5 tiếng"). Không xin chia sẻ, bình luận (đánh giá 19/12 mục 5.3 gợi ý hỏi để kéo bình luận, nhưng skill và luật chủ 17/12 cấm; theo luật chủ).
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, 6 ngày tuổi, chưa cũ; đánh giá FB 19/12/2026, 3 ngày. Mẫu nhỏ (200–400 lượt mỗi reel), chỉ dùng để thấy xu hướng.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 3, 4 (nặng) | Lý do không thành lý do (kỹ thuật 7 hỏng). Người chỉ nghe "số 8 ngâm liên tục trong nước" sẽ nghĩ "ngâm liên tục được thì đi bơi càng được", ngược ý câu 2. Chi tiết then chốt giải thích vì sao bơi, tắm vòi sen khác phép thử nằm ngay trên trang Samsung nhưng bị bỏ: máy được thử khi **"leaving it still, without any movement"** (để yên, không cử động). Thêm nữa, "IP68 chỉ là hai phép thử" không có nguồn: trang IP của Samsung gọi 6 và 8 là mức bảo vệ, không gọi là phép thử (research.md tự ghi là "cách nói gọn", tức mức S). | Viết lại câu 3–4 cho lý do nằm ở "ngâm yên, nước ngọt", ví dụ: câu 3 "Vì số 8 trong IP68 chỉ nói máy chịu được khi ngâm trong nước." câu 4 "Samsung ghi rõ cách thử: ngâm Galaxy trong nước ngọt, sâu 1,5 mét, 30 phút, và để yên, không cử động." Thêm câu trích "leaving it still, without any movement" vào research.md (N3). Bỏ vế "số 6 kín bụi" hoặc giữ thật ngắn; sửa thẻ v_ip ("IP68 là hai phép thử") theo chữ mới. |
| 4 (vừa) | "Độ sâu mỗi hãng tự ghi" nghe riêng không rõ độ sâu gì, và không nối với 6 mét ở câu 2, nên ý "mỗi hãng một số" bị mất. | Nếu giữ ý so hai hãng thì nói thẳng: "Độ sâu thử thì mỗi hãng tự ghi: Apple 6 mét, Samsung 1,5 mét." Nếu không cần thì bỏ vế này (gọn hơn, bớt số), dùng câu 4 đề xuất ở dòng trên. |
| 5 (vừa) | "còn Apple dặn tránh **cả** vòi sen": chữ "cả" khiến người nghe hiểu Apple cũng dặn tránh nước biển, hồ bơi, xà phòng như Samsung, trong khi trang Apple không nhắc nước biển, hồ bơi (chạm điều kiện 2). kich-ban.md gán kỹ thuật 4 "tự nhận ra" cho câu này nhưng câu chỉ là danh sách, chưa có khoảnh khắc người xem nhận ra. | Bỏ "cả": "…còn Apple dặn tránh nước áp lực như vòi sen." Muốn có kỹ thuật 4 thì nối thẳng thói quen: "…còn Apple dặn tránh vòi sen, tức là đừng mang máy vào lúc tắm." Sửa cột "Phần" trong kich-ban.md cho đúng. |
| Cả bài (nhẹ) | Ước 47–49 giây, quá khung 35–45 giây; 8 con số (12, 6, 30, 6, 8, 1,5, 30, 5), gấp đôi ngưỡng 4 của `check.py`. | Sửa ba dòng trên sẽ bớt "số 6" và có thể bớt một "30 phút"; đo lại bằng `check.py`, nhắm 44–45 giây. |
| title.txt (nhẹ) | Mô tả: "IP68 chỉ là phép thử ngâm nước" (cùng lỗi chữ "phép thử" như câu 3); "chờ ít nhất 5 tiếng mới sạc" không ghi "theo Apple" và "cắm sạc bằng dây", đọc như áp dụng cho mọi máy (điều kiện 5; Samsung ghi "đến khi khô hẳn"; Apple không đặt 5 tiếng cho sạc không dây). | Đổi thành ví dụ: "Số 8 trong IP68 là mức chịu ngâm nước; Samsung thử Galaxy bằng cách ngâm yên trong nước ngọt…" và "…theo Apple, chờ ít nhất 5 tiếng mới cắm sạc bằng dây." |
| 4, hình (nhẹ) | Thẻ "Samsung ghi cho Galaxy" và lời "Samsung thử Galaxy…" đặt trên nền n_cot (phòng thử, tay đeo găng): người xem sẽ hiểu đó là phòng thử của Samsung (điều kiện 7: phòng thử là cảnh chung, không được gắn hãng). | Đổi nền `v_15m` trong `phu` của tai-nguyen.json sang n_ngam (bể nước trong, máy chìm yên), vừa không gắn hãng vừa minh họa "để yên". Giữ n_cot cho câu 5 (tia nước áp lực). |

Ghi chú không chặn:
- Giọng: cột Giọng đủ 8 câu, ghi chú hợp nghĩa; mọi chỗ ngắt trong bảng đã có `<#0.2#>`/`<#0.3#>` trong `say`; chưa dùng `cam=` (tùy chọn). Sửa câu 3–5 thì cập nhật cột Giọng (nhấn "để yên" ở câu 4).
- Hình: mọi điện thoại AI trơn, không logo; thẻ đồ họa vẽ bằng code; prompt đồ họa v_* chưa ghi "photorealistic" (LƯU Ý `check.py`, phần nền là clip Gemini đã ghi). Chưa xem hình thật; duyệt hình (logo Gemini, chỗ nối, khe) để vòng doi-chieu-truoc.md.
- Câu 1 nên gọn còn 15 từ (mục 3 giây đầu).
- Chủ chưa chọn tiêu đề trong `tieu-de-de-xuat.md`; sửa câu thì rà lại tiêu đề A vẫn khớp (hiện khớp).

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

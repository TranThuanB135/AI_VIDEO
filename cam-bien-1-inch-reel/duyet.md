# Duyệt kịch bản: cam-bien-1-inch (Cảm biến camera "1 inch" không rộng 1 inch), VÒNG 2

Mã kịch bản: 8302c6e0d5
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 30/12/2026, vòng 2. Không viết đề tài, kịch bản hay kế hoạch hình này, không ghi vòng 1. Đã đọc `duyet.md` vòng 1 (mã 546aa151a8, SỬA), rồi đọc lại toàn bộ `de-tai.md`, `research.md`, `script.py`, `kich-ban.md`, `title.txt`, `tieu-de-de-xuat.md`, `tai-nguyen.json`, `giao-may.md`, `doc/canh/cam_bien_1inch.py`, kết quả `check.py` (mã 8302c6e0d5; 5 HỎNG đều thuộc bước chưa tạo hình: kế hoạch hình chờ duyệt, chưa tải ảnh, chưa cắt clip, chưa có nguồn từng hình, chưa có bảng ảnh) và `kiem_tieu_de.py` (0 HỎNG).

Nguồn tự mở lại ngày 30/12/2026 bằng công cụ tải trang (không dựa vào ghi chú người viết):
- Sony DSC-RX100, trang thông số sony.co.uk: "1.0" type (13.2 x 8.8mm) Exmor CMOS sensor". Khớp câu 3. Tự tính chéo căn(13,2² + 8,8²) ≈ 15,86 mm = 0,62 inch: "khoảng 16 mm", "chưa tới hai phần ba" đúng.
- DPReview "Making (some) sense out of sensor sizes": "originates back in the 1950's and the time of Vidicon tubes"; "harks back to a set of standard sizes given to TV camera tubes in the 50's"; "the outer diameter of the long glass envelope of the tube"; "the usable area of this imaging plane was approximately two thirds of the designated size"; bảng "1" | 3:2 | 25.400 | 15.700 | 13.200 | 8.800". Khớp câu 4, 5.
- Wikipedia "Video camera tube": "The size of video camera tubes is simply the overall outside diameter of the glass envelope."; vùng nhạy "typically two thirds of the size of the overall diameter". Khớp câu 5.
- Samsung Semiconductor, trang ISOCELL HPU: tên "ISOCELL HPU", "a larger pixel pitch of 0.7 μm", ngày đăng trong dữ liệu trang 2026-12-28; trang không ghi khổ, không ghi 200 MP. Khớp "vừa công bố" của câu 6 (lời đọc không gán số nào cho Samsung).
- 9to5Google 28/12/2026 (Nicholas Sutrich): "Samsung just unveiled its latest camera sensor technology"; "a massive 1/1.1-inch size"; "pack 200MP resolution into a near-1-inch sensor"; "rumored to be in the upcoming Vivo X500 Ultra". Khớp "báo công nghệ gọi là gần 1 inch" của câu 6.

## Lỗi vòng 1: đã sửa chưa
| Lỗi vòng 1 | Trạng thái vòng 2 |
|---|---|
| Câu 6: phân số 1/1,1 khó nghe, "cũng ghi" không rõ cũng như gì; chữ to gán 1/1,1 inch cho Samsung; "vừa ra" | ĐÃ SỬA. Câu 6 nay là "Cảm biến Samsung vừa công bố, báo công nghệ gọi là gần 1 inch, cũng là cách gọi theo ống thu hình.": không còn phân số, có rào "báo công nghệ gọi" (đúng nguyên văn "near-1-inch sensor"), "cũng là" nói rõ cũng như cách gọi ống thu hình ở câu 4, 5; "vừa công bố" đúng "just unveiled". Chữ to beat `samsung` đã bỏ; thẻ `v_hpu` ghi "Báo công nghệ gọi / ISOCELL HPU / gần 1 inch / cách gọi theo ống thu hình", không con số nào gán cho Samsung (điều kiện 3). Câu 6 nay khép vòng tin tuần này, không còn là câu bỏ được. |
| Câu 7: "so số mi li mét" chưa làm theo được | ĐÃ SỬA. Nay là "muốn so camera, hãy so ảnh chụp mẫu" (làm được với mọi máy). Thẻ `v_mm` đã bỏ; thân `title.txt` cũng đã đổi. |
| Câu 3: "Thông số Sony" không rõ của cái gì | ĐÃ SỬA. "Thông số máy ảnh Sony RX100 ghi khổ 1 inch chỉ rộng 13,2, cao 8,8 mm." Hai số tách "rộng ..., cao ..." thay cho "nhân", dễ nghe hơn. Thẻ `v_sony` và thân `title.txt` khớp. |
| Chữ to bốn beat đè tiêu đề sơ đồ code và mép thẻ | ĐÃ SỬA. Chỉ còn chữ to ở beat `mo` ("Cảm biến [[1 inch?]]", trên clip) và beat `ong` ("Từ [[ống thu hình]]", trên clip máy quay cổ); hai beat này không có sơ đồ code hay thẻ chữ. Đã dựng thử khung cuối `cb_khung`, `cb_ong`, thẻ `v_sony`, `v_hpu` (ảnh ở /tmp, không ghi vào reel): chữ không đè nhau, nằm trong dải y 420 đến 1250, không chạm vùng phụ đề (đáy 430 px). |
| Gợi ý 1: "ống thủy tinh" dễ tưởng ống kính | ĐÃ SỬA ("ống thu hình bằng thủy tinh"). |
| Gợi ý 2: thêm vế nối sau câu 5 | Không thêm; câu 6 "cũng là cách gọi theo ống thu hình" làm thay việc nối. Không chặn. |

## Kiểm điều kiện của `de-tai.md` (phần lời)
1. Số dẫn Sony, "khoảng 16 mm", "chưa tới hai phần ba": ĐẠT (câu 2, 3; `research.md` N1, N1b có phép tính 15,86 mm và số lệch DPReview 15,7, Oxford 16).
2. Ống thu hình nói như lời giới nhiếp ảnh, không năm, không hãng, không tiêu chuẩn: ĐẠT (câu 4).
3. Samsung chỉ số trên trang Samsung; 1/1.1, 200 MP, 40% chỉ theo báo; không nói máy nào sẽ dùng: ĐẠT (lời đọc không đọc số nào của HPU, chỉ "báo công nghệ gọi là gần 1 inch"; không nhắc vivo).
4. Không gọi tên điện thoại nào là "máy 1 inch": ĐẠT (Sony là máy ảnh RX100, nói rõ).
5. Không nói lừa đảo, nói việc làm được: ĐẠT ("tên gọi chung, không phải thước đo"; "hãy so ảnh chụp mẫu").

## Cả bài
1. Câu hỏi của người xem: rõ ngay câu 1 ("cảm biến 1 inch trên điện thoại có to đúng 1 inch không?"), đúng `hook_q`, câu 2 trả lời liền.
2. Bất ngờ ở câu: câu 2 "đường chéo chỉ khoảng 16 mm, chưa tới hai phần ba inch" (kỹ thuật 6, cãi ý quen), rồi lý do không ngờ ở câu 4, 5 (tên gọi từ ống thủy tinh, đo cả cái ống; kỹ thuật 7).
3. Đặc thù: có (16 mm; 13,2 và 8,8 mm của máy ảnh Sony RX100; ống thu hình; cảm biến Samsung công bố 28/12). Thay đề tài khác thì bài không đọc được.
4. Hình ảnh so sánh: không ẩn dụ lời; một mô-típ hình xuyên bài là cái thước (đặt cạnh camera câu 1, rút đi câu 7). Không có ẩn dụ chồng nhau.
5. Một mạch (câu bỏ được): hỏi (1) → không, 16 mm (2) → số Sony (3) → vì tên từ ống thu hình (4) → đo cả ống (5) → cảm biến Samsung tuần này cũng gọi theo cách đó (6) → kết (7) → chào (8). Không còn câu bỏ được.
6. Kết: `ket='chot'` đúng: câu 7 là kết luận mang đi kèm việc làm được; câu 8 "Hẹn gặp lại các bạn nhé." Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "Cảm biến camera 1 inch chỉ có đường chéo khoảng 16 mm, chưa tới hai phần ba inch" (80 ký tự, chủ thể trong 60 ký tự đầu) đúng sự thật, khớp câu 2; thân mô tả khớp câu 3, 4, 7 ("Theo giới nhiếp ảnh" giữ đúng rào của nguồn mức D mạnh). 3 hashtag.

Tám kỹ thuật: 1 (câu 1), 3 (mô-típ thước), 5 (số thật câu 2, 3), 6 (câu 2), 7 (câu 4, 5), 8 (câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, cảm biến 1 inch trên điện thoại có to đúng 1 inch không?", một ý, không liệt kê. 16 tiếng, đọc khoảng 5 giây.
2. Chữ trên hình: "Cảm biến 1 inch?" (4 chữ), từ khung 0 suốt câu 1, không trùng y lời đọc; tắt tiếng vẫn hiểu video hỏi về cảm biến 1 inch.
3. Hình 0,1s / 1,5s / 3s: tay hạ thước thép chỉ có vạch mm xuống sát cụm camera lớn của điện thoại úp lưng (a_thuoc) / thước nằm sát cụm camera, chuyển sang macro lướt dọc vạch mm (a_vach, từ khoảng 1,7 giây) / vẫn macro vạch mm cạnh ống kính; nhíp gắp chip từ khoảng giây 3,3 (c_nhac). **Chưa xem hình thật, chỉ đọc `script.py` và prompt k_thuoc.** Rủi ro lớn nhất: AI vẽ chữ số lên thước (prompt cấm ba chỗ; máy local phải kiểm).
4. Nghe và nhìn cùng một ý: có (hỏi "có to đúng 1 inch không", hình là thước đo đặt cạnh camera điện thoại).
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, cảm biến 1 inch trên điện thoại có to đúng 1 inch không?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu (đọc theo `say`, vì người nghe nghe `say`). Không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ mơ hồ đã soát ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có. "đường chéo" (câu 2) là đường chéo của cảm biến câu 1 hỏi. "tên này" (câu 4) trỏ "khổ một inch" ngay câu 3. "cả cái ống" (câu 5) trỏ "ống thu hình bằng thủy tinh" câu 4. "cũng là cách gọi theo ống thu hình" (câu 6) trỏ cách gọi vừa giải thích ở câu 4, 5.
Cách đọc "a ích một trăm" cho RX100: tự nhiên, đúng cách dân công nghệ Việt hay đọc tên máy này (chữ R đọc kiểu tiếng Anh "a", X là "ích", số đọc tiếng Việt), cùng lối với "RTX" = "a ti ích" trong `doc/phat_am.json`. Người chỉ nghe vẫn hiểu đó là tên một máy ảnh vì câu nói "máy ảnh Sony" ngay trước. Chưa nghe thử bằng 11max: nghe ở lần thu đầu (xem mục cuối).
Câu nặng số: câu 3 có hai số, nhưng tách "rộng mười ba phẩy hai, cao tám phẩy tám mi li mét" nên nghe được; thẻ chữ đỡ thêm. "chưa tới hai phần ba" (câu 2) và "khoảng hai phần ba" (câu 5) nói về hai thứ khác nhau (khổ cảm biến so với một inch; phần thu hình so với cả ống), đều đúng nguồn ("approximately two thirds"). Không chặn.

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (vật thật đúng đề tài ở 0,1 giây, 44% qua 3 giây, bộ A); khác ở chỗ đây là tay và điện thoại trong clip AI. Không giống các bài thấp (hình vẽ, người lạ, khung tối đứng yên, câu 1 liệt kê ba thứ).
2. Độ dài: `check.py` đếm 143 từ, ước khoảng 45 giây; người duyệt đếm theo tiếng của `say` khoảng 142 đến 146 tiếng, cỡ 44 đến 46 giây kể cả ngắt. Nằm ở mép trên khung 35 đến 45 giây (bộ B) và 38 đến 45 giây của `de-tai.md`, dưới trần 60 giây. Không câu nào bỏ được mà không mất mạch (câu 6 là tin, câu 3 là số chứng minh). Nếu bản giọng thật dài quá 48 giây, chỗ rút gọn ít hại nhất là bỏ vế "cao 8,8 mm" ở câu 3 (phải duyệt lại); dưới 48 giây thì giữ.
3. Bất ngờ ở khoảng giây: câu 2 bắt đầu khoảng giây 5,2; vế "chưa tới hai phần ba inch" khoảng giây 8,3 đến 10: đúng khuyến nghị 8 đến 12 (bộ B).
4. Kết hợp dạng: giải thích có tin, kết `chot`; không phải video mẹo nên không cần bước bấm. Không xin chia sẻ, bình luận. Tin Samsung ở câu 6 (khoảng giây 26 đến 32) đến sau điểm rơi giây 3 đến 8; chấp nhận vì câu hỏi ở câu 1 là chuyện người xem tự gặp, không cần tin để giữ.
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, hôm nay 30/12/2026 là đủ 14 ngày: coi là đã cũ. Không chặn. Nhắc chủ gửi ảnh số liệu mới từ Meta Business Suite (cách cập nhật ở cuối `so-lieu-trang.md`).

## Giọng
Cột Giọng đủ 8 câu, ghi chú hợp nghĩa (câu 2 dứt khoát ở "Không", câu 4 kể chuyện cũ, câu 6 báo tin, câu 7 chậm và chắc). Ngắt chủ yếu theo dấu phẩy, một `<#0.3#>` trước câu chào, khớp bảng. Không dùng `cam=`: chấp nhận.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

(Không còn lỗi phải sửa trong lời đọc. Lỗi của kế hoạch hình ghi ở `doi-chieu-truoc.md`; các sửa đó không đổi `say` nên không đổi mã kịch bản.)

Gợi ý không bắt buộc (sửa chữ nào của lời đọc thì mã đổi và phải duyệt lại):
1. "vừa công bố" (câu 6) đúng khi đăng trong khoảng hai tuần sau 28/12/2026; đăng muộn hơn giữa tháng 1/2027 thì nên đổi thành "công bố cuối tháng 12".
2. Khi nghe bản giọng 11max lần đầu: kiểm "a ích một trăm" (không bị đọc "a" như tiếng kêu), "inch", "Sony", "Samsung", "camera", "mi li mét", và câu 3 đọc đủ chậm ở hai con số.
3. `research.md` dòng câu 4 và mục "Hình" còn ghi `cm_vidicon` là hình chứng minh: sửa theo `doi-chieu-truoc.md` (ảnh Commons đó là CC BY-SA, không dùng được).

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

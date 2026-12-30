# Đề tài: Cảm biến camera "1 inch" trên điện thoại không rộng 1 inch (viết 30/12/2026)

Người viết chọn ngày 30/12/2026 theo yêu cầu của chủ. Tin: Samsung công bố cảm biến ISOCELL HPU 200 MP khổ 1/1.1 inch ngày 28/12/2026 (GSMArena, 9to5Google 28/12/2026 "lớn hơn khoảng 40% so với cảm biến của Galaxy S26 Ultra"). Chưa có reel nào trong repo về cỡ cảm biến (`camera/` là video dài cũ về camera, cần kiểm trùng).

Câu hỏi của người xem: "Điện thoại quảng cáo camera cảm biến 1 inch, vậy nó to bằng 2,54 cm thật à?" (`hook_q`).

`topic_why`: `tin` = Samsung ISOCELL HPU 28/12/2026; `sai` = người xem tưởng "1 inch" là bề ngang thật của cảm biến.

1. **Quan tâm:** máy "camera 1 inch" (vivo X Ultra, Xiaomi Ultra, OPPO Find X Ultra) được bán và quảng cáo ở Việt Nam; người mua đọc chữ "1 inch" trong thông số.
2. **Câu bất ngờ:** Cảm biến gọi là "1 inch" chỉ có đường chéo khoảng 16 mm, chừng hai phần ba của 1 inch, vì cách gọi này giữ lại từ thời ống thu hình chân không: người ta đo đường kính cả cái ống thủy tinh, không đo phần thu hình. Cần nguồn chính mức T cho: kích thước thật của khổ 1 inch (khoảng 13,2 x 8,8 mm, chéo khoảng 15,9 mm), nguồn gốc từ ống vidicon; và thông số ISOCELL HPU (1/1.1 inch, điểm ảnh 0,7 µm) từ trang Samsung.
3. **Hình 3 giây đầu:** clip AI giống thật: tay đặt một thước kẻ cạnh cụm camera lớn sau lưng điện thoại trơn không logo. **Hình còn lại:** ống thu hình chân không cổ (ảnh Commons có giấy phép nếu có, không thì ảnh AI kiểu ảnh chụp đồ cổ trong tủ kính), tấm cảm biến chip trên khay (cảnh chung), đồ họa code so hai khung chữ nhật (1 inch thật với cảm biến 1 inch), người chụp ảnh đêm bằng điện thoại. Ảnh chính thức ISOCELL HPU của Samsung nếu tải được và dùng được.
4. **Đã có ai làm:** có bài chữ tiếng Việt về "cảm biến 1 inch không phải 1 inch" (chưa kiểm cụ thể); mình khác ở: tin mới của Samsung làm cớ, hình so thước thật, và câu mang đi được khi mua máy (so mm hoặc so ảnh, đừng tin chữ inch).
5. **Dạng và độ dài:** giải thích có tin, 38 đến 45 giây, kết `chot`.

Rủi ro: đề tài giải thích cổ điển, có thể đã có người làm; phải giữ góc "tin tuần này" và việc làm khi mua máy.

## Duyệt đề tài
Duyệt ngày 30/12/2026. Người duyệt không viết đề tài này, đọc trong bối cảnh mới. Đã tự mở ngày 30/12/2026: trang sản phẩm ISOCELL HPU của Samsung Semiconductor (semiconductor.samsung.com/image-sensor/mobile-image-sensor/isocell-hpu/, ngày đăng trong dữ liệu trang 28/12/2026); 9to5Google "Samsung's latest 200MP camera sensor is 40% larger than the one in the Galaxy S26 Ultra" (28/12/2026, Nicholas Sutrich); trang thông số Sony DSC-RX100 (sony.co.uk, dòng Sensor Type); DPReview "Making (some) sense out of sensor sizes" (07/10/2002); tài liệu "Notes on Sony CCD and CMOS 2D imaging sensors" (B. Vojnovic, Gray Institute, Đại học Oxford, 12/2012). Tìm tiếng Việt "cảm biến 1 inch không phải 1 inch": chỉ ra bài tiếng Anh (DPReview, PetaPixel, CineD, Fstoppers, Imaging Resource).

**Giải thích công nghệ hay không?** Có: kích thước thật của linh kiện trong camera điện thoại và nguồn gốc cách gọi tên, đúng phạm vi SKILL video-ngan mục 1.

**Mức chứng cứ (đã thấy đúng chữ):**
- Mức T (Sony, trang thông số RX100): "1.0" type (13.2 x 8.8mm) Exmor CMOS sensor". Đường chéo tự tính từ hai số này khoảng 15,9 mm, bằng khoảng 62% của 25,4 mm (một inch).
- Mức T (Samsung Semiconductor, trang ISOCELL HPU): điểm ảnh "0.7 μm", độ nhạy tăng 36% so với ISOCELL HPC, dung lượng giếng tới 180 ke⁻, quay 4K tới 180 hình mỗi giây (điều kiện riêng ghi ở chú thích trang). Trang **không** ghi khổ 1/1.1 inch, không ghi 200 MP, không ghi "lớn hơn 40%".
- Mức D (báo, 9to5Google 28/12/2026 và nhiều trang khác): khổ "1/1.1-inch", 200 MP, "40% larger than ISOCELL HPC", HPC là cảm biến của Galaxy S26 Ultra; HPU "is rumored" lên vivo X500 Ultra (tin đồn).
- Nguồn gốc ống thu hình: DPReview ghi cách gọi phân số inch "originates back in the 1950's and the time of Vidicon tubes", con số là "the outer diameter of the long glass envelope of the tube", phần thu hình dùng được "approximately two thirds of the designated size"; tài liệu Oxford tổng hợp dữ liệu Sony ghi cách gọi gắn với ống thu hình chân không (vidicon, orthicon) và "1-inch" CCD có đường chéo 16 mm. Đây là nguồn chuyên ngành, không phải văn bản tiêu chuẩn gốc: người duyệt xếp **mức D mạnh** (hai nguồn độc lập cùng ý), chưa lên T. Lệch nhỏ giữa nguồn: DPReview ghi chéo 15,7 mm, tài liệu Oxford 16 mm (khổ 4:3, 12,8 x 9,6 mm), số tự tính từ Sony 15,9 mm.

1. **Quan tâm:** ĐẠT. Chữ "1 inch" in to trong quảng cáo máy camera cao cấp; người 35 tuổi trở lên quen đơn vị inch (tivi, màn hình) nên tự nhiên nghĩ 2,54 cm. Không cần biết trước gì. Hạn chế: máy "1 inch" là máy đắt, không phải máy đa số đang cầm; câu mang đi được phải dùng cho mọi máy (so mm hoặc so ảnh mẫu), không chỉ máy Ultra.
2. **Câu bất ngờ:** ĐẠT. "Cảm biến gọi là 1 inch chỉ chéo khoảng 16 mm, chưa tới hai phần ba của 1 inch, vì cái tên giữ lại từ thời ống thu hình thủy tinh: người ta đo cả cái ống, không đo phần thu hình." Vế số đo mức T (Sony); vế ống thu hình mức D mạnh, phải nói kèm nguồn. Người viết ghi "chừng hai phần ba": số thật khoảng 62%, nói "chưa tới hai phần ba" mới đúng.
3. **Hình:** ĐẠT. Cảnh mở bằng thước kẻ đặt cạnh cụm camera là vật thật, đang chuyển động, khớp câu hỏi (kiểu mở giữ tốt: Gõ lưng iPhone 44%, bộ A 16/12/2026). Ống vidicon có ảnh trên Wikimedia Commons cần kiểm tệp và giấy phép; ảnh ISOCELL HPU chính thức có trên trang Samsung Semiconductor. Rủi ro: thước kẻ AI dễ vẽ vạch số sai; cảm biến trên khay dễ bị vẽ chữ giả.
4. **Đã có ai làm:** ĐẠT CÓ ĐIỀU KIỆN. Đề tài giải thích cổ điển, bài tiếng Anh nhiều từ 2002 đến nay. Tiếng Việt chưa thấy bài nổi bật trong kết quả tìm; video Facebook, YouTube, TikTok tiếng Việt người duyệt không kiểm được. Cái khác của mình: tin Samsung tuần này làm cớ, hình thước kẻ so tận mắt, và câu mang đi được khi mua máy. Kiểm trùng repo: `camera/` (phim dài: cảm biến mù màu, Bayer, ảnh Mặt Trăng) không nói khổ cảm biến; không reel nào trùng.
5. **Dạng và độ dài:** ĐẠT. Giải thích có tin, 38 đến 45 giây, kết `chot`. Câu bất ngờ phải rơi giây 8 đến 12. Bộ A đọc 16/12/2026, hôm nay đủ 14 ngày: nhắc chủ gửi số mới.

**Điều kiện (phải làm đúng khi viết, người duyệt kịch bản kiểm lại):**
1. Số kích thước dẫn trang Sony (13,2 x 8,8 mm, mức T) và nói "đường chéo khoảng 16 mm"; ghi trong `research.md` cách tự tính (khoảng 15,9 mm) và các số lệch của DPReview (15,7) và tài liệu Oxford (16). Nói "chưa tới hai phần ba của một inch", không nói "đúng hai phần ba" hay "một nửa".
2. Nguồn gốc ống thu hình nói như giải thích của giới nhiếp ảnh, ví dụ "cái tên này có từ thời máy quay dùng ống thủy tinh", không thêm năm cụ thể, không gán cho một hãng hay một tiêu chuẩn. Ghi mức D mạnh, hai nguồn, trong `research.md`.
3. Samsung ISOCELL HPU: chỉ đọc số có trên trang Samsung (điểm ảnh 0,7 micromet) như mức T. "1/1.1 inch", "200 MP", "lớn hơn 40%" ghi rõ là theo báo công nghệ hoặc mở được thông cáo Samsung trước khi viết; không nói máy nào sẽ dùng (vivo X500 Ultra chỉ là tin đồn).
4. Không gọi tên máy cụ thể (vivo, Xiaomi, OPPO, Sony) là "máy 1 inch" trong lời đọc nếu chưa mở trang thông số chính thức của máy đó.
5. Câu mang đi được không nói "1 inch là lừa đảo": cách gọi là quy ước cả ngành, không phải hãng nói dối. Nói điều làm được: so số mm hoặc so ảnh mẫu, đừng đọc chữ inch như thước đo.
6. Hình 3 giây đầu: tay người đặt một thước kẻ thẳng cạnh cụm camera lớn ở lưng điện thoại, thước có vạch mm rõ, đều; nếu AI vẽ vạch số sai thì không có chữ số trên thước, số chèn bằng code. Không logo, không chữ tên hãng trên máy, không chữ trên cụm camera.
7. Cảnh so kích thước vẽ bằng code: một ô vuông cạnh 25,4 mm và hình chữ nhật 13,2 x 8,8 mm vẽ đúng tỉ lệ, đặt chồng lên nhau, đường chéo tô màu; nhãn số chèn bằng code.
8. Cảnh ống thu hình: ảnh Commons đúng tệp ống vidicon (ghi tên tệp, tác giả, giấy phép) làm hình chính; nếu dùng hình AI thì là ống thủy tinh dài trên bàn gỗ kiểu ảnh chụp đồ cổ, không chữ, không nhãn hãng trên ống. Có đồ họa code khoanh phần thu hình nhỏ ở đầu ống so với cả đường kính ống.
9. Câu nói về Samsung ISOCELL HPU dùng ảnh chính thức trên trang Samsung Semiconductor (ghi nguồn), không dùng chip do AI vẽ rồi gọi là cảm biến Samsung.
10. Cảnh cảm biến chung (chip trên khay, tay đeo găng) là chip trơn không chữ, không logo.
11. Trước khi viết: chạy `tai_nguyen.py --du-hinh`, từ 15 hình khác nhau, mỗi câu một cảnh khớp lời; ghi số clip Gemini 10 giây và mỗi clip dùng đủ 10 giây.

Kết luận đề tài: ĐẠT  (có điều kiện: số đo dẫn Sony, nói "chưa tới hai phần ba"; nguồn gốc ống thu hình là mức D mạnh, nói kèm nguồn; 1/1.1 inch và 200 MP của Samsung chỉ là mức D)
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

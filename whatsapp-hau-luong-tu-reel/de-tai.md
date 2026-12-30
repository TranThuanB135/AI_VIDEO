# Đề tài: WhatsApp bật mã hóa chống máy tính lượng tử, tin nhắn hôm nay có thể bị giải mã mai sau (viết 30/12/2026)

Tin: 9to5Mac 28/12/2026 dẫn WABetaInfo: WhatsApp đang bật dần mã hóa hậu lượng tử cho tin nhắn chat riêng trên iPhone, mặc định, không cần cài đặt. Chưa có thông báo chính thức của WhatsApp hay Meta (mức D).

Câu hỏi của người xem: "Tin nhắn đã mã hóa rồi, sao còn phải mã hóa chống máy tính lượng tử?" (`hook_q`).

`topic_why`: `tin` = 28/12/2026; `sai` = người ta tưởng tin nhắn đã mã hóa thì an toàn mãi mãi; kiểu tấn công "thu trước, giải sau" (cần nguồn chính, ví dụ NIST hoặc Apple iMessage PQ3 2024).

1. **Quan tâm:** người Việt dùng Zalo và Messenger nhiều hơn WhatsApp: rủi ro khán giả. iMessage của Apple đã có PQ3 từ 2024 (nguồn Apple Security Research, cần mở).
2. **Câu bất ngờ:** Kẻ gian có thể chép tin nhắn đã mã hóa hôm nay rồi chờ máy tính lượng tử đủ mạnh để mở sau này.
3. **Hình:** khó: chủ yếu cảnh chung (tay nhắn tin, phòng máy lượng tử giống thật), không được giả giao diện WhatsApp; máy tính lượng tử thật có ảnh chính thức của IBM, Google (cần kiểm giấy phép).
4. **Đã có ai làm:** chưa kiểm.
5. **Dạng:** giải thích công nghệ tương lai, 40 đến 45 giây.

Rủi ro: tin chưa có nguồn chính, khán giả Việt ít dùng WhatsApp; giữ làm dự phòng.

## Duyệt đề tài
Duyệt ngày 30/12/2026. Người duyệt không viết đề tài này, đọc trong bối cảnh mới. Đã tự mở ngày 30/12/2026: bài Engineering at Meta "Accelerating Meta's Migration to Post-Quantum Cryptography" (engineering.fb.com, 21/12/2026: **nguồn chính thức của Meta**, người viết ghi "chưa có thông báo chính thức" là sai); MacRumors "WhatsApp Rolls Out Quantum-Resistant Encryption" (24/12/2026, Tim Hardwick, dẫn bài Meta); 9to5Mac "WhatsApp is bringing post-quantum protection to iPhone users" (28/12/2026, Marcus Mendes, chỉ dẫn WABetaInfo, không dẫn Meta). Tìm tiếng Việt "WhatsApp mã hóa hậu lượng tử": không ra bài tiếng Việt nào trong kết quả.

**Giải thích công nghệ hay không?** Có, với điều kiện kể về cơ chế (mã hóa bằng bài toán khó, máy tính lượng tử, vì sao phải đổi khóa từ bây giờ) là công nghệ tương lai đúng phạm vi SKILL video-ngan mục 1. Nếu kể thành "cảnh báo hacker đọc trộm tin nhắn" thì lệch phạm vi (không làm cảnh báo, hacker, mẹo bảo mật chung).

**Mức chứng cứ (đã thấy đúng chữ):**
- Mức T (Meta 21/12/2026): đã bắt đầu đưa bảo vệ hậu lượng tử "hybrid" vào mã hóa đầu cuối của WhatsApp, "starting with one-to-one messages on mobile and web, with more surfaces and platforms to follow in the first half of 2027"; đường kết nối giữa app và máy chủ WhatsApp "already uses hybrid post-quantum protection at the transport layer"; kiểu tấn công "store now, decrypt later (SNDL)": "an attacker can collect encrypted traffic today and try to decrypt it later", và việc này "cannot be undone simply by upgrading the system after the data has been recorded"; Meta đặt mục tiêu "complete our planned mitigations by the end of 2027" (cho cả công ty, không riêng WhatsApp); máy tính lượng tử đủ mạnh "someday", Meta **không** đưa năm nào.
- Mức D: người dùng không cần bật (MacRumors; bài Meta không ghi rõ mặc định); một số nhóm chat đã bắt đầu có, cuộc gọi "over the coming months" (WABetaInfo qua 9to5Mac); "iPhone" trong tiêu đề 9to5Mac (Meta ghi mobile và web, MacRumors ghi iPhone, Android và web).
- Chưa mở: iMessage PQ3 của Apple (người viết nhắc), Messenger có hay chưa (bài Meta không nhắc Messenger, Instagram, Facebook).

1. **Quan tâm:** ĐẠT CÓ ĐIỀU KIỆN, điểm yếu nhất của đề tài. Người Việt dùng Zalo, Messenger nhiều hơn WhatsApp. Nhưng dòng chữ "mã hóa đầu cuối" thì người xem đã thấy trong app nhắn tin của họ, và câu hỏi "đã mã hóa rồi, sao còn phải đổi" ai cũng hiểu mà không cần biết trước gì. Đề tài chỉ đứng được nếu câu hỏi là về tin nhắn mã hóa nói chung, WhatsApp chỉ là tin tuần này làm cớ.
2. **Câu bất ngờ:** ĐẠT. "Tin nhắn mã hóa gửi hôm nay có thể bị ghi lại nguyên khối khóa, cất đi, chờ một ngày có máy tính lượng tử đủ mạnh mới mở; nên phải đổi khóa từ bây giờ, nâng cấp sau thì đã muộn." Có đúng chữ Meta (mức T).
3. **Hình:** ĐẠT CÓ ĐIỀU KIỆN. Không cần ảnh app (cấm logo và chép giao diện WhatsApp), vì nhân vật chính là ý "khóa" và máy tính lượng tử: có ảnh Commons máy tính lượng tử thật (repo đã dùng `File:IBM Quantum System One.jpg` và `File:Dilution Fridge with Quantum Processors Enclosed 008 8K.png` trong `chip/script.py`), tay nhắn tin trên điện thoại (AI), ổ khóa và chìa vẽ bằng code. Rủi ro: hình "kẻ gian trùm mũ" sẽ kéo đề tài thành cảnh báo hacker; màn hình chat AI dễ giống WhatsApp (bong bóng xanh lá, nền hoa văn).
4. **Đã có ai làm:** ĐẠT CÓ ĐIỀU KIỆN. Bài chữ tiếng Anh nhiều từ 21 đến 28/12; tiếng Việt chưa thấy; video tiếng Việt người duyệt không kiểm được. Repo: không reel nào về mã hóa hay lượng tử; `chip/` (phim dài) có một đoạn máy tính lượng tử, `an-danh-reel` là chuyện riêng tư trình duyệt, khác. Cái khác của mình: kể cơ chế "ghi trước, mở sau" bằng chữ của chính Meta, không dọa.
5. **Dạng và độ dài:** ĐẠT. Giải thích công nghệ tương lai có tin, 40 đến 45 giây, kết `chot`. Không có việc làm ngay (người dùng không phải bật gì) nên không được lưu nhiều; xếp sau hai đề tài kia. Tin từ 21/12, đến nay 9 ngày: còn trong 14 ngày nhưng đang nguội. Bộ A đọc 16/12/2026, đủ 14 ngày: nhắc chủ gửi số mới.

**Điều kiện (phải làm đúng khi viết, người duyệt kịch bản kiểm lại):**
1. Dẫn bài Engineering at Meta 21/12/2026 làm nguồn chính (mức T) trong `research.md`; không viết "chưa có thông báo chính thức".
2. Câu 1 hỏi về tin nhắn mã hóa nói chung, ví dụ "Chào các bạn, tin nhắn đã mã hóa đầu cuối rồi, sao WhatsApp vẫn phải đổi sang kiểu mã hóa chống máy tính lượng tử?". Không nói Zalo hay Messenger đã có hoặc chưa có (chưa mở nguồn).
3. Viết đúng chủ thể và phạm vi: Meta nói bắt đầu với tin nhắn chat riêng, trên điện thoại và web, sẽ mở rộng trong nửa đầu năm 2027. Không nói "chỉ trên iPhone", không nói nhóm chat hay cuộc gọi đã có. "Không cần bật gì" chỉ nói kèm "theo MacRumors" hoặc bỏ.
4. Câu bất ngờ "ghi lại hôm nay, mở sau" dùng đúng ý Meta, đặt ở câu 3 hoặc câu 4 (giây 8 đến 12). Không đưa năm máy tính lượng tử phá được mã hóa (Meta không ghi năm); 2027 là hạn Meta tự đặt cho việc chuyển đổi, không phải năm máy lượng tử ra đời.
5. Kể như giải thích, không dọa: không dùng chữ "hacker", "kẻ gian đang đọc trộm", không bảo người xem đổi app hay làm gì. Có một hình ảnh so sánh xuyên bài (ví dụ thư niêm phong bằng ổ khóa, người ta cất cả chồng thư chờ có chìa vạn năng), không thêm ẩn dụ thứ hai.
6. Không nhắc iMessage PQ3 hay Signal trong lời đọc nếu chưa mở trang chính thức của Apple, Signal.
7. Hình 3 giây đầu: tay người đang nhắn tin trên điện thoại, màn hình sáng có bong bóng chat trơn màu trung tính (không xanh lá kiểu WhatsApp, không nền hoa văn, không logo), một biểu tượng ổ khóa vẽ bằng code nổi trên bong bóng; chữ chèn bằng code.
8. Không logo WhatsApp, Meta trên hình; không chép giao diện WhatsApp (thanh trên, nút, nền). Màn hình chat vẽ bằng `mockup.py` ở bố cục chung.
9. Câu nói máy tính lượng tử dùng ảnh Commons đúng tệp (ghi tên tệp, tác giả, giấy phép), không dùng hình AI rồi gọi là máy của IBM hay Google; nếu ảnh có chữ tên hãng thì chỉ dùng khi lời đọc không nói máy đó của ai, hoặc cắt khung bỏ chữ.
10. Không hình người trùm mũ, đầu lâu, màn hình mã xanh chạy kiểu "hacker". Cảnh "ghi lại" là đồ họa code: khối tin nhắn khóa kín bay vào một chiếc tủ lưu trữ, nhãn năm chèn bằng code.
11. Trước khi viết: chạy `tai_nguyen.py --du-hinh`, từ 15 hình khác nhau, mỗi câu một cảnh khớp lời; ghi số clip Gemini 10 giây và mỗi clip dùng đủ 10 giây.

Kết luận đề tài: ĐẠT  (có điều kiện, xếp thứ ba: có nguồn chính Meta 21/12/2026; câu hỏi phải về tin nhắn mã hóa nói chung vì người Việt ít dùng WhatsApp; kể cơ chế, không thành cảnh báo hacker)
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

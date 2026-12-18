# Duyệt kịch bản: usb-16tb-reel (bản dựng lại 18/12/2026 theo kịch bản mới của Claude bên kênh)

Mã kịch bản: ec5039f6c9
Ngày duyệt: 18/12/2026
Người duyệt: Claude mây (không có phiên mây riêng: Claude Code ở máy dựng duyệt lại bản của Claude bên kênh, theo chỉ thị của chủ 18/12/2026 "Gửi máy dựng"; bản kênh đã tự duyệt thêm hai vòng)

Mức độc lập thấp hơn một phiên khác: người viết và người duyệt lại đều là Claude; người duyệt lại tự đọc lại nguồn N1 đến N5 (`research.md`) trước khi duyệt. Chủ nên nghe và xem bản giao.

Kết luận: ĐẠT

**Bản của Claude bên kênh giữ trong tin nhắn chuyển sang; bản dựng trước (mã 6c9134e93c, đã giao ở `output/usb-16tb-reel-20261218-2`) giữ ở commit `6057b53`.** Bản này khác bản kênh ở hai chỗ:
1. **Câu 2: "chép thử" thay cho "chép đầy thử"** (và tiêu đề giữ "chép thử"). Lý do: bài nguồn N1 (simfree-life) nói tác giả thử mức 16 TB nhưng không nói rõ đã chép đầy 16 TB hay chưa (`research.md`, giới hạn 2). Câu 7 và câu kết "chép đầy" là cách dùng H2testw (N4), giữ nguyên chữ của kênh. Nếu chủ muốn đúng chữ "chép đầy thử" của kênh thì phải đọc lại giọng (khoảng 1000 credit).
2. **Câu 1: clip AI cắm USB đứng đầu, clip kho người lướt mua hàng đứng thứ hai** (từ "mua USB", khoảng giây 1,7), đảo thứ tự so với bản kênh. Lý do: `check.py` chặn (HỎNG) khi hình giây 0 là clip kho. Cả hai hình vẫn nằm trong 3 giây đầu.
Còn lại giữ nguyên chữ lời đọc của kênh (câu 1 đến 8 và câu kết); `aiv_usb_ban` dùng giây 4 đến 10 của video Gemini thay vì 0 đến 10 để khúc cắt (khoảng 3 giây) thấy tay gạt USB.

Vòng 1: đọc từng câu so với nguồn (N1 đến N5). Câu 2 con số 57,9 GB đúng N1, "một trang công nghệ Nhật Bản" hơi cao hơn sự thật (blog cá nhân về SIM, thiết bị; `research.md`, giới hạn 1), giữ vì ngắn. Câu 3 "ở Việt Nam, bài thử trên VnReview" chỉ nơi đăng bài, N2 không nêu sàn nào. Câu 4 "con chip bị sửa" đúng độ chắc (N1 suy luận, N2 và N3 nói firmware/controller).
Vòng 2: đọc lại cả bài như người lạ, xem khung bản nháp; xem 5 khung của từng clip Gemini sau khi cắt. Không còn chỗ sai nghĩa phải sửa.

## Cả bài

1. **Câu hỏi của người xem:** "Có nên mua USB 16 TB giá rẻ trên sàn không, nó chứa được thật bao nhiêu?" Câu 1 hỏi đúng, câu 2 trả lời ngay bằng con số.
2. **Bất ngờ:** (a) câu 2, USB ghi 16 TB chép thử chỉ giữ được 57,9 GB; (b) câu 6, máy vẫn báo xong dù tệp không được lưu. Ví von cuốn sổ 16.000 trang / 58 trang (câu 5).
3. **Đặc thù:** con số thật (57,9 GB, mười chiếc một nửa), tên công cụ (H2testw), việc làm cụ thể (chép đầy rồi đọc lại).
4. **Một mạch:** chào và hỏi, trả lời kèm số, góc Việt Nam, cơ chế, ví von, hậu quả, cách kiểm, kết lưu. Không câu thừa.
5. **Kết:** `ket='luu'`, câu kết chứa "lưu", không hỏi, không xin thích hay chia sẻ.
6. **Tiêu đề khớp:** "USB 16 TB giá rẻ: chép thử, chỉ giữ được 57,9 GB" khớp câu 2; thân bài nói chip khai dung lượng giả (câu 4), máy vẫn báo xong (câu 6), Mac dùng F3 (N3, N5).
7. **Nói đúng độ chắc:** bài thử một chiếc, một blog (2024); không nói mọi USB 16 TB đều thế; không nêu giá, sàn, hãng.
8. **Điểm yếu nói thẳng:** đề tài gần "cảnh báo lừa đảo" và "đồ gia dụng" (`de-tai.md`); hình AI chỉ minh họa, không phải chiếc USB bị thử.

## 3 giây đầu

1. Câu 1 nói: "Chào các bạn, bạn có định mua USB 16 TB giá rẻ trên sàn không?" (khoảng 4 giây). Có lời chào ngắn rồi vào ngay câu hỏi.
2. Chữ trên hình: chỉ phụ đề, không tiêu đề lớn.
3. Hình 0,1s / 1,5s / 3s: clip AI tay cắm USB vào laptop / cùng clip, USB vào cổng / clip kho người lướt mua hàng trên điện thoại (từ khoảng 1,9 giây). Đã xem khung thật (`preview.py`).
4. Nghe và nhìn cùng một ý: câu 1 nói USB và mua trên sàn; hình có chiếc USB rồi người mua trên điện thoại.
5. Câu 1 bắt đầu bằng lời chào người xem: "Chào các bạn, bạn có định mua USB 16 TB giá rẻ trên sàn không?"

## Đọc như người chỉ nghe (mục 5A)

Đã che hình, đọc riêng từng câu (8 câu và câu kết): không câu nào phải nhìn hình mới hiểu; không từ chỉ trỏ mơ hồ ("thế này", "cái này", "như vậy"; `check.py` không báo). Một lưu ý nhỏ, không HỎNG: câu 4 "khai con số giả" chỉ nói rõ là dung lượng nhờ các câu 2 và 3 liền trước, không nhờ hình; kênh đã thêm chữ "USB" vào các câu 5, 6, 7 cho nghe riêng vẫn hiểu.

## So với số liệu của trang

Số lấy từ `so-lieu-trang.md` (bộ A, đọc 16/12/2026, 2 ngày; cỡ mẫu 200 đến 400 lượt xem mỗi reel, chỉ thấy xu hướng).
- Bài giữ tốt nhất (44% giữ 3 giây) mở bằng tay thật cầm điện thoại. Reel này mở bằng ảnh AI tay cắm USB vào laptop, có chuyển động, hình đổi trong 2 giây đầu.
- Hai bài thấp nhất (17%, 21%) mở bằng hình vẽ phẳng hoặc cận không thấy vật; reel này không mở bằng hình vẽ code.
- Câu 1 dài 15 từ (máy gợi ý dưới 16 từ, đạt); video dài khoảng 55 giây, bài dài 55 giây bị bỏ nhiều ở giây 3 đến 4: chưa có số cho dạng "cảnh báo hàng giả" trên trang, nói thẳng là đang đoán.

## Từng câu

| Câu | Lỗi | Sửa |
|---|---|---|
| 2 | "chép đầy thử" không có trong N1 | đã sửa thành "chép thử" (xem trên) |
| 4 | "con số giả" chỉ rõ nhờ câu liền trước | lưu ý, không HỎNG; nếu viết lại có thể nói "dung lượng giả" |

## Hình

24 hình khác nhau (xem `research.md`). Hình Gemini (11 clip, 2 ảnh): đã cắt bỏ logo bằng cắt khung, tắt tiếng clip, mở xem từng hình và 5 khung mỗi clip: không sót logo, không chữ đọc được, không mất nội dung chính. Hình AI chỉ minh họa, không làm bằng chứng. Khi đăng phải bật nhãn "Thông tin về AI".

# Duyệt kịch bản: usb-16tb-reel

Mã kịch bản: 647c394125
Ngày duyệt: 18/12/2026
Người duyệt: Claude mây (không có phiên mây riêng: Claude Code ở máy dựng duyệt lại bản của Claude bên kênh, theo chỉ thị của chủ ngày 18/12/2026 "tự duyệt nội dung 2 vòng theo skill, đạt thì dựng luôn")

Mức độc lập thấp hơn một phiên khác: người viết (Claude bên kênh) và người duyệt lại (Claude Code) đều là Claude; nhưng người duyệt lại tự đọc lại nguồn trước khi duyệt. Chủ nên nghe và xem bản giao.

**Bản gốc của Claude bên kênh (mã 450c637a01, kết luận ĐẠT) giữ ở commit `df80195`.** Bản này khác bản gốc ở các chỗ sau, đều do nguồn:
- **57,9 GB → 57,6 GB** (lời đọc, phụ đề, tiêu đề, chú thích, hình vẽ). Bản gốc dẫn "simfree-life 16/11/2024", không tìm thấy trang đó; trang Nhật đã đọc (AKIBA PC Hotline!, 24/5/2023) ghi 57,6 GB (`research.md` N1).
- **"chép đầy thử" → "chép thử"** ở câu 2 và tiêu đề: bài thử chỉ ghi 64 GB bằng H2testw, không chép đầy 16 TB.
- Thêm `research.md`, `de-tai.md`; bổ sung `tai-nguyen.json` (mô tả hình, "can", "dong") cho đúng định dạng máy kiểm; hai cảnh vẽ code ở `doc/canh/usb_16tb.py`; hình AI lấy từ bộ đã chuẩn bị vì Cloudflare hết hạn mức trong ngày; `ai_so_bia` là ảnh Commons CC0, `aiv_lat_so` là clip kho (khóa giữ tên cũ).
Lời đọc các câu còn lại (3 đến 8) **giữ nguyên chữ của bản gốc**.

Vòng 1: đọc từng câu so với nguồn đã tự đọc lại (AKIBA, VnReview, SlashGear, heise). Sửa hai chỗ trên. Câu 3 ("Ở Việt Nam, bài thử trên VnReview") giữ: VnReview không nêu sàn nào nên không nói "mua ở Việt Nam". Câu 4 "con chip ... bị sửa": nguồn nói firmware/controller, lời nói gọn "con chip", chấp nhận (ghi ở `research.md`, giới hạn 3).
Vòng 2: đọc lại cả bài như người lạ, xem khung bản nháp không tiếng (`output/_nhap/usb-16tb-reel/xem-thu.jpg`, 9 khung) và hình hai cảnh code. Không còn chỗ sai nghĩa hay mơ hồ phải sửa.

## Cả bài

1. **Câu hỏi của người xem:** "USB 16 TB giá rẻ trên sàn, cắm vào máy vẫn báo đủ 16 TB, vậy có phải hàng thật không?" Câu 1 hỏi đúng, câu 2 trả lời ngay ("thường là không") rồi đưa con số.
2. **Bất ngờ:** (a) câu 2, 16 TB mà chép thử chỉ giữ được 57,6 GB; (b) câu 6, máy vẫn báo chép xong dù tệp không được lưu. Ví von cuốn sổ 16.000 trang / 58 trang (câu 5) là hình ảnh so sánh.
3. **Đặc thù:** con số thật (57,6 GB, 10 chiếc một nửa), tên công cụ (H2testw), việc làm cụ thể (chép đầy rồi đọc lại). Đề tài khác không dùng lại được.
4. **Một mạch:** hỏi, trả lời kèm số, góc Việt Nam, cơ chế, ví von, hậu quả, cách kiểm, kết lưu. Không câu thừa.
5. **Kết:** `ket='luu'`, câu 8 chứa "lưu", không hỏi, không xin thích hay chia sẻ.
6. **Tiêu đề khớp:** "USB 16 TB giá rẻ: chép thử, chỉ giữ được 57,6 GB" khớp câu 2; thân bài nói chip khai dung lượng giả (câu 4), máy vẫn báo xong (câu 6), Mac dùng F3.
7. **Nói đúng độ chắc:** "thường là không" (một bài thử); không nêu giá tiền, sàn, hãng, người bán; không dọa.
8. **Điểm yếu nói thẳng:** đề tài gần "cảnh báo lừa đảo" và "đồ gia dụng" (`de-tai.md`); ổ được thử ở Nhật là SSD di động 16 TB giá khoảng 1 vạn yên, lời đọc nói "một chiếc" và hình nói "USB"; bài thử năm 2023.

## 3 giây đầu

- **Nói gì:** câu 1 (11 từ, khoảng 3,3 giây): "USB 16 TB giá rẻ, máy báo đủ, có thật không?" Không chào.
- **Chữ trên hình:** chỉ phụ đề và logo; không tiêu đề đè.
- **Hình ở các mốc** (đã xem khung bản nháp): 0 đến 1,8 giây clip AI tay cắm chiếc USB vào laptop (cận cảnh, chuyển động); từ 1,8 giây clip kho cổng USB (tối, hơi mờ); khoảng 3,4 giây chuyển sang câu 2 với clip AI chép file rồi ảnh USB.
- **Điểm yếu nói thẳng:** clip kho cổng USB khá tối và mờ ở khung xem thử; hình đầu (tay cắm USB) đúng vật câu 1 hỏi.

## So với số liệu

Số liệu ở `duyet-kich-ban/references/so-lieu-trang.md`, đọc theo bản mới nhất trong repo (cỡ mẫu nhỏ, chỉ là xu hướng); không tra lại trong phiên này.

1. **Mở đầu giống bài nào:** hình mở là tay cầm USB cắm vào máy (cảnh đúng đề tài, có chuyển động), không phải khung tối đứng yên.
2. **Độ dài:** 8 câu, 168 từ, khoảng 53 giây: **dài hơn** gợi ý 35–45 giây, dưới trần 60 giây. Không cắt vì câu 3 (góc Việt Nam) và câu 7 (cách kiểm) là phần có giá trị làm theo được; ghi vào báo cáo.
3. **Chỗ bất ngờ:** con số 57,6 GB ở giây 4 đến 8, sớm (mốc 8–12 giây của bộ B).
4. **Dạng:** giải thích kèm mẹo làm ngay, kết mời lưu. Không xin chia sẻ hay bình luận.

## Từng câu

| Câu | Kết luận | Ghi chú |
|---|---|---|
| 1 | đạt | mở bằng câu hỏi của người mua, 11 từ, không chào |
| 2 | đạt | có nguồn N1; "thường là không" đúng độ chắc; số đọc "năm mươi bảy phẩy sáu gigabyte" |
| 3 | đạt | nguồn N2; không nói sàn nào |
| 4 | đạt | nguồn N2, N3; gọn "con chip" (đã ghi giới hạn) |
| 5 | đạt | ví von, số từ N1 |
| 6 | đạt | nguồn N2 (không lưu, máy vẫn báo xong), N3 (ghi đè) |
| 7 | đạt | nguồn N4 (miễn phí, ghi đầy rồi đọc lại), N1 |
| 8 | đạt | lời kêu gọi lưu, dặn thử trước |

Kết luận: ĐẠT
Người duyệt: Claude mây

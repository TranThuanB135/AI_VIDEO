---
name: prompt-video-chi-tiet
description: Dùng khi viết prompt tạo video hoặc ảnh AI (Gemini Pro, Google Flow) cho reel kênh Dealy, trước khi bấm tạo bất kỳ clip nào.
---

# Viết prompt video chi tiết, tạo một lần là đúng
Người dùng dặn: prompt phải kỹ lưỡng, không làm đi làm lại tốn credit, cảnh cần 3 giây thì tạo 3 giây. Mỗi lần tạo lại là một lỗi của prompt, không phải của công cụ.

## 0. Nghĩ bối cảnh trước khi viết (chủ 21/12/2026, bắt buộc)
Với MỖI câu đọc: viết ra (a) câu nói gì, (b) cảnh đó ngoài đời trông thế nào: ai, ở đâu, đang làm gì, (c) có cần người không (chỉ khi câu nói về người dùng; cảnh về vệ tinh, sóng, tốc độ, bản đồ thì chủ đề là hình, không chèn Nhi, Khoa),
(d) nếu có điện thoại hoặc máy tính đang dùng: **màn hình đang sáng và hiện loại nội dung hợp câu** (ví dụ bản đồ, biểu đồ, trang tin, cuộc gọi video), không bao giờ cảnh gõ phím mà màn hình đen; chữ và số cụ thể sẽ chèn khi dựng (`phu_hinh.py`),
(e) hình có cho thấy ĐÚNG thứ câu nói không. Lập bảng này (`khop_hinh.py --ke-hoach`), cho subagent duyệt (`doi-chieu-truoc.md`) rồi mới viết prompt và tạo clip. Cảnh không khớp thì không tạo.
**Không bỏ phí:** mỗi clip 10 giây dự định phủ những câu nào, giây nào, cho cả 10 giây đều có chỗ dùng; tính xong mới tạo.

## 1. Tính độ dài trước khi viết
- Lấy độ dài từng cảnh từ lời đọc đã thu (khe thời gian thật của câu), cộng 0,3 giây cho chuyển cảnh.
- Flow: tạo đúng độ dài cảnh cần (3 giây thì 3 giây). Gemini Pro: clip dài 10 giây, chỉ gộp các cảnh cùng người, cùng phòng.
- Clip phải dài ít nhất bằng khe nó lấp. Không để engine giữ khung cuối, vì đó là nguyên nhân video bị giật.

## 2. Mỗi prompt chỉ một hành động chính
- Một clip ngắn chỉ tả một việc rõ ràng (ví dụ: đầu ngón cái đặt hẳn lên giữa nút sườn phải và ấn giữ). Không gộp hai việc như "ấn nút rồi màn hình sáng" vào 3 giây.
- Tả hành động bằng vị trí cụ thể: ngón nào, đặt ở đâu, chạm vào gì, máy quay nhìn từ góc nào, cái gì phải thấy rõ trong khung.

## 3. Khối chi tiết giống thật (luôn có)
- STYLE: phim người thật, máy quay full-frame, ống kính 35mm f/2.8, 24 fps, nhòe chuyển động tự nhiên, hạt phim mịn. Không 3D, CGI, hoạt hình.
- TAY: đủ 5 ngón mỗi tay, móng tay rõ, nếp da ở khớp, cầm máy tự nhiên, cử động chậm.
- DA, TÓC, VẢI: lỗ chân lông, sợi tóc rời, nếp vải len hoặc cotton. Không da nhựa.
- ĐIỆN THOẠI: đúng dáng đời máy (số ống kính, vị trí cụm camera, khung, độ dày), không cong méo giữa các khung. Máy như thật là được (tai thỏ, lỗ camera, Dynamic Island đều được); chỉ cấm logo và tên hãng trên máy (chủ 22/12/2026).
- ÁNH SÁNG: một nguồn sáng rõ, bóng đổ mềm, phản chiếu kính và kim loại thật.
- NHÂN VẬT: tả cùng một người cho mọi clip của một reel (tuổi, tóc, áo).

## 4. Danh sách cấm (luôn có)
Logo thương hiệu thật, chữ giả, chữ Trung, ngón thừa hoặc thiếu, cổ tay xoắn, vật trôi nổi, mặt hoặc tay biến dạng giữa các khung, người thừa.

## 5. Rà prompt trước khi bấm
Đọc lại và trả lời từng câu, câu nào "không" thì sửa prompt, chưa bấm:
1. Độ dài clip có bằng hoặc dài hơn khe cảnh cần không?
2. Clip chỉ có một hành động chính không?
3. Thứ người xem phải thấy (ngón cái trên nút, viền sáng, mặt lưng máy) có được tả là "thấy rõ trong khung" không?
4. Có đủ khối chi tiết giống thật và danh sách cấm không? Màn hình thiết bị (nếu có) có nội dung hợp câu, không tối, không trống?
4b. Cảnh có cho thấy đúng thứ câu đọc nói không (đã qua `doi-chieu-truoc.md`)? Cả 10 giây của clip đã có chỗ dùng trong kế hoạch?
4c. Mọi điều kiện về hình trong `de-tai.md` (mục "Điều kiện") liên quan cảnh này đã viết thành chữ trong prompt chưa? Thiếu một điều thì không bấm, kể cả khi tạo lại một clip (`video-ngan` 0c luật 5b, chủ 22/12/2026).
5. Điện thoại có tả đúng đời máy kịch bản nói không (ví dụ iPhone 15 thường là 2 ống kính)?
Lưu prompt cuối vào thư mục dự án trước khi tạo, để máy nào cũng đọc được.

## 6. Tạo và kiểm
- Báo người dùng số clip và số credit một lần, chờ đồng ý.
- Mỗi prompt tạo đúng một lần.
- Kiểm khung đầu, giữa, cuối: tay, mặt, điện thoại, chữ, logo, và hành động chính có đúng không.
- Clip trượt: không tự tạo lại. Báo người dùng lỗi gì và tốn bao nhiêu credit nếu làm lại, chờ họ quyết.

## 7. Ghi bảng tải
Ghi vào thư mục dự án: thứ tự tải, tên file đích, đoạn giây dùng được, đoạn có lỗi cần cắt hoặc làm mờ, số credit trước và sau.

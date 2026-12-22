# Danh sách cảnh bạn tự quay màn hình: reel Siri AI tiếng Việt

19 đoạn quay màn hình, mỗi đoạn 3–5 giây là đủ (quay dư 1–2 giây hai đầu cho dễ cắt).
Cả buổi quay khoảng 20–30 phút.

## Chuẩn bị một lần

1. **Máy:** iPhone 15 Pro trở lên, đã lên **iOS 27.3**, Siri AI đã bật bằng tiếng Việt
   (ngôn ngữ iPhone và ngôn ngữ Siri đều là Tiếng Việt). Cảnh 9–14 quay **trước hoặc trong lúc** bật,
   nên nếu máy chưa bật thì quay theo thứ tự cảnh 9 → 14 trước, rồi mới quay các cảnh còn lại.
2. **Tắt thông báo:** bật Tập trung > Không làm phiền để không có tin nhắn bật lên giữa chừng.
3. **Pin và giờ:** pin trên 50%, giờ trên thanh trạng thái để bình thường.
4. **Riêng tư:** cảnh có email, tin nhắn, tệp, ảnh sẽ lộ tên người và nội dung. Dùng nội dung của chính bạn
   mà bạn chịu đăng (ví dụ tự gửi cho mình một email "Vé xe Tết", tự nhắn cho mình một tin), hoặc nhờ
   một người nhà đồng ý. Không để lộ số điện thoại, địa chỉ, số tài khoản.
5. **Ảnh cho album:** cần sẵn vài tấm ảnh chụp ở cùng một nơi (ví dụ Đà Lạt, Vũng Tàu, quê nhà).
   Trong các câu lệnh dưới đây, thay "Đà Lạt" bằng nơi bạn thật sự có ảnh.
6. **Cách quay:** vuốt mở Trung tâm điều khiển > nút Ghi màn hình (hình tròn). Không cần bật micro:
   video dùng giọng đọc riêng, tiếng trong đoạn quay bị bỏ.
7. **Gọi Siri:** giữ nút sườn rồi nói (hoặc nói "Siri ơi"/"Hey Siri" nếu đã cài). Nói chậm, rõ, đủ câu.
8. **Khung hình:** màn hình iPhone dài hơn khung 9:16 nên phần trên cùng và dưới cùng có thể bị cắt.
   Để chữ quan trọng ở khoảng giữa màn hình.

## Đặt tên và để file ở đâu

- Mỗi đoạn một file, **đặt đúng tên** ở cột "Tên tệp", đuôi `.mp4` hoặc `.mov` đều được.
- Chép vào: `D:\AI_VIDEO\siri-tieng-viet-reel\assets\clips\`
- Lấy file từ iPhone sang máy Windows: cắm cáp và chép từ thư mục DCIM, hoặc gửi qua Zalo/Google Drive
  ở chế độ **giữ chất lượng gốc** (gửi kiểu ảnh thường sẽ bị nén mờ).
- Cắt bớt đầu đuôi không bắt buộc: trong `script.py` có thể thêm `ss=<giây>` vào cut để bỏ đoạn đầu.

## Các cảnh

| # | Tên tệp | Câu | Màn hình và thao tác | Nói gì với Siri | Giây | Nếu không được |
|---|---|---|---|---|---|---|
| 1 | `q_siri_lenh_album` | 1 | Đang ở Màn hình chính. Giữ nút sườn gọi Siri, nói lệnh, để yên tới khi chữ lệnh hiện đủ và Siri bắt đầu làm | "Gom ảnh chụp ở Đà Lạt vào một album mới tên là Đà Lạt" | 4–6 | Nếu Siri không tạo được album: thử "Tìm ảnh chụp ở Đà Lạt" và báo mình để sửa câu 1, câu 10 thành "tìm ảnh" |
| 2 | `q_album_moi` | 1 | Mở ứng dụng Ảnh > Bộ sưu tập/Album, chạm album vừa tạo, thấy lưới ảnh | (không nói) | 3–4 | Quay kết quả tìm ảnh thay cho album |
| 3 | `q_phien_ban_ios` | 2 | Cài đặt > Cài đặt chung > Giới thiệu, dừng ở dòng **Phiên bản iOS** (27.3) | (không nói) | 3 | |
| 4 | `q_tim_email` | 3 | Gọi Siri, nói lệnh, để yên tới khi Siri hiện danh sách email | "Tìm các email về vé xe Tết" (thay bằng chủ đề email bạn có) | 4–5 | Nếu không có email nào, ghi lại câu Siri trả lời và báo mình |
| 5 | `q_tim_tep` | 3 | Gọi Siri, nói lệnh, để yên tới khi hiện tệp | "Tìm tệp PDF mình lưu tuần này" | 4–5 | Báo mình để bỏ chữ "tệp" khỏi câu 3 |
| 6 | `q_siri_chu_tieng_viet` | 4 | Gọi Siri, nói một câu dài có nhiều dấu, chờ chữ hiện đủ, rõ dấu | "Nhắc mình gọi điện cho mẹ lúc tám giờ tối nay" | 3–4 | |
| 7 | `q_dang_tai_ios` | 5 | Cài đặt > Cài đặt chung > Cập nhật phần mềm **lúc đang tải hoặc đang cài** bản cập nhật | (không nói) | 3 | Máy đã cập nhật xong thì quay màn hình Cập nhật phần mềm báo đã cập nhật; mình đổi cut |
| 8 | `q_ten_kieu_may` | 6 | Cài đặt > Cài đặt chung > Giới thiệu, dừng ở dòng **Tên kiểu máy** | (không nói) | 3 | |
| 9 | `q_cap_nhat_phan_mem` | 7 (bước 1) | Từ trang Cài đặt chạm Cài đặt chung > Cập nhật phần mềm, thấy iOS 27.3 | (không nói) | 3–4 | |
| 10 | `q_ngon_ngu_may` | 7 (bước 2) | Cài đặt chung > **Ngôn ngữ & vùng**, thấy Ngôn ngữ ưu tiên là **Tiếng Việt** ở trên cùng | (không nói) | 3 | |
| 11 | `q_ngon_ngu_siri` | 7 (bước 2) | Trong mục Siri (hoặc Apple Intelligence & Siri), chạm **Ngôn ngữ**, thấy **Tiếng Việt** được chọn | (không nói) | 3 | |
| 12 | `q_muc_siri` | 8 (bước 3) | Ở trang Cài đặt, cuộn tới và chạm vào **Siri** (hoặc Apple Intelligence & Siri) | (không nói) | 2–3 | |
| 13 | `q_bat_siri_ai` | 8 (bước 3) | Chạm nút bật Siri AI (theo trang hỗ trợ của Apple bản tiếng Anh tên là "Try Siri AI (Beta)"), màn hình hướng dẫn hiện ra | (không nói) | 3–4 | Máy đã bật sẵn thì quay trang Siri thấy Siri AI đang bật |
| 14 | `q_tai_du_lieu` | 8 | Màn hình Siri AI đang tải / đang chuẩn bị | (không nói) | 3 | Đã tải xong thì bỏ qua, báo mình để thay cut |
| 15 | `q_hen_gio` | 9 | Gọi Siri, nói lệnh, chờ Siri hiện đồng hồ hẹn giờ | "Hẹn giờ năm phút" | 3 | |
| 16 | `q_bao_thuc` | 9 | Gọi Siri, nói lệnh, chờ Siri hiện báo thức | "Đặt báo thức sáu giờ sáng mai" | 3 | |
| 17 | `q_tim_tin_nhan` | 10 | Gọi Siri, nói lệnh, chờ Siri hiện tin nhắn | "Tìm tin nhắn có địa chỉ quán cà phê" (thay bằng tin bạn có) | 4–5 | Báo mình để đổi câu 10 |
| 18 | `q_album_ket` | 10 (hình cuối) | Mở lại album ở cảnh 2, lướt chậm qua vài ảnh | (không nói) | 3–4 | |
| 19 | `q_siri_cho_lenh` | thẻ cuối | Giữ nút sườn gọi Siri, để viền sáng chờ lệnh, **không nói gì** 3 giây | (không nói) | 3 | |

## Ghi chú

- Tên menu tiếng Việt ở cảnh 10–13 là theo báo trong nước và trang hỗ trợ Apple bản tiếng Anh; mình chưa thấy
  màn hình tiếng Việt thật. Nếu trên máy bạn tên khác (ví dụ "Apple Intelligence & Siri" thay cho "Siri"),
  cứ quay đúng như máy hiện, rồi báo mình tên thật để sửa câu 8 cho khớp.
- Nếu đoạn quay không thấy giao diện Siri (một số bản iOS ẩn Siri khỏi bản ghi màn hình), báo mình ngay:
  khi đó các cảnh Siri phải đổi cách làm.
- Khi Apple báo hết lượt Siri AI trong ngày, chờ sang ngày rồi quay tiếp các cảnh có Siri.

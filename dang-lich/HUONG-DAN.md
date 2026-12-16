# Đăng Reels theo lịch cho trang Dealy (bản thử: chỉ dry-run)

Bản này **chưa đăng được gì thật**. Nó quản hàng đợi, xếp giờ và in ra đúng các lời gọi API sẽ gửi. Không import thư viện mạng, không đọc token, không mở `Keys\`.

## Luồng làm việc

```
python run.py ../<chu-de> --only deliver     # (bộ dựng) giao vào output\<chu-de>-<yyyymmdd>
python -X utf8 dang-lich\dang_lich.py them output\<chu-de>-<yyyymmdd>
        -> kiểm có 1 mp4, srt, title.txt, chưa có -done, chạy doc\fbcheck.py; thêm với duyet=false
(chủ dự án xem video, rồi TỰ SỬA "duyet": true trong dang-lich\hang-doi.json)
python -X utf8 dang-lich\dang_lich.py xep [--chi-xem]    # xếp giờ theo gio-vang.json cho mục duyet=true
python -X utf8 dang-lich\dang_lich.py xem
python -X utf8 dang-lich\dang_lich.py dang --dry-run [--id <id>]   # in lời gọi sẽ gửi; thiếu --dry-run thì từ chối
(sau này: đăng thật)  ->  trang_thai = da-hen
python -X utf8 dang-lich\dang_lich.py danh-dau-da-dang <id> [--chi-xem]   # đổi thư mục thêm -done
```

Tùy chọn chung `--hang-doi <tệp>` và `--gio-vang <tệp>` (đặt trước tên lệnh) để thử trên bản sao.

Quy tắc: công cụ **không bao giờ đặt `duyet=true`**; `xep` chỉ xếp mục duyet=true; `dang` bỏ qua mục duyet=false hoặc chưa `da-xep`. Giờ là giờ Việt Nam (UTC+7). `xep` chừa tối thiểu 30 phút từ bây giờ và tối đa 28 ngày (API: hơn 10 phút, trong 29 ngày), tôn trọng `toi_da_moi_ngay` và `khoang_cach_toi_thieu_phut`.

**`gio-vang.json` đang là giá trị giữ chỗ**, không phải số liệu thật. Khi có bảng thật, thay cả tệp. Điền thêm `trang.page_id` (mã số trang, không phải bí mật).

## Cảnh báo quan trọng về độ dài

Tài liệu API Reels ghi thời lượng **3 đến 90 giây**, trong khi skill video-ngan cho phép tới 140 giây. Video dài hơn 90 giây sẽ bị `dang --dry-run` báo LỖI và không đăng được qua API; hẹn tay bằng Meta Business Suite (chưa xác nhận giới hạn độ dài ở đó) hoặc cắt ngắn. Ví dụ: `meta-microsoft-sap-v5-reel-20261216` dài 119 giây.

## Việc người dùng tự làm để có quyền đăng (chưa ai làm hộ được)

1. Vào developers.facebook.com, đăng nhập tài khoản **quản trị trang Dealy**, tạo ứng dụng (loại Business). Giữ ứng dụng ở **chế độ Development**; tài liệu Pages API nói ứng dụng này xin được mọi quyền từ người có vai trò trong ứng dụng, và App Review chỉ bắt buộc khi ứng dụng "go live" cho người ngoài. Với trang của chính mình, nhiều khả năng không cần App Review (chưa xác nhận bằng thử thực tế).
2. Cấp cho ứng dụng 3 quyền: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`. Tài khoản phải làm được tác vụ `CREATE_CONTENT` trên trang.
3. Lấy **user token dài hạn**, rồi gọi `/{user-id}/accounts` để nhận **Page access token** của trang Dealy (theo https://developers.facebook.com/docs/facebook-login/guides/access-tokens/get-long-lived). Tài liệu nói Page token dài hạn "không có ngày hết hạn" nhưng vẫn có thể bị vô hiệu (đổi mật khẩu, gỡ quyền, ...). Kiểm bằng công cụ Access Token Debugger của Meta. Phương án thay thế: token của System User trong Business Manager (chưa kiểm).
4. **Lưu token ngoài repo**: biến môi trường người dùng của Windows (`setx FB_PAGE_TOKEN "..."` trong một cửa sổ riêng, rồi mở cửa sổ mới), hoặc một tệp ngoài `D:\AI_VIDEO` (ví dụ `%USERPROFILE%\.dealy\fb-token.txt`) chỉ tài khoản của bạn đọc được. Không dán vào chat, không để trong thư mục dự án, không commit. Tên biến dự kiến: `FB_PAGE_TOKEN`; mã trang để trong `gio-vang.json`.
5. Gửi cho Claude **chỉ** mã trang (Page ID) và thông báo "đã có token"; không gửi chính token.

## Dự phòng: hẹn tay bằng Meta Business Suite (dùng được ngay, không cần token)

Chi tiết giới hạn của Business Suite (khoảng hẹn tối thiểu/tối đa, độ dài tối đa) **chưa xác nhận được** từ tài liệu chính thức (trang Trung tâm trợ giúp không đọc được tự động). Cách làm theo mô tả của các bài hướng dẫn ngoài: mở Meta Business Suite, chọn trang Dealy, Planner (Kế hoạch) hoặc nút Tạo Reel, tải mp4 lên, dán `title.txt` làm chú thích, chọn ảnh bìa, nhãn "Thông tin về AI" bật hay không do chủ quyết (skill ghi chốt 10/12: không bật), chọn **Lên lịch** và đặt ngày giờ (múi giờ theo múi giờ của trang). Lấy giờ từ `dang_lich.py xep` hoặc `xem`, rồi chạy `danh-dau-da-dang` sau khi bài lên.

## Việc còn lại để bật đăng thật

- Chủ dự án có Page access token và Page ID, và **duyệt** việc viết code đăng thật.
- Viết `dang --that` dùng đúng 4 bước đã in ở dry-run (`start`, tải lên `rupload.facebook.com`, `finish` với `video_state=SCHEDULED` và `scheduled_publish_time`, hỏi trạng thái), đọc token từ biến môi trường, không bao giờ in token, không đăng lại khi lỗi mạng giữa chừng, tự giới hạn 30 bài/24 giờ.
- Chốt các điểm chưa xác nhận: `upload_phase` kết thúc là `finish` hay `complete`; tham số ảnh bìa; số phiên bản Graph API; xử lý video trên 90 giây; có cần App Review cho trang của chính mình hay không.
- Thử một lần trên bài hẹn giờ thật, kiểm trong Business Suite rằng bài hiện đúng giờ rồi mới đăng cả lô.

## Tài liệu chính thức đã đọc (16/12/2026)

- https://developers.facebook.com/docs/video-api/guides/reels-publishing/
- https://developers.facebook.com/docs/pages-api/overview
- https://developers.facebook.com/docs/facebook-login/guides/access-tokens/get-long-lived
- https://developers.facebook.com/docs/facebook-login/guides/access-tokens/
- https://developers.facebook.com/docs/graph-api/overview/rate-limiting/

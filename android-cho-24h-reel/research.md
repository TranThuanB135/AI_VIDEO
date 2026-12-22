# Nguồn đã tự đọc lại (mức T), 16/12/2026: Android chờ 24 giờ

Nguồn chính: Google Android Developers Blog, 19/03/2026, https://android-developers.googleblog.com/2026/03/android-developer-verification.html ; developer.android.com/developer-verification và /guides/faq. Đọc 16/12/2026. Chưa xác nhận được tính năng đã chạy thật chưa (trang ghi "launch" tháng 8/2026): không viết "đã" hay "sắp".

| Dữ kiện | Mức | Nguyên văn (cắt ≤125 ký tự) |
|---|---|---|
| Chờ 24 giờ, một lần | T | "There is a one-time, one-day wait and then you can confirm that this is really you who's making this change with our biometric authentication (fingerprint or face unlock) or device PIN." |
| Lý do | T | "The waiting period is a defense against social engineering and coaching scams." |
| Sau chờ | T | "with the option of enabling for 7 days or indefinitely." |
| Vẫn bấm được cài | T | "you'll still see a warning that the app is from an unverified developer, but you can just tap "Install Anyway."" |
| App của nhà phát triển đã xác minh | T | "For apps distributed from verified developers, users won't see a change in their download experience at all." |
| App chưa xác minh | T | "For apps distributed from unverified developers, users can enable advanced flow with a one-time setup." |
| ADB | T | "The waiting period does not apply to ADB installs." |
| Ngày và nước bắt đầu | T | "Protections begin for all users who install apps from participating stores in Brazil, Indonesia, Singapore, and Thailand on certified devices running Android 8 (API level 26) or higher." (30/9/2026) |
| Toàn cầu | T | "Verification capability will be expanded globally for all apps on certified Android devices in 2027." |
| Trang KHÔNG nói | - | cửa sổ 10 phút bật lại; 24 giờ tính theo máy hay theo tài khoản; chuyện gì sau 7 ngày; Việt Nam có áp dụng advanced flow hay không |
| Mức D cần tránh | D | "10 phút bật lại không phải chờ lại" (chỉ thấy ở bài báo thứ cấp); "bắt chờ 24 giờ với MỌI app ngoài Google Play" (sai: chỉ app chưa xác minh) |

## Từng câu: nguồn, mức, hình (luật 11; viết 16/12/2026)

Mức: T = đã tự đọc nguồn chính (GB = blog Google 19/03/2026; FAQ = developer.android.com/developer-verification/guides/faq); K = câu không nêu dữ kiện. Không có câu D hay S.

| Câu | Lời đọc (SHOW) | Mức | Nguồn chính (URL, ngày) | Hình (thật / phụ) |
|---|---|---|---|---|
| 1 | Bạn tải một app ngoài Google Play về máy Android. | K | câu mở tình huống | phụ: tay người thật cầm điện thoại Android |
| 2 | Nếu nhà phát triển của app đã được Google xác minh, bạn cài như cũ. | T | FAQ: "For apps distributed from verified developers, users won't see a change in their download experience at all." | thật: ảnh/hình trong blog Google |
| 3 | Chỉ app của nhà phát triển chưa xác minh mới đòi thêm một bước. | T | FAQ: "For apps distributed from unverified developers, users can enable advanced flow with a one-time setup." | thật: hình trong blog Google |
| 4 | Bước đó là bật chế độ nhà phát triển, xác nhận mình không bị ai dẫn dắt, rồi khởi động lại máy. | T | GB: "Enable developer mode in system settings"; "Confirm you aren't being coached"; "Restart your phone and reauthenticate" | thật: màn hình/hình trong blog |
| 5 | Sau đó bạn chờ đúng một ngày. | T | GB: "There is a one-time, one-day wait" | thật/phụ |
| 6 | Rồi bạn xác nhận lại bằng vân tay, khuôn mặt hoặc mã PIN. | T | GB: "confirm that this is really you … with our biometric authentication (fingerprint or face unlock) or device PIN" | phụ: người thật mở khóa vân tay |
| 7 | Google nói thời gian chờ là lớp phòng thủ chống lừa đảo dẫn dắt người dùng, vì nó phá cảm giác gấp gáp. | T | FAQ: "The waiting period is a defense against social engineering and coaching scams."; "This 24-hour pause breaks that sense of urgency" | thật/phụ |
| 8 | Chờ xong, bạn chọn mở trong bảy ngày hoặc không giới hạn. | T | GB: "with the option of enabling for 7 days or indefinitely." | thật: hình trong blog |
| 9 | Bạn vẫn thấy cảnh báo, và vẫn bấm Install Anyway để cài. | T | GB: "you'll still see a warning that the app is from an unverified developer, but you can just tap "Install Anyway."" | thật: hình trong blog |
| 10 | Chỉ app chưa xác minh phải chờ, và chỉ một lần. | T | FAQ: "one-time setup"; GB: "one-time, one-day wait" | thật/phụ |
| Thẻ cuối | App đã xác minh đi thẳng, app chưa xác minh đi qua một ngày chờ. | K | câu chốt, rút từ câu 2, 3, 5 | như câu 10 |

## Hình thật (luật 2): chưa xong

Ghi ở đây sau khi tải: hình/clip trong blog Google (android-developers.googleblog.com, 19/03/2026) và trang developer.android.com nếu dùng được; ảnh chụp màn hình thật của advanced flow. Chưa biết blog có video hay chỉ ảnh.

## Điều chưa xác minh hoặc cần chủ dự án nhìn

- Chưa xác nhận được advanced flow đã chạy thật chưa (trang ghi ra mắt tháng 8/2026): lời đọc không dùng "sắp" hay "đã".
- Không nói Việt Nam có áp dụng hay không (không nguồn nào nói).
- Không dùng: "10 phút bật lại không phải chờ lại" (chỉ ở bài báo thứ cấp: D); "mọi app ngoài Google Play phải chờ" (sai).
- `topic_why` loại tin: blog Google 19/03/2026; xác minh bắt đầu 30/9/2026 ở bốn nước (Brazil, Indonesia, Singapore, Thái Lan), toàn cầu 2027.

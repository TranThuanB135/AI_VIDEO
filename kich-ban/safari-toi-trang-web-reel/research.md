# Nguồn đã đọc (19/12/2026) — reel safari-toi-trang-web

**Cách đọc:** các trang Apple, WebKit, MacRumors, 9to5Mac và blog hướng dẫn được tải bằng các trợ lý tải trang (không phải tôi mở trực tiếp). Mức **T** = nguồn chính (Apple, WebKit của Apple) nói đúng câu, có đoạn chép nguyên văn. **T-** = nguồn chính nói nhưng tôi chỉ có bản tóm tắt do công cụ tải trang tạo cho phần cuối của trang dài (không phải nguyên văn), hoặc nguồn chính nói gián tiếp. **S** = suy ra hoặc nguồn phụ. **K** = câu không nêu dữ kiện.

| Nguồn | Nội dung dùng |
|---|---|
| N1 Apple, "About iOS 27 Updates" (EN, "Published Date: December 14, 2026"): https://support.apple.com/en-us/149076 ; bản tiếng Việt (đề "tháng 12 15, 2026"): https://support.apple.com/vi-vn/149076 | Mục iOS 27.3, Safari: "Adaptive Dark Mode in Safari can automatically apply Dark Mode to webpages that don't support it natively..." Dòng này **không kèm ngoặc giới hạn máy**; dòng Siri AI trong Safari ngay bên cạnh có ngoặc "(All iPhone 16 models and later, iPhone 15 Pro, iPhone 15 Pro Max)". Cuối trang: "Some features may not be available in all regions or on all iPhone models." |
| N2 Apple, iPhone User Guide "Customize your Safari settings on iPhone": https://support.apple.com/guide/iphone/customize-your-safari-settings-iphb3100d149/ios ; bản tiếng Việt: https://support.apple.com/vi-vn/guide/iphone/iphb3100d149/ios (không ghi ngày; ©2026) | Phần Adaptive Dark Mode nằm ở cuối trang dài nên chỉ có **bản tóm tắt** (không nguyên văn): VI: "Cài đặt > Giao diện > Tối"; "Cài đặt > Ứng dụng > Safari > Chế độ tối thích ứng > Bật" (Tắt để tắt); mặc định tắt; cần iOS 27.3 trở lên; "không hoạt động trên mọi trang web"; có cảnh báo cho trang đã biết gặp vấn đề (có thể lỗi bố cục); menu trang: Menu trang > Chế độ tối thích ứng > Bật hoặc "Tắt cho trang web này". |
| N3 Apple Việt Nam, "Sử dụng Chế độ tối trên iPhone và iPad" (VI: "Ngày đăng: tháng 11 27, 2026"; bản EN đề "Published Date: October 26, 2026", hai ngày lệch nhau, nội dung khớp): https://support.apple.com/vi-vn/108350 | Nguyên văn VI: "Trong ứng dụng Cài đặt, chạm vào Giao diện." "Chọn Tối để bật Chế độ tối." "Trong iOS 26 trở về trước, chạm vào Màn hình & Độ sáng trong ứng dụng Cài đặt". Trung tâm điều khiển: "Chạm và giữ thanh độ sáng." rồi "Chọn Chế độ tối". EN: "In the Settings app, tap Appearance." "Select Dark to turn on Dark Mode." |
| N4 WebKit Blog (Apple), "Introducing Adaptive Dark Mode" (3/11/2026): https://webkit.org/blog/18541/introducing-adaptive-dark-mode/ | Nguyên văn: "We're excited to announce Adaptive Dark Mode in Safari 27.3." "To enable, first make sure your system appearance is set to dark." "Then browse to a website with a bright background. Safari will offer a preview of Adaptive Dark Mode. Tap 'Try'." Trang khai `color-scheme: light dark` và trang nền tối được giữ nguyên; nhà làm web tắt bằng `color-scheme: light only`; trang chạy không tốt báo qua Feedback Assistant. Không có đường Cài đặt, không nói máy nào. |
| N5 Nguồn phụ: iGeeksBlog (15 và 16/12/2026), Gear Patrol (15/12), iOSHacker (20/11, beta), 9to5Mac (7/12), iDownloadBlog (6/11, beta) | Cùng đường "Settings > Apps > Safari > Adaptive Dark Mode" rồi bật On; mặc định tắt; chỉ chạy khi iPhone dùng giao diện Tối; tắt riêng từng trang. iGeeksBlog trích Apple: chức năng "doesn't work on all websites". 9to5Mac (Ryan Christoffel): "exceptions have been very rare". iDownloadBlog (beta, 6/11): "inconsistent and unreliable" khi thử trên một số trang. |
| N6 Apple, "iPhone models compatible with iOS 27" (iPhone User Guide, không ghi ngày): https://support.apple.com/guide/iphone/supported-models-iphe3fa5df43/ios ; MacRumors 14/12/2026: https://www.macrumors.com/2026/12/14/ios-27-3-release-notes/ | Trang Apple (bản tóm tắt): iOS 27.3 tương thích iPhone 11 trở lên, gồm iPhone SE thế hệ 2 và 3. MacRumors (nguyên văn): "iOS 27.3 is compatible with the iPhone 11 and newer, but some features are limited to newer iPhone models." |

## Giới hạn và điều không được nói

1. **Tên mục tiếng Việt, mức nguyên văn:** "Giao diện" và "Tối" (N3, iOS 27). "Ứng dụng", "Safari", "Chế độ tối thích ứng", "Bật" chỉ ở bản tóm tắt N2 (T-); ba nguồn phụ tiếng Anh cùng đường "Settings > Apps > Safari > Adaptive Dark Mode". **Cần đối chiếu máy thật chạy iOS 27.3 tiếng Việt** rồi sửa lời đọc nếu máy hiện tên khác, trước khi thu giọng.
2. **Chế độ Tối của iPhone có bắt buộc không:** N4 (nguyên văn) nói phải đặt giao diện hệ thống sang tối trước; N2 (tóm tắt) liệt kê giao diện Tối như một trong ba cách bật. Lời đọc đặt "chọn Tối" là bước một, đúng với cả hai.
3. **Câu 5 "Safari làm tối trang":** N4 nói Safari "will offer a preview ... Tap 'Try'" lần đầu vào trang nền sáng; nguồn phụ nói đã bật ở Cài đặt thì áp luôn. Lời đọc không nói "ngay lập tức" hay "không cần bấm gì". Có thể phải chạm "Thử" lần đầu: **cần đối chiếu máy thật**.
4. **Tab dọc không chọn làm đề tài:** không nguồn nào đọc được hướng dẫn bật trên iPhone thường; 9to5Mac nói iPhone Duo thêm tab dọc trên màn hình trong. (Đã đọc kỹ năm bài về chế độ tối, không bài nào nhắc tab dọc.)
5. **Máy nào dùng được:** Apple không ghi giới hạn máy cho Adaptive Dark Mode (N1), danh sách máy cài được iOS 27.3 bắt đầu từ iPhone 11 (N6, T-). Lời đọc chỉ nói "iPhone 11 trở lên cài được iOS 27.3", không hứa "mọi máy đều có chức năng". **Chưa thử trên iPhone 11 thật.**
6. **Trang nào làm tối được:** Apple nói (tóm tắt N2) không chạy trên mọi trang; nguồn phụ lệch nhau (9to5Mac: "rất hiếm" lỗi; iDownloadBlog bản beta: không ổn định). Lời đọc chỉ nói "không phải trang web nào cũng làm tối được"; không nêu trang nào, không nói tỉ lệ.
7. **Trang đã có chế độ tối hoặc nền tối** giữ nguyên (N4): lời đọc câu 5 nói "trang web nền trắng", đúng với điều kiện này.
8. Không nói chức năng này "mới nhất" hay "chỉ có ở Safari": chưa kiểm trình duyệt khác. Không đưa tên tiếng Anh "Adaptive Dark Mode" vào lời đọc hay chữ trên hình.

## Mục "Hình" (bản 1, 19/12/2026: clip AI Gemini Pro và 2 clip kho; chưa tải, chưa tạo)

| Hình (khóa) | Nguồn | Trạng thái |
|---|---|---|
| aiv_chu_mat, aiv_day_mat, aiv_anh_diu, aiv_thu_gian, aiv_dat_dt_xuong (video dem_giuong.mp4, 10 giây); aiv_cuon_cai_dat, aiv_cham_giao_dien, aiv_cuon_xuong, aiv_cham_safari, aiv_gat_bat (cai_dat_tay.mp4, 10 giây); aiv_hai_dt, aiv_dt_tay_cu, aiv_nhun_vai, aiv_vay_tay (may_cu_moi.mp4, 8 giây) | Gemini Pro, quy trình ở `gemini-prompts.md`: cắt khung bỏ logo, tắt tiếng, cắt đoạn theo tu/den. **Màn hình điện thoại luôn mờ hoặc tối, không chữ, không logo, không biểu tượng Apple**; mặt lưng trơn. Tên bước là chữ do engine đè bằng `head`. | chưa tạo; hình AI chỉ minh họa, không phải giao diện thật; khi đăng bật "Thông tin về AI" |
| st_dem_giuong | Pixabay, id-233390 (Pixabay Content License): người nằm giường đêm bên ánh nến lướt điện thoại, 2160x3840 dọc, 13 giây | đã xem ảnh thu nhỏ (19/12); chưa tải, chưa xem khung ở đoạn dùng |
| st_trang_trang | Pixabay, id-3172 (Pixabay Content License): ngón tay cuộn một màn hình sáng trắng, cận, 1920x1080, 11 giây | đã xem ảnh thu nhỏ (19/12); phải mở khung kiểm không có chữ đọc được, chưa tải |

Chữ to ở giây 0: `head` "Web trắng chói mắt" do engine đè (luật khung đầu sửa 19/12/2026). Không có nhãn "Ảnh minh họa" (chủ bỏ 19/12/2026).

## Bảng từng câu

| Câu | Lời đọc (show) | Mức | Nguồn chính | Hình chứng minh điều gì | Kết luận hình |
|---|---|---|---|---|---|
| 1 | Chào các bạn, ban đêm lướt web bị chói vì nền trắng? | K (câu hỏi, không nêu dữ kiện) | không nêu dữ kiện | aiv_chu_mat (nheo mắt vì ánh sáng trắng của điện thoại trong phòng tối), aiv_day_mat (dụi mắt) | chung (minh họa) |
| 2 | iOS 27.3 cho Safari tự làm tối trang web, ba bước là xong. | T (Apple, 14/12; "ba bước" là ba bước ở câu 3 đến 5) | N1, N4 | aiv_anh_diu (ánh sáng trên mặt dịu lại), st_dem_giuong (người lướt điện thoại giường đêm, ánh sáng dịu) | chung (minh họa; không cho thấy Safari thật) |
| 3 | Một: vào Cài đặt, Giao diện, chọn Tối. | T (nguyên văn trang Apple Việt Nam) | N3 | aiv_cuon_cai_dat (ngón cái cuộn một danh sách mờ), aiv_cham_giao_dien (ngón chạm một dòng); chữ "Giao diện" do `head` đè | chung (minh họa; clip không phải màn hình Cài đặt thật) |
| 4 | Hai: vào Cài đặt, Ứng dụng, Safari, bật Chế độ tối thích ứng. | T- (N2 bản tóm tắt tiếng Việt; ba nguồn phụ tiếng Anh cùng đường) | N2, N5 | aiv_cuon_xuong (cuộn xuống), aiv_cham_safari (chạm một dòng), aiv_gat_bat (ngón chạm, vùng mép sáng lên); chữ "Safari" do `head` đè | chung (minh họa; không phải màn hình thật) |
| 5 | Ba: mở trang web nền trắng, Safari làm tối trang. | T- (N4 nguyên văn nói Safari đề nghị xem thử khi vào trang nền sáng; N2 tóm tắt nói bật rồi dùng) | N4, N2 | st_trang_trang (ngón tay cuộn trang sáng), aiv_thu_gian (cùng người, ánh sáng dịu, thoải mái) | chung (minh họa; không cho thấy trang tối thật) |
| 6 | iPhone 11 trở lên cài được iOS 27.3. | T- (N6: Apple tóm tắt, MacRumors nguyên văn) | N6 | aiv_hai_dt (hai điện thoại mới và cũ cạnh nhau), aiv_dt_tay_cu (tay xoay máy cũ) | chung (minh họa) |
| 7 | Không phải trang web nào cũng làm tối được. | T- (N2 tóm tắt: không chạy trên mọi trang web; N4: trang đã có chế độ tối giữ nguyên) | N2, N4 | aiv_nhun_vai (nhún vai, nghiêng đầu) | chung (minh họa) |
| 8 | Lưu video lại, Dealy hẹn gặp lại các bạn. | K | không nêu dữ kiện | aiv_dat_dt_xuong (đặt điện thoại xuống, mỉm cười), aiv_vay_tay (vẫy tay) | chung (minh họa) |

## Đã có ai làm (không kiểm được video)
Bài hướng dẫn tiếng Anh: iGeeksBlog 15–16/12, Gear Patrol 15/12, 9to5Mac 7/12, Tom's Guide (đọc không ra nội dung bài). Hướng dẫn chính thức: iPhone User Guide của Apple (N2). Không tìm được video tiếng Việt đo được lượt xem từ máy này.

## Cần đối chiếu máy thật trước khi thu giọng
1. iPhone chạy iOS 27.3, ngôn ngữ tiếng Việt: Cài đặt có mục "Giao diện" (chọn "Tối"), "Ứng dụng" rồi "Safari", và dòng "Chế độ tối thích ứng" với nút "Bật" đúng chữ không.
2. Lần đầu vào trang web nền trắng có hiện "Thử" (Try) hay áp luôn.
3. iPhone 11 có mục "Chế độ tối thích ứng" không.

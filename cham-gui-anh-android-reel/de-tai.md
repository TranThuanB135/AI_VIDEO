# Đề tài: Chạm hai điện thoại Android để gửi ảnh, ảnh đi bằng đường nào? (viết 29/12/2026)

Người viết chọn đề tài ngày 29/12/2026 theo yêu cầu của chủ ("Tạo 2 tiêu đề video mới", 29/12/2026). Đã đối chiếu: chưa có reel nào về Quick Share hay "Tap to share" trong repo (`bluetooth-reel` kể lịch sử Bluetooth, khác).

Câu hỏi của người xem: "Chạm hai điện thoại Android vào nhau là ảnh bay sang, vậy ảnh đi qua đường nào, có tốn dữ liệu 4G không?" (`hook_q`; câu 1 bắt đầu bằng "Chào các bạn, ...").

`topic_why`: `tin` = tính năng "chạm để chia sẻ" (Tap to share) của Quick Share có trong bản cập nhật Android tháng 12/2026; trang hỗ trợ Google liệt kê máy Pixel 6 trở lên, Xiaomi 17, 17 Ultra, 18 Pro, 18 Pro Max, OPPO Find X10, X10 Pro, Motorola Signature 27 (support.google.com/android/answer/17161144 và android.com/updates, đọc 29/12/2026); `sai` = trang Google về Quick Share ghi "If you don't use Wi-Fi, data charges may apply": người dùng có thể tốn dữ liệu di động mà không biết, chỉnh ở mục "Use mobile data".

1. **Quan tâm:** Xiaomi và OPPO là hai hãng phổ biến ở Việt Nam; ai cũng từng gửi ảnh cho người ngồi cạnh qua Zalo, Messenger (mất dữ liệu, ảnh bị nén). Câu hỏi bằng lời họ: chạm là sang, vậy đi bằng gì, có tốn 4G không. Không cần biết trước gì.
2. **Câu bất ngờ (một câu, có nguồn):** "Cú chạm dùng NFC, thứ mà theo NFC Forum hiện chỉ chạy 106 kilobit mỗi giây: gửi một tấm ảnh 4 MB bằng chính NFC sẽ mất khoảng năm phút." Căn cứ: NFC Forum, "roadmap faster data rates" (02/02/2026): "the current rate of 106 kilobits per second (kbps) available for NFC-A/B"; năm phút là phép tính nhẩm (4 MB = 32 megabit, chia 0,106 megabit/giây, khoảng 300 giây) nói rõ là tính nhẩm. Rồi: vì vậy Google đòi bật cả Bluetooth, Wi-Fi và NFC (android.com/updates), ảnh đi qua Quick Share, thứ Google nói chọn giữa Bluetooth và Wi-Fi ngang hàng (blog.google, Nearby Share, 04/08/2020; Quick Share là tên mới).
3. **Hình 3 giây đầu:** clip AI giống thật, hai bàn tay đưa hai điện thoại trơn chồng mép trên vào nhau, màn hình ngửa lên, cả hai màn hình sáng viền (ánh sáng chạy quanh viền), một tấm ảnh trên máy này hiện ra trên máy kia. **Hình còn lại:** Nhi và Khoa ngồi quán cà phê chạm máy gửi ảnh; tay mở cài đặt (màn hình chèn biểu tượng Bluetooth, Wi-Fi, NFC bằng code); thẻ quẹt thanh toán chạm đầu đọc (NFC quen thuộc); đồ họa code: đồng hồ "khoảng 5 phút" so với "vài giây"; tay chỉnh công tắc dữ liệu di động (màn hình vẽ bằng `mockup.py`, không chép giao diện Google thật). Không logo Google, Android, Xiaomi, OPPO; không giao diện thật của Quick Share.
4. **Đã có ai làm:** bài chữ tiếng Việt về "Tap to Share" có (kết quả tìm kiếm, chưa mở hết); bài tiếng Anh giải thích "NFC bắt tay, Bluetooth và Wi-Fi chuyển" (Android Authority, chỉ là báo: D). **Video Facebook, YouTube, TikTok tiếng Việt: chưa kiểm được.** Mình khác ở: con số NFC 106 kbps từ chính NFC Forum biến thành phép tính "năm phút một tấm ảnh" người xem tự thấy, và mẹo tắt dùng dữ liệu di động.
5. **Dạng và độ dài:** giải thích có mẹo làm được ngay, 38 đến 45 giây, kết `chot` (hoặc `luu` nếu thân bài có bước bấm). Dạng mẹo có bước bấm rõ được lưu nhiều nhất (bộ B, `so-lieu-trang.md`).

## Điểm yếu nói thẳng
- Tính năng chỉ có trên Android 17 và vài đời máy; nhiều người xem chưa có máy hỗ trợ. Phần Quick Share (gửi gần, tốn dữ liệu khi không có Wi-Fi) áp dụng rộng hơn (Android 6 trở lên, trang Google).
- Tin đã khoảng bốn tuần (bản cập nhật đầu tháng 12), không phải "tuần này".
- Câu "NFC chỉ để hai máy nhận ra nhau" là suy ra từ hai nguồn T (NFC chậm, Google đòi bật cả ba sóng); Google không viết thẳng câu đó. Lời đọc phải nói theo kiểu "vì vậy Google đòi bật cả ba", không khẳng định cơ chế bên trong.
- Không biết các máy Xiaomi, OPPO trong danh sách có bán chính hãng ở Việt Nam không: lời đọc không nói "máy bán ở Việt Nam".

## Điều kiện khi viết (người viết tự đặt, người duyệt có thể thêm)
1. Mọi số mức T (106 kbps, Android 17, tên máy); "năm phút" nói là tính nhẩm.
2. Không khẳng định "NFC chỉ bắt tay rồi chuyển qua Wi-Fi" như chữ Google; nói đúng chủ thể.
3. Không logo, không giao diện thật của Google; màn hình cài đặt vẽ bằng code.

## Duyệt đề tài

Người duyệt không viết đề tài này, đọc trong bối cảnh mới, ngày 29/12/2026. Đã tự mở: trang hỗ trợ Google "Tap to share" (support.google.com/android/answer/17161144), android.com/updates (mục December Android Drop), trang hỗ trợ Quick Share (support.google.com/android/answer/9286773), tin NFC Forum 02/02/2026 về tốc độ dữ liệu, blog Google về Nearby Share (04/08/2020), blog Google "Tap to share" (12/08/2026), và trang tiếng Việt của Google android.com/intl/vi_vn/quick-share/with-android/.

**Phát hiện quan trọng nhất (làm hỏng vế `sai` của người viết):** câu "If you don't use Wi-Fi, data charges may apply" và mục "Use mobile data" trên trang Quick Share **chỉ nằm trong mục gửi sang iPhone, iPad, macOS chưa hỗ trợ AirDrop** (cần Internet cả hai máy). Trang ghi rõ không có câu này ở phần gửi giữa hai máy Android. Ngược lại, trang tiếng Việt của Google viết: Quick Share "sử dụng Bluetooth để tìm các thiết bị ở gần", "chuyển tệp trực tiếp giữa các thiết bị thông qua kết nối Wi-Fi cục bộ tốc độ cao", "bạn không cần phải dùng chung mạng Wi-Fi hay sử dụng dữ liệu di động". Vậy câu trả lời đúng cho "chạm hai máy Android có tốn 4G không" theo Google là **không**; "mẹo tắt dùng dữ liệu di động" cho trường hợp này là sai chủ thể và phải bỏ.

**Các điều khác đã kiểm:**
- Quick Share là tên mới của Nearby Share: ĐÚNG, trang hỗ trợ Google ghi "This feature was previously known as Nearby Share"; Quick Share có trên Android 6 trở lên.
- android.com/updates: "Requires Android 17+." và "Bluetooth, Wi-Fi, and NFC must be enabled." ĐÚNG chữ. Trang Tap to share chỉ nói bật NFC, mở khóa hai máy, chạm mép trên, màn hình ngửa, giữ đến khi máy sáng; danh sách máy đúng như người viết ghi (Pixel 6 trở lên, Xiaomi 17, 17 Ultra, 18 Pro, 18 Pro Max, OPPO Find X10, X10 Pro, Motorola Signature 27).
- Tính năng không mới tháng 12: blog Google 12/08/2026 đã nói "rolling out now" cho Pixel 6 trở lên; bản tháng 12 là đợt mở rộng (Android 17 trở lên).
- Blog Nearby Share ghi bốn đường: "Bluetooth, Bluetooth Low Energy, WebRTC or peer-to-peer WiFi". Người viết chỉ ghi "Bluetooth và Wi-Fi ngang hàng", bỏ mất hai cái, mà WebRTC là đường có thể đi qua Internet.
- 106 kbps: NFC Forum viết "the current rate of 106 kilobits per second (kbps) available for NFC-A/B", và cùng bài viết "many chips already capable of operating at 848kbps". Đây là mức chuẩn của NFC-A/B, không phải tốc độ đo trên điện thoại.
- Phép tính: 4 MB = 32 megabit, chia 0,106 megabit mỗi giây được khoảng 300 giây, tức khoảng năm phút. HỢP LÝ nếu nói là tính nhẩm theo tốc độ danh nghĩa, chưa tính phần thừa của giao thức; ở 848 kbps thì khoảng 38 giây. Cả hai đều chậm hơn nhiều so với "in seconds" mà android.com/updates hứa, nên ý "ảnh không đi bằng cú chạm" vẫn đứng.

1. **Quan tâm:** ĐẠT. Câu hỏi bằng lời người xem, chuyện họ gặp với máy đang cầm (gửi ảnh cho người ngồi cạnh). Quick Share có trên Android 6 trở lên và có trang hướng dẫn tiếng Việt của Xiaomi (mi.com/vn) và Google, nên không chỉ người có máy đời mới mới hiểu. Người xem 35 tuổi trở lên, chưa theo dõi trang (`so-lieu-trang.md`, đọc 16/12/2026, đã 13 ngày, sắp cũ) không cần biết trước gì. Hạn chế: phần "chạm" chỉ có trên vài đời máy và Android 17.
2. **Câu bất ngờ:** ĐẠT CÓ ĐIỀU KIỆN. Ý bất ngờ đúng hướng (cú chạm không phải đường ảnh đi), nhưng câu người viết "NFC hiện chỉ chạy 106 kilobit mỗi giây" sai chủ thể: 106 kbps là mức hiện nay của NFC-A/B theo NFC Forum, và nhiều chip đã chạy 848 kbps. Phải nói đúng chữ nguồn và nói phép tính là nhẩm. Câu "NFC chỉ để hai máy nhận ra nhau" là suy ra, phải nói kiểu "vì vậy Google đòi bật cả Bluetooth và Wi-Fi", còn câu "Bluetooth tìm máy, Wi-Fi cục bộ chuyển tệp" thì có nguyên văn trên trang tiếng Việt của Google (mức T).
3. **Hình:** ĐẠT CÓ ĐIỀU KIỆN. Đề tài là một cơ chế, không phải một sản phẩm hay sự kiện cần ảnh chính thức, nên hình AI giống thật và đồ họa code là đúng luật. Cảnh 3 giây đầu (hai tay chạm mép trên hai điện thoại, màn hình ngửa, máy sáng, tấm ảnh hiện sang máy kia) cho thấy đúng điều câu 1 nói và đang chuyển động, giống kiểu mở giữ tốt (Gõ hai cái vào lưng iPhone 44%). Cảnh "tay chỉnh công tắc dữ liệu di động" phải bỏ vì nội dung sai. Rủi ro logo: biểu tượng chữ B lồng của Bluetooth, dấu chữ N của NFC Forum, chữ "Quick Share" và biểu tượng của nó, logo ngân hàng hay mạng thẻ trên cảnh quẹt thẻ.
4. **Đã có ai làm:** ĐẠT CÓ ĐIỀU KIỆN. Hai lần tìm web không thấy video tiếng Việt nào (tìm kiếm không vào được Facebook, TikTok); có bài Android Authority "tap to share explained" (báo, mức D) và trang tiếng Việt của Google đã nói Bluetooth tìm, Wi-Fi chuyển. Vậy cơ chế không phải điều mới; cái khác của mình là đặt 106 kbps của NFC cạnh "vài giây" để người xem tự thấy ảnh không thể đi bằng cú chạm, và trả lời thẳng câu "có tốn 4G không".
5. **Dạng và độ dài:** ĐẠT CÓ ĐIỀU KIỆN. Bỏ phần mẹo dữ liệu thì đây là giải thích thuần, 35 đến 45 giây (bộ B, 16/12/2026), kết `chot`, không dùng `luu` vì không còn bước bấm cho việc gửi giữa hai máy Android. Đúng dạng trang đang làm, đúng luật đề tài (giải thích cơ chế bên trong món đồ đang cầm, không phải mẹo bảo mật hay tin luật). Câu bất ngờ phải rơi vào giây 8 đến 12.

**Điều kiện (phải làm đúng khi viết, người duyệt kịch bản kiểm lại):**
1. Bỏ `topic_why` `sai` về tốn dữ liệu và bỏ mẹo "Use mobile data". Câu trả lời cho "có tốn 4G không" theo trang tiếng Việt của Google: gửi giữa hai máy Android ở gần thì không cần dữ liệu di động, không cần chung mạng Wi-Fi. Nếu muốn nói chuyện tốn dữ liệu thì chỉ nói đúng chủ thể: khi gửi sang iPhone, iPad, máy Mac chưa hỗ trợ AirDrop mà không có Wi-Fi.
2. Lời đọc về 106 kbps phải đúng chủ thể, ví dụ: "theo NFC Forum, mức chuẩn hiện nay của loại NFC phổ biến là 106 kilobit mỗi giây". Không nói "NFC trên điện thoại chỉ chạy 106 kbps". Phép tính nói rõ "tính nhẩm" và nói giả định ảnh khoảng 4 MB; chữ trên hình ghi "tính nhẩm" cạnh "khoảng 5 phút". Ghi cả 106 kbps lẫn 848 kbps với mức T trong `research.md`.
3. Câu "Bluetooth tìm máy, Wi-Fi cục bộ chuyển ảnh" dẫn trang android.com/intl/vi_vn/quick-share/with-android/ (mức T). Nếu dẫn blog Nearby Share 2020 thì kể đủ bốn đường, không rút còn hai. Vai trò của NFC nói là suy ra ("vì vậy Google đòi bật cả Bluetooth, Wi-Fi và NFC"), không gán cho Google.
4. Không nói tính năng "mới ra tháng này": nói Google đã đưa lên Pixel từ tháng 8/2026 và đang mở rộng sang máy chạy Android 17. Không nói các máy Xiaomi, OPPO trong danh sách có bán ở Việt Nam.
5. Câu bất ngờ (cú chạm không chở được tấm ảnh trong vài giây) đặt khoảng câu 3 đến 4, giây 8 đến 12.
6. Hình 0,1 giây: hai bàn tay chạm mép trên hai điện thoại, màn hình ngửa, máy sáng lên, một tấm ảnh hiện trên máy nhận. Trên máy không có chữ tên hãng hay biểu tượng hãng nào.
7. Màn hình cài đặt vẽ bằng `mockup.py` với ba dòng chữ thường "Bluetooth", "Wi-Fi", "NFC" và công tắc chung; không dùng biểu tượng chữ B lồng của Bluetooth, không dấu chữ N của NFC Forum, không chữ hay biểu tượng "Quick Share", không chép giao diện cài đặt hay bảng chia sẻ thật của Google hay hãng máy.
8. Bỏ cảnh tay chỉnh công tắc dữ liệu di động. Thay bằng cảnh đồ họa: hai điện thoại nối với nhau bằng một đường sáng trực tiếp, không đi qua cột sóng hay bộ phát Wi-Fi, chữ "Wi-Fi trực tiếp, không dùng 4G" chèn bằng `phu_hinh.py`.
9. Cảnh thẻ chạm đầu đọc: thẻ trơn một màu, không logo ngân hàng hay mạng thẻ, đầu đọc không có tên hãng.
10. Mọi số và chữ trên hình (106 kbps, khoảng 5 phút, tính nhẩm, vài giây, Android 17) chèn bằng `phu_hinh.py`, không để AI vẽ. Nhi và Khoa chỉ xuất hiện ở cảnh hai người gửi ảnh cho nhau (SKILL 0b).
11. Ghi trong `research.md` là chưa kiểm được video Facebook, YouTube, TikTok tiếng Việt cùng đề tài.

Kết luận đề tài: ĐẠT (có điều kiện: bỏ vế tốn dữ liệu khi gửi giữa hai máy Android vì trang Google nói ngược lại; nói 106 kbps đúng là mức NFC-A/B và phép tính là nhẩm)
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)


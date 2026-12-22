# Nghiên cứu: Quay TV bằng điện thoại thấy sọc chạy (18/12/2026)

## Nguồn chính đã tự đọc

Đọc ngày 18/12/2026 bằng cách tải trang về và đọc chữ. Mọi dòng Mức T dưới đây lấy từ các trang này.

| Mã | Trang | Đọc được gì (nguyên văn, ngắn) |
|---|---|---|
| N1 | Samsung Members, CamCyclopedia "Flicker" (đăng "4 năm trước" theo trang, không có ngày; quản trị viên): https://community.samsung.com/in/conversations/CamCyclopedia/Flicker/r2_13398084 | Đèn dùng điện xoay chiều "repeatedly transitions between light and dark"; "so fast, it is imperceptible to the naked human eye. But, the camera is sensitive to this variation"; cảm biến CMOS dùng rolling shutter: "each line receives a different amount of light"; chỉnh tốc độ chụp bằng số nguyên lần chu kỳ điện (1/120, 2/120, 3/120 giây ở 60 Hz); khi quá sáng thì "the correction goes haywire" và vẫn nhấp nháy. |
| N2 | Samsung Mỹ, "Screen flickers when using the Camera on a Galaxy phone": https://www.samsung.com/us/support/troubleshoot/TSG10004631/ (không ghi ngày) | Hiện "a black bar that travels across the image"; nguyên nhân: đèn huỳnh quang/LED "flicker on and off very quickly", màn trập nhanh hơn thì lộ; cách xử lý: "Add more light to the scene", tắt Super steady (dùng màn trập rất nhanh), và trong Pro Video "Adjust the shutter speed slower until the artifact disappears" (hiện từ nhanh hơn 1/125). |
| N3 | Mi Malaysia, "Why does the screen of the POCO F6 Pro show scrolling black bars?": https://www.mi.com/my/support/faq/details/KA-367267/ (không ghi ngày) | Thanh đen cuộn khi màn hình được quay bằng thiết bị khác; "due to the interaction between the refresh rate of the screen and the camera's shutter speed"; màn tới 120 Hz; camera dùng electronic rolling shutter, quét lệch nhịp với tần số làm mới thì bắt được một phần chu kỳ; "this is a normal phenomenon and will not cause any problems". Trang không nêu cách xử lý. |
| N4 | Insta360, GO series "Black Bars, Flickering Effect, or Moiré Patterns in Footage": https://onlinemanual.insta360.com/go3/en-us/troubleshooting/image/black-strobe-moire (không ghi ngày) | Tốc độ màn trập không khớp tần số làm mới của TV, máy tính, đèn LED thì nhấp nháy, quay màn hình ra thanh đen; vùng trên và dưới cảm biến "exposed at slightly different times"; chỉnh khung hình theo tần số điện lưới; moiré là "an optical phenomenon, not a device defect", cách xử lý của hãng: tăng tốc độ màn trập, giảm độ nét. |
| N5 | BBC Science Focus, Gareth Mitchell, "What are the lines on a computer monitor when filmed on a camera?": https://www.sciencefocus.com/future-technology/what-are-the-lines-on-a-computer-monitor-when-filmed-on-a-camera (không ghi ngày) | "The image on-screen refreshes at a different rate from the number of frames per second the camera records."; màn hình thường 60 đến 120 Hz; "Because camera and monitor are out of sync ... hence the flicker." |
| N6 | Wikipedia "Rolling shutter" (sửa lần cuối 11/12/2026): https://en.wikipedia.org/wiki/Rolling_shutter | Ảnh không chụp tức thời cả cảnh mà quét ngang qua cảnh; "not all parts of the image of the scene are recorded at the same instant"; đối lập global shutter; đèn huỳnh quang, đèn chớp có thể chỉ sáng ở một số hàng điểm ảnh của một khung. Trang không nói chữ "từ trên xuống" ở phần đầu. |
| N7 | Samsung Members, CamCyclopedia "Moiré" (đăng "4 năm trước"): https://community.samsung.com/in/conversations/CamCyclopedia/Moir%C3%A9/r2_13246078 | Aliasing "when there is a difference between the color filter array of the camera and the placement of the display grid"; ví dụ chụp màn hình máy tính, điện thoại; làm hỏng lấy nét do "rolling in the wave pattern"; hãng chỉ nêu cách chỉnh bằng phần mềm (Remaster picture). Không nêu đổi góc hay khoảng cách. |
| N8 | Panasonic Connect, "How to manage the moiré effect in live productions": https://latam.connect.panasonic.com/mx/en/blog/how-manage-moire-effect-live-productions (không ghi ngày, © 2026) | Moiré là sự chồng của hai lưới đường có kích cỡ hoặc góc khác nhau; cảm biến camera cũng là một lưới; **bài về tường LED và máy quay chuyên nghiệp**; cách xử lý: đặt vật thể lấy nét xa tường LED, giữ ống kính ở xa và dùng ống tele, mở khẩu để làm mờ tường. Không nêu đổi góc nghiêng. |

**Không đọc được, không dùng ở đâu:** UCL Slade "Flickering/banding of displays shot on video" (403 Forbidden), Gadget Hacks "Everything you should know about rolling shutter" (29/4/2019, 403), Elo Touch (403); RTINGS trang PWM chỉ trả khung trang, không có nội dung. Notebookcheck (nêu trong `topic_why` của bản nháp) chưa tìm được bài cụ thể. **Mọi điều chỉ có ở các trang đó là mức D, không dùng.**

## Chỗ đã sửa so với bản của Claude bên kênh (vì nguồn đã đọc không có)

1. **Câu 3:** "Nhiều màn hình thật ra chớp tắt liên tục, nhanh tới mức mắt không thấy" thành "Màn hình thật ra làm mới hình liên tục, hàng chục lần mỗi giây". Nguồn đọc được (N3, N5) chỉ nói tần số làm mới 60 đến 120 Hz; chuyện đèn nền "chớp tắt" (điều chế độ rộng xung) và "mắt không thấy" **đối với màn hình** chỉ có ở UCL Slade, RTINGS (không đọc được); N1 nói "mắt không thấy" nhưng về đèn chiếu sáng.
2. **Câu 7:** bỏ "tăng độ sáng ti vi lên cao nhất" (không nguồn nào đọc được nói thế; N2 nói "thêm ánh sáng cho cảnh quay", về đèn trong phòng, không phải độ sáng TV). Giữ "vào chế độ chuyên nghiệp của camera, chỉnh tốc độ chụp chậm lại" (N2, N1, N4).
3. **Câu 8 và câu kết:** bỏ "nghiêng máy" (N7, N8 không nêu); giữ "lùi ra xa hơn" (N8, nguồn về tường LED). Câu kết thành "chỉnh tốc độ chụp chậm lại trước đã". Tiêu đề, chú thích, hình đổi theo.
Nếu Claude bên kênh có nguồn đọc được cho các ý gốc, bản gốc nằm ở commit `104c1f5` để khôi phục.

## Giới hạn và điều không được nói

1. N1, N2 nói về **đèn chiếu sáng** và máy Galaxy; N3 nói về màn hình **điện thoại** POCO; không trang nào nói riêng về **TV**. Cơ chế (làm mới/chớp so với màn trập quét hàng) dùng chung cho màn hình nói chung; lời đọc nói "màn hình", không nói hãng hay loại TV.
2. "Mắt nhìn ti vi vẫn bình thường thì đừng vội gọi thợ" là lời khuyên của kênh dựa trên N3 ("normal phenomenon") và N1; N3 là trang của một hãng điện thoại, không phải hãng TV. Nếu sọc hiện cả khi nhìn bằng mắt thì không thuộc video này (chưa nói trong lời đọc).
3. "Từ trên xuống dưới": N6 chỉ nói quét "ngang qua cảnh"; N4 nói vùng trên và dưới cảm biến phơi sáng lệch giờ nhau; N1 nói theo từng hàng (line). Chưa có trang nào nói "từ trên xuống" nguyên chữ ngoài tiêu chuẩn chung; giữ vì đúng với cách đọc cảm biến thông thường, nhưng ghi ở đây.
4. "Hàng nào trúng lúc màn tắt": N3 nói quét lệch nhịp bắt được "một phần chu kỳ làm mới". Màn hình không tắt hẳn ở mọi loại; lời đọc là cách nói dễ hiểu.
5. Cách xử lý chỉ là mẹo từ trang hỗ trợ Samsung (Pro Video, chỉnh màn trập) và Insta360; không có trang nào kiểm với TV. Không hứa hết hẳn sọc; lời đọc nói "bớt sọc".
6. **Mẹo "lùi ra xa hơn" chỉ có ở bài về tường LED và máy quay chuyên nghiệp (N8)**; với điện thoại quay TV là suy ra, chưa có nguồn riêng.
7. "Chào các bạn" là câu chào theo luật mới của chủ (18/12/2026).

## Mục "Hình" (chủ không quay, không chụp; mọi hình do Claude Code tải hoặc tạo)

Luật 18/12/2026: không ảnh chụp trang chữ; hình AI không chữ, logo, tên hãng.

| Hình (khóa) | Nguồn | Trạng thái |
|---|---|---|
| aiv_quay_tv, aiv_soc_can, aiv_hai_ben, aiv_den_chop, aiv_camera_macro, aiv_quet_xuong, aiv_chup_lop, aiv_tang_sang, aiv_xoay_nut, aiv_van_goi, aiv_nghieng, aiv_quay_sach (12 ảnh AI dọc) và ai_lop_anh (ảnh AI tĩnh) | ảnh AI giống ảnh thật tạo trên Gemini app qua Chrome (mục video của Gemini bị khoá nên tất cả là **ảnh tĩnh dọc 9:16**); tải về `assets/gemini/`, **cắt bỏ logo ngôi sao Gemini** bằng cách chỉ cắt khung (x 0,07 đến 0,93; y 0 đến 0,86), không vẽ đè, rồi phóng lại 756x1344; dựng chuyển động bằng zoom/lia chậm (`make_ai_dong`, 3 giây mỗi clip) | đã có. Ảnh nào cũng chỉ minh họa, không làm bằng chứng. `aiv_tang_sang` là cảnh TV treo tường trong phòng khách (không hiện điện thoại), dùng cho "màn hình làm mới hình" |
| aiv_hai_ben_cu, aiv_van_goi_cu, aiv_xoay_nut_cu, aiv_chup_lop_cu, aiv_nghieng_cu, aiv_quay_sach_cu | khung cận cắt từ chính các ảnh Gemini ở trên (không tạo ảnh mới, không vẽ đè) để đủ số hình khác nhau; mỗi khung cận dùng một lần | đã có |
| st_xem_tv, st_remote_tv, st_gia_dinh_tv, st_man_hinh_toi | clip kho Pixabay (giấy phép Pixabay), cảnh chung, người lạ; xem bảng ứng viên bằng mắt; `st_remote_tv` nay là tay cầm điện thoại, `st_gia_dinh_tv` là cảnh cha bế con (Pixabay không có clip cả nhà xem TV đủ tốt), `st_man_hinh_toi` là màn hình CRT nhiễu có vệt sáng ngang | đã tải |
| cm_den_nen_led (File:IPS LCD panel.jpg), cm_cam_bien (File:Sweex USB webcam PCB with without lens close up.jpg) | Wikimedia Commons: lần lượt CC0 và phạm vi công cộng; đã mở xem; không thấy tên hãng đọc được trong ảnh (tên hãng chỉ nằm trong tên tệp) | đã tải |
| cd_quet_hang, cd_hai_luoi | hình vẽ bằng code (`doc/canh/man_hinh_tv_soc.py`), không chữ ngoài nhãn "Hình minh họa" | đã dựng, đã xem khung |

## Bảng từng câu

Mức: T = đã tự đọc nguồn chính (mã N1–N8); K = câu không nêu dữ kiện.

| Câu | Lời đọc (show) | Mức | Nguồn chính | Hình chứng minh điều gì | Kết luận hình |
|---|---|---|---|---|---|
| 1 | Chào các bạn, có bao giờ quay TV bằng điện thoại mà thấy vệt đen chạy ngang màn hình không? | K | câu chào và câu hỏi mở (hiện tượng: N2, N3) | aiv_quay_tv, aiv_soc_can, aiv_hai_ben_cu (ảnh AI chuyển động nhẹ: người cầm điện thoại quay TV, màn điện thoại có dải tối) | chung |
| 2 | Mắt nhìn TV vẫn bình thường thì đừng vội gọi thợ: sọc chỉ có trong video. | T | N3: thanh đen cuộn khi màn được quay bằng thiết bị khác, "a normal phenomenon"; N1: thay đổi quá nhanh, mắt không thấy | st_xem_tv (clip kho, người xem TV); aiv_hai_ben (ảnh AI: điện thoại quay TV, TV thật sạch) | chung |
| 3 | Màn hình thật ra làm mới hình liên tục, hàng chục lần mỗi giây. | T | N5: màn hình thường làm mới 60 đến 120 Hz; N3: màn tới 120 Hz | cm_den_nen_led (ảnh Commons CC0, tấm nền LCD); aiv_tang_sang (ảnh AI: TV treo tường) | một phần (ảnh thật tấm nền; không có hình cho thấy tần số) |
| 4 | Còn camera điện thoại không chụp cả khung một lúc, mà đọc từng hàng, từ trên xuống dưới. | T | N1: cảm biến CMOS rolling shutter, mỗi hàng nhận lượng sáng khác nhau; N4: vùng trên và dưới cảm biến phơi sáng lệch giờ; N6: không chụp tức thời cả cảnh | aiv_camera_macro (ảnh AI cận camera điện thoại); cm_cam_bien (ảnh Commons, bảng mạch có chip cảm biến); aiv_quet_xuong (ảnh AI: vạch sáng quét trên bề mặt cảm biến) | một phần (ảnh thật cảm biến; chip trong hình không phải cảm biến điện thoại) |
| 5 | Hàng nào trúng lúc màn tắt thì thành vệt tối, mà nhịp màn với nhịp máy lệch nhau nên vệt cứ trôi. | T | N3: quét lệch nhịp với tần số làm mới bắt được một phần chu kỳ, thanh đen cuộn; N5: máy và màn "out of sync"; N2: thanh đen chạy ngang ảnh | cd_quet_hang (hình vẽ code: ô màn hình sáng tối, lưới 12 hàng, con trỏ đọc từ trên xuống, dải tối dịch dần); aiv_den_chop (ảnh AI: dải đèn nền); st_man_hinh_toi (clip kho: màn hình nhiễu có vệt ngang) | chứng minh (hình vẽ code mô phỏng đúng cơ chế N3, N5; nhịp đã chậm lại để thấy) |
| 6 | Giống chụp ảnh cả lớp lần lượt từng hàng, hàng nào trúng lúc chớp mắt thì hỏng. | K | ví von của kênh | ai_lop_anh, aiv_chup_lop, aiv_chup_lop_cu (ảnh AI: ảnh cả lớp, vạch sáng quét qua các hàng) | chung |
| 7 | Muốn bớt sọc, vào chế độ chuyên nghiệp của camera, chỉnh tốc độ chụp chậm lại. | T | N2: Pro Video, "Adjust the shutter speed slower until the artifact disappears"; N1: chỉnh màn trập theo bội số chu kỳ; N4: khớp màn trập với tần số | st_remote_tv (clip kho, tay cầm điện thoại); aiv_xoay_nut, aiv_xoay_nut_cu (ảnh AI: ngón tay trên thanh trượt của camera, không chữ) | chung |
| 8 | Vân gợn như sóng nước thì khác: lưới điểm ảnh của TV chồng lên lưới của camera, lùi ra xa hơn là đỡ. | T | N7: aliasing giữa lưới màu cảm biến và lưới màn hình; N8: hai lưới chồng nhau, giữ ống kính xa, xa tường LED (giới hạn 6) | aiv_van_goi, aiv_van_goi_cu (ảnh AI: vân gợn nhiều màu trên màn điện thoại); cd_hai_luoi (hình vẽ code: hai lưới chấm chồng, vân đổi rồi mịn khi thu nhỏ lưới); aiv_nghieng, aiv_nghieng_cu (ảnh AI: người lùi ra xa TV) | chứng minh (hình vẽ code mô phỏng hai lưới chồng nhau; cách "lùi ra" chỉ có ở N8) |
| 9 | Lưu video này lại: lần sau quay TV thấy sọc, chỉnh tốc độ chụp chậm lại trước đã. | K | lời kêu gọi lưu; cách làm là câu 7 | st_gia_dinh_tv (clip kho); aiv_quay_sach, aiv_quay_sach_cu (ảnh AI: màn điện thoại sạch sọc) | chung |

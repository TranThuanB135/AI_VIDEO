# Đối chiếu kế hoạch hình trước khi tạo clip (airpods-pro-3-day-bo-nho-reel), VÒNG 1

Mã kế hoạch: 04a3d2e0ee

Vòng 1, 30/12/2026. Người duyệt không viết kế hoạch này, đọc trong bối cảnh mới.
Đã đọc: `video-ngan` mục 0b, 0c (luật 1 đến 9), 2, 3, 4; `prompt-video-chi-tiet`; `de-tai.md` (điều kiện 1 đến 11); `script.py` (SAY, SHOW, cut, `at=`; mã kịch bản 4db110e445, `duyet.md` vòng 1 SỬA); `tai-nguyen.json` (prompt đầy đủ 3 clip Gemini g_may, g_dev, g_kho; `video.tu/den` từng khóa; `phu` v_nguon, v_gb); `canh-airpods-bo-nho.py` (giống hệt `doc/canh/airpods_bo_nho.py`); `doc/canh/code_chung.py` (so_do_buoc); `doc/phu_hinh.py` (cách dựng nền thẻ: nhòe sigma 3,5, cộng 0,4 giây đuôi, chia `cham`); `doi-chieu-truoc-bang.md` (mã 04a3d2e0ee); `giao-may.md`.
Cột "Lời đang đọc" là phần SHOW rơi vào hình theo `at=`. Tu/den còn tạm (chưa có giọng). **Chưa xem hình thật** (chưa tạo); mockup code chỉ đọc mã, chưa chạy ảnh.

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_mo | Câu 1: "Chào các bạn, dùng" | g_may 0 đến 1,7: tay Nhi cầm điện thoại sáng, thanh dung lượng gần đầy màu đỏ, hộp tai nghe trắng trơn mở nắp ngay bên cạnh | ĐẠT | Đúng điều kiện 7; màn hình sáng, không chữ số; không logo. Nhãn engine "Dữ liệu hệ thống: 137 GB" phải bỏ số (`duyet.md`) |
| o_hero | Câu 1: "AirPods Pro 3" | Ảnh Newsroom Apple-AirPods-Pro-3-hero-250909 trên nền tự vẽ (`dung_anh.py`) | ĐẠT | Ảnh chính thức đúng lúc gọi tên (điều kiện 8); đã thấy ảnh này trên trang Newsroom VN 10/9/2025 |
| a_day | Câu 1: "mà iPhone đầy bộ nhớ?" | g_may 1,7 đến 3,7: đẩy gần màn hình từ góc thấp, phần đỏ dâng gần kín | ĐẠT | Đúng "đầy bộ nhớ"; cùng clip với a_mo, liền đoạn nguồn (1,7). Cùng vật với a_mo nhưng là chuyển động đẩy gần, xen o_hero ở giữa: chấp nhận |
| a_dev | Câu 2: "Theo một nhà phát triển" | g_dev 0 đến 2,6: qua vai người không lộ mặt, cuộn dòng nhật ký trên máy tính ban đêm | ĐẠT | Đúng chủ thể; không mặt, không tên; màn hình sáng, dòng mờ không đọc được |
| a_log | Câu 2: "phân tích trên diễn đàn Apple," | g_dev 2,6 đến 5,2: cận màn hình, dòng tô đỏ, đầu ngón tay chỉ | ĐẠT | Đúng "phân tích" |
| v_nguon0 | Câu 2: "lỗi ở danh mục cập nhật;" | Thẻ chữ code trên nền g_dev 5,2 đến 8,6 (lướt qua bàn: đèn máy tính, cốc, đèn bàn) | LỆCH | Chữ "lỗi ở danh mục cập nhật" phải đổi theo câu 2 mới ("danh sách bản cập nhật tai nghe Apple đưa lên mạng"). Thêm: nền có thể lọt hộp tai nghe trắng và điện thoại (cảnh đặt chúng cạnh máy tính) dưới chữ "Apple": prompt đoạn 5,2 đến 8,6 phải ghi "the phone and the earbud case are NOT in frame" |
| v_nguon1 | Câu 2: "Apple chưa lên tiếng." | Thêm dòng "Apple: chưa lên tiếng" | ĐẠT | Khớp lời; nên thành "chưa lên tiếng công khai" nếu câu 2 đổi |
| s_so | Câu 3: "Số phiên bản tai nghe bị ghi sai thành mười sáu chữ số," | Code ap_so_dai: "tai nghe đang chạy 9.1.47.0", "danh mục cập nhật ghi" 3431000029700000 nhấp nháy, nhãn "16 chữ số" | LỆCH | Sai nguồn: danh mục ghi phiên bản **91** với phần phụ 3,431,000,029,700,000 (N1); số 16 chữ số một mình không phải số phiên bản, và chính "91" lớn hơn "9.1.47.0" mới làm iPhone tưởng có bản mới. Sửa: dòng dưới vẽ "91.3431000029700000" (hai phần khác màu), nhãn "16 chữ số" chỉ vào phần sau, thêm mũi tên hay chữ "lớn hơn" giữa hai dòng; dòng chữ "danh mục cập nhật ghi" đổi theo câu 2 mới ("Apple đưa lên mạng ghi") |
| a_tai | Câu 3: "nên iPhone tưởng luôn có bản mới." | g_may 3,7 đến 6,3: điện thoại nằm phẳng, cận màn hình, vòng tải xanh đầy rồi về không, chạy lại | ĐẠT | Đúng "tưởng luôn có bản mới". Rủi ro chuyển cảnh trong một cú máy: xem gợi ý 1 |
| a_deo | Câu 4: "Mỗi lần kết nối," | g_may 6,3 đến 7,9: cận tai, ngón tay đeo tai nghe trắng trơn | ĐẠT | Đúng "kết nối"; câu 4 không gọi tên AirPods Pro 3 (điều kiện 8) |
| s_vong | Câu 4: "iPhone tạo bảy, tám bản khoảng 18 MB; tai nghe từ chối," | Code ap_vong_tai: mây → mũi tên xuống điện thoại → mũi tên sang tai nghe, dấu X "từ chối", mỗi vòng thêm khối "18 MB", "bản sao thứ 1" tới 8 | ĐẠT | Khớp số và lời (điều kiện 10). Gợi ý 2 về mũi tên tải lặp |
| a_hop0 | Câu 4: "máy không xóa." | g_kho 0 đến 2,6: tay đeo găng đặt thêm một thùng lên chồng ba thùng, ngang hông | ĐẠT (theo lời mới) | Lời phải đổi thành "máy xóa rất chậm" (`duyet.md`); hình thùng chất thêm vẫn khớp. PURPOSE ghi "máy không xóa bản sao": sửa chữ cho đúng |
| a_hop1 | Câu 5: "Máy nhà phát triển đó" | g_kho 2,6 đến 5,6: lùi và ngước dọc cột thùng gần trần | ĐẠT | Đúng ý "rất nhiều" |
| v_gb0 | Câu 5: "lên khoảng 137 GB" | Thẻ chữ code "Máy của nhà phát triển đó", "lên khoảng", "137 GB"; nền g_dev 8,6 đến 10, chậm 1,6 lần | LỆCH | Nền thiếu giây: `phu_hinh.py` lấy (2,3 + 0,4) / 1,6 ≈ 1,69 giây từ 8,6, tới 10,29 giây, quá 10 giây của clip: **đứng khung cuối** (luật 4.8, `phu_hinh.py` sẽ in LƯU Ý). Bảng máy ghi "10,0" vì không tính 0,4 giây đuôi. Thêm: nền là điện thoại thanh đỏ cạnh hộp tai nghe trắng, lần thứ ba cùng vật này (a_mo, a_day) |
| v_gb1 | Câu 5: "sau bốn tuần." | Thêm dòng "Dữ liệu hệ thống, sau 4 tuần" | ĐẠT | Khớp lời (nên đổi "lên khoảng" thành "lên tới khoảng" theo câu 5 mới) |
| o_tap | Câu 6: "Không phải máy nào cũng bị;" | Ảnh Newsroom lifestyle-01 (người đeo AirPods Pro 3 khi tập luyện) trên nền tự vẽ | ĐẠT | Ảnh chính thức; ý "nhiều người vẫn dùng bình thường"; câu không gọi tên nên không bắt buộc, nhưng không sai |
| s_duong | Câu 6: "xem Cài đặt, Cài đặt chung, Dung lượng iPhone, Dữ liệu hệ thống." | so_do_buoc "Kiểm tra ngay": 4 hộp trắng đánh số sáng lần lượt | ĐẠT | Đúng đường dẫn; hộp trắng đánh số, không chép giao diện iOS (điều kiện 9) |
| s_bt | Câu 7: "Nếu tăng nhanh, tạm vào Bluetooth, chọn Quên thiết bị này;" | so_do_buoc "Nếu tăng nhanh": Cài đặt → Bluetooth → Quên thiết bị này | LỆCH | Thiếu bước "bấm chữ i cạnh tên tai nghe" (N4 "Tap the More Info button"); thêm bước theo câu 7 mới: Cài đặt → Bluetooth → chữ i cạnh tên tai nghe → Quên thiết bị này |
| a_hop2 | Câu 7: "kết nối lại là lặp lại." | g_kho 5,6 đến 10: nhìn từ trên xuống, tay đeo găng hạ thêm một thùng lên đỉnh chồng | LỆCH | **Lặp hình theo nội dung**: cùng tay đeo găng, cùng thùng trơn, cùng hành động "đặt thêm một thùng lên chồng" như a_hop0 (câu 4); chỉ khác góc. Người xem thấy hai lần một cảnh. Đổi đoạn 5,6 đến 10 sang hành động khác mà vẫn là "lặp lại", ví dụ: băng chuyền con lăn trơn đưa từng thùng giống hệt tới rơi lên cùng một đống, thùng này nối thùng kia, không có tay; hoặc máy quay nâng cao cho thấy cả sàn kho đầy những cột thùng giống nhau |
| a_chao | Câu 8: "Hẹn gặp lại các bạn nhé." | g_may 7,9 đến 10: Nhi tựa ghế cạnh cửa sổ, đeo tai nghe, nhắm mắt nghe nhạc | ĐẠT | Hình kết thư thái; Nhi quay lưng ba phần tư, không lộ mặt |

Danh sách mọi hình theo nội dung (kiểm lặp): (1) tay cầm điện thoại thanh đỏ + hộp tai nghe mở, ban ngày [a_mo]; (2) ảnh hộp và hai tai AirPods Pro 3 [o_hero]; (3) cận thanh đỏ [a_day, cùng vật 1, đẩy gần]; (4) qua vai người trước máy tính ban đêm [a_dev]; (5) cận dòng đỏ trên màn hình máy tính [a_log]; (6) bàn đêm nhòe + thẻ chữ [v_nguon]; (7) sơ đồ số phiên bản [s_so]; (8) điện thoại nằm phẳng, vòng tải [a_tai]; (9) tai, đeo tai nghe [a_deo]; (10) sơ đồ vòng tải [s_vong]; (11) tay găng đặt thùng, ngang hông [a_hop0]; (12) cột thùng gần trần [a_hop1]; (13) điện thoại nằm ngửa thanh đỏ + hộp tai nghe đóng, ban đêm, nhòe + thẻ số [v_gb, cùng vật 1 và 3 lần thứ ba]; (14) ảnh người đeo khi tập [o_tap]; (15) sơ đồ bước trắng [s_duong]; (16) sơ đồ bước trắng [s_bt, cùng khuôn với 15, đặt liền nhau]; (17) tay găng đặt thùng, từ trên xuống [a_hop2, **lặp 11**]; (18) Nhi tựa ghế nghe nhạc [a_chao]. Không ảnh Newsroom nào dùng hai lần; không hai khóa cắt cùng đoạn nguồn.

Quy định chung đã kiểm cho 3 prompt Gemini: đủ PURPOSE, SCENE, SUBJECT AND ACTION, CAMERA, LIGHT AND COLOR, STYLE photorealistic live-action (không 3D, CGI, hoạt hình); khối tay năm ngón, da, vải; BRANDS và MUST NOT APPEAR cấm logo (nói riêng logo quả táo), chữ giả, chữ số đọc được, chữ Trung, watermark, ngón thừa; màn hình đang dùng sáng suốt và có nội dung (thanh đỏ, vòng tải, dòng nhật ký mờ), chữ số chèn khi dựng; Nhi ít lộ mặt, người g_dev không bao giờ lộ mặt; không chép giao diện app thật (màn hình chỉ có thanh màu, vòng tròn, dòng mờ); không đính ảnh tham chiếu. Mốc SEGMENTS trùng tu/den từng khóa (g_may 0/1,7/3,7/6,3/7,9/10; g_dev 0/2,6/5,2/8,6/10; g_kho 0/2,6/5,6/10).

## Mỗi clip 10 giây có dùng hết không (bảng cuối `doi-chieu-truoc-bang.md`)

| Clip | Dùng | Bỏ phí | Kết quả |
|---|---|---|---|
| g_may.mp4 | 10,0 (a_mo, a_day, a_tai, a_deo, a_chao) | 0 | ĐẠT |
| g_dev.mp4 | 0 đến 8,6 (a_dev, a_log, nền v_nguon gồm 0,4 giây đuôi); 8,6 đến 10 nền v_gb cần khoảng 1,69 giây nguồn, chỉ còn 1,4 | 0, nhưng thiếu khoảng 0,3 giây nguồn | LỆCH (đứng khung cuối); sửa: `cham` khoảng 2,0 cho v_gb, hoặc dời mốc đoạn 3/4 và chia lại sau khi có giọng, rồi chạy lại `--ke-hoach` |
| g_kho.mp4 | 10,0 (a_hop0, a_hop1, a_hop2) | 0 | ĐẠT về giây; LỆCH về lặp hình ở đoạn 5,6 đến 10 (bảng trên) |

Tổng 3 video Gemini Pro 10 giây, 0 credit Flow dự kiến; 2 ảnh Apple; 4 cảnh code (vượt gợi ý 1 đến 2 nhưng `de-tai.md` bắt buộc: chấp nhận).

## Điều kiện hình của de-tai.md
- Điều kiện 4: ĐẠT về hình thức (s_so là code, số nhấp nháy, lời không đọc nguyên số); nội dung số phải sửa thành 91.3431000029700000 (bảng trên, khóa s_so).
- Điều kiện 7: ĐẠT, prompt g_may (a_mo, a_day) ghi "holds the LIT phone upright", "nearly full red storage bar", "NO letters, NO digits, NO labels, NO app interface (the words 'Dữ liệu hệ thống' and the GB number are added in the edit)", "plain white earbud case sits with its lid OPEN", "NO apple logo or any apple-shaped mark ... on the phone, the earbud case, the earbuds"; g_dev cũng có khối BRANDS cấm logo quả táo trên điện thoại, hộp, máy tính.
- Điều kiện 8: ĐẠT, câu duy nhất gọi tên "AirPods Pro 3" là câu 1, cut o_hero đặt `at='AirPods'` (ảnh chính thức đúng lúc đọc tên); tai nghe AI ở a_mo hiện trước chữ "AirPods" (điều kiện 7 bắt buộc), a_deo ở câu 4, a_chao ở câu 8 không gọi tên; prompt g_may ghi "generic, NO logo, NO apple logo, NO text". Lưu ý khi dựng: đo lại mốc "AirPods" sau khi có giọng; thẻ v_nguon có chữ "Apple" nên nền không được có hộp tai nghe (khóa v_nguon0).
- Điều kiện 9: ĐẠT, s_duong và s_bt dùng so_do_buoc (hộp trắng bo góc, số thứ tự trong vòng tròn, mũi tên vàng), không bố cục, biểu tượng, phông iOS; riêng s_bt thiếu một bước (bảng trên).
- Điều kiện 10: ĐẠT, ap_vong_tai có mây, mũi tên tải xuống điện thoại, mũi tên sang tai nghe bật lại dấu X, mỗi vòng thêm khối "18 MB"; prompt g_kho ghi "identical plain brown corrugated cardboard boxes ... NO printed text, NO labels"; chỉ một ẩn dụ (thùng giấy). Nhưng đoạn a_hop2 lặp a_hop0 (bảng trên).
- Điều kiện 11: KHÔNG ÁP DỤNG cho chữ trong prompt (việc lập kế hoạch). Đã kiểm thay: 20 khóa, 18 nội dung khác nhau, trên 15; mỗi câu có cảnh khớp lời trừ các dòng LỆCH; g_may và g_kho dùng 10,0 giây, g_dev thiếu nguồn cho v_gb (bảng trên).

## Lỗi phải sửa
1. a_hop2 lặp a_hop0 theo nội dung: viết lại đoạn 5,6 đến 10 của prompt g_kho (băng chuyền đưa từng thùng tới, hoặc cả sàn kho đầy cột thùng), sửa `minh_hoa` a_hop2.
2. s_so sai số: vẽ "91.3431000029700000", nhãn "16 chữ số" chỉ phần sau, thể hiện "lớn hơn 9.1.47.0"; đổi chữ "danh mục cập nhật ghi" theo câu 2 mới.
3. v_gb thiếu khoảng 0,3 giây nguồn (đứng khung): tăng `cham` khoảng 2,0 hoặc chia lại mốc g_dev; tính cả 0,4 giây đuôi của `phu_hinh.py`.
4. s_bt thiếu bước "chữ i cạnh tên tai nghe".
5. v_nguon0 đổi chữ theo câu 2 mới; prompt g_dev đoạn 5,2 đến 8,6 ghi rõ điện thoại và hộp tai nghe không vào khung (nền của chữ "Apple").
6. Theo `duyet.md`: head beat 'Tải mãi [[không xóa]]' và label '137 GB' ở giây 0 phải sửa; PURPOSE g_kho bỏ chữ "không xóa".
Sửa xong chạy lại `khop_hinh.py --ke-hoach` (mã mới) và giao người duyệt mới.

## Gợi ý (không chặn)
1. g_may là "một cú máy liền" nhưng đổi bốn bối cảnh (cầm máy ở bàn, máy nằm phẳng nhìn từ trên, cận tai, tựa ghế cạnh cửa sổ) mà không tả cách chuyển: Gemini dễ vẽ vật biến hình hay máy tự dịch chỗ ở các mốc. Nên tả chuyển động nối: đoạn 3 "she lays the phone down flat on the table and the camera rises overhead", đoạn 5 "she leans back in the chair at the same table by the window". Khi xem clip, kiểm kỹ các mốc 3,7; 6,3; 7,9.
2. ap_vong_tai vẽ mũi tên tải từ mây xuống ở mỗi vòng, như thể iPhone tải lại 8 lần; nguồn nói bản sao được giải nén lại trên máy ("unpacked over and over", "stages an expanded copy"). Nên vẽ mây tải một lần đầu, các vòng sau là điện thoại tự sinh bản sao; giữ dấu X và khối 18 MB.
3. Nền v_gb (điện thoại thanh đỏ cạnh hộp tai nghe) là lần thứ ba cùng vật với a_mo, a_day. Khác cảnh (đêm, nằm ngửa, nhòe dưới thẻ) nên không chặn; nếu dễ, cho đoạn 8,6 đến 10 dừng ở tay người đó đặt điện thoại xuống hay ở màn hình máy tính có cột thanh tăng dần.
4. s_duong và s_bt cùng khuôn đặt liền nhau: nên đổi màu tiêu đề hay nền s_bt để người xem thấy đã sang bước khác.
5. a_day: cho đẩy gần tới khi màn hình chiếm gần hết khung, ít thấy thân máy, vì lời lúc đó nói "iPhone" mà máy là máy AI (luật 8).
6. Tìm Pixabay, Pexels trước khi tạo (cảnh kho thùng giấy có sẵn nhiều) nếu máy vào được.

Kết luận: SỬA
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

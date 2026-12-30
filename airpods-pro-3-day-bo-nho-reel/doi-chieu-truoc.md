# Đối chiếu kế hoạch hình trước khi tạo clip (airpods-pro-3-day-bo-nho-reel), VÒNG 3

Mã kế hoạch: 0b82de2d8c

Vòng 3, 30/12/2026. Người duyệt không viết kế hoạch này, không ghi vòng 1 hay vòng 2, đọc trong bối cảnh mới.
Đã đọc: `doi-chieu-truoc.md` vòng 2 (mã 4e34f7cf84, ĐẠT) để biết lỗi cũ; SKILL `video-ngan` mục 0b, 0c (luật 1 đến 9); SKILL `prompt-video-chi-tiet`; `video-ngan/references/dung-hinh.md` mục 4B (cắt logo Gemini: giữ x 0,07 đến 0,93, y 0 đến 0,86) và 4C (luật nối, `--xep-lien`); `doc/reel.js` (cut chiếu clip từ khung đầu của đoạn tu/den, khe = tới lúc cut sau vào, cut đầu tiên gồm 0,4 giây lặng đầu, chồng mờ 0,3 giây chạy tiếp hình cũ, nhãn `label` hiện từ giây 0,8 của beat ở y 990); `doc/kiem_chuyen_dong.py` (`xep_lien`: giữ `tu` của hình đầu chuỗi, các hình sau nối tiếp đúng khe thật); `doc/phu_hinh.py` (nền thẻ = `tu` + tổng khe / `cham`); `de-tai.md` (điều kiện 1 đến 11); `script.py` (cuts, `at=`, head, label; mã kịch bản b1a8bb513e, `duyet.md` ĐẠT); `tai-nguyen.json` (prompt đầy đủ g_may, g_dev, g_kho; tu/den từng khóa; `phu`); `doi-chieu-truoc-bang.md` (mã 0b82de2d8c, khớp `khop_hinh.py --ma-kh`); `giao-may.md`; `doc/canh/airpods_bo_nho.py` (giống hệt `canh-airpods-bo-nho.py`, đã `diff`).
Khe ước: tự mô phỏng `reel.js` (0,4 giây lặng đầu, cue `at=` theo vị trí từ, 0,12 giây trước câu, đuôi 0,45 giây trước thẻ cuối, 1,2 giây cuối phim) ở hai nhịp: 0,296 giây một tiếng (`check.py`) và 0,318 (nhịp đo được trên reel RAM đã thu, gồm cả ngắt câu); đếm tiếng theo `say` (số đọc thành chữ), không theo `show`. **Chưa xem clip thật** (chưa tạo).

## Đổi từ vòng 2 và kiểm riêng
Chỉ đổi: thêm câu "FRAMING (always): keep the hands, phone screens, the earbud case and every object that matters inside the upper 80% of the frame and away from the left and right edges; the bottom 15% and the side edges of every frame are cropped away in the edit." trước STYLE ở cả 3 prompt (g_may, g_dev, g_kho). Lời đọc, cuts, tu/den, `phu`, cảnh code không đổi (so với bảng vòng 2).

Kiểm rủi ro cắt (vùng bị bỏ: 14% đáy, 7% mỗi mép bên):
- **g_may 0 đến 1,6 (a_mo, giây 0 của reel, điều kiện 7): ĐẠT.** Máy quay "medium close-up at table height", điện thoại cầm dựng, hộp tai nghe mở nắp "RIGHT BESIDE the phone on the table": máy quay ngang mặt bàn thì mặt bàn (chỗ hộp đứng) nằm quanh giữa khung, không ở 14% đáy; điện thoại và hộp đứng cạnh nhau ở cỡ cận trung vừa trong bề ngang 0,07 đến 0,93. Câu FRAMING ghi rõ "the earbud case ... inside the upper 80%". Rủi ro còn lại không do cắt: nhãn trắng "Dữ liệu hệ thống tăng vọt" hiện từ giây 0,8 ở y 990 đến khoảng 1060 của khung dựng (tương ứng khoảng 0,44 đến 0,47 chiều cao clip gốc) có thể che đúng hộp tai nghe hoặc thanh đỏ: máy local xem ở `preview.py` (mục cuối).
- **a_day (g_may 1,6 đến 3,5): ĐẠT.** Màn hình chiếm gần hết khung; cắt hai mép và đáy chỉ mất viền thân máy và phần đáy màn hình; thanh đỏ nằm "across the middle of the screen" nên còn nguyên. Câu FRAMING ("away from the left and right edges") hơi ngược "fills almost the whole frame", nhưng AI theo câu nào thì hình vẫn đúng ý "đầy bộ nhớ".
- **a_hop2 (g_kho 7,8 đến 10): ĐẠT.** Hành động chính là thùng chạy nối nhau trên băng chuyền ngang hông; "the camera slowly rises" và câu FRAMING giữ băng chuyền trong 80% trên. Đống thùng cuối băng có thể nằm thấp và bị cắt một phần: không mất ý "lặp lại".
- a_deo, a_chao, a_dev, a_log, a_tang, a_hop0, a_hop1: chủ thể (tai, đầu, màn hình máy tính, tay găng, cột thùng) đều ở giữa hoặc trên khung theo SEGMENTS: không rủi ro mới.
- Câu FRAMING dùng chung có nhắc "phone screens, the earbud case" ở cả g_dev và g_kho, là hai clip không được có điện thoại hay hộp tai nghe (g_dev ghi hai lần "NO phone and NO earbud case"). Là chữ thừa có thể gợi AI vẽ thêm vật; không chặn vì g_dev đã cấm hai lần rõ ràng, đoạn nền thẻ (3,3 đến 8,1) bị thẻ tối che gần hết, và máy local đã phải kiểm "không có điện thoại hay hộp tai nghe ở bất kỳ giây nào" (gợi ý 1).

## Bảng từng khóa

| Khóa | Lời đang đọc lúc hình hiện | Cảnh dự định (đoạn giây prompt hoặc đồ họa) | Kết quả | Lý do |
|---|---|---|---|---|
| a_mo | Câu 1: "Chào các bạn, dùng" | g_may 0 đến 1,6: tay Nhi cầm điện thoại sáng, thanh đỏ gần đầy; hộp tai nghe trắng trơn mở nắp ngay cạnh | ĐẠT | Đúng điều kiện 7; chuyển động từ khung 0; FRAMING giữ hộp trong 80% trên |
| o_hero | Câu 1: "AirPods Pro 3" | Ảnh Newsroom Apple hero (hộp sạc, hai tai) | ĐẠT | Ảnh chính thức đúng lúc đọc tên (điều kiện 8); dùng 1 lần |
| a_day | Câu 1: "mà iPhone đầy bộ nhớ?" | g_may 1,6 đến 3,5: đẩy gần tới khi màn hình gần kín khung, thanh đỏ dâng gần kín | ĐẠT | Đúng "đầy bộ nhớ" |
| a_dev | Câu 2: "Theo một nhà phát triển" | g_dev 0 đến 1,5: qua vai người không lộ mặt, cuộn dòng nhật ký ban đêm | ĐẠT | Đúng chủ thể, không mặt, màn hình sáng không chữ đọc được |
| a_log | Câu 2: "phân tích trên diễn đàn Apple," | g_dev 1,5 đến 3,3: cận màn hình, dòng tô đỏ, đầu ngón tay chỉ | ĐẠT | Đúng "phân tích"; liền a_dev |
| v_nguon0 | Câu 2: "lỗi ở danh sách cập nhật tai nghe" | Thẻ chữ trên nền g_dev từ 3,3 (bàn đêm, không điện thoại, không hộp tai nghe) | ĐẠT | Chữ khớp lời |
| v_nguon1 | Câu 2: "Apple đưa lên mạng;" | Thêm "tai nghe Apple đưa lên mạng" | ĐẠT | Khớp lời |
| v_nguon2 | Câu 2: "Apple chưa lên tiếng." | Thêm "Apple: chưa lên tiếng" | ĐẠT | Khớp lời |
| s_so | Câu 3: "Số phiên bản ... mười sáu chữ số," | Code ap_so_dai (4,8 giây): 9.1.47.0 rồi 91.3431000029700000, nhấp nháy, "16 chữ số" | ĐẠT | Điều kiện 4; khe mô phỏng 4,5 giây cộng 0,3 chồng mờ: vừa đủ (máy local dựng lại theo khe thật) |
| s_lon | Câu 3: "lớn hơn bản đang chạy," | Code ap_so_lon (2,0 giây): 91 > 9 | ĐẠT | Đúng phép so |
| a_tai | Câu 3: "nên iPhone tưởng luôn có bản mới." | g_may 3,5 đến 5,6: máy đặt nằm, nhìn từ trên, vòng tải đầy rồi về không | ĐẠT | Đúng "tưởng luôn có bản mới" |
| a_deo | Câu 4: "Mỗi lần kết nối," | g_may 5,6 đến 7,1: cận tai, ngón tay đeo tai nghe trắng trơn | ĐẠT | Câu không gọi tên hãng (điều kiện 8); liền a_tai |
| s_vong | Câu 4: "iPhone tạo bảy, tám bản sao ... từ chối," | Code ap_vong_tai (4,8 giây): mây tải 1 lần, chép lại, X từ chối, khối 18 MB chồng tới 8 | ĐẠT | Điều kiện 10 |
| a_hop0 | Câu 4: "máy xóa rất chậm, ngừng hẳn khi đang kết nối." | g_kho 0 đến 3,1: tay găng nhấc rất chậm một thùng đi, đống gần như nguyên | ĐẠT | Đúng "xóa rất chậm" |
| a_hop1 | Câu 5: "Trên máy nhà phát triển đó," | g_kho 3,1 đến 5,0: lùi, ngước dọc cột thùng gần trần | ĐẠT | Liền a_hop0 và nền v_gb |
| v_gb0 | Câu 5: "Dữ liệu hệ thống" | Thẻ chữ trên nền g_kho từ 5,0, chậm 1,4 | ĐẠT | Nói rõ một máy (điều kiện 3). Nền: xem mục giây, phải tăng `cham` sau khi thu giọng |
| v_gb1 | Câu 5: "lên tới 137 GB" | Thêm "lên tới", "137 GB" | ĐẠT | Mức T |
| v_gb2 | Câu 5: "sau bốn tuần." | Thêm "sau 4 tuần" | ĐẠT | Khớp lời |
| o_tap | Câu 6: "Không phải máy" | Ảnh Newsroom lifestyle-01 | ĐẠT | Ảnh chính thức, 1 lần |
| o_tau | Câu 6: "nào cũng bị;" | Ảnh Newsroom lifestyle-02 (người trên tàu) | ĐẠT | Ảnh chính thức, 1 lần |
| s_duong | Câu 6: "xem Cài đặt, ... Dữ liệu hệ thống." | `so_do_buoc` nền sáng, 4 hộp sáng lần lượt | ĐẠT | Điều kiện 9 |
| a_tang | Câu 7: "Nếu mục này tăng nhanh," | g_dev 8,1 đến 10: biểu đồ cột tăng nhanh, cột cuối đỏ, không chữ số | ĐẠT | Khác nội dung màn hình với a_dev, a_log |
| s_bt | Câu 7: "tạm vào Cài đặt, Bluetooth, ... Quên thiết bị này;" | Code ap_buoc_bt nền tối viền hổ phách, 4 bước | ĐẠT | Điều kiện 9, khác màu s_duong |
| a_hop2 | Câu 7: "kết nối lại là lặp lại." | g_kho 7,8 đến 10: băng chuyền đưa thùng tới, không tay | ĐẠT | Đúng "lặp lại"; khác a_hop0 |
| a_chao | Câu 8: "Hẹn gặp lại các bạn nhé." | g_may 7,1 đến 10: Nhi tựa ghế, đeo tai nghe, nhắm mắt, ba phần tư lưng | ĐẠT | Hình kết thư thái, không lộ mặt |

Lặp hình theo nội dung: như vòng 2 (21 nội dung khác nhau trên 25 khóa; ảnh Apple mỗi ảnh 1 lần; thùng giấy 4 cảnh khác hành động; máy tính ban đêm 3 khóa khác nội dung màn hình). Không đổi, không lặp. Không logo, không chữ hãng trên máy, hộp, tai nghe, máy tính (BRANDS và MUST NOT APPEAR ở cả 3 prompt); không chép giao diện app thật. Chữ to không đè chữ: như vòng 2 (đã dựng thử ở vòng 2; vòng này không đổi cảnh code, thẻ hay `head`).

## Mỗi clip 10 giây có dùng hết không

| Clip | Dùng theo kế hoạch | Mô phỏng khe thật (0,296 / 0,318 giây một tiếng, gồm 0,3 chồng mờ) | Kết quả |
|---|---|---|---|
| g_may.mp4 | 10,0 (a_mo 0 đến 1,6; a_day 1,6 đến 3,5; a_tai 3,5 đến 5,6; a_deo 5,6 đến 7,1; a_chao 7,1 đến 10) | cần khoảng 10,5 / 11,1 giây: a_mo cần khoảng 1,8 (gồm 0,4 giây lặng đầu) so với 1,6; a_chao cần khoảng 3,1 đến 3,4 (gồm 1,2 giây cuối phim) so với 2,9 | ĐẠT có lưu ý: không bỏ phí giây nào; thiếu khoảng 0,5 đến 1,1 giây, gỡ được không tốn lượt (mục "Máy local", bước sau giọng) |
| g_dev.mp4 | 10,0 (a_dev; a_log; nền v_nguon 3,3 đến khoảng 8,0; a_tang 8,1 đến 10) | nền v_nguon cần khoảng 5,2 đến 5,6 giây thẻ / 1,1 = 4,7 đến 5,1 giây nguồn, tới khoảng 8,0 đến 8,4 | ĐẠT; sau giọng tăng `cham` v_nguon lên 1,3 nếu nền chạm 8,1 |
| g_kho.mp4 | 10,0 (a_hop0; a_hop1; nền v_gb 5,0 trở đi; a_hop2 7,8 đến 10) | `say` của thẻ v_gb đọc "một trăm ba mươi bảy gi ga bai" (8 tiếng, `check.py` chỉ đếm "137 GB" là 3): thẻ khoảng 5,4 đến 5,8 giây / 1,4 = 3,9 đến 4,1 giây nguồn, tới khoảng 8,9 đến 9,1, **chồng đoạn a_hop2 (7,8)** | ĐẠT; sau giọng BẮT BUỘC tăng `cham` v_gb lên 2,1 (hoặc tới khi nền dừng trước 7,8) |

Không phần dư giữa hai cut liền nhau cùng clip (a_dev, a_log; a_tai, a_deo; a_hop0, a_hop1 đều có đoạn bằng khe, phần dư nằm cuối chuỗi). Không đoạn nguồn nào ngắn hơn khe `check.py` quá 0,2 giây (`check.py`: 0 lưu ý). Tổng 3 video Gemini Pro 10 giây, 0 credit Flow.

## Điều kiện hình của de-tai.md
- Điều kiện 4: ĐẠT, s_so là code (ap_so_dai), 16 chữ số nhấp nháy, nhãn "16 chữ số"; lời không đọc nguyên số (không thuộc prompt AI, kiểm trên mã cảnh).
- Điều kiện 7: ĐẠT, prompt g_may (a_mo, a_day, cùng chuỗi ở a_tai, a_deo, a_chao): "holds the LIT phone upright toward the camera", "nearly full red storage bar", "NO letters, NO digits, NO labels, NO app interface", "RIGHT BESIDE the phone ... the plain white earbud case sits with its lid OPEN ... from the very first frame", "NO apple logo or any apple-shaped mark ... on the phone, the earbud case, the earbuds"; câu FRAMING mới giữ "the earbud case" trong 80% trên; g_dev, g_kho cũng cấm logo quả táo.
- Điều kiện 8: ĐẠT, câu duy nhất gọi tên "AirPods Pro 3" là câu 1, o_hero `at='AirPods'` (ảnh Newsroom); tai nghe AI ở a_mo (trước chữ tên), a_deo (câu 4), a_chao (câu 8) là "generic, NO logo, NO apple logo, NO text"; g_dev "NO phone and NO earbud case anywhere" vì thẻ nền có chữ Apple.
- Điều kiện 9: ĐẠT, s_duong và s_bt chỉ là hộp đánh số và chữ đường dẫn tiếng Việt, không bố cục, biểu tượng, phông iOS (không thuộc prompt AI, kiểm trên mã cảnh).
- Điều kiện 10: ĐẠT, ap_vong_tai (mây, X từ chối, khối 18 MB chồng lên); prompt g_kho "identical plain brown corrugated cardboard boxes ... NO printed text, NO labels, NO stickers, NO barcodes, NO logos", băng chuyền "NO text, NO labels, NO logos"; một ẩn dụ duy nhất.
- Điều kiện 11: KHÔNG ÁP DỤNG, việc lập kế hoạch, không phải chữ trong prompt; đã kiểm thay: 25 khóa, 21 nội dung khác nhau, mỗi câu có cảnh khớp lời, 3 clip Gemini 10 giây đều được giao đủ 10 giây.

## Gợi ý (không chặn; sửa prompt hay `phu` thì mã kế hoạch đổi, phải chạy lại `--ke-hoach` và duyệt lại)
1. Câu FRAMING ở g_dev và g_kho nhắc "phone screens, the earbud case" trong khi hai clip này không có điện thoại hay hộp tai nghe. Nếu còn sửa prompt vì lý do khác, thay ở g_dev bằng "keep the person's hands, the laptop screen and every object that matters inside ..." và ở g_kho bằng "keep the gloved hand, the boxes, the conveyor and every object that matters inside ..." (phần sau giữ nguyên). Không sửa riêng vì việc này.
2. Gợi ý vòng 2 số 3 và 4 (tiêu đề s_bt "Nếu Dữ liệu hệ thống tăng nhanh"; đổi tông nền s_vong) vẫn còn, không chặn.

## Máy local phải kiểm khi tạo clip và dựng
- g_may giây 0 đến 1,6: thấy cùng lúc điện thoại sáng thanh đỏ và hộp tai nghe trắng mở nắp, **cả hai còn trọn sau khi cắt** x 0,07 đến 0,93, y 0 đến 0,86; không logo quả táo, không chữ số trên màn hình; các chỗ chuyển 3,5 / 5,6 / 7,1 là máy quay di chuyển liền, không vật biến hình; Nhi không lộ mặt rõ. Hộp nằm sát đáy hay sát mép (bị cắt) thì không dùng, báo lại.
- g_dev: không có điện thoại hay hộp tai nghe ở bất kỳ giây nào (câu FRAMING có nhắc hai vật này); người không lộ mặt; không logo trên nắp máy; dòng nhật ký không đọc được.
- g_kho: thùng và băng chuyền không chữ, không nhãn; không có điện thoại hay hộp tai nghe; 0 đến 3,1 tay nhấc thùng ĐI; 7,8 đến 10 không có tay.
- Mỗi clip: cắt logo ngôi sao Gemini (x 0,07 đến 0,93, y 0 đến 0,86), mở xem khung đầu, giữa, cuối mỗi đoạn tu/den sau cắt; đo rớt khung `lam_muot_clip.py --do`; mỗi prompt tạo đúng một lần, trượt thì báo, không tự tạo lại.
- `preview.py`: nhãn "Dữ liệu hệ thống tăng vọt" (hiện từ giây 0,8, y 990) có che hộp tai nghe ở a_mo hay hộp trong ảnh o_hero không; che o_hero thì dời ảnh bằng `TAM_RIENG = {'o_hero': 760}` trong `dung_anh.py`.
- Sau khi thu giọng, trước khi dựng (không tạo lại clip, không thu lại giọng):
  - `phu`: tăng `cham` của v_gb lên 2,1 (hoặc lớn hơn) cho nền v_gb dừng trước 7,8 giây của g_kho; tăng `cham` của v_nguon lên 1,3 nếu nền v_nguon chạm 8,1 giây của g_dev. Phải tính theo khe thật của `timeline.json`, vì `say` thẻ v_gb đọc số thành 8 tiếng.
  - g_may thiếu khoảng 0,5 đến 1,1 giây: chạy `kiem_chuyen_dong.py`, rồi gỡ không tốn lượt: dời cue `at` của a_day từ 'mà iPhone' sang 'đầy bộ nhớ' (ảnh o_hero hiện lâu hơn đúng lúc đọc tên, g_may bớt khoảng 0,6 giây; không đổi mã kịch bản, không đổi mã kế hoạch), xếp lại tu/den nối tiếp theo khe thật, phần còn thiếu dồn về đuôi a_chao (cảnh gần đứng yên). Nếu đứng hình vẫn quá 0,25 giây thì báo, không tự tạo clip.
  - Đo mốc "AirPods" (o_hero hiện đúng lúc đọc tên); dựng lại cảnh code với `giay` không ngắn hơn khe thật cộng 0,3 giây (s_so đang sát nhất).
- Ảnh Newsroom: mở gói tải, đọc thông báo pháp lý; o_tau phải đúng ảnh người trên tàu.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

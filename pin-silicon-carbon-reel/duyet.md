# Duyệt kịch bản: pin-silicon-carbon (Pin silicon-carbon là gì, khác pin thường ở đâu), VÒNG 2

Mã kịch bản: 1dcc82a60f
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 29/12/2026, vòng 2. Không viết kịch bản này và không ghi vòng 1. Đã đọc `duyet.md` vòng 1 (mã df62fed003, SỬA), rồi đọc lại toàn bộ `de-tai.md`, `research.md`, `kich-ban.md`, `script.py`, `title.txt`, `tieu-de-de-xuat.md`, kết quả `check.py`.

Nguồn T tự mở lại ngày 29/12/2026 bằng công cụ tải trang (không dựa vào ghi chú người viết):
- N1 Nano-Micro Letters, DOI 10.1007/s40820-024-01388-3 (link.springer.com, bản lưu): "theoretical capacity of 4200 mAh g−1"; "commercial graphite anodes possess an added theoretical capacity limited to 372 mAh g−1"; "The rapid capacity decay chiefly arises from the considerable volume change (~ 400%) during lithiation and delithiation." Khớp câu 4, 5, 6.
- N2 trang pin Honor (honor.com/uk, không ghi ngày): "swapping out graphite for silicon in the negative electrode"; silicon "can expand up to 300% in volume and has a shorter lifespan"; cực âm silicon-carbon là cách Honor xử lý các nhược điểm đó; Magic V3 "third-generation silicon-carbon battery", "up to 10% silicon" ở cực âm; hỏi đáp "larger battery capacity without adding bulk"; pin silicon nguyên chất "10 times the power density of a graphite one". Khớp câu 3, 5, 6, 7.
- N3 Znews 22/12/2026, 18:07 (Việt Anh): "Một viên pin Si-C 5.000 mAh vẫn chứa lượng điện tương đương pin Li-ion 5.000 mAh."; "Lợi thế thực sự của Si-C nằm ở khả năng nén nhiều năng lượng hơn trong cùng một không gian."; "Silicon giãn nở tới khoảng 300% trong quá trình sạc". Khớp câu 7.

`check.py` (mã 1dcc82a60f): 8 câu, **153 từ đọc, ước ~48 giây**; 22 hình trong ~42 giây theo khe. 5 HỎNG đều thuộc loại bình thường ở bước này (kế hoạch hình chờ duyệt vòng 2, clip chưa tạo, nguồn và giấy phép, bảng ảnh). LƯU Ý: câu 2 chỉ có hình chung; a_bb2 thiếu 0,2 giây so với khe ước (xem lại khi có giọng).

## Lỗi vòng 1: đã sửa chưa
| Lỗi vòng 1 | Trạng thái vòng 2 |
|---|---|
| Cả bài dài ~55 giây (175 từ) | ĐÃ SỬA. Bỏ câu "nhét thêm điện vào thân máy mà không dày lên"; còn 153 từ, ~48 giây, đúng ngưỡng vòng 1 đặt ("không quá ~48 giây"). `kich-ban.md` ghi đúng số của `check.py`. Vẫn dài hơn khung 45 giây khoảng 3 giây: ghi ở mục So với số liệu, không chặn. |
| Câu 6 chủ thể "pin nhanh giảm dung lượng" | ĐÃ SỬA. Nay là "Silicon phồng co mãi thì nhanh mất dung lượng": chủ thể là silicon, đúng N1 ("rapid capacity decay ... volume change") và N2 ("shorter lifespan"). `research.md` đã thêm câu N2 "To tackle these issues, HONOR uses a silicon-carbon anode" làm căn cứ vế "nên hãng chỉ trộn ít". |
| Câu 5 "hút càng nhiều càng phồng" mơ hồ khi chỉ nghe | ĐÃ SỬA. Nay là "giữ càng nhiều điện càng phồng", nối với câu 4 "giữ được 4.200 mAh": nghe riêng vẫn hiểu silicon giữ điện. Cột Giọng nhấn "càng phồng". |
| Gợi ý 1: "cực âm của pin" ở câu 2 | Chưa đổi; câu 2 nay mở bằng "Khác ở cực âm", nối liền câu hỏi về pin ở câu 1 nên vẫn rõ. Không chặn. |
| Gợi ý 2: ghi chú nền thẻ Honor lệch thực tế | ĐÃ SỬA. `research.md` mục Giới hạn 7, bảng câu 6 và `ghi_chu` của `tai-nguyen.json` đều ghi nền hỗn hợp bột (p_bot), khớp `phu`. |
| Gợi ý 3: `title.txt` thêm "nguyên chất" | Chưa sửa. Không chặn (xem gợi ý dưới). |
| Gợi ý 4: thống nhất "trộn thêm" và "thay một phần" | Chưa; cả hai cách đều đúng N2. Không chặn. |
| Gợi ý 5: chạy lại `khop_hinh.py --ke-hoach` | ĐÃ LÀM, mã kế hoạch mới 650b0dd476 (duyệt ở `doi-chieu-truoc.md` vòng 2). |

## Kiểm điều kiện của `de-tai.md` (người duyệt đề tài)
1. Chủ thể: ĐẠT. Câu 3 "Pin này vẫn là pin lithium-ion" không gán cho Honor, `research.md` dẫn N1. Câu 6 "Honor ghi pin thế hệ ba trên máy gập Magic V3 có tới 10% silicon": đúng chủ thể, đúng máy, không thành số chung; thẻ chữ v_honor1 ghi thêm "ở cực âm".
2. Số lý thuyết: ĐẠT. Câu 4 "Trên lý thuyết, mỗi gam silicon nguyên chất", "hơn mười lần". Câu 3 nói "chỉ thay một phần" trước, câu 6 nói "chỉ trộn ít" sau, nên người nghe không hiểu pin giữ gấp mười lần.
3. Độ phồng: ĐẠT. "khoảng 300 đến 400%", `research.md` ghi cả N2 300% và N1 khoảng 400%; không đổi thành "gấp X lần".
4. Bất ngờ ở câu 3: ĐẠT. Theo số từ, câu 3 khoảng giây 7,5 đến 11, trong khoảng 8 đến 12; `kich-ban.md` có ghi vị trí.
5. Câu mang đi: ĐẠT. Câu 7 chỉ nói số mAh là lượng điện, silicon-carbon giải thích vì sao số lớn mà máy mỏng (N2, N3). Không hứa dùng lâu hơn, không "bền hơn", không "chai nhanh hơn" (câu 6 đã đổi chủ thể về silicon).
6. Không nói Magic5 là máy đầu tiên, không gọi tên máy 2026: ĐẠT.
7 đến 12 (hình): duyệt ở `doi-chieu-truoc.md` vòng 2.
13. `research.md` N4 ghi chưa kiểm được video Facebook, YouTube, TikTok và các số đã có trong bài CellphoneS 25/07/2026: ĐẠT.

## Cả bài
1. Câu hỏi của người xem: rõ ở câu 1, đúng `hook_q` ("Pin silicon-carbon trên điện thoại mới khác pin thường ở chỗ nào?").
2. Bất ngờ ở câu: câu 3 "vẫn là pin lithium-ion, chỉ thay một phần than chì bằng silicon" (kỹ thuật 6, cãi ý "loại pin mới hẳn"). Bất ngờ thứ hai ở câu 6: Honor chỉ trộn tới 10% silicon (kỹ thuật 7).
3. Đặc thù: có. Cực âm, than chì, 4.200 mAh mỗi gam (372 trên thẻ), 300 đến 400%, Honor Magic V3 tới 10%. Thay đề tài khác thì bài không đọc được.
4. Hình ảnh so sánh: một ẩn dụ xuyên bài, miếng bọt biển (câu 5, hình ở câu 4 làm nền thẻ số, câu 5, câu 6). Không ẩn dụ thứ hai.
5. Một mạch (câu bỏ được): hỏi (1) → ở cực âm (2) → vẫn là lithium-ion, thay một phần (3) → vì sao silicon hấp dẫn (4) → nhưng phồng (5) → nên chỉ trộn ít, Honor 10% (6) → kết khi xem máy (7) → chào (8). Không còn câu bỏ được.
6. Kết: `ket='chot'` đúng: câu 7 là kết luận mang đi khi xem máy; câu 8 "Hẹn gặp lại các bạn nhé." có beat riêng. Không hỏi mở, không xin bình luận.
7. Tiêu đề khớp nội dung: dòng 1 `title.txt` "Pin silicon-carbon vẫn là pin lithium-ion, chỉ trộn thêm silicon vào cực âm" khớp câu 1, 3, 6. Thân mô tả khớp câu 4 đến 7.

Tám kỹ thuật: 1 (câu 1), 3 (bọt biển), 5 (số, câu 4 đến 6), 6 (câu 3), 7 (câu 6), 8 (câu 7). Đủ mức tối thiểu.

## 3 giây đầu
1. Câu 1 nói: "pin silicon-carbon trên điện thoại mới khác pin thường ở chỗ nào", một ý, không liệt kê. 15 từ, đọc khoảng 4,5 giây.
2. Chữ trên hình: "Pin silicon-carbon?" (2 chữ), từ khung 0 suốt 3 giây đầu, không trùng y lời đọc; tắt tiếng vẫn biết video nói về loại pin này.
3. Hình 0,1s / 1,5s / 3s: tay xoay điện thoại trơn rất mỏng sang cạnh bên, màn hình sáng biểu tượng pin (a_xoay) / tay cắm dây sạc, màn hình vẫn sáng, hiện tia sạc (a_sac) / cận thanh xanh trong biểu tượng pin đầy dần (a_pin). **Chưa xem hình thật, chỉ đọc `script.py` và prompt p_may.** Lỗi "screen lights up" của vòng 1 đã sửa thành "the screen stays lit".
4. Nghe và nhìn cùng một ý: có (pin trên điện thoại mới, chiếc điện thoại mỏng đang sạc, biểu tượng pin).
5. Câu 1 bắt đầu bằng lời chào người xem: có, gộp cùng câu, ngắn: "Chào các bạn, pin silicon-carbon trên điện thoại mới khác pin thường ở chỗ nào?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 8 câu. Không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ mơ hồ đã soát ("thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có. "Khác ở cực âm" (câu 2) trả lời thẳng câu hỏi về pin ở câu 1. "Pin này" (câu 3) trỏ pin silicon-carbon ở câu 1. "giữ càng nhiều điện" (câu 5) đã nói rõ silicon giữ gì. "pin thế hệ ba" (câu 6) đứng sau "Honor ghi" nên hiểu là pin của Honor. "số đó" (câu 7) trỏ "số mAh" ngay trong câu.

## So với số liệu (references/so-lieu-trang.md, bộ A và B đọc ngày 16/12/2026)
1. Mở đầu giống bài: kiểu mở giữ tốt "Gõ hai cái vào lưng iPhone" (tay cầm máy ở 0,1 giây, 44% qua 3 giây, bộ A); khác ở chỗ đây là tay trong clip AI. Không giống các bài thấp (hình vẽ, người lạ, khung tối, câu 1 liệt kê).
2. Độ dài: ~48 giây theo số từ, ~42 giây theo khe hình. Dài hơn khung 35 đến 45 giây (bộ B) và 38 đến 45 giây của `de-tai.md` khoảng 3 giây theo ước số từ; dưới trần 60 giây. Giữ vì mỗi câu còn lại đều đẩy mạch (không còn câu bỏ được); đo lại khi có giọng, chủ quyết nếu bản thật vượt 48 giây.
3. Bất ngờ ở khoảng giây: câu 3, khoảng giây 7,5 đến 11, đúng khuyến nghị 8 đến 12 (bộ B). Câu 6 (10%) khoảng giây 29 đến 38.
4. Kết hợp dạng: giải thích có tin, kết `chot`; không xin chia sẻ, bình luận. Không phải video mẹo nên không cần bước bấm.
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, đến nay 13 ngày: chưa quá 14 ngày nhưng sát hạn; nhắc chủ gửi ảnh số liệu mới trước reel kế tiếp.

## Giọng
Cột Giọng đủ 8 câu, ghi chú hợp nghĩa câu (câu 3 hạ giọng gỡ hiểu lầm, câu 5 đổi giọng ở "Nhưng"). Các chỗ ngắt trong bảng đều có `<#0.2#>` hoặc `<#0.3#>` trong `say` (sau lời chào, sau "lithium-ion", sau "bọt biển", sau "chỉ trộn ít", sau "xem máy", trước câu chào). Không dùng `cam=`: chấp nhận.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

(Không còn lỗi phải sửa.)

Gợi ý không bắt buộc (sửa chữ nào của lời đọc thì mã đổi và phải duyệt lại):
1. `title.txt` thân mô tả: "mỗi gam silicon giữ điện gấp hơn 10 lần than chì" nên thêm "nguyên chất" cho khớp điều kiện 2 như lời đọc (không đổi mã kịch bản).
2. Docstring `script.py` còn ghi "khoảng 45 giây"; nên ghi ~48 giây như `kich-ban.md`.
3. Khi nghe bản giọng: kiểm "mAh" đọc thành "mi li am pe giờ", "Magic V ba", "silicon-carbon", "lithium-ion" như `kich-ban.md` đã dặn.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

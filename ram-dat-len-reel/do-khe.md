# Đo khe thật sau khi thu giọng (21/12/2026, mã kịch bản 63cc120805)

Giọng 11max thu một lần, **784 credit** (682 ký tự x 1,15; chủ đồng ý "784 credit"), số dư trước lúc thu 866.767. Tổng thời lượng **42,9 giây** (câu chính 33,9 giây, thẻ cuối 9,0 giây), dưới trần 45 giây của bộ B. File giọng và `timeline.json` ở `%TEMP%\doc_ram-dat-len` (thư mục làm việc của `run.py`); bản đo dưới đây tính lại cách `reel.js` chia hình (mốc `at` theo từ có giờ, trừ 0,06 giây; khe tối thiểu 0,3 giây) từ `timeline.json`, **là mô phỏng của phiên viết, chưa phải bản dựng thật**.

Bất ngờ (câu 4) bắt đầu giây **11,9**: nằm trong khoảng 8 đến 12 của bộ B, sát mép trên.

| Câu | Từ giây | Đến giây |
|---|---|---|
| 1 | 0,0 | 4,1 |
| 2 | 4,1 | 7,7 |
| 3 | 7,7 | 11,9 |
| 4 | 11,9 | 19,6 |
| 5 | 19,6 | 24,5 |
| 6 | 24,5 | 33,9 |
| 7 (thẻ cuối) | 33,9 | 42,9 |

| Câu | Khóa | Khe (giây) | Clip (giây) | Thiếu (giây) |
|---|---|---|---|---|
| 1 | r_lay_ram | 1,3 | 1,5 | đủ |
| 1 | r_lat_ram | 2,8 | 2,1 | 0,7 |
| 2 | r_the_gia | 1,6 | 1,5 | 0,1 |
| 2 | r_mo_laptop | 2,0 | 1,5 | 0,5 |
| 3 | r_wafer_xa | 2,0 | 1,9 | 0,1 |
| 3 | r_wafer_vien | 2,2 | 1,8 | 0,4 |
| 4 | r_mc_tien | 2,3 | 1,8 | 0,5 |
| 4 | r_wafer_dai | 1,6 | 1,7 | đủ |
| 4 | r_cam_dt | 1,8 | 2,1 | đủ |
| 4 | r_wafer_cau_vong | 2,0 | 1,3 | 0,7 |
| 5 | r_mc_den, r_mc_tran, r_mc_san, r_mc_cuoi | 1,1 đến 1,4 | 1,6 đến 2,2 | đủ (còn dư) |
| 6 | r_dat_lai | 2,8 | 2,0 | 0,8 |
| 6 | r_lac_dau | 2,0 | 2,2 | đủ |
| 6 | **r_lung_dt** | **4,7** | 2,5 | **2,2** |
| 7 | r_nhin_hai_may | 2,3 | 2,4 | đủ |
| 7 | r_hai_may | 2,0 | 1,8 | 0,2 |
| 7 | **r_wafer_chong** | **4,6** | 3,3 | **1,3** |

**Tổng đứng hình ước khoảng 7,5 giây** (engine giữ khung cuối khi clip ngắn hơn khe), gần với ước 7,3 giây của `duyet.md`. Chỗ nặng nhất: cuối câu 6 (`r_lung_dt` thiếu 2,2 giây, cô gái đứng hình khi cầm điện thoại) và hình cuối (`r_wafer_chong` thiếu 1,3 giây). Nhẹ: `r_dat_lai` 0,8; `r_lat_ram` và `r_wafer_cau_vong` mỗi cái 0,7.

Cách sửa không đổi lời đọc: (a) thêm cắt thứ ba vào beat `du_bao` (câu 6 dài 9,4 giây, đang có ba hình) và vào thẻ cuối; (b) câu 5 đang dư clip (cả bốn hình 1,1 đến 1,4 giây khe so với clip 1,6 đến 2,2 giây) nên dùng bớt ở đó cho câu 4 và 6; (c) hình mới ở câu 6 và thẻ cuối chỉ có thể là đoạn chưa dùng (phòng máy chủ giây 9 đến 10, cửa hàng giây 0 đến 1,4) hoặc clip Gemini tạo thêm, khi chủ cho phép. Hình lặp đã nêu ở `duyet.md` (đoạn 5,2 đến 7,0 của bàn làm việc xuất hiện hai lần) vẫn còn.

---

# Cập nhật sau khi có 4 clip Flow và dựng lại (21/12/2026, phiên viết kịch bản; chưa phải kết luận duyệt)

**Lưu ý đo lại:** bảng trên bỏ quên độ lệch `vo_start` (0,4 giây ở đoạn chính, 0,15 giây ở thẻ cuối) mà `reel.js` cộng vào mốc từ. Số đo dưới đây dùng đúng công thức `reel.js` (mốc câu = từ đầu trừ 0,12 giây, mốc `at` = từ trừ 0,06 giây) trên `timeline.json` đã thu, và độ dài từng clip thật trong `assets/clips/`. Hệ quả: câu 4 bắt đầu giây **12,34** (từ "IDC" giây 12,46), không phải 11,9; câu 6 bắt đầu giây 24,89; thẻ cuối 34,07. **Phiên duyệt cần xem lại mốc "bất ngờ trong khoảng giây 8 đến 12"**: nội dung bất ngờ thật ("mỗi tấm wafer dành làm bộ nhớ…") bắt đầu giây 13,86, lệch khung 8 đến 12; lời đọc đã thu không sửa được nếu không thu lại.

**Clip Flow:** F1 `f_ke_thua` chỉ dùng giây 1,2 đến 2,87 (tay đặt lên nhãn giá, đúng ghi nhận của chủ: không có đoạn lướt dọc kệ); F2 `f_cho_doi` chỉ giây 0 đến 1,0 (chủ dặn); F3 `f_gat_dau` giây 0,5 đến 2,5; F4 `f_wafer_lui` giây 0,5 đến 4,99. Dấu sao Flow nằm ở y khoảng 0,9 nên cắt khung y 0 đến 0,86 là bỏ hết (đã xem khung đầu, giữa, cuối của bốn clip đã cắt: không còn logo). Flow tải 720x1280 nên cắt khung rồi phóng lên 1080x1920 (nguồn nhỏ hơn clip Gemini, hình hơi mềm hơn).

**Bố cục mới** (khe nguồn xếp nối tiếp theo đúng khe thật, không còn đoạn nguồn chồng lặp):

| Phần | Hình (theo thứ tự, điểm `at`) |
|---|---|
| Câu 6 (24,89 đến 34,07) | r_dat_lai → f_ke_thua ("chừng nào") → r_lac_dau ("giá chip") → f_cho_doi ("sớm nhất") → r_mc_ket ("nửa cuối", phòng máy chủ giây 7,13 đến 10) |
| Thẻ cuối (34,07 đến 42,9) | r_nhin_hai_may → f_gat_dau ("chưa dừng") → f_wafer_lui ("còn mốc") |
| Bỏ | r_lung_dt, r_hai_may, r_wafer_chong (đoạn bàn làm việc 5,2 đến 7,0 không còn xuất hiện hai lần) |

**Đứng hình còn lại (clip ngắn hơn khe, engine giữ khung cuối): tổng khoảng 1,2 giây, so với 7,5 giây trước.** r_mc_ket 0,56 (cuối câu 6, hành lang phòng máy chủ giữ khung cuối trong khoảng lặng), r_lat_ram 0,35, r_the_gia 0,13, r_dat_lai 0,06. Không còn khe nào đứng quá 0,6 giây. Cách bớt nữa cần clip nguồn mới (không làm khi chưa được phép tốn credit).
Kiểm của engine sau dựng: `check.py` 0 HỎNG; mã kịch bản vẫn `63cc120805`.

---

# Sửa lần 2: hình dựt (21/12/2026, theo báo của phiên duyệt và chủ; chưa phải kết luận duyệt)

**Nguyên nhân tìm được, đo trên chính bản dựng lần 1:** (1) ở mọi chỗ nối hai đoạn LIỀN NHAU của cùng một video gốc (giây 1,7; 4,47; 10,09; 21,11; 22,49; 23,67) khi chồng mờ, đoạn cũ đứng khung cuối trong khi đoạn mới đã chạy, nên độ chênh khung tụt về 0,3 đến 0,6 rồi vọt lên (đứng rồi nhảy); và mỗi đoạn tự zoom 1,00 lên 1,04 rồi quay về 1,00 ở đoạn sau. (2) Còn lại hai chỗ đứng hình 0,35 giây (giây 4,1) và 0,56 giây (giây 33,5).
Các điểm giật lớn nhất mà phiên duyệt kể (giây 6,2; 8,3; 12,5; 26,7; 29,8; 30,9; 34,2; 38,6) đo ra **không phải cùng một cảnh**: đó là chỗ chuyển giữa hai cảnh khác nhau (cửa hàng sang bàn làm việc, bàn làm việc sang wafer...), nên không gộp được; chúng là chồng mờ 0,3 giây của engine (hai hình chồng lên nhau, rõ nhất ở giữa khoảng chồng).

**Đã sửa (không đổi lời, không đổi giọng, không tốn credit; mã kịch bản vẫn `63cc120805`):**
- `tai_nguyen.py`: mỗi clip cắt dư 0,3 giây đuôi (nếu video gốc còn), nên khi chồng mờ đoạn cũ chạy tiếp đúng khung mà đoạn mới bắt đầu; chỗ nối liền kề cùng video không còn đứng rồi nhảy (đo lại: chênh khung quanh các điểm nối trên đều, không còn tụt 0,3 đến 0,6).
- `script.py`: chín đoạn liền kề cùng video gốc (r_lay_ram, r_lat_ram, r_the_gia, r_wafer_xa, r_wafer_vien, r_mc_den, r_mc_tran, r_mc_san, r_mc_cuoi) đặt `frm = to` (không zoom riêng từng đoạn).
- Khe nguồn xếp lại nối tiếp theo đúng khe đo: cửa hàng dồn sang các đoạn sau (r_the_gia 5,87 đến 7,5; r_dat_lai 7,5 đến 9,14; r_lac_dau 9,14 đến 10), thêm `r_wafer_ke` (wafer 7,84 đến 9,35) ở "ổn định", cuối câu 6 là f_cho_doi 0,7 giây ở "nửa cuối" rồi r_mc_ket 2,7 giây ở "2028".
- Đứng hình còn lại: **0,15 giây** (r_lac_dau 0,11; r_wafer_vien 0,01; f_gat_dau 0,01); không còn đoạn nào đứng từ 0,25 giây (đo trên video dựng).
- Hình lần 2 vẫn có chồng mờ 0,3 giây giữa các cảnh khác nhau (đúng thiết kế engine, dùng chung mọi reel); muốn bớt cảm giác "hai hình chồng nhau" thì phải rút thời gian chồng mờ, là chỉnh engine, chưa làm vì chưa được yêu cầu.

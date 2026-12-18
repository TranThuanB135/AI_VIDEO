# Nghiên cứu: USB 16 TB giá rẻ, chép thử chỉ giữ được 57,6 GB (18/12/2026)

## Nguồn chính đã tự đọc

Đọc ngày 18/12/2026 bằng cách tải trang về và đọc chữ (không qua bài tổng hợp). Mọi dòng Mức T dưới đây lấy từ các trang này.
**Đính chính so với bản nháp của Claude kênh:** bản nháp ghi "57,9 GB (simfree-life 16/11/2024)". Không tìm thấy trang simfree-life nào; trang Nhật đọc được nói **57,6 GB** (N1). Lời đọc, phụ đề, tiêu đề và hình đã sửa thành 57,6 GB.

| Mã | Trang | Đọc được gì (nguyên văn) |
|---|---|---|
| N1 | AKIBA PC Hotline! (impress.co.jp), 坂本はじめ, 24/5/2023, "16TBが1万円台！？謎の激安外付けSSDは何もかもが嘘ばかりの偽装品だった": https://akiba-pc.watch.impress.co.jp/docs/sp/1502734.html | Mua trên mạng một ổ SSD di động ghi 16 TB, giá khoảng 1 vạn yên. Windows hiện 15,2 TB. Tác giả chạy H2testw với 64.000 MB: "結果として正常にデータが書き込めたのは57.6GBまでで、これを超えたデータは損なわれた。" (kết quả: chỉ ghi đúng tới 57,6 GB, dữ liệu vượt quá đó bị hỏng) và "このポータブルSSDに実装されている本当の容量は57.6GBしかなく". Bên trong là bảng mạch có khe microSD, thẻ nhớ 58,2 GB. Bài có hợp tác của Samsung (trang ghi rõ). **Ổ được thử là SSD di động, không phải "USB"** (cùng kiểu giả dung lượng). |
| N2 | VnReview (diễn đàn, người đăng "Mẫn Nhi" quản trị viên), đăng 10/07/2026, "Sốc với chiêu trò lừa đảo của USB siêu rẻ hơn thẻ microSD, đã 1TB nhưng dung lượng thật chưa đầy 0,02%": https://vnreview.vn/threads/soc-voi-chieu-tro-lua-dao-cua-usb-sieu-re-hon-the-microsd-da-1tb-nhung-dung-luong-that-chua-day-0-02.87276/ | "mua ngẫu nhiên 10 chiếc USB giá rẻ trên các nền tảng thương mại điện tử"; "có tới một nửa trong số đó khai khống dung lượng lưu trữ" (đều xuất xứ Trung Quốc); dùng thẻ microSD dung lượng cực thấp, "can thiệp vào firmware để đánh lừa hệ điều hành hiển thị con số ảo"; "toàn bộ phần dữ liệu vượt quá dung lượng thực tế hoàn toàn không được lưu lại và vĩnh viễn không thể khôi phục, dù máy tính vẫn báo đã chép file thành công." Là bài đăng ngắn trên diễn đàn, không nêu phương pháp, không nêu nền tảng, không nêu tên công cụ thử. |
| N3 | SlashGear, Eric Hamilton, 4/9/2026, "Why You Should Think Twice Before Buying That Cheap 2TB USB Flash Drive": https://www.slashgear.com/2247483/cheap-2tb-usb-flash-drive-think-twice-before-buying/ | "many of these fakes have altered firmware or controllers that will spoof the host operating system and report a false capacity"; "Once the capacity is exceeded, the oldest data is overwritten, causing wrap-around corruption. Once this data is overwritten, it's usually not recoverable."; Windows dùng H2testw ("Once the write test is complete, you'll get a notification saying the test was completed without errors"); macOS/Linux dùng F3 ("write pseudorandom data to the drive and attempt to read it back"). |
| N4 | heise Download, "H2testw" (c't, Harald Bögeholz, bản 1.4): https://www.heise.de/download/product/h2testw-50539 | "Preis: kostenlos"; phần mềm chạy trên Windows, không cần cài; ghi dữ liệu ngẫu nhiên thành các tệp tới 1 GB "solange auf das Speichermedium, bis dieses voll ist" rồi "liest die Software die zuvor geschriebenen Dateien wieder aus und vergleicht sie mit den Originaldaten"; báo cáo cho biết dung lượng thật có khớp số hãng ghi không. Cảnh báo: nên chép dữ liệu ra trước; ổ rất lớn có thể báo lỗi cuối lượt ghi, vẫn đọc lại kiểm tra tiếp. |
| N5 | Tài liệu F3 (Fight Flash Fraud), `usage.rst` và README (đọc trước đó trong phiên này, ghi lại ở bản nháp `usb-gia-dung-luong-reel/_nhap-claude-code/research.md`) | f3write ghi đầy, f3read đọc lại kiểm; "H2testw's algorithm has been the gold standard"; cảnh báo bài thử có thể làm mất dữ liệu trên ổ. |

**Không dùng:** "giá 6 USD", "57,9 GB", "simfree-life" (không tìm được nguồn). Không nêu giá tiền Việt, tên sàn, hãng hay người bán.

## Giới hạn và điều không được nói

1. **57,6 GB là kết quả của một bài thử, một ổ, năm 2023** (N1), và là SSD di động 16 TB chứ không phải USB. Lời đọc nói "một trang công nghệ Nhật Bản chép thử một chiếc"; không nói năm và không nói mọi ổ 16 TB đều thế. Câu 1 và câu 2 đã dùng "thường là không".
2. **"Chép thử"** (không phải "chép đầy"): N1 chạy H2testw trên 64 GB, không chép đầy 16 TB. Đây là chỗ đã sửa so với bản nháp ("chép đầy thử").
3. **"Con chip trong USB đã bị sửa"** (câu 4): N2 nói "can thiệp vào firmware", N3 nói "altered firmware or controllers". Lời đọc nói gọn "con chip", đúng nghĩa là phần mềm điều khiển trên chip; không nói "bị thay chip".
4. **Một nửa trong mười chiếc** (câu 3) chỉ là bài đăng của VnReview, mẫu nhỏ, không nêu nền tảng; lời đọc không khái quát ra "một nửa USB trên sàn". Lời đọc nói "ở Việt Nam, bài thử trên VnReview" để chỉ nơi đăng bài; N2 không nêu mua ở sàn nào.
5. **Hậu quả có hai kiểu:** N2 nói phần quá không được lưu dù máy báo xong; N3 nói có ổ ghi đè lên dữ liệu cũ nhất. Lời đọc dùng "có loại còn ghi đè", đúng độ chắc.
6. **H2testw chỉ chạy trên Windows** (N4); chú thích `title.txt` nói máy Mac dùng F3 (N3, N5). Lời đọc "phần mềm miễn phí H2testw" đúng N4 ("kostenlos"; trang không ghi chữ "Freeware").
7. **Chiếc USB, thẻ nhớ trong hình là hình minh họa chung** (AI, Commons, clip kho), không phải chiếc ổ bị thử.
8. Cuốn sổ 16.000 trang / 58 trang là **ví von** của kênh; 16 TB = 16.000 GB, 57,6 GB làm tròn 58, tỉ lệ 0,36%.

## Mục "Hình" (chủ không quay, không chụp; mọi hình do Claude Code tải hoặc tạo)

Luật 18/12/2026: không ảnh chụp trang chữ; nguồn kiểm chứng chỉ ở cột Nguồn chính, không đưa lên hình.

| Hình (khóa) | Nguồn | Trạng thái |
|---|---|---|
| aiv_cam_usb, aiv_chep_file, aiv_usb_ban, aiv_chip_zoom, aiv_thao_usb, aiv_tien_do, aiv_o_dia_day, aiv_tay_usb, aiv_cat_anh, aiv_so_mong (clip AI chuyển động); ai_usb_tay (ảnh tĩnh) | ảnh AI giống ảnh thật (Cloudflare FLUX, `hinh_ai.py`) dựng clip bằng `make_ai_dong`; lấy từ bộ đã chuẩn bị trong `usb-gia-dung-luong-reel` (cột "hinh_lay_tu" trong `tai-nguyen.json`) vì hạn mức Cloudflare trong ngày đã hết, không tạo mới được. Hình có thể khác mô tả gốc của Claude kênh (xem "ghi_chu_prompt_goc") | đã xem bằng mắt; aiv_thao_usb có chữ rất nhỏ khó đọc trên vỏ USB |
| st_cong_usb, st_luot_dien_thoai, st_chep_laptop, st_bao_loi, st_go_phim, st_cat_anh, aiv_lat_so | clip kho Pixabay (giấy phép Pixabay), cảnh chung, người lạ; aiv_lat_so là clip kho lật sách (khóa giữ tên cũ) | đã tải, đã xem bảng ứng viên |
| cm_nhieu_usb (File:Three USB Flash Drives.jpeg), cm_mach_usb (File:USB 3.0 Flash Drive PCB.jpg), cm_usb_laptop (File:Laptop with a USB stick (Unsplash).jpg), ai_so_bia (File:Open thick book (Unsplash).jpg) | Wikimedia Commons, **CC0**, đã mở xem; không thấy tên hãng đọc được. `ai_so_bia` thay ảnh AI cuốn sổ vì Cloudflare hết hạn mức (khóa giữ tên cũ) | đã tải |
| cd_cot_dung_luong, cd_ghi_de | hình vẽ bằng code (`doc/canh/usb_16tb.py`), dạng chung, có nhãn "Hình minh họa" | đã dựng, đã xem khung |

## Bảng từng câu

Mức: T = đã tự đọc nguồn chính (mã N1–N5 ở trên); K = câu không nêu dữ kiện.

| Câu | Lời đọc (show) | Mức | Nguồn chính | Hình chứng minh điều gì | Kết luận hình |
|---|---|---|---|---|---|
| 1 | USB 16 TB giá rẻ, máy báo đủ, có thật không? | K | câu hỏi mở đầu (chủ đề từ N2: ổ giả vẫn báo đủ dung lượng) | aiv_cam_usb (clip AI, tay cắm USB vào laptop); st_cong_usb (clip kho, cổng USB) | chung (minh họa, nguồn kiểm chứng ở cột Nguồn chính) |
| 2 | Thường là không: một trang công nghệ Nhật Bản chép thử một chiếc, chỉ giữ được 57,6 GB. | T | N1: "正常にデータが書き込めたのは57.6GBまでで、これを超えたデータは損なわれた" (ổ 16 TB giá khoảng 1 vạn yên, thử 24/5/2023) | aiv_chep_file (clip AI, laptop cắm USB); ai_usb_tay (ảnh AI, tay cầm USB); cd_cot_dung_luong (hình vẽ code: hai cột 16 TB và 57,6 GB đúng số N1) | chứng minh (hình vẽ code thể hiện đúng số liệu N1; hai hình AI là cảnh chung) |
| 3 | Ở Việt Nam, bài thử trên VnReview: 10 chiếc USB giá rẻ mua trên sàn, một nửa khai khống dung lượng. | T | N2: "mua ngẫu nhiên 10 chiếc USB giá rẻ trên các nền tảng thương mại điện tử" ... "có tới một nửa trong số đó khai khống dung lượng lưu trữ" | st_luot_dien_thoai (clip kho, lướt điện thoại); cm_nhieu_usb (ảnh Commons CC0, USB); aiv_usb_ban (clip AI, dãy USB) | một phần (ảnh thật USB; không có hình chính bài VnReview vì luật không dùng ảnh trang chữ) |
| 4 | Máy tính không đo sai: con chip trong USB đã bị sửa để khai con số giả. | T | N2: "can thiệp vào firmware để đánh lừa hệ điều hành hiển thị con số ảo"; N3: "altered firmware or controllers that will spoof the host operating system and report a false capacity" | aiv_thao_usb (clip AI, tay mở vỏ USB); cm_mach_usb (ảnh Commons CC0, bảng mạch USB có chip điều khiển); aiv_chip_zoom (clip AI, chip trên mạch) | một phần (ảnh thật bảng mạch USB; chip trong hình không phải chip giả) |
| 5 | Giống cuốn sổ bìa ghi 16.000 trang, ruột chỉ có 58 trang. | T | số từ N1: 16 TB = 16.000 GB, thật 57,6 GB (~58); phần "cuốn sổ" là ví von của kênh | ai_so_bia (ảnh Commons CC0, cuốn sách dày); aiv_lat_so (clip kho, lật trang); aiv_so_mong (clip AI, hộp rỗng) | chung (ví von, minh họa) |
| 6 | Chép quá phần thật, máy vẫn báo xong, nhưng tệp không được lưu, có loại còn ghi đè lên tệp cũ. | T | N2: "toàn bộ phần dữ liệu vượt quá dung lượng thực tế hoàn toàn không được lưu lại ... dù máy tính vẫn báo đã chép file thành công"; N3: "Once the capacity is exceeded, the oldest data is overwritten" | st_chep_laptop (clip kho, chép trên laptop); st_bao_loi (clip kho, nhiễu hình); cd_ghi_de (hình vẽ code: 58 ô, tệp mới đè tệp cũ, vẫn báo "Đã chép xong") | chứng minh (hình vẽ code mô phỏng đúng điều N2, N3 nói) |
| 7 | Muốn kiểm, chạy phần mềm miễn phí H2testw: chép đầy rồi đọc lại, phần đọc đúng mới là dung lượng thật. | T | N4: "kostenlos"; ghi dữ liệu cho tới khi đầy rồi đọc lại, so với dữ liệu gốc; N1: phần ghi đúng tới 57,6 GB là dung lượng thật; N3: H2testw cho Windows | st_go_phim (clip kho, gõ phím); cm_usb_laptop (ảnh Commons CC0, USB cắm vào laptop); aiv_tien_do (clip AI, thanh tiến độ); aiv_o_dia_day (clip AI, USB cắm laptop) | một phần (ảnh thật USB cắm laptop; không có hình phần mềm vì luật không dùng ảnh chụp chữ) |
| 8 | Lưu video này lại: USB mới mua thì chép đầy thử trước, rồi mới cất ảnh vào. | K | lời kêu gọi lưu; lời khuyên "thử trước" là cách ở câu 7 (N4, N5) | st_cat_anh (clip kho, người dùng laptop); aiv_tay_usb (clip AI, USB cạnh laptop); aiv_cat_anh (clip AI, laptop và ổ cứng) | chung |

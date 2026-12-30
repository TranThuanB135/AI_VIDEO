# Việc trên máy cho reel airpods-pro-3-day-bo-nho (giao 30/12/2026)

Phần chữ đã viết xong: `de-tai.md` ĐẠT (có điều kiện), `research.md`, `script.py`, `kich-ban.md`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `title.txt` (phương án A, tạm). `duyet.md` và `doi-chieu-truoc.md` vòng 1 kết luận SỬA; phần chữ đã sửa theo hai tệp đó (30/12/2026), chờ duyệt vòng 2 (subagent duyệt riêng, người viết không tự ghi). Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng.
Thứ tự: duyệt kịch bản (`duyet.md` ĐẠT) và duyệt kế hoạch hình (`doi-chieu-truoc.md` ĐẠT, bảng `doi-chieu-truoc-bang.md`) xong mới làm mục 1 dưới đây.

## 0. Trước khi làm gì (bắt buộc)

- **Kiểm lại Apple đã sửa lỗi chưa** (điều kiện 6 của `de-tai.md`): mở MacRumors (bài 28/12/2026 và tin mới), trang hỗ trợ Apple, bài trên Apple Developer Forums thread 865782. Ngày 30/12/2026 Apple **chưa sửa, chưa lên tiếng** (`research.md` N5). Đã sửa thì dừng, báo để đổi câu 2 và câu kết ("Apple đã sửa", có nguồn) hoặc bỏ reel; không gen giọng.
- **Cảnh vẽ bằng code**: `airpods-pro-3-day-bo-nho-reel/canh-airpods-bo-nho.py` đã có bản chép giống hệt ở `doc/canh/airpods_bo_nho.py` (sửa vòng 1, 30/12/2026); sửa bản nào thì chép sang bản kia. Bốn cảnh: `ap_so_dai`, `ap_so_lon`, `ap_vong_tai`, `ap_buoc_bt`. Thử: `python mockup.py ap_so_dai _so.png --at 3.5`, `ap_so_lon --at 1.8`, `ap_vong_tai --at 2.4`, `ap_buoc_bt --at 5.0`, mở xem.
- **Từ điển phát âm** (đề xuất, chưa sửa vì là tệp dùng chung): thêm `"GB": "gi ga bai"` vào `doc/phat_am.json`. Lời đọc reel này đã viết thẳng "gi ga bai" nên không phụ thuộc mục này.

## 1. Ảnh chính thức của Apple (3 ảnh, không tốn credit)

Mở bài Newsroom AirPods Pro 3 (10/9/2025): https://www.apple.com/vn/newsroom/2025/09/airpods-pro-3-introduce-the-ultimate-audio-experience/ (bản tiếng Anh cùng bộ ảnh: https://www.apple.com/newsroom/2025/09/introducing-airpods-pro-3-the-ultimate-audio-experience/). Bấm tải gói ảnh của từng ảnh, **mở và đọc thông báo pháp lý trong gói** (chủ phải quyết việc dùng cho trang Dealy trước khi đăng, xem `dung_anh.py`), rồi đặt:

| Ảnh trong gói | Đặt vào | Khóa |
|---|---|---|
| Apple-AirPods-Pro-3-hero-250909 (.jpg) | `airpods-pro-3-day-bo-nho-reel/assets/chup/Apple-AirPods-Pro-3-hero-250909.jpg` | o_hero |
| Apple-AirPods-Pro-3-lifestyle-01-250909 (.jpg) | `airpods-pro-3-day-bo-nho-reel/assets/chup/Apple-AirPods-Pro-3-lifestyle-01-250909.jpg` | o_tap |
| Apple-AirPods-Pro-3-lifestyle-02-250909 (.jpg, người đeo trên tàu; mở xem đúng nội dung) | `airpods-pro-3-day-bo-nho-reel/assets/chup/Apple-AirPods-Pro-3-lifestyle-02-250909.jpg` | o_tau |

Rồi `python -I ../airpods-pro-3-day-bo-nho-reel/dung_anh.py ../airpods-pro-3-day-bo-nho-reel` (chạy từ `doc/`): dựng `assets/clips/o_hero.mp4`, `o_tap.mp4`, `o_tau.mp4`, giữ nguyên cả ảnh, ghi `credits.json`. Chạy bước này **trước** `tai_nguyen.py --tat-ca` (nếu không, `--tat-ca` sẽ thử chụp trang).

## 2. Tạo clip AI (Gemini Pro trước; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../airpods-pro-3-day-bo-nho-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Đặt vào | Nội dung |
|---|---|---|
| g_may.mp4 | `airpods-pro-3-day-bo-nho-reel/assets/gemini/g_may.mp4` | bàn đá sáng cạnh cửa sổ: tay Nhi cầm điện thoại sáng thanh dung lượng gần đầy màu đỏ, hộp tai nghe trắng trơn mở nắp bên cạnh (0-1,6); đẩy gần tới khi màn hình chiếm gần hết khung (1,6-3,5); đặt máy nằm, máy quay lên cao, vòng tải chạy lại (3,5-5,6); máy quay lướt lên tai, Nhi đeo tai nghe (5,6-7,1); lùi ra, Nhi tựa ghế nghe nhạc (7,1-10) |
| g_dev.mp4 | `airpods-pro-3-day-bo-nho-reel/assets/gemini/g_dev.mp4` | bàn làm việc ban đêm, KHÔNG có điện thoại, không hộp tai nghe: qua vai người không lộ mặt trước máy tính hiện dòng nhật ký (0-1,5); cận dòng tô đỏ (1,5-3,3); lướt qua cốc, sổ, đèn bàn làm nền thẻ chữ (3,3-8,1); quay về màn hình máy tính có biểu đồ cột tăng nhanh (8,1-10) |
| g_kho.mp4 | `airpods-pro-3-day-bo-nho-reel/assets/gemini/g_kho.mp4` | kho hàng, thùng giấy trơn không chữ: một tay đeo găng nhấc rất chậm một thùng khỏi đống lớn (0-3,1); lùi và ngước lên cột thùng gần trần (3,1-5,0); giữ yên trên cột thùng làm nền thẻ số (5,0-7,8); băng chuyền đưa từng thùng tới rơi lên đống, không có tay (7,8-10) |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm **không logo quả táo, không chữ tên hãng** trên điện thoại, hộp, tai nghe, máy tính (điều kiện 7); không chữ, không số đọc được trên màn hình (nhãn "Dữ liệu hệ thống tăng vọt", thẻ "137 GB" do engine chèn); màn hình đang dùng phải sáng đúng nội dung; tay đủ ngón; người ở `g_dev` không lộ mặt; thùng giấy không chữ. Ghi kết quả vào `gemini-tai-ve.md` (giống `pin-silicon-carbon-reel/gemini-tai-ve.md`).
Không đính ảnh tham chiếu nhân vật trong Gemini (bài học reel TikTok 22/12/2026: ảnh đính kèm bị dùng làm khung đầu); chỉ dùng mô tả mặt, tóc, bộ đồ (áo len cổ lọ xanh rêu đậm) trong prompt.

## 3. Dựng (dây chuyền `video-ngan` mục 6)

```
cd doc
python -I ../airpods-pro-3-day-bo-nho-reel/dung_anh.py ../airpods-pro-3-day-bo-nho-reel   # ảnh Apple (mục 1)
python tai_nguyen.py ../airpods-pro-3-day-bo-nho-reel --tat-ca      # cắt logo Gemini, cắt từng khóa, dựng cảnh code; rồi MỞ assets/_sheet.jpg
python preview.py ../airpods-pro-3-day-bo-nho-reel --video
python check.py ../airpods-pro-3-day-bo-nho-reel
python run.py ../airpods-pro-3-day-bo-nho-reel --only audio          # giọng 11max Cừu Ngộ Đạo, TỐN CREDIT (sau khi kiểm lại mục 0)
python kiem_chuyen_dong.py ../airpods-pro-3-day-bo-nho-reel
python phu_hinh.py ../airpods-pro-3-day-bo-nho-reel                  # thẻ chữ chồng lên nền (cần timeline.json)
python run.py ../airpods-pro-3-day-bo-nho-reel --only srt
python run.py ../airpods-pro-3-day-bo-nho-reel --only video
python run.py ../airpods-pro-3-day-bo-nho-reel --only check
python khop_hinh.py ../airpods-pro-3-day-bo-nho-reel                 # rồi subagent riêng duyệt khớp hình, ghi khop-hinh.md
python run.py ../airpods-pro-3-day-bo-nho-reel --only deliver
```

Nghe lại ở lần thu đầu: "AirPods", "iPhone", "Bluetooth", "MB", "gi ga bai". Khi đăng bật nhãn "Thông tin về AI" của Facebook.

## Lưu ý riêng reel này (sửa vòng 1, 30/12/2026)
- `g_may.mp4` giây 0 đến 1,6 (`a_mo`) là khung mở đầu: phải thấy cùng lúc điện thoại sáng thanh đỏ và hộp tai nghe trắng mở nắp, không logo (điều kiện 7). Hộp tai nghe AI là hộp chung chung; lời đọc gọi tên "AirPods Pro 3" khoảng giây 1,3 thì hình đã sang ảnh chính thức `o_hero` (điều kiện 8). Đo lại mốc này khi có giọng.
- Kiểm kỹ các chỗ chuyển trong `g_may` (3,5; 5,6; 7,1): máy quay phải di chuyển liền trong cùng phòng, không vật biến hình, không máy tự dịch chỗ.
- Nhãn beat 1 là `Dữ liệu hệ thống tăng vọt` (không số): 137 GB là số của một máy, chỉ hiện ở thẻ `v_gb` câu 5.
- `g_dev.mp4` không có điện thoại và hộp tai nghe ở bất kỳ giây nào (thẻ `v_nguon` có chữ "Apple" chồng lên giây 3,3 đến 8,1). Nền `v_nguon` chạy chậm 1,1 lần; nền `v_gb` (cột thùng `g_kho` từ 5,0) chạy chậm 1,4 lần; `phu_hinh.py` in LƯU Ý nếu nền vượt mốc kế tiếp (8,1 với `g_dev`, 7,8 với `g_kho`): khi đó tăng `cham` hoặc chia lại mốc, chạy lại `khop_hinh.py --ke-hoach`.
- Engine chiếu mỗi đoạn từ `tu` và bỏ phần dài hơn khe: đoạn nguồn đã tính bằng khe ước (0,296 giây/tiếng) cộng 0,3 giây chồng mờ khi hình sau từ nguồn khác; hai hình liền nhau cùng video (`a_dev`→`a_log`, `a_tai`→`a_deo`, `a_hop0`→`a_hop1`) chia đúng bằng khe. Khi có giọng, khe thật lệch nhiều thì báo trước khi tạo lại.
- `g_kho.mp4` ba cảnh phải khác hẳn nhau: tay nhấc thùng đi (0-3,1), cột thùng không tay (3,1-7,8), băng chuyền không tay (7,8-10).
- 5 cảnh vẽ bằng code (vượt gợi ý 1–2 của `QUY-TRINH.md`) vì `de-tai.md` bắt buộc: số phiên bản nhấp nháy và phép so 91 > 9 (điều kiện 4: `s_so`, `s_lon`), vòng lặp (điều kiện 10: `s_vong`), các bước Cài đặt (điều kiện 9: `s_duong` nền sáng, `s_bt` nền tối khác màu).

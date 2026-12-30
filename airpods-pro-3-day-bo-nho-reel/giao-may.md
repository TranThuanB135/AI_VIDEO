# Việc trên máy cho reel airpods-pro-3-day-bo-nho (giao 30/12/2026)

Phần chữ đã viết xong: `de-tai.md` ĐẠT (có điều kiện), `research.md`, `script.py`, `kich-ban.md`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `title.txt` (phương án A, tạm). **Chưa có** `duyet.md` và `doi-chieu-truoc.md` (subagent duyệt riêng ghi, người viết không tự ghi). Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng.
Thứ tự: duyệt kịch bản (`duyet.md` ĐẠT) và duyệt kế hoạch hình (`doi-chieu-truoc.md` ĐẠT, bảng `doi-chieu-truoc-bang.md`) xong mới làm mục 1 dưới đây.

## 0. Trước khi làm gì (bắt buộc)

- **Kiểm lại Apple đã sửa lỗi chưa** (điều kiện 6 của `de-tai.md`): mở MacRumors (bài 28/12/2026 và tin mới), trang hỗ trợ Apple, bài trên Apple Developer Forums thread 865782. Ngày 30/12/2026 Apple **chưa sửa, chưa lên tiếng** (`research.md` N5). Đã sửa thì dừng, báo để đổi câu 2 và câu kết ("Apple đã sửa", có nguồn) hoặc bỏ reel; không gen giọng.
- **Chép cảnh vẽ bằng code**: `airpods-pro-3-day-bo-nho-reel/canh-airpods-bo-nho.py` → `doc/canh/airpods_bo_nho.py` (mockup.py chỉ nạp `doc/canh/*.py`; phiên viết không được sửa thư mục dùng chung nên để tệp trong thư mục reel). Thử: `python mockup.py ap_so_dai _so.png --at 3.0` và `python mockup.py ap_vong_tai _vong.png --at 2.0`, mở xem.
- **Từ điển phát âm** (đề xuất, chưa sửa vì là tệp dùng chung): thêm `"GB": "gi ga bai"` vào `doc/phat_am.json`. Lời đọc reel này đã viết thẳng "gi ga bai" nên không phụ thuộc mục này.

## 1. Ảnh chính thức của Apple (2 ảnh, không tốn credit)

Mở bài Newsroom AirPods Pro 3 (10/9/2025): https://www.apple.com/vn/newsroom/2025/09/airpods-pro-3-introduce-the-ultimate-audio-experience/ (bản tiếng Anh cùng bộ ảnh: https://www.apple.com/newsroom/2025/09/introducing-airpods-pro-3-the-ultimate-audio-experience/). Bấm tải gói ảnh của từng ảnh, **mở và đọc thông báo pháp lý trong gói** (chủ phải quyết việc dùng cho trang Dealy trước khi đăng, xem `dung_anh.py`), rồi đặt:

| Ảnh trong gói | Đặt vào | Khóa |
|---|---|---|
| Apple-AirPods-Pro-3-hero-250909 (.jpg) | `airpods-pro-3-day-bo-nho-reel/assets/chup/Apple-AirPods-Pro-3-hero-250909.jpg` | o_hero |
| Apple-AirPods-Pro-3-lifestyle-01-250909 (.jpg) | `airpods-pro-3-day-bo-nho-reel/assets/chup/Apple-AirPods-Pro-3-lifestyle-01-250909.jpg` | o_tap |

Rồi `python -I ../airpods-pro-3-day-bo-nho-reel/dung_anh.py ../airpods-pro-3-day-bo-nho-reel` (chạy từ `doc/`): dựng `assets/clips/o_hero.mp4`, `o_tap.mp4`, giữ nguyên cả ảnh, ghi `credits.json`. Chạy bước này **trước** `tai_nguyen.py --tat-ca` (nếu không, `--tat-ca` sẽ thử chụp trang).

## 2. Tạo clip AI (Gemini Pro trước; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../airpods-pro-3-day-bo-nho-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Đặt vào | Nội dung |
|---|---|---|
| g_may.mp4 | `airpods-pro-3-day-bo-nho-reel/assets/gemini/g_may.mp4` | bàn đá sáng cạnh cửa sổ: tay Nhi cầm điện thoại sáng thanh dung lượng gần đầy màu đỏ, hộp tai nghe trắng trơn mở nắp bên cạnh; cận thanh đỏ; vòng tải chạy lại; Nhi đeo tai nghe; Nhi tựa ghế nghe nhạc |
| g_dev.mp4 | `airpods-pro-3-day-bo-nho-reel/assets/gemini/g_dev.mp4` | bàn làm việc ban đêm: qua vai người không lộ mặt trước máy tính hiện dòng nhật ký; cận dòng tô đỏ; lướt qua bàn; dừng ở điện thoại nằm ngửa, thanh đỏ gần đầy |
| g_kho.mp4 | `airpods-pro-3-day-bo-nho-reel/assets/gemini/g_kho.mp4` | kho hàng, thùng giấy trơn không chữ: tay đeo găng đặt thêm một thùng; ngước lên chồng thùng gần trần; nhìn từ trên xuống, lại thêm một thùng |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm **không logo quả táo, không chữ tên hãng** trên điện thoại, hộp, tai nghe, máy tính (điều kiện 7); không chữ, không số đọc được trên màn hình (chữ "Dữ liệu hệ thống", "137 GB" do engine chèn); màn hình đang dùng phải sáng đúng nội dung; tay đủ ngón; người ở `g_dev` không lộ mặt; thùng giấy không chữ. Ghi kết quả vào `gemini-tai-ve.md` (giống `pin-silicon-carbon-reel/gemini-tai-ve.md`).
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

## Lưu ý riêng reel này
- `g_may.mp4` giây 0 đến 1,7 (`a_mo`) là khung mở đầu: phải thấy cùng lúc điện thoại sáng thanh đỏ và hộp tai nghe trắng mở nắp, không logo (điều kiện 7). Hộp tai nghe AI là hộp chung chung; lời đọc gọi tên "AirPods Pro 3" khoảng giây 1,3 thì hình đã sang ảnh chính thức `o_hero` (điều kiện 8). Đo lại mốc này khi có giọng: nếu chữ "AirPods" rơi trước khi `a_mo` kết thúc thì dời cut `o_hero` sớm hơn.
- Nhãn beat 1 `label='Dữ liệu hệ thống: 137 GB'` là số máy của nhà phát triển (N1); người duyệt quyết có giữ ở 3 giây đầu không.
- `g_dev.mp4` giây 8,6 đến 10 làm nền thẻ số GB, chạy chậm 1,6 lần (`cham` trong `phu`); xem có giật không.
- `g_kho.mp4` giây 5,6 đến 10 (`a_hop2`) phải là góc nhìn từ trên xuống, khác hẳn giây 0 đến 2,6 (`a_hop0`), để không lặp cảnh.
- 4 cảnh vẽ bằng code (vượt gợi ý 1–2 của `QUY-TRINH.md`) vì `de-tai.md` bắt buộc: số 16 chữ số nhấp nháy (điều kiện 4), vòng tải lặp (điều kiện 10), các bước Cài đặt bằng `mockup.py` (điều kiện 9).

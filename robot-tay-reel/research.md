# Kiểm chứng — video ngắn "Robot lộn nhào được, sao cầm cái cốc lại khó?"

Bản 2 (15/12/2026), viết lại cho nhánh `video-ngan-luat-moi` theo luật 3 giây đầu và luật số hình.
Lời đọc dùng lại dữ kiện của bản 1 (12 câu, đã kiểm chứng, bảng chấm ở
`/mnt/project-files/reels/robot-vung-tay/bang-cham.md`), bỏ những gì vượt luật "tối đa 2 con số, 1 mốc năm":
ngày 10/12, "gần 4 mét", "100.000 năm đọc", và câu thử găng tay. Giọng của bản 1 (robot-vung-tay/) không
dùng lại được vì lời đã đổi.

## Vì sao làm đề tài này (nghiên cứu viral, 15/12/2026)

Theo `/mnt/project-files/nghien-cuu/kiem-chung-huong-noi-dung-2026-12-15.md` (64 mục, 15/11–15/12/2026):

| Loại nguồn | Điều thấy | Mức |
|---|---|---|
| YouTube quốc tế (vidIQ) | Cleo Abram, Short "vì sao robot vụng tay": 2,97 triệu lượt | Đọc số liệu vidIQ, không xem trực tiếp được |
| Báo công nghệ | Bảng "đọc nhiều" của MIT Technology Review ngày 15/12 có robot hình người dọn nhà | Đã đọc trang |
| TikTok #congnghe | Bài đầu có "robot thay việc làm"; không đọc được lượt xem khi chưa đăng nhập | Chỉ có tín hiệu |
| Tin 14 ngày | IShowSpeed đá robot hình người ở Thâm Quyến ngày 10/12/2026 | geo.tv, sundayguardianlive.com, robodoor.net |

Sáu điều của skill: câu mở là cú sốc (robot bị đá ngã), người cụ thể và góc Việt (IShowSpeed, VinMotion),
giải thích vì sao (cảm giác chạm, dữ liệu), cú lật (gây tê thì người cũng vụng), vật thử được (găng dày
nhặt tăm), kết bằng điều đổi trong đời người xem (việc nhà là việc robot làm muộn nhất).

## Nguồn từng câu (bản 2)

| Câu | Dữ kiện | Nguồn |
|---|---|---|
| 2 | Mới đây ở Thâm Quyến, robot hình người lộn ngược, chạy, nhảy xa (buổi 10/12/2026) | geo.tv, sundayguardianlive.com (10/12/2026); robodoor.net: robot lộn ngược là EngineAI PM01 |
| 3 | IShowSpeed đá ngã robot, robot tự đứng dậy | như trên; robodoor.net: robot bị đá là AGIBOT X2 |
| 4 | Motion 2 của VinMotion (Việt Nam) đấm bốc, nhảy múa | nguoiquansat.vn 8/1/2026 (CES 2026) |
| 5, 6 | Cầm cái cốc vẫn cực khó với robot; nghịch lý Moravec | UC Berkeley, Ken Goldberg, 27/8/2025 |
| 7 | ~17.000 đơn vị cảm giác chạm ở da lòng bàn tay | Vallbo & Johansson 1984, Human Neurobiology 3:3-14. "Như những cảm biến tí hon" là so sánh của người viết |
| 8 | Tay robot thường ít cảm biến, hầu như chỉ để biết có chạm | Fabisch và cộng sự 2025, arXiv 2508.05415 |
| 9 | Gây tê đầu ngón tay thì người mất khả năng chỉnh lực bóp | Johansson & Flanagan 2009, Nature Reviews Neuroscience 10:345 |
| 10 | Việc cần tay khéo trong nhà là việc robot làm được muộn nhất | UC Berkeley, Ken Goldberg, 27/8/2025 (suy ra từ lời ông nói cầm nắm khéo còn xa) |

## Hình: chỗ nào là minh họa

- `mk_*` vẽ bằng `doc/canh/robot_tay.py`, có nhãn "Hình minh họa": robot hình khối (không phải PM01,
  AGIBOT X2 hay Motion 2), cốc bị kẹp móp, bảng Moravec, bảng chấm cảm giác (chấm rải theo công thức,
  không đúng vị trí thụ thể thật), đồng hồ lực bóp.
- `anh_*` ảnh robot thật trên Wikimedia Commons, tải bằng `tai_nguyen.py`; giấy phép tự ghi vào credits.json.
  `anh_agibot` cần đúng AGIBOT X2; nếu Commons trả ảnh hãng khác thì sửa dòng này.
- `st_*` clip người/vật thật từ Pixabay. Không có ảnh hay clip VinMotion có giấy phép mở: câu 4 dùng đường
  phố Việt Nam rồi robot vẽ đấm bốc.
- Chưa ai xem các hình tải về: phải mở `assets/_sheet.jpg` và `nhap.mp4` xem bằng mắt.

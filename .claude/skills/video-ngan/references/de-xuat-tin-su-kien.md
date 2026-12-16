# Đề xuất: nới luật cho dạng "tin sự kiện" (CHƯA ÁP DỤNG, chờ chủ duyệt)

Viết 16/12/2026. Không sửa `check.py` hay luật nào; đây là đề xuất để chủ quyết.

## Vì sao cần

Reel `meta-microsoft-sap-v5-reel` (hai sự cố ngày 14/12, 22 câu, 119 giây) trượt đúng bốn mục của "LUẬT VIDEO NGẮN"
dù mọi mục về hình, âm thanh, phụ đề, giấy phép đều đạt (54 đạt, 4 hỏng). Chủ duyệt "giữ lời" nên phải chạy bằng
tập lệnh bọc ngoài để bỏ qua bốn mục. Cách đó là cửa hậu, không bền. Bốn luật được viết cho reel giải thích 30–45 giây
(một ý, một đáp án, một cú lật); tin sự kiện kể diễn biến theo thời gian nên vướng tự nhiên.

| Luật hiện tại (`check.py`) | Vì sao vướng với tin sự kiện | Số đo ở reel v5 |
|---|---|---|
| Tối đa **2 con số** cả video | Tin sự kiện sống nhờ số: giờ, tỷ lệ, số chuyến, số khách | 11 số (14/12, 7 giờ 28, 97,8%, 287, 2.253, 11 giờ 30…) |
| Câu 1 theo ba kiểu (`'cam'`, `'dau-tien'`, `'ban'`) | Câu mở tốt nhất là chính sự việc có tên riêng, không có "bạn" | "Hãng bay lớn nhất Ấn Độ phải cấp thẻ bằng tay." (10 từ) |
| Sau đáp án chỉ **1–3 câu** | Không có "đáp án" duy nhất: diễn biến kéo dài tới cuối | 8 câu sau câu `answer_at` |
| **Số lớn quy ra vật quen thuộc** (bằng/gấp/cỡ) | Số chuyến bay, số khách là đếm có đơn vị rõ, ép so sánh làm câu giả tạo | câu 11: "287 trên 2.253 chuyến" |

## Cách nới đề xuất: khai `conf(dang='tin-su-kien')`

Thêm một khóa khai báo rõ ràng thay cho việc bỏ qua âm thầm. Khi có khóa này `check.py` đổi ngưỡng, **không bỏ kiểm**,
và in nhãn "(dạng tin sự kiện)" ở từng dòng đổi để chủ thấy.

1. **Số con số**: thay "tối đa 2" bằng mật độ: **tối đa 1 con số mỗi 8 giây lời đọc** (reel 110 giây thì khoảng 13 số), và mỗi con số
   phải có trong cột Nguồn của `research.md` (luật 11). Con số quan trọng nhất nên hiện thành thẻ số trên hình.
2. **Câu 1**: thêm kiểu thứ tư `hook_kind='su-viec'`: câu kể dưới 12 từ, có **tên riêng cụ thể** (hãng, sản phẩm, nơi chốn) và **một hệ quả
   nhìn thấy được** ("phải cấp thẻ bằng tay"), không chứa nguyên nhân. Vẫn chặn câu hỏi chung chung và lời chào.
3. **Sau đáp án**: với tin sự kiện, thay bằng hai điều kiện: (a) câu giải thích nguyên nhân chính (`answer_at`) nằm trong 25–70% lời đọc;
   (b) sau nó, tối đa **40% số câu** và câu cuối là câu chốt. Không còn "1–3 câu".
4. **Quy số lớn**: chỉ áp cho số **không có đơn vị đếm quen thuộc** (dung lượng, tiền ngoại tệ, tốc độ). Số chuyến, số khách, số máy, phần trăm,
   giờ giấc được miễn. Mỗi video vẫn nên có **một** phép so sánh cho con số lớn nhất.

## Giữ nguyên, thậm chí siết thêm cho dạng này

- Thời lượng tối đa 140 giây (đã đặt).
- Luật hình thật: ảnh chụp trang chính thức là hình chính, hình kho chỉ phụ; không hình của sự kiện khác (luật 4).
- Luật 11: **mỗi câu có nguồn chính**, và nên thêm kiểm máy: `research.md` có bảng từng câu và số dòng bảng bằng số câu lời đọc.
- Luật 12: duyệt credit chính xác. Reel 119 giây tốn khoảng 2.305 credit, gấp ba reel 40 giây.
- **Một mạch**: khai `conf(mach='...')` một câu tả sợi nối giữa mọi sự kiện trong bài. Không viết được thì tách hai reel.
- Tách hai reel là lựa chọn mặc định nếu hai nửa của tin kể được độc lập (như Microsoft 66 giây và Meta 44 giây).

## Rủi ro nói thẳng

- Chưa có số liệu về việc người xem ở lại reel 110+ giây của kênh Dealy. Reel dài, nhiều số dễ bị lướt qua; luật cũ sinh ra để chặn đúng chuyện đó.
- Chỉ nên nới sau khi có số liệu 48 giờ của một reel dạng này (mục "Sau khi đăng"). Nếu tỉ lệ xem quá giây 3 và % xem hết thấp, quay lại tách reel.
- Thay đổi chạm `check.py`, `run.py` (preflight) và SKILL: cần chủ duyệt rồi mới làm, kèm chạy lại `check.py` trên `ai-agent-reel`, `meta-microsoft-sap-reel`,
  `meta-microsoft-sap-v5-reel` để chắc ba reel này không đổi kết quả ngoài ý muốn.

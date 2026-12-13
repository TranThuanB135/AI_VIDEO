---
name: video-ngan
description: Dựng video ngắn 10-90 giây khổ dọc 9:16 cho Facebook Reels bằng ảnh thật có giấy phép kết hợp hoạt hình và chữ HTML (doc/reel.js), giọng 11max "Cừu Ngộ Đạo", phụ đề nung sẵn trong vùng an toàn, rồi giao vào output/<chu-de>-<yyyymmdd> kèm title.txt. Dùng khi chủ dự án yêu cầu làm reel, video ngắn, video 20-45 giây, video giới thiệu kênh, hoặc khi sửa một video ngắn đã dựng bằng bộ doc ở chế độ kind='short'.
---

# Làm video ngắn cho Reels

Cùng engine với phim tài liệu (`doc/`) nhưng chạy ở **chế độ `kind='short'`**.
Đọc `doc/README.md` mục "Video ngắn" trước khi gõ lệnh.
Mẫu để chép: **`may-bay-reel/`** bản 4 (theo luật 12/12 và công thức viral 13/12/2026: câu mở là câu kể,
khung đầu không chữ, 2–3 giây một cảnh, đáp án ở khoảng hai phần ba; khai đủ `topic_why`, `hook_kind`,
`hook_q`, `answer_at`). Các reel cũ (`photo-reel/`, `charge-reel/`...) dựng trước các luật này
nên `check.py` báo HỎNG phần "LUẬT VIDEO NGẮN"; chỉ chép cách biên đạo, đừng chép kịch bản.

## Trước hết: đề tài có đáng làm không

Đề tài phải trả lời được **ít nhất một** trong ba câu, ghi vào `conf(topic_why={...})`:

- `sai` — người xem **đang làm sai** gì với máy của họ?
- `tin` — **tuần này** tin tức có nhắc tới chuyện này không? (ghi tin nào, ngày nào vào `research.md`)
- `vn` — nó có **đang xảy ra ở Việt Nam** không?

Không câu nào trả lời được thì **không làm**, kể cả khi dữ kiện đã có sẵn trong `research.md` của phim dài.
Phim dài kể lịch sử; reel phải chạm vào thứ người đang lướt đang lo. `check.py` và `run.py` chặn khi thiếu.

**Chuẩn hiện hành (chủ chốt 11/12/2026): ảnh thật + hoạt hình gắn lên ảnh + chữ HTML thiết kế rõ ràng.**
Hai video đầu chỉ có hình khối vẽ bằng mã và phụ đề nhỏ sát đáy; chủ đánh giá quá kém cả hình lẫn nội dung.
Đừng quay lại kiểu đó. Ảnh phải là **một lớp trong chuyển động** (vỡ thành hạt, soi kính phóng to, thẻ số
bật lên theo giọng), không phải chuỗi ảnh đứng yên thay nhau: Meta cấm kiếm tiền với "bản trình chiếu
hình ảnh" và "chắp ghép văn bản". Chi tiết ở `references/kiem-tien.md`.

## 0. Mặc định đã chốt với chủ dự án — không hỏi lại

- **Chỉ một bản dọc 1080×1920.**
- **Giọng "Cừu Ngộ Đạo" qua 11max, kể cả bản thử.** Không đặt `voice=` trong `script.py`; edge-tts chỉ khi chủ yêu cầu rõ. Tốn credit: đúng **1,15 credit mỗi ký tự** lời đọc,
  khoảng **15,5 credit mỗi giây** phim xong.
- **Giao vào `output/<chu-de>-<yyyymmdd>/`** kèm `title.txt` và `info.txt`. Dựng lại trong ngày ra `-2`, `-3`, không đè. Không ra Desktop.
- **Không xin thích, chia sẻ** — trong lời đọc, trên màn hình, trong `title.txt`.
- **Chủ dự án không tự quay.** Đừng đề xuất cảnh chủ cầm máy quay hay xuất hiện trong hình.
- **Không bật nhãn AI** khi đăng (chốt 10/12/2026). Đã nói rủi ro một lần rồi, đừng nhắc lại.

## 1. Luật không được phá

1. **Không bịa.** Mọi con số phải có nguồn công khai, ghi vào `research.md` kèm URL.
   Video ngắn không có chỗ giải thích, nên dễ nói quá. Không chắc thì **bỏ**.
   Dữ kiện có sẵn trong `research.md` của phim dài được dùng lại (ghi rõ lấy từ đâu), nhưng chỉ khi
   đề tài đã qua phần "Trước hết" ở trên — đừng chọn đề tài vì dữ kiện có sẵn.
2. **Kiểm lại cả dữ kiện cũ trước khi dùng.** Câu văn gọn lại thì dễ sai.
3. **Ít nhất một phần ba thời lượng là hình tự làm** (beat `own=True`, `check.py` đếm):
   giao diện điện thoại vẽ lại theo cài đặt và thao tác thật, sơ đồ động vẽ đúng cơ chế, hoặc phim
   tư liệu công cộng (NASA, cơ quan nhà nước). Ảnh kho chỉ làm **nền**, không làm cảnh chính.
   Meta ưu tiên nội dung do chính trang làm ra; ảnh kho phủ chữ bị coi là thiếu độc đáo.
   Vẽ lại giao diện không cần chủ cầm máy quay nên không trái luật "chủ không tự quay".
4. **Ảnh thật, giấy phép dùng lại được, có ghi trong `assets/credits.json`.** Không ảnh AI.
   Ưu tiên CC0 / phạm vi công cộng. Ảnh CC BY, BY-SA được `reel.js` tự ghi tên trên khung.
5. **Ảnh và hình phải khớp câu đang đọc.** Hình trong kính phóng to là minh họa — ghi rõ trong
   `research.md`, đừng viết lời đọc như thể người xem đang nhìn thấy thật.
6. **Không báo "xong"** khi mới có kịch bản hoặc mới có hình. Phải có MP4 chạy được,
   `check.py` không còn mục HỎNG, và `fbcheck.py` không còn mục HỎNG.
7. **Claude không nghe được âm thanh** và chỉ xem được vài khung hình. Luôn nói rõ chủ dự án
   phải tự nghe và tự xem cả đoạn.

## 2. Làm theo lô 5–7 reel

Đăng mỗi ngày một reel thì không thể chờ ba lượt duyệt cho từng video. Gộp lượt duyệt theo **lô**:

1. **Danh sách đề tài + móc câu** của cả lô (5–7 dòng): đề tài, `topic_why`, câu 1, người xem thắc mắc gì,
   câu số mấy trả lời. Chủ duyệt **một lần** cả danh sách và kịch bản.
2. **Bảng xem thử của cả lô**: chạy `preview.py --video` cho từng reel (không tiếng, không tốn credit),
   gửi chủ **một lần** cả lô. Duyệt bằng khung tĩnh đã trượt một lần, nên gửi bản nháp chuyển động.
3. Rồi mới tạo giọng cả lô. Báo trước tổng credit ước tính.

Chủ vẫn duyệt đủ kịch bản, hình và credit, chỉ là duyệt một lần cho cả lô. Câu hỏi hay lời bàn ý tưởng
**chưa phải** lệnh làm. Chủ bảo làm **một** reel thì vẫn đi đủ các bước, chỉ là lô có một video.

Mỗi reel: **một ý duy nhất**, 30–45 giây, điều người xem **đang tưởng sai**, một lần **lật ý** giữa bài,
một câu **dễ nhớ**, và câu hỏi cuối **trả lời đúng tiêu đề**.

### Công thức video viral (13/12/2026, `check.py` và `run.py` chặn)

Rút ra từ 5 short công nghệ 3,6–17 triệu lượt xem đã xem tận mắt từng khung (Phone Repair Guru,
Zack D. Films, FactTechz). Mỗi dòng dưới đây là một mục trong "LUẬT VIDEO NGẮN" của `check.py`:

| Luật | Cách khai / máy kiểm gì |
|---|---|
| **Khung đầu là hành động thật**, không chữ tiêu đề, logo, lời chào | beat 1 không có `head`, `kick`, `label`; câu 1 không có "xin chào", "kênh", "hôm nay mình" |
| **Câu 1 là câu kể**, không phải câu hỏi | câu 1 không kết bằng "?" |
| Câu 1 theo **một trong ba kiểu** | `conf(hook_kind=...)`: `'cam'` lời cấm rồi làm ngược ("Apple khuyên đừng…", câu có đừng/khuyên/cấm/bảo), `'dau-tien'` lời hứa "đầu tiên", `'ban'` đặt người xem vào tình huống (câu có "bạn") |
| **2–3 giây một cảnh**, mỗi cảnh đúng một bước | ước 0,296 giây mỗi tiếng: trung bình ≤ 3,5 giây, cảnh dài nhất ≤ 4,5 giây. Câu dài thì tách thành hai câu, hai beat. `scene.js` tự cắt cảnh trong câu thì khai `shots=n` |
| **Đáp án ở khoảng hai phần ba** | câu `answer_at` bắt đầu ở 50–80% lời đọc |
| Sau đáp án chỉ **một cảnh hậu quả rồi câu kết** có cú đảo nhỏ | 1–3 câu sau đáp án (không tính `outro`) |
| **Chữ trên hình rất ít** | `head` tối đa 4 tiếng; phần lớn beat không cần `head`. Phụ đề `reel.js` đã đúng kiểu: chữ trắng đậm viền đen, tối đa 4 tiếng một lần |
| Nhắc **chuyện cũ** thì **ảnh tư liệu kín khung** | câu có mốc năm cũ hoặc "ngày xưa", "đời đầu", "thập niên"... thì beat có `img` và `archive=True` |
| **Số lớn quy ra vật quen thuộc** | số từ 1.000 trở lên hoặc có "nghìn/triệu/tỷ" phải có "bằng/gấp/cỡ/như/tương đương" trong câu. Tiền "…đồng" được miễn vì người xem đã quen |

Máy không kiểm được hết: **cú đảo ở câu kết** (ví dụ "Máy bay thì không sao, ví của bạn mới có sao")
và **hình cuối gần giống hình đầu** để người xem lỡ xem lại. Hai việc này người viết tự đọc lại.
Phụ đề của họ nằm ở khoảng 3/4 chiều cao; trên Reels phần đó bị giao diện Facebook che, nên giữ
phụ đề ở đáy vùng an toàn như `reel.js` đang làm (sát y=1248).

### Móc câu (`check.py` và `run.py` chặn)

- **Câu 1 dưới 12 từ** (khoảng 3 giây), là **câu kể** theo một trong ba kiểu ở trên,
  và **không chứa đáp án**.
- Trước khi gửi duyệt, khai `conf(hook_q='người xem thắc mắc gì sau câu 1', answer_at=<câu số mấy trả lời>)`.
  Đáp án nằm ở câu 1 hoặc 2 thì **viết lại**. Máy chỉ kiểm được số từ và số câu; việc câu 1 có lỡ nói
  đáp án hay không thì người viết phải tự đọc lại.
- Ví dụ hỏng thật: "Bạn tưởng mạng quốc tế bay qua vệ tinh, nhưng khoảng 99% đang đi dưới đáy biển"
  (nói luôn đáp án); "Quên bật chế độ máy bay thì máy bay gần như chắc chắn không rơi" (như trên);
  "Quên chế độ máy bay, chuyến bay có gặp nguy không?" (bản 3: câu hỏi chung, không có tình huống).
- Ví dụ đạt: "Bạn vừa ngồi xuống ghế, điện thoại vẫn còn sóng." (bản 4, kiểu `'ban'`);
  "Điện thoại vừa rơi xuống nước, bạn vùi ngay nó vào bát gạo." (kiểu `'ban'`, tiếp theo là lời Apple khuyên đừng).

### Tiêu đề (dòng đầu `title.txt`)

Cùng công thức với câu mở: **câu kể, không hỏi**, có **tên riêng hoặc con số** người xem biết
(Apple, iPhone, Zalo, 3–5 triệu), và một **sự thật ngược** hoặc **điều bị giấu**. Dạng "N mẹo…" là dạng
yếu nhất trong bản phân tích khoảng 1.200 short: biến mẹo thành một chuyện có vật thật.
Ví dụ: "Điện thoại không làm rơi máy bay. Nó làm bạn mất 3–5 triệu ✈️".

### Dữ kiện (`check.py` chặn)

**Mỗi câu đẩy câu chuyện đi tiếp một bước** (vì sao, rồi sao nữa), không phải mỗi câu một dữ kiện.
Cả video **tối đa 2 con số và 1 mốc năm**, và chỉ đưa năm vào khi chính năm đó là điều bất ngờ.
Con số thứ ba thường nói được bằng lời ("gần như", "chỉ bằng một gang tay").

## 3. Dây chuyền

```sh
cd doc
python fetch_media.py ../<ten>             # tải ảnh còn thiếu, rồi MỞ assets/_sheet.jpg ra xem
python preview.py ../<ten>                 # XEM THỬ HÌNH, chưa tốn credit  ← luôn làm bước này trước
python check.py ../<ten>                   # kịch bản + ảnh, gồm "mỗi câu đúng một beat"
python run.py ../<ten> --only audio        # giọng đọc (TỐN CREDIT)
python run.py ../<ten> --only srt
python run.py ../<ten> --only video        # ~1000 khung cho 40 giây, vài phút
python run.py ../<ten> --only check
python run.py ../<ten> --only deliver      # giao hàng + tự chạy fbcheck.py
```

**`preview.py` là bước tiết kiệm nhất.** Với video dạng beat nó chụp khung đầu (ảnh bìa) và một khung
gần cuối mỗi beat, ghép thành `output/_nhap/<chu-de>/xem-thu.jpg`, đo sẵn độ sáng và viền đen. `--video` ra
`output/_nhap/<chu-de>/nhap.mp4`. Nháp mới đè nháp cũ; bản giao thì không bao giờ bị đè.

**Chạy từng bước bằng `--only`**, đừng chạy một mạch, để báo chủ dự án theo mốc của lô:
danh sách móc câu + kịch bản + `research.md` → bản nháp chuyển động cả lô → thời lượng thật + credit còn lại
→ bảng số đo + thư mục giao.

**Giọng luôn là 11max, kể cả bản dựng thử.** Không tự chọn edge-tts vì thiếu khóa, vì muốn tiết kiệm
hay vì đang ở máy chủ đám mây: bản xem thử miễn phí là `preview.py` (không tiếng, không gửi gì lên 11max).
Thiếu `Keys\key.txt` thì dừng ở `preview.py` và báo chủ dự án, không đổi giọng.
Chỉ khi **chủ dự án yêu cầu rõ** giọng máy miễn phí mới đặt `conf(voice='vi-VN-NamMinhNeural', giong_mien_phi=True)`,
và nói rõ đó là bản thử giọng máy. Thiếu `giong_mien_phi=True` thì `check.py` và `run.py` chặn lại.
edge-tts chưa có giấy phép thương mại rõ ràng (xem VIDEOS.md), nên bản đăng luôn dựng bằng 11max.
Không viết dòng `voice=` vào `script.py` của reel mới: để trống là giọng Cừu Ngộ Đạo.
Máy chủ đám mây của Claude chặn việc tải Chromium, nên dựng trên máy Windows của chủ.

### CPU

Chủ dự án yêu cầu CPU không quá 90%. **Luôn dựng qua `run.py`**, không gọi thẳng `render.py`,
không dựng hai video cùng lúc. (`preview.py` chỉ chụp vài khung nên nhẹ.)

## 4. Danh sách soát trước khi đưa chủ duyệt

Mở bảng khung xem thử và trả lời từng câu. Máy không đọc được chữ bị đè.

- [ ] **Khung 0 giây** là hành động trên vật thật, **không có chữ tiêu đề**. Ảnh bìa khi đăng thì chọn
      khung của beat 2 (có `head`), không dùng khung 0.
- [ ] **3 giây đầu** có thứ chuyển động mạnh, và câu đầu là câu kể đụng tới cái người xem đang có.
- [ ] Câu kết có **một cú đảo nhỏ**, hình cuối gần giống hình đầu.
- [ ] Đọc riêng câu 1 và câu 2: **chưa lộ đáp án**. Đáp án tới đúng câu `answer_at`.
- [ ] Ít nhất một phần ba thời lượng là hình tự làm; ảnh kho chỉ nằm làm nền.
- [ ] Chữ không đè lên nhau, không tràn kính, không nằm ngoài vùng an toàn.
- [ ] Mỗi beat nhìn khác beat trước; không quá hai beat liền một ảnh nền.
- [ ] Thẻ số và dòng danh sách hiện **đúng lúc đọc tới**, còn đủ lâu để đọc (ít nhất 1 giây).
- [ ] Giữa bài có một lần **lật ý**; cuối bài có việc làm được ngay và một câu hỏi.

## 5. Ba cái bẫy đã gặp thật

1. **Độ sáng trung bình phải trên 45.** Ảnh nền tối cộng lớp `dim` dễ trượt. `preview.py` đo sẵn.
2. **`fbcheck.py` dò viền ở ngưỡng 24.** Mép trên và dưới tối hơn 24 ở **mọi** khung là bị báo có viền.
   Màn che trong `rlScrim` để hai mép còn nhìn thấy ảnh.
3. **Nhãn phải bám mốc từng câu**, không chia đều theo tiến độ. Số beat phải bằng số câu (dấu chấm
   của `show`), `check.py` chặn. Thẻ số hiện theo `cue`: chọn cụm từ **đủ sớm** trong câu, cụm nằm
   cuối câu thì thẻ vừa hiện đã đổi cảnh.

## 6. Chi tiết nằm ở `references/`

- `giao-dien.md` — **đọc trước khi dựng hình**: các layout beat, vùng an toàn, chữ, ảnh, cách thêm layout
- `kich-ban-ngan.md` — móc câu, một ý, khung 8 câu, `say`/`show`, `title.txt`
- `hoat-hinh.md` — viết `fx` vẽ toàn khung bằng canvas (cách cũ, chỉ khi beat không đáp ứng được)
- `kiem-tien.md` — điều kiện kiếm tiền của Meta đã đọc trang gốc, và những chỗ còn chưa biết

## 7. Sau khi đăng: đo rồi mới làm lô sau

**48 giờ sau khi đăng**, ghi vào bảng "Số liệu 48 giờ" trong `VIDEOS.md` (Meta Business Suite → Nội dung →
mở từng bài; Claude không đọc được, xin chủ chụp màn hình):

- tỉ lệ **lượt xem 3 giây / lượt tiếp cận** (móc câu giữ được người xem không),
- **thời gian xem trung bình** và **% xem hết**,
- **lượt lưu** và **lượt chia sẻ**,
- kiểu móc câu đã dùng (câu hỏi / trái niềm tin / con số bất ngờ).

Lô sau **giữ kiểu móc câu của 2 reel tốt nhất** lô trước. Chưa có số liệu thì nói thẳng là đang đoán.

## 8. Còn hạn chế — phải nói thẳng mỗi lần

- **Hình trong kính phóng to** mới có bốn kiểu (`cage`, `levels`, `error`, `leak`), đều về bộ nhớ.
  Chủ đề khác phải vẽ kiểu mới.
- **Không có đoạn phim quay thật.** Hình tự làm là giao diện vẽ lại và sơ đồ động; giao diện vẽ lại
  là **minh họa**, ghi rõ trên hình và trong `research.md`, không giả làm ảnh chụp màn hình.
- **Chưa biết Meta xếp video "ảnh thật + hoạt hình" vào đâu.** Cách biết chắc duy nhất là xem cột
  Trạng thái của từng bài trong Meta Business Suite.
- **Chưa kiểm chứng quyền dùng thương mại** của 11max và của giọng cộng đồng "Cừu Ngộ Đạo".

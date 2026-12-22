# Quy định sử dụng AI trong quy trình sản xuất hình ảnh và video

> Chủ ban hành 19/12/2026 (gửi qua phiên Claude khác, nguyên văn bên dưới). **Đọc tệp này trước khi lập kế hoạch hình (`tai-nguyen.json`) và trước khi tạo bất kỳ hình hoặc clip AI nào.** Khi tệp này mâu thuẫn với chỗ khác trong skill, **tệp này thắng**.

## Chủ nhấn mạnh thêm (19/12/2026)

1. **AI phải tạo hình ảnh và video kiểu ảnh chụp thật, quay thật.** Không 3D, không hoạt hình, không tranh vẽ, không minh họa vector, không CGI. Ghi thẳng điều này vào mọi prompt (mẫu ở mục "Mẫu prompt" bên dưới).
2. **Google Flow tối đa 90 credit mỗi ngày.** Kiểm số credit còn lại trước khi tạo; hết ngân sách thì chuyển Gemini Pro theo mục 2.2. Không tạo thử vô ích.
3. Cập nhật skill **trước** khi tạo clip (tệp này là bản cập nhật).
4. **Không gắn nhãn "Ảnh minh họa" (hay "Hình minh họa") lên video, không bao giờ** (chủ chốt 19/12/2026: "sao lại có chữ đó vậy, loại bỏ ra khỏi video"). Việc báo hình AI chỉ làm bằng nhãn "Thông tin về AI" của Facebook khi đăng. `check.py` báo HỎNG nếu `head`, `kick` hay `label` của beat có chữ "minh họa".

## Nguyên văn quy định của chủ

# QUY ĐỊNH SỬ DỤNG AI TRONG QUY TRÌNH SẢN XUẤT HÌNH ẢNH VÀ VIDEO

## I. QUY ĐỊNH SỬ DỤNG HÌNH ẢNH

### 1.1. Ưu tiên sử dụng hình ảnh có sẵn

Trước khi sử dụng AI tạo hình ảnh, SKILL phải thực hiện tìm kiếm và kiểm tra nguồn hình ảnh có sẵn.

- Trường hợp hình ảnh đã được công bố, có nguồn gốc rõ ràng và phù hợp với nội dung trình bày: Ưu tiên sử dụng hình ảnh đó.
- Trường hợp tác giả hoặc nguồn xuất bản yêu cầu ghi nhận quyền tác giả: Phải ghi tên tác giả và nguồn hình ảnh trong phần chú thích.
- Trường hợp không có yêu cầu ghi tên tác giả: Không tự ý thêm tên tác giả vào chú thích.
- Không sử dụng hình ảnh khi chưa xác định được quyền sử dụng hoặc hình ảnh không đáp ứng yêu cầu bản quyền.

### 1.2. Sử dụng AI tạo hình ảnh

Chỉ sử dụng AI tạo hình ảnh khi:
- Không tìm được hình ảnh phù hợp từ các nguồn được phép sử dụng.
- Hình ảnh có sẵn không đáp ứng yêu cầu về bối cảnh, góc nhìn hoặc nội dung minh họa.
- Nguồn hình ảnh không cho phép sử dụng hoặc chia sẻ lại.

### 1.3. Thứ tự ưu tiên sử dụng công cụ AI tạo hình ảnh

SKILL phải tuân thủ thứ tự ưu tiên sau để tối ưu chi phí:

**Ưu tiên 1: Công cụ AI miễn phí**

- Ưu tiên sử dụng các nền tảng AI có chính sách miễn phí, ví dụ Cloudflare hoặc các dịch vụ tương đương.
- Kiểm tra giới hạn sử dụng trước khi thực hiện.
- Chỉ chuyển sang công cụ tiếp theo khi hết hạn mức miễn phí hoặc công cụ không đáp ứng được chất lượng yêu cầu.

**Ưu tiên 2: Gemini Pro**

- Khi công cụ AI miễn phí hết hạn mức, chuyển sang sử dụng Gemini Pro.
- Hình ảnh đầu ra phải bảo đảm chất lượng và phù hợp với nội dung.
- Không để xuất hiện các biểu tượng giao diện, logo công cụ hoặc thành phần nhận diện không thuộc nội dung hình ảnh.

**Ưu tiên 3: Google Flow**

- Khi Gemini Pro hết credits, chuyển sang sử dụng Google Flow.
- Trước khi tạo hình ảnh, phải kiểm tra các model hiện có.
- Ưu tiên lựa chọn model có chi phí thấp nhất nhưng vẫn đáp ứng chất lượng yêu cầu.
- SKILL cần yêu cầu Claude nghiên cứu, so sánh giá credits và khả năng tạo hình ảnh của các model trên Google Flow để cập nhật danh sách model tiết kiệm nhất.
- Danh sách model và mức tiêu hao credits phải được cập nhật khi có thay đổi từ nhà cung cấp.

---

## II. QUY ĐỊNH SỬ DỤNG VIDEO

### 2.1. Ưu tiên sử dụng Google Flow

Sử dụng Google Flow làm công cụ tạo video ưu tiên.

Quy trình thực hiện:

- Tạo video ngắn với thời lượng 3 giây.
- Ưu tiên độ phân giải 360p để tiết kiệm credits.
- Sau khi tạo thành công, thực hiện nâng cấp độ phân giải lên 720p.
- Tổng hạn mức sử dụng Flow trong ngày không vượt quá 90 credits theo ngân sách được thiết lập.

Lưu ý:
- Phải kiểm tra số credits còn lại trước khi tạo video.
- Ưu tiên model có chi phí thấp nhất nhưng vẫn bảo đảm chất lượng đầu ra.
- Không sử dụng model cao cấp nếu model thấp hơn đã đáp ứng được yêu cầu.

### 2.2. Chuyển sang Gemini Pro khi hết hạn mức Google Flow

Khi Google Flow đã sử dụng hết ngân sách 90 credits trong ngày, chuyển sang sử dụng Gemini Pro để tiếp tục tạo video.

Các yêu cầu khi sử dụng Gemini Pro:

- Gemini Pro mặc định có thể tạo video với thời lượng 10 giây tùy model và chế độ sử dụng.
- Prompt phải mô tả rõ thời lượng cảnh quay thực tế mong muốn.
- Nếu cần video ngắn hơn, phải hướng dẫn rõ nội dung hành động diễn ra trong khoảng thời gian cần thiết.
- Có thể chia một video dài thành nhiều phân đoạn độc lập để phù hợp với từng bối cảnh.
- Các phân đoạn sau phải bảo đảm tính liên tục về nhân vật, không gian, ánh sáng, màu sắc và phong cách hình ảnh.

### 2.3. Gemini Pro hết lượt video thì chuyển sang Google Flow (chủ thêm 22/12/2026)

Khi Gemini Pro báo hết hạn mức tạo video trong ngày, chuyển sang Google Flow để tạo tiếp, không ngồi chờ Gemini mở lại.

- Vẫn trong trần 90 credits mỗi ngày của mục 2.1; kiểm số credits còn lại trước khi tạo và ghi con số vào báo cáo.
- Vẫn chọn model rẻ nhất đủ chất lượng, tạo 360p rồi nâng 720p như mục 2.1.
- Clip Flow phải phủ đủ đoạn giây mà kế hoạch cảnh đã duyệt dành cho clip đó; ngắn hơn thì phải chia lại kế hoạch và duyệt lại trước khi dùng.
- Thứ tự gốc cho video không đổi: Flow trước (mục 2.1), hết 90 credits thì Gemini Pro (mục 2.2). Mục này chỉ thêm đường ngược lại khi Gemini Pro hết lượt.

---

## III. NGUYÊN TẮC XÂY DỰNG PROMPT VÀ ĐỒNG BỘ HÌNH ẢNH, VIDEO

Đây là nguyên tắc bắt buộc áp dụng cho toàn bộ quá trình tạo hình ảnh và video bằng AI.

### 3.1. Prompt phải bám sát bối cảnh thực tế

Không sử dụng prompt chung chung hoặc mô tả sơ sài.

Mỗi prompt phải:
- Xác định rõ mục đích của hình ảnh hoặc video.
- Mô tả chính xác bối cảnh, không gian và thời gian.
- Mô tả nhân vật, đối tượng, hành động và trạng thái.
- Xác định góc quay, góc nhìn và bố cục khi cần thiết.
- Mô tả ánh sáng, màu sắc và phong cách hình ảnh.
- Xác định rõ các yếu tố cần xuất hiện và các yếu tố không được xuất hiện.

### 3.2. Bảo đảm tính nhất quán giữa hình ảnh và video

Các hình ảnh và video được tạo ra phải có sự thống nhất trong cùng một sản phẩm.

Cụ thể:

- Nhân vật phải giữ được đặc điểm nhận diện xuyên suốt các phân đoạn.
- Không gian và bối cảnh phải phù hợp với nội dung tổng thể.
- Màu sắc, ánh sáng và phong cách hình ảnh phải đồng nhất.
- Trang phục, ngoại hình và các vật thể quan trọng không được thay đổi tùy tiện.
- Video phải thể hiện đúng nội dung mà hình ảnh đang truyền tải.

### 3.3. Kiểm tra chất lượng đầu ra

Sau mỗi lần tạo hình ảnh hoặc video, SKILL phải kiểm tra:

1. Nội dung có đúng với yêu cầu ban đầu không?
2. Hình ảnh có sai lệch về bối cảnh hoặc chi tiết không?
3. Video có chuyển động tự nhiên và hợp lý không?
4. Có sự khác biệt bất thường giữa các phân đoạn không?
5. Chất lượng hình ảnh và độ phân giải có đáp ứng yêu cầu không?

Nếu kết quả không đạt yêu cầu, phải điều chỉnh prompt và tạo lại khi cần thiết.

### 3.4. Nguyên tắc tối ưu chi phí

- Luôn ưu tiên công cụ miễn phí trước.
- Chỉ sử dụng công cụ trả phí khi các lựa chọn trước đó không đáp ứng được yêu cầu.
- Không sử dụng credits cho những lần tạo thử không cần thiết.
- Tận dụng hình ảnh và video đã đạt yêu cầu để tránh tạo lại.
- Ưu tiên model có chi phí thấp nhất trong nhóm model đáp ứng được chất lượng mong muốn.

---

## Cách áp dụng trong dây chuyền này (ghi 19/12/2026)

### Thứ tự khi lập `tai-nguyen.json`
1. **Tìm hình có sẵn trước** (mục 1.1): Commons (đúng tệp), ảnh chính thức của hãng, clip kho Pixabay/Pexels (`"nguon": ["pixabay"]` + `"tim"`, xem bảng ứng viên bằng `tai_nguyen.py --xem`). Ghi vào mỗi mục AI một dòng **`"tim_co_san"`**: đã tìm gì, ở đâu, vì sao không dùng được (`nguon_hinh.py` nhắc LƯU Ý nếu thiếu). Giữ luật cũ: clip kho chỉ phụ, ≤ 1/3 số hình, không đứng giây 0, không đứng một mình trong câu.
2. **Hình AI chỉ khi không có hình có sẵn phù hợp** (mục 1.2). Ảnh AI: Cloudflare (`hinh_ai.py`) → Gemini Pro (app, qua Claude in Chrome) → Google Flow (mục 1.3).
3. **Video AI**: Google Flow trước (mục 2.1), hết 90 credit trong ngày thì Gemini Pro (mục 2.2); Gemini Pro báo hết lượt video thì quay lại Google Flow trong trần 90 credit (mục 2.3, chủ thêm 22/12/2026).
4. Mỗi mục clip Flow khai **`"credit_flow"`** (ước tính credit của một clip, theo bảng bên dưới). Tổng `credit_flow` của cả kế hoạch ≤ 90; phần vượt ghi `"nguon_du_phong": "gemini-pro"` (`nguon_hinh.py` nhắc LƯU Ý khi tổng vượt 90 hoặc thiếu `credit_flow`).

### Quy trình tạo một clip Flow (video 3 giây)
0. **Đối chiếu điều kiện hình của `de-tai.md`** (chủ 22/12/2026): mọi điều kiện về hình liên quan cảnh này phải được viết thành chữ trong prompt; `doi-chieu-truoc.md` ghi từng điều kiện ĐẠT. Thiếu là không tạo (SKILL.md mục 0c luật 5b). Áp dụng cả cho Gemini Pro và khi tạo lại một clip.
1. **Kiểm credit còn lại** của ngày trước khi tạo (mở Flow, đọc số credit; ghi con số vào báo cáo). Còn ít hơn chi phí clip thì dừng, chuyển Gemini Pro.
2. Chọn model **rẻ nhất vẫn đủ chất lượng** (bảng dưới; xem lại ở Settings của ô prompt vì trang trợ giúp ghi "Limits are subject to change at any time").
3. Tạo **3 giây ở 360p**, xem kết quả, đạt rồi mới **nâng 720p** (mục 2.1). Hình hỏng thì chỉnh prompt rồi tạo lại, mỗi lần tạo lại tốn credit: không tạo thử vô ích (mục 3.4).
4. Tải về, cắt khung bỏ dấu sao (x 0,07 đến 0,93; y 0 đến 0,86; phóng 1080x1920; tắt tiếng), **mở xem từng clip** theo mục 3.3 (năm câu hỏi) rồi ghi kết quả vào `duyet.md` của reel.
5. Ghi `credits.json`: nguồn "Google Flow (<model>)", `ai: true`, `cat_logo: true`; điền số credit đã tiêu vào báo cáo ngày.

### Bảng model Google Flow và credit (nghiên cứu 19/12/2026; cập nhật khi nhà cung cấp đổi, mục 1.3)
Nguồn: trang trợ giúp Google Flow "Manage your Google Flow credits" (https://support.google.com/flow/answer/16526234; không ghi ngày cập nhật, chân trang ©2026), đọc qua trợ lý tải trang. Bài của bên thứ ba lệch nhau về giá (có bài còn ghi giá Omni Flash 1.1); **chỉ tin trang Google**.

| Model | Chi phí mỗi lần tạo | Ghi chú |
|---|---|---|
| **Omni Flash 1.2**, 360p, tới 10 giây | **1 credit mỗi giây** (clip 3 giây = **3 credit**) | rẻ nhất cho clip 3 giây ở 360p; mọi người dùng |
| Omni Flash 1.2, 720p, tới 10 giây | 3 credit mỗi giây (clip 3 giây = 9 credit) | tạo thẳng 720p tốn gấp 3 |
| Omni Flash 1.2, nâng lên 720p hoặc 1080p | **0 credit** cho video 1 đến 10 giây | trang ghi **chỉ cho gói AI Plus, Pro, Ultra**. Tài khoản miễn phí không thấy hàng này: phải kiểm trong Flow trước khi dựa vào bước "nâng 720p" của mục 2.1 |
| Omni Flash 1.2, nối thêm 3 đến 10 giây | 1 credit mỗi giây (360p), 3 credit mỗi giây (720p) | chỉ gói AI Plus, Pro, Ultra |
| **Veo 3.1 Lite**, 4/6/8 giây, 720p | 10 credit mỗi lần (Ultra: 5) | không có 360p; đắt hơn Omni Flash 360p; chỉ dùng khi Omni không đủ chất lượng |
| Veo 3.1 Fast, Veo 3.1 Quality | trang không ghi giá (bài ngoài ghi Fast 20, Quality 100 credit, chưa kiểm; có bài nói các model này ngừng 5/12/2026) | **không dùng** (mục 2.1: không dùng model cao cấp khi model thấp đã đủ) |
| Mô hình tạo ảnh trong Flow | trang không ghi giá | chưa có số; ảnh AI đi đường Cloudflare, Gemini Pro trước |

Số credit miễn phí: "50 credit mỗi ngày" cho mọi tài khoản (theo trang Google). **Ngân sách của chủ là 90 credit mỗi ngày**, tính theo cách chủ đã thiết lập; không tự cho rằng 50 là trần của chủ, không vượt 90.
Ước tính đã dùng cho 2 reel hướng dẫn 19/12/2026: xem `kich-ban/*/tai-nguyen.json` (trường `credit_flow`).

### Mẫu prompt (ảnh và clip AI; mục 3.1; tiếng Anh vì Flow và Gemini hiểu tốt nhất)
Điền đủ sáu ý, không bỏ ý nào:

```
PURPOSE: <hình này để làm gì trong câu nào>.
SCENE: <where, when: room, street, time of day, season>.
SUBJECT: <who or what: age range, clothing, object, its exact state>. ACTION: <what happens in 3 seconds, beginning to end>.
CAMERA: <angle, framing, movement: e.g. first-person close-up, slight handheld, slow push-in>.
LIGHT AND COLOR: <natural window light, warm tones...>.
STYLE (always keep): photorealistic live-action footage filmed on a real camera, real people and real materials, natural skin and fabric texture, not 3D, not CGI, not animation, not cartoon, not illustration, not painting, not vector art.
MUST NOT APPEAR: any real brand logos or brand marks, garbled or fake text, Chinese characters, watermarks, extra fingers or distorted hands. (21/12/2026: bỏ lệnh 'màn hình để đen, trống hoặc nhòe' vì sinh ra laptop, điện thoại đen trống. Thiết bị đang dùng phải có màn hình sáng, hiện nội dung hợp câu đọc: ví dụ 'the laptop screen is lit and shows a simple map / bar chart / video call', chữ và số cụ thể chèn khi dựng. Xem SKILL.md mục 0c. 22/12/2026: không thêm lệnh cấm dáng máy thật như 'no notch, no Dynamic Island, not iPhone-shaped' hay 'only the plain back of the phone, screen as blurred color'; chủ muốn máy như thật, chỉ cấm logo, tên hãng và giao diện ứng dụng thật, SKILL.md mục 0c luật 8.)
DURATION: 3 seconds, one continuous shot.
```

Với phân đoạn thứ hai trở đi của cùng một sản phẩm (mục 3.2), thêm đoạn **CONTINUITY**: lặp lại nguyên mô tả nhân vật, trang phục, bối cảnh, ánh sáng đã dùng ở phân đoạn đầu; ghi vào `tai-nguyen.json` để các clip dùng cùng một mô tả.
Với Gemini Pro (mục 2.2), prompt phải nói rõ thời lượng thực tế của hành động ("the whole action takes 3 seconds, then the shot ends") vì mặc định có thể tới 10 giây.

### Chỗ đã sửa cho khớp quy định (19/12/2026)
Xem danh sách ở phần cuối báo cáo của lần sửa này và trong commit (nhánh `nhap-xem/quy-dinh-ai-20261219`); các chỗ chính: `SKILL.md` mục 5 (thứ tự và dẫn tới tệp này), `QUY-TRINH.md` mục hình AI, `dung-hinh.md` (clip Flow), `luat-chu-chot.md` (ghi thay đổi), `nguon_hinh.py` (thêm nhắc `tim_co_san`, `credit_flow`, trần 90).

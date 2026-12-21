# Quy trình làm reel Dealy (17/12/2026)

Thay cách làm cũ (viết theo công thức, máy kiểm đếm chữ, gen giọng rồi mới thấy nội dung yếu). Ba thay đổi chính, theo lời chủ:

1. **Viết là việc quan trọng nhất.** Học cách nói từ video thật (mẫu đầu: Duy Luân), không viết theo công thức.
2. **Duyệt tổng thể trước khi gen giọng và dựng bản chính.** Bắt lỗi mơ hồ từng câu. Gen giọng chỉ sau khi Claude trên mây duyệt ĐẠT (chủ không duyệt nội dung và không xác nhận credit, chủ chốt 17/12/2026).
3. **Kết theo tình huống**, không hỏi mở để kéo bình luận. **Cách đọc có ngữ cảnh**: mỗi câu có ghi chú giọng.

## Ai làm gì

| Vai | Làm |
|---|---|
| **Claude trên mây** (kênh chat của chủ) | Soạn nội dung: chọn góc kể, viết kịch bản và ghi chú giọng. Duyệt kịch bản **thay chủ** (skill `duyet-kich-ban`, ở phiên khác người viết; chủ chốt 17/12/2026: bỏ bước chủ duyệt nội dung). Duyệt bản dựng thử bằng khung hình. |
| **Claude Code trên máy chủ** (`D:\AI_VIDEO`) | Điều tra nguồn, tải hình chính thức của sản phẩm và sự kiện, tạo hình AI (`doc/hinh_ai.py`), vẽ mockup giao diện, dựng nháp, gen giọng, dựng bản chính, kiểm `check.py` và `fbcheck.py`. |
| **Chủ dự án** | **Không quay, không chụp gì cho video.** **Không duyệt nội dung** (Claude trên mây duyệt thay). Không xác nhận credit (bỏ 17/12/2026, trần `TTS11MAX_BUDGET` vẫn là chốt chặn kỹ thuật). Nghe và xem bản cuối (Claude không nghe được âm thanh). Đăng. |

## Các bước

| # | Bước | Ai | Ra cái gì | Chặn bởi |
|---|---|---|---|---|
| 0 | **Duyệt đề tài trước khi viết**: người xem Việt có quan tâm, câu bất ngờ, hình bắt mắt cho 3 giây đầu (hình AI cũng được), ai đã làm và mình khác ở đâu, dạng và độ dài so với số liệu trang | mây | `de-tai.md`, Kết luận đề tài ĐẠT hoặc BỎ | `check.py`, `run.py` |
| 1 | Chốt đề tài: có câu hỏi thật của người xem, biết lấy hình từ đâu cho từng loại cảnh (mục "Hình") | mây + máy | `conf(topic_why=...)`, mục "Hình thật" trong `research.md` | `check.py` |
| 2 | Nghiên cứu: mỗi câu định nói có nguồn chính mức T | máy | `research.md` (bảng Mức, nguồn, hình chứng minh) | `check.py`, `run.py` |
| 3 | Viết kịch bản theo tám kỹ thuật, chọn kiểu kết, ghi chú giọng từng câu | mây | `kich-ban.md`, `script.py`, `title.txt` | `check.py` |
| 4 | Kiểm kỹ thuật | máy | `check.py` không còn HỎNG; in **mã kịch bản** | |
| 5 | **Duyệt tổng thể**: đọc cả bài như người lạ, kiểm riêng 3 giây đầu (câu 1, chữ, hình ở 0,1s/1,5s/3s), so với số liệu thật của trang, rồi từng câu bắt lỗi mơ hồ | mây (phiên khác người viết) | `duyet.md`, Kết luận ĐẠT hoặc SỬA | `run.py` |
| 6 | Ghi "Người duyệt: Claude mây" vào `duyet.md`; chạy ước tính credit chính xác và ghi vào báo cáo (chỉ báo, không chờ chủ trả lời) | mây | dòng "Người duyệt:" trong `duyet.md` | `run.py` |
| 7 | Hình: tải hình chính thức của sản phẩm và sự kiện, tạo hình AI, vẽ mockup giao diện, dựng nháp không tiếng | máy | `assets/`, `nhap.mp4` (`preview.py --video`, không tốn credit) | |
| 8 | Gen giọng 11max | máy | giọng đọc | `run.py` chặn nếu mã kịch bản lệch, chưa ĐẠT, thiếu "Người duyệt: Claude mây" |
| 9 | Dựng bản chính, `check.py`, `fbcheck.py`, giao | máy | `output/<chu-de>-<ngày>/` | |
| 10 | Chủ nghe, xem, đăng; 48 giờ sau gửi ảnh số liệu, Claude ghi vào `VIDEOS.md` và `duyet-kich-ban/references/so-lieu-trang.md` | chủ + mây | | |

Đề tài không qua bước 0 thì không viết. Sửa kịch bản sau bước 5 (dù một chữ) thì mã kịch bản đổi: quay lại bước 5. Không đăng hay lên lịch Facebook thay chủ.

## Viết kịch bản

Chi tiết: `.claude/skills/video-ngan/references/kich-ban-ngan.md`. Tóm tắt tám kỹ thuật:

1. Mở bằng câu hỏi của người xem, gỡ lo ngay.
2. Đi từ chỗ người xem bực.
3. Một hình ảnh so sánh cho cả khái niệm.
4. Khoảnh khắc người xem tự nhận ra ("bạn đã xài rồi mà không để ý").
5. Số liệu từ việc làm thật.
6. Dám cãi ý quen thuộc rồi chốt rõ phe.
7. Một lý do bất ngờ.
8. Kết bằng nhắc lại kết luận một câu.

Kiểu kết (`conf(ket=...)`): `chot` nhắc kết luận, `luu` mời lưu video mẹo để làm theo, `viec` một việc làm ngay, `hen` hẹn phần
sau khi phần sau có thật. Không hỏi mở, không xin bình luận.

Giọng: ghi chú cảm xúc, ngắt, nhấn trong `kich-ban.md`. Truyền vào 11max được: dấu ngắt `<#0.4#>` trong lời đọc, và cảm xúc
`shot(cam='surprised')` (chưa biết 11max có chuyển tiếp cảm xúc không: thử một câu ngắn có chủ duyệt trước).

## Máy kiểm gì (sau khi rà lại 17/12/2026)

| Loại | Luật |
|---|---|
| **Vẫn chặn** (kỹ thuật, quyết định của chủ) | đề tài có lý do; có câu hỏi người xem (`hook_q`); nhịp cắt 1,5–2 giây, đủ hình khác nhau, không lặp hình, ảnh tĩnh ngắn; giây 0 có chuyển động (clip, hình vẽ động, hoặc ảnh có zoom/lia); khung đầu không chữ tiêu đề; chuyện cũ có ảnh tư liệu; mỗi câu nguồn mức T và hình chứng minh; không câu mồi tương tác; chú thích 10–380 ký tự; giọng 11max; lời đọc không chữ số |
| **Mới chặn** | **câu 1 bắt đầu bằng lời chào người xem "Chào các bạn, ..." (luật chủ 18/12/2026)**; `de-tai.md` có "Kết luận đề tài: ĐẠT"; kiểu kết `ket`; câu cuối đúng kiểu kết; `kich-ban.md` có ghi chú giọng mọi câu; `duyet.md` ĐẠT, có mục "3 giây đầu" và "So với số liệu", "Người duyệt: Claude mây", mã khớp (chặn bước giọng và dựng) |
| **Chặn chuyển động và chỗ nối (21/12/2026, `doc/kiem_chuyen_dong.py`)** | đoạn nguồn mỗi hình phủ hết khe (trước giọng: khe ước; sau giọng: khe thật từ `timeline.json`); không hai hình chồng cùng đoạn nguồn; hai hình kề nhau cùng video gốc phải liền nhau và `frm = to`; sau dựng quét từng khung MP4: không đứng hình từ 0,25 giây, không "tụt rồi vọt" ở chỗ nối. Lý do: reel RAM và reel Siri bị "dựt" mà máy cũ không đo chuyển động |
| **Thành gợi ý** (in LƯU Ý, người duyệt quyết) | câu 1 ngắn; không có từ chỉ trỏ mơ hồ ("thế này", "cái này", "như vậy"; luật 18/12/2026: câu phải rõ khi chỉ nghe); câu hỏi đầu là câu người xem hay hỏi; số con số và mốc năm; số lớn quy ra vật quen; giây 0 là chính vật hoặc người thật; payoff 2 giây đầu |
| **Đã bỏ** | không hình tự vẽ (`own=True`) và chặn hình AI ở 3 giây đầu (bỏ 17/12/2026: chủ không quay, mọi hình tự tạo); câu 1 theo ba kiểu (cam / dau-tien / ban); đáp án ở 50–80% lời đọc; đáp án không lộ ở câu 1–2; sau đáp án 1–3 câu; ngoại lệ "mời thử rồi bình luận"; thẻ cuối mặc định "Bạn nghĩ sao?" và dòng mời bình luận |

Lý do bỏ: các luật này ép mọi bài vào một công thức (giấu đáp án, câu đố đầu bài, câu hỏi cuối bài). Kết quả là bài mơ hồ, câu giờ,
và kết bằng câu hỏi không ai trả lời. Máy không biết câu có rõ hay không; việc đó giao cho bước duyệt.

## Hình: chủ không quay, mọi hình tự tạo (chủ chốt 17/12/2026)

Chủ: "tôi không quay cái nào hết". **Không bao giờ yêu cầu chủ quay video hay chụp ảnh cho video.** Mọi hình do Claude Code tải
hoặc tạo. Chọn nguồn theo loại cảnh:

| Loại cảnh | Nguồn | Vì sao |
|---|---|---|
| Sản phẩm, sự kiện, người có thật | ảnh, video chính thức tải từ nguồn chính (trang báo chí của hãng, Commons, video demo) khi có | hình AI không được làm bằng chứng cho điều có thật |
| Tin về trang trạng thái, bài đăng, thông báo của hãng (ví dụ status.openai.com) | **không đưa ảnh chụp trang lên hình** (chủ chốt 18/12/2026: trang web, tài liệu chủ yếu là chữ trông như đọc tài liệu, không phải video). Minh họa bằng clip kho, ảnh sản phẩm thật của hãng hoặc ảnh AI giống thật; nguồn kiểm chứng ghi ở `research.md` và chú thích, không đưa lên hình. `"nguon": "chup"` chỉ còn dùng để cắt **ảnh sản phẩm** của hãng, khung không có chữ, khai `"co_chu": false`; thiếu khai báo thì `check.py` báo HỎNG | người xem cần thấy cảnh đúng nội dung câu, không cần thấy nguồn |
| Giao diện app đúng từng bước (ví dụ menu Facebook) | **mockup vẽ bằng code** (`doc/mockup.py`, `own=True`), chữ do bộ dựng chèn | AI hay viết sai chữ trên giao diện |
| Mọi cảnh còn lại: minh họa, so sánh, cảnh mở đầu, cảnh tưởng tượng | **hình AI là nguồn chính** (`doc/hinh_ai.py`), **giống ảnh thật**, chỉ cho **cảnh chung** (tay cầm điện thoại, người ngồi làm việc, phòng máy chủ...); được dùng cả ở 3 giây đầu; clip kho miễn phí khi hợp | cảnh chung thì ảnh AI như thật không sai sự thật; vật, sự kiện, người có thật thì không |

**Hình vẽ bằng code là đường cuối, tối đa 1–2 cảnh mỗi video** (chủ chốt 17/12/2026 chiều, sau reel ChatGPT làm 15 cảnh vẽ code trông "máy làm"): chỉ khi
không có cách nào khác (biểu đồ số tự tính, sơ đồ nguyên lý). Thứ tự ưu tiên: ảnh/clip chính thức của sản phẩm, clip kho (cảnh chung),
hình AI giống thật (cảnh chung kho không có), rồi mới tới hình vẽ bằng code. Không vẽ lại giao diện sản phẩm thật. `nguon_hinh.py` nhắc (LƯU Ý) khi quá 2 cảnh.

Hình AI: ghi `ai: true` trong `credits.json` (tự động), mặc định **giống ảnh thật** (photorealistic, chủ chốt 17/12/2026 chiều), không để chữ trong hình AI (chữ do bộ dựng
chèn). `check.py` liệt kê mọi hình AI và cảnh vẽ bằng code ở mục GỢI Ý để người duyệt xem.

## Hình AI (Claude Code gọi được)

Chủ hỏi: AI nào làm hình tốt, rẻ, Claude Code gọi được. Đề xuất:

| Công cụ | Giá | Claude Code gọi thế nào | Ghi chú |
|---|---|---|---|
| **FLUX.1 [schnell] trên Cloudflare Workers AI** (đề xuất) | 10.000 neuron miễn phí mỗi ngày; theo bảng giá, một ảnh 4 bước khoảng 60 neuron, tức khoảng 150 ảnh/ngày không mất tiền (ước tính, chưa đo). Vượt thì 0,011 USD cho 1.000 neuron | `python doc/hinh_ai.py ../<chu-de> <khoa> "<mô tả tiếng Anh>"`, khóa ở `Keys/cloudflare.txt` | Mô hình giấy phép Apache-2.0. Ảnh vuông, engine tự cắt dọc. Chất lượng khá, chữ trong ảnh hay sai |
| Gemini "Nano Banana 2.1" (Google AI API) | khoảng 0,034 USD một ảnh 1K (bảng giá Google), không có gói miễn phí | `python doc/tao_hinh.py ../<chu-de> <khoa> "<mô tả>"` (đã có, hợp nhất từ nhánh obkffk; `--batch` nửa giá; cũng gọi được FLUX), khóa Google AI Studio. Chủ chưa chọn giữa `hinh_ai.py` và `tao_hinh.py`: giữ cả hai, cùng ghi `ai=True` vào credits.json | Đẹp hơn, sửa ảnh theo lời được. Chỉ khi cần và chủ duyệt chi |

Đã làm (17/12/2026): tài khoản Cloudflare, token Workers AI và Account ID trong `Keys/cloudflare.txt` (dòng `Account: ...` và `Token: ...`).
`hinh_ai.py` đã chạy thử thật: ảnh vuông 1024, khoảng 3 giây một ảnh.

**Quy định AI hình và video của chủ (19/12/2026) thắng đoạn dưới nếu mâu thuẫn: xem `.claude/skills/video-ngan/references/quy-dinh-ai-hinh-video.md`** (hình có sẵn trước; AI phải ra ảnh thật, không 3D, không tranh vẽ; ảnh AI: Cloudflare, rồi Gemini Pro, rồi Google Flow; clip: Google Flow 3 giây, 360p rồi nâng 720p, **tối đa 90 credit mỗi ngày**, hết thì Gemini Pro 10 giây). Đoạn dưới là thứ tự cũ 17/12/2026, giữ để tra cứu.

**Thứ tự dùng:** (1) Cloudflare `hinh_ai.py` trước; (2) **Gemini app qua Claude in Chrome** khi cần ảnh đẹp hơn hoặc Cloudflare không ra
được: Claude Code trên máy mở `https://gemini.google.com/app` bằng extension Claude in Chrome (Chrome của chủ đã đăng nhập Google), gõ
mô tả, tải ảnh về `assets/gemini/`, chạy `python tai_nguyen.py ../<chu-de> --tat-ca` để nhập (ghi `ai: true`, nguồn "Gemini app"). Chủ nói gói
miễn phí tạo được khoảng 20 hình (theo lời chủ, chưa kiểm). **Không nhờ chủ thao tác tay.** Chỉ tạo ảnh, không làm gì khác trong tài khoản Google;
đòi đăng nhập hoặc hết lượt thì dừng và báo; **bỏ logo ngôi sao Gemini ở góc dưới phải bằng cắt khung** (giữ x 0,07 đến 0,93, y 0 đến 0,86, phóng lại 9:16; không tô đè, không dùng AI xóa; `tai_nguyen.py` tự cắt, `check.py` chặn nếu thiếu `cat_logo`; mở xem từng hình đã cắt trước khi dựng); (3) Gemini API
(`tao_hinh.py`) chỉ khi chủ bật thanh toán Google.

**Luật dùng:** xem mục "Hình" ở trên. Hình AI không giả làm sản phẩm hay sự kiện có thật; còn lại dùng thoải mái,
kể cả 3 giây đầu.

- **Mặc định giống ảnh thật** (`hinh_ai.py` tự thêm "photorealistic photograph..." vào mô tả; `tao_hinh.py` cũng vậy). Kiểu tranh phẳng chỉ còn là ngoại lệ (`--tranh`).
- **Chỉ cho cảnh chung:** tay cầm điện thoại, người ngồi làm việc, phòng máy chủ, căn phòng, đồ vật không nhãn hiệu. **Sản phẩm, sự kiện,
  người có thật** vẫn dùng ảnh chính thức của hãng hoặc báo chí. Không bao giờ dùng ảnh AI như ảnh chụp một vật thật; không tả logo,
  tên hãng, khuôn mặt người có thật trong mô tả.
- **Nhãn AI khi đăng (chủ chốt 17/12/2026 chiều, thay quyết định 10/12):** video có hình AI giống ảnh thật thì **BẬT nhãn "Thông tin về AI"**
  của Facebook khi đăng. Luật Meta 12/2026: thiếu nhãn thì bài bị hạn chế đề xuất tới người chưa theo dõi, mà 96–98% lượt xem của trang
  đến từ đó. `check.py`, `info.txt` và `fbcheck.py` nhắc bật nhãn. Video chỉ có hình vẽ bằng code, ảnh thật, hoặc hình AI kiểu tranh
  (`--tranh`) thì không cần.

## Tệp liên quan

- `.claude/skills/video-ngan/SKILL.md`: skill làm reel (đã viết lại).
- `.claude/skills/video-ngan/references/kich-ban-ngan.md`: cách viết.
- `.claude/skills/duyet-kich-ban/SKILL.md`: cách duyệt (đề tài, 3 giây đầu, số liệu, từng câu).
- `.claude/skills/duyet-kich-ban/references/so-lieu-trang.md`: số liệu thật của trang (ngày đọc, nguồn, cách cập nhật).
- `.claude/skills/video-ngan/references/luat-chu-chot.md`, `dung-hinh.md`: luật cũ còn hiệu lực và kỹ thuật hình.

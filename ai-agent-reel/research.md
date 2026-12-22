# Kiểm chứng: video ngắn "AI Agent là gì: khác chatbot ở chỗ nó làm thay bạn"

Làm lại ngày **16/12/2026** theo `.claude/skills/video-ngan/SKILL.md` (khối "Chủ chốt 16/12/2026" và luật 10). Ngày đọc nguồn:
**16/12/2026**. Bản nháp đám mây (nhánh `origin/claude/project-thread-9jl346`) chỉ đọc để tham khảo; mọi dữ kiện
dưới đây được tải và đọc lại tận trang gốc, không chép từ bản đó.

## Hình thật (mục bắt buộc 16/12/2026)

Đề tài có hình thật của chính nó. Không có cảnh vẽ, mockup, `own=True`. Chi tiết giấy phép từng khóa ở `assets/credits.json`.

**Hình chính, 1: video demo chính thức của Gemini agent** trên blog Google, bài "Meet the new Gemini agent"
(https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/, đăng 14/12/2026). Ba video nhúng trong bài,
tải trực tiếp từ `storage.googleapis.com/gweb-uniblog-publish-prod/original_videos/`:
`vega_blog_inline1_261213b_blog.mp4` (36 giây, "Keep ongoing conversations across Google apps"),
`vega_blog_inline2_261212d_blog.mp4` (6 giây, "Complete multiple tasks at once"),
`vega_blog_inline3_261213a_blog.mp4` (13 giây, "Live camera in Gemini"), cả ba 1920x1080 không tiếng.
Đã cắt thành 16 đoạn `gm_*` bằng ffmpeg (mỗi đoạn một phần khác nhau của video, không đoạn nào dùng hai lần).
Đây là màn hình thật của sản phẩm do Google dựng cho trang giới thiệu; chủ dự án nói các nguồn được phép dùng.
Giấy phép: video của hãng đăng công khai trên trang sản phẩm, không phải CC BY/BY-SA.

**Hình chính, 2: ảnh thật Zalo AI Summit / Zalo AI Challenge 2026** (12/12/2026), tải bản gốc từ `photo.znews.vn`, đăng trong
bài Znews/Tri thức https://znews.vn/huong-di-dung-cho-viec-ap-dung-ai-agent-post1702963.html (và bản cùng ảnh trên Báo Mới):
`z_hoi_truong` (VNGZ5135, hội trường), `z_man_hinh` (ZALO5208, diễn giả trước màn hình "Vietnam in the wave of Agentic AI"),
`z_gs_minh` (ZALO7853, GS.TS Nguyễn Lê Minh), `z_slide_lifemate` (ZALO5627, slide "LifeMate | Task Definition" của cuộc thi),
`z_trustedai` (ZALO5695_1_, trao giải bảng LifeMate; chú thích bài gốc ghi "Phần chia sẻ và trao giải Zalo AI Challenge 2026",
việc đây là đội TrustedAI suy ra từ thứ tự ảnh và chú thích trong bản Tri thức trên Báo Mới ("Đội TrustedAI giành vị trí Quán quân
bảng LifeMate" đứng ngay sau ảnh này, đội 4 thành viên, ảnh có 5 người) nên **chưa chắc 100%**. Lời đọc không gọi tên ai trong ảnh).

**Hình phụ (Pixabay, không phải hình của Gemini hay Zalo):** `st_tay_dt` (bàn tay người thật nhắn tin, giây 0, `nguoi=True`),
`st_goi_dien` (người nói chuyện điện thoại, cho chữ "gọi điện"), `st_tra_tien` (ngón tay bấm điện thoại, cho "gửi tin hay trả tiền").
Giấy phép Pixabay Content License. Không có clip chính thức nào của Gemini đang gọi điện hay thanh toán: hai hình phụ đó là minh họa, người xem
không bị dẫn tin đó là Gemini.

**Đã tìm nhưng không dùng / không có:**
- The Next Web (bài Gemini agent 14/12) chặn máy đọc (Cloudflare), không lấy được ảnh.
- Không có video chính thức cảnh Gemini agent tự gọi điện cho cửa hàng hoặc so giá, thanh toán Google Pay trong ba video demo
  (xem từng khung). Không bịa hình thay thế.
- Video demo của Google chỉ có màn hình điện thoại và cảnh camera, **không có mặt hay tay người thật** trong chính hình Gemini. Vì vậy giây 0
  là clip kho (tay người thật) để qua luật "giây 0 có tay người", giây ~1 là hình thật của Gemini. Đây là chỗ lệch so với tinh thần luật
  ("người thật của đúng đề tài"): chủ dự án cần biết.

## Vì sao đề tài này đáng làm (`topic_why`)

- **tin:** 14/12/2026 Google ra mắt Gemini agent (Google blog). 12/12/2026 Zalo AI Summit lấy chủ đề "Việt Nam trong làn sóng
  AI tác nhân" và công bố giải Zalo AI Challenge, bảng LifeMate chấm AI agent (Znews 12/12, Tiền Phong 13/12).
- **vn:** Zalo AI Challenge 2026: hơn 2.300 đội, bảng LifeMate về trợ lý AI nghe giọng tiếng Việt và thao tác ứng dụng.
- Thuộc nhóm "công nghệ tương lai / giải thích công nghệ" của kênh.

## Nghiên cứu viral (nhiều loại nguồn)

- **Video:** YouTube "AI Agent là gì? Dùng như thế nào? Khi nào xài cloud, khi nào local AI?" (https://www.youtube.com/watch?v=_0UhEy79EvI,
  đọc 16/12/2026, **chỉ đọc được tiêu đề**; lượt xem, kênh không hiện). Con số "250 nghìn lượt" trong bản nháp cũ lấy từ tệp nghiên cứu
  15/12 trên máy chủ đám mây, **chưa tự kiểm lại, không dùng trong video**.
- **Mạng xã hội:** TikTok và Facebook cần đăng nhập, **không đọc được**; không có số liệu.
- **Báo trong nước:** Znews/Tri thức 12/12 (Z2), Báo Mới/Tri thức 12/12 (Z1), Tiền Phong 13/12 (TP); bài giải thích Quantrimang, GearVN
  ("agent hành động, chatbot chỉ trả lời"; vòng lặp mô hình, công cụ, kết quả) chỉ đọc kết quả tìm kiếm, bối cảnh, không trích số.
- **Báo/nguồn ngoài nước:** Google blog (G1), Google blog Gemini Live agent (14/12/2026), TechCrunch 8/10/2026
  (Google Cloud: agent nhận "mục tiêu, không chỉ chỉ dẫn", đọc 16/12), TechCrunch 24/9/2026 (thử gọi điện ở Mỹ, qua kết quả tìm kiếm),
  Anthropic "Building effective agents" (A).
- Kết luận cho kịch bản: không mở bằng định nghĩa. Mở bằng việc người xem tự làm (giao việc rồi bỏ điện thoại xuống), bám tin Google tuần này,
  góc Việt Nam là cuộc thi Zalo, cú lật là đội vô địch cũng chỉ đúng khoảng 72%, câu chốt trả lời "khác chatbot ở đâu".

## Sáu điều chiều sâu

1. **Câu mở dính người xem:** "Bạn giao ba việc cho AI rồi bỏ điện thoại xuống." (11 từ, kiểu `'ban'`).
2. **Góc Việt Nam:** Zalo AI Challenge chấm agent ở chỗ gọi đúng công cụ, làm xong việc; đội vô địch 72,4%.
3. **Vì sao, chạy thế nào:** chatbot trả lời xong là dừng; agent chạy vòng nhìn, bấm, xem kết quả, bấm tiếp.
4. **Cú lật:** làm được việc không có nghĩa là làm đúng: đội vô địch chỉ đúng khoảng 72%.
5. **Vật thật:** giao diện Gemini thật; người xem tự thử với trợ lý AI trên điện thoại (không đòi hỏi trong video).
6. **Đổi gì cho người xem:** việc của bạn chuyển từ hỏi cho hay sang duyệt cho đúng (Gemini chờ đồng ý trước khi gửi tin hay trả tiền).

## 3 giây đầu (`mo_dau='dang-xay-ra'`)

- Giây 0: tay người thật đang nhắn tin (`st_tay_dt`, clip kho, `nguoi=True`).
- Giây ~1,2: khung chat thật của Gemini, ba việc xếp hàng (`gm_viec_a`: "Call the pharmacy for closing hours", "Check emails for
  Saturday game RSVPs", "Order paper towels for Monday delivery", "Working on it").
- Giây ~3: Gmail thư nháp do Gemini soạn (`gm_do_thu`).
- Người thật chỉ có ở clip kho; hình Gemini là màn hình, không có người (xem mục "Hình thật").

## Móc câu

- Câu 1 (11 từ, kiểu `'ban'`). Người xem thắc mắc: AI nhận ba việc rồi bỏ đó là làm thật à, và nó khác chatbot ở chỗ nào?
- Câu 8 trả lời (59% lời đọc): chatbot trả lời xong là dừng; câu 9 agent chạy vòng.
- Sau đáp án 3 câu: vòng nào cũng có thể sai (72%), nên Gemini chờ bạn đồng ý; thẻ cuối chốt "hỏi hay" thành "duyệt đúng". Không có câu hỏi.

## Từng câu

| Câu (show) | Nguồn | Ghi chú |
|---|---|---|
| 1. Bạn giao ba việc cho AI rồi bỏ điện thoại xuống. | G1 | Tình huống; trên hình là ba việc ví dụ của chính video demo Google. |
| 2. Tuần này Google cho Gemini tự soạn thư, tìm tiệm, rồi gọi điện giùm bạn. | G1 | 14/12/2026. G1: "stage draft replies in Gmail", "compare quotes from local repair shops, check store availability" và "Gemini can call businesses under your direction". |
| 3. Loại AI đó tên là AI Agent. | G1, Z1 | Google gọi "Gemini agent"; báo Việt gọi "AI tác nhân". |
| 4. Bản agent mới này mở trước ở bốn nước, Việt Nam chưa có. | G1, CF, 9T | G1: "starting in the U.S., Canada, Australia, and South Korea"; mở thêm nước "early next year". Gọi điện chỉ ở Mỹ, Canada, Úc, New Zealand; thanh toán Google Pay chỉ ở Mỹ (chú thích G1). Sửa 16/12/2026: câu chỉ nói về BẢN AGENT MỚI này, vì người Việt đã có một dạng agent khác của Gemini: Gemini Spark ra mắt ở Việt Nam 29/7/2026 (CF), sau đổi tên Gemini Tasks và miễn phí ở 190 nước từ 2/12/2026 (9T). "Việt Nam chưa có" là suy ra từ danh sách bốn nước của bản mới; **phần Gemini Live agent (G1, mục "New agentic capabilities") mở toàn cầu trừ Anh và EEA**, chưa kiểm được ở Việt Nam đã có chưa. |
| 5. Nhưng cuộc thi Zalo AI Challenge đã chấm điểm loại AI này. | Z2, TP | Zalo AI Challenge 2026 (26/10 đến 23/11), công bố kết quả 12/12 tại Zalo AI Summit, hai bảng LifeMate và DataMate. |
| 6. Họ không chấm câu trả lời hay. | Z2 | Z2: bảng LifeMate chấm "agent gọi đúng công cụ, truyền đúng tham số và hoàn thành mục tiêu, thay vì chỉ đưa ra câu trả lời tự nhiên" (TS Nguyễn Trường Sơn, ban cố vấn). |
| 7. Họ chấm việc nó gọi đúng công cụ và làm xong việc. | Z2 | Như trên; slide "LifeMate | Task Definition" trong ảnh nói agent "understands, plans, and decides which tools to call". |
| 8. Chatbot trả lời xong là dừng. | A, TC | Khái quát hoá để so với câu 9; TechCrunch 8/10: Kurian "objectives, not just instructions". |
| 9. Agent thì chạy vòng: nhìn, bấm, xem kết quả, bấm tiếp. | A, G1 | Anthropic: agent là "LLMs using tools based on environmental feedback in a loop". Gemini dùng camera/màn hình (nhìn), gọi ứng dụng (bấm), báo kết quả. Cách nói "nhìn, bấm" là diễn đạt đời thường. |
| 10. Nhưng đội vô địch Zalo cũng chỉ đúng khoảng 72%. | Z2 | Z2 nguyên văn: "đội TrustedAI giành giải nhất với 72,4% tỷ lệ chính xác" (Oldschool 71,37%). Lời làm tròn. Đây là tỷ lệ chính xác trên bộ đề thi LifeMate (giới hạn mô hình dưới 6 tỷ tham số), không phải mọi agent. GS.TS Nguyễn Lê Minh (Z2): "Sai sót nhỏ ở từng công đoạn có thể tích lũy". |
| 11. Nên Gemini chờ bạn đồng ý trước những việc quan trọng như gửi tin hay trả tiền. | G1 | G1: "confirm important actions like sending messages or completing purchases with a quick voice or 1-tap approval". Sửa 16/12/2026: bỏ chữ "luôn" cho sát nguyên văn "important actions". |
| Thẻ cuối: Chatbot cần bạn hỏi hay, agent cần bạn duyệt đúng. | — | Câu chốt, rút từ câu 8 và 11. Không hỏi người xem. |

Con số trong lời: **72%** (1 con số, "ba" và "bốn" viết bằng chữ). Mốc năm: không có.

Hình minh họa, không đọc như thể người xem thấy thật: clip kho (tay nhắn tin, người nói điện thoại, ngón tay bấm) là người lạ trên Pixabay,
không phải người Việt trong đúng tình huống. Cảnh Gemini Live nhìn camera (balo, áo mưa, thùng thực phẩm) là ví dụ trong video demo của Google,
không phải việc xảy ra ở Việt Nam.

## Chưa chắc / đã bỏ

- Gọi điện thật của Gemini: không có hình chính thức; chỉ nói bằng lời theo bài Google (câu 2), hình là clip kho phụ.
- Số bốn nước, "chưa có Việt Nam": chắc theo bài 14/12 (danh sách cho Gemini agent); chưa kiểm cho Gemini Live agent.
- Ảnh `z_trustedai` là đội nào: suy ra từ thứ tự ảnh/chú thích (xem trên).
- Bỏ: số EY 99% sự cố agent (không đưa vào, giữ tối đa 2 con số); số liệu FPT; lượt xem video "AI Agent là gì" (chưa tự kiểm).
- Bỏ: mọi hình tự vẽ của bản cũ (`doc/canh/ai_agent.py` không dùng).

## Nguồn

| Mã | Trang | Ngày |
|---|---|---|
| G1 | [Google blog: Meet the new Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) (datePublished 2026-12-14; đọc bản gốc và tải video) | 14/12/2026 |
| GL | [Google blog: new Gemini Live agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/) (chỉ xem có video không, không dùng) | 14/12/2026 |
| Z1 | [Báo Mới (theo Tạp chí Tri thức): Zalo AI Summit 2026](https://baomoi.com/zalo-ai-summit-2026-viec-don-gian-de-ai-giai-quyet-theo-cach-don-gian-c56741510.epi) (chú thích ảnh) | 12/12/2026 |
| Z2 | [Znews: Hướng đi đúng cho việc áp dụng AI Agent](https://znews.vn/huong-di-dung-cho-viec-ap-dung-ai-agent-post1702963.html) (đọc bản gốc: 72,4%, tiêu chí chấm, lời GS Minh) | 12/12/2026 15:55 |
| TP | [Tiền Phong: Zalo AI Summit 2026](https://tienphong.vn/zalo-ai-summit-2026-viec-don-gian-de-ai-giai-quyet-theo-cach-don-gian-post1902660.tpo) (đội thắng giải, không có số %) | 13/12/2026 |
| TC | [TechCrunch: Google brings agentic AI to Gemini starting with businesses](https://techcrunch.com/2026/10/08/google-brings-agentic-ai-to-gemini-starting-with-businesses/) | 8/10/2026 |
| A | [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) | 19/12/2024 |
| CF | [CafeF: Gemini Spark ra mắt người dùng Việt Nam](https://cafef.vn/gemini-spark-ra-mat-nguoi-dung-viet-nam-gio-da-co-the-giao-viec-cho-tro-ly-ai-tu-lam-nhu-trong-phim-vien-tuong-188260729153403226.chn) (nguồn do phiên điều phối cung cấp, chưa tự đọc lại) | 29/7/2026 |
| 9T | [9to5Google: Gemini Tasks miễn phí toàn cầu](https://9to5google.com/2026/12/02/gemini-tasks-free-world/) (như trên, chưa tự đọc lại) | 2/12/2026 |
| Y | [YouTube: AI Agent là gì? ...](https://www.youtube.com/watch?v=_0UhEy79EvI) (chỉ tiêu đề) | đọc 16/12/2026 |

## Mức theo luật 11 (rà 16/12/2026)

Luật 11 của `video-ngan/SKILL.md`: **T** = đã tự đọc nguồn chính; **D** = nguồn người khác chuyển lại, chưa đọc lại; **S** = suy ra.
- Các câu dựa vào G1 và Z2 (đọc bản gốc, ghi trong bảng trên): **T**. Các câu 5, 8, 9 dựa vào TP, TC, A, Z1: bảng ghi đã đọc/nêu trích dẫn nhưng
  **chưa được rà lại trong đợt gộp skill**, nên coi là T theo ghi chú cũ, cần chủ hoặc lần rà sau xác nhận.
- Câu 4: "mở trước ở bốn nước" là **T** (G1). "**Việt Nam chưa có**" là **S**: suy ra từ việc G1 không liệt kê Việt Nam; chưa nguồn nào nói thẳng. Lời đọc đã đọc xong, nên
  nếu muốn giữ nguyên thì chủ cần chấp nhận đây là suy luận; chú thích và tiêu đề không được viết "Việt Nam chưa có" như sự thật.
- CF (Gemini Spark ở Việt Nam) và 9T (Gemini Tasks): **D**, chỉ nằm trong ghi chú, không có trong lời đọc.

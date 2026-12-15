# Kiểm chứng — video ngắn "AI Agent là gì"

Viết theo `.claude/skills/video-ngan/SKILL.md` bản 15/12/2026 (đề tài công nghệ, sáu điều chiều sâu, chú thích
dưới 380 ký tự) và luật 3 giây đầu. Ngày đọc nguồn: **15/12/2026**. Các trang đọc qua công cụ tải trang
(bản tóm tắt kèm câu trích), chưa mở bằng trình duyệt.

Hình: hình chính là **clip người thật** Pixabay (`st_*`). Phần tự làm (`mk_*`, `doc/canh/ai_agent.py`) chỉ là
**giao diện điện thoại vẽ lại kiểu chung**: khung chat, màn hình cuộc gọi, trang đặt vé, trang mua áo, hộp xác nhận,
bảng chấm. Không nhân vật, robot hay đồ vật vẽ tay (chủ dự án chê kiểu đó ngày 15/12/2026). Không logo, không
màu thương hiệu Google hay Zalo. Tên tiệm, giờ chiếu, cỡ áo, "2 vé" trên hình là **minh họa**, không đọc thành lời.

## Vì sao đề tài này đáng làm (`topic_why`)

- **tin:** 14/12/2026 Google ra mắt Gemini agent: sắp lịch, soạn thư, so giá, gọi điện cho cửa hàng, mua khi có
  khuyến mãi; hỏi người dùng trước khi gửi tin hay thanh toán (G1, G2). 11/12/2026 Fortune đưa khảo sát EY về sự cố
  của agent (EY). 12/12/2026 Zalo AI Summit lấy chủ đề "Việt Nam trong làn sóng AI tác nhân" (Z1, Z2).
- **vn:** Zalo AI Challenge 2026 có bảng AI tác nhân LifeMate; đội TrustedAI vô địch (Z1, Z2).
- Đề tài thuộc nhóm "công nghệ tương lai / giải thích công nghệ". Video "AI Agent là gì" của Duy Luân có 250 nghìn
  lượt xem; TikTok #congnghe Việt có bài AI agent trong nhóm đầu (V).

## Nghiên cứu viral (nhiều nguồn)

Lấy từ `/mnt/project-files/nghien-cuu/kiem-chung-huong-noi-dung-2026-12-15.md` (đọc 15/12, mẫu 64 mục 15/11–15/12):

- YouTube Việt: công nghệ tương lai trung vị 238 nghìn lượt, giải thích công nghệ 185 nghìn, lừa đảo 34 nghìn.
  Duy Luân "AI Agent là gì" 250 nghìn (youtube.com/watch?v=_0UhEy79EvI).
- TikTok #congnghe (không đọc được lượt xem): bài đứng đầu gồm Phạm Hy Hiếu, robot thay việc làm, **AI agent**.
- Quốc tế: AI đang nóng theo kiểu **chuyện cụ thể** (AI giải toán, AI đe dọa mã hóa), không phải định nghĩa suông.
- Báo 14 ngày: Google Gemini agent (G1, G2, TNW), Zalo AI Summit (Z1, Z2), EY (EY), FPT AI Agents (HNM).

Kết luận cho kịch bản: không mở bằng định nghĩa. Mở bằng việc người xem đang làm với chatbot, bám tin Google tuần
này, góc Việt Nam là cuộc thi Zalo AI, cú lật là đội vô địch chỉ đúng 72,4%.

Không đọc được: Bloomberg (chặn máy đọc), lượt xem TikTok và Facebook (cần đăng nhập). Chưa xem tận mắt video
Duy Luân; số lượt xem lấy từ file nghiên cứu 15/12.

## Sáu điều chiều sâu

1. **Câu mở dính người xem:** "Bạn nhờ chatbot đặt bàn, nó chỉ gửi số điện thoại." Người xem tự thử được ngay.
2. **Góc Việt Nam:** cuộc thi Zalo AI 12/12 chấm agent ở chỗ gọi đúng công cụ, làm xong việc; đội vô địch 72,4%.
3. **Vì sao, chạy thế nào:** cùng là Gemini; khác ở vòng lặp nhìn → bấm → xem kết quả → bấm tiếp (A, Z2).
4. **Cú lật:** đã bấm được thì cũng bấm nhầm được; đội vô địch cũng chỉ đúng khoảng 72%.
5. **Vật thật:** chatbot trên điện thoại của người xem (chú thích mời thử đặt bàn).
6. **Đổi gì cho người xem:** việc của bạn chuyển từ hỏi cho hay sang duyệt cho đúng (Gemini chờ bạn đồng ý, G1).

## 3 giây đầu (`mo_dau='chuyen-cua-ban'`)

- Giây 0: tay người thật gõ điện thoại (`st_go_dien_thoai`, `nguoi=True`).
- Giây ~0,9: khung chat vẽ lại gõ "Đặt giúp mình một bàn tối nay nhé" (`mk_go_dat_ban`).
- Giây ~2,4: chatbot trả về một số điện thoại bị che (`mk_tra_so`).

## Móc câu

- Câu 1 (11 từ, kiểu `'ban'`). Người xem thắc mắc: cũng là AI, sao chatbot chỉ đưa số, còn AI Agent tự làm được?
- Câu 8 trả lời (60% lời đọc): chatbot trả lời xong là dừng, agent chạy vòng nhìn, bấm, xem kết quả, bấm tiếp.
- Sau đáp án 2 câu: vì vòng nào cũng có thể sai nên Gemini chờ bạn đồng ý; câu kết đảo "hỏi hay → duyệt đúng".
  Hình cuối là khung chat như đầu video, nhưng AI đã làm xong và chờ bạn duyệt.

## Từng câu

| Câu (show) | Nguồn | Ghi chú |
|---|---|---|
| 1. Bạn nhờ chatbot đặt bàn, nó chỉ gửi số điện thoại. | — | Tình huống minh họa, không phải số liệu. Chatbot thường chỉ cách làm; khung chat trên hình là vẽ lại. |
| 2. Tuần này, Google cho Gemini tự gọi điện, so giá thay người dùng. | G1, G2, TNW | G1: "compare prices online, and call businesses"; ra mắt 14/12/2026. Chỉ ở Mỹ, Canada, Úc, Hàn Quốc (chú thích ghi "chưa mở ở Việt Nam"). Gọi điện cho doanh nghiệp đã thử ở Mỹ từ 17/11 (G2). |
| 3. Người ta gọi nó là AI Agent. | G1, Z1 | Google gọi là "Gemini agent"; báo Việt gọi "AI tác nhân". |
| 4. Lạ là bên trong vẫn là Gemini, cái chatbot quen thuộc. | G1 | Agent chạy trong chính ứng dụng Gemini. Giản lược: "vẫn là Gemini" = cùng họ mô hình Gemini; không khẳng định cùng một phiên bản mô hình. |
| 5. Cuộc thi Zalo AI tuần trước chấm agent ở chỗ gọi đúng công cụ, làm xong việc. | Z2 | Nguyên văn: "phần chấm điểm tập trung vào việc agent gọi đúng công cụ, truyền đúng tham số và hoàn thành mục tiêu", "thay vì chỉ đưa ra câu trả lời tự nhiên" (bảng LifeMate). Bài đăng 12/12/2026 (thứ bảy tuần trước so với 15–17/12). |
| 6. Nhưng đã bấm được thì cũng bấm nhầm được. | G2, Z2, EY | Josh Woodward (Google): task có thể "fails to complete or misses the mark". GS.TS Nguyễn Lê Minh: "Sai sót nhỏ ở từng công đoạn có thể tích lũy". EY: 99% tổ chức dùng agent gặp ít nhất một sự cố hoặc suýt sự cố trong 12 tháng (không đưa vào lời để giữ tối đa 2 con số). |
| 7. Đội vô địch cũng chỉ làm đúng khoảng 72%. | Z2 | Nguyên văn: "đội TrustedAI giành giải nhất với 72,4% tỷ lệ chính xác". Lời làm tròn "khoảng 72%". |
| 8. Vì chatbot trả lời xong là dừng, còn agent chạy vòng: nhìn, bấm, xem kết quả, bấm tiếp. | A, Z2, G1 | Anthropic: agent là "LLMs using tools based on environmental feedback in a loop". GS.TS Nguyễn Lê Minh: lớp điều phối "liên tục kiểm tra tiến độ". Google: việc trên web chạy trong máy ảo, bạn xem tiến độ và giành lại màn hình bất cứ lúc nào. Trang đặt vé trên hình là minh họa. |
| 9. Vòng nào cũng có thể sai, nên muốn trả tiền, Gemini phải chờ bạn đồng ý. | G1, G2, Z2 | G1: "confirm important actions like sending messages or completing purchases with a quick voice or 1-tap approval". |
| 10. Chatbot cần bạn hỏi hay, agent cần bạn duyệt đúng. | — | Câu kết, ý của bài, rút từ câu 9. |
| Thẻ cuối: Bạn sẽ giao cho AI việc gì đầu tiên? | — | Câu hỏi mở. |

Con số trong lời: **72%** (1 con số). Mốc năm: không có.

Clip người thật (`st_*`) là **minh họa**: người lạ trên Pixabay, không phải người Việt trong đúng tình huống,
không phải đội TrustedAI hay cuộc thi thật. Đừng gán tên thật cho họ.

## Nguồn

| Mã | Trang | Ngày |
|---|---|---|
| G1 | [Google blog: Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) | 14/12/2026 |
| G2 | [Thurrott: Google Gemini can now call businesses and complete purchases on users' behalf](https://www.thurrott.com/cloud/343985/google-gemini-can-now-call-businesses-and-complete-purchases-on-users-behalf) | 17/11/2026 |
| TNW | [The Next Web: Google turns Gemini into a free agent that shops, calls and nudges you](https://thenextweb.com/news/google-gemini-agent-free-shops-calls-businesses) | 14/12/2026 |
| Z1 | [Báo Mới (theo Tri thức – Znews): Zalo AI Summit 2026](https://baomoi.com/zalo-ai-summit-2026-viec-don-gian-de-ai-giai-quyet-theo-cach-don-gian-c56741510.epi) | 12/12/2026 |
| Z2 | [Znews: Hướng đi đúng cho việc áp dụng AI Agent](https://znews.vn/huong-di-dung-cho-viec-ap-dung-ai-agent-post1702963.html) | 12/12/2026 |
| EY | [Fortune: khảo sát EY về agent](https://fortune.com/2026/12/11/ai-agents-ey-survey-near-misses-controls/) · [CDO Magazine](https://www.cdomagazine.tech/aiml/ey-survey-99-of-organizations-report-ai-agent-incidents-or-near-misses) | 11/12/2026 |
| A | [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) | 19/12/2024 |
| HNM | [Hà Nội Mới: "Nhân sự số" với AI Agents](https://hanoimoi.vn/nhan-su-so-voi-ai-agents-1769226.html) (FPT, số do FPT đưa, không dùng trong lời) | 6/12/2026 |
| V | File nghiên cứu viral 15/12 (đường dẫn ở trên) | 15/12/2026 |
| AS | [AI Agent Store: tin agent tuần 8–15/12](https://aiagentstore.ai/ai-agent-news/this-week) (bối cảnh, không trích số) | 15/12/2026 |

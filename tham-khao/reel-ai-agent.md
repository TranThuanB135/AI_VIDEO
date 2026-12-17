# Reel tham khảo: AI Agent là gì? Khi nào xài cloud, khi nào local AI?

- Nguồn: https://www.facebook.com/reel/1877192161078290
- Kênh: Nguyễn Ngọc Duy Luân, đăng 12/12/2026 (theo metadata tải về)
- Độ dài: 18 phút 01 giây (1081,5 giây), hình 2560x1440. Đây là video dài, không phải reel ngắn.
- Ngôn ngữ: tiếng Việt, một người nói.
- Tệp video: `reel-ai-agent.mp4` (cùng thư mục). Metadata: `reel-ai-agent.info.json`. Bản chép gốc dạng JSON: `reel-ai-agent.stt.json`.

## Cách chép và cách tách (đọc trước khi dùng)

- Lời được chép tự động bằng faster-whisper bản `small` chạy trên CPU, ép ngôn ngữ vi, không có phụ đề gốc để đối chiếu. **Chưa ai nghe lại.** Tên riêng và thuật ngữ nghe sai khá nhiều; giữ nguyên chữ máy chép, chưa sửa, để không bịa lời người nói.
- Mốc thời gian là giây bắt đầu của từng đoạn máy tách, đổi sang mm:ss. Một dòng là một đoạn nói, không phải lúc nào cũng đúng một câu.
- Bốn nhóm do mình phân loại dựa trên nội dung, không phải nhãn của tác giả:
  - **Mở đầu**: lời chào, nói video sẽ giải đáp gì.
  - **Giải thích**: định nghĩa, so sánh, lời dẫn cho phần demo, ưu nhược điểm.
  - **Bất ngờ**: chỗ người xem dễ khựng lại vì điều ngược với suy nghĩ thường: agent tự làm, tự sửa lỗi, chạy trên laptop, điều khiển từ điện thoại, hãng AI đang chịu lỗ, local chưa chắc rẻ hơn, luật Việt Nam. Ranh giới nhóm này mang tính phán đoán nhiều nhất.
  - **Kết**: lời nhắc lại và chốt.

### Tên riêng nghe sai (đoán theo ngữ cảnh, cần nghe lại để chắc)

| Máy chép | Có thể là |
|---|---|
| chét bot, chắc bót, chết bót | chatbot |
| xạc lau, sạch cloud, clown, clor | cloud / Claude (tuỳ chỗ) |
| claw, Claw Opus, Claw Sonet | Claude, Claude Opus, Claude Sonnet |
| chat gbt, chatgbt, JetGBT | ChatGPT |
| EOM, ELM, LM | LLM |
| tuân, tún | tool |
| Clodox | Claude Docs (chưa chắc) |
| Hermes Agen, Hôm x agent | Hermes Agent |
| Bionic | chưa rõ, nói là ứng dụng của LM Studio |
| QN3.8 27 tỷ, Quen 3.8 | Qwen (số bản chưa chắc) |
| GMA4 | Gemma 4 |
| Asus Pro Xv16, ProArt P16 | ASUS ProArt P16 |
| loco AI, logo AI, local AI | local AI |
| Zen Book A16, laptop.tact | ZenBook A16, trang web nhập thông tin laptop (chưa rõ tên) |
| vietcode, vacoder | vibe coding / viết code (chưa chắc) |

## Tóm lược cấu trúc

| Nhóm | Khoảng thời gian | Ý chính |
|---|---|---|
| Mở đầu | 00:00 – 00:33 | Hứa giải đáp: agent là gì, khác chatbot ra sao, khi nào chỉ cần cloud, khi nào cần local |
| Giải thích (khái niệm) | 00:33 – 03:12 | Chatbot trả lời; agent còn tự làm. Ba phần: bộ não (mô hình), tay chân (tool), bộ khung (harness). Vòng lặp tự thử, tự sửa gọi là agent loop / agent trace |
| Demo cloud | 03:14 – 07:40 | Giao bằng một câu lệnh ngắn trong Claude; agent tự mở Chrome, chụp màn hình, nhập thông tin laptop lên web, việc 5–10 phút nay để nó làm |
| Demo local | 07:42 – 12:50 | Hermes Agent và một ứng dụng thứ hai chạy mô hình trên laptop, tìm file quy định thai sản, nhắn qua Telegram |
| So sánh cloud và local | 12:54 – 17:46 | Cloud rẻ, mạnh hơn, hợp cá nhân; local hợp doanh nghiệp vì dữ liệu, chi phí kiểm soát được, luật Việt Nam; local khó bằng cloud |
| Kết | 17:46 – 18:00 | Nhắc lại: cá nhân cứ dùng cloud; doanh nghiệp để video khác |

(Mốc trong bảng lấy theo các dòng ở phần chép bên dưới, làm tròn.)

## Lời chép đầy đủ, tách theo nhóm


### Mở đầu

| # | Mốc | Lời |
|---|---|---|
| 1 | 00:00 | Chào các bạn, video này mình muốn chia sẻ với các bạn là AI agent là gì |
| 2 | 00:03 | và các bạn có thể dùng nó cho những mục đích như thế nào |
| 3 | 00:05 | AI agent nó khác gì, sau với lại những chét bot mà bình thường các bạn hay dùng |
| 4 | 00:08 | và mình cũng đề cập luôn là khi nào thì bạn chỉ cần xạc lau là đủ rồi |
| 5 | 00:12 | và khi nào thì bạn mới cần tới local AI |
| 6 | 00:14 | Rồi, bây giờ thì mà các bạn coi video mình nói về AI agent ha |
| 7 | 00:17 | Mình hy vọng là cái video này sẽ giúp các bạn có thể áp dụng được những thông tin này vào việc làm của các bạn |
| 8 | 00:22 | Mình có chia sẻ rất nhiều những cách xài khác nhau |
| 9 | 00:24 | Bất kể là các bạn có sài máy mạnh rất xuyện cho tới 1 laptop bình thường các bạn cũng sẽ dùng được |
| 10 | 00:30 | Bây giờ bắt đầu ha |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 11 | 00:33 | Bây giờ trước khi mà đi sau vào chi tiết thì mình muốn giải thích với các bạn là |
| 12 | 00:36 | Agent thực chức là gì? |
| 13 | 00:37 | Bình thường khi mà các bạn xài chat gbt hay là Clor hay là Gemini |
| 14 | 00:41 | Các bạn hỏi đáp 1 câu gì đó đơn giản |
| 15 | 00:43 | Đó là hình thức của chatbot đó các bạn |
| 16 | 00:45 | Và đó là những hình thức mà xuất hiện từ những ngày đầu của AI |
| 17 | 00:49 | Ví dụ như từ năm 2021-2022 thì các bạn thấy là |
| 18 | 00:52 | những cái con chắc bót như vậy nó đã giúp chúng ta khá là nhiều việc rồi |
| 19 | 00:55 | nhưng mà sau đó người ta mới là con hỏi là |
| 20 | 00:57 | tại sao tôi cứ phải nói đi nói lại |
| 21 | 00:58 | thế bây giờ AI nó có thể tự làm được hay không? |
| 22 | 01:01 | và từ đó người ta bắt đầu nghiên cứu và người ta sinh ra một cái khai niệm mới |
| 23 | 01:04 | nó gọi là AI agent |
| 24 | 01:05 | thật ra nó không mới được các bạn |
| 25 | 01:06 | khai niệm agent nó đã có trong quân lĩnh vực AI từ rất là lâu rồi |
| 26 | 01:09 | nhưng mà ở cái bối cảnh mà chúng ta đang nói với nhau |
| 27 | 01:11 | thì agent mình đang nói tới sẽ là trong cái bối cảnh của EOM |
| 28 | 01:15 | cũng mua hình cung lượng lớn nha các bạn |
| 29 | 01:16 | thì agent bản chất là các bạn cũng sẽ chát với một công cụ UI nào đó |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 30 | 01:20 | nhưng mà nó không chỉ trả lời cho các bạn |
| 31 | 01:21 | và nó còn có thể tự làm việc dùm các bạn luôn |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 32 | 01:23 | ví dụ, các bạn có thể nhờ một con agent nó đi lên web |
| 33 | 01:26 | kiếm thông tin cho các bạn, xong rồi nhập thông tin cho các bạn và báo cáo lại kết quả bằng 1.xl |
| 34 | 01:30 | thì lúc đó là bạn đang sử dụng ở hình thức dưới diện là agent |
| 35 | 01:33 | chatbot hiện nay, thật ra là những đền tảng cloud |
| 36 | 01:36 | như chatgbt, hegemini, clor |
| 37 | 01:38 | bây giờ họ cũng không có phân biệt quá là rõ ràng giữa chatbot với agent |
| 38 | 01:42 | mà nó gồm chung vào hết luôn |
| 39 | 01:43 | một cái giao diện các bạn muốn hỏi thông tin thông thường thì nó là dạng chatbot |
| 40 | 01:46 | hoặc khi mà các bạn bắt đầu yêu cầu nó làm một cái việc gì đó thì nó sẽ trở thành một cái chế độ agent |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 41 | 01:50 | và lúc này các bạn thậm chí còn không cần phải đổi ở một cái núp gạc hay là một cái cần gạc gì hết |
| 42 | 01:55 | tất cả mọi thứ đều tự động ha |
| 43 | 01:56 | và kể khi các bạn chạy những công cụ mà nó trực tiếp trên máy của các bạn |
| 44 | 01:59 | nó cũng sẽ tự động quyết định cho các bạn luôn |
| 45 | 02:01 | đó là một cái điểm rất tuyệt vời của AI hiện nay |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 46 | 02:02 | và một cái mô hình agent thì nó sẽ bao gồm mấy thứ sau |
| 47 | 02:05 | đầu tiên là các bạn sẽ cần cái bộ nảo để cho con agent nó suy nghĩ đúng không |
| 48 | 02:08 | Nó chính là những mô hình AI, những mô hình nguồn ngữ lớn hoặc là những mô hình VLM |
| 49 | 02:13 | Tức là vừa nguồn nguồn ngữ lớn mà kết hợp với lại xử lý hình ảnh nữa |
| 50 | 02:15 | Nhưng mà nếu chỉ có bộ nảo không thì nó chưa làm được gì |
| 51 | 02:18 | Các bạn phải cho nó tay chân |
| 52 | 02:19 | Thì những tay chân đó trong ký lĩnh vực ở ELM thì nó gọi là tuân |
| 53 | 02:23 | Và đó là những công cụ để mà ví dụ độc ghi phi, điều khiển trình duyệt |
| 54 | 02:28 | Mở web, đi tìm thông tin, ghi phi xl |
| 55 | 02:32 | Hay là vik-code python thì đó đều là những tuân các bạn |
| 56 | 02:35 | Thì bây giờ chúng ta có nảo rồi, chúng ta có tay chân rồi |
| 57 | 02:38 | Bây giờ phải có cái mình, để mà cái nảo nó giao tiếp với tay chân |
| 58 | 02:41 | và nó nói tay chân làm việc đúng không? |
| 59 | 02:42 | Thì cái mình đó, nó gọi là harness |
| 60 | 02:45 | hay nó một cách đơn giản hơn các bạn có thể nghĩ |
| 61 | 02:47 | Nó giống như là một cái bộ khung |
| 62 | 02:49 | để cái nảo nó có thể điều khiển và nó có thể chi cập được vào những cái túi mà nó cần |
| 63 | 02:52 | Và đối với là agent thì nó không phải là đi một chiều không |
| 64 | 02:55 | Nó không phải là một workflow theo gọi là linear |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 65 | 02:57 | Mà trong rất nhiều trường hợp các bạn sẽ thấy là agent nó thử ở nhiều cái thứ khác nhau |
| 66 | 03:00 | Được thì ok, ra kết quả còn không nó sẽ tự động nó sửa lại |
| 67 | 03:04 | Tự động nó cải tiến cái kết quả của nó |
| 68 | 03:06 | ở ngay trong một cái vòng lập đó mà các bạn không cần phải chát gì thêm luôn |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 69 | 03:09 | thì cái vòng lập này người ta hay gọi nó là Agent Loop |
| 70 | 03:11 | hay là Agent Trace |
| 71 | 03:12 | rồi, nãy giờ là chúng ta đã nói phần khái niệm rồi |
| 72 | 03:14 | bây giờ vào thẳng luôn phần demo |
| 73 | 03:16 | để các bạn coi thử và các bạn sẽ biết nó là gì ha |
| 74 | 03:18 | mấy cái này nếu mà các bạn mới nghe qua về mặt lý thuyết |
| 75 | 03:20 | thì nghe nó hơi bị khó hiểu và giật mình |
| 76 | 03:22 | nhưng mà giờ các bạn nhìn lên do dựng là các bạn sẽ biết liền |
| 77 | 03:24 | để các bạn dễ hình dung thì bây giờ mình demo bằng một cái app |
| 78 | 03:26 | mà rất nhiều bạn đang xài, đó là claw |
| 79 | 03:28 | Gemini tương tự, chat gbt cũng tương tự |
| 80 | 03:30 | Nhưng các bạn tại bình thường mình thấy xài, lo cho nên là mình để mua cho các bạn coi bằng claw thôi. |
| 81 | 03:33 | Rồi, bây giờ vào ha. |
| 82 | 03:34 | Ở đây mình đang có một cuộc hội thoại mới nãy. |
| 83 | 03:36 | Mình mới vừa học xong, sau đó mình làm cái video này. |
| 84 | 03:38 | Thì các bạn thấy là mình có một số câu hỏi. |
| 85 | 03:41 | Mình hỏi nó rất là đơn giản thôi. |
| 86 | 03:43 | Là giải thích cho mình về một cái khái niệm mà mình chưa biết. |
| 87 | 03:45 | Và lúc này nó đưa ra cho mình những cái biểu đồ khác nhau. |
| 88 | 03:48 | Sau mình nó giải thích về khái niệm. |
| 89 | 03:49 | Đây là một cái tình huống sử dụng về chết bót rất là truyền thống. |
| 90 | 03:52 | Chắc chắn là các bạn đã biết rồi. |
| 91 | 03:53 | Thế thì agent thì mình sai nó như thế nào? |
| 92 | 03:55 | Đây, cho các bạn coi 1 cái ví dụ |
| 93 | 03:57 | Đây, đây là 1 cái ví dụ ha |
| 94 | 03:58 | Thì các bạn thấy là cái câu lệnh mà mình nói là bạn hãy dùng extension của Chrome |
| 95 | 04:02 | Tại vì clone nó có extension mà truy cập vào cái đường dẫn này nè |
| 96 | 04:05 | Tôi lock in dùm bạn luôn rồi |
| 97 | 04:07 | Và bạn hãy khám phá những tính năng ở trong đây |
| 98 | 04:09 | Và đưa ra 1 cái đánh giá, 1 cái assessment |
| 99 | 04:11 | Để coi là cái nền tảng và cái công cụ này |
| 100 | 04:13 | Nó chạy như thế nào, nó có phù hợp hay không đó |
| 101 | 04:15 | Giỡ ra sao nó tốt, ra sao nó có ưu nhục điểm như cần cải thiện |
| 102 | 04:18 | Thì các bạn thấy là |
| 103 | 04:19 | một câu Chrome của mình ngắn gọn không cần phải có gì phức tạp hết |
| 104 | 04:23 | nhưng mà bản thân con claw bây giờ nó đã biết nó cần phải chạy ở Agent 1 |
| 105 | 04:27 | là nó làm những gì |
| 106 | 04:29 | thì ví dụ hà, ở đây mình bấm vào trong những cái danh sách |
| 107 | 04:32 | mà những cái việc mà nó đã làm |
| 108 | 04:34 | thì cái này chính là cái gọi là Agent Trace hay Agent Loop mà lúc nãy mình nói với các bạn |
| 109 | 04:37 | thì các bạn sẽ thấy là đầu tiên nó làm gì |
| 110 | 04:39 | nó load một skill lên |
| 111 | 04:40 | sau đó nó bắt đầu nó mở claw ở trong Chrome ra |
| 112 | 04:43 | sau đó nó mở cái trang web mà mình chỉ định |
| 113 | 04:45 | Xong rồi nó bắt đầu tạo thành những task, những yêu cầu công việc khác nhau |
| 114 | 04:49 | Xong nó chạy một số cái lệnh gì đó của nó để nó thao tác ở trong Chrome |
| 115 | 04:53 | Rồi kể cả, bây giờ bấm cho các bạn coi nè, Use Claw in Chrome |
| 116 | 04:57 | Tức là ở trong Chrome thì nó làm gì? |
| 117 | 04:58 | Nó sẽ click, nó sẽ đi chụp màn hình, xong rồi nó phân tích |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 118 | 05:01 | Thì tất cả những thứ này các bạn thấy nên mình đâu có yêu cầu đó |
| 119 | 05:04 | Nó tự biết là nó cần phải gọi những công cụ gì ra để nó hoàn thành công việc của mình |
| 120 | 05:08 | Và đây chính xác là agent đó |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 121 | 05:09 | Đẫu gì phức tạp các bạn thấy không? |
| 122 | 05:10 | Cái mô hình mà mình đây sử dụng ở đây là Claw Opus hay là Claw Sonet |
| 123 | 05:14 | là cái nảo, còn mấy cái công cụ như là mở, rôm, chụp ảnh màn hình, click chỗ này chỗ kia, nó chính là tuần. |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 124 | 05:20 | Vậy là các bạn đã xa agent rồi đó, như khi các bạn đã xa agent rồi mà các bạn cũng không để ý đúng không? |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 125 | 05:25 | Một cái rất tuyệt vời của agent ở thời điểm này đó là nó giúp các bạn tự động hóa được rất nhiều việc ha |
| 126 | 05:29 | và mình khuyến khích là các bạn thử coi cái việc nào mà các bạn hay làm mà mang tính lập đi lập lại |
| 127 | 05:34 | thì các bạn thử dụng agent áp dụng vào, mình nghĩ là các bạn sẽ thiết kiệm được khá nhiều thời gian. |
| 128 | 05:38 | Agent thì nó có 2 cách để các bạn sử dụng, một là bạn có thể chạy hết lên trên cloud luôn. |
| 129 | 05:42 | như con claw này thì đa số mọi thứ nó đều diễn ra trên cloud |
| 130 | 05:45 | trừ cái việc mà nó điều khiển trên việc của mình thôi |
| 131 | 05:48 | nhưng mà các bạn muốn chạy trực tiếp hết ở trên máy cũng được |
| 132 | 05:50 | chúng mình cũng sẽ nói tới |
| 133 | 05:51 | bây giờ mình có một cái ví dụ khác nha các bạn |
| 134 | 05:53 | mình có một cái outline video |
| 135 | 05:56 | mình tính làm là các bạn vacoder |
| 136 | 05:59 | thì nên biết những cái thông tin gì |
| 137 | 06:00 | thì mình có cái video đó rồi các bạn có thể xem lại |
| 138 | 06:02 | thì mình sẵn mình làm một cái outline của video rồi |
| 139 | 06:05 | mình muốn là có một cái can web hay là một cái thông tin gì đó |
| 140 | 06:09 | để mà nó viết lại cho nó đẹp đẻ |
| 141 | 06:11 | thì mình nhờ nó là viết lại cái này dùm mình |
| 142 | 06:14 | mà nó đâu chỉ có viết ra một cái đạn nội dung như là chết bót truyền thống các bạn không |
| 143 | 06:17 | ở đây nó biết là nó cần phải gọn cái công cụ tên là Clodox |
| 144 | 06:20 | và nó đưa cho mình thành một cái bài viết hoàn chỉnh, có phật mát các thứ |
| 145 | 06:24 | và nó gọi cái công cụ Clodox để lên |
| 146 | 06:26 | để mình có thể bắt đầu chỉnh sửa vào bên trong đình dạng các thứ nếu mình cần |
| 147 | 06:29 | hay, một cái bí dụ khác nè |
| 148 | 06:31 | hôm bữa mình test xong con ZenBook A16 của ASUS |
| 149 | 06:34 | sau khi mình test xong rồi |
| 150 | 06:36 | thì bây giờ mình phải nhập thông tin lên weblap láp |
| 151 | 06:38 | thì ngay xưa là mình phải nhập tay |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 152 | 06:39 | Nhưng bây giờ thì agent đã làm cho mình luôn và mình đã xài cái cách này là gần 1 năm nay |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 153 | 06:43 | Ngài các bạn thấy không? |
| 154 | 06:44 | Nhập thông tin của ZenBook A16 lên laptop.tact |
| 155 | 06:46 | là tại vì ở trên cái trình việc Chrome mình đã lo ím sản tất cả mọi thứ rồi |
| 156 | 06:50 | thì bây giờ nó sẽ mở Chrome ra, giống này |
| 157 | 06:52 | nó mở Chrome ra, xong nó tự nhập thông tin |
| 158 | 06:55 | và các bạn thấy là nó tự đi kiếm những thông tin của con máy này |
| 159 | 06:58 | cấu hình, màng hình, kích thước, trọng lượng |
| 160 | 07:00 | dung lượng bên các thứ, nó tự điền vào cho mình luôn |
| 161 | 07:03 | mình trả phải làm gì hết luôn các bạn |
| 162 | 07:04 | và có thể trong quá trình mà nó theo tác |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 163 | 07:07 | thì có thể là nó sẽ bị fail, nó sẽ gặp lỗi gì đó |
| 164 | 07:09 | nó tự biết, nó bỏ qua hoặc là nó sẽ khắc phục |
| 165 | 07:12 | để mà nó tiếp tục hoàn thành công việc của mình |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 166 | 07:14 | và cuối cùng thì |
| 167 | 07:15 | đây, để mình mọi người các bạn coi |
| 168 | 07:17 | khi mà nó nhập xong thông tin |
| 169 | 07:19 | thì cái thông tin của nó là như thế này |
| 170 | 07:21 | tiết kiệm được rất là nhiều thời gian cho mình |
| 171 | 07:24 | mà kể cả những o mà có combo box để mà chọn lựa các thứ |
| 172 | 07:26 | là nó đều làm được rất là tốt |
| 173 | 07:28 | và lúc này mình chỉ cần nhập thêm thông tin về thời gian test bin của mình |
| 174 | 07:31 | cũng như là những cái bài test gitbin đó là xong |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 175 | 07:33 | Cái đoạn này ngày xưa có thể mất của mình 5-10 phút để mình vừa sợp trong tên tổng hợp lại vào nhập |
| 176 | 07:37 | Bây giờ claw nó làm, mình đi làm chuyện khác |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 177 | 07:40 | Các bạn thấy là tính từ đồng hán của nó rất là cao |
| 178 | 07:42 | Nãy giờ cái mà mình cho các bạn coi thì mình sài từ một cái áp tên là claw |
| 179 | 07:46 | Và cái mô hình mà mình sử lý thì nó cũng nằm ở trên may, nó nằm ở trên hệ thống của claw |
| 180 | 07:50 | Nhưng mà sẽ có một số trường hợp mà các bạn bắt buộc phải sử lý dữ liệu ở ngay trên máy tính của mình |
| 181 | 07:55 | Hoặc chỉ đơn giản là các bạn nghe người ta nói nhiều về loco AI rồi |
| 182 | 07:58 | Bây giờ các bạn muốn nhịt thử |
| 183 | 07:59 | Chúc nếu mình có nói là khi nào thì nên xài cloud, khi nào thì nên xài loco thì đợi tới phần đấy, mình sẽ nói rõ ôn nhật điểm của thường cãi |
| 184 | 08:06 | Nhưng bây giờ mình coi ví dụ trước đã, cứ lên 3 example là đã nhất |
| 185 | 08:09 | Thì cái agent mà mình đang xãi trên máy mình là các bạn, tên là Hermes agent |
| 186 | 08:13 | Thì Hermes là một cái nền tảng mà các bạn có thể đau về và các bạn có thể cài đặt trực tiếp lên máy của mình luôn |
| 187 | 08:18 | Rất là dễ ha và nó cũng miễn phí |
| 188 | 08:20 | Thì đối với lại cái agent kick-tastician mà mình đang cho các bạn coi đây |
| 189 | 08:24 | Thì mình nói nó là bạn lên web Elton Data tấm tác các nguồn dữ liệu mà Elton có hỗ trợ |
| 190 | 08:29 | thì các bạn lúc này sẽ thấy là nó cũng gọi một loạt những tún nữa hông |
| 191 | 08:31 | thì nó gọi tún gì, nó tìm kiếm web, nó mở web |
| 192 | 08:35 | xong rồi nó tự dạy thêm một số CUL |
| 193 | 08:38 | tức là nó gọi cái file nào đó từ trên mạng xuống để nó đọc thông tin |
| 194 | 08:42 | và sau khi mà nó đọc hết tất cả những thông tin từ tún xong |
| 195 | 08:45 | nó tự động tổng hợp là kết quả cho mình mà mình không cần phải thao tác gì thêm |
| 196 | 08:48 | Một câu lệnh rất đơn giản |
| 197 | 08:50 | và với hôm xe chình mà mới cho các bạn coi |
| 198 | 08:52 | là kể cả cái phần tún lẫn cái phần model |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 199 | 08:55 | là mình đang chạy trực tiếp trên con Asus Pro Xv16 này |
| 200 | 08:58 | Tại vì con này thì nó thuộc cái dòng RTX PAP |
| 201 | 09:00 | cho nên là cái Khanan Series AI của nó khá là OK |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 202 | 09:02 | Đó, bây giờ quay trở lại với con Hermes Agen này |
| 203 | 09:04 | Thì như mình nói lúc nãy các bạn |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 204 | 09:05 | Tại vì mọi thứ là nó đều chạy local ở trên máy mình hết |
| 205 | 09:07 | cho nên là giữ liệu nó đâu bị rửa ra cloud luôn |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 206 | 09:09 | Nếu như mà các bạn có một số cái yêu cầu nào đó đặt thù |
| 207 | 09:12 | thì lúc này nó có thể đáp ứng được |
| 208 | 09:14 | Hoặc ví dụ ở đây mình kêu nó là |
| 209 | 09:16 | tìm phi quy định |
| 210 | 09:18 | Chúng nhạc để nó load cái giao diện lên |
| 211 | 09:20 | Mình kêu nó là trên desktop có mấy phi về quy định việc làm |
| 212 | 09:24 | tìm thử có phi nào viết về quy định nghĩ thai sản không |
| 213 | 09:27 | thì ở đây là trên desktop mình có cái folder này nè các bạn |
| 214 | 09:29 | thì mình giả lập |
| 215 | 09:30 | là một cái công ty họ ban hành những cái quy định trong những cái phai work và PDF |
| 216 | 09:33 | thì bây giờ mình nhờ con agent local nó tự đi, nó tìm kiếm cho mình |
| 217 | 09:36 | thì lúc này con hôm x agent nó tự biết là nó cần phải đi kiếm cái file mà mình muốn |
| 218 | 09:40 | thì mình nói là ở trên desktop thì nó vô desktop nó kiếm |
| 219 | 09:42 | xong rồi nó bắt đầu nó scan cái file đó coi là nó có thông tin gì |
| 220 | 09:46 | xong rồi nó mở file ra |
| 221 | 09:47 | các bạn thấy không? nó tự mở file |
| 222 | 09:49 | tự đi vào những cái đường dẫn đó |
| 223 | 09:51 | xong rồi mở file xong nó bắt đầu nó đọc |
| 224 | 09:53 | và nó cuối cùng nó đưa lại được cái thông tin |
| 225 | 09:56 | liên quan tới việc nghĩ thai sản |
| 226 | 09:57 | Một tình huống dưới dụng mình nghĩ là rất là dễ để hình dung |
| 227 | 10:00 | cái đề cloud làm được không? |
| 228 | 10:01 | được |
| 229 | 10:01 | nhưng mà local thì nó vẫn sẽ có một số giá trị nhất định |
| 230 | 10:03 | Một cái điểm thú vị của Hermes Agent |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 231 | 10:05 | đó là các bạn không chỉ sài được từ máy tính đâu |
| 232 | 10:07 | mà các bạn có thể sài được từ liện thoại các bạn nữa |
| 233 | 10:09 | ví dụ mình có thể nhắn cho nó từ Telegram |
| 234 | 10:12 | mình mở một cái cử sứu chát mà mình setup với Hermes thôi |
| 235 | 10:14 | cái này trên giao diện của Hermes các bạn có thể làm được |
| 236 | 10:16 | sau khi mà các bạn đã kết nối Telegram bot vào xong |
| 237 | 10:18 | hoặc nếu mà các bạn không thích các bạn sài app khác cũng được |
| 238 | 10:20 | lag cũng được |
| 239 | 10:21 | mình thấy là Facebook Messenger cũng có và rất nhiều áp chát khác cũng được hỗ trợ |
| 240 | 10:24 | thì nó giống như là một cái cổng như thế đó |
| 241 | 10:26 | bây giờ thay vì bạn phải ngồi bạn gõ trực tiếp trên máy tính của mình |
| 242 | 10:29 | thì khi mà các bạn ra đường các bạn vẫn có thể nhắn tin được với agent của mình |
| 243 | 10:31 | có thể là nhiều khi các bạn đang ở xa |
| 244 | 10:33 | nhưng mà các bạn cần kiếm một cái thông tin là đó của phai đang làm trên desktop |
| 245 | 10:36 | hay các bạn nhờ nó vào trình duyệt tìm kiếm thông tin và tổng hợp cho bạn |
| 246 | 10:38 | thì lúc đó là agent nó hoàn toàn có thể làm được tự xa luôn ha |
| 247 | 10:42 | và đó cũng là một trong những giá trị rất là hay của agent hiện nay |
| 248 | 10:44 | cả những agent trên cloud, lẫn agent local |
| 249 | 10:46 | bây giờ đều hỗ trợ thì cái kiểu remote control như thế này nha các bạn |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 250 | 10:49 | và đối với lại Hermes mà mình đang chạy cho các bạn coi đây á |
| 251 | 10:52 | thì các bạn thấy là mình đang sử dụng cái model mà nó chạy trực tiếp trên máy luôn |
| 252 | 10:55 | nó tên là QN3.8 27 tỷ tham số |
| 253 | 10:57 | và khi mà nó chạy các bạn thấy, ví dụ ở đây mình coi quay lại cái lúc nó chạy nè |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 254 | 11:00 | thì các bạn thấy cái phần GPU của Nvidia nó vọt lên |
| 255 | 11:03 | VRAM nó cũng tăng lên tại vì nó lốt 1 cái model chắc gần 20GB, 11GB vào trong VRAM mà |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 256 | 11:08 | rồi lúc mà nó xử lý thì các bạn thấy là |
| 257 | 11:10 | hoạt các hứa nó cũng sẽ quay lên rồi đó nhưng mà |
| 258 | 11:12 | Bởi vì các bạn có cái máy mạnh để cho nó chạy thôi đúng không? |
| 259 | 11:15 | Ngoài Hermes ra thì một số công cụ khác mà các bạn có thể dùng |
| 260 | 11:18 | nó cũng có tính ăn tương đương |
| 261 | 11:19 | Một cái rất dễ sài luôn, mình muốn giới thiệu với các bạn tên là Bionic |
| 262 | 11:23 | Đây là một cái ứng dụng của LM Studio |
| 263 | 11:26 | và các bạn cũng có thể dùng được nó cả với Cloud AI |
| 264 | 11:29 | lẫn các model mà các bạn tự host cũng được hết |
| 265 | 11:31 | Thì ưu điểm của Bionic đó là giao diện của nó rất dễ sài luôn nha các bạn |
| 266 | 11:34 | Đây, nó chạy lên rồi nè |
| 267 | 11:36 | Các bạn thấy là mình cũng làm cái task giống vậy đó |
| 268 | 11:38 | Mình cũng nói với nó, đây là những cái tài liệu mình đang có |
| 269 | 11:41 | rồi tìm coi có quy định gì mình nghĩ thay sản hay không |
| 270 | 11:43 | mà cái châu chuyện nó dễ xài lắm |
| 271 | 11:44 | các bạn vô, các bạn chọn cái model mà các bạn thích |
| 272 | 11:46 | xong mà các bạn đau lốt |
| 273 | 11:47 | rồi các bạn bắt đầu hỏi thôi |
| 274 | 11:48 | so với lại Hommage thì nó ít tính ăn hơn |
| 275 | 11:50 | hiện tại thì mình cũng chưa thấy có cái tính ăn điều khiển từ xa |
| 276 | 11:52 | mà từ những cái app chát khác |
| 277 | 11:53 | nếu muốn thì các bạn phải xảy app Bionic trên điện thoại cơ |
| 278 | 11:56 | nhưng mà cơ bản thì mình thấy là nếu mà các bạn mới bắt đầu xài |
| 279 | 11:59 | thì xảy Bionic đi |
| 280 | 12:00 | tại vì nó đơn giản hơn |
| 281 | 12:01 | khi mà các bạn bắt đầu đã quen và nắm được khái điểm Agent là gì rồi |
| 282 | 12:04 | và các bạn có những việc nó phức tạp hơn |
| 283 | 12:06 | thì khi đó các bạn cài thêm Hermes |
| 284 | 12:08 | hoặc là nếu các bạn thích các bạn có thể sẽ open claw cũng được |
| 285 | 12:10 | open claw thì nó cũng là một sản phẩm kiểu kiểu như là Hermes |
| 286 | 12:13 | nhưng mà nó đi theo một hướng phát triển sản phẩm khác thôi |
| 287 | 12:15 | nhưng mà về cơ bản thì nó cũng là agent |
| 288 | 12:17 | trực tiếp trên mấy tính của mình |
| 289 | 12:18 | và nãy giờ các bạn thấy ví dụ như |
| 290 | 12:20 | Bionic này hay là Hermes |
| 291 | 12:22 | thì khi mà mình cấu hình những cái nảo |
| 292 | 12:24 | mô đồ AI |
| 293 | 12:26 | thì các bạn có thể cho một là mô đồ trực tiếp trên máy |
| 294 | 12:28 | nhưng trong trường hợp mà máy không đủ cấu hình |
| 295 | 12:30 | hoặc các bạn không muốn chạy ở trên máy các bạn |
| 296 | 12:32 | được không sao |
| 297 | 12:33 | các bạn hoàn toàn có thể sử dụng những mùa hình trên cloud |
| 298 | 12:36 | lúc đó các bạn có thể gọi những dịch vụ cloud |
| 299 | 12:38 | không chỉ là Gemini, Clown, DeepSync, Quen |
| 300 | 12:41 | bất cứ dịch vụ nào có hỗ trợ mở API của AI ra |
| 301 | 12:45 | là các bạn có thể dùng được |
| 302 | 12:46 | nãy giờ các bạn đã coi ví dụ rồi |
| 303 | 12:48 | các bạn thấy được cách agent nó chạy rồi |
| 304 | 12:50 | kể cả dịch vụ phổ biến như Clown này kia cho tới Hermes |
| 305 | 12:54 | bây giờ thì khi nào xài Cloud AI và Local AI |
| 306 | 12:57 | uống nhật điểm từng cá là gì? |
| 307 | 12:59 | Mình nói được Cloud AI trước |
| 308 | 13:00 | nếu như bạn là người dùng cá nhân |
| 309 | 13:02 | hoặc là các bạn là doanh nghiệp |
| 310 | 13:04 | nhưng mà các bạn có những nhu cầu nó đã cụ thể hóa rồi |
| 311 | 13:06 | và các bạn không vướng những thứ liên quan tới lục |
| 312 | 13:08 | cái lá chút nữa lục cầu AI mình nói sau |
| 313 | 13:10 | thì các bạn cứ sạch cloud là được |
| 314 | 13:11 | Tại vì khi mà các bạn sạch |
| 315 | 13:13 | những model như là cloud hoa chết GBT này kia thì |
| 316 | 13:15 | ít nhất là ở thời điểm hiện tại |
| 317 | 13:16 | chi phí nó đang rất rẽ |
| 318 | 13:17 | mà model thì lại rất tốt |
| 319 | 13:18 | ví dụ hả? |
| 320 | 13:19 | Bây giờ các bạn sạch cloud sonet |
| 321 | 13:20 | hay các bạn sạch mấy con GBT son |
| 322 | 13:22 | hay là quen 3.8 mà là cái phiên bản |
| 323 | 13:25 | mà quen họ tự host, Alibaba họ tự host |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 324 | 13:28 | thì khả năng cao là nó sẽ tốt hơn |
| 325 | 13:30 | sau với mô đồ mà các bạn tự hốt trên máy với các bạn |
| 326 | 13:32 | Tại vì cái mô đồ mà bạn hốt trên máy thường là nó đã phải được nén lại rồi |
| 327 | 13:35 | Nên hồi là one-tice tại đồ, nó không phải là một mô đồ phun như là cái gốc nữa |
| 328 | 13:39 | Và để mà các bạn hốt được cái mô đồ gốc đó thì máy tính xác tay bình thường là không nổ nha các bạn |
| 329 | 13:43 | Các bạn nhiều khi cần phải có nguyên một data center để phục vụ cho cái việc đó |
| 330 | 13:47 | Thì cho nên là cái sức mạnh, sử lý, cái năng lực của nó tốt hơn nhiều |
| 331 | 13:50 | là chuyện hoàn toàn có thể hiểu được |
| 332 | 13:51 | Mà dưa kể là các công ty AI bây giờ cơ bản là họ đang muốn có người dùng |
| 333 | 13:54 | Họ đang muốn thuyết phục người ta đổi qua sử dụng AI so với cách truyền thống |
| 334 | 13:59 | Cho nên là giá cơ bản hiện nay vẫn đang rất rẻ |
| 335 | 14:01 | Các bạn thấy là mấy công ty AI hiện nay cơ bản thôi đang chấp nhận lỗ đó |
| 336 | 14:03 | Nhưng mà rẻ thì mình sai thôi các bạn |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 337 | 14:05 | Và đó là lý do tại sao mình nói là nếu bạn là người dùng cái nhân |
| 338 | 14:08 | Không cần lý tới lột cơ AI luôn |
| 339 | 14:10 | Hoặc là bạn có nhu cầu cụ thể nào thì mới cần thôi |
| 340 | 14:12 | Còn không thì cứ lo JetGBT này kia |
| 341 | 14:15 | Kể cả ha, các bạn thích Hermes đúng không? |
| 342 | 14:17 | Bạn cứ sai Hermes |
| 343 | 14:18 | Nhưng mà phần nảo bạn đâu cần nhất thiết là phải host trên máy của mình |
| 344 | 14:21 | Bạn mốc API từ Gemini, Clor, JetDBT vào, rối, belasong |
| 345 | 14:26 | Nhưng mà lưu ý nha, một số dịch vụ sẽ không cho phép các bạn đăng nhập bằng cái gói subscription |
| 346 | 14:30 | Cháu bạn sẽ phải trả tiền API riêng |
| 347 | 14:32 | Và trả tiền subscription riêng, hai thứ đó là gần như đa số dịch vụ sẽ riêng nhau |
| 348 | 14:36 | Đó, thế còn nhực điểm của CloudAI là gì? |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 349 | 14:39 | Một số người hay nói là mất mạng các bạn vẫn dạy được LocalAI |
| 350 | 14:42 | Nhưng mà thời này dễ gì mất mạng các bạn nhất là khi các bạn ở Việt Nam |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 351 | 14:45 | Cái mà mình nghĩ là nhực điểm lớn hơn đó là các bạn sẽ phụ thuộc vào cái dịch vụ đó mà các bạn đang dùng |
| 352 | 14:50 | nhưng mà lại một lần nữa bạn là người dùng cái nhân thì phụ thuộc có sao đâu |
| 353 | 14:53 | mai mốt lẫn nó sập thì cùng lắm mà mình đổi một dịch phụ khác thôi |
| 354 | 14:55 | Rồi có những thứ liên quan tới huyền niên tư |
| 355 | 14:57 | tại vì cơ bản là dữ liệu của bạn nó bị submit lên trên những cái dịch phụ clown |
| 356 | 15:00 | mà thậm chí là clown nước ngoài nữa |
| 357 | 15:01 | nhưng mà người dùng cái nhân thì chứ chắc là các bạn quan tâm |
| 358 | 15:03 | thì những cái chỗ mà nó là nhược điểm về mặt bản chất của clown AI |
| 359 | 15:06 | thì nó lại trở thành ưu điểm của local AI |
| 360 | 15:09 | Ở ví dụ ha bữa giờ mình có cho các bạn coi là mình có mua 1 cái máy |
| 361 | 15:12 | sau đó mình tự host khác thứ |
| 362 | 15:13 | hay là như chính những series RTX Park hay con Asus Rack P16 này |
| 363 | 15:17 | thì nó là những cái máy được sinh ra để chạy local AI |
| 364 | 15:19 | thì cái ưu điểm nó là gì? |
| 365 | 15:20 | Thứ nhất là bạn tự kiểm soát là phần cứng |
| 366 | 15:22 | bạn không có 1 cái limit nào về số lực sử dụng |
| 367 | 15:25 | bạn không bị giới hạn về thời gian |
| 368 | 15:27 | bạn đương nhiên là bạn phải trả tiền cho cái máy rồi |
| 369 | 15:29 | nhưng mà bạn sẽ không có cái tiền mà bạn bị bill mỗi tháng |
| 370 | 15:31 | nếu như mà các bạn chạy local AI trực tiếp trên máy |
| 371 | 15:34 | thì về mặt cơ bản là chi phí bạn sẽ dễ kiểm soát hơn |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 372 | 15:36 | chưa chắc tiết kiểm hơn nha |
| 373 | 15:37 | mình khá chắc là ở thời điểm này khi mà các bạn đi mua những cái máy |
| 374 | 15:40 | Để chạy Logo AI thì nó sẽ mắc hơn so với các bạn sử dụng API khá là nhiều |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 375 | 15:44 | Một cái ô điểm nữa là đặc biệt là với những công cụ liên quan đến media |
| 376 | 15:47 | Chị các bạn tạo hình tựa video thì các bạn sẽ không có bị vướng những cái giới hạn |
| 377 | 15:50 | Hoặc là các bạn sẽ không bị vướng về phần chi phí |
| 378 | 15:52 | Tại vì giá của mấy cái model chạy video hay là hình ảnh các thứ thì ok |
| 379 | 15:57 | Đúng là bây giờ nó đang mắc thiệt |
| 380 | 15:58 | Nhưng mà với những cái model mà chủ yếu hoạt động với chữ |
| 381 | 16:01 | Hay là nhận xét về hình ảnh gì đó |
| 382 | 16:03 | Thì không lãng kể đâu các bạn |
| 383 | 16:04 | Một cái quan trọng hơn, mình nghĩ là Logo AI thì nó sẽ hủy ích hơn cho đối tượng khách hàng là doanh nghiệp |
| 384 | 16:08 | nhất là doanh nghiệp vừa và nhỏ, doanh nghiệp lớn cũng được nữa |
| 385 | 16:10 | Tại vì thứ nhất là các bạn sẽ kiểm sát được phần cứng của bạn |
| 386 | 16:13 | và bạn có một cái cục đầu tư bang đầu đó và cái phần vận hành mỗi tháng nữa |
| 387 | 16:17 | nhưng mà bạn có một cái trí phí và bạn kiểm sát được và bạn giữ đáng được |
| 388 | 16:20 | thì đó là một cái yếu tố rất là quan trọng |
| 389 | 16:22 | Tại vì mình có nói chuyện với nhiều khách hàng của mình |
| 390 | 16:23 | những khách hàng mà họ đang tử hốt |
| 391 | 16:25 | thì đa số đều cành sên những thứ đó |
| 392 | 16:27 | và thứ 2 là họ không muốn dữ liệu của mình được đưa lên trên cloud AI |
| 393 | 16:32 | tại vì những dữ liệu đó, nó không chỉ là dân thu này kia các bạn |
| 394 | 16:35 | mà đôi khi nó còn là dữ liệu về khách hàng, nó còn là thông tin khách hàng cái kiểu nữa |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 395 | 16:39 | thì đúng nghĩa là theo luật Việt Nam mình nha, là không được submit lên mấy API nước ngoài đó |
| 396 | 16:43 | thì bây giờ chúng ta đã có những quy định, những nghiệp định đó rồi |
| 397 | 16:46 | thì bắt bột sẽ phải tổn thụ theo |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 398 | 16:47 | thì cái chi phí mà các bạn đầu tư cho những hệ thống JAI logo |
| 399 | 16:50 | đôi khi nó rẻ hơn sau với thời gian và chi phí bạn phải đi dễ trình |
| 400 | 16:53 | hay là khách phục vấn đề |
| 401 | 16:54 | và đương nhiên, nhược điểm của logo AI thì mình đã nói rồi |
| 402 | 16:57 | Hose chắc chắn không thể mạnh, không thể thông minh, không thể chạy nhanh như những mô đồ tương đương |
| 403 | 17:01 | mà nó đang hose ở trên cloud |
| 404 | 17:02 | Mà mô đồ mà đã hose ở trên mấy loco rồi thì chắc chắn là không thể so được luôn |
| 405 | 17:06 | Ví dụ các bạn thấy bí dật lo opus không? |
| 406 | 17:08 | Mình sẽ loco AI khá là nhiều cho các hệ thống |

### Bất ngờ

| # | Mốc | Lời |
|---|---|---|
| 407 | 17:10 | Nhưng mà riêng với vietcode mình vẫn tin vật lo opus nhất |

### Giải thích

| # | Mốc | Lời |
|---|---|---|
| 408 | 17:13 | Và những cái máy dạng như con ProArt P16 này các bạn |
| 409 | 17:16 | Thì ban đầu NVIDIA họ xin ra những cái rộng laptop này |
| 410 | 17:19 | là để lập trình viên người ta làm những việc VI |
| 411 | 17:22 | thì người ta có thể test trước ở trên con máy này |
| 412 | 17:24 | sau đó khi mà người ta diploay lên các hệ thống lớn hơn thì nó sẽ chạy bằng những mô đồ |
| 413 | 17:28 | bựa trên hệ thống chạy GPU của Nvidia |
| 414 | 17:31 | nhưng mà |
| 415 | 17:32 | khi mà agent nó phát triển ở cái mức này rồi và những mô đồ |
| 416 | 17:35 | đặc biệt là những mô đồ OpenWay như Quen hay GMA4 các bạn |
| 417 | 17:38 | bây giờ nó tốt quá |
| 418 | 17:40 | cho nên việc mà các bạn sử dụng agent trực tiếp trên máy nó dần dần khả thi hơn |
| 419 | 17:43 | chỉ có mỗi cái là bây giờ máy chế máy này giá nó cao thôi ha |

### Kết

| # | Mốc | Lời |
|---|---|---|
| 420 | 17:46 | rồi đó là những cái ương dược điểm của việc chạy loco AI và cloud AI |
| 421 | 17:49 | nhắc lại lần nữa ha |
| 422 | 17:50 | nếu mà các bạn là người dùng cá nhân cứ sạc cloud thôi |
| 423 | 17:52 | hoặc là các bạn có thể chạy cái phần tún ở trực tiếp trên máy của mình |
| 424 | 17:56 | nhưng mà model thì cứ sạch lao cho mình |
| 425 | 17:58 | Còn danh nghiệp nó sẽ là một câu chuyện khác |
| 426 | 17:59 | Mình sẽ có một cái video riêng mình nói về danh nghiệp sau |

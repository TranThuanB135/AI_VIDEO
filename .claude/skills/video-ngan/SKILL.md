---
name: video-ngan
description: Dựng video ngắn 10-140 giây khổ dọc 9:16 cho Facebook Reels bằng ảnh thật có giấy phép kết hợp hoạt hình và chữ HTML (doc/reel.js), giọng 11max "Cừu Ngộ Đạo", phụ đề nung sẵn trong vùng an toàn, rồi giao vào output/<chu-de>-<yyyymmdd> kèm title.txt. Chỉ làm đề tài giải thích công nghệ và công nghệ tương lai. Dùng khi chủ dự án yêu cầu làm reel, video ngắn, video 20-45 giây, video giới thiệu kênh, hoặc khi sửa một video ngắn đã dựng bằng bộ doc ở chế độ kind='short'.
---

# Làm video ngắn cho Reels

Cùng engine với phim tài liệu (`doc/`) nhưng chạy ở **chế độ `kind='short'`**.
Đọc `doc/README.md` mục "Video ngắn" trước khi gõ lệnh.
Mẫu mới nhất (16/12/2026, đạt `check.py` đủ 58 mục, hình thật, không vẽ): **`ai-agent-reel/`**. Dạng tin sự kiện dài:
`meta-microsoft-sap-v5-reel/` (119 giây, hình thật là ảnh chụp trang trạng thái; làm với 4 mục `check.py` được miễn theo
chủ duyệt, xem `references/de-xuat-tin-su-kien.md`).
Mẫu cũ để chép cách mở đầu: **`bill-gia-reel/`** (reel đầu tiên theo luật **3 giây đầu** 13/12/2026: giây 0 là tay người thật,
3 hình trong 3 giây đầu, 18 hình khác nhau, 0 ảnh tĩnh, mọi hình khai trong `tai-nguyen.json`).
`an-danh-reel/` bản 2 vẫn đúng luật số hình nhưng **trượt luật 3 giây đầu** (giây 0 là giao diện vẽ, không có người):
chép cách cắt hình, đừng chép cách mở đầu. Các reel cũ (`may-bay-reel/` bản 4, `photo-reel/`, `charge-reel/`...)
dựng trước luật số hình nên `check.py` báo HỎNG phần "LUẬT VIDEO NGẮN"; chỉ chép cách viết lời, đừng chép
cách cắt hình.

## Trước hết: đề tài có đáng làm không

Đề tài phải trả lời được **ít nhất một** trong ba câu, ghi vào `conf(topic_why={...})`:

- `sai` — người xem **đang làm sai** gì với máy của họ?
- `tin` — **tuần này** tin tức có nhắc tới chuyện này không? (ghi tin nào, ngày nào vào `research.md`)
- `vn` — nó có **đang xảy ra ở Việt Nam** không?

Không câu nào trả lời được thì **không làm**, kể cả khi dữ kiện đã có sẵn trong `research.md` của phim dài.
Phim dài kể lịch sử; reel phải chạm vào thứ người đang lướt đang lo. `check.py` và `run.py` chặn khi thiếu.

## Chủ chốt 17/12/2026: chọn đề tài theo hình (hướng duy nhất, thay mọi câu cũ nói ngược lại)

Chủ chốt: chỉ còn một hướng làm nội dung. **Hình đi trước, lời đọc đi sau.**

1. **Lập kế hoạch hình trước khi viết lời.** Ghi vào `tai-nguyen.json` mục `"cau"`: mỗi câu định nói một dòng
   `{"y": "ý của câu", "hinh": ["khoa1", "khoa2"]}`, và khai mọi khóa trong `"muc"`. Chạy
   `python tai_nguyen.py ../<ten> --du-hinh`. Kết luận **ĐỦ HÌNH** mới viết `script.py`. **THIẾU HÌNH thì đổi đề tài**,
   không lấp chỗ trống bằng clip kho chung chung. Luật kiểm (`doc/nguon_hinh.py`, `check.py` và `run.py` chặn):
   mỗi câu có ít nhất một hình chính; câu nêu dữ kiện (không phải `"k": true`) có ít nhất một hình làm bằng chứng
   (ảnh thật hoặc hình vẽ bằng code); hình đầu của câu 1 không phải clip kho; ít nhất 15 hình khác nhau (nên 18);
   clip kho tối đa 1/3 số hình và 1/3 thời lượng.
2. **Ba nguồn hình miễn phí làm hình chính:**
   - **Ảnh/clip thật trên Wikimedia Commons** (`"nguon": "commons"`, `"file": "File:..."` chỉ đúng tệp đã mở xem).
     Chỉ CC0 hoặc phạm vi công cộng (video không ghi tên tác giả nên vẫn cấm CC BY, BY-SA). `--du-hinh` mở từng tệp
     kiểm giấy phép, cỡ ảnh; giấy phép và tác giả tự ghi vào `assets/credits.json`.
   - **Hình vẽ bằng code** (`"nguon": "code"`, `"ve"` là một trong `so-do`, `chu-chay`, `mo-phong`, `bieu-do`, `"canh"` là
     cảnh trong `doc/canh/`, `"tham_so"` tùy cảnh). Cảnh dùng chung ở `doc/canh/code_chung.py`: `so_do_buoc`, `chu_chay`,
     `bieu_do_cot`, `song_lan`. Kiểu như `robot-tay-reel`. Không vẽ người, không vẽ lại giao diện thật như ảnh chụp.
     Thay luật cấm `own=True` và cấm `mockup.py` ngày 16/12.
   - **Ảnh chủ tạo bằng app Gemini miễn phí** (`"nguon": "gemini"`, `"prompt"`, `"minh_hoa"`). Chạy
     `python tai_nguyen.py ../<ten> --gemini` để in câu lệnh và chỗ lưu (`assets/gemini/<khoa>.png`). Chỉ để **minh họa**
     (cảnh tái hiện, không khí), **không làm bằng chứng** cho sản phẩm, logo hay sự kiện thật; câu chỉ có ảnh AI
     phải là câu `"k": true`. Reel có ảnh Gemini thì **BẬT nhãn AI của Meta khi đăng** (`run.py` ghi vào `info.txt`).
     Ảnh AI nên dưới 1/3 thời lượng.
3. **Clip kho Pixabay/Pexels** (`"nguon": ["pixabay"]`) chỉ làm **phụ** khi khớp đúng nội dung câu, không mở đầu reel,
   không đứng một mình cho cả câu.
4. **Giây 0 có tay hoặc mặt người** không còn bắt buộc (nay là LƯU Ý): mở bằng chính vật hoặc hiện tượng của câu 1.
5. Ảnh tĩnh mỗi ảnh vẫn ≤ 1,5 giây, luôn có zoom/lia; tổng ảnh tĩnh nay tới **1/2** phim (trước 1/4).

Các reel làm trước 17/12/2026 không có `"cau"` nên `check.py` báo HỎNG phần "HÌNH: CHỌN ĐỀ TÀI THEO HÌNH"; chỉ chép
cách viết lời. Mẫu `tai-nguyen.json` mới: `doc/mau-tai-nguyen.json`.

## Chủ chốt 16/12/2026: hình thật của chính đề tài, không vẽ, không ghi nguồn lên video (đã sửa bởi khối 17/12/2026 ở trên)

Chủ xem reel iPhone gập và chê: không có chút chất lượng, hình toàn tự dựng, **không có chiếc màn hình gập
nào trong đó**, còn chữ dẫn nguồn hiện trong video. Ba luật sau **thay** mọi câu cũ ở dưới nói ngược lại
(luật một phần ba hình tự làm, cảnh `mk_*` vẽ lại, nhãn "hình minh họa"):

1. **Hình chính là ảnh hoặc clip thật của ĐÚNG sản phẩm hoặc sự kiện đang nói tới** (ảnh báo chí chính thức
   của hãng, ảnh Commons). Clip kho chung chung (Pixabay, Pexels) chỉ làm **phụ**, không thay hình của chính
   đề tài. Không dùng cảnh vẽ hoạt hình hay màn hình vẽ lại. (Từ 17/12/2026 được dùng hình vẽ bằng code loại sơ đồ,
   chữ chạy, mô phỏng, biểu đồ, xem khối 17/12.)
2. **Đề tài nào không tìm được hình thật của chính nó thì không làm.** Trước khi viết kịch bản, tìm ảnh/clip
   của đúng thứ đó (ví dụ iPhone gập thì phải có hình chiếc máy gập, không thay bằng laptop hay tờ giấy).
   Ghi vào `research.md` mục "Hình thật": đã tìm được những hình nào, ở đâu, giấy phép gì. Không tìm đủ thì bỏ đề tài.
3. **Không ghi nguồn trên video và không ghi nguồn trong `title.txt`** (chủ xác nhận 16/12/2026: các nguồn đã
   được phép dùng). `reel.js` không còn vẽ dòng ghi tên ảnh/clip. Vẫn giữ `assets/credits.json` và `research.md`
   trong thư mục chủ đề làm hồ sơ nội bộ, không hiện ra ngoài. Vì video không ghi tên tác giả, **không dùng ảnh
   có giấy phép bắt buộc ghi tên (CC BY, BY-SA)**: `check.py` báo HỎNG. Dùng CC0, phạm vi công cộng, giấy phép
   Pixabay/Pexels, hoặc ảnh báo chí đã có phép (ghi rõ trong `credits.json`).

### Chủ chốt 16/12/2026 (bổ sung): đúng sự kiện, một mạch, mỗi câu có nguồn chính

Rút ra từ các reel AI Agent, Microsoft + Meta và Siri làm ngày 16/12.

4. **Không dùng hình của sự kiện khác để minh họa sự kiện này.** Ví dụ đã gặp: ảnh thẻ lên máy bay viết tay của
   vụ CrowdStrike 7/2024 cho vụ Azure 12/2026; ảnh "Facebook down" 2021 cho vụ 14/12/2026. Hình không phải của
   đúng sự kiện chỉ được làm phụ khi là tư liệu chung (phòng máy chủ, sân bay), lời đọc **không nói** như thể
   đang thấy sự kiện, và `research.md` ghi rõ "chung, không phải ảnh sự cố". Hình do AI sinh ra chỉ được dùng theo khối
   17/12/2026 (ảnh Gemini chủ tạo, chỉ minh họa, bật nhãn AI).
5. **Nghiên cứu nhiều nguồn, đi sâu, kể MỘT mạch rõ ràng.** Một reel một chuyện, giải thích cụ thể từng bước: cái gì
   hỏng, vì sao lan ra, hậu quả bằng số (bao nhiêu máy, bao nhiêu chuyến, bao lâu). Tránh chữ chung chung
   ("sự cố lớn", "ảnh hưởng nghiêm trọng", "gây sốc"), tránh nhồi nhiều sự kiện vào một video. Hai việc xảy ra
   cùng ngày không tự động thành một reel: cần một sợi nối thật sự, nếu không thì tách hai reel.
6. **Tiêu đề phải tự nhiên** như người Việt nói, có chủ thể cụ thể, đúng sự thật trong `research.md`, không hỏi,
   không giật gân sai (xem mục "Tiêu đề" bên dưới).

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
- **Nhãn AI:** reel có ảnh Gemini thì **bật nhãn AI** khi đăng (chốt 17/12/2026, `info.txt` ghi rõ). Reel không có ảnh AI
  thì không bật.

## 1. Đề tài, nghiên cứu và chiều sâu (chủ chốt 15/12/2026)

Chủ đánh giá lô 15/12 quá kém: lệch kênh công nghệ, chú thích trượt điểm chất lượng Facebook,
nội dung không có chiều sâu và không có hồn. Số liệu kiểm chứng ở
`/mnt/project-files/nghien-cuu/kiem-chung-huong-noi-dung-2026-12-15.md`.

**Đề tài: chỉ giải thích công nghệ và công nghệ tương lai** (AI, chip, robot, vũ trụ, năng lượng,
cơ chế bên trong món đồ người xem đang cầm). **Không làm cảnh báo lừa đảo, hacker, mẹo bảo mật chung**:
đề tài cũ, không còn viral. Ở Việt Nam tháng 11–12/2026, video công nghệ tương lai có trung vị
238 nghìn lượt xem, giải thích công nghệ 185 nghìn, cảnh báo lừa đảo 34 nghìn (kênh nhỏ 0–3,5 nghìn).
Trên chính trang Dealy, reel giải thích có thí nghiệm (giọt nước, 1.273 lượt) gấp 3–5 lần mọi reel khác.
Tin luật, đồ gia dụng, lịch sử vụn vặt cũng là lệch kênh.

**Nghiên cứu viral từ nhiều nguồn trước khi viết**, không chỉ Facebook: YouTube và Shorts (Việt và quốc tế),
TikTok, Facebook Reels, báo công nghệ trong nước và ngoài nước (MIT Technology Review, TechCrunch...).
Ghi vào `research.md`: chuyện công nghệ nào đang được nói tới trong 14 ngày, video nào đang lên và vì sao,
kèm URL và ngày đọc. Nguồn nào không đọc được (chặn đăng nhập, không hiện lượt xem) thì ghi rõ.

**Có chiều sâu và có hồn** là điều kiện, không phải điểm cộng. Video mạnh đều có:

1. Câu mở là câu hỏi hoặc cú sốc dính tới người xem hoặc tới Việt Nam.
2. Một người cụ thể hoặc góc Việt Nam (người Việt trong ngành, Việt Nam đứng đâu).
3. Giải thích **vì sao** và **chạy thế nào**, không liệt kê mẹo hay mốc.
4. Một cú lật ở giữa ("tuyệt vời, nhưng...") mà người xem không đoán trước.
5. Vật thật hoặc thí nghiệm người xem tự thử được.
6. Kết bằng điều đó đổi gì trong đời người xem.

**Điều phối theo người xem**: chọn dạng (reel giải thích, thí nghiệm, chuyện công nghệ tương lai),
độ dài và giờ đăng theo số liệu Business Suite của trang. Chỉ 20–42% lượt xem qua được giây 3,
nên 3 giây đầu là chỗ phải làm kỹ nhất. Bài ảnh và tin gần như không ai thấy; reel là nơi có người xem.

## 2. Luật không được phá

1. **Không bịa.** Mọi con số phải có nguồn công khai, ghi vào `research.md` kèm URL.
   Video ngắn không có chỗ giải thích, nên dễ nói quá. Không chắc thì **bỏ**.
   Dữ kiện có sẵn trong `research.md` của phim dài được dùng lại (ghi rõ lấy từ đâu, và phải đạt mức **T** của luật 11),
   nhưng chỉ khi đề tài đã qua phần "Trước hết" ở trên — đừng chọn đề tài vì dữ kiện có sẵn.
2. **Kiểm lại cả dữ kiện cũ trước khi dùng.** Câu văn gọn lại thì dễ sai.
3. **Hình chính theo khối "Chủ chốt 17/12/2026"**: ảnh/clip thật trên Commons, hình vẽ bằng code (sơ đồ, chữ chạy,
   mô phỏng, biểu đồ), ảnh Gemini chỉ để minh họa. Clip kho chỉ phụ. Không vẽ hoạt hình, không vẽ lại giao diện thật.
   **Không bao giờ nhờ chủ quay hay chụp gì**: mục tiêu là AI tự dựng trọn video (chốt 13/12/2026).
   **Cảnh có người phải là người thật quay**, không vẽ hoạt hình người (chủ chê, chốt 13/12/2026).
4. **Ảnh thật, giấy phép dùng lại được, có ghi trong `assets/credits.json`.** Ảnh AI chỉ là ảnh Gemini chủ tạo (khối 17/12).
   Ưu tiên CC0 / phạm vi công cộng. Không dùng ảnh CC BY, BY-SA (video không ghi tên tác giả).
5. **Ảnh và hình phải khớp câu đang đọc.** Hình chung (tư liệu không phải của đúng sự kiện) chỉ làm phụ — ghi rõ "chung" trong
   `research.md`, đừng viết lời đọc như thể người xem đang nhìn thấy sự kiện thật. (Kính phóng to vẽ `lens=` là cách cũ,
   thuộc loại hình tự vẽ nên reel mới không dùng.)
6. **Không báo "xong"** khi mới có kịch bản hoặc mới có hình. Phải có MP4 chạy được,
   `check.py` không còn mục HỎNG, và `fbcheck.py` không còn mục HỎNG.
7. **Claude không nghe được âm thanh** và chỉ xem được vài khung hình. Luôn nói rõ chủ dự án
   phải tự nghe và tự xem cả đoạn.
8. **Luôn dựng reel qua skill này và engine `doc/`** (`run.py`, `reel.js`) với ảnh thật có giấy phép.
   Không tự viết script vẽ riêng ngoài engine (như `make_reel_*.py` ngày 15/12): bản đó bỏ qua
   `check.py`, `fbcheck.py`, ảnh thật, và ra file không có tiếng. Engine thiếu layout thì thêm layout
   vào engine theo `references/giao-dien.md`.
9. **Chú thích (`title.txt`) dưới 380 ký tự**, tính cả dấu cách, xuống dòng, hashtag và emoji
   (emoji tính 2). Facebook chỉ tích "chú thích chất lượng cao" ở 10–400 ký tự và chưa rõ cách đếm emoji;
   một reel 15/12 dưới 400 theo cách mình đếm vẫn trượt. **16/12: bài Azure 332 ký tự (trong 10–400, kể cả khi
   bỏ hashtag còn 296) vẫn báo "Viết chú thích dài từ 10-400 ký tự", nên độ dài một mình KHÔNG phải nguyên nhân
   đã biết.** Meta không công bố cách chấm (đã tìm). Chưa có bài nào được biết là đạt để so; khi chủ thấy một bài
   có dấu tích, gửi `title.txt` của nó để so với bài trượt trước khi đổi luật. Đếm bằng máy, không ước bằng mắt.
   Quá dài thì bớt hashtag rồi mới cắt câu giữa; giữ nguyên câu mở. **Không có dòng nguồn trong `title.txt`.**
   `check.py`, `run.py` và `fbcheck.py` đều chặn trên 380. **Khuôn `title.txt`:** dòng 1 là **tiêu đề ngắn** (+ 0–1 emoji +
   2–3 hashtag), dòng trắng, 2–3 câu mô tả, dòng trắng, một câu chốt, hashtag còn lại; tổng cả tệp tối đa 5 hashtag.
   Dòng 1 chưa tính hashtag: **tối đa 100 ký tự, tối thiểu 25 (HỎNG nếu trượt), nên 45–90 (LƯU Ý)**; đã là một đoạn mô tả thì
   cắt xuống dòng dưới. Mọi ngưỡng nằm ở MỘT chỗ, `doc/quydinh.py`; `check.py`, `run.py`, `fbcheck.py` và `kiem_tieu_de.py`
   đều nhập từ đó, nên sửa một chỗ là đủ. Ngưỡng 90/100 là ước tính (chưa đo trên Reels thật).
10. **Không câu mồi tương tác** (chủ chốt 16/12/2026; Facebook hạ phân phối, kể cả lời nói trong video).
    Lời đọc, thẻ cuối và `title.txt` **không** hỏi có/không để người xem trả lời, không đòi bình luận, thả tim hay cảm xúc,
    chia sẻ, gắn thẻ, bỏ phiếu; **kết bằng câu chốt**, không kết bằng dấu hỏi. Luật cũ "chú thích phải có dấu hỏi"
    đã **bỏ**. Câu hỏi tu từ trong thân bài vẫn được, miễn không đòi người xem trả lời. `check.py`, `run.py` và
    `fbcheck.py` chặn các mẫu rõ: câu cuối kết bằng "?", "bình luận", "comment", "thả tim", "thả cảm xúc",
    "chia sẻ cho/với...", "share", "tag", "gắn thẻ", "bỏ phiếu", "bạn có dám/muốn...", "chọn A hay B".
    **Ngoại lệ duy nhất (chủ chốt 16/12/2026, xem luật "Mời thử" ở mục Móc câu):** đề tài cho người xem tự thử trên máy
    mình (`conf(cho_thu=True)`) thì **câu cuối của lời đọc** được mời "thử rồi bình luận kết quả của bạn". Máy chỉ miễn
    đúng chữ "bình luận"/"comment" trong câu cuối có chữ "thử"; chia sẻ, tag, thả tim, bỏ phiếu, hỏi có/không vẫn chặn,
    và câu cuối vẫn không được kết bằng dấu hỏi. **Rủi ro đã biết:** Meta xếp việc đòi bình luận vào nhóm câu mồi tương tác
    có thể bị hạ phân phối; ngoại lệ này là quyết định của chủ để thử trên đề tài thử được, và chưa có số liệu cho thấy nó lợi hơn hại.
    `title.txt` vẫn không được xin bình luận.
11. **Mỗi câu lời đọc phải đối chiếu nguồn chính trước khi dựng** (chủ chốt 16/12/2026). Nguồn chính là trang chính thức
    (trang trạng thái, blog hãng, thông cáo) hoặc báo lớn; bài tổng hợp chỉ để tìm đường tới nguồn chính. `research.md`
    có bảng từng câu với cột **Nguồn** (tên trang, URL, ngày đăng) và cột **Mức**. **Đây là MỘT cách phân loại duy nhất** cho
    lời đọc, thẻ cuối, chú thích (`title.txt`) và tiêu đề; skill `tieu-de` đọc đúng bảng này:
    - **T** = đã tự mở nguồn chính, thấy đúng chữ hoặc số, ghi URL và ngày. **Chỉ T mới được dùng** ở bất kỳ chỗ nào của reel.
    - **D** = nguồn do người khác chuyển lại, hoặc bài tổng hợp chưa mở tới nguồn gốc. **Chưa được dùng ở đâu cả**:
      muốn dùng thì mở nguồn gốc đọc rồi đổi thành T (ghi URL, ngày), không thì **bỏ câu**.
    - **S** = kết luận suy ra, không nguồn nào nói (ví dụ "hai vụ riêng biệt", "cùng một nguyên nhân"). **Không viết như sự thật**
      ở bất kỳ đâu. Chỉ được nói đúng độ chắc ("chưa nguồn nào nói hai việc này liên quan"); ghi S và lý do trong bảng.
    **Máy chặn trước khi tốn credit** (từ 16/12/2026): bảng từng câu trong `research.md` phải có cột tên đúng **`Mức`** với
    giá trị `T`, `D`, `S` hoặc `K` (K = câu không nêu dữ kiện, như câu dẫn hay câu chốt; tối đa một phần ba số câu).
    `check.py` HỎNG và `run.py` dừng nếu thiếu bảng, thiếu dòng cho một câu, hoặc còn dòng D hay S; mẫu cột:
    `| Câu | Lời đọc | Mức | Nguồn chính (URL, ngày) | Hình |`. Làm bước này khi **viết kịch bản**, không chờ tới lúc giọng đã đọc xong.
    Muốn dùng câu D thì mở nguồn gốc đọc, đổi thành T; câu S thì viết lại đúng điều nguồn nói (ví dụ "chưa nguồn nào nói hai việc này liên quan").
    Một dữ kiện đã chuyển D → T thì được dùng đồng thời trong kịch bản, chú thích và tiêu đề; chưa chuyển thì cả ba chỗ đều không
    dùng, nên kịch bản và tiêu đề không bao giờ đánh giá khác nhau về cùng một dữ kiện. Lệch múi giờ (UTC, GMT+7) thì quy đổi
    và ghi trong bảng. (Trước 16/12 luật còn cho dùng D khi không có con số hay giờ giấc; luật này siết lại cho một nghĩa.)
12. **Mỗi lần tiêu credit phải có chủ duyệt, và con số phải chính xác** (chủ chốt 16/12/2026). Trước khi xin duyệt, chạy
    ước tính khô cho **toàn bộ** mục giọng gồm cả thẻ cuối (ký tự × 1,15, tính theo từng mục như engine), rồi nói
    con số đó. Duyệt cho một mức thì đặt `TTS11MAX_BUDGET` đúng mức đó, và dừng báo lại nếu engine tính vượt.
    Bộ nhớ giọng tính **theo từng mục** (cả câu `say` của một `shot`, thẻ cuối riêng): sửa một chữ là đọc lại
    cả mục (reel AI Agent sửa một câu tốn lại 667 credit), nên **chốt lời đọc xong mới xin duyệt**. Mỗi lần đọc lại
    là một lần xin duyệt mới.

## 3. Làm theo lô 5–7 reel

Đăng mỗi ngày một reel thì không thể chờ ba lượt duyệt cho từng video. Gộp lượt duyệt theo **lô**:

1. **Danh sách đề tài + móc câu** của cả lô (5–7 dòng): đề tài, `topic_why`, câu 1, người xem thắc mắc gì,
   câu số mấy trả lời. Chủ duyệt **một lần** cả danh sách và kịch bản.
2. **Bảng xem thử của cả lô**: chạy `preview.py --video` cho từng reel (không tiếng, không tốn credit),
   gửi chủ **một lần** cả lô. Duyệt bằng khung tĩnh đã trượt một lần, nên gửi bản nháp chuyển động.
3. Rồi mới tạo giọng cả lô. Báo trước tổng credit ước tính.

Chủ vẫn duyệt đủ kịch bản, hình và credit, chỉ là duyệt một lần cho cả lô. Câu hỏi hay lời bàn ý tưởng
**chưa phải** lệnh làm. Chủ bảo làm **một** reel thì vẫn đi đủ các bước, chỉ là lô có một video.

Mỗi reel: **một ý duy nhất**, 30–45 giây (tin sự kiện kể một mạch có thể tới 140 giây, xem `references/de-xuat-tin-su-kien.md`), điều người xem **đang tưởng sai**, một lần **lật ý** giữa bài,
một câu **dễ nhớ**, và câu chốt cuối **trả lời đúng tiêu đề** (không hỏi người xem).

### 3 giây đầu: người xem cần gì để dừng lướt (13/12/2026, `check.py` và `run.py` chặn)

Chủ dự án thấy hướng mở đầu cũ "sai sai" (9 reel đăng 10–13/12 chỉ 17–38% người xem ở lại quá 3 giây).
Đã xem từng giây 0–3 của 15 short công nghệ mới (Mrwhosetheboss, Phone Repair Guru, kênh Việt trên YouTube và
Facebook, cả vài video ít view để so) và 2 reel Dealy. Kết luận: **người xem dừng lướt vì trên hình đang có
chuyện xảy ra và chuyện đó dính tới họ, không phải vì chữ to.** 12/13 video viral có mặt hoặc tay người ngay
giây đầu; hình ở giây 0,5 khác hẳn hình ở giây 3. Hai video ít view nhất và **cả hai reel Dealy** cùng mở một
kiểu: câu hỏi sách giáo khoa trên hình gần như đứng yên, không người, không hành động.

Chọn **một trong năm lý do dừng lướt**, khai vào `conf(mo_dau=...)`:

| `mo_dau` | Người xem dừng vì | Ví dụ thật (lượt xem khi xem, 13/12/2026) |
|---|---|---|
| `'dang-xay-ra'` | việc đang diễn ra, chưa biết kết cục | Mrwhosetheboss, điện thoại đang rơi ở giây 0 (7,7 triệu); Phone Repair Guru, dao đã kề vào pin (2,7 triệu) |
| `'chuyen-cua-ban'` | chuyện của chính họ, sợ bị thiệt | Táo 247 "Lưu ý khi mua iP cũ" (108 nghìn); câu hỏi vẫn ổn nếu hỏi về "bạn" |
| `'canh-la'` | cảnh lạ ngay trước mắt | Huawei: quả cam đặt cạnh nắm đấm (30 nghìn trong 2 ngày); nam châm hút vào điện thoại (8,5 triệu) |
| `'doan'` | được đoán hoặc tự xếp hạng | "Từ Đồng lên Cao Thủ" (250 nghìn trong 6 ngày) |
| `'loi-ich'` | thấy lợi ích ngay trong 3 giây | Táo 247 hình nền ẩn: ngón tay chạm ở giây 2,0, hình hiện ra ở giây 2,5 (253 nghìn) |

Rồi **tả bằng lời** người xem thấy gì ở giây 0, khoảng giây 1,5 và tới giây 3: `conf(mo_dau_canh='giây 0: …; giây ~1: …; giây ~2: …')`.
Viết câu đó trước khi chọn clip; nếu câu tả chỉ có "chữ hiện lên" hay "ảnh điện thoại" thì đổi cách mở.

Máy kiểm (mục "LUẬT VIDEO NGẮN"; `run.py` dừng trước khi tốn credit nếu hỏng):

| Luật | Cách khai / máy kiểm gì |
|---|---|
| Đã chọn lý do dừng lướt | `mo_dau` là một trong năm khóa trên |
| Đã tả 3 giây đầu | `mo_dau_canh` ít nhất 6 tiếng |
| `chuyen-cua-ban`, `doan` nói thẳng với người xem | câu 1 có "bạn" |
| **Giây 0 là hình đang chuyển động** | hình đầu là đoạn video hoặc hình vẽ bằng code, không phải ảnh tĩnh, không `static=True` |
| Giây 0 có tay hoặc mặt người thật (LƯU Ý từ 17/12/2026, không chặn) | cut đầu có `nguoi=True`. Clip kho không được mở đầu |
| **Hình đổi trước giây 2** | hình thứ hai bắt đầu trước giây 2 (ước theo số tiếng), và có ít nhất 2 hình trong 3 giây đầu |
| Câu 1 không phải câu hỏi chung chung | câu kể, hoặc câu hỏi có "bạn" |

Mẫu: `bill-gia-reel/` (giây 0 tay người thật giơ điện thoại, giây ~1,2 màn hình "Chuyển tiền thành công", giây ~2,5
tay đưa túi hàng). Máy **không** kiểm được clip có thật sự thấy tay người không: mở `assets/_sheet.jpg` và
`nhap.mp4` xem 3 giây đầu bằng mắt.

### Công thức video viral (13/12/2026, `check.py` và `run.py` chặn)

Rút ra từ 5 short công nghệ 3,6–17 triệu lượt xem đã xem tận mắt từng khung (Phone Repair Guru,
Zack D. Films, FactTechz). Mỗi dòng dưới đây là một mục trong "LUẬT VIDEO NGẮN" của `check.py`:

| Luật | Cách khai / máy kiểm gì |
|---|---|
| **Khung đầu là hành động thật**, không chữ tiêu đề, logo, lời chào | beat 1 không có `head`, `kick`, `label`; câu 1 không có "xin chào", "kênh", "hôm nay mình" |
| **Câu 1 không phải câu hỏi chung chung** | câu 1 là câu kể; nếu kết bằng "?" thì phải hỏi về "bạn" (câu hỏi sách giáo khoa kiểu "Màn hình cảm ứng hoạt động thế nào?" bị chặn) |
| Câu 1 theo **một trong ba kiểu** | `conf(hook_kind=...)`: `'cam'` lời cấm rồi làm ngược ("Apple khuyên đừng…", câu có đừng/khuyên/cấm/bảo), `'dau-tien'` lời hứa "đầu tiên", `'ban'` đặt người xem vào tình huống (câu có "bạn") |
| **Đủ hình khác nhau** (đo 13/12: 5 video viral dùng 14–25 hình mỗi 35 giây) | số hình khác nhau ≥ thời lượng / 2,3 giây (reel 35 giây: **ít nhất 15, nên ~20**). Tách câu bằng beat `cuts=[...]` |
| **Nhịp cắt 1,5–2 giây một hình** | ước 0,296 giây mỗi tiếng; trung bình mỗi hình 1,5–2,0 giây. Hình bắt đầu ở cụm từ `at='...'` trong câu |
| **Không hình nào đứng yên lâu** | cảnh có chuyển động (đoạn video, mockup, sơ đồ động) ≤ 6 giây; hình đứng yên hẳn (`static=True`) ≤ 3 giây |
| **Ít ảnh tĩnh** (3/5 video viral không dùng ảnh tĩnh nào) | mỗi ảnh `img` ≤ 1,5 giây và luôn zoom/lia (`frm` ≠ `to`); tổng ảnh tĩnh ≤ 1/4 thời lượng |
| **Không dùng lại hình** | mỗi khóa `clip`/`img` chỉ xuất hiện một lần trong cả reel (hình `scene.js` vẽ trên nền ảnh thì không tính) |
| **Đáp án ở khoảng hai phần ba** | câu `answer_at` bắt đầu ở 50–80% lời đọc |
| Sau đáp án chỉ **một cảnh hậu quả rồi câu kết** có cú đảo nhỏ | 1–3 câu sau đáp án (không tính `outro`) |
| **Chữ trên hình rất ít** | `head` tối đa 4 tiếng; phần lớn beat không cần `head`. Phụ đề `reel.js` đã đúng kiểu: chữ trắng đậm viền đen, tối đa 4 tiếng một lần |
| Nhắc **chuyện cũ** thì **ảnh tư liệu kín khung** | câu có mốc năm cũ hoặc "ngày xưa", "đời đầu", "thập niên"... thì beat có `img` và `archive=True` |
| **Số lớn quy ra vật quen thuộc** | số từ 1.000 trở lên hoặc có "nghìn/triệu/tỷ" phải có "bằng/gấp/cỡ/như/tương đương" trong câu. Tiền "…đồng" được miễn vì người xem đã quen |

Máy không kiểm được hết: **cú đảo ở câu kết** (ví dụ "Máy bay thì không sao, ví của bạn mới có sao")
và **hình cuối gần giống hình đầu** để người xem lỡ xem lại. Hai việc này người viết tự đọc lại.
Phụ đề của họ nằm ở khoảng 3/4 chiều cao. Từ 16/12/2026 phụ đề của Dealy cũng nằm ở **phần tư dưới** khung
(đáy chữ cách đáy khung 430 px, khối chữ khoảng y=1330–1490), chủ chốt sau khi xem bản Bluetooth trên điện thoại.
Không còn thanh tiến độ vàng ở trên cùng; góc trên bên phải là **logo Dealy**, chỉ chữ "d" quay chậm
(`reel.js`, `RL_LOGO`; tệp gốc `doc/assets/dealy-stacked-dark.svg`).

### Móc câu (`check.py` và `run.py` chặn)

- **Câu 1 dưới 12 từ** (khoảng 3 giây), là **câu kể** theo một trong ba kiểu ở trên (hoặc câu hỏi về
  chính người xem), và **không chứa đáp án**.
- Trước khi gửi duyệt, khai `conf(hook_q='người xem thắc mắc gì sau câu 1', answer_at=<câu số mấy trả lời>)`.
  Đáp án nằm ở câu 1 hoặc 2 thì **viết lại**. Máy chỉ kiểm được số từ và số câu; việc câu 1 có lỡ nói
  đáp án hay không thì người viết phải tự đọc lại.
- **Luật payoff 2 giây đầu (chủ chốt 16/12/2026).** Kết quả hoặc hình đáng xem nhất của video phải hiện trong **2 giây đầu**,
  không để dành tới cuối. Lý do (một reel, chưa phải quy luật): "Nhỏ một giọt nước lên màn hình" đạt 1.279 view, người xem
  trung bình chỉ ở lại 5 giây trên 37 giây, 0 bình luận, 0 chia sẻ; người xem bỏ đi trước khi thấy kết quả. Cách làm: mở bằng
  **kết quả** (vết nước loang trên màn hình, đồng hồ đã nhảy sang giờ sai), rồi dùng câu 1 để nói đó là gì, sau đó mới kể
  cách đến được đó. Khai `conf(payoff_2s='hình/kết quả nào hiện ở giây 0-2')`; `check.py` báo LƯU Ý nếu thiếu khai báo hoặc hình
  giây 0 là ảnh tĩnh. Máy không biết hình nào đáng xem nhất, người viết tự mở video xem 2 giây đầu. Luật này **không** thay luật
  `mo_dau` và "giây 0 có tay người thật": kết quả cũng nên có người hoặc vật thật trong khung. **Còn lưu ý:** số liệu là một
  video, nên chưa kết luận được "payoff sớm là nguyên nhân"; ghi kết quả của 2–3 reel mở theo luật này vào `VIDEOS.md` rồi mới nâng thành luật cứng.
- **Luật mời thử (chủ chốt 16/12/2026).** Khi đề tài cho người xem **tự thử trên máy mình** (nhỏ giọt nước, bật một cài đặt,
  gõ một lệnh, mở một menu), đặt `conf(cho_thu=True)` và viết **câu cuối** mời họ thử rồi kể kết quả, ví dụ "Bạn thử trên máy
  mình rồi bình luận xem nó ra sao." Câu cuối phải có chữ "thử" và **không** kết bằng dấu hỏi. Đề tài không thử được (tin tức,
  lịch sử, sự cố của hãng) thì **không** dùng luật này và vẫn kết bằng câu chốt như luật 10. Lý do: cùng reel giọt nước có 0 bình
  luận; người xem làm được điều được nói tới thì mới có chuyện để nói. Ngoại lệ của luật 10 áp dụng ở đây và chỉ ở đây.
- **4 giây đầu (16/12/2026, chủ báo người xem bỏ trước giây thứ 4; CHƯA có số liệu Insights để xác nhận nguyên nhân, đây là
  giả thuyết từ việc xem lại 4 giây đầu của Lyria 4 và Bluetooth):** (1) hình đầu tiên phải là **chính vật hoặc chính màn hình
  của câu 1**, không phải clip kho chung chung (Bluetooth mở bằng bàn tay cầm điện thoại, không thấy biểu tượng Bluetooth nào);
  (2) câu 1 nói điều **người xem thấy ngay trên hình**, không đợi tới câu 3 mới thấy vật chính; (3) giây 0–1 đã có chuyển
  động mạnh hoặc chữ nhận ra được, không để 2 giây đầu là cảnh nền mờ. Khi có số liệu 3 giây của các reel đã đăng
  (`VIDEOS.md`), so reel mở bằng chính vật với reel mở bằng cảnh chung rồi mới thành luật cứng.
- Ví dụ hỏng thật: "Bạn tưởng mạng quốc tế bay qua vệ tinh, nhưng khoảng 99% đang đi dưới đáy biển"
  (nói luôn đáp án); "Quên bật chế độ máy bay thì máy bay gần như chắc chắn không rơi" (như trên);
  "Quên chế độ máy bay, chuyến bay có gặp nguy không?" (bản 3: câu hỏi chung, không có tình huống).
- Ví dụ đạt: "Bạn vừa ngồi xuống ghế, điện thoại vẫn còn sóng." (bản 4, kiểu `'ban'`);
  "Điện thoại vừa rơi xuống nước, bạn vùi ngay nó vào bát gạo." (kiểu `'ban'`, tiếp theo là lời Apple khuyên đừng).

### Tiêu đề (dòng đầu `title.txt`)

Mọi thứ về tiêu đề nằm ở skill **`tieu-de`** (`.claude/skills/tieu-de/`); ở đây chỉ tóm tắt, không giữ ví dụ riêng.

- **Đề xuất ba phương án** (sự việc, con số, điều người xem cần biết), mỗi phương án kèm **câu căn cứ trích nguyên văn
  trong `research.md`**, một khuyến nghị; chủ dự án chọn một rồi mới ghi vào `title.txt`. Chạy sau khi `research.md` và
  kịch bản xong, **trước `run.py`**.
- **Tự nhiên** như người Việt nói (chủ chốt 16/12/2026: có tiêu đề "đã thấy kì cục"), câu kể có chủ thể cụ thể (tên riêng
  hoặc con số có thật), không hỏi, không câu mồi, không chữ giật, không dẫn nguồn. Không ép công thức nào ("sự thật ngược",
  "điều bị giấu"): chỉ nói điều video kể và `research.md` có, đúng độ chắc của nó.
- **Chỉ dùng dữ kiện mức T** (luật 11). Dữ kiện D hay kết luận S không vào tiêu đề, kể cả "hai vụ khác nhau" của Microsoft và Meta
  (chưa nguồn nào xác lập).
- **Độ dài và khuôn** nằm ở luật 9 (`doc/quydinh.py`): dòng 1 là tiêu đề ngắn, phần mô tả xuống dòng.
- **Ví dụ tốt và xấu: một bảng duy nhất** ở `tieu-de/SKILL.md` mục 8 (bản đầy đủ `tieu-de/references/vi-du.md`). Đừng chép thêm
  ví dụ vào đây để hai nơi khỏi lệch nhau.

### Chiều sâu: một mạch, nguyên nhân cụ thể, có nguồn (chủ chốt 16/12/2026: "nội dung phải sâu, đúng sự thật")

Sâu **không** là dài hay nhiều số. Sâu là người xem hiểu **vì sao**, và mỗi bước có tên, con số, giờ giấc hoặc cơ chế cụ thể mà
`research.md` đỡ được. Thử từng câu: bỏ nó đi thì người xem mất một bước của câu chuyện, hay chỉ mất một câu "cho đủ"?

| Chung chung (tránh) | Cụ thể có nguồn (reel Microsoft + Meta v5, câu 4–9) |
|---|---|
| "Microsoft gặp sự cố lớn, ảnh hưởng nghiêm trọng." | "Trên các máy trong kho có phần mềm tên Host Agent, lo quản lý từng máy chủ. Đêm đó nó bị lỗi bộ nhớ, tự tắt hoặc không bật lên được." |
| "Lỗi lan rộng khắp thế giới." | "Lỗi xảy ra cùng lúc ở nhiều khu vực Azure." (nguồn nói nhiều vùng, không nói "thế giới": bài học về nói đúng độ chắc) |
| "Sau đó mọi thứ dần ổn." | "Tới 7 giờ 28 sáng giờ Việt Nam, khoảng 97,8% máy đã chạy lại. 11 giờ 30 trưa Microsoft mới báo xong." |

Bài học từ reel Microsoft + Meta: bản đầu ngắn (41 giây) và v5 kể sâu hơn (119 giây: cái gì hỏng, vì sao lan, bao lâu, hậu quả bằng số),
nhưng chính v5 lộ ra 8 câu D và 2 câu S vì bước tự đọc lại nguồn bị làm sau khi đã viết xong lời đọc. Sâu mà không đúng thì vô nghĩa: **mức T trước, chiều sâu sau**.
`check.py` chỉ nhắc (LƯU Ý) khi lời đọc có chữ chung chung như "sự cố lớn", "ảnh hưởng nghiêm trọng"; phần còn lại người viết tự đọc.

### Hình chứng minh: mỗi câu có hình cho thấy đúng điều nó nói (chủ chốt 16/12/2026: "hình ảnh phải xác nghĩa, làm dẫn chứng")

Hình thật của đúng đề tài **chưa đủ**: hình phải **chứng minh điều câu đang đọc**. Câu nói "kế hoạch có đoạn, nhịp, nhạc cụ, lời" thì hình là đồ họa liệt kê đúng những thứ đó;
câu nói "chỉnh riêng một đoạn" thì hình là sóng âm có hai mốc và chỉ vùng giữa được làm lại. Người ngồi cạnh laptop, tay trên đàn, nền màu trừu tượng là hình **cùng chủ đề** nhưng không chứng minh gì.

1. **Bảng `research.md` có thêm hai cột** (sau cột nguồn): `Hình chứng minh điều gì` (mỗi hình trong câu đó, tên khóa hình + điều NÓ CHO THẤY, đọc từ chính khung hình, không đoán theo tên file) và `Kết luận hình`:
   - **chứng minh**: hình cho thấy đúng điều câu nói (số, nhãn, hành động, mốc có thật trên hình);
   - **một phần**: chỉ chứng minh một vế (ghi vế nào thiếu);
   - **chung**: hình cùng chủ đề, không chứng minh điều câu nói.
2. **Câu nào kết luận `chung` (và không phải câu K) phải được sửa trước bước gen giọng**, theo thứ tự: (a) tìm hình chứng minh trong nguồn chính (trang, video demo, tập hướng dẫn, trang sản phẩm liên quan);
   (b) sửa hoặc thay câu thành điều có hình chứng minh (ưu tiên: gộp câu lặp ý, thay bằng câu có dữ kiện mới và có hình); (c) nếu nguồn thực sự không có hình thì ghi lý do trong `research.md` để chủ quyết, **không** lấp bằng clip kho hay hình vẽ.
3. Hình **không đúng loại dữ liệu** (demo kiểm tra ảnh đi kèm câu nói về âm thanh) chỉ được ghi `một phần` kèm ghi chú nói rõ chỗ lệch.
4. Hình có cả khung rộng 16:9 (giao diện, sóng âm, đồ họa nhiều chữ) phải **xem lại ở khổ dọc**: nếu cắt mất chữ hoặc mốc chứng minh thì dựng khung dọc (hình đủ rộng đặt giữa, nền mờ cùng hình), không để cắt giữa.
5. **Mỗi lần sửa lời đọc thì rà lại cả cột hình**; câu mới nào cũng phải có dòng riêng.

`check.py` và `run.py` kiểm được **phần cấu trúc** (`hinh_rules`): bảng phải có cột `Hình chứng minh điều gì` và `Kết luận hình`; mỗi câu phải có mô tả và kết luận hợp lệ (chứng minh / một phần / chung), thiếu thì **HỎNG và `run.py` chặn trước khi tốn credit**.
Máy chỉ **nhắc (LƯU Ý)** khi một câu không phải câu K mà kết luận `chung`, hoặc khi một hình dùng trong câu không được nhắc tên trong ô của câu đó.
Máy **không kiểm được** hình có thật sự cho thấy điều đó: người viết phải mở `nhap.mp4` hoặc từng clip và xem, rồi mới ghi `chứng minh`. Điền `chứng minh` mà chưa xem hình là lỗi hơn là bỏ trống.

Ví dụ (reel Lyria 4, 16/12/2026):

| Câu | Hình | Kết luận |
|---|---|---|
| "Bản kế hoạch chia bài thành các đoạn... kèm tốc độ nhịp, nhạc cụ và lời" | đồ họa chính thức "Song Plan" liệt kê duration, bpm 92, Verse/Pre-Chorus/Chorus có mốc giờ và lời | chứng minh |
| "Bạn chỉnh riêng được một đoạn" | video chính thức: hai mốc 01:04:02 và 01:12:36, chỉ vùng giữa được tạo lại, phần còn lại xám | chứng minh |
| "Mỗi bài đều gắn dấu SynthID, ai cũng kiểm tra được bằng app Gemini" | video chính thức app Gemini báo "SynthID watermark was detected", nhưng demo dùng ảnh | một phần (loại dữ liệu lệch) |
| "Google nói các mô hình nhạc AI đầu tiên làm đúng vậy" | không có hình của mô hình đời trước trong nguồn; chỉ có khung gõ lệnh của Lyria | một phần (không có hình thật của vế "đời trước") |
| câu cũ "Bản kế hoạch ấy luôn giữ cấu trúc và mốc thời gian" | chỉ có hình người làm nhạc | chung → bỏ câu, dồn ý vào câu đáp án có hình |

### Dữ kiện (`check.py` chặn)

**Mỗi câu đẩy câu chuyện đi tiếp một bước** (vì sao, rồi sao nữa), không phải mỗi câu một dữ kiện.
Cả video **tối đa 2 con số và 1 mốc năm**, và chỉ đưa năm vào khi chính năm đó là điều bất ngờ.
Con số thứ ba thường nói được bằng lời ("gần như", "chỉ bằng một gang tay").

### Cắt nhiều hình trong một câu

Mỗi câu vẫn là **một beat**; beat có `cuts` thì chiếu lần lượt các hình trong câu đó:

```python
dict(k='may', head='Google [[vẫn thấy]]',          # chữ của beat đứng suốt câu, không nhảy ở mỗi cut
     cuts=[dict(clip='ms_az_card'),                 # cut đầu bắt đầu cùng câu (ảnh/clip thật)
           dict(clip='st_ms_switch', at='không lưu')])  # bắt đầu khi đọc tới "không lưu"
```

Mỗi cut có đúng một trong hai: `clip='khoa'` (đoạn video `assets/clips/khoa.mp4`, `render.py` tự tách
khung bằng FFmpeg; `ss=giây` để bỏ đoạn đầu) hoặc `img='khoa'` (ảnh tĩnh, tối đa 1,5 giây). Thêm
`own=True` cho hình vẽ bằng code, `archive=True` cho ảnh tư liệu. Cả câu chỉ một đoạn video thì để `clip='khoa'`
ngay trên beat. Không tìm thấy cụm `at` thì cut được chia đều trong câu.

### Hình tự động: `tai-nguyen.json` (không ai phải quay)

Mọi hình của reel khai trong `<ten>/tai-nguyen.json` (mẫu `doc/mau-tai-nguyen.json`): `"cau"` là kế hoạch hình
từng câu, `"muc"` là danh sách mục, mỗi mục một khóa. Nguồn từ 17/12/2026 (chi tiết ở khối "Chủ chốt 17/12/2026"):

- **`"nguon": "commons"`** + `"file": "File:..."`: đúng tệp đã mở xem trên Commons, chỉ CC0 hoặc phạm vi công cộng.
- **`"nguon": "code"`** + `"ve"` + `"canh"` + `"tham_so"`: hình vẽ bằng code, dựng bằng `doc/mockup.py`.
  `python mockup.py --list` xem các cảnh; cảnh chung có tham số ở `doc/canh/code_chung.py`.
- **`"nguon": "gemini"`** + `"prompt"` + `"minh_hoa"`: ảnh chủ tạo bằng app Gemini, lưu `assets/gemini/<khoa>.png`.
- **`"nguon": ["pixabay"]`** + `"tim"` + `"can"`: clip kho, chỉ phụ.

Cách khai cũ (chỉ còn để đọc các reel cũ):


- **`"nguon": "mockup"`** + `"canh"` (cách khai cũ; từ 17/12/2026 tính như `"code"`, phải thêm `"ve"`, và không vẽ lại
  giao diện thật như ảnh chụp): giao diện điện thoại vẽ lại hoặc sơ đồ động, dựng bằng
  `doc/mockup.py` (Pillow, không cần trình duyệt), có nhãn "Hình minh họa". `python mockup.py --list`
  xem các cảnh có sẵn; đề tài mới thì viết cảnh vào một file riêng `doc/canh/<ten_reel>.py` (hàm `draw(t, dur)` + `@scene`,
  tiền tố tên cảnh riêng cho mỗi reel). `mockup.py` tự nạp mọi file trong `doc/canh/`; đồ dùng chung (trang Cài đặt
  iOS/Android, màn hình chat, cuộc gọi, khiên, ổ khóa, `nav()` đi qua nhiều trang) nằm ở `doc/canh/_chung.py`.
  Chữ trên giao diện chỉ lấy câu đã kiểm trong `research.md`; chưa chắc nguyên văn thì để "…".
  Hoạt cảnh tự co giãn cho vừa `"giay"`, nên đặt `"giay"` ≈ thời lượng cut ước + 0,3.
- **`"nguon": ["pixabay"]`** (hoặc thêm `"pexels"`, `"commons"`) + `"tim"`: clip/ảnh miễn phí tự tải,
  thử lần lượt. Máy này có khóa `Keys/pixabay.txt`; Pexels đang ngừng cấp khóa mới; Commons không cần khóa.
  Khóa không đưa vào git, **không mở, không in ra**. Giấy phép NC/ND bị loại khi tìm; nguồn + giấy phép
  tự ghi vào `assets/credits.json`.
- Đặt tên khóa theo loại: `anh_` ảnh Commons, `cd_` hình vẽ bằng code, `ai_` ảnh Gemini, `st_` clip kho.

```sh
python tai_nguyen.py ../<ten> --du-hinh    # TRƯỚC KHI VIẾT LỜI: đủ hình hay phải đổi đề tài
python tai_nguyen.py ../<ten> --gemini     # in câu lệnh Gemini cho chủ tạo ảnh
python tai_nguyen.py ../<ten>              # mục nào có, mục nào thiếu
python tai_nguyen.py ../<ten> --tat-ca     # dựng mockup + tải clip/ảnh + ghép assets/_sheet.jpg
python tai_nguyen.py ../<ten> --xem st_x      # bảng ứng viên đánh số: build/_xem_st_x.jpg
python tai_nguyen.py ../<ten> --chon st_x 3   # tải ứng viên số 3
python tai_nguyen.py ../<ten> --doi st_x      # hình st_x lệch ý câu: lấy ứng viên kế tiếp
python tai_nguyen.py ../<ten> --bang          # ghép lại assets/_sheet.jpg sau khi đổi clip
```

**Luôn mở `assets/_sheet.jpg` ra xem** trước khi dựng: clip tải về theo từ khóa có thể lệch ý câu
(có chữ nước ngoài, logo lạ, cảnh dàn dựng lố). Thấy lệch thì `--doi` hoặc sửa `"tim"`.
`run.py` và `preview.py` tự gọi bước này, và **dừng trước khi tốn credit** nếu còn thiếu hình.

### Cảnh có người: clip người thật (13/12/2026)

- Khai `"nguon": ["pixabay"]`, `"tim"` là 2 cụm tiếng Anh tả **hành động nhìn thấy được**
  ("woman smartphone bed", "man walking fog"), không tả ý trừu tượng.
- **Chọn bằng mắt**: `--xem` rồi `--chon`, đừng nhận luôn ứng viên đầu. Sửa `"tim"` thì danh sách và
  số thứ tự đổi, phải `--xem` lại trước khi `--chon`.
- **Ưu tiên clip dọc** (được xếp lên đầu). Clip ngang bị cắt giữa, chỉ còn khoảng một phần ba bề ngang:
  khung vàng trên bảng `--xem` cho thấy phần còn lại. Chủ thể lệch thì thêm `cx=0..1` vào cut
  (0 = sát trái, 1 = sát phải); đoạn đầu không hay thì `ss=giây`.
- Tải xong **xem vài khung ở đúng đoạn sẽ dùng**: ảnh đại diện có thể khác hẳn nội dung 1–2 giây đầu.
- Pixabay không có cảnh đúng ý thì **đổi ẩn dụ** (không có máy hủy giấy thì dùng ngón tay bấm phím),
  không quay lại vẽ người.
- Clip kho chỉ làm **phụ**, không đặt `own=True`, và không thay hình thật của chính đề tài.
- Clip có mặt người, nhất là trẻ em: đừng gán cho họ chuyện xấu trong câu đang đọc.
- **Clip kho không mở đầu reel** (từ 17/12/2026). Giây 0 là hình chính của câu 1; có tay hoặc mặt người thì đánh
  `nguoi=True`, nhưng không bắt buộc nữa.

**Giới hạn Pixabay** (100 lượt / 60 giây, giữ kết quả tìm 24 giờ, không tải hàng loạt, tải clip về máy
mà dùng). `tai_nguyen.py` tự lo: cách nhau ít nhất 2 giây, tối đa 40 lượt/phút tính qua các lần chạy,
đệm 24 giờ trong `.cache/tai-nguyen/`, mỗi mục chỉ tải một clip. Làm ~5 reel mỗi ngày cứ chạy lần lượt,
**đừng gọi API Pixabay bằng script riêng** và đừng viết vòng lặp tải nhiều ứng viên.

### Chuyển cảnh mượt (13/12/2026)

`reel.js` tự **mờ chồng 0,3 giây** (`RL_MO`) giữa mọi hình; hình cũ vẫn chuyển động trong lúc mờ đi.
Không chớp trắng, không giật zoom. Không phải khai gì trong `script.py`, và **luật nhịp cắt giữ nguyên**:
điểm cắt vẫn ở cụm `at`, mỗi hình 1,5–2 giây. Đừng tăng `RL_MO` quá 0,4 giây, hình ngắn sẽ thành nhòe.

## 4. Dây chuyền

```sh
cd doc
python tai_nguyen.py ../<ten> --du-hinh    # 0. kế hoạch hình "cau" đủ chưa; THIẾU HÌNH thì đổi đề tài
python tai_nguyen.py ../<ten> --gemini     #    (nếu có ảnh Gemini) in câu lệnh, chủ tạo và lưu vào assets/gemini/
python tai_nguyen.py ../<ten> --tat-ca     # hình vẽ code + ảnh Commons + ảnh Gemini + clip kho, rồi MỞ assets/_sheet.jpg ra xem
python fetch_media.py ../<ten>             # ảnh Commons khai bằng media() (nếu có)
python preview.py ../<ten>                 # XEM THỬ HÌNH, chưa tốn credit  ← luôn làm bước này trước
python check.py ../<ten>                   # kịch bản + ảnh, gồm "mỗi câu đúng một beat" và bảng Mức T/D/S (luật 11)
python run.py ../<ten> --only audio        # giọng đọc (TỐN CREDIT)
python run.py ../<ten> --only srt
python run.py ../<ten> --only video        # ~1000 khung cho 40 giây, vài phút
python run.py ../<ten> --only check
python run.py ../<ten> --only deliver      # giao hàng + tự chạy fbcheck.py
```

**`preview.py` là bước tiết kiệm nhất.** Với video dạng beat nó chụp khung đầu (ảnh bìa) và một khung
gần cuối mỗi beat, ghép thành `output/_nhap/<chu-de>/xem-thu.jpg`, đo sẵn độ sáng và viền đen. `--video` ra
`output/_nhap/<chu-de>/nhap.mp4`. Nháp mới đè nháp cũ; bản giao thì không bao giờ bị đè.

**Thứ tự chặn trước khi tốn credit:** `research.md` có bảng `Mức` và không còn câu D/S (luật 11) → cột hình chứng minh đủ, không còn câu `chung` → `check.py` sạch → báo con số credit → chủ duyệt → mới chạy giọng.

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

## 5. Danh sách soát trước khi đưa chủ duyệt

Mở bảng khung xem thử và trả lời từng câu. Máy không đọc được chữ bị đè.

- [ ] **Khung 0 giây** là hành động trên vật thật, **không có chữ tiêu đề**. Ảnh bìa khi đăng thì chọn
      khung của beat 2 (có `head`), không dùng khung 0.
- [ ] **3 giây đầu** khớp đúng câu `mo_dau_canh`: giây 0 thấy tay/mặt người thật, trước giây 2 hình đã đổi,
      giây 0,5 và giây 3 là hai hình khác hẳn nhau. Tự hỏi: người đang lướt có thấy **chuyện của mình** hoặc
      **một việc đang xảy ra** chưa, hay chỉ thấy chữ?
- [ ] Câu kết có **một cú đảo nhỏ**, hình cuối gần giống hình đầu.
- [ ] Đọc riêng câu 1 và câu 2: **chưa lộ đáp án**. Đáp án tới đúng câu `answer_at`.
- [ ] **Kế hoạch hình `"cau"` đạt `--du-hinh`**; hình chính là ảnh Commons, hình vẽ bằng code hoặc ảnh Gemini (chỉ minh họa),
      clip kho chỉ phụ. Có ảnh Gemini thì `info.txt` ghi BẬT nhãn AI.
- [ ] **Không có chữ dẫn nguồn** trên hình và trong `title.txt`; không dùng ảnh CC BY/BY-SA.
- [ ] Đã mở `assets/_sheet.jpg`: **mỗi clip tải về khớp ý câu của nó**, không chữ nước ngoài to, không logo lạ.
- [ ] Cảnh có người đều là **người thật**, chủ thể không bị cắt mất (xem khung ở đoạn đang dùng).
- [ ] Xem `nhap.mp4`: hình đổi khoảng 1,5–2 giây một lần, chuyển cảnh mờ chồng không chớp, không hình nào lặp lại, đoạn video không đứng hình cuối quá lâu.
- [ ] Chữ không đè lên nhau, không tràn kính, không nằm ngoài vùng an toàn.
- [ ] Mỗi hình nhìn khác hình trước; không dùng lại một ảnh hay một clip.
- [ ] Thẻ số và dòng danh sách hiện **đúng lúc đọc tới**, còn đủ lâu để đọc (ít nhất 1 giây).
- [ ] Giữa bài có một lần **lật ý**; cuối bài có việc làm được ngay và một **câu chốt** (không hỏi người xem).

Rồi chấm thêm bảng bắt buộc dưới đây. Mục nào trượt thì sửa rồi **tự rà lại cả bảng** trước khi giao.

Đề tài và chiều sâu:
- [ ] Giải thích công nghệ hoặc công nghệ tương lai; không phải lừa đảo, hacker, tin luật, đồ gia dụng.
- [ ] Có móc thời sự trong 14 ngày, hoặc là vật người xem đang cầm trên tay.
- [ ] **Đã tìm được hình thật của chính đề tài** (mục "Hình thật" trong `research.md`); không có thì không làm.
- [ ] Đã đọc ít nhất ba loại nguồn (video, mạng xã hội, báo), ghi trong `research.md`.
- [ ] Đủ sáu điều ở mục 1: câu mở, người hoặc góc Việt Nam, vì sao và thế nào, cú lật, vật thật, đổi gì cho người xem.
- [ ] Mỗi số liệu có nguồn đọc được.
- [ ] **Mỗi câu lời đọc có dòng trong bảng `research.md` với nguồn chính** (trang chính thức hoặc báo lớn), ngày đăng và
      **Mức T**; không còn câu D (chưa đọc lại) hay S (suy luận viết như sự thật) (luật 11).
- [ ] **Hình chứng minh** (luật hình chứng minh): bảng `research.md` có cột `Hình chứng minh điều gì` và `Kết luận hình` cho từng câu; mọi câu không phải câu K đều `chứng minh` hoặc `một phần` có ghi vế thiếu; **không còn câu `chung`** (đã sửa lời hoặc tìm hình); đã xem từng hình ở khổ dọc, chữ và mốc chứng minh không bị cắt.
- [ ] **Kể một mạch**: cái gì hỏng, vì sao lan, hậu quả bằng số; không chữ chung chung, không nhồi nhiều sự kiện.
- [ ] **Không có hình của sự kiện khác**; ảnh AI chỉ là ảnh Gemini minh họa; hình chung đã ghi "chung, không phải ảnh sự cố" trong `research.md`.
- [ ] **Credit**: đã báo con số chính xác (cả thẻ cuối) và được duyệt trước khi chạy giọng; lời đọc đã chốt (luật 12).
- [ ] Tiêu đề tự nhiên, đã chạy skill `tieu-de` và chủ chọn một trong ba; dòng 1 `title.txt` là tiêu đề ngắn (luật 9).

Chất lượng video của Facebook:
- [ ] 10–140 giây (`check.py`), 1080×1920, khung dọc, không viền. Đăng bằng API Graph chỉ nhận 3–90 giây: dài hơn thì hẹn tay (xem `dang-lich/HUONG-DAN.md`).
- [ ] **Có tiếng** (ffprobe thấy luồng âm thanh); không có watermark của app hay trang khác.
- [ ] Không đăng lại nội dung đã đăng; MP4.
- [ ] Nhịp 1,5–2 giây một cảnh, không cảnh tĩnh quá 3 giây.
- [ ] Chú thích dưới 380 ký tự, không link, không câu mồi (xin thích, lưu, gửi, theo dõi, bình luận theo mẫu).
- [ ] **Lời đọc, thẻ cuối và chú thích kết bằng câu chốt**, không hỏi có/không, không đòi bình luận, thả tim, chia sẻ, tag (ngoại lệ: đề tài thử được, `cho_thu=True`, câu cuối lời đọc mời thử rồi bình luận).
- [ ] Kết quả hoặc hình đáng xem nhất nằm trong 2 giây đầu và đã khai `payoff_2s`.

## 6. Ba cái bẫy đã gặp thật

1. **Độ sáng trung bình phải trên 45.** Ảnh nền tối cộng lớp `dim` dễ trượt. `preview.py` đo sẵn.
2. **`fbcheck.py` dò viền ở ngưỡng 24.** Mép trên và dưới tối hơn 24 ở **mọi** khung là bị báo có viền.
   Màn che trong `rlScrim` để hai mép còn nhìn thấy ảnh (mép trên chỉ che 22%: che 80% thì nền sơ đồ
   tối bị báo có viền, gặp 13/12/2026). Nó lấy mẫu 5 giây một khung, nên chỉ `check.py` đạt là chưa đủ.
3. **Nhãn phải bám mốc từng câu**, không chia đều theo tiến độ. Số beat phải bằng số câu (dấu chấm
   của `show`), `check.py` chặn. Thẻ số hiện theo `cue`: chọn cụm từ **đủ sớm** trong câu, cụm nằm
   cuối câu thì thẻ vừa hiện đã đổi cảnh.

## 7. Chi tiết nằm ở `references/`

- `giao-dien.md` — **đọc trước khi dựng hình**: các layout beat, vùng an toàn, chữ, ảnh, cách thêm layout
- `kich-ban-ngan.md` — móc câu, một ý, khung 8 câu, `say`/`show`, khuôn `title.txt`
- `hoat-hinh.md` — viết `fx` vẽ toàn khung bằng canvas (cách cũ, chỉ khi beat không đáp ứng được)
- `kiem-tien.md` — điều kiện kiếm tiền của Meta đã đọc trang gốc, và những chỗ còn chưa biết
- `de-xuat-tin-su-kien.md` — **đề xuất chưa áp dụng**: nới bốn luật (số con số, câu 1, số câu sau đáp án, quy số lớn) cho dạng tin sự kiện

## 8. Sau khi đăng: đo rồi mới làm lô sau

**48 giờ sau khi đăng**, ghi vào bảng "Số liệu 48 giờ" trong `VIDEOS.md` (Meta Business Suite → Nội dung →
mở từng bài; Claude không đọc được, xin chủ chụp màn hình):

- tỉ lệ **lượt xem 3 giây / lượt tiếp cận** (móc câu giữ được người xem không),
- **thời gian xem trung bình** và **% xem hết**,
- **lượt lưu** và **lượt chia sẻ**,
- kiểu móc câu đã dùng (câu hỏi / trái niềm tin / con số bất ngờ).

Lô sau **giữ kiểu móc câu của 2 reel tốt nhất** lô trước. Chưa có số liệu thì nói thẳng là đang đoán.

## 9. Còn hạn chế — phải nói thẳng mỗi lần

- **Hình trong kính phóng to** (`lens=`) mới có bốn kiểu về bộ nhớ và là hình vẽ: reel mới không dùng (luật hình thật).
- **Không có đoạn phim quay thật của chủ kênh.** Hình chính lấy từ ảnh báo chí chính thức và Commons của đúng đề
  tài; clip kho tải theo từ khóa nên **phải xem bảng ảnh** mới biết có khớp không. Không có hình thật của đề
  tài thì không làm (không thay bằng hình vẽ hay vật khác).
- **Người trong clip kho là người lạ, không phải người Việt trong đúng tình huống**, và giấy phép
  Pixabay không bảo đảm người trong hình đã ký đồng ý làm mẫu.
- **Máy chủ đám mây của Claude không tải được clip, không mở được Chrome**: bước tải hình và bước dựng
  chạy trên máy Windows của chủ (`D:\AI_VIDEO`).
- **Chưa biết Meta xếp video "ảnh thật + hoạt hình" vào đâu.** Cách biết chắc duy nhất là xem cột
  Trạng thái của từng bài trong Meta Business Suite.
- **Chưa kiểm chứng quyền dùng thương mại** của 11max và của giọng cộng đồng "Cừu Ngộ Đạo".

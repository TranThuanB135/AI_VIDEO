# Luật chủ đã chốt (11–16/12/2026), giữ nguyên văn

> **Thay đổi 17/12/2026 (chủ: "tôi không quay cái nào hết"):** mọi chỗ dưới đây đòi "hình thật của đúng đề tài", "không hình tự vẽ (own=True)", "giây 0 có tay/mặt người thật" hay "không có hình thật thì bỏ đề tài" **không còn bắt buộc**. Chọn nguồn hình theo bảng ở `QUY-TRINH.md` mục "Hình": sản phẩm, sự kiện có thật dùng hình chính thức; giao diện app dùng ảnh trang trợ giúp hoặc mockup; còn lại hình AI là nguồn chính, kể cả 3 giây đầu. Không bao giờ yêu cầu chủ quay hay chụp.

> **Thay đổi 18/12/2026 (chủ, sau reel remote TV: "loại bỏ các hình ảnh text trong video và thay thế"):** **không dùng ảnh chụp trang web, tài liệu hay hình vẽ code chủ yếu là chữ làm hình chính.** Mỗi câu phải có hình minh họa đúng nội dung bằng clip kho, ảnh thật của hãng về sản phẩm, hoặc ảnh AI giống thật. Nguồn kiểm chứng vẫn ghi ở `research.md` và chú thích, **không đưa lên hình**. Vì vậy các chỗ dưới đây đòi "ảnh chụp trang chính thức làm bằng chứng" hay "hình AI không làm bằng chứng nên câu nêu dữ kiện cần ảnh thật" không còn là luật chặn; `nguon_hinh.py` chỉ còn nhắc (LƯU Ý), và `check.py` báo HỎNG khi có mục `chup` chưa khai `"co_chu": false`.

> **Thay đổi 19/12/2026 (chủ, sau khi thấy chữ "Ảnh minh họa" giữa khung reel: "sao lại có chữ đó vậy, loại bỏ ra khỏi video"):** **không bao giờ chèn nhãn "Ảnh minh họa" hay "Hình minh họa" lên video** (mọi chỗ cũ nhắc nhãn này đã hết hiệu lực). Báo hình AI bằng nhãn "Thông tin về AI" của Facebook khi đăng; `check.py` báo HỎNG nếu `head`, `kick`, `label` của beat có chữ "minh họa".

> **Thay đổi 19/12/2026 (chủ: "Sửa luật", sau đánh giá Facebook 19/12):** **khung đầu (beat 1) được có chữ to** (`head`, một dòng, tối đa 4 tiếng) chứa kết quả hay con số, hiện từ giây 0 cho người tắt tiếng. Bỏ luật 13/12/2026 "beat 1 không `head`/`kick`/`label`" trong `check.py` (`viral_rules`), `docfilm.py` (ghi chú `shot()`) và `dung-hinh.md`. Lý do: số liệu Facebook 19/12 (phiên gửi chuyển lại, chưa đọc số gốc): mỗi reel được thử khoảng 200 người, người xem bỏ ở giây 4–5, reel USB 16 TB tốt nhất (38% qua 3 giây) hơn nhóm 22–27%; khung đầu reel USB và Remote để trống, phụ đề nhỏ chạy muộn đến giây 1,5; Meta AI khuyên mở bằng kết quả, chữ to. `check.py` chỉ còn nhắc (LƯU Ý) khi beat 1 không có `head`; luật tiêu đề beat tối đa 4 tiếng vẫn chặn. Lời chào "Chào các bạn," ở câu 1 vẫn bắt buộc.

Tách từ `SKILL.md` cũ ngày 17/12/2026 khi viết lại skill. Đây là các quyết định của chủ dự án về **đề tài, nguồn, hình,
credit, chú thích**: vẫn còn hiệu lực, trừ những chỗ ghi **[17/12: đã đổi]** bên dưới. Phần viết kịch bản mới nằm ở
`kich-ban-ngan.md`; phần duyệt ở skill `duyet-kich-ban`.

Những chỗ đã đổi ngày 17/12/2026 (chủ chốt: "không dùng hỏi mở nữa", "kết thúc tùy tình huống", "review tổng thể trước khi gen giọng"):
- **Luật 10, ngoại lệ "mời thử rồi bình luận": đã bỏ.** Không xin bình luận ở bất kỳ đâu. Kết theo `conf(ket=...)`.
- **Móc câu:** bỏ luật "câu 1 theo ba kiểu (cam/dau-tien/ban)", bỏ "đáp án ở câu 3 trở đi, ở 50–80% lời đọc". Câu đầu
  nay là câu hỏi của người xem và gỡ lo ngay (xem `kich-ban-ngan.md`).
- **Số con số / mốc năm, số lớn quy ra vật quen, giây 0 có người thật, câu 1 dưới 12 từ, không lời chào:** không còn chặn,
  chỉ là gợi ý; người duyệt quyết.

## Trước hết: đề tài có đáng làm không

Đề tài phải trả lời được **ít nhất một** trong ba câu, ghi vào `conf(topic_why={...})`:

- `sai` — người xem **đang làm sai** gì với máy của họ?
- `tin` — **tuần này** tin tức có nhắc tới chuyện này không? (ghi tin nào, ngày nào vào `research.md`)
- `vn` — nó có **đang xảy ra ở Việt Nam** không?

Không câu nào trả lời được thì **không làm**, kể cả khi dữ kiện đã có sẵn trong `research.md` của phim dài.
Phim dài kể lịch sử; reel phải chạm vào thứ người đang lướt đang lo. `check.py` và `run.py` chặn khi thiếu.

## Chủ chốt 16/12/2026: hình thật của chính đề tài, không vẽ, không ghi nguồn lên video

Chủ xem reel iPhone gập và chê: không có chút chất lượng, hình toàn tự dựng, **không có chiếc màn hình gập
nào trong đó**, còn chữ dẫn nguồn hiện trong video. Ba luật sau **thay** mọi câu cũ ở dưới nói ngược lại
(luật một phần ba hình tự làm, cảnh `mk_*` vẽ lại, nhãn "hình minh họa"):

1. **Hình chính là ảnh hoặc clip thật của ĐÚNG sản phẩm hoặc sự kiện đang nói tới** (ảnh báo chí chính thức
   của hãng, ảnh Commons). Clip kho chung chung (Pixabay, Pexels) chỉ làm **phụ**, không thay hình của chính
   đề tài. **Không dùng cảnh vẽ hoạt hình, màn hình vẽ lại, sơ đồ vẽ hay hình minh họa tự vẽ** (`own=True`):
   `check.py` báo HỎNG. Không còn luật "ít nhất một phần ba hình tự làm".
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
   đang thấy sự kiện, và `research.md` ghi rõ "chung, không phải ảnh sự cố". **Không dùng hình do AI sinh ra.**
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
- **Nhãn AI khi đăng (đổi 17/12/2026 chiều):** video có hình AI giống ảnh thật (chỉ cảnh chung) thì BẬT nhãn "Thông tin về AI"; quyết định 10/12 (không bật) chỉ còn đúng cho video không có hình AI giống thật.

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
3. **Hình chính là ảnh/clip thật của đúng đề tài; không vẽ** (xem khối "Chủ chốt 16/12/2026" ở trên). Không còn
   luật một phần ba hình tự làm, không `own=True`, không `mockup.py`, không sơ đồ vẽ, không hình AI sinh.
   **Không bao giờ nhờ chủ quay hay chụp gì**: mục tiêu là AI tự dựng trọn video (chốt 13/12/2026).
   **Cảnh có người phải là người thật quay**, không vẽ hoạt hình người (chủ chê, chốt 13/12/2026).
4. **Ảnh thật, giấy phép dùng lại được, có ghi trong `assets/credits.json`.** ~~Không ảnh AI.~~ (Luật này đã bị thay: 17/12/2026 chủ cho dùng hình AI; 19/12/2026 chủ ban hành quy định AI: tìm hình có sẵn trước, AI chỉ khi không có, AI phải ra ảnh thật không 3D không tranh vẽ, Flow tối đa 90 credit mỗi ngày: xem `quy-dinh-ai-hinh-video.md`.)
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
12. **Con số credit phải chính xác** (chủ chốt 16/12/2026; từ 17/12/2026 chủ bỏ bước xin duyệt credit, chỉ còn báo số). Trước khi gen giọng, chạy
    ước tính khô cho **toàn bộ** mục giọng gồm cả thẻ cuối (ký tự × 1,15, tính theo từng mục như engine), rồi nói
    con số đó. Đặt `TTS11MAX_BUDGET` đúng mức đó làm trần, và dừng báo lại nếu engine tính vượt.
    Bộ nhớ giọng tính **theo từng mục** (cả câu `say` của một `shot`, thẻ cuối riêng): sửa một chữ là đọc lại
    cả mục (reel AI Agent sửa một câu tốn lại 667 credit), nên **chốt lời đọc xong mới gen giọng**. Mỗi lần đọc lại
    là một lần tính credit lại.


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


### Dữ kiện (`check.py` chặn)

**Mỗi câu đẩy câu chuyện đi tiếp một bước** (vì sao, rồi sao nữa), không phải mỗi câu một dữ kiện.
Cả video **tối đa 2 con số và 1 mốc năm**, và chỉ đưa năm vào khi chính năm đó là điều bất ngờ.
Con số thứ ba thường nói được bằng lời ("gần như", "chỉ bằng một gang tay").


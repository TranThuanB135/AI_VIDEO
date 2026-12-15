---
name: video-ngan
description: Dựng video ngắn 10-90 giây khổ dọc 9:16 cho Facebook Reels bằng ảnh thật có giấy phép kết hợp hoạt hình và chữ HTML (doc/reel.js), giọng 11max "Cừu Ngộ Đạo", phụ đề nung sẵn trong vùng an toàn, rồi giao vào story/out kèm title.txt. Chỉ làm đề tài giải thích công nghệ và công nghệ tương lai. Dùng khi chủ dự án yêu cầu làm reel, video ngắn, video 20-45 giây, video giới thiệu kênh, hoặc khi sửa một video ngắn đã dựng bằng bộ doc ở chế độ kind='short'.
---

# Làm video ngắn cho Reels

Cùng engine với phim tài liệu (`doc/`) nhưng chạy ở **chế độ `kind='short'`**.
Đọc `doc/README.md` mục "Video ngắn" trước khi gõ lệnh.
Mẫu để chép: **`photo-reel/`** (8 beat, 5 ảnh thật).

**Chuẩn hiện hành (chủ chốt 11/12/2026): ảnh thật + hoạt hình gắn lên ảnh + chữ HTML thiết kế rõ ràng.**
Hai video đầu chỉ có hình khối vẽ bằng mã và phụ đề nhỏ sát đáy; chủ đánh giá quá kém cả hình lẫn nội dung.
Đừng quay lại kiểu đó. Ảnh phải là **một lớp trong chuyển động** (vỡ thành hạt, soi kính phóng to, thẻ số
bật lên theo giọng), không phải chuỗi ảnh đứng yên thay nhau: Meta cấm kiếm tiền với "bản trình chiếu
hình ảnh" và "chắp ghép văn bản". Chi tiết ở `references/kiem-tien.md`.

## 0. Mặc định đã chốt với chủ dự án — không hỏi lại

- **Chỉ một bản dọc 1080×1920.**
- **Giọng "Cừu Ngộ Đạo" qua 11max.** Tốn credit: đúng **1,15 credit mỗi ký tự** lời đọc,
  khoảng **15,5 credit mỗi giây** phim xong.
- **Giao vào `story/out/<slug>_<yyyymmdd>/`** kèm `title.txt`. Không ra Desktop.
- **Không xin thích, chia sẻ** — trong lời đọc, trên màn hình, trong `title.txt`.
- **Chủ dự án không tự quay.** Đừng đề xuất cảnh chủ cầm máy quay hay xuất hiện trong hình.
- **Không bật nhãn AI** khi đăng (chốt 10/12/2026). Đã nói rủi ro một lần rồi, đừng nhắc lại.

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
   Video ngắn càng dễ bịa vì mỗi câu một dữ kiện, không có chỗ giải thích. Không chắc thì **bỏ**.
   Dữ kiện có sẵn: lấy lại từ `research.md` của các phim dài (`chip/`, `screen/`, `camera/`,
   `pin/`, `keyboard/`, `storage/`) và ghi rõ lấy từ đâu.
2. **Kiểm lại cả dữ kiện cũ trước khi dùng.** Câu văn gọn lại thì dễ sai.
3. **Ảnh thật, giấy phép dùng lại được, có ghi trong `assets/credits.json`.** Không ảnh AI.
   Ưu tiên CC0 / phạm vi công cộng. Ảnh CC BY, BY-SA được `reel.js` tự ghi tên trên khung.
4. **Ảnh và hình phải khớp câu đang đọc.** Hình trong kính phóng to là minh họa — ghi rõ trong
   `research.md`, đừng viết lời đọc như thể người xem đang nhìn thấy thật.
5. **Không báo "xong"** khi mới có kịch bản hoặc mới có hình. Phải có MP4 chạy được,
   `check.py` không còn mục HỎNG, và `fbcheck.py` không còn mục HỎNG.
6. **Claude không nghe được âm thanh** và chỉ xem được vài khung hình. Luôn nói rõ chủ dự án
   phải tự nghe và tự xem cả đoạn.
7. **Luôn dựng reel qua skill này và engine `doc/`** (`run.py`, `reel.js`) với ảnh thật có giấy phép.
   Không tự viết script vẽ riêng ngoài engine (như `make_reel_*.py` ngày 15/12): bản đó bỏ qua
   `check.py`, `fbcheck.py`, ảnh thật, và ra file không có tiếng. Engine thiếu layout thì thêm layout
   vào engine theo `references/giao-dien.md`.
8. **Chú thích (`title.txt`) dưới 380 ký tự**, tính cả dấu cách, xuống dòng, dòng nguồn, hashtag và emoji
   (emoji tính 2). Facebook chỉ tích "chú thích chất lượng cao" ở 10–400 ký tự và chưa rõ cách đếm emoji;
   một reel 15/12 dưới 400 theo cách mình đếm vẫn trượt. Đếm bằng máy, không ước bằng mắt.
   Quá dài thì bớt hashtag, rút dòng nguồn, rồi mới cắt câu giữa; giữ nguyên câu mở.
   `check.py`, `run.py` và `fbcheck.py` đều chặn trên 380.

## 3. Hỏi trước khi làm

Câu hỏi hay lời bàn ý tưởng **chưa phải** lệnh làm. Hỏi một lần cho đủ:

- Chủ đề và **một ý duy nhất** của video.
- Dài bao nhiêu giây (mặc định 30–45).
- Layout: dùng các beat đã có hay phải vẽ hình mới trong kính? Vẽ mới là phần tốn công nhất, nói trước.

Rồi **chờ chủ duyệt kịch bản**, sau đó dựng bản nháp chuyển động `python preview.py ../<ten> --video`
(không tiếng, không tốn credit) và **chờ chủ xem video** mới tạo giọng đọc. Duyệt bằng khung tĩnh đã trượt
một lần. Báo trước số credit ước tính.

Nội dung phải có: điều người xem **đang tưởng sai**, một câu **dễ nhớ**, và câu hỏi cuối **trả lời đúng tiêu đề**.

## 4. Dây chuyền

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
gần cuối mỗi beat, ghép thành `<chu-de>/out/_xem-thu.jpg`, đo sẵn độ sáng và viền đen.

**Chạy từng bước bằng `--only`**, đừng chạy một mạch, để báo chủ dự án theo mốc:
kịch bản + `research.md` → hình xem thử → thời lượng thật + credit còn lại → bảng số đo + thư mục giao.

### CPU

Chủ dự án yêu cầu CPU không quá 90%. **Luôn dựng qua `run.py`**, không gọi thẳng `render.py`,
không dựng hai video cùng lúc. (`preview.py` chỉ chụp vài khung nên nhẹ.)

## 5. Danh sách soát trước khi đưa chủ duyệt

Mở bảng khung xem thử và trả lời từng câu. Máy không đọc được chữ bị đè.

- [ ] **Khung 0 giây** đứng một mình làm ảnh bìa được: ảnh rõ, tiêu đề đọc được ở cỡ ngón tay cái.
- [ ] **3 giây đầu** có thứ chuyển động mạnh, và câu đầu đụng tới cái người xem đang có.
- [ ] Chữ không đè lên nhau, không tràn kính, không nằm ngoài vùng an toàn.
- [ ] Mỗi beat nhìn khác beat trước; không quá hai beat liền một ảnh nền.
- [ ] Thẻ số và dòng danh sách hiện **đúng lúc đọc tới**, còn đủ lâu để đọc (ít nhất 1 giây).
- [ ] Giữa bài có một lần **lật ý**; cuối bài có việc làm được ngay và một câu hỏi.

Rồi chấm thêm bảng bắt buộc dưới đây. Mục nào trượt thì sửa rồi **tự rà lại cả bảng** trước khi giao.

Đề tài và chiều sâu:
- [ ] Giải thích công nghệ hoặc công nghệ tương lai; không phải lừa đảo, hacker, tin luật, đồ gia dụng.
- [ ] Có móc thời sự trong 14 ngày, hoặc là vật người xem đang cầm trên tay.
- [ ] Đã đọc ít nhất ba loại nguồn (video, mạng xã hội, báo), ghi trong `research.md`.
- [ ] Đủ sáu điều ở mục 1: câu mở, người hoặc góc Việt Nam, vì sao và thế nào, cú lật, vật thật, đổi gì cho người xem.
- [ ] Mỗi số liệu có nguồn đọc được.

Chất lượng video của Facebook:
- [ ] 15–90 giây, 1080×1920, khung dọc, không viền.
- [ ] **Có tiếng** (ffprobe thấy luồng âm thanh); không có watermark của app hay trang khác.
- [ ] Không đăng lại nội dung đã đăng; MP4.
- [ ] Nhịp 1,5–2 giây một cảnh, không cảnh tĩnh quá 3 giây.
- [ ] Chú thích dưới 380 ký tự, không link, không câu mồi (xin thích, lưu, gửi, theo dõi, bình luận theo mẫu).

## 6. Ba cái bẫy đã gặp thật

1. **Độ sáng trung bình phải trên 45.** Ảnh nền tối cộng lớp `dim` dễ trượt. `preview.py` đo sẵn.
2. **`fbcheck.py` dò viền ở ngưỡng 24.** Mép trên và dưới tối hơn 24 ở **mọi** khung là bị báo có viền.
   Màn che trong `rlScrim` để hai mép còn nhìn thấy ảnh.
3. **Nhãn phải bám mốc từng câu**, không chia đều theo tiến độ. Số beat phải bằng số câu (dấu chấm
   của `show`), `check.py` chặn. Thẻ số hiện theo `cue`: chọn cụm từ **đủ sớm** trong câu, cụm nằm
   cuối câu thì thẻ vừa hiện đã đổi cảnh.

## 7. Chi tiết nằm ở `references/`

- `giao-dien.md` — **đọc trước khi dựng hình**: các layout beat, vùng an toàn, chữ, ảnh, cách thêm layout
- `kich-ban-ngan.md` — móc câu, một ý, khung 8 câu, `say`/`show`, `title.txt`
- `hoat-hinh.md` — viết `fx` vẽ toàn khung bằng canvas (cách cũ, chỉ khi beat không đáp ứng được)
- `kiem-tien.md` — điều kiện kiếm tiền của Meta đã đọc trang gốc, và những chỗ còn chưa biết

## 8. Còn hạn chế — phải nói thẳng mỗi lần

- **Hình trong kính phóng to** mới có bốn kiểu (`cage`, `levels`, `error`, `leak`), đều về bộ nhớ.
  Chủ đề khác phải vẽ kiểu mới.
- **Không có đoạn phim quay thật.**
- **Chưa biết Meta xếp video "ảnh thật + hoạt hình" vào đâu.** Cách biết chắc duy nhất là xem cột
  Trạng thái của từng bài trong Meta Business Suite.
- **Chưa kiểm chứng quyền dùng thương mại** của 11max và của giọng cộng đồng "Cừu Ngộ Đạo".

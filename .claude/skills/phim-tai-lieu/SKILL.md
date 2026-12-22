---
name: phim-tai-lieu
description: Dựng phim tài liệu công nghệ tiếng Việt khổ dọc 9:16 cho điện thoại từ ảnh tư liệu thật có giấy phép, giọng 11max "Cừu Ngộ Đạo", nhạc nền, phụ đề, rồi giao vào output/<chu-de>-<yyyymmdd> kèm title.txt để đăng. Dùng khi chủ dự án yêu cầu làm phim/video tài liệu về lịch sử một món đồ công nghệ (máy tính, chuột, điện thoại, màn hình...), hoặc khi sửa chữa, rút ngắn, thêm đoạn kết cho một phim đã dựng bằng bộ doc.
---

# Làm phim tài liệu công nghệ

Engine ở `doc/`. Mỗi phim là một thư mục chủ đề `<tên>/` chỉ gồm
`script.py` + `title.txt` + `assets/` + `research.md` (file tạm ở `build/`, không theo git). Đọc `doc/README.md` trước khi gõ lệnh.

**Mặc định đã chốt với chủ dự án (07/12/2026), không hỏi lại:**
- **Chỉ một bản dọc 1080×1920** cho điện thoại. Chỉ dựng ngang (`--ngang`) khi chủ yêu cầu.
- **Giọng "Cừu Ngộ Đạo" qua 11max** (mặc định của `docfilm.py`, tốc độ 1.0). Tốn credit.
- **Giao hàng vào `output/<chu-de>-<yyyymmdd>/`** kèm `title.txt` (từ 13/12/2026; trước đó là `story/out/`). Không chép ra Desktop.
- **Không xin thích, chia sẻ** trong lời đọc, trên màn hình hay trong `title.txt`.
- **Không câu mồi tương tác** (chủ chốt 16/12/2026, cùng luật với reel `video-ngan` luật 10): không hỏi để người xem trả lời, không đòi
  bình luận, thả tim, chia sẻ, tag; **không 👇**; lời đọc, thẻ cuối và `title.txt` **kết bằng câu chốt, không kết bằng dấu hỏi**.
  `run.py` và `check.py` chặn cho cả phim dài. Câu hỏi mở đầu phim vẫn được; câu cuối là một câu khẳng định (quay lại ý của câu hỏi mở đầu).
- **Nguồn dữ kiện cùng luật 11 với reel** (xem `video-ngan/SKILL.md`): T, D, S; chỉ T được vào lời đọc, chú thích, tiêu đề.
- **Chủ dự án không tự quay.** Đừng đề xuất cảnh chủ phải cầm máy quay hay xuất hiện trong hình.
- **Không bật nhãn AI** khi đăng (chốt 10/12/2026), dù lời đọc là giọng máy.

**Làm video ngắn hay reel thì dùng skill `video-ngan`, không dùng skill này.** Video ngắn chạy
cùng engine nhưng ở chế độ `kind='short'`, hình là ảnh thật + hoạt hình + hình tự làm,
và có bộ luật riêng về đề tài, móc câu, thời lượng, độ sáng, viền.

Chi tiết nằm ở `references/`:
- `kich-ban.md` — cách viết kịch bản, nhịp, cách phân biệt sự thật / thử nghiệm / dự đoán
- `anh-tu-lieu.md` — tìm ảnh Commons, giấy phép, cách soát ảnh lạc đề
- `kiem-chung.md` — các ngưỡng đo và ý nghĩa từng con số

## 0. Luật không được phá

1. **Không bịa.** Mốc thời gian, tên người, con số đều phải có nguồn công khai, ghi vào `research.md`
   kèm URL. Không chắc thì **bỏ khỏi kịch bản**, đừng đoán.
2. **Ảnh phải là hiện vật thật.** Không dùng ảnh do AI sinh để thay ảnh tư liệu lịch sử.
   Không dùng thẻ chữ tự dựng làm ảnh. Chỉ nhận giấy phép cho phép dùng lại.
3. **Ảnh phải khớp lời đọc.** Không tìm được ảnh đúng thì **sửa lời đọc cho khớp ảnh đang có**,
   tuyệt đối không chiếu một đằng nói một nẻo.
4. **Phân biệt rõ** cái đã có thật, cái đang trong phòng thí nghiệm, và cái mới là dự đoán.
   Nói thẳng khi một chuyện còn đang tranh cãi.
5. **Không báo "xong"** khi mới có kịch bản hoặc mới có ảnh. Phải có file MP4 chạy được
   và `check.py` **không còn mục HỎNG**. Việc chưa làm được phải nói thẳng.
6. **Nhạc nền luôn nhỏ hơn giọng đọc** (cổng kiểm chứng đòi chênh ít nhất 8 dB).

## 1. Hỏi chủ dự án trước khi làm

Câu hỏi hay lời bàn ý tưởng **chưa phải** lệnh làm. Chỉ bắt tay khi được giao rõ. Hỏi một lần cho đủ:

- Chủ đề và góc nhìn.
- Phim dài bao nhiêu (8–9 phút ≈ 1.900 từ, khoảng 10.000 credit; ngắn hơn thì tốn ít hơn tương ứng).
- Thẻ cuối hiện **tên kênh gì** (hiện đang dùng `brand='Dealy'`, `site='dealy.com.vn'`).

## 2. Dây chuyền

```sh
cd doc
python run.py ../<ten>                  # chạy tất cả: chỉ bản dọc, xong tự giao hàng
python run.py ../<ten> --only audio     # một bước: media|audio|srt|video|check|deliver
```

Thứ tự bên trong: `fetch_media` → `build_audio` → `make_srt` → `render --vert` → `check` → giao hàng.
Trước khi gửi giọng đọc, `run.py` chặn nếu thiếu `title.txt` hoặc có câu xin thích/chia sẻ.

**Mốc báo cáo** (báo ngay khi xong mỗi mốc, đừng im lặng cả tiếng):
1. Kịch bản + `research.md` có nguồn + `title.txt` xong → gửi chủ dự án đọc, **chờ đồng ý** rồi mới
   tạo giọng đọc (tốn credit) và dựng hình (tốn giờ máy). Báo trước số credit ước tính.
2. Ảnh tải xong → chạy `--sheet` rồi **tự xem bằng mắt**, báo ảnh nào phải thay.
3. Âm thanh xong → báo thời lượng thật và số credit còn lại.
4. Dựng xong → báo bảng số đo của `check.py` và đường dẫn thư mục đã giao.

**Muốn đúng các mốc trên thì chạy từng bước bằng `--only`**, đừng chạy một mạch.

### CPU và nhiệt

Chủ dự án yêu cầu CPU không quá 90% (đã từng ngửi thấy mùi cháy khi dựng).
`run.py` tự giới hạn 2/3 số luồng, ưu tiên thấp, và `render.py` chỉ mở 2 trình duyệt.
**Luôn dựng qua `run.py`**, không gọi thẳng `render.py`, không dựng hai phim cùng lúc.
Dựng một phim 9 phút mất khoảng 25–35 phút: chạy nền.

### `title.txt`

Viết ở `<ten>/title.txt`, dán thẳng lên Facebook được:

```
<Tiêu đề, chữ khóa của chủ đề nằm ngay đầu> #tag1 #tag2 #tag3

<2–4 dòng mô tả, chỉ nêu điều có trong phim và có trong research.md>

<Câu chốt của phim, khẳng định, không hỏi người xem, không 👇>

#tag4 #tag5
```

**Cả file dài 10–380 ký tự** (kể cả hashtag, xuống dòng; emoji tính 2; ngưỡng ở `doc/quydinh.py`): Facebook chấm "chú thích chất lượng cao"
ở 10–400 nhưng một reel dưới 400 theo cách đếm của mình vẫn trượt. Thường chỉ đủ chỗ cho tiêu đề, 1–2 câu mô tả, câu chốt và hashtag.
Tối đa **5 hashtag**, không link, ít chữ viết hoa, không xin thích/chia sẻ. Nội dung có giá hoặc liên kết
tiếp thị thì ghi ngày lấy giá và nói rõ là có liên kết tiếp thị.

### Kiểm trước khi đăng

Bước `deliver` tự chạy `fbcheck.py` (9 mục chất lượng của Facebook + luật chú thích). Với video làm ngoài
dây chuyền: `python fbcheck.py <thư mục có 1 mp4 và title.txt>`. Còn mục HỎNG thì chưa được đăng.
Thư mục giao hàng có đuôi `-done` là chủ dự án đã đăng: không sửa file trong đó.

**Nói thẳng với chủ dự án:** Chính sách kiếm tiền của Meta (mới thấy qua trích dẫn tìm kiếm ngày 10/12/2026,
chưa mở được trang gốc) không cho kiếm tiền với "slideshow" — video chủ yếu là ảnh tĩnh nối tiếp nhau.
Phim dựng bằng engine này có nguy cơ bị xếp vào loại đó. Video nhắm kiếm tiền cần hình chuyển động tự làm
hoặc cảnh tự quay.

### Giao hàng

```
output/<chu-de>-<yyyymmdd>/     # tên thư mục chủ đề + ngày dựng
  <slug>.mp4      bản dọc
  <slug>.srt
  title.txt
  info.txt        dựng lúc nào, giọng gì, dài bao nhiêu, commit nào
output/<chu-de>-<yyyymmdd>-2/   # dựng lại trong ngày: thư mục mới, không đè bản trước
output/_nhap/<chu-de>/          # bản nháp và bảng xem thử của preview.py
```

Thư mục giao cũ `story/out/` vẫn được `fbcheck.py` đọc để chặn đăng lại. Đổi chỗ `output/` bằng biến
môi trường `DOC_OUTPUT`. Mọi đường dẫn nằm trong `doc/paths.py`.

Chỉ giao khi `check.py` không còn mục HỎNG. Sau đó cập nhật `VIDEOS.md`.

## 3. Chia việc cho sub-agent

Dây chuyền này có một khâu chậm và chia được: **tìm + kiểm chứng tư liệu**. Commons trả ảnh rất chậm
(~1 ảnh/phút từ máy này) và việc kiểm chứng mốc lịch sử là đọc web thuần tuý.

**Chia được (chạy song song, mỗi agent một chương):**
- *Agent tư liệu*: với danh sách khóa ảnh của chương N, tìm trên Wikimedia Commons bằng
  `python fetch_media.py <chu-de> --search "..."`, trả về **tên file chính xác + giấy phép + lý do khớp
  lời đọc**. Không cho agent tự sửa `script.py`.
- *Agent kiểm chứng*: với các mốc của chương N, tìm nguồn công khai, trả về **URL + câu trích**,
  và nói rõ mốc nào **không kiểm chứng được** để bỏ khỏi kịch bản.

**Không chia được:**
- Dựng hình. Một máy; chạy hai bản dựng cùng lúc sẽ giẫm nhau và làm nóng máy.
- Giọng đọc 11max: chạy một tiến trình duy nhất, chạy song song dễ gửi trùng và trả tiền hai lần
  (`prefill.py` từ chối 11max).
- Viết kịch bản. Một người viết thì mạch truyện mới liền; chia 5 chương cho 5 agent ra 5 bài rời rạc.

Kết quả của agent **phải tự kiểm lại** trước khi dùng: mở ảnh ra xem, mở nguồn ra đọc.

## 4. Cổng kiểm chứng

```sh
python run.py ../<ten> --only check            # khổ dọc
```

Phải **không còn mục HỎNG** mới được báo xong. Ý nghĩa các ngưỡng ở `references/kiem-chung.md`.
Ngoài ra luôn **tự xem** ít nhất 4 khung hình (mở đầu, một cảnh giữa, thẻ chương, thẻ cuối) —
máy đo được độ sáng nhưng không đọc được chữ bị chữ khác đè lên.

## 5. Nói thật khi báo cáo

Luôn liệt kê phần chưa làm được. Hiện tại luôn còn hai điều:
- **Không có đoạn phim quay thật**, chỉ ảnh tĩnh có chuyển động camera.
- **Quyền dùng thương mại của 11max và của giọng cộng đồng "Cừu Ngộ Đạo" chưa được kiểm chứng**
  (edge-tts cũng vậy).

Và nói rõ: Claude **không nghe được âm thanh**, chỉ đo được phổ tần và mức âm lượng.
Chủ dự án phải tự nghe.

## 6. Bẫy kỹ thuật

- **Không dùng heredoc trong Bash** cho nội dung có tiếng Việt hoặc dấu gạch chéo ngược —
  `\n` trong chuỗi Python bị nuốt thành xuống dòng thật, hỏng cú pháp. Dùng Write/Edit.
- 11max tự nhận ra lời đọc đã đổi và chỉ tính tiền cảnh đổi; **đừng xóa `<chu-de>/build/tts11max/`**.
  Khóa ở `Keys/key.txt`: không in, không chép đi đâu.
  (Với edge-tts, đổi `rate`/`voice` thì phải xóa `vo_*.mp3` và `vo_*.mp3.json`.)
- Khung hình chiếm nhiều đĩa (~5 GB cho 12.000 khung). Xong việc thì xóa `frames*`, giữ lại
  `vo_*.mp3` và `timeline.json` để lần sau chạy nhanh.
- Dựng lại gần như **không tốn token** — Chrome và FFmpeg chạy trên máy. Tốn kém nằm ở khâu
  tìm và **xem** ảnh (mỗi ảnh Claude xem tốn ~1.500 token). Ghép bảng ảnh rồi xem một lần
  thay vì xem từng ảnh.

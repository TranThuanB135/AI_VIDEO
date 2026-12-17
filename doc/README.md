# Engine phim tài liệu

Bộ dựng phim tài liệu dùng chung. Mỗi phim là **một thư mục chủ đề** chỉ gồm kịch bản và ảnh;
toàn bộ phần dựng hình, giọng đọc, nhạc, phụ đề và kiểm chứng nằm ở đây.

```
doc/          <- engine (chỗ này)
keyboard/     <- chủ đề 1: Hành trình của bàn phím
  script.py                   kịch bản + cấu hình + danh sách ảnh
  assets/                     ảnh tải về + credits.json (nguồn, giấy phép)
  research.md                 kiểm chứng từng mốc lịch sử
  build/                      file tạm, không cần mở (không theo git)
    ban-dung/                 .srt và .mp4 vừa dựng, trước khi giao
    tts11max/                 giọng 11max đã trả tiền, ĐỪNG XÓA
output/       <- MỌI THỨ CẦN MỞ (không theo git)
  _nhap/keyboard/             nhap.mp4 + xem-thu.jpg của preview.py
  keyboard-20261213/          một lần dựng xong: <slug>.mp4, <slug>.srt, title.txt, info.txt
  keyboard-20261213-2/        dựng lại trong cùng ngày, không đè bản trước
```

Mọi đường dẫn nằm trong `paths.py`. Muốn `output/` ở ổ khác thì đặt biến môi trường
`DOC_OUTPUT` (PowerShell: `$env:DOC_OUTPUT = "D:\Video\output"`).

## Dựng một video hoàn chỉnh có tiếng trên máy Windows

Cài một lần (PowerShell):

```powershell
winget install Gyan.FFmpeg            # mở lại cửa sổ PowerShell sau khi cài
cd C:\Users\<ban>\source\repos\AI_VIDEO\doc
pip install -r requirements.txt       # edge-tts, playwright, pillow, numpy
```

Chrome hoặc Edge cài sẵn là đủ, không cần `playwright install`. Rồi mỗi video:

```powershell
git pull
python tai_nguyen.py ..\<ten-reel> --du-hinh  # trước khi viết lời: đủ hình chưa (THIẾU HÌNH thì đổi đề tài)
python tai_nguyen.py ..\<ten-reel> --gemini   # in câu lệnh cho ảnh Gemini (nếu có), tạo xong lưu vào assets\gemini\
python tai_nguyen.py ..\an-danh-reel --tat-ca   # vẽ hình code + tải ảnh Commons + nhập ảnh Gemini + clip kho -> mở assets\_sheet.jpg xem
python preview.py ..\an-danh-reel --video   # nháp không tiếng, không tốn credit -> output\_nhap\an-danh-reel\nhap.mp4
python run.py ..\an-danh-reel               # giọng + phụ đề + dựng + kiểm + giao -> output\an-danh-reel-<ngày>\
```

Hình của reel khai trong `<chu-de>\tai-nguyen.json` (mẫu `mau-tai-nguyen.json`; luật ở `nguon_hinh.py`). Từ 17/12/2026
chỉ còn một hướng: chọn đề tài theo hình. `"cau"` là kế hoạch hình từng câu; hình chính là ảnh Commons đúng tệp
(`"file"`), hình vẽ bằng code (`"nguon": "code"`, `mockup.py`) hoặc hình AI (`hinh_ai.py`, `tao_hinh.py`; nguồn chính cho minh họa, không làm bằng chứng; hình AI mặc định giống ảnh thật, chỉ cảnh chung, và khi đăng phải BẬT nhãn AI, xem QUY-TRINH.md). Clip Pixabay/Pexels chỉ làm phụ. Clip Pexels/Pixabay cần khóa
API miễn phí trong `Keys\pexels.txt`, `Keys\pixabay.txt` (thiếu thì chỉ tìm ở Commons). `preview.py` và
`run.py` tự gọi bước này và dừng trước khi tốn credit nếu còn thiếu hình. Clip nằm ở
`<chu-de>\assets\clips\` (không theo git); `render.py` tự tách khung bằng FFmpeg (`clips.py`).

Cảnh có người dùng clip người thật: `tai_nguyen.py <chu-de> --xem <khoa>` ghép bảng ứng viên,
`--chon <khoa> <so>` tải một clip. Bộ tìm chờ giữa các lần gọi và đệm kết quả 24 giờ (`.cache\`).
Giữa hai hình, `reel.js` tự mờ chồng 0,3 giây.

`run.py` làm hết: giọng đọc, nhạc nền, phụ đề, dựng 1080x1920, `check.py`, rồi giao vào `output\`
và tự chạy `fbcheck.py`. Giọng mặc định là Cừu Ngộ Đạo qua 11max (tốn credit, cần `Keys\key.txt`).
Muốn giọng máy edge-tts miễn phí thì phải đặt cả `voice='vi-VN-NamMinhNeural'` lẫn `giong_mien_phi=True`
trong `conf()`; thiếu cờ đó `run.py` dừng trước khi dựng.
Đăng xong thì đổi tên thư mục thêm `-done` để `fbcheck.py` chặn đăng lại.

## Chạy

```sh
cd doc
python run.py ../keyboard                 # cả dây chuyền: CHỈ khổ dọc 1080x1920, rồi giao hàng
python run.py ../keyboard --only audio    # một bước: media|audio|srt|video|check|deliver
python run.py ../keyboard --ngang         # thêm khổ ngang, chỉ khi được yêu cầu
```

- Chủ đề cần có `title.txt` (dòng 1 là tiêu đề ngắn, rồi mô tả, tối đa 5 hashtag, không link, không xin thích/chia sẻ). Ngưỡng độ dài, số hashtag và thời lượng reel nằm ở một file: `quydinh.py`.
- Giao hàng: `output/<chu-de>-<yyyymmdd>/` gồm video, phụ đề, `title.txt`, `info.txt`.
  Dựng lại trong ngày thì ra `-2`, `-3`, không đè. Giao lại đúng bản cũ thì không tạo thư mục thừa.
  Video giao trước 13/12/2026 nằm ở `story/out/`: `python chuyen_output.py` in ra sẽ chuyển gì,
  `python chuyen_output.py --chuyen` chuyển thật sang `output/` (không đè, giữ đuôi `-done`, sửa link trong VIDEOS.md).
- `run.py` giới hạn 2/3 số luồng CPU và ưu tiên thấp; số trình duyệt đổi bằng `DOC_WORKERS` (mặc định 2).

Xem thử hình **trước khi tốn credit giọng đọc**:

```sh
python preview.py ../intro                   # 9 khung rải đều -> output/_nhap/intro/xem-thu.jpg
python preview.py ../intro --video           # nháp chuyển động không tiếng -> output/_nhap/intro/nhap.mp4
python preview.py ../intro --at 2,7,12       # xem đúng mấy giây đang nghi
python preview.py ../intro --n 16
```

`preview.py` tự dựng `timeline.json` + `cfg.json` GIẢ từ `script.py` (ước thời lượng theo số từ)
nên **không gửi gì lên 11max**. Bố cục, màu và hình động đúng như bản thật; chỉ mốc phụ đề là gần đúng.
Nó đo sẵn hai ngưỡng hay làm hỏng bản dựng thật: độ sáng trung bình > 45 (cổng của `check.py`)
và hai mép sáng hơn 24 (ngưỡng dò viền của `fbcheck.py`).

Ảnh minh họa AI (khi Commons không có ảnh hợp), cần khóa `GEMINI_API_KEY` đặt bằng `setx`:

```sh
python tao_hinh.py ../keyboard c3_chip "a glowing silicon chip on a dark desk, macro"
python tao_hinh.py ../keyboard --file ../keyboard/hinh_ai.json   # {"khoa": "mô tả", ...}
python tao_hinh.py ../keyboard c3_chip "..." --nhap --lai         # nháp rẻ, làm lại
python tao_hinh.py ../keyboard --file ../keyboard/hinh_ai.json --batch   # nửa giá, chờ tới 24 giờ
```

Ảnh ra `assets/<khóa>.jpg`, nguồn ghi vào `credits.json` là ảnh AI. Không cho AI viết chữ trong ảnh.
Ảnh AI mặc định giống ảnh thật (chỉ cảnh chung) nên khi đăng phải bật nhãn "Thông tin về AI" (QUY-TRINH.md mục "Hình AI"); ảnh kiểu tranh phẳng (`--tranh`) không bắt buộc.

Từng bước chạy riêng được:

```sh
python fetch_media.py ../keyboard            # tải ảnh Commons theo media() trong script.py
python fetch_media.py ../keyboard --sheet    # ghép bảng ảnh để XEM LẠI BẰNG MẮT
python fetch_media.py ../keyboard --redo c4_rgb,c5_vr      # tải lại ảnh lạc đề
python fetch_media.py ../keyboard --search "từ khóa"       # tìm thử trên Commons
python build_audio.py ../keyboard <lam-viec>
python prefill.py ../keyboard <lam-viec> 0 3               # chạy 3 cửa sổ cho nhanh
python render.py ../keyboard <lam-viec> [--vert] [--preview 10,60,120]
python make_srt.py <lam-viec> ../keyboard/build/ban-dung/keyboard.srt
python check.py ../keyboard <lam-viec> [--vert]            # CỔNG KIỂM CHỨNG
```

Cần: FFmpeg, Chrome và `pip install -r requirements.txt` (edge-tts, playwright, pillow, numpy).

- **Windows:** `winget install Gyan.FFmpeg`; Chrome hoặc Edge cài sẵn là được.
- **Linux / macOS / máy chủ đám mây:** FFmpeg trong PATH (`apt install ffmpeg`). Không có Chrome thì
  `python -m playwright install --with-deps chromium`, `render.py` tự dùng Chromium của Playwright.
- Chọn tay trình duyệt: đặt biến `DOC_CHROME=<đường dẫn>`.
- Giới hạn CPU (2/3 số luồng, ưu tiên thấp) chạy trên cả Windows và Linux; macOS chỉ hạ ưu tiên.

## Giọng đọc 11max (mặc định, TỐN CREDIT)

Mặc định là giọng "Cừu Ngộ Đạo" qua 11max. Muốn giọng khác thì đặt trong `conf()`:

```python
voice='11max:minimax:<voice_id>',   # 11max:<provider>:<voice_id>
tts_model='speech-2.8-hd',          # mặc định
tts_speed=1.0,                      # thay cho `rate`; `rate` không có tác dụng với 11max
```

Chip đang dùng giọng "Cừu Ngộ Đạo": `4a8dd237-7f2d-4419-a48a-cfd6bfd1f914`.

- **Khóa:** `Keys/key.txt`, có dòng `Key: sk_...`. Thư mục này nằm trong `.gitignore`;
  không chép khóa đi đâu khác. Mã chỉ gửi khóa tới `https://api.11max.id.vn`.
- **Tiền:** khoảng 1,15 credit mỗi ký tự lời đọc (chip ~9.600). Trước khi gửi, `build_audio` in số cần và
  số dư. Trần gửi mới mỗi lần chạy là 13.000, đổi bằng biến môi trường `TTS11MAX_BUDGET`.
- **Không trả hai lần:** bản đọc nhớ ở `<chu-de>/build/tts11max/` theo nội dung + giọng + thiết lập
  (không theo git, **đừng xóa** nếu không muốn trả lại). Đổi chữ cảnh nào thì chỉ cảnh đó tính tiền;
  không cần xóa `vo_*.mp3`. Task đã được nhận mà đứt giữa chừng thì chạy lại sẽ hỏi tiếp task cũ.
  Máy chủ xóa file sau 24 giờ nên mã tải về ngay.
- **Mốc phụ đề chỉ chính xác theo CÂU.** 11max không cho mốc từng từ; trong mỗi câu, mốc từng từ được
  chia theo tỉ lệ độ dài nên chữ tô sáng có thể lệch giọng một chút, nhất là ở câu dài.
  Chữ chỉ có trong `show` mà không đọc trong `say` sẽ mượn thời gian của vài từ kế bên.
- Không dùng `prefill.py` với 11max (chạy song song dễ gửi trùng).
- **Chưa kiểm chứng điều khoản dùng thương mại** của 11max và của giọng cộng đồng đang chọn.

## Viết một chủ đề mới

Tạo `<ten>/script.py`:

```python
from docfilm import conf, media, card, sc, outro

conf(title='...', sub='...', era=(1930, 2045),
     marks=[1945, 1971, 1981, 2007, 2026],
     rate='+16%', brand='Dealy', site='dealy.com.vn', logo='dealy-logo.svg',
     cta=['Viết câu trả lời của bạn ở phần bình luận'], follow='THEO DÕI KÊNH')

media({'c1_eniac': ['File:ENIAC Penn1.jpg', 'ENIAC computer 1946']})

card('title', 0, 'lời đọc mở đầu...', title='TÊN PHIM', kicker='PHIM TÀI LIỆU CÔNG NGHỆ',
     sub='...', era='1930 — 2026', media=['c1_eniac', '...'], year_pos=1930)
card('chapter', 1, 'Giai đoạn một. ...', title='...', kicker='GIAI ĐOẠN MỘT', media=[...], year_pos=1945)
sc(1, 'GIAI ĐOẠN 1 · ...', '1946', 'ENIAC', 'chú thích dưới tên',
   'lời đọc của cảnh...', ['dữ kiện 1', 'dữ kiện 2', 'dữ kiện 3'],
   ['c1_eniac', 'c1_eniac2'], 1946)
outro('câu chốt của phim, khẳng định, không hỏi...', title='Dealy', sub='ý chính của phim', media=[...])
```

Rồi copy logo vào `<ten>/assets/`, viết `<ten>/title.txt` và chạy `python run.py ../<ten>`.

## Video ngắn (10–140 giây)

```python
from docfilm import conf, shot, outro
conf(kind='short', title='...', era=(2025, 2026), marks=[])
shot('lời đọc...', fx='teardown')
outro('lời đọc kết...', title='Dealy', kicker='...', sub='...')
```

`kind='short'` **ẩn** HUD, thanh thời gian lịch sử, nhãn hiện vật, khối dữ kiện và dòng nguồn ảnh —
video 25 giây không có chỗ cho chúng. Thẻ cuối để trong suốt nên hình động vẫn chạy phía sau;
đuôi mờ về đen rút từ 1,6 giây xuống 0,5 giây.

Cổng kiểm chứng đổi theo: không đòi 8 mục mà đòi **thời lượng 10–140 giây** (ngưỡng ở `quydinh.py`; dưới 10 giây
Facebook không tính tiền), không đòi khối dữ kiện mà đòi **cảnh nào cũng có hình**, và bỏ
qua bảng ảnh khi phim không dùng ảnh tư liệu. Các cổng còn lại giữ nguyên, kể cả **độ sáng
trung bình phải trên 45** — hình động nền tối sẽ trượt y như ảnh không nạp được.

### Beat ảnh thật (mặc định)

`shot(..., beats=[...])` và `outro(..., beats=[...])`: mỗi câu một layout gồm ảnh thật, hoạt hình gắn
lên ảnh và chữ HTML trong vùng an toàn của Reels. Mã ở `reel.js`, hướng dẫn ở
`.claude/skills/video-ngan/references/giao-dien.md`, mẫu ở `photo-reel/`.
`check.py` đòi số beat bằng số câu. `build_audio.py` tự chèn tiếng vút ở mỗi lần đổi beat.

### `fx='teardown'`

Chiếc điện thoại tách thành bốn lớp: kính màn hình → con chip → cụm camera → viên pin.
Vẽ toàn khung bằng canvas, **không dùng ảnh tư liệu**. Nhãn lớp bám theo **mốc từng câu**
của lời đọc (`tdSlot`), nên bốn câu đầu phải theo đúng thứ tự bốn lớp đó; câu thứ năm
trở đi là nhịp kết, sáng đều cả bốn lớp.

Ví dụ đầy đủ: `intro/`.

## Quy ước bắt buộc

- `say` là chuỗi cho **giọng đọc**: số phải viết bằng chữ ("một nghìn tám trăm bảy mươi tư"),
  không thì máy đọc sai. `show` là chuỗi hiện làm **phụ đề**, viết bằng chữ số.
  `check.py` chặn nếu `say` còn chữ số.
- Mỗi cảnh nên có **2 ảnh** để có chuyển cảnh mờ chồng; 1 ảnh thì hình ì hơn.
- Thẻ mở đầu nên có **5–6 ảnh** chạy lần lượt — 30 giây đầu mà đứng hình thì người xem bỏ đi.
- Đổi `rate` hoặc `voice` thì **phải xóa `vo_*.mp3` và `vo_*.mp3.json`** trong thư mục làm việc,
  không thì vẫn dùng bản đọc cũ mà tưởng đã đổi. (Áp dụng cho edge-tts; 11max tự nhận ra thay đổi.)

## Năm bẫy đã gặp thật

1. **Ảnh biến mất khi dựng song song.** 4 trình duyệt cùng tải ảnh làm nghẽn hàng đợi mặc định của
   `ThreadingTCPServer` (5). Ảnh hỏng âm thầm, cho ra khung hình chỉ có chữ trên nền tối, mà bản
   `--preview` một tiến trình thì vẫn đúng nên rất dễ bỏ sót. Đã sửa: hàng đợi 256, nạp ảnh
   **tuần tự + thử lại 6 lần**, `window.__loadError` làm `render.py` dừng hẳn.
   `check.py` còn đo độ sáng trung bình: dưới 45 là ảnh không nạp được.
2. **Ảnh không khớp lời đọc.** Đoán tên file trên Commons sai rất nhiều, tìm theo từ khóa dễ ra ảnh lạc đề
   (tranh tôn giáo cho "bản chép tay", con tem cho "ngòi bút", Remington No. 1 cho cảnh nói No. 2).
   Bắt buộc `--sheet` rồi **xem lại bằng mắt** cả bộ. Ảnh nào không có thì **sửa lời đọc cho khớp ảnh**,
   đừng chiếu ảnh sai.
3. **Nhạc nền nghe như "o o o o" suốt phim.** Bản đầu có tiếng trống 62 Hz đều nhịp cộng bè trầm sine
   kéo dài. Nay là nốt gảy tắt dần, đặt thưa và không đều. `check.py` chặn nếu năng lượng dưới 100 Hz
   vượt 3 %.
4. **Khổ dọc cắt mất chủ thể.** Cắt ảnh ngang cho đầy 9:16 làm mất hơn nửa bề ngang. Khổ dọc thu ảnh vừa
   **chiều ngang** khung, phía sau là chính ảnh đó phóng to làm nền mờ.
5. **Wikimedia chặn tải FILE GỐC (429), chỉ cho bản thu nhỏ — và cỡ cho phép khác nhau tùy từng file.**
   MediaWiki chỉ dựng bản thu nhỏ khi ảnh gốc **rộng hơn** cỡ mình xin, nên mọi ảnh gốc hẹp hơn 1920 px
   rơi về link file gốc rồi bị chặn. Tệ hơn: khi xin một cỡ chưa dựng, API vẫn trả `thumbwidth` đúng
   bằng cỡ mình xin **nhưng `thumburl` lại là link file gốc** — tin vào `thumbwidth` là mắc bẫy.
   Tự ghép link `/thumb/<w>px-` cũng không xong: máy chủ trả 400 "Use thumbnail sizes listed on…",
   và với một file đo thật thì chỉ 120, 250, 960 px là dùng được, còn 640/800/1024/1200 đều bị từ chối.
   Đã sửa: **chỉ tin link có `/thumb/`**; nếu không có thì hỏi API lần lượt 1920 → 1600 → 1280 → 1024
   → 960 → 900 và lấy cỡ đầu tiên trả về link `/thumb/` thật. Mọi lần tải đều giãn nhịp 0,45 giây và
   thử lại 3 lần khi gặp 429.

## Còn hạn chế

- **Phim dài chỉ có ảnh tĩnh**, không có đoạn phim quay thật. Tải video từ YouTube vi phạm điều khoản.
  Chính sách kiếm tiền của Meta cấm "bản trình chiếu hình ảnh" (nội dung chủ yếu là ảnh tĩnh
  phát liên tục) — đó là lý do có `kind='short'` và các `fx` vẽ hình động thật.
- **`edge-tts` chưa có giấy phép thương mại rõ ràng.** Muốn phát hành công khai phải đổi hàm `synth`
  trong `build_audio.py` sang Azure Speech (giữ đúng giọng `vi-VN-NamMinhNeural`, ~15 USD/1 triệu ký tự,
  miễn phí 0,5 triệu/tháng), Google Gemini TTS hoặc FPT.AI.

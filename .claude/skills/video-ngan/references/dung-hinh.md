# Dựng hình cho reel (kỹ thuật)

> **Thay đổi 17/12/2026 (chủ: "tôi không quay cái nào hết"):** mọi chỗ dưới đây đòi "hình thật của đúng đề tài", "không hình tự vẽ (own=True)", "giây 0 có tay/mặt người thật" hay "không có hình thật thì bỏ đề tài" **không còn bắt buộc**. Chọn nguồn hình theo bảng ở `QUY-TRINH.md` mục "Hình": sản phẩm, sự kiện có thật dùng hình chính thức; giao diện app dùng ảnh trang trợ giúp hoặc mockup; còn lại hình AI là nguồn chính, kể cả 3 giây đầu. Không bao giờ yêu cầu chủ quay hay chụp.

Tách từ `SKILL.md` cũ ngày 17/12/2026. Phần này là **kỹ thuật hình**: 3 giây đầu, nhịp cắt, hình chứng minh, tải hình,
clip người, chuyển cảnh, bẫy đã gặp. Vẫn đúng, trừ chỗ ghi **[17/12: đã đổi]**:

- Trong bảng "3 giây đầu" và "Công thức video viral": **giây 0 có tay/mặt người thật**, **câu 1 theo ba kiểu**, **đáp án ở hai
  phần ba**, **sau đáp án 1–3 câu**, **số lớn quy ra vật quen**, **không lời chào** không còn là luật chặn. `check.py` in chúng ở
  mục "GỢI Ý". Giây 0 nên là **chính vật của câu 1** (đánh `vat=True` trên cut đầu) hoặc người thật đang làm (`nguoi=True`).
- Luật payoff 2 giây đầu vẫn là gợi ý như cũ. Luật "mời thử" đã bỏ.
- Hình AI: xem `QUY-TRINH.md` mục "Hình AI" (chỉ minh họa, không giả làm vật thật).
- **Không ảnh chụp trang web, tài liệu toàn chữ làm hình** (chủ chốt 18/12/2026): người xem phải thấy cảnh đúng nội dung câu (clip kho, ảnh sản phẩm thật của hãng, ảnh AI giống thật). Nguồn kiểm chứng ghi ở `research.md` và chú thích, không đưa lên hình.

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
| **Giây 0 là hình đang chuyển động** | hình đầu là đoạn video hoặc mockup, không phải ảnh tĩnh, không `static=True` |
| **Giây 0 có tay hoặc mặt người thật** | cut đầu là `clip` quay thật (không `own=True`) và có `nguoi=True`. Người vẽ không tính (luật "người thật quay") |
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
| **Khung đầu là hành động thật**, không logo; **chữ to ngắn chứa kết quả được có từ 19/12/2026** (chủ: "Sửa luật") | beat 1 ĐƯỢC có `head` (một dòng, tối đa 4 tiếng, có kết quả hoặc con số, hiện từ giây 0 cho người tắt tiếng); trước 19/12/2026 luật là "beat 1 không `head`, `kick`, `label`" (luật 13/12/2026). Lời chào "Chào các bạn," ở câu 1 vẫn bắt buộc (luật 18/12/2026) |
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


### Cắt nhiều hình trong một câu

Mỗi câu vẫn là **một beat**; beat có `cuts` thì chiếu lần lượt các hình trong câu đó:

```python
dict(k='may', head='Google [[vẫn thấy]]',          # chữ của beat đứng suốt câu, không nhảy ở mỗi cut
     cuts=[dict(clip='ms_az_card'),                 # cut đầu bắt đầu cùng câu (ảnh/clip thật)
           dict(clip='st_ms_switch', at='không lưu')])  # bắt đầu khi đọc tới "không lưu"
```

Mỗi cut có đúng một trong hai: `clip='khoa'` (đoạn video `assets/clips/khoa.mp4`, `render.py` tự tách
khung bằng FFmpeg; `ss=giây` để bỏ đoạn đầu) hoặc `img='khoa'` (ảnh tĩnh, tối đa 1,5 giây). Thêm
`own=True` cho hình tự làm, `archive=True` cho ảnh tư liệu. Cả câu chỉ một đoạn video thì để `clip='khoa'`
ngay trên beat. Không tìm thấy cụm `at` thì cut được chia đều trong câu.

### Hình tự động: `tai-nguyen.json` (không ai phải quay)

Mọi hình của reel khai trong `<ten>/tai-nguyen.json`, mỗi mục một khóa (xem `an-danh-reel/tai-nguyen.json`):

- **`"nguon": "mockup"`** + `"canh"` (**ĐÃ BỎ cho reel mới từ 16/12/2026**, `check.py` báo HỎNG hình tự vẽ; phần này chỉ còn
  để đọc các reel cũ): giao diện điện thoại vẽ lại hoặc sơ đồ động, dựng bằng
  `doc/mockup.py` (Pillow, không cần trình duyệt), (từ 19/12/2026 không gắn nhãn "Hình minh họa" lên video). `python mockup.py --list`
  xem các cảnh có sẵn; đề tài mới thì viết cảnh vào một file riêng `doc/canh/<ten_reel>.py` (hàm `draw(t, dur)` + `@scene`,
  tiền tố tên cảnh riêng cho mỗi reel). `mockup.py` tự nạp mọi file trong `doc/canh/`; đồ dùng chung (trang Cài đặt
  iOS/Android, màn hình chat, cuộc gọi, khiên, ổ khóa, `nav()` đi qua nhiều trang) nằm ở `doc/canh/_chung.py`.
  Chữ trên giao diện chỉ lấy câu đã kiểm trong `research.md`; chưa chắc nguyên văn thì để "…".
  Hoạt cảnh tự co giãn cho vừa `"giay"`, nên đặt `"giay"` ≈ thời lượng cut ước + 0,3.
- **`"nguon": ["pixabay"]`** (hoặc thêm `"pexels"`, `"commons"`) + `"tim"`: clip/ảnh miễn phí tự tải,
  thử lần lượt. Máy này có khóa `Keys/pixabay.txt`; Pexels đang ngừng cấp khóa mới; Commons không cần khóa.
  Khóa không đưa vào git, **không mở, không in ra**. Giấy phép NC/ND bị loại khi tìm; nguồn + giấy phép
  tự ghi vào `assets/credits.json`.
- Đặt tên khóa theo loại: `mk_` mockup, `st_` clip kho, `anh_` ảnh tĩnh, `aiv_` clip AI.
- **`"nguon": "gemini"` + `"loai": "clip"` (clip Google Flow, Gemini Pro) và ảnh AI: theo `quy-dinh-ai-hinh-video.md` (19/12/2026)**: ghi `"tim_co_san"` (đã tìm hình có sẵn ở đâu, vì sao không dùng được), `"prompt"` đủ sáu ý và **phong cách ảnh chụp thật, quay thật, không 3D, không hoạt hình, không tranh vẽ**, `"credit_flow"` (ước tính credit của clip: Omni Flash 1.2 360p 3 giây = 3), tải **360p rồi nâng 720p** (không tạo thẳng 720p), **không gắn nhãn "Ảnh minh họa" lên video** (chủ 19/12/2026), tổng `credit_flow` trong ngày **không quá 90**, phần vượt ghi `"nguon_du_phong": "gemini-pro"`.

```sh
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
- **Clip mở đầu** (giây 0) là clip người thật, đánh `nguoi=True` trên cut đầu (luật 3 giây đầu). Chọn ứng viên
  thấy rõ tay hoặc mặt ngay khung đầu, không chọn clip mở bằng cảnh trống rồi người mới bước vào.

**Giới hạn Pixabay** (100 lượt / 60 giây, giữ kết quả tìm 24 giờ, không tải hàng loạt, tải clip về máy
mà dùng). `tai_nguyen.py` tự lo: cách nhau ít nhất 2 giây, tối đa 40 lượt/phút tính qua các lần chạy,
đệm 24 giờ trong `.cache/tai-nguyen/`, mỗi mục chỉ tải một clip. Làm ~5 reel mỗi ngày cứ chạy lần lượt,
**đừng gọi API Pixabay bằng script riêng** và đừng viết vòng lặp tải nhiều ứng viên.

### Chuyển cảnh mượt (13/12/2026)

`reel.js` tự **mờ chồng 0,3 giây** (`RL_MO`) giữa mọi hình; hình cũ vẫn chuyển động trong lúc mờ đi.
Không chớp trắng, không giật zoom. Không phải khai gì trong `script.py`, và **luật nhịp cắt giữ nguyên**:
điểm cắt vẫn ở cụm `at`, mỗi hình 1,5–2 giây. Đừng tăng `RL_MO` quá 0,4 giây, hình ngắn sẽ thành nhòe.


## 4B. Hình và clip tạo bằng Gemini hoặc Flow: bỏ logo bằng cắt khung (chủ đặt 18/12/2026; tạo clip theo quy định 19/12/2026 trong `quy-dinh-ai-hinh-video.md`)

Gemini gắn logo ngôi sao 4 cánh ở **góc dưới bên phải** mỗi hình và clip. Bỏ logo như sau, và **chỉ** như sau:

1. **Cắt khung**: giữ từ 0 đến 0,86 theo chiều dọc và từ 0,07 đến 0,93 theo chiều ngang (ảnh dọc 9:16 vẫn ra đúng 9:16:
   0,86 x 756 ngang thành 650 x 1156), rồi **phóng lại** về cỡ gốc (756 x 1344 với ảnh Gemini dọc). Làm bằng `tai_nguyen.py` (hàm
   `cat_logo_gemini`, chạy khi `--tat-ca` nhập ảnh từ `assets/gemini/`).
2. **Không tô đè** lên logo, **không dùng AI để xóa** (tránh vẽ lại hình, biến dạng chi tiết).
3. **Mở xem từng hình hoặc clip đã cắt** trước khi dựng: còn sót logo không; mất nội dung chính không (cắt 14% đáy dễ làm cụt chân
   người, mép dưới vật thể: reel TV 18/12 mất chân hàng học sinh dưới cùng và chân người lùi ra xa TV; mất nội dung chính thì báo
   hoặc chọn khung/bố cục khác khi tạo hình, ví dụ yêu cầu chủ thể nằm trong 80% phía trên).
4. Clip Gemini (khi mục video mở lại) cũng cắt khung như vậy trên từng khung hình rồi phóng lại; không có cách khác.
5. `credits.json` ghi `cat_logo: true` cho mọi hình Gemini; `check.py` chặn (HỎNG) nếu thiếu, và `run.py` chặn giọng và dựng.

Khung cận cắt thêm từ ảnh Gemini đã cắt logo (hậu tố `_cu` ở reel TV) không cần cắt lại.

## 4C. Chỗ nối hình, đứng hình, "dựt dựt" (chủ chê reel RAM 21/12/2026; reel Siri trước đó cũng bị)

Đây là lỗi đã gặp **hai lần** mà không máy nào bắt, vì `check.py` và `fbcheck.py` chỉ đo độ sáng, kích thước, kiểu chữ, không đo
chuyển động từng khung. Bài học còn nằm trong `do-khe.md` của từng reel nên reel sau không đọc tới. Từ nay nằm ở đây và máy tự kiểm.

**Nguyên nhân đo được trên reel RAM:**

1. **Hai hình LIỀN NHAU từ cùng một video gốc.** Engine chồng mờ 0,3 giây (`RL_MO`): đoạn cũ đứng yên ở khung cuối trong khi đoạn mới
   đã chạy, nên hình khựng rồi vọt (chênh khung tụt về 0,3 rồi vọt 4 đến 15). Thêm: mỗi hình tự zoom 1,00 lên 1,04 rồi quay về
   1,00 ở hình sau, nên chỗ nối còn nhảy khung.
2. **Khe dài hơn đoạn nguồn dùng được.** Khe (thời gian hình phải chiếu) do **lời đọc thật** quyết định, chỉ biết sau khi thu giọng;
   khi clip ngắn hơn khe, engine giữ khung cuối (đứng hình). Reel RAM thiếu khoảng 7,5 giây, chỗ nặng nhất 2,2 giây.
3. **Video nguồn có đoạn dùng được ngắn hơn tổng nhu cầu** (bàn làm việc chỉ dùng được giây 0 đến 7, mà kế hoạch cần 10), nên hai
   hình chồng cùng một đoạn nguồn (cảnh lặp) hoặc phải kéo dài bằng khung đứng.
4. **Đo khe bằng số ước** (`SEC_PER_WORD`) chứ không bằng giọng thật; và bảng đo cũ quên cộng `vo_start` (0,4 giây) nên lệch.
5. **Chồng mờ giữa hai CẢNH KHÁC NHAU** (cửa hàng sang bàn làm việc...) cũng tạo khoảnh khắc hai hình chồng lên nhau; đây là thiết kế
   của engine, không phải lỗi nối, nhưng người xem có thể thấy là "dựt". Muốn bớt thì rút `RL_MO` (đổi engine, chưa làm, xin chủ).

**Vì sao lặp lại:** (a) máy kiểm không đo chuyển động; (b) không luật nào bắt "đoạn nguồn phải phủ hết khe" trước khi thu giọng;
(c) người dựng làm "mỗi hình một đoạn 2 giây nối nhau" cho tiện nên sinh ra hình liền kề cùng video; (d) bài học để ở ghi chú
từng reel thay vì trong skill.

**Luật (bắt buộc, `doc/kiem_chuyen_dong.py` kiểm, `check.py` báo HỎNG):**

| # | Luật | Khi nào kiểm |
|---|---|---|
| 1 | Đoạn nguồn (`tu` đến `den` trong `tai-nguyen.json`) của mỗi hình **phủ hết khe ước** (thiếu quá 0,4 giây là HỎNG, thiếu 0,2 đến 0,4 là LƯU Ý). Chọn clip nguồn **dài hơn nhu cầu ít nhất 25%**, và tính khe bằng `visuals()` của `check.py`, không bằng cảm giác | trước khi thu giọng |
| 2 | **Không hai hình dùng chồng cùng đoạn của một video gốc** (chồng quá 0,2 giây là HỎNG); `den` không vượt độ dài video gốc | trước khi thu giọng |
| 3 | Hai hình kề nhau từ **cùng video gốc** phải **liền nhau** (`tu` của hình sau = `den` của hình trước, sai số 0,15 giây). Không liền thì chen một hình từ video khác vào giữa. Nhảy cóc trong cùng một cảnh là HỎNG | trước khi thu giọng |
| 4 | Hình liền kề cùng video gốc **không zoom riêng**: khai `frm=[0.5,0.5,1], to=[0.5,0.5,1]` ở cả hai (hình khác vẫn zoom 1,00 lên 1,04 như thường) | trước khi thu giọng |
| 5 | Sau khi thu giọng: **khe thật** (đọc từ `timeline.json`, đúng công thức `reel.js`) phải được đoạn nguồn phủ hết, đứng quá 0,25 giây là HỎNG. Thiếu thì sửa khe nguồn, thêm đoạn chưa dùng hoặc tạo clip thêm; **không thu lại giọng** | sau khi thu giọng, trước khi dựng |
| 6 | Sau khi dựng: quét từng khung của MP4, **không đứng hình từ 0,25 giây** và **không "tụt rồi vọt"** ở chỗ nối cùng video gốc | sau khi dựng (`run.py --only check`) |
| 7 | Sau khi dựng: **không lặp khung đều**. Clip bị làm chậm (`cham` > 1 của thẻ chữ `phu`, hoặc làm chậm khác) PHẢI nội suy khung (`minterpolate`), không chỉ `setpts` rồi `fps=24`. Từ 30% khung trở lên giống hệt khung trước, rải từng cụm 1 đến 4 khung, là HỎNG (đo ở dải dưới khung, nơi nền hiện ra dưới thẻ chữ). Bắt được reel Auracast 24/12/2026: 15 hình thẻ chữ, 37 đến 57% khung lặp, chỉ còn 8 đến 10 khung thật mỗi giây, trong khi luật 6 không bắt vì không chỗ nào đứng quá 2 khung liền | sau khi dựng (`run.py --only check`) |
| 8 | Sau khi dựng: hai hình kề nhau từ cùng video gốc phải **chạy nối tiếp đúng nhịp**: `tu` của hình sau = `tu` của hình trước + **khe thật** của hình trước (sai số 0,10 giây), không phải chỉ `den` = `tu`. Hình trước chỉ chạy đúng khe thật, ngắn hơn đoạn khai; hình sau bắt đầu xa hơn thì nhảy cảnh, bắt đầu gần hơn thì lặp cảnh, và 0,3 giây chồng mờ hiện hai bóng (cùng một cảnh lệch nhau). Bắt được reel Auracast 24/12/2026: g_san +0,26 và +0,66 giây, g_mic −0,20 và +0,18, g_ng +0,17 (chủ: "khung hình dựt"). Sửa: `python kiem_chuyen_dong.py <chu-de> --xep-lien`, xóa clip đã đổi, cắt lại, dựng lại; không thu lại giọng | sau khi thu giọng (`kiem_chuyen_dong.py`) và sau khi dựng (`check.py`) |
| 9 | Sau khi dựng: **không rớt khung theo chu kỳ**. Clip AI có thể tự rớt khung (kiểu đổi 25 sang 24 khung/giây: mỗi giây một khung chuyển động nhảy gấp 1,6 đến 2 lần bước thường; g_san của reel Auracast giây 1,5, 2,5, 3,5): không khung lặp, không đứng hình nên các luật trên không bắt. Từ 3 khung nhảy cách đều trở lên là HỎNG. Sửa: `python doc/lam_muot_clip.py <clip.mp4> <clip-moi.mp4>` (chèn khung nội suy, giữ nguyên độ dài), cất bản cũ ở `assets/goc_truoc_che/`, cắt lại clip, dựng lại. Đo clip ngay sau khi tải về: `lam_muot_clip.py <clip.mp4> --do` | khi nhận clip từ Gemini (`--do`) và sau khi dựng (`check.py`) |

**Cách làm đúng (đã chạy trên reel RAM, đứng hình từ 7,5 giây xuống 0,15 giây):**

- Lập bảng "nguồn" trước: mỗi video gốc dùng được bao nhiêu giây, cần bao nhiêu giây (tổng khe ước). Thiếu thì tạo clip dài hơn trước khi thu giọng, không dồn vào khe.
- Sau khi thu giọng, **đo khe thật** rồi xếp `tu/den` **nối tiếp** nhau theo từng khe (script mẫu: tái tạo `rlList` của `reel.js` từ `timeline.json`, cộng `vo_start`).
- `tai_nguyen.py` tự cắt thêm **0,3 giây đuôi** cho mỗi clip (nếu video gốc còn) để khi chồng mờ, đoạn cũ **chạy tiếp** đúng khung mà đoạn mới bắt đầu (đừng bỏ tính năng này).
- Hình liền kề cùng video gốc: `frm = to`. Cần đổi đoạn nguồn thì chen hình từ video khác.
- Phần đoạn nguồn chưa dùng của video gốc (đầu/cuối) là kho dự phòng để lấp khe; ghi vào bảng nguồn.
- Trước khi giao: xem ảnh cắt tại các chỗ nối (`preview.py` hoặc quét khung quanh mỗi điểm cắt), không chỉ khung giữa mỗi hình.

## 4D. Hình khớp lời: đồ họa phủ và bước kiểm (chủ chê reel 6G và Starlink 21/12/2026)

Xem `SKILL.md` mục 5 ("Hình phải khớp lời từng câu"). Kỹ thuật:
- Khóa `"phu"` ở đầu `tai-nguyen.json`: danh sách `{"tep": "v_x.mp4", "nen": {"tep": "g_a.mp4", "nguon": "gemini"|"flow", "tu": 1.0}, "canh": "thanh|moc|hai_cot|ve_tinh", "cat": ["v_x0","v_x1",...], "tham_so": {...}, "nhoe": 3.5, "lia": 0.0}`.
- `phu_hinh.py` đọc `timeline.json` (đã có giọng), tính giờ bắt đầu từng hình trong `cat`, dựng video nền (cắt khung bỏ logo, tối, nhòe) + khung PIL RGBA ở 24 fps, ghi `assets/phu/<tep>`, và ghi `tu/den` liền nhau cho từng khóa trong `cat`.
  Nền dài `nen.tu` + tổng độ dài phải ≤ 10 giây của clip gốc (nếu không máy in LƯU Ý).
- Các hình trong `cat` là cut cùng một nguồn nối tiếp (`frm==to`): chỗ nối không thấy, chỉ thấy thẻ đổi trạng thái đúng lúc lời nói tới (`at=`).
- Cue `at=` khớp từ đầu tiên của cụm trong câu; hai cue liền nhau (vd. "dự kiến gấp") chỉ cách nhau 0,4 giây: chọn cue cách nhau ≥ 1 giây.
- Sau khi đổi cue hay lời: `run.py --only audio` (0 credit khi giọng đã có trong cache), `refit.py`/xếp tu-den, `phu_hinh.py`, xóa `assets/clips/*.mp4`, `tai_nguyen.py --tat-ca`, `kiem_chuyen_dong.py`.
- Kiểm khớp: `khop_hinh.py` + subagent duyệt hình → `khop-hinh.md` (mã dựng gồm lời, dãy khóa hình và khóa `phu`); `check.py` chặn khi thiếu, lệch mã hay SỬA.

## 5. Danh sách soát trước khi đưa chủ duyệt

Mở bảng khung xem thử và trả lời từng câu. Máy không đọc được chữ bị đè.

- [ ] **Khung 0 giây** là hành động trên vật thật, **không có chữ tiêu đề**. Ảnh bìa khi đăng thì chọn
      khung của beat 2 (có `head`), không dùng khung 0.
- [ ] **3 giây đầu** khớp đúng câu `mo_dau_canh`: giây 0 thấy tay/mặt người thật, trước giây 2 hình đã đổi,
      giây 0,5 và giây 3 là hai hình khác hẳn nhau. Tự hỏi: người đang lướt có thấy **chuyện của mình** hoặc
      **một việc đang xảy ra** chưa, hay chỉ thấy chữ?
- [ ] Câu kết có **một cú đảo nhỏ**, hình cuối gần giống hình đầu.
- [ ] Đọc riêng câu 1 và câu 2: **chưa lộ đáp án**. Đáp án tới đúng câu `answer_at`.
- [ ] **Không có hình tự vẽ** (`own=True`); hình chính là ảnh/clip thật của đúng sản phẩm hoặc sự kiện, clip kho chỉ phụ.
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
- [ ] **Không có hình của sự kiện khác** và không hình AI sinh; hình chung đã ghi "chung, không phải ảnh sự cố" trong `research.md`.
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


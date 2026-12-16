# Viết kịch bản video ngắn

Khác hẳn phim tài liệu. Phim dài có 9 phút để dẫn dắt; video ngắn có **2 giây** trước khi
người xem lướt qua.

## Khuôn

| Phần | Thời lượng | Nội dung |
|---|---|---|
| Móc câu | 0–3 giây | Theo luật **3 giây đầu** trong SKILL.md: chọn một trong năm lý do dừng lướt (`mo_dau`), giây 0 là **tay hoặc mặt người thật** đang làm gì đó, hình đổi trước giây 2, **không chữ tiêu đề**. Câu 1 **dưới 12 từ**, là **câu kể** (lời cấm rồi làm ngược, lời hứa "đầu tiên", hoặc đặt người xem vào tình huống bằng "bạn") hoặc câu hỏi về chính người xem, **chưa có đáp án** |
| Thân | tới khoảng 2/3 video | 6–9 câu ngắn, mỗi câu một beat và **cắt hình 1,5–2 giây một lần** (xem SKILL.md), mỗi câu đẩy câu chuyện đi một bước. Chuyện cũ thì ảnh tư liệu kín khung; số lớn quy ra vật quen |
| Đáp án | ở khoảng 2/3 | Câu `answer_at` bắt đầu ở 50–80% lời đọc |
| Kết | phần còn lại | Một cảnh hậu quả hoặc việc làm ngay, rồi câu kết có **cú đảo nhỏ**; thẻ cuối là **câu chốt, không hỏi** người xem |

Cả video **tối đa 2 con số và 1 mốc năm** (`check.py` đếm trong `show`). Năm chỉ vào khi chính năm đó
là điều bất ngờ. Reel máy bay bản cũ dồn 1966, 2013, 2002 vào 55 giây: người xem không nhớ nổi mốc nào.

Tổng 30–45 giây khi giải thích một cơ chế, 20–30 giây khi chỉ có một ý nhỏ. Dưới 10 giây Facebook
không tính tiền; trên 140 giây thì không còn là video ngắn và `check.py` chặn.

## Khung 8 câu (mẫu cũ `photo-reel`, trước công thức 13/12/2026)

Khung 12 câu ngắn của `may-bay-reel/` bản 4 thay cho khung này. Các ví dụ dưới đây đã viết lại theo luật 16/12/2026 (câu 1 là câu kể, câu 8 là câu chốt, không hỏi người xem).

Nội dung nông là lỗi chủ đã chê: liệt kê mốc và con số mà người xem không được gì.

| Câu | Việc của câu | Ví dụ |
|---|---|---|
| 1 | Đụng tới thứ của người xem, mở một nghi ngờ, **dưới 12 từ, chưa có đáp án** | Ảnh quý nhất của bạn đang nằm ở một nơi duy nhất. |
| 2 | Đào sâu nghi ngờ, vẫn chưa trả lời | Nhốt ở đâu, và có ngày nó thoát ra không? |
| 3–5 | Cơ chế, mỗi câu sâu thêm một nấc: yêu cầu → hỏng thế nào → vì sao tệ hơn | 16 mức → đọc nhầm → rò điện, nóng rò nhanh |
| 6 | **Lật ý**: mối lo thật khác với cái vừa kể | Giữ được hơn mười năm, rơi vỡ chỉ một giây |
| 7 | Việc làm được ngay, dễ nhớ | 3 bản, 2 loại thiết bị, 1 nơi khác |
| 8 | **Câu chốt**, không hỏi người xem | Giữ ảnh an toàn không cần máy tốt hơn, chỉ cần một bản thứ hai ở nơi khác. |

Thử trước khi gửi duyệt: người xem **được gì để làm hoặc để kể lại**? Không trả lời được thì viết lại.

Rồi khai trong `conf()`: `hook_q` = người xem thắc mắc gì ngay sau câu 1, `answer_at` = câu số mấy
(đếm cả video, từ 1) trả lời thắc mắc đó. `answer_at` nhỏ hơn 3 thì `check.py` chặn: viết lại móc câu.
Câu đầu của bản cũ ("…đang bị nhốt trong những cái chuồng không kín hẳn", 16 từ) đã trượt luật này.

## Giữ người xem tới giây cuối

- Câu đầu mở một câu hỏi bằng thứ người xem đang có (ảnh trong máy), **đáp án chỉ lộ từ câu `answer_at`**
  (ít nhất câu 3). Đây là luật bị phá nhiều nhất: reel cáp quang và reel máy bay đều nói đáp án ngay
  câu 1. Đọc riêng câu 1 và câu 2 thành tiếng: nghe xong mà đã biết đáp án thì viết lại.
- **Mỗi câu một beat mới**; trong câu, hình đổi 1,5–2 giây một lần (`check.py` đo nhịp cắt và số hình khác nhau).
- Giữa bài **lật** một lần: cái hay vừa kể có một cái giá.
- Đoạn kết **không dùng thẻ thương hiệu đứng yên**: `outro(..., title='', kicker='', sub='')`
  với `cta=[]`, `follow=''`, `site=''`, `logo=''` thì hình động và phụ đề chạy tới giây cuối.
- Không viết "xem đến cuối để biết": giữ bằng nội dung, không giữ bằng câu mời.

## Một ý duy nhất

Video ngắn **không** tóm tắt một phim dài. Nó nêu một ý và làm ý đó đáng nhớ.
Nhồi hai ý vào 25 giây là mất cả hai.

Video giới thiệu kênh (`intro/`) nêu một ý: *mỗi món đồ trong tay bạn là một câu
chuyện dài mấy chục năm*. Bốn dữ kiện về bốn bộ phận chỉ để chứng minh ý đó, không phải bốn ý rời.

## Câu phải khớp với hoạt hình

Hoạt hình bám **mốc từng câu** của lời đọc. Nên khi viết:

- Mỗi đoạn hoạt hình ứng với **đúng một câu**, kết thúc bằng dấu chấm.
- Giữ thứ tự câu đúng thứ tự hoạt hình. Với `fx='teardown'`: câu 1 kính màn hình, câu 2 con chip,
  câu 3 cụm camera, câu 4 viên pin. Câu 5 trở đi là nhịp kết.
- Các câu nên **ngắn và gần bằng nhau**: 6–12 tiếng (2–3,5 giây). Câu hơn 15 tiếng thì tách đôi,
  mỗi nửa một beat (hai beat được dùng chung một cảnh `k`).
- Một từ đọc ≈ **0,296 giây**. Cả mục kể cả khoảng lặng ≈ **0,324 giây mỗi từ**.
  25 từ ≈ 8 giây. Tính nhẩm thế là đủ để biết kịch bản dài hay ngắn.

## `say` và `show`

```python
shot('Trong tay bạn có một tấm kính với hơn sáu triệu đèn màu phía sau. ...',   # say
     show='Trong tay bạn có một tấm kính với hơn 6 triệu đèn màu phía sau. ...', # show
     fx='teardown', year_pos=2026)
```

- `say` **không được có chữ số** — máy đọc sai. `check.py` chặn.
- `show` là phụ đề, viết bằng chữ số cho dễ đọc.
- `say` và `show` **được lệch số từ** ở các con số ("một nghìn chín trăm năm mươi sáu" → "1956"):
  mốc phụ đề căn theo từng câu. Nhưng **số câu và dấu chấm phải giống nhau**, vì hoạt hình
  tách cảnh theo dấu chấm của `show`.

## Thẻ cuối

```python
outro('... Bản lề mòn trước màn hình, và đó là chỗ đáng để ý khi chọn máy gập.',
      title='Dealy', kicker='PHIM TÀI LIỆU CÔNG NGHỆ',
      sub='Những câu chuyện phía sau món đồ bạn đang dùng')
```

Thẻ cuối cần **ít nhất 7 giây** mới kịp: dòng kêu gọi hiện ở giây 1,5; nút theo dõi ở 4,7;
logo ở 5,8. Ngắn hơn thì logo vừa hiện đã tắt.

Dòng `cta` trên màn hình **không nên trùng** với câu chốt trong lời đọc — hai dòng chữ gần giống
nhau cùng lúc trên màn hình trông cẩu thả. Lời đọc kết bằng câu chốt, còn `cta` nói việc khác
(ví dụ liệt kê các chủ đề kênh đã làm).

**Không xin thích hay chia sẻ, không hỏi để người xem trả lời** (16/12/2026): không "bạn có dám...", "bạn có muốn... không",
"chọn A hay B", không đòi bình luận, thả tim, tag. Thẻ cuối là một **câu chốt**, không kết bằng dấu hỏi.
Meta coi là câu tương tác và nói sẽ giảm phân phối, kể cả lời nói trong video.
`run.py` chặn trước khi tốn credit; `fbcheck.py` kiểm lại lần nữa.

## `title.txt`

```
<TIÊU ĐỀ ngắn: câu kể tự nhiên, có chủ thể cụ thể (tên riêng hoặc con số có thật); không hỏi> #tag1 #tag2

<2–3 câu mô tả, chỉ nêu điều có trong video và có trong research.md (mức T, luật 11)>

<Câu chốt, không hỏi người xem, không emoji chỉ tay>

#tag3 #tag4
```

Dòng 1 là **tiêu đề ngắn** (chưa tính hashtag: tối đa 100, tối thiểu 25 ký tự; nên 45–90). Cách nghĩ ra ba phương án tiêu đề
và ví dụ tốt/xấu: skill `tieu-de`. Mọi ngưỡng ở `doc/quydinh.py`.

- **10–380 ký tự** cả tệp, tính cả dấu cách, xuống dòng, hashtag và emoji (emoji tính 2).
  Facebook chấm ở 400 nhưng một reel 15/12 dưới 400 vẫn trượt, nên giữ dưới 380.
  `check.py` báo sớm, `run.py` chặn trước khi tốn credit, `fbcheck.py` kiểm lại khi giao.
- Tối đa **5 hashtag**, **không link**. Chú ý `dealy.com.vn` trong mô tả cũng bị tính là link.
- **Không** kết bằng câu hỏi và không xin tương tác (bình luận, thả tim, chia sẻ, tag, "bạn có dám/muốn...", "chọn A hay B");
  luật cũ "phải có dấu hỏi" đã bỏ 16/12/2026. `check.py` và `fbcheck.py` kiểm.

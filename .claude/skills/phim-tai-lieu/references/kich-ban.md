# Viết kịch bản

## Khuôn: số giai đoạn tùy chuyện, không cố định

Chủ dự án chốt 11/12/2026: **không bó vào 5 phần**, phim **phải có phần tương lai** và **điểm bất ngờ,
thích thú**. Chia bao nhiêu giai đoạn là do câu chuyện cần bao nhiêu bước; engine tự ghi "x / tổng".

| Khối | Số giai đoạn | Nội dung |
|---|---|---|
| Móc câu | thẻ mở đầu | Một điều bất ngờ có thật về thứ người xem đang dùng, trong 4 giây đầu |
| Đã qua | tùy chuyện | Mỗi giai đoạn: bài toán → đột phá → cơ chế |
| Hôm nay | 1–2 | Hình dạng hiện nay, chuyện gần người xem (Việt Nam nếu có) |
| **Tương lai** | **ít nhất 2, khoảng một phần tư đến một phần ba phim** | Mỗi giai đoạn một hướng, ghi rõ đã chạy / đang thử / mới là kế hoạch |
| Kết | câu chốt + thẻ cuối | Quay lại ý của câu hỏi mở đầu bằng một câu khẳng định, không hỏi người xem |

Một cảnh ≈ 75–85 từ đọc ≈ 17–20 giây. Thẻ chương ≈ 12 từ. Phim 5 giai đoạn đã làm ≈ 8–9 phút;
thêm giai đoạn thì dài thêm, báo thời lượng và credit trước khi viết.

## Độ sâu: câu hỏi → đáp án đoán sai → cơ chế

Chủ dự án bác bản 1 phim cáp biển (11/12/2026) vì "chưa sâu sắc, chưa bất ngờ" dù đủ mốc, đủ nguồn.
Lỗi: kể mốc theo thứ tự, không giải thích **vì sao**, bất ngờ là chuyện bên lề gắn ở cuối cảnh.

- **Tên giai đoạn là một câu hỏi** người xem muốn biết đáp án ("Nằm sâu thế, ai đụng được?"),
  không phải tên thời kỳ ("Từ điện báo tới giọng nói").
- Mỗi giai đoạn có ít nhất một cảnh đi đủ bốn bước: **hỏi → đáp án ai cũng đoán → lật lại → cơ chế**.
- **Cơ chế phải hiểu được bằng một hình ảnh đời thường** (ống mềm phình ra, đá lia mặt nước). Trước khi
  viết, tự trả lời: người xem xong có giải thích lại được cho người khác không?
- Bất ngờ **nằm ở trục chính của câu chuyện**, đặt đầu cảnh. Chuyện lạ không đổi được hiểu biết nào
  (cá voi vướng cáp) chỉ là gia vị.
- Gài chi tiết ở giữa phim, trả lại ở cuối (điện cấp cho bộ khuếch đại → điểm yếu khi bão Mặt Trời).
- Soát: đọc riêng tên các cảnh. Nếu ra một bảng niên biểu thì viết lại.

## Bất ngờ và thích thú

- **Mỗi giai đoạn ít nhất một điểm bất ngờ**: một con số ngoài sức tưởng, một điều ai cũng tin mà sai,
  hoặc một việc không ngờ món đồ làm được. Liệt kê chúng trong dàn ý gửi chủ duyệt.
- **Đặt câu hỏi trước, lật đáp án sau** ("Thủ phạm là cá mập? Không phải.").
- Bất ngờ **phải đúng**: có nguồn trong `research.md`. Không đủ nguồn thì bỏ, đừng thổi phồng.
- Dàn ý nào đọc lên chỉ thấy mốc năm và tên người thì chưa đạt.

## Mạch truyện

Phim phải là **một câu chuyện**, không phải nhiều bài rời. Cách giữ mạch:

- **Mở bằng một câu hỏi**, đóng bằng **câu chốt trả lời hoặc nói rõ điều chưa ai chắc**, không đóng bằng dấu hỏi (luật 16/12/2026).
  Phim bàn phím mở bằng "hàng tỷ người đặt tay lên cùng một thứ... không ai thắc mắc vì sao"; phim mới nên đóng bằng một câu khẳng định
  chỉ nói điều đã có nguồn (hoặc nói rõ "đến nay vẫn chưa ai chắc"), chứ không hỏi "liệu con người còn cần bàn phím không".
- **Nối chương bằng một câu bắc cầu** ở cảnh cuối mỗi chương: nêu cái còn thiếu, chương sau giải quyết.
- **Cao trào ở nửa sau**; phần tương lai không được là đoạn đuối nhất.
- Kết bằng một ý người xem mang về được, không phải bằng tóm tắt.

## `say` và `show`

```python
sc(2, 'GIAI ĐOẠN 2 · MÁY ĐÁNH CHỮ', '1868', 'Bằng sáng chế',
   'Christopher Latham Sholes nhận bằng sáng chế',
   'Ngày hai mươi ba tháng sáu năm một nghìn tám trăm sáu mươi tám, ba người...',   # say
   ['Bằng sáng chế số 79.265', 'Cấp ngày 23/6/1868'],                               # facts
   ['c2_patent', 'c2_sholes'], 1868,
   show='Ngày 23/6/1868, ba người...')                                              # show
```

- `say` **không được có chữ số** — máy đọc sai hoàn toàn. `check.py` chặn.
- `show` viết bằng chữ số cho dễ đọc. Bỏ trống thì lấy luôn `say`.
- `facts` là 3 dòng ngắn, mỗi dòng một ý, hiện rải đều suốt cảnh.
- `note` (dòng dưới tên hiện vật) là một câu giải thích, không lặp lại tên.

## Phân biệt sự thật / thử nghiệm / dự đoán

Phần tương lai là chỗ dễ nói quá nhất. Quy tắc:

- **Đã có thật**: mua được hôm nay. Nói thẳng kèm năm ra mắt.
- **Đang thử nghiệm**: nêu rõ *ai* nghiên cứu, *bao nhiêu người* tham gia, *chưa được cấp phép*.
  Phim bàn phím có hẳn một cảnh tên "Đây chưa phải sản phẩm" chỉ để nói điều đó.
- **Dự đoán**: phải có chữ "có thể", "nếu", và nói rõ đây là suy đoán.

Có một cảnh riêng tên "Cần phân biệt" với ba dòng dữ kiện
"Đã có thật · Đang thử nghiệm · Mới là dự đoán" là cách gọn nhất.

## Khi một chuyện còn tranh cãi

Nói thẳng là còn tranh cãi, nêu cả hai phía. Phim bàn phím làm vậy với lý do ra đời của QWERTY —
giả thuyết "chống kẹt thanh chữ" phổ biến nhưng không có bằng chứng từ chính Sholes.
Thà nói "đến nay vẫn chưa ai chắc" còn hơn chọn bừa một giả thuyết.

## Thẻ cuối (không kêu gọi tương tác)

```python
outro('Câu chốt của phim, khẳng định, không hỏi.',
      title='Dealy', sub='<ý chính của phim, không hỏi>',
      media=['...', '...'])
```

**Không xin bình luận, thích, chia sẻ, gắn thẻ, không hỏi có/không hay "chọn A hay B"**, cả trong lời đọc lẫn chữ trên màn hình
(chủ chốt 16/12/2026): Meta coi là câu tương tác (engagement bait) và nói sẽ giảm phân phối video có câu đó trong âm thanh.
Luật cũ "mời người xem trả lời câu hỏi mở bằng bình luận" đã **bỏ**. `run.py` và `check.py` chặn.
Dòng `cta` (tối đa ba) và chữ trên nút lấy từ `conf(cta=..., follow=...)`: viết chủ đề của kênh, không viết lời mời.
Đừng hứa tập tiếp theo tên gì nếu chưa chắc sẽ làm.

## Nhịp và thời lượng

- Nhịp đọc `+16%` cho ra khoảng **190 từ/phút** — gọn mà vẫn nghe được.
- Khoảng lặng: cảnh 0,40 giây trước và 0,60 giây sau; thẻ 0,70 và 0,90; thẻ cuối 2,80 để kịp đọc.
- Muốn rút ngắn **mà không đổi nội dung**: tăng `rate` và giảm khoảng lặng. Từ `-6%` lên `+16%`
  cộng với cắt khoảng lặng đã rút 11:07 xuống 8:17.

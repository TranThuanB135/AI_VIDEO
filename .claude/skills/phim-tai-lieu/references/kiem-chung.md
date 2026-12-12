# Cổng kiểm chứng

```sh
cd doc
python check.py ../<ten>                    # soát kịch bản + ảnh (chạy được trước khi dựng)
python check.py ../<ten> <lam-viec>         # thêm âm thanh, phụ đề, khung hình
python check.py ../<ten> <lam-viec> --vert  # khung hình khổ dọc
```

Mã thoát khác 0 khi còn mục **HỎNG**. Mục **LƯU Ý** không chặn nhưng phải đọc.

## Từng ngưỡng và vì sao có nó

| Mục | Ngưỡng | Vì sao |
|---|---|---|
| Lời đọc không còn chữ số | không có `\d` trong `say` | Máy đọc "1868" sai hoàn toàn |
| Mỗi cảnh ≥ 2 ảnh | *lưu ý* | 1 ảnh thì cảnh ì, nhưng không phải lỗi |
| Cảnh nào cũng có dữ kiện | bắt buộc | Khối dữ kiện là thứ giữ mắt người xem |
| Có thẻ kêu gọi ở cuối | bắt buộc | Thiếu thì phim không kéo được tương tác |
| `year_pos` trong khoảng `era` | bắt buộc | Lệch thì chấm trên thanh thời gian chạy ra ngoài |
| Ảnh có file + có nguồn | bắt buộc | Điều kiện giấy phép |
| Không dùng giấy phép cấm | bắt buộc | NC/ND/fair use không được dùng |
| Đã ghép bảng ảnh | bắt buộc | Ép phải xem ảnh bằng mắt trước khi dựng |
| Lời cao hơn nhạc | **≥ 8 dB** | Yêu cầu của chủ dự án; phim bàn phím đạt 24,6 dB |
| Nhạc dưới 100 Hz | **< 3 %** | Cao hơn là có bè trầm kéo dài → nghe thành "o o o o" |
| Nhạc có khoảng lặng | **> 40 %** thời lượng dưới 20 % đỉnh | Nhạc kín đặc nghe như tiếng ù |
| Đỉnh âm lượng | −6 .. −0,3 dBFS | Chạm 0 là vỡ tiếng; thấp quá là phí quỹ âm lượng |
| Giọng đọc đủ to | −24 .. −12 dBFS | |
| Phụ đề không chồng nhau | bắt buộc | Dòng sau bắt đầu trước khi dòng trước kết thúc |
| Dòng phụ đề ≥ 0,3 giây | bắt buộc | Dưới mức đó là nháy, không đọc kịp |
| Dựng đủ khung | bắt buộc | Thiếu khung thì FFmpeg ghép lệch tiếng hình |
| Độ sáng trung bình | **> 45** | **Dưới mức này là ảnh không nạp được** |
| Chuyển động thấp nhất | **> 0,8** | Dưới mức này là có đoạn đứng hình |
| Đúng kích thước khung | 1920×1080 / 1080×1920 | |

## Hai con số quan trọng nhất

**Độ sáng.** Lỗi nguy hiểm nhất từng gặp: 4 trình duyệt cùng tải ảnh làm nghẽn máy chủ nội bộ,
ảnh hỏng âm thầm, khung hình chỉ còn chữ trên nền tối — mà bản `--preview` một tiến trình thì **vẫn
đúng**, nên suýt giao phim hỏng. Khung có ảnh phải trên 45; đo được 24 là hỏng, 75–92 là bình thường.
Engine đã vá (hàng đợi 256, nạp tuần tự, `window.__loadError` làm `render.py` dừng hẳn), nhưng
vẫn phải đo.

**Chuyển động.** Đo bằng chênh lệch độ sáng giữa hai khung cách nhau 0,25 giây. Phim 9:16 đo được
1,66 thấp nhất và 5,01 trung bình; bản 16:9 là 1,33 và 6,65. Lần đầu làm video dọc, thẻ chương đo
được **0,00** — đứng hình hoàn toàn, chủ dự án bắt lỗi ngay.

## Máy không thay được mắt và tai

`check.py` đo được độ sáng nhưng **không đọc được chữ bị đè lên nhau**. Luôn tự xem ít nhất 4 khung:
mở đầu, một cảnh giữa, một thẻ chương, thẻ cuối. Ghép chúng thành **một bảng** rồi xem một lần
để đỡ tốn token.

Claude **không nghe được âm thanh**. Phổ tần và mức âm lượng đo được, còn giọng đọc có tự nhiên
không, nhạc có khó chịu không thì chủ dự án phải tự nghe. Nói rõ điều này khi báo cáo.

## Số đo của phim bàn phím (để so sánh)

```
Khổ ngang  12.291 khung  độ sáng tb 75  chuyển động min 1,33  8:32  210 MB
Khổ dọc    12.291 khung  độ sáng tb 62  chuyển động min 1,66  8:32  192 MB
Âm thanh   lời hơn nhạc 24,6 dB   dưới 100 Hz 1,5 %   lặng 67 %   đỉnh −1,1 dBFS
Phụ đề     263 dòng, không chồng
```

# Chủ đề: "Hành trình của bàn phím"

Phim tài liệu công nghệ 5 giai đoạn, giọng thuyết minh nam tiếng Việt, dựng từ **ảnh tư liệu thật**
có giấy phép cho phép dùng lại. Mốc lịch sử đối chiếu nguồn công khai: xem [research.md](research.md).

Engine dựng nằm ở [../doc](../doc) — thư mục này chỉ có kịch bản và ảnh.

## Sản phẩm
| Tệp | Nội dung |
|---|---|
| `out/lich-su-ban-phim-FullHD.mp4` | Khổ ngang 1920×1080, 24 hình/giây, **8 phút 32 giây**, 210 MB |
| `out/lich-su-ban-phim-DOC-1080x1920.mp4` | Khổ dọc cho điện thoại, cùng nội dung, 192 MB |
| `out/lich-su-ban-phim.srt` | Phụ đề rời tiếng Việt, 263 dòng, dùng chung cho cả hai khổ |
| `research.md` | Nguồn và kiểm chứng từng mốc lịch sử |
| `assets/credits.json` | Tên file, tác giả, giấy phép của từng ảnh |

Phần "nguồn tư liệu" **không chạy trong phim** (chủ dự án yêu cầu bỏ) — nguồn nằm ở hai file trên.

## Chạy lại
```sh
cd ../doc
python run.py ../keyboard --vert
```

## Nội dung
7 thẻ (mở đầu + 5 chương + kêu gọi tương tác) và 24 cảnh, 1.911 từ đọc.
Kịch bản phân biệt rõ **đã có thật / đang thử nghiệm / mới là dự đoán** ở giai đoạn 5,
và nói thẳng rằng lý do QWERTY ra đời đến nay vẫn còn tranh cãi.

## Ghi chú riêng của chủ đề này
- Một ảnh (`c4_virtual`) là **ảnh chụp màn hình bàn phím ảo của Windows** tự chụp, không phải từ Commons.
  Vì vậy nó không nằm trong `media()` của `script.py` — tải lại ảnh sẽ không đụng tới nó.
- Cảnh về đèn RGB không tìm được ảnh có giấy phép dùng được, nên **lời đọc đã được sửa cho khớp ảnh**
  (nói về bàn phím tự ráp) chứ không chiếu ảnh sai.
- Chín cảnh chỉ có 1 ảnh — `check.py` có nhắc, nhưng đã đo chuyển động và không có đoạn nào đứng hình.

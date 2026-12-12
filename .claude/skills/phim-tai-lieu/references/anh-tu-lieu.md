# Ảnh tư liệu

## Khai ảnh trong kịch bản

```python
media({
    'c2_sholes': ['File:Emancipation, with Christopher Sholes at typewriter.jpg',
                  'Christopher Latham Sholes portrait'],
    'c3_modelm': ['IBM Model M keyboard', 'IBM Enhanced Keyboard 101'],
})
```

Chuỗi bắt đầu bằng `File:` là **tên file chính xác** trên Commons; chuỗi thường là **từ khóa tìm**.
Thử lần lượt cho tới khi được một ảnh dùng được.

**Sau khi đã duyệt ảnh bằng mắt, ghi tên file chính xác vào `media()`** — như vậy lần sau tải lại
ra đúng ảnh đã duyệt, không phải soát lại từ đầu.

## Giấy phép

`fetch_media.py` chỉ nhận:

```
public domain, pd-, cc0, cc by, cc-by, cc-zero, attribution
```

và loại thẳng:

```
non-commercial, nc-, nd-, fair use, non-free
```

Tên file, tác giả, giấy phép và đường dẫn trang gốc được lưu vào `assets/credits.json`.
Mỗi cảnh hiện một dòng nguồn nhỏ ở góc dưới — đó là **điều kiện của giấy phép**, đừng gỡ.

Ảnh không phải từ Commons (ví dụ ảnh tự chụp màn hình) thì **đừng khai trong `media()`**,
nhưng vẫn phải thêm tay một mục vào `credits.json` để `check.py` không báo thiếu nguồn,
và phải nói rõ trong README của chủ đề.

## Soát ảnh lạc đề — bước không được bỏ

Đây là lỗi hay gặp nhất và máy không phát hiện được:

```sh
python fetch_media.py ../<ten> --sheet     # ghép bảng ảnh có nhãn
```

Rồi **mở ảnh ra xem**. Những lần đã dính:

| Khóa | Lời đọc nói về | Ảnh tìm được |
|---|---|---|
| `c1_manuscript` | bản chép tay thời trung cổ | tranh tôn giáo |
| `c1_quill` | ngòi bút lông | con tem Albania |
| `c2_remington2` | Remington **No. 2** | Remington No. 1 |
| `c4_rgb` | đèn RGB | bàn phím tự ráp không đèn |

Ba cái đầu sửa bằng cách tìm lại:

```sh
python fetch_media.py ../<ten> --redo c1_manuscript,c1_quill
python fetch_media.py ../<ten> --search "illuminated manuscript medieval"
```

Cái cuối không có ảnh thay thế có giấy phép → **sửa lời đọc cho khớp ảnh**. Đó là cách đúng.

## Chọn ảnh thế nào cho hình đỡ ì

- Mỗi cảnh **2 ảnh** để có chuyển cảnh mờ chồng giữa cảnh.
- Thẻ mở đầu **5–6 ảnh** xếp theo dòng lịch sử — 30 giây đầu đứng hình là người xem bỏ đi.
  Phim bàn phím từng bị chủ dự án bắt lỗi đúng chỗ này.
- Mỗi thẻ chương **3 ảnh**.
- Ảnh tối quá thì nền thẻ chương sẽ đen kịt; `#ovbg` sáng dần từ 0,44 lên 0,66 trong suốt thẻ
  để bù, nhưng ảnh dưới 80 độ sáng vẫn nên tránh làm ảnh đầu tiên.
- Ảnh rộng tối thiểu 900 px (`conf(min_width=...)`).

## Khổ dọc

Ảnh ngang cắt cho đầy 9:16 sẽ mất hơn nửa bề ngang. Engine đã xử lý: khổ dọc **thu ảnh vừa chiều
ngang khung**, phía sau là chính ảnh đó phóng to và làm mờ. Không cần tải bộ ảnh riêng cho khổ dọc.

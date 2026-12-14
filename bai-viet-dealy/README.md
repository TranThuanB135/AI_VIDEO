# Bài viết và tin cho trang Dealy

Mỗi ngày một thư mục trong `tuan-15-20-12/`, ví dụ `15-12/`:
- `bai-N-GIOPHUT.txt` + `.png`: chữ bài viết (dán nguyên vào Facebook) và ảnh 1080x1350.
- `tin-N-GIOPHUT.txt` + `.png`: chữ trên tin và ảnh 1080x1920. Nhãn dán thăm dò thêm trên Facebook lúc đăng.
- `anh.json`: mô tả ảnh. Sửa chữ trong đây rồi chạy lại để đổi ảnh:

```
python bai-viet-dealy/lam_anh.py bai-viet-dealy/tuan-15-20-12/15-12/anh.json
```

Ảnh đều tự vẽ bằng Pillow và font Inter trong `fonts/`, không dùng ảnh của người khác.
Thư mục này độc lập với phần reel.

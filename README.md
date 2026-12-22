# AI_VIDEO — xưởng phim tài liệu công nghệ

Mỗi phim là một **chủ đề** (một thư mục), dùng chung một **engine**. Xem [VIDEOS.md](VIDEOS.md)
để biết đang có những video nào và trạng thái từng cái.

## Cấu trúc thư mục

| Thư mục | Là gì |
|---|---|
| [doc/](doc/) | **Engine dùng chung**, hiện tại — đọc [doc/README.md](doc/README.md) trước khi làm phim mới |
| [keyboard/](keyboard/) | Chủ đề: *Lịch sử bàn phím* (dùng engine `doc/`) |
| [chip/](chip/) | Chủ đề: *Câu chuyện con chip* (dùng engine `doc/`) |
| [story/](story/) | **Bản thử nghiệm đầu tiên — CŨ, không dùng để làm phim mới.** Gộp engine và chủ đề vào một chỗ (phim Redmi Note 15). Đã được thay bằng `doc/` sau khi tách engine/chủ đề. Giữ lại để tham khảo, không xóa. |
| `assets/` | Ảnh thương hiệu Facebook (avatar, ảnh bìa trang) — **không liên quan tới video tài liệu**, đừng nhầm với `assets/` bên trong mỗi chủ đề (đó là ảnh tư liệu Commons) |
| `reference/` *(không theo git)* | Tư liệu tham khảo nhịp điệu/giọng đọc dùng một lần, không phải sản phẩm |

## Làm reel mới (quy trình 17/12/2026)

Đọc [QUY-TRINH.md](QUY-TRINH.md): viết kịch bản (skill `video-ngan`), duyệt tổng thể (skill `duyet-kich-ban`),
Claude mây duyệt (chủ không duyệt nội dung, không xác nhận credit), rồi mới gen giọng và dựng. Hình AI minh họa: `doc/hinh_ai.py`.

## Làm phim mới

1. Đọc skill `.claude/skills/phim-tai-lieu/SKILL.md`.
2. Tạo thư mục chủ đề mới cạnh `keyboard/` và `chip/` — xem [doc/README.md § Viết một chủ đề mới](doc/README.md).
3. Xong một mốc (kịch bản, hoặc dựng xong) thì **cập nhật VIDEOS.md**.

## Mỗi chủ đề có gì (sau khi dựng xong)

```
<chu-de>/
  script.py        kịch bản (bắt buộc)
  research.md      sổ nguồn — mỗi con số trong lời đọc ứng với một nguồn
  README.md        quyết định riêng, bẫy riêng của chủ đề này
  assets/          ảnh tư liệu tải từ Commons (không theo git, trừ credits.json)
  build/           file tạm và giọng 11max đã trả tiền (không theo git, đừng xóa tts11max/)
```

## Video xuất ra nằm ở đâu

Mọi thứ cần mở nằm trong **`output/`** ở gốc repo (không theo git vì toàn file video nặng,
chép ra nơi khác trước khi dọn máy):

```
output/
  _nhap/
    an-danh-reel/            nhap.mp4 + xem-thu.jpg của preview.py (nháp mới đè nháp cũ)
  an-danh-reel-20261213/     một lần dựng xong: <slug>.mp4, <slug>.srt, title.txt, info.txt
  an-danh-reel-20261213-2/   dựng lại trong cùng ngày, không đè bản trước
  may-bay-reel-20261212-done/  đổi tên thêm -done sau khi đăng
```

Video giao trước 13/12/2026 ở `story/out/` chuyển sang bằng `cd doc` rồi `python chuyen_output.py --chuyen`
(chạy không có `--chuyen` trước để xem danh sách). Chi tiết và cách chạy: [doc/README.md](doc/README.md).

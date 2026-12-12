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
  out/             video xuất ra (không theo git — chép ra nơi khác trước khi dọn máy)
```

# Mẫu `tieu-de-de-xuat.md`

Đặt ở `<chu-de>/tieu-de-de-xuat.md`. `kiem_tieu_de.py` đọc đúng khuôn này: tiêu đề phương án `## Phương án A|B|C`, các dòng
`**Tiêu đề:**`, `**Kiểu:**`, `**Căn cứ:**`, `**Vì sao:**`, rồi `## Khuyến nghị` và `## Chủ dự án chọn`.
`**Kiểu:**` phải chứa một trong: "sự việc", "con số" (hoặc "hậu quả"), "cần biết", mỗi kiểu đúng một lần.
Câu căn cứ đặt trong dấu “ ” và chép **nguyên văn** từ `research.md` (máy đối chiếu; dùng "…" để bỏ đoạn giữa).

```markdown
# Đề xuất tiêu đề: <tên chủ đề>

- Làm ngày <dd/mm/yyyy> theo skill `tieu-de`. Đầu vào: `research.md` (đọc <ngày>) và `script.py` (<số> câu, `hook_kind`, `mo_dau`).
- Chỉ dùng dữ kiện mức **T** (luật 11 của `video-ngan/SKILL.md`). Không dùng: <các mục mức D (chưa đọc lại), mức S (suy luận), chưa chắc, mâu thuẫn>.
- <Ghi chú nếu có: chủ đề đã có bản đăng, chủ đề chưa dựng được, chỗ tiêu đề cũ sai...>

## Phương án A

**Tiêu đề:** <chủ thể + việc đã xảy ra + chi tiết cụ thể nhất>
**Kiểu:** sự việc
**Căn cứ:** “<câu nguyên văn trong research.md>”; “<câu nguyên văn khác>”
**Vì sao:** <khớp câu nào của lời đọc; vì sao nghe tự nhiên; rủi ro nếu có>

## Phương án B

**Tiêu đề:** <con số thật và điều nó cho thấy>
**Kiểu:** con số
**Căn cứ:** “<...>”
**Vì sao:** <...>

## Phương án C

**Tiêu đề:** <điều người xem cần biết, cần làm, hay cần để ý>
**Kiểu:** cần biết
**Căn cứ:** “<...>”
**Vì sao:** <...>

## Khuyến nghị

Phương án <A|B|C>. Lý do: <2-3 ý theo năm câu chấm ở SKILL.md mục 3>.

## Chủ dự án chọn

(chưa chọn)
```

Khi chủ chọn, thay `(chưa chọn)` bằng chữ cái (A, B hoặc C). Nếu chủ sửa chữ, ghi tiêu đề đã sửa vào dòng `**Tiêu đề:**` của phương án đó
rồi chạy lại `kiem_tieu_de.py` trước khi ghi `title.txt`.

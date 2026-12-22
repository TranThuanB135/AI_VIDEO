# Giao diện video ngắn: ảnh thật + hoạt hình + chữ HTML

Mã ở `doc/reel.js`, kiểu dáng ở cuối khối `<style>` của `player.html` (mục "VIDEO NGẮN
dạng beat"). Mẫu đầy đủ: `photo-reel/script.py`.

## Khai báo

```python
shot('Câu một. Câu hai.', show='Câu một. Câu hai.',
     beats=[dict(k='photo', img='r_sunset', head='Dòng một\n[[chữ vàng]]'),
            dict(k='lens', img='c4_flash', point=(0.4, 0.56), lens='cage', head='...', label='...')])
outro('Câu chốt.', title='', kicker='', sub='', beats=[dict(k='ask', img='r_sunset', gather=True, head='...')])
```

**Mỗi câu một beat**, theo dấu chấm của `show`. Ảnh trong `img` khai ở `media({...})` như phim dài.

## Biên đạo riêng bằng `scene.js` (nên dùng, mẫu `sync-reel/`)

Layout dựng sẵn bên dưới đã bị chủ chê: chuyển cảnh nhạt, một ảnh đứng quá lâu. Video mới viết
`<chu-de>/scene.js` đặt `window.SCENE = { draw(g, {i, list, tau, t}) }`; `reel.js` vẫn lo tiêu đề,
phụ đề, logo Dealy (không còn thanh tiến độ). Chuẩn:

- **Mỗi câu một ảnh nhận ra ngay** (đồ vật, nơi chốn). Không hoa văn mịn: ảnh đế chip sọc làm nhức mắt.
- **Một vật đi xuyên suốt** (tấm ảnh bay từ chỗ cũ sang chỗ mới) và cảnh mới **đẩy** cảnh cũ. Không chớp trắng.
- Hoạt hình **dính vào vật thật trong ảnh**: vẽ lên màn hình điện thoại, dán vào tấm ảnh in. Đo tọa độ
  bằng ảnh kẻ lưới, ghi theo tỉ lệ 0..1.
- **Từ 17/12/2026 hình chính có ba nguồn** (khối "Chủ chốt 17/12/2026" trong SKILL.md): ảnh/clip thật trên Commons,
  hình vẽ bằng code (sơ đồ, chữ chạy, mô phỏng, biểu đồ; không vẽ người, không vẽ lại giao diện thật), hình AI
  (`hinh_ai.py`, `tao_hinh.py`) cho minh họa, không làm bằng chứng. Các layout dưới đây dùng với ảnh thật.
- **Ảnh kho chỉ làm nền.** Mẹo cũ "thêm chữ Unsplash vào từ khóa Commons" cho ra ảnh chung chung
  (cái giường, cái gối, đồng hồ báo thức ở reel sạc pin). Ảnh kho phủ chữ là đúng thứ Meta gọi là
  thiếu độc đáo và đề xuất ít đi. Cần ảnh thật thì ưu tiên ảnh **chụp đúng vật, đúng nơi** (máy bay
  Vietnam Airlines, trạm sóng, buồng lái), không phải ảnh tâm trạng.

## Các layout dựng sẵn

| `k` | Dùng khi | Khóa riêng |
|---|---|---|
| `photo` | Móc câu, ảnh tràn khung | `shatter='từ'`: ảnh vỡ thành hạt lúc đọc tới từ đó |
| `lens` | Giải thích cơ chế bên trong một vật thật | `point=(u,v)` điểm trên ảnh để kính nở ra; `lens` = `cage` `levels` `error` `leak`; `label` |
| `versus` | Lật ý, so hai con số | `cards=[dict(big, small, cue, shake)]`, thẻ thứ hai viền đỏ |
| `rows` | Việc làm được, quy tắc mấy bước | `rows=[dict(n, text, img, copies, cue)]`, hiện mờ rồi sáng theo giọng |
| `ask` | Câu chốt cuối (không hỏi người xem) | `gather=True`: hạt ghép lại thành ảnh |

Khóa chung: `img`, `head`, `kick`, `frm`/`to` = `(x, y, phóng)` cho chuyển động máy, `dim` làm tối 0–0.55.
Các beat `lens` liền nhau cùng một ảnh thì kính đứng yên, chỉ đổi ruột — không chớp trắng.

## Vùng an toàn

Không đặt chữ ở **270 px trên**, **từ y=1248 trở xuống** và **65 px hai bên**; ảnh thì tràn kín.
Các trang bên thứ ba đưa số khác nhau (có nơi chỉ chừa 210 px trên, 290 px dưới); đây là mức chặt nhất,
chưa xác nhận trên trang của Meta. Đăng bài đầu thì xem trên điện thoại.
Từ 16/12/2026: **phụ đề ở phần tư dưới** (đáy chữ cách đáy khung 430 px, khối chữ y≈1330–1490, tức dưới mốc 1248
vì chủ muốn chữ rời khỏi vùng giữa hình; nút và mô tả Facebook nằm thấp hơn, nên xem lại trên điện thoại).
**Không còn thanh tiến độ vàng.** Góc trên phải (right 56 px, top 282 px, rộng 170 px) là **logo Dealy**:
chỉ chữ "d" quay chậm 45°/giây, chữ "dealy" đứng yên. Không có dòng ghi nguồn trên hình.

## Chữ

- Tiêu đề 76 px, tối đa **3 dòng, mỗi dòng ≤ 16 ký tự**. Dài hơn là đè lên kính. Tô vàng một cụm: `[[...]]`.
- Phụ đề 62 px, cụm tối đa 4 từ, từ đang đọc nằm trong khung vàng. Tự động, không khai gì.
- Mỗi lúc trên hình: tiêu đề + phụ đề + **một** khối (nhãn, thẻ, hoặc danh sách). Thêm nữa là rối,
  và nghiêng về "chắp ghép văn bản" mà Meta không trả tiền.

## Chọn ảnh

- Ảnh **một chủ thể rõ**, tương phản cao, chụp cận. Ảnh dọc là tốt nhất; ảnh ngang bị cắt hai bên.
- Ảnh móc câu nên là thứ người xem thấy giống của mình (phong cảnh, đồ cầm tay), không người nhận ra mặt.
- Ảnh nền trắng làm chữ chìm: `fetch_media.py` tự hạ sáng, vẫn phải xem lại.

## Thêm layout hoặc hình mới trong kính

Trong `reel.js`: hình kính thêm một nhánh `mode === '...'` ở `rlLensBody` (vẽ quanh `RL_LENS`, bán kính
236 px, chữ canvas dùng `InterX`); layout mới thêm HTML ở `rlBuild` và chuyển động ở `drawReel`.
Mọi thứ **tính từ `t`** — không `Math.random()`, không đồng hồ, không cộng dồn giữa các khung.
Ảnh luôn vẽ lên canvas (đã nạp sẵn); thẻ `<img>` mới tạo có thể chưa kịp hiện lúc chụp.

Sau khi sửa `reel.js`, chạy lại `preview.py` cho **cả** các chủ đề video ngắn cũ.

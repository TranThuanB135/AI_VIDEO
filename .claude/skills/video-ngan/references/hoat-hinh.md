# Viết một hoạt hình mới (`fx`)

> **Cách cũ.** Từ 11/12/2026 video ngắn mặc định dùng beat ảnh thật (`giao-dien.md`). Chỉ viết `fx`
> toàn khung khi không có vật thật nào để chụp. Các ràng buộc về `t`, độ sáng và viền dưới đây vẫn đúng.

Đây là phần tốn công nhất của một video ngắn. Nói trước với chủ dự án.

## Hoạt hình đã có

| `fx` | Vẽ gì | Dùng ở |
|---|---|---|
| `teardown` | Điện thoại tách thành bốn lớp: kính màn hình → con chip → cụm camera → viên pin | `intro/` |
| `storage` | Bảy cảnh: cỗ máy 1956 → 50 đĩa → chip → lưới bẫy electron → 16 mức → rò điện → bản sao thứ hai | `storage-reel/` |
| `bayer` | Mỗi ô cảm biến chỉ đo một màu, máy đoán hai màu còn lại | `camera/` (hộp nhỏ giữa khung) |
| `stack` | Cộng dần 15 khung nhiễu, hạt giảm dần | `camera/` |
| `rgmix` | Chấm đỏ và lục chồng nhau ra vàng | `screen/` |

`bayer`, `stack`, `rgmix` là **hộp nhỏ đặt giữa khung** cho phim dài, không phủ kín khung.
`teardown` và `storage` là loại **toàn khung** dành cho video ngắn. Viết hoạt hình mới thì theo khuôn
`storage`: mỗi câu một cảnh (`ST_STAGE`, `tdSent`), thẻ cuối cũng có cảnh riêng, và dùng
`fxKeep(it, tên)` để thẻ cuối không đen khi một tiến trình dựng nhảy thẳng tới đó.

## Cách engine dựng hình

`render.py` mở trang trong Chrome, gọi `draw(t)` rồi chụp màn hình, mỗi khung một lần, 24 khung/giây.
Nghĩa là:

- **Vẽ được bất cứ thứ gì trình duyệt vẽ được** — canvas 2D, CSS, SVG.
- **Hàm vẽ phải xác định hoàn toàn từ `t`** (và `p`, tiến độ trong cảnh). Không `Math.random()`,
  không `Date.now()`, không trạng thái cộng dồn giữa các khung — mỗi khung được dựng độc lập,
  có khi ở tiến trình khác. Cần số ngẫu nhiên thì dùng hàm băm theo toạ độ như `fxNoise`.
- Dựng lại không tốn token, chỉ tốn giờ máy. Cứ sửa rồi dựng lại thoải mái.

## Khuôn một `fx` toàn khung

```js
function drawTenFx(it, p, t) {
  const live = it.fx === 'tenfx';
  let cvs = document.getElementById('fxten');
  // Giữ hình làm nền cho thẻ cuối của video ngắn, nếu không thẻ cuối sẽ là khung đen.
  if (!live && !(cvs && CFG.kind === 'short')) { if (cvs) cvs.style.opacity = 0; return; }
  if (!live) p = 1;
  if (!cvs) {
    cvs = document.createElement('canvas');
    cvs.id = 'fxten';
    cvs.width = VW; cvs.height = VH;
    cvs.style.cssText = 'position:absolute;left:0;top:0;z-index:10';
    $('cv').appendChild(cvs);
  }
  cvs.style.opacity = 1;
  const g = cvs.getContext('2d');
  // ... vẽ nền sáng rồi vẽ nội dung ...
}
```

Rồi gọi trong `window.draw`, cạnh `drawTeardown(it, p, t);`.

Có sẵn: `clamp`, `ease`, `easeIO`, `at`, `bob`, `rrect`, `VW`, `VH`, `CFG`, `$`.

## Ràng buộc bắt buộc

1. **`z-index: 10`.** Phụ đề ở 40, thẻ cuối ở 50, màn che đáy ở 20 — xem `html.short` trong
   `player.html`. Đặt sai thì hoạt hình che mất chữ.
2. **Nền phải sáng.** Độ sáng trung bình cả phim phải trên 45. Dốc màu đang dùng:
   `#24395e` → `#192844` → `#1e3050`, cộng một vầng sáng tròn ở giữa.
3. **Hai mép trên dưới phải sáng hơn 24** ở ít nhất một khung, không thì Facebook báo có viền đen.
4. **Không khung nào được đứng hình.** Cổng đòi chênh lệch giữa hai khung cách nhau 6 khung
   phải trên 0,8. Thêm `bob(t, ...)` cho mọi thứ trôi nhè nhẹ là đủ.
5. **Không lặp lại y nguyên một đoạn.** Meta cấm kiếm tiền với "video lặp đi lặp lại".
6. **Ít chữ trên hình.** Meta cũng cấm "chắp ghép văn bản" — nội dung chủ yếu là hình có phủ chữ.
   Mỗi lúc chỉ nên có một nhãn ngắn. Phụ đề thì vẫn giữ.

## Bám theo lời đọc

Đừng chia cảnh thành mấy phần bằng nhau theo `p`. Dùng mốc từng câu:

```js
const slot = live ? tdSlot(it, t) : 4;   // 0..1 = câu một, 1..2 = câu hai...
```

`tdSlot` cắt `it.words` theo dấu chấm hỏi chấm than, rồi trả về số thực. Nhờ vậy sửa kịch bản
dài ngắn thế nào hình vẫn khớp giọng. Trả về **≥ số câu của các đoạn hình** nghĩa là đã sang
nhịp kết — lúc đó nên sáng đều mọi thứ, đừng làm mờ phần nào.

## Cách xem thử

```sh
cd doc
python preview.py ../<ten>              # 9 khung rải đều + đo sẵn hai ngưỡng
python preview.py ../<ten> --at 2,7,12  # xem đúng mấy giây đang nghi
```

Ra `output/_nhap/<chu-de>/xem-thu.jpg`. **Ghép bảng rồi xem một lần**, đừng mở từng ảnh —
mỗi ảnh Claude xem tốn khoảng 1.500 token.

Máy đo được độ sáng nhưng **không đọc được chữ bị đè lên nhau**. Phải tự nhìn:
chữ có bị lớp hình đè không, hình có tràn khỏi khung không, nhãn có đúng câu không.

## Sai lầm đã mắc khi viết `teardown`

- Đặt lớp quá to và tâm quá cao → lớp trên tràn khỏi khung. Tính trước: tâm ± (nửa chiều cao
  lớp + khoảng tách tối đa) phải nằm trong `[0, VH]`, chừa chỗ cho nhãn ở trên và phụ đề ở dưới.
- Nhãn chữ đặt thẳng lên nền sáng → không đọc được. Phải có nền tối bo tròn phía sau.
- Dùng `globalAlpha` ở hàm gọi rồi hàm con đặt lại `= 1` → mất hiệu lực làm mờ.
  Hàm con phải đọc `const A = g.globalAlpha` rồi nhân vào, và trả lại `A` chứ không phải `1`.
- Vẽ viên pin nằm dọc không ai nhận ra là viên pin. Vẽ nằm ngang có đầu cực thì nhận ra ngay.

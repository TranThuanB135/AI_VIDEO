# Kiểm chứng — video ngắn giới thiệu kênh

Bốn dữ kiện trong lời đọc đều đã được kiểm khi làm các phim dài. Bảng này ghi lại nguồn
và **mức kiểm** của từng câu, kèm những chỗ còn dè dặt.

| Câu trong lời đọc | Mức kiểm | Nguồn |
|---|---|---|
| "tấm kính với hơn sáu triệu đèn màu phía sau" | Phép nhân | Full HD = 1920 × 1080 × 3 = 6,22 triệu điểm màu phụ. Xem `screen/research.md`. Màn hình điện thoại phổ thông từ Full HD trở lên nên "hơn sáu triệu" là mức sàn |
| "con chip với những chi tiết nhỏ hơn cả một con virus" | Đã đọc | Vây transistor Intel tiến trình 22 nm rộng **8 nm** — [IEEE Spectrum](https://spectrum.ieee.org/intel-now-packs-100-million-transistors-in-each-square-millimeter) (Samuel K. Moore, 21/7/2020): "the devices had 26-nm gate lengths, a 40-nm half-pitch, and 8-nm-wide fins". Virus SARS-CoV-2 rộng 50–140 nm (Howard Hughes Medical Institute) → to gấp 6 đến 17 lần. Xem `chip/research.md` |
| "mỗi ô chỉ đo một màu, hai màu kia là đoán" | Đã đọc | [Wikipedia – Bayer filter](https://en.wikipedia.org/wiki/Bayer_filter): mỗi ô lọc chỉ ghi một trong ba màu; một nửa ô lục, 1/4 đỏ, 1/4 lam. Xem `camera/research.md` |
| "viên pin từng đắt hơn gấp trăm lần so với bây giờ" | Đã đọc | 1991: ~9.200 USD/kWh; 78 USD/kWh ở lần đo gần nhất → khoảng 118 lần. [Our World in Data](https://ourworldindata.org/battery-price-decline) (Ritchie & Rosado, 30/03/2026). Xem `pin/research.md` |

## Chỗ còn dè dặt — đã nói thẳng

- **Con số 8 nm là của tiến trình Intel 22 nm (chip máy tính, 2011), không phải đo trên chip
  điện thoại.** Vì vậy lời đọc nói chung "một con chip", không nói "chip trong máy bạn".
  Chip điện thoại đời mới dùng tiến trình nhỏ hơn nên câu vẫn đúng theo hướng an toàn.
- **Năm của con số 78 USD/kWh là suy luận** trong `pin/research.md` ("33 năm sau 1991").
  Tỉ lệ hơn trăm lần không phụ thuộc vào việc chốt năm nào.
- Lời đọc nói "hơn sáu triệu đèn màu" chứ không nói con số của một máy cụ thể, vì mỗi máy một khác.

## Hình ảnh

Không dùng ảnh tư liệu. Toàn bộ hình là hoạt hình vẽ bằng mã trong `doc/player.js`
(`fx='teardown'`), nên không có vấn đề giấy phép.

## Chưa kiểm chứng được

- Quyền dùng thương mại của 11max và của giọng cộng đồng "Cừu Ngộ Đạo".
- Chủ dự án quyết định **không bật nhãn AI** cho video này (10/12/2026). Meta vẫn có thể
  tự gắn nhãn nếu phát hiện giọng máy.

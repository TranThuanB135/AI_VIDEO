# Phim tài liệu "Câu chuyện con chip"

Chủ đề dùng engine chung ở [doc/](../doc/). Xem [README của engine](../doc/README.md)
để biết cách chạy; file này chỉ ghi những gì riêng của chủ đề con chip.

- `script.py` — kịch bản: 5 giai đoạn, 29 mục, ~1.820 từ đọc (≈ 8 phút)
- `research.md` — **sổ nguồn**: mỗi con số trong lời đọc ứng với một nguồn; kèm danh sách
  những con số phổ biến mà phim cố ý **không** dùng
- `assets/` — ảnh tư liệu tải từ Wikimedia Commons (không theo git, trừ `credits.json`)
- `out/` — phim xuất ra (không theo git)

## Chạy

```bash
cd doc
python run.py ../chip --vert          # cả bản ngang và bản dọc
python check.py ../chip               # cổng kiểm tra — BẮT BUỘC trước khi báo xong
```

## Nội dung 5 giai đoạn

| Giai đoạn | Mốc | Chuyện chính |
|---|---|---|
| 1. Thời của những cái bóng đèn | 1945–1947 | ENIAC; bóng đèn là công tắc; càng mạnh càng hay hỏng |
| 2. Món quà Giáng sinh | 1947–1958 | Transistor; bằng sáng chế chỉ ghi hai tên; món đồ đầu tiên là máy trợ thính |
| 3. Tất cả trên một miếng silic | 1958–1971 | Kilby và Noyce; định luật Moore; Intel 4004 |
| 4. Cuộc đua xuống thang nanomet | 1971–2025 | Quy luật Dennard vỡ; bức tường xung nhịp; FinFET; EUV; **tên tiến trình là tên thương mại** |
| 5. Chạm vào giới hạn | 2025–2040 | Thang nguyên tử; xuyên hầm lượng tử; chiplet; "Moore chết chưa?" |

## Những chỗ phim nói ngược lại số đông

Đây là phần đáng giá nhất của bộ phim — và cũng là phần dễ bị người xem phản bác nhất,
nên nguồn phải chắc. Chi tiết ở `research.md`.

1. **ENIAC không chạy liền 116 giờ.** Báo cáo đo đạc của quân đội Mỹ năm 1955 ghi trung bình
   **5,6 giờ** là gặp lỗi. Con số 116 giờ lan khắp mạng nhưng không truy được nguồn gốc.
2. **Món đồ tiêu dùng đầu tiên dùng transistor không phải cái radio**, mà là máy trợ thính
   Sonotone năm 1952 — trước radio Regency TR-1 hai năm.
3. **Moore chưa bao giờ nói "18 tháng".** Bài gốc 1965 nói **mỗi năm**, năm 1975 ông sửa thành
   **mỗi hai năm**. Con số 18 tháng là của David House (Intel) và nói về **hiệu năng**.
   Chính Moore phủ nhận công khai năm 2003.
4. **Con số nanomet trên hộp chip không còn là kích thước thật.** Trên một con chip Intel từng
   gọi là "22 nm", cổng đo được 26 nm và vây rộng 8 nm. Chính IRDS (thuộc IEEE) viết:
   ngành "mới chỉ ở thế hệ 18 nm".
5. **Phim không nói "xung nhịp CPU dừng ở 3–4 GHz".** Mốc 2004 là 3,8 GHz; hôm nay là 6,2 GHz.

## Bẫy riêng của chủ đề này

- **Commons không có ảnh máy EUV nào dùng lại được.** ASML không mở giấy phép ảnh máy của họ.
  Phim dùng ảnh nhà máy ASML, thùng vận chuyển đến Đài Nam, và một thiết bị xử lý wafer thật.
  Nếu sau này cần ảnh máy EUV, phải xin phép ASML — **không được lấy ảnh báo chí**.
- **Sơ đồ phẳng → vây → bọc quanh chỉ có bản chú thích tiếng Thổ Nhĩ Kỳ.** Hai file
  `...structure comparison horizontal tr.png` và `FinFET structure tr.png` thuộc phạm vi công cộng,
  nên vẽ lại chú thích tiếng Việt được, nhưng hiện chưa làm.
- **Lời đọc không được chứa chữ số** (`check.py` chặn). Số đọc bằng chữ ở `say`, hiện bằng chữ số ở
  `show`. Hai bên **phải cùng số câu** — engine chia mốc thời gian theo tỉ lệ nếu số từ lệch.
- **Ước lượng thời lượng của `check.py` cao hơn thực tế khoảng 17%.** Đối chiếu: phim bàn phím
  1.911 từ → ước 10,0 phút → thật 8 phút 32. Muốn phim 8 phút thì nhắm ước lượng ~9,5 phút.
- Tên viết tắt đọc theo chữ cái phải tách bằng khoảng trắng trong `say`: `I B M`, `A S M L`,
  `T S M C`, `A M D`. Nếu viết liền, giọng đọc phát âm sai.

## Chưa làm

- Chưa vẽ lại chú thích tiếng Việt cho hai sơ đồ transistor.
- Giọng đang dùng là 11max (xem README của engine). **Chưa kiểm chứng điều khoản dùng thương mại**
  của 11max và của giọng này — **phim chưa đăng được như hiện trạng**.
- Vài chỗ phụ đề (`show`) nói nhiều hơn hoặc khác lời đọc (`say`): ngày tháng chỉ hiện chữ, cảnh
  xuyên hầm lượng tử ghi "3 đến 10 nm" trong khi giọng đọc "mười nanomet trở xuống".

# Điều kiện kiếm tiền của Meta

Đọc trực tiếp trang gốc ngày **10/12/2026**. Đọc lại khi nghi ngờ, Meta có sửa trang.

**Cách mở trang:** `WebFetch` chỉ lấy được tiêu đề. Phải dựng bằng trình duyệt:

```sh
msedge.exe --headless=new --disable-gpu --virtual-time-budget=18000 \
  --dump-dom "https://www.facebook.com/business/help/1348682518563619?locale=vi_VN" > trang.html
```

Chữ nằm trong các khối `__markup_*`, theo cặp `<h3 class="_27o8">` + `<div class="_1j_4 _ai7g">`.
Lọc bằng regex, đừng cố đọc DOM đã dựng.

## Định dạng bị cấm — ảnh hưởng trực tiếp tới việc dựng

[Chính sách kiếm tiền từ nội dung](https://www.facebook.com/business/help/1348682518563619?locale=vi_VN),
mục "Định dạng bị cấm" — nguyên văn:

| Định dạng | Meta định nghĩa |
|---|---|
| **Bản trình chiếu hình ảnh** | "Nội dung chủ yếu hiển thị các hình ảnh tĩnh được phát liên tục" |
| **Chắp ghép văn bản** | "Nội dung chủ yếu hiển thị hình ảnh tĩnh hoặc động có phủ văn bản" |
| **Video tĩnh** | "Nội dung chứa một hình ảnh tĩnh và không có hoặc gần như không có chuyển động" |
| **Video lặp đi lặp lại** | "Nội dung lặp đi lặp lại và hiển thị cùng một phân đoạn nhiều lần" |
| Quảng cáo được nhúng | Video tự chèn quảng cáo |
| Thăm dò ý kiến bằng ảnh tĩnh | Đăng chỉ để tăng tương tác |

**Vì vậy video ngắn phải có chuyển động thật trên hình** (ảnh là một lớp trong hoạt hình, không đứng yên
thay nhau), **ít chữ trên hình, không lặp đoạn**. Từ 16/12/2026 không còn luật hình tự làm.
Chuẩn hiện hành là "ảnh/clip thật của đúng đề tài + chuyển động trên hình" như `SKILL.md`. Câu cũ "video ngắn phải là
hoạt hình vẽ bằng mã" đã bỏ (11/12/2026): hai video toàn hình khối bị chủ đánh giá quá kém.

Phim tài liệu dài của kênh là ảnh tĩnh có chuyển động máy quay, nên **có nguy cơ** bị xếp vào
"bản trình chiếu". Đây là suy luận, Meta không nói ảnh có chuyển động máy được tính thế nào.

## Hạn chế (giảm tiền, không cấm hẳn)

Bi kịch hoặc xung đột (tử vong, thương tích, sự kiện thảm khốc) · hoạt động phản cảm ·
vấn đề xã hội gây tranh cãi · ngôn từ nặng nề · nội dung phản cảm.

Đáng để ý khi kể chuyện cháy nổ pin, tai nạn, hỏng hóc.

## Điều kiện của chương trình

[Trang chương trình](https://www.facebook.com/business/help/1049081556813520?locale=vi_VN):

- Chỉ theo **lời mời**. Mẫu bày tỏ mối quan tâm không phải đơn đăng ký.
- Trả tiền cho **thước phim, ảnh, tin và bài viết chữ** — không chỉ video.
- **Thước phim tối thiểu 10 giây.** Lượt xem **dưới 5 giây không được tính**.
- Không tính: nội dung bị khiếu nại bản quyền, ngôn ngữ không hỗ trợ, đăng chéo từ trang khác,
  bài được quảng bá, bài đã xóa, tương tác giả.

**Mâu thuẫn chưa giải được:** trang chương trình nói trả tiền cho cả **ảnh** và **bài viết chữ**,
mà danh sách "định dạng bị cấm" lại cấm chuỗi ảnh. Mục "quảng cáo được nhúng" trong danh sách đó
nhắc đúng tên sản phẩm "Quảng cáo trong luồng", nên danh sách có vẻ là di sản từ thời quảng cáo
chèn vào video. Không giải được bằng văn bản — phải đo bằng cách dưới đây.

## Quốc gia và ngôn ngữ — chỗ quan trọng nhất

[Trang quốc gia và ngôn ngữ](https://www.facebook.com/business/help/267128784014981?locale=vi_VN):
"thước phim đủ điều kiện nếu **được đăng ở** một số quốc gia".

- Danh sách có **70 nước**, gồm Thái Lan, Philippines, Indonesia, Malaysia, Singapore —
  **không có Việt Nam**. Đã kiểm cả bản tiếng Anh, cùng kết quả.
- **Tiếng Việt CÓ** trong danh sách ngôn ngữ.
- Cảnh báo riêng: "thước phim dùng nhiều ngôn ngữ có thể không đủ điều kiện" → **hạn chế chữ
  tiếng Anh trên hình**.
- Báo chí Việt Nam ([Hải Phòng](https://baohaiphong.vn/facebook-bat-dau-tra-tien-cho-nguoi-dung-viet-nam-543046.html),
  [CafeBiz](https://cafebiz.vn/facebook-tra-tien-cho-nguoi-dung-viet-nam-176260516065305035.chn), 5/2026):
  ở Việt Nam chương trình mới thử nghiệm giới hạn theo lời mời.

Chủ dự án đang trong luồng mời, nên **chưa kết luận được là bị chặn**.

## Cách biết chắc, thay vì đoán

Meta gán **trạng thái kiếm tiền cho từng bài**
([hướng dẫn](https://www.facebook.com/business/help/207871866579656?locale=vi_VN)):

> Meta Business Suite → **Nội dung** → cột **Trạng thái**
> (trên điện thoại: Bảng điều khiển dành cho người sáng tạo → Nội dung)

Bốn giá trị: *Đang bật kiếm tiền* · *Bị giới hạn* · *Bị tạm dừng* · *Không đủ điều kiện*.

**Khi chủ dự án hỏi về kiếm tiền, hãy xin ảnh chụp cột này trước khi phân tích.** Nó trả lời
dứt điểm câu hỏi định dạng hiện tại có được tính hay không — việc đọc chính sách không làm được.

Kháng nghị: **một lần mỗi video**, Meta xét trong khoảng 7 ngày
([hướng dẫn](https://www.facebook.com/business/help/304874908436039?locale=vi_VN)).

## Còn chưa biết

- Mốc "1.000.000 lượt xem trong 30 ngày" chủ dự án thấy trong app: **không có trang công khai nào
  của Meta mô tả**. Một blog bên thứ ba ghi nhận người khác thấy mốc 300.000 trong 28 ngày.
  Đồng hồ 30 ngày chạy từ lúc nào, có cộng dồn mọi bài không — chưa rõ.
- Nhãn AI: chủ dự án chốt **không bật**. Meta vẫn có thể tự gắn. Đã nói một lần, không nhắc lại.

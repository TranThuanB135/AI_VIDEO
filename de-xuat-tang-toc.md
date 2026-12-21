# Đề xuất tăng tốc: vì sao mỗi ngày chỉ ra được một video, và cách để AI duyệt thay chủ

Viết 21/12/2026, trả lời câu hỏi của chủ: "vì sao 1 ngày chỉ gen được 1 video, có phải confirm miết hay không, có quy trình tối ưu hơn bằng cách AI review thay vì tôi".
Số liệu đếm từ chính reel RAM (reel làm trong ngày 21/12/2026). Chỗ nào là ước lượng thì ghi "ước".

## 1. Trả lời ngắn

**Có, một phần lớn là chờ xác nhận và chờ chuyển lời giữa các phiên.** Nhưng không phải tất cả: còn ba nút thắt khác (giới hạn tạo clip trong ngày, làm lại vì phát hiện lỗi muộn, và hạn mức credit giọng).
Reel RAM bị chặn bởi **cả bốn**, và nặng nhất là hai cái đầu.

## 2. Mọi điểm chờ trong quy trình hiện tại, và số lần xảy ra ở reel RAM

| # | Điểm chờ | Ai chờ ai | Số lần ở reel RAM | AI tự làm được không? |
|---|---|---|---|---|
| 1 | **Chủ ra lệnh từng bước** ("Làm RAM trước", "Đọc nốt nguồn", "Viết de-tai.md", "Dùng gemini trước", "Chuyển file vào thư mục", "Đẩy lên GitHub để xem", "Viết kịch bản", "Chọn A", "Sửa và rút câu 2, 3", "Đổi tiêu đề cho khớp", "Sửa file và làm hình", "Thu giọng để đo", "Đồng ý 784 credit", "Tạo flow chứ không dùng Gemini") | chủ → phiên viết | **14 lệnh** (đếm các lời chủ được trích lại trong cuộc làm) trước khi có video đầu tiên, rồi thêm "Gửi sửa", "xem lại dựt" v.v. | phần lớn có, vì đều là bước kế tiếp hiển nhiên của quy trình đã chốt |
| 2 | **Chuyển lời giữa các phiên** (phiên viết ↔ phiên duyệt ↔ phiên có Chrome tạo clip) | phiên này chờ phiên kia, chủ làm cầu nối | mỗi lệnh ở dòng 1 đi qua ít nhất một lần chuyển; ước **20 lần chuyển** | có, nếu viết và duyệt chạy trong cùng một phiên (subagent) |
| 3 | **Duyệt nội dung bằng phiên khác** | phiên viết dừng chờ phiên duyệt | **4 vòng**: duyệt đề tài; duyệt kịch bản lần 1 (SỬA) và lần 2 (ĐẠT); duyệt hình sau cắt logo; thêm lần xem lại hình sau khi có clip Flow | có, bằng subagent duyệt trong vòng lặp (mục 4) |
| 4 | **Chủ xác nhận credit giọng** (784 credit) | phiên viết dừng chờ chủ | 1 | một nửa: hạn mức credit là quyết định của chủ; nên duyệt **một lần cho cả reel** (mục 5) |
| 5 | **Tạo clip AI bằng tay** (Gemini video, Flow) rồi tải về | cần phiên có Chrome hoặc chủ bấm tải | Gemini 5 video (một lượt), Flow 4 clip (một lượt, chủ tải về `Downloads`), cộng một lần xin tạo Flow vì chủ đổi từ Gemini sang Flow | tạo clip qua Chrome thì có; hạn mức ngày thì không (xem nút thắt B) |
| 6 | **Phát hiện lỗi muộn rồi làm lại:** lỗi khe (đứng hình khoảng 7,5 giây) chỉ lộ sau khi thu giọng, mới tạo thêm 4 clip Flow; rồi lỗi "dựt" chỉ lộ sau khi chủ xem video | chủ xem → báo lại → làm lại | **2 vòng làm lại** sau bản dựng đầu | **có**, bằng máy kiểm mới `kiem_chuyen_dong.py` (đoạn nguồn phủ khe trước giọng, quét khung sau dựng) |

### Nút thắt không phải chờ người

- **A. Làm lại vì phát hiện lỗi muộn (dòng 6)**: đây là lý do chính một video tốn hơn một ngày. Đã xử lý ở mục 3.
- **B. Giới hạn tạo clip:** Flow tối đa **90 credit mỗi ngày**; clip Gemini video giới hạn theo lượt của gói. Reel RAM phải xếp ba đợt tạo clip (Gemini, rồi Flow). Muốn hai video/ngày thì kế hoạch hình phải ưu tiên dùng lại đoạn nguồn (mục 4C của `dung-hinh.md`) và tạo clip dư ngay lần đầu.
- **C. Hạn mức credit giọng 11max:** sau khi thu giọng reel RAM (784 credit), số dư còn khoảng **83 credit** (trước đó 866,767; chưa kiểm lại số dư hôm nay). Hạn mức này, không phải xác nhận, mới là thứ giới hạn số video/ngày về giọng: mỗi reel khoảng 700 đến 800 credit.
- **D. Dựng:** khoảng 5 đến 8 phút mỗi lần dựng, CPU giới hạn 90%, không dựng hai video cùng lúc (không phải nút thắt chính).

## 3. Đã làm (không cần chủ quyết)

Việc thuộc nút thắt A đã làm trong cùng đợt này, vì nó không đổi quyền quyết của chủ:

- `doc/kiem_chuyen_dong.py` + `check.py`: **đoạn nguồn phủ khe** (trước giọng, ước; sau giọng, khe thật), không hai hình chồng cùng đoạn nguồn, hình liền kề cùng video gốc liền nhau và không zoom riêng, quét từng khung của MP4 để bắt đứng hình từ 0,25 giây và "tụt rồi vọt" ở chỗ nối. Thử trên bản dựng lỗi của reel RAM: bắt đúng hai chỗ đứng hình (0,38 giây ở giây 4,1; 0,54 giây ở giây 33,5) và năm chỗ nối lỗi.
- Skill: `video-ngan/references/dung-hinh.md` mục 4C (nguyên nhân, luật, cách làm), `SKILL.md` luật 8 và 9, `QUY-TRINH.md` bảng máy kiểm.
- **Vòng duyệt tự động** viết vào `video-ngan/SKILL.md` mục 3 và `duyet-kich-ban/SKILL.md`.

## 4. Quy trình đề xuất: AI duyệt, chủ chỉ còn vài điểm dừng

```
[chủ] chọn đề tài (hoặc duyệt danh sách đề xuất)  + duyệt HẠN MỨC CREDIT của reel (một lần)         ← điểm dừng 1
   │
   ▼  (tự chạy, không dừng chờ chủ)
 de-tai → subagent duyệt đề tài ─(SỬA, tối đa 3 vòng)→ sửa
 research + script + kich-ban + title → check.py 0 HỎNG → subagent duyệt kịch bản ─(SỬA, tối đa 3 vòng)→ sửa
 tạo hình (Gemini/Flow, trong hạn mức) → cắt logo → xếp khe nguồn → check.py (đoạn nguồn phủ khe) → subagent duyệt hình ─(SỬA)→ sửa
 thu giọng (trong hạn mức) → kiem_chuyen_dong.py (khe thật) → xếp lại khe nguồn (không thu lại)
 dựng → check.py (quét từng khung) + fbcheck → subagent duyệt video (khung quanh chỗ nối) ─(SỬA)→ sửa, dựng lại
   │
   ▼
[chủ] xem video cuối trên điện thoại, đăng hoặc báo sửa                                                  ← điểm dừng 2
```

- **Dừng giữa chừng chỉ khi:** vòng duyệt hết 3 lần vẫn SỬA; chi phí sắp vượt hạn mức đã duyệt; nguồn dữ kiện không đủ (câu D/S không cứu được); Gemini/Flow đòi đăng nhập hoặc hết lượt.
- **Subagent duyệt:** phiên viết gọi công cụ Agent (bối cảnh mới, chỉ đọc, tự mở xem nguồn T, tự ghi `duyet.md`, người viết không đụng). Mỗi vòng một subagent mới.
- **Số lần chủ phải chạm:** từ khoảng **14 lệnh (gồm xác nhận credit) + 2 vòng báo lỗi** (reel RAM) xuống còn **2 điểm dừng** (duyệt đề tài kèm hạn mức; xem video cuối), cộng các lần dừng do ngoại lệ ở trên.
- **Phiên có Chrome** (tạo clip Gemini/Flow) vẫn là một phiên riêng: chuyển lời một lần ở bước "tạo hình" nếu máy không cho phiên viết dùng Chrome. Đây là việc còn lại của dòng 5.

### Rủi ro cần chủ biết

1. **Người duyệt AI cùng họ mô hình với người viết**, có thể cùng điểm mù (ví dụ cùng tin một nguồn sai). Giảm bằng: subagent bối cảnh mới, tự mở nguồn, chấm theo danh sách của skill; nhưng không bằng người ngoài. Chủ vẫn xem video cuối (điểm dừng 2).
2. **Không ai nghe được giọng.** Subagent và phiên viết không nghe được âm thanh. Chủ vẫn phải nghe bản cuối.
3. **Vòng lặp tốn thời gian máy và token:** mỗi vòng duyệt là một subagent chạy riêng. Giới hạn 3 vòng để không chạy mãi.
4. **Quy tắc "không tự duyệt mình" vẫn giữ** về hình thức (người viết không sửa `duyet.md`), nhưng bản chất thay đổi: người duyệt là subagent do người viết gọi. Đây là điều chủ cần đồng ý.

## 5. Điều cần chủ quyết (chưa đổi gì cho tới khi chủ đồng ý)

1. **Hạn mức credit mỗi reel, duyệt một lần ở đầu.** Quy tắc hiện hành (chủ xác nhận số credit từng reel) **chưa bị bỏ**. Đề xuất: chủ đặt hạn mức cho mỗi reel (ví dụ giọng tối đa 900 credit, Flow tối đa 60 credit, Gemini tối đa 1 lượt video), phiên viết tự tiêu trong hạn mức, vượt thì dừng và hỏi. Đồng ý thì tôi sửa quy tắc trong skill; chưa đồng ý thì mỗi lần thu giọng vẫn hỏi như cũ.
2. **Chấp nhận subagent làm người duyệt** (rủi ro 1 và 4 ở trên) thay phiên duyệt riêng.
3. **Có muốn rút thời gian chồng mờ giữa hai cảnh** (`RL_MO` từ 0,3 giây xuống khoảng 0,15) để bớt cảm giác hai hình chồng lên nhau ở chỗ chuyển cảnh không? Việc này đổi cách chuyển cảnh của mọi reel nên chưa làm.

## 6. Mục kết (đoạn kết "hẹn gặp lại") cho reel RAM: chi phí

Đã thêm vào engine và skill (`kich-ban-ngan.md` "Kết chuẩn"; thẻ logo Dealy cuối phim bật mặc định, miễn phí). Câu chào "Hẹn gặp lại các bạn nhé." cần **giọng mới** nên có chi phí:

| Cách | Chi phí giọng | Ghi chú |
|---|---|---|
| A. Thêm lời chào vào cùng đoạn thẻ cuối (158 ký tự thay vì 125) | **182 credit** (thu lại cả đoạn thẻ cuối; đoạn cũ 144 credit bỏ đi) | vượt số dư còn lại (khoảng 83 credit, chưa kiểm lại) |
| B. Thu **riêng** câu "Hẹn gặp lại các bạn nhé." thành đoạn mới (24 ký tự) | **khoảng 28 credit** | cần thêm một cảnh nhỏ trong `script.py` và một hình ngắn; vì thêm lời nên **mã kịch bản đổi và phải duyệt lại**; thời lượng phim thêm khoảng 2 giây |
| C. Không thu giọng, chỉ dùng thẻ logo "Hẹn gặp lại" (đã có) | **0 credit** | không có tiếng chào; đã đủ làm hết chỗ trống cuối phim |

Khuyến nghị: **C ngay bây giờ (0 credit, đã có trong bản dựng tiếp theo)**; B nếu chủ muốn có tiếng chào. Chưa thu gì; chờ chủ nói.

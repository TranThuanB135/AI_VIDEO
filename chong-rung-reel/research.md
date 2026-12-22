# Kiểm chứng — video ngắn "Video chạy mà không rung: điện thoại đã cắt bớt mép hình"

Viết theo luật 3 giây đầu 13/12/2026 (`.claude/skills/video-ngan/SKILL.md`). Ngày đọc nguồn: **13/12/2026**.
Mọi sơ đồ (`doc/canh/chong_rung.py`) là **hình vẽ minh họa cơ chế**, phong cảnh trong khung là tranh vẽ, không phải
khung hình quay thật. Ứng dụng camera và công tắc "Chống rung" là giao diện vẽ lại kiểu chung, tên nút trên máy thật
khác nhau tùy hãng.

## Vì sao đề tài này đáng làm (`topic_why`)

- **sai:** người quay tưởng chống rung "miễn phí"; chống rung điện tử lấy phần mép cảm biến làm vùng đệm nên khung
  ra không còn là toàn bộ cảm biến (AA).
- **tin (độ quan tâm):** "Samsung vs Vivo Camera Stability Test" 11 triệu lượt xem trong 4 ngày (YouTube, xem
  13/12/2026; chỉ đọc tiêu đề và lượt xem, không dùng hình). Đây là video viral, không phải tin báo chí.

## 3 giây đầu (`mo_dau='canh-la'`)

- Giây 0: người thật vừa chạy vừa cầm điện thoại quay (`st_chay_quay`, Pixabay).
- Giây ~1,5: điện thoại vẽ lại rung mạnh, phong cảnh trên màn hình đứng im (`mk_man_hinh_im`).
- Cảnh lạ trước mắt: cái máy rung, cái hình thì không.

## Móc câu

- Câu 1 (9 từ, kiểu `'ban'`): "Bạn chạy rung cả người, video vẫn đứng im."
- Người xem thắc mắc: tay rung như vậy, sao video vẫn đứng im?
- Câu 6 trả lời (~53%): máy cắt bớt phần mép, dịch khung ngược chiều tay.
- Sau đáp án 2 câu: hậu quả (góc quay hẹp lại), câu kết đảo "bạn không thấy hết những gì máy quay".

## Từng câu và nguồn

| Câu | Dữ kiện | Nguồn |
|---|---|---|
| 2 | OIS dùng con quay hồi chuyển MEMS (một con chip) để đo chuyển động | AA: "uses a micro-electromechanical system (MEMS) gyroscope to detect movement" |
| 3 | tay lệch trái thì camera dịch phải để bù | AA (ví dụ trong bài: tay sang trái, camera sang phải) |
| 4 | phần mềm (EIS) làm thêm một lớp, có cái giá | AA: EIS là phần mềm, giới hạn chính là bị cắt khung |
| 5–6 | cảm biến rộng hơn khung ra; phần mép làm vùng đệm để khung dịch trong đó, giữ chủ thể đứng yên | AA: "With EIS enabled, you no longer see the entire sensor in the output" |
| 7 | góc quay hẹp lại khi bật chống rung điện tử | suy ra từ AA (khung ra nhỏ hơn cảm biến); dùng chữ "thường" vì tùy máy |
| 8 | câu kết | — |

Con số: 0. Mốc năm: 0.

## Nguồn

- **AA** — Android Authority, "What is image stabilization? OIS, EIS, and HIS explained", 21/11/2023 (sửa 25/11/2023):
  https://www.androidauthority.com/image-stabilization-1087083/

## Chưa chắc / đã bỏ

- Không nói Samsung hay Vivo chống rung tốt hơn (chưa xem video so sánh, chỉ đọc tiêu đề).
- Không nói "gimbal" trong điện thoại (AA nói gimbal là phụ kiện ngoài).
- AA viết EIS dùng gia tốc kế ở thân bài và con quay ở phần hỏi đáp: lời đọc chỉ nói "con chip đo từng cú rung", không nói tên cảm biến.

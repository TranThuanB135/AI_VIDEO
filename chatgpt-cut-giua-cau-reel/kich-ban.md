# Kịch bản: ChatGPT cụt giữa câu (tin sự cố OpenAI 18/12/2026)

Câu hỏi của người xem: "Sao ChatGPT đang trả lời thì dừng giữa chừng, có phải máy tôi lỗi không?"
Kiểu kết: luu
Kỹ thuật dùng: 1 (câu hỏi của người xem, gỡ lo ngay ở câu 2), 2 (đi từ chỗ bực: đang đọc thì cụt), 5 (con số 14 tiếng rưỡi), 6 (câu 2: "chưa chắc lỗi ở máy bạn"), 8 (câu 7 nhắc lại hai việc cần làm), kết bằng mời lưu
Độ dài: 7 câu, 130 từ đọc (số đọc thành chữ), khoảng 38 giây cộng ngắt nghỉ khoảng 41 giây (0,296 giây một từ; trong khoảng 35–45 giây của số liệu trang)
Bản này do Claude mây duyệt ĐẠT 18/12/2026, giữ nguyên chữ. Bản đầu 10 câu bị cắt câu 3–5 (streaming, tài liệu API) vì dễ bị hiểu là nguyên nhân trong khi OpenAI chưa nêu.
Mốc nguồn và mức T/K từng câu: `research.md`. Giờ Việt Nam = UTC + 7.

| Câu | Phần | Lời đọc (show) | Giọng |
|---|---|---|---|
| 1 | Mở | ChatGPT đang trả lời thì cụt giữa câu? | bực nhẹ như chính người xem, nhanh; nhấn "cụt giữa câu" (đứng cuối câu, ngắt 0,3 giây trước "giữa câu") |
| 2 | Mở (gỡ lo) + tin | Chưa chắc lỗi ở máy bạn: lúc 0 giờ 8 phút sáng 18/12, OpenAI báo một số câu trả lời có thể kết thúc sớm. | trấn an, chậm lại ở "chưa chắc lỗi ở máy bạn", ngắt 0,4 giây sau dấu hai chấm, rồi đọc đều như đọc tin; giờ giấc rõ từng số, "kết thúc sớm" hạ giọng cuối câu |
| 3 | Tin | Họ chưa nói nguyên nhân, chỉ nói tỉ lệ lỗi đang giảm. | bình tĩnh, thẳng; nhấn "chưa nói nguyên nhân", ngắt 0,3 giây sau dấu phẩy, "tỉ lệ lỗi đang giảm" nhẹ lại (tin không xấu thêm) |
| 4 | Bất ngờ (số) | Điều đáng chú ý: sự cố cùng tên này từng xảy ra hôm 7/12, và lần đó kéo dài hơn mười bốn tiếng rưỡi. | hơi bất ngờ, hạ giọng như tiết lộ ở "điều đáng chú ý", ngắt 0,3 giây sau dấu hai chấm; ngắt 0,4 giây trước "hơn mười bốn tiếng rưỡi", đọc con số chậm và rõ |
| 5 | Việc làm | Nên gặp câu cụt, hãy xem status.openai.com trước khi sửa máy hay đổi mạng. | rõ, chắc, như chỉ đường; đọc địa chỉ "status chấm openai chấm com" tách từng cụm, ngắt 0,3 giây trước "trước khi sửa máy" |
| 6 | Việc làm | OpenAI hướng dẫn: ChatGPT báo lỗi thì bấm Regenerate để thử lại, không được thì tải lại trang. | rõ, chậm, như chỉ đường; ngắt 0,3 giây sau dấu hai chấm, "Regenerate" đọc tách rõ, ngắt 0,3 giây trước "không được thì tải lại trang" |
| 7 | Kết (luu) | Lưu video này lại, lần sau câu trả lời cụt giữa chừng thì làm đúng hai bước đó. | dứt khoát, ấm; nhấn "lưu video này lại", ngắt 0,3 giây sau dấu phẩy, nhịp chậm dần ở "đúng hai bước đó" |

## Chuyển lời đọc sang `say` (không chữ số)

`say` không có chữ số, `show` viết số cho dễ đọc, hai bên cùng số câu và dấu chấm.

- Câu 2: say "không giờ tám phút sáng mười tám tháng mười hai"; show "0 giờ 8 phút sáng 18/12".
- Câu 4: say "hôm bảy tháng mười hai"; show "hôm 7/12".
- Câu 5: say "status chấm openai chấm com"; show "status.openai.com".
- Chữ "Regenerate" (câu 6) là tiếng Anh, giọng 11max có thể đọc lạ: thử một câu ngắn trước khi gen cả bài (người duyệt dặn); không nghe được thì kiểm bằng nhận dạng giọng và báo chủ nghe lại.

## Tự soát trước khi gửi duyệt (4 điều của mục "Tránh mơ hồ")

- **Ai, cái gì, ở đâu, bằng cách nào:** OpenAI, sự cố "Elevated errors with ChatGPT conversations", trang status.openai.com, giờ 17:08 UTC = 0 giờ 8 phút sáng 18/12 giờ Việt Nam; nút Regenerate và mục tải lại trang theo bài trợ giúp OpenAI. Chưa xác minh vị trí nút trong app thật.
- **Nguồn:** mọi câu dữ kiện mức T, dòng nguồn ở `research.md`. Hai câu K là câu hỏi (1) và lời kêu gọi lưu (7).
- **Làm theo được ngay:** câu 5–7 có việc cụ thể, nhưng hướng dẫn chính thức là cho báo lỗi và kẹt vòng quay, không riêng câu cụt (Giới hạn 3 trong `research.md`); "xem trang trạng thái trước" là lời khuyên của kênh (Giới hạn 4).
- **Không đoán nguyên nhân:** câu 3 nói thẳng OpenAI chưa nêu nguyên nhân.

## Nếu sự cố đã đóng (Resolved) trước khi gen giọng

Chỉ đổi câu 3 (đã được người duyệt dặn trước), giữ nguyên các câu còn lại. Giờ khắc phục phải lấy từ status.openai.com (UTC + 7) rồi ghi vào `research.md` (mức T) trước khi đổi.

| Câu | Lời đọc thay | Giọng thay |
|---|---|---|
| 3 | OpenAI báo đã khắc phục lúc <giờ Việt Nam đọc thành chữ>. | rõ, nhẹ nhõm vừa phải, đọc giờ chậm và rõ |

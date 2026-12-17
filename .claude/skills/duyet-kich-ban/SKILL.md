---
name: duyet-kich-ban
description: Duyệt tổng thể kịch bản reel Dealy TRƯỚC khi gen giọng 11max và dựng bản chính. Đọc từng câu bắt lỗi mơ hồ (ai, cái gì, ở đâu, bằng cách nào; có nguồn không; làm theo được ngay không), chấm cả bài theo tám kỹ thuật viết, kiểm kiểu kết, ghi chú giọng, tiêu đề khớp nội dung, rồi viết duyet.md với kết luận ĐẠT hoặc SỬA. Dùng khi đã có script.py, research.md, kich-ban.md của một reel, khi chủ dự án nói "review", "duyệt kịch bản", "kiểm tra nội dung có mơ hồ không", hoặc trước mọi lần xin chủ duyệt credit giọng.
---

# Duyệt kịch bản trước khi gen giọng

Chủ chốt 17/12/2026: **"review tổng thể trước khi gen giọng và gen video chính"** và **"kiểm tra lại nội dung xem có điểm nào
trình bày mơ hồ hay không"**. Các luật máy kiểm cũ (`check.py`) không làm ra video tốt: chúng đếm chữ, đếm số, đếm câu, nhưng
không đọc xem câu có rõ không. Skill này là bước đọc đó. `check.py` vẫn chạy, nhưng chỉ lo phần kỹ thuật.

Người duyệt có thể là Claude trên mây (vai "soạn và duyệt" trong `QUY-TRINH.md`) hoặc Claude Code trên máy chủ. Người duyệt
**không được là người vừa viết kịch bản trong cùng một lượt**: viết xong, nghỉ, rồi đọc lại như người lạ, hoặc giao cho phiên khác.

## 1. Đầu vào

Thư mục reel `<ten>-reel/` phải có:

- `script.py` (lời đọc `say`, phụ đề `show`, `conf(hook_q=..., ket=...)`)
- `research.md` (bảng từng câu: Mức T/D/S/K, nguồn chính, hình chứng minh)
- `kich-ban.md` (bảng từng câu có cột **Giọng**, khuôn ở mục 5)
- `title.txt`

Chạy `python check.py ../<ten>` trước. Mục HỎNG kỹ thuật phải sửa xong mới duyệt nội dung. `check.py` in **mã kịch bản**
(10 ký tự): chép vào `duyet.md`.

## 2. Đọc cả bài một lượt, như người xem lần đầu

Đọc to toàn bộ `show` từ đầu đến cuối, không mở `research.md`. Rồi trả lời, mỗi câu một dòng trong `duyet.md`:

1. **Câu hỏi nào của người xem?** Sau câu 1–2, người lạ có biết video trả lời câu hỏi gì của họ không? So với `hook_q`.
2. **Bất ngờ ở đâu?** Chỉ ra câu cụ thể làm người xem khựng lại (họ đã gặp mà không để ý, ý quen bị cãi, lý do không ngờ).
   Không chỉ ra được câu nào thì bài **không có bất ngờ**: SỬA.
3. **Đặc thù ở đâu?** Có tên, số, việc thật, góc Việt Nam mà chỉ đề tài này có không? Thay tên đề tài bằng đề tài khác mà bài
   vẫn đọc được thì bài **chung chung**: SỬA.
4. **Một hình ảnh so sánh?** Có một ẩn dụ xuyên bài không, hay ba ẩn dụ lẫn nhau, hay không có?
5. **Một mạch?** Mỗi câu có đẩy câu chuyện đi tiếp một bước không? Đánh dấu câu bỏ được.
6. **Kết?** Câu cuối là kết luận mang đi được, việc làm ngay, lời mời lưu (video mẹo) hay lời hẹn (khi phần sau có thật)? Có hỏi
   mở hay xin bình luận không? Kiểu kết có đúng `conf(ket=...)` không?
7. **Tiêu đề khớp nội dung?** Dòng 1 `title.txt` hứa gì, video có giữ lời hứa đó không (số mẹo, tên sản phẩm, con số)?

Tám kỹ thuật và ví dụ: `video-ngan/references/kich-ban-ngan.md` mục 1. Bài không cần đủ tám, nhưng **phải có** kỹ thuật 1
(câu hỏi của người xem), ít nhất một trong 4, 6, 7 (chỗ bất ngờ), và 8 hoặc kiểu kết khác hợp tình huống.

## 3. Đọc từng câu: bắt lỗi mơ hồ

Với **mọi câu**, hỏi bốn điều. Câu nào trượt một điều thì ghi vào bảng ở `duyet.md` kèm cách sửa.

| Hỏi | Trượt khi |
|---|---|
| **Ai / cái gì / ở đâu / bằng cách nào?** | Thiếu chủ thể, thiếu điểm bắt đầu, tên nút hay menu chưa xác minh trên app thật, chữ chung chung ("cái đó", "nhiều người", "link ai gửi") |
| **Có nguồn không?** | Câu khẳng định không có dòng mức T trong `research.md`; câu suy luận viết như sự thật |
| **Người xem làm theo được ngay không?** | Lời khuyên thiếu việc cụ thể, thiếu lý do, hoặc nói quá ("đừng bao giờ…") |
| **Người xem nhận ra được không?** | Nêu một khái niệm mà không nói cách nhận ra nó trên máy của họ |

### Bảy lỗi mơ hồ đã gặp thật (kịch bản bảo mật Facebook, 17/12/2026)

| Lỗi | Câu (đã rút gọn) | Vì sao mơ hồ | Sửa thế nào |
|---|---|---|---|
| Đường vào menu thiếu điểm bắt đầu, tên nút chưa xác minh | "Vào Cài đặt, chọn Bảo mật…" | Cài đặt của máy hay của app? Mở từ đâu? Tên nút trên app thật có đúng chữ đó không? | Ghi từ điểm bắt đầu người xem đang thấy ("Mở Facebook, bấm ảnh đại diện góc phải…"), và xác minh từng tên nút trên app thật (ảnh chụp hoặc trang trợ giúp chính thức, ghi vào `research.md`) |
| Câu giả định nói như sự thật | "Cái máy cũ bạn bán năm ngoái vẫn đăng nhập Facebook của bạn." | Người xem có thể không bán máy nào; câu khẳng định điều không biết | Đổi thành điều kiện: "Nếu bạn từng bán hay cho máy cũ, nó có thể vẫn còn đăng nhập." |
| Khái niệm không nói cách nhận ra | "Xóa các máy lạ khỏi tài khoản." | "Máy lạ" trông thế nào trong danh sách? | Nói dấu hiệu nhận ra: tên máy, nơi đăng nhập, lần dùng cuối mà bạn không nhớ |
| Khẳng định không nguồn | "Kẻ gian ít khi đoán mật khẩu." | Ai nói? Số nào? | Tìm nguồn chính (mức T) hoặc bỏ câu |
| Lời khuyên thiếu tên, thiếu lý do, nói quá | "Đừng dùng SMS." | SMS để làm gì? Vì sao? Thay bằng gì? "Đừng" có quá không? | "Mã đăng nhập gửi qua tin nhắn có thể bị chặn khi kẻ gian chiếm số điện thoại; dùng ứng dụng tạo mã như Google Authenticator thì an toàn hơn." (kèm nguồn) |
| Từ chung chung | "Đừng bấm link ai gửi." | Link nào, ai gửi, gửi qua đâu? | Nói đúng loại: "link lạ gửi qua Messenger báo tài khoản bị khóa" |
| Tiêu đề lệch nội dung | Tiêu đề "5 mẹo", kịch bản sau khi sửa chỉ còn 3 | Người xem thấy thiếu, mất tin | Sửa tiêu đề theo nội dung cuối cùng; rà lại tiêu đề mỗi lần bỏ câu |

## 4. Kiểm giọng

Đọc cột **Giọng** của `kich-ban.md` cùng lời đọc:

- Mỗi câu có ghi chú (cảm xúc, ngắt, nhấn), và ghi chú **hợp nghĩa câu** (câu bất ngờ thì không ghi "đều đều").
- Chỗ ngắt ghi trong bảng đã có dấu `<#x#>` trong `say` chưa; cảm xúc đã có `cam=` trên `shot()` chưa (nếu chọn truyền vào 11max).
- Giọng nói chuyện: câu ngắn, có "bạn", hỏi rồi đáp liền; không đọc như sách.

## 5. Khuôn `kich-ban.md`

```markdown
# Kịch bản: <tên reel>

Câu hỏi của người xem: <hook_q>
Kiểu kết: <chot | luu | viec | hen>
Kỹ thuật dùng: <1, 4, 6, 8 ...>

| Câu | Phần | Lời đọc (show) | Giọng |
|---|---|---|---|
| 1 | Mở | Bạn đã dùng AI agent mà không biết? | tò mò, nhanh, nhấn "không biết" |
| 2 | Mở | Máy bạn đang cầm cũng chạy được. | yên tâm, chậm lại, ngắt 0,3 giây trước "cũng" |
| ... | | | |
| 9 | Kết | Nên nhớ một điều: ... | chắc chắn, chậm, ngắt 0,5 giây sau "một điều" |
```

Mỗi câu của `show` một dòng, cả câu thẻ cuối. `check.py` chặn nếu thiếu dòng hoặc ô Giọng dưới hai chữ.

## 6. Viết `duyet.md`

```markdown
# Duyệt kịch bản: <tên reel>

Mã kịch bản: <10 ký tự check.py in ra>
Người duyệt: <ai, ngày giờ>

## Cả bài
1. Câu hỏi của người xem: ...
2. Bất ngờ ở câu: ...
3. Đặc thù: ...
4. Hình ảnh so sánh: ...
5. Một mạch (câu bỏ được): ...
6. Kết: ...
7. Tiêu đề khớp nội dung: ...

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 3 | khẳng định không nguồn | tìm nguồn T hoặc bỏ |

Kết luận: SỬA          ← hoặc ĐẠT khi bảng "Từng câu" trống và cả bài trả lời được 7 câu
Chủ duyệt: chưa         ← điền ngày và lời chủ khi chủ đã đọc kịch bản và đồng ý, ví dụ "17/12 chủ nhắn: ok"
```

- **Kết luận: ĐẠT** chỉ khi bảng "Từng câu" không còn lỗi và cả bảy câu ở mục 2 có câu trả lời cụ thể.
- **Chủ duyệt:** chỉ điền khi chủ dự án đã đọc chính bản này và nói đồng ý (ghi ngày và lời chủ). Người duyệt **không** tự điền.
- Sửa kịch bản xong thì `check.py` in mã mới; mã trong `duyet.md` phải khớp. Sửa một chữ sau khi duyệt là phải duyệt lại.
- `run.py` chặn bước giọng và dựng bản chính nếu mã lệch, chưa ĐẠT hoặc chủ chưa duyệt.

## 7. Gửi chủ

Gửi chủ **một lần**: toàn bộ lời đọc (đánh số câu), cột giọng, tiêu đề, kết luận duyệt và số credit ước tính. Chủ duyệt nội
dung và credit cùng lúc. Viết bằng tiếng Việt dễ hiểu, không dán bảng kỹ thuật.

## 8. Không làm

- Không sửa kịch bản thay người viết trong `duyet.md`: ghi lỗi và cách sửa, để người viết sửa rồi duyệt lại.
- Không chấm ĐẠT vì `check.py` sạch. Máy sạch chỉ nghĩa là kỹ thuật đúng.
- Không thêm luật máy kiểm mới từ một lỗi duy nhất: ghi lỗi vào bảng mục 3 trước, gặp lại mới bàn.

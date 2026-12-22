---
name: duyet-kich-ban
description: Duyệt đề tài TRƯỚC khi viết, rồi duyệt tổng thể kịch bản reel Dealy TRƯỚC khi gen giọng 11max và dựng bản chính. Duyệt đề tài (de-tai.md), kiểm riêng 3 giây đầu, so với số liệu thật của trang, đọc từng câu bắt lỗi mơ hồ (ai, cái gì, ở đâu, bằng cách nào; có nguồn không; làm theo được ngay không), chấm cả bài theo tám kỹ thuật viết, kiểm kiểu kết, ghi chú giọng, tiêu đề khớp nội dung, rồi viết duyet.md với kết luận ĐẠT hoặc SỬA. Dùng khi chọn đề tài reel mới, khi đã có script.py, research.md, kich-ban.md của một reel, khi chủ dự án nói "review", "duyệt kịch bản", "kiểm tra nội dung có mơ hồ không", hoặc trước mọi lần xin chủ duyệt credit giọng.
---

# Duyệt kịch bản trước khi gen giọng

Chủ chốt 17/12/2026: **"review tổng thể trước khi gen giọng và gen video chính"** và **"kiểm tra lại nội dung xem có điểm nào
trình bày mơ hồ hay không"**. Các luật máy kiểm cũ (`check.py`) không làm ra video tốt: chúng đếm chữ, đếm số, đếm câu, nhưng
không đọc xem câu có rõ không. Skill này là bước đọc đó. `check.py` vẫn chạy, nhưng chỉ lo phần kỹ thuật.

Người duyệt có thể là Claude trên mây (vai "soạn và duyệt" trong `QUY-TRINH.md`) hoặc Claude Code trên máy chủ. Người duyệt
**không được là người vừa viết kịch bản trong cùng một lượt**: viết xong, nghỉ, rồi đọc lại như người lạ, hoặc giao cho phiên khác.

## Thứ tự

| Mục | Khi nào | Ra |
|---|---|---|
| 0. Duyệt đề tài | **trước khi viết** một chữ | `de-tai.md`, Kết luận đề tài: ĐẠT hoặc BỎ |
| 2. Đọc cả bài | kịch bản xong, `check.py` sạch | `duyet.md` mục "Cả bài" |
| 3. 3 giây đầu | cùng lúc | `duyet.md` mục "3 giây đầu" |
| 4. So với số liệu trang | cùng lúc | `duyet.md` mục "So với số liệu" |
| 5. Từng câu, 6. Giọng | cùng lúc | `duyet.md` mục "Từng câu" |

Số liệu thật của trang nằm ở `references/so-lieu-trang.md` (có ngày và nguồn). Mục 0, 3, 4 đều so với tệp đó.

## 0. Duyệt đề tài (trước khi viết)

Chủ chốt 17/12/2026: đề tài nhạt thì viết hay mấy cũng khó. **Đề tài không qua thì không viết.** Trả lời năm câu vào
`<ten>-reel/de-tai.md`, mỗi câu bằng điều cụ thể, không bằng tính từ:

1. **Người xem Việt có quan tâm không?** Câu hỏi của họ bằng lời của họ (`hook_q`), và họ gặp chuyện này ở đâu trong đời
   thật (máy đang cầm, tin tuần này, chuyện ở Việt Nam). Người xem trang đa số từ 35 tuổi trở lên, chưa theo dõi trang
   (`references/so-lieu-trang.md`): họ có hiểu đề tài mà không cần biết trước gì không?
2. **Bất ngờ hay góc riêng ở đâu?** Viết ra **một câu** làm người xem khựng lại (điều họ tin bị cãi, việc họ đã làm mà không
   để ý, lý do không ngờ). Không viết được câu đó thì BỎ.
3. **Có hình không?** Mỗi loại cảnh lấy hình từ đâu (`QUY-TRINH.md` mục "Hình"): sản phẩm, sự kiện có thật cần hình chính
   thức; giao diện app cần ảnh trang trợ giúp hoặc mockup; còn lại là hình AI. Chủ không quay, không chụp gì: không tính đến
   hình chủ tự làm. Sản phẩm, sự kiện chính của đề tài mà không có hình chính thức nào thì BỎ.
   Điều kiện về hình ghi trong `de-tai.md` sẽ được chép vào prompt (`video-ngan` 0c luật 5b), nên viết mỗi điều kiện thành một việc thấy được trên hình.
   **Không đặt điều kiện cấm dáng máy thật** ("không dáng iPhone", "không Dynamic Island", "không tai thỏ", "không cụm camera của hãng"): chủ muốn hình chân thật (22/12/2026).
   Chỉ cấm logo, dấu hiệu thương hiệu thật và chép giao diện ứng dụng thật (`video-ngan` 0c luật 8).
4. **Ai đã làm rồi, mình khác ở đâu?** Tìm nhanh hai ba video cùng đề tài (Facebook, YouTube, TikTok tiếng Việt). Ghi mình khác ở
   góc kể, ở dữ kiện mới, hay ở việc người xem làm theo được. Không khác thì BỎ hoặc đổi góc.
5. **Dạng gì, khớp số liệu trang không?** Mẹo làm được ngay (dạng được lưu nhiều nhất), giải thích vì sao, hay tin. Độ dài dự kiến
   theo mục 4 bên dưới.

Khuôn `de-tai.md`:

```markdown
# Đề tài: <tên>

Câu hỏi của người xem: ...
1. Quan tâm: ...
2. Câu bất ngờ: ...
3. Hình 3 giây đầu: ...   Hình còn lại: ...
4. Đã có ai làm: <tên kênh, link> — mình khác ở: ...
5. Dạng và độ dài: ...

Kết luận đề tài: ĐẠT      ← hoặc BỎ, kèm lý do
```

`check.py` chặn nếu thiếu `de-tai.md` hoặc thiếu dòng "Kết luận đề tài: ĐẠT".

## 1. Đầu vào

Thư mục reel `<ten>-reel/` phải có:

- `script.py` (lời đọc `say`, phụ đề `show`, `conf(hook_q=..., ket=...)`)
- `research.md` (bảng từng câu: Mức T/D/S/K, nguồn chính, hình chứng minh)
- `kich-ban.md` (bảng từng câu có cột **Giọng**, khuôn ở mục 7)
- `title.txt`
- `de-tai.md` (mục 0, đã ĐẠT)
- `assets/_sheet.jpg` hoặc `output/_nhap/<chu-de>/xem-thu.jpg` nếu đã có (để xem khung hình 3 giây đầu)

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

## 3. Kiểm riêng 3 giây đầu

Gần như mọi reel của trang mất người xem ở **giây 3–5** (`references/so-lieu-trang.md`). Đọc riêng câu 1 và cảnh đầu, che hết
phần còn lại, rồi trả lời:

1. **Nói gì?** Câu 1 một mình có nói được video về cái gì và vì sao người xem nên ở lại không? Một ý, không liệt kê nhiều thứ
   (bài thấp nhất trang mở bằng câu liệt kê ba thứ). Đọc to mất bao nhiêu giây?
2. **Chữ gì trên hình?** Chữ trên khung đầu (tiêu đề lớn, phụ đề) có đọc được trong một giây, tối đa bốn chữ cho dòng lớn,
   không trùng y lời đọc? Tắt tiếng mà chỉ nhìn chữ thì người xem có hiểu không?
3. **Hình gì ở 0,1 giây, 1,5 giây, 3 giây?** Ghi từng mốc. Hình ở 0,1 giây phải cho thấy **chính điều câu 1 nói**, rõ, sáng,
   đang chuyển động (ảnh chính thức, hình AI hay mockup đều được). Trượt khi: hình không liên quan câu 1, người lạ không liên
   quan đề tài, ảnh mờ, khung tối đứng yên, hình AI có chữ sai.
4. **Nghe, nhìn có cùng một ý không?** Câu 1 nói về cái gì thì hình 0–3 giây phải cho thấy chính cái đó.
5. **Câu 1 có bắt đầu bằng lời chào người xem không?** (luật chủ 18/12/2026, bắt buộc) "Chào các bạn, ..." ngắn, rồi vào ngay câu
   hỏi gây tò mò, gộp trong cùng một câu. Không có lời chào, hoặc chào đứng riêng một câu, hoặc chào dài dòng thì **HỎNG**.
   `check.py` cũng chặn việc thiếu lời chào; người duyệt vẫn đọc để chắc câu hỏi sau lời chào đủ rõ (mục 5A).

Có xem được khung hình thật thì xem (`preview.py` ra `xem-thu.jpg`); chưa có thì đọc danh sách cảnh trong `script.py` và ghi rõ
"chưa xem hình thật". Trượt một điều là SỬA.

## 4. So với số liệu thật của trang

Mở `references/so-lieu-trang.md` và so. **Chỉ trích số có trong tệp đó, ghi kèm ngày đọc**; không có số thì ghi "chưa có số",
không đoán.

1. **Mở đầu giống bài nào?** Cách mở (hình 0,1 giây, câu 1) giống bài giữ tốt hay bài giữ kém của trang? Ghi tên bài và tỉ lệ 3s.
2. **Độ dài:** giải thích 35–45 giây; không quá 60 giây (gợi ý của trợ lý AI của Meta 16/12, bộ B). Dài hơn thì nói câu nào bỏ.
3. **Chỗ bất ngờ ở giây mấy?** Ước theo thứ tự câu (khoảng 2,5–3 giây một câu). Nên rơi vào giây 8–12, không để cuối (bộ B).
4. **Kết hợp dạng không?** Video mẹo: có các bước bấm rõ trên hình để người xem lưu lại. Không xin chia sẻ, bình luận.
5. **Số đã cũ chưa?** Số cũ hơn 14 ngày thì ghi rõ, và nhắc chủ gửi ảnh số liệu mới (cách cập nhật ở cuối tệp số liệu).

Khác số liệu không tự động là SỬA: ghi rõ khác ở đâu và vì sao vẫn giữ, để chủ quyết. Riêng mở đầu bằng hình không liên quan câu 1,
người lạ, khung đứng yên (mục 3.3) thì SỬA.

## 5. Đọc từng câu: bắt lỗi mơ hồ

### 5A. Soát bắt buộc: đọc từng câu như người chỉ nghe (luật chủ 18/12/2026)

Chủ bắt được lỗi này ngay trước khi tạo giọng: nếu chủ không phát hiện thì đã gen video. Vì vậy bước này **bắt buộc** và nằm
trước bốn câu hỏi dưới đây. Cách làm:

1. **Che hết hình**, chỉ còn chữ của `say`/`show`. Đọc từng câu một mình, như người chỉ nghe hoặc chỉ đọc dòng chữ đó.
2. Hỏi: nghe riêng câu này có biết **cái gì, ở đâu, làm sao** không? Câu nào **phải nhìn hình mới hiểu** thì đánh **HỎNG** và
   ghi vào bảng "Từng câu" kèm cách sửa (viết bằng chữ điều mà hình đang chỉ).
3. Soát từ chỉ trỏ mơ hồ: "thế này", "như thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"... Từ nào chưa
   nói rõ nó là gì ngay trong câu hoặc câu liền trước thì HỎNG. (`check.py` chỉ nhắc LƯU Ý các từ này; máy không biết câu
   khác nào cũng phụ thuộc hình, nên **việc quyết là của người duyệt**.)
4. Ví dụ đã gặp: "Chào các bạn, quay TV bằng điện thoại thấy sọc chạy thế này?" HỎNG ("thế này" chỉ vào hình, chỉ nghe thì không
   biết là sọc nào) → "Chào các bạn, có bao giờ quay TV bằng điện thoại mà thấy vệt đen chạy ngang màn hình không?"

Ghi kết quả vào `duyet.md` mục "Đọc như người chỉ nghe" (khuôn ở mục 8): liệt kê câu nào đã đọc, câu nào HỎNG, hoặc
"đã đọc cả N câu, không câu nào phải nhìn hình mới hiểu".

### 5B. Bốn câu hỏi cho mọi câu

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

## 6. Kiểm giọng

Đọc cột **Giọng** của `kich-ban.md` cùng lời đọc:

- Mỗi câu có ghi chú (cảm xúc, ngắt, nhấn), và ghi chú **hợp nghĩa câu** (câu bất ngờ thì không ghi "đều đều").
- Chỗ ngắt ghi trong bảng đã có dấu `<#x#>` trong `say` chưa; cảm xúc đã có `cam=` trên `shot()` chưa (nếu chọn truyền vào 11max).
- Giọng nói chuyện: câu ngắn, có "bạn", hỏi rồi đáp liền; không đọc như sách.

## 7. Khuôn `kich-ban.md`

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

## 8. Viết `duyet.md`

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

## 3 giây đầu
1. Câu 1 nói: ... (đọc mất ... giây)
2. Chữ trên hình: ...
3. Hình 0,1s / 1,5s / 3s: ... / ... / ...   (đã xem hình thật hay chỉ đọc script.py)
4. Nghe và nhìn cùng một ý: ...
5. Câu 1 bắt đầu bằng lời chào người xem: ... (trích nguyên câu 1)

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng từng câu: ... (câu nào phải nhìn hình mới hiểu thì ghi vào bảng "Từng câu" là HỎNG; từ chỉ trỏ mơ hồ đã soát: ...)

## So với số liệu (references/so-lieu-trang.md, số đọc ngày ...)
1. Mở đầu giống bài: ...
2. Độ dài: ...
3. Bất ngờ ở khoảng giây: ...
4. Kết hợp dạng: ...
5. Số đã cũ chưa: ...

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| 3 | khẳng định không nguồn | tìm nguồn T hoặc bỏ |

Kết luận: SỬA          ← hoặc ĐẠT khi bảng "Từng câu" trống, cả bài trả lời được 7 câu, 3 giây đầu không trượt
Người duyệt: Claude mây  ← người duyệt nội dung (phiên khác người viết); chủ không duyệt nội dung từ 17/12/2026
```

- **Kết luận: ĐẠT** chỉ khi `de-tai.md` đã ĐẠT, bảng "Từng câu" không còn lỗi, cả bảy câu ở mục 2 có câu trả lời cụ thể,
  3 giây đầu (mục 3, gồm lời chào ở câu 1) không trượt, mục "Đọc như người chỉ nghe" (5A) đã ghi và không còn câu nào phải nhìn hình mới hiểu,
  và mục "So với số liệu" đã ghi đủ (khác số liệu thì có lý do).
- **Người duyệt: Claude mây:** Claude trên mây duyệt nội dung thay chủ, ở phiên khác người viết. Phiên vừa viết kịch bản không tự duyệt mình.
  Từ 21/12/2026 (chủ: "AI review thay vì tôi") phiên viết được **giao việc duyệt cho một subagent mới** (công cụ Agent, bối cảnh trống, chỉ đọc, tối đa 3 vòng sửa-duyệt; xem `video-ngan/SKILL.md` mục 3, "Vòng duyệt tự động"). Subagent ghi `duyet.md` với dòng `Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)`; phiên viết **vẫn không tự ghi hay sửa** `duyet.md`. Subagent tự mở xem nguồn T, không tin ghi chú của người viết.
  Duyệt hình thêm một mục: **chỗ nối và khe** (mục 4C của `video-ngan/references/dung-hinh.md`): đoạn nguồn phủ khe, không hai hình chồng cùng đoạn nguồn, hình liền kề cùng video gốc liền nhau; kết có lời chào "hẹn gặp lại" (`kich-ban-ngan.md`).
- **Credit:** từ 17/12/2026 chủ bỏ luôn bước hỏi credit. Không còn dòng "Credit:" trong `duyet.md`; chỉ ghi số credit ước tính vào báo cáo.
- Sửa kịch bản xong thì `check.py` in mã mới; mã trong `duyet.md` phải khớp. Sửa một chữ sau khi duyệt là phải duyệt lại.
- `run.py` chặn bước giọng và dựng bản chính nếu mã lệch, chưa ĐẠT hoặc thiếu "Người duyệt: Claude mây".

## 9. Báo chủ (chỉ báo, không chờ duyệt)

Từ 17/12/2026 chủ **không duyệt nội dung**: Claude mây duyệt (mục trên). Chủ cũng không xác nhận credit. Chỉ báo chủ **ngắn**: tiêu đề, kết luận duyệt (ĐẠT) và **số credit
chính xác** để biết. Nội dung kịch bản chủ muốn xem thì gửi kèm, nhưng không chờ trả lời. Viết bằng tiếng Việt dễ hiểu,
không dán bảng kỹ thuật.

## 10. Không làm

- Không sửa kịch bản thay người viết trong `duyet.md`: ghi lỗi và cách sửa, để người viết sửa rồi duyệt lại.
- Không chấm ĐẠT vì `check.py` sạch. Máy sạch chỉ nghĩa là kỹ thuật đúng.
- Không thêm luật máy kiểm mới từ một lỗi duy nhất: ghi lỗi vào bảng mục 5 trước, gặp lại mới bàn. (Ngoại lệ 18/12/2026: hai luật
  lời chào và câu chữ rõ do chính chủ đặt nên đã vào `check.py`: lời chào là HỎNG, từ chỉ trỏ là LƯU Ý.)
- Không bịa số liệu trang, không lấy số từ trí nhớ: chỉ từ `references/so-lieu-trang.md` hoặc ảnh chủ gửi, kèm ngày.
- Không viết kịch bản khi `de-tai.md` chưa ĐẠT.
- Không chấp nhận hình AI giả làm sản phẩm, sự kiện, giao diện app có thật (chủ chốt 17/12/2026). Điện thoại AI có dáng như máy thật (tai thỏ, lỗ camera, Dynamic Island, cụm nhiều ống kính) mà không logo, không tên hãng, lời đọc không nói là máy hãng nào thì **không phải** giả làm sản phẩm: không bắt lỗi (chủ 22/12/2026, `video-ngan` 0c luật 8). Không chấp nhận hình là ảnh chụp trang web hay tài liệu toàn chữ (chủ chốt 18/12/2026); mỗi câu phải có hình minh họa đúng nội dung. Mỗi hình AI
  `check.py` liệt kê (LƯU Ý "có hình AI"), người duyệt xem từng hình và ghi vào `duyet.md`.
- Không bao giờ đề nghị chủ quay hay chụp hình cho video.
- Không chấp nhận hình hoặc clip Gemini còn logo ngôi sao ở góc dưới phải, hoặc bỏ logo bằng tô đè hay AI (chủ đặt 18/12/2026: chỉ cắt khung giữ x 0,07 đến 0,93, y 0 đến 0,86 rồi phóng lại 9:16; `video-ngan/references/dung-hinh.md` mục 4B). Người duyệt mở xem từng hình Gemini đã cắt, ghi vào mục hình của `duyet.md` (không sót logo, không mất nội dung chính); `check.py` chặn nếu credits.json thiếu `cat_logo`.

---
name: video-ngan
description: Làm reel 30-60 giây khổ dọc 9:16 cho trang Dealy (giải thích công nghệ, công nghệ tương lai) theo quy trình 17/12/2026 - viết kịch bản bằng tám kỹ thuật học từ video thật, kết theo tình huống, ghi chú giọng từng câu, duyệt tổng thể (skill duyet-kich-ban) trước khi gen giọng 11max "Cừu Ngộ Đạo", rồi dựng bằng engine doc/ (kind='short') với hình thật có giấy phép và giao vào output/<chu-de>-<yyyymmdd> kèm title.txt. Dùng khi chủ dự án yêu cầu làm reel, video ngắn, viết kịch bản reel, hoặc sửa một reel đã dựng bằng bộ doc.
---

# Làm reel cho Dealy (viết lại 17/12/2026)

Đọc **`QUY-TRINH.md`** ở gốc repo trước: ai làm gì, mười bước, máy kiểm gì. Skill này là cách làm từng bước.

Vì sao viết lại: chủ chê kịch bản **mơ hồ, không bất ngờ, không đặc thù**, khung hình không bắt mắt, hơn 10 reel kết bằng câu hỏi
mở không hiệu quả, và **các luật duyệt cũ không làm ra video tốt**. Bản cũ (566 dòng) dồn luật theo ngày; luật nào còn hiệu lực
đã chuyển nguyên văn vào `references/luat-chu-chot.md` (đề tài, nguồn, hình, credit, chú thích) và `references/dung-hinh.md`
(kỹ thuật hình). Chỗ nào đã đổi thì ghi ở đầu hai tệp đó.

## 0. Mặc định đã chốt với chủ dự án — không hỏi lại

- **Chỉ một bản dọc 1080×1920.**
- **Giọng "Cừu Ngộ Đạo" qua 11max, kể cả bản thử.** Không đặt `voice=` trong `script.py`. Tốn **1,15 credit mỗi ký tự**,
  khoảng **15,5 credit mỗi giây** phim. Bản xem thử miễn phí là `preview.py --video` (không tiếng).
- **Gen giọng và dựng bản chính chỉ sau khi duyệt tổng thể (Claude mây duyệt thay chủ)** (17/12/2026, `run.py` chặn). Chủ không duyệt nội dung và không xác nhận credit. Từ 21/12/2026 người duyệt có thể là **subagent duyệt riêng chạy trong vòng viết-duyệt-sửa** (mục 3).
- **Giao vào `output/<chu-de>-<yyyymmdd>/`** kèm `title.txt` và `info.txt`. Dựng lại trong ngày ra `-2`, `-3`, không đè.
- **Không xin thích, chia sẻ, bình luận**; **không kết bằng câu hỏi mở**. Kết theo tình huống (`conf(ket=...)`).
- **Chủ dự án không quay, không chụp gì cho video** (chốt lại 17/12/2026). Không bao giờ yêu cầu chủ quay, chụp hay xuất hiện.
  Mọi hình do Claude Code tải hoặc tạo: bảng chọn nguồn ở `QUY-TRINH.md` mục "Hình".
- **Hình AI giống ảnh thật, chỉ cho cảnh chung** (chủ chốt 17/12/2026 chiều, thay luật "kiểu tranh" và quyết định 10/12): tay cầm điện thoại,
  người ngồi làm việc, phòng máy chủ... Sản phẩm, sự kiện, người có thật vẫn dùng ảnh chính thức. **Khi đăng phải BẬT nhãn "Thông tin về AI"**
  của Facebook cho video có hình AI giống thật (`check.py`, `info.txt`, `fbcheck.py` nhắc). Video không có hình AI giống thật thì không cần.
- **Không đăng, không lên lịch Facebook** thay chủ.

## 1. Đề tài

Chỉ **giải thích công nghệ và công nghệ tương lai** (AI, chip, robot, vũ trụ, năng lượng, cơ chế bên trong món đồ người xem đang
cầm). Không làm cảnh báo lừa đảo, hacker, mẹo bảo mật chung, tin luật, đồ gia dụng (số liệu ở `references/luat-chu-chot.md` mục 1).

Đề tài đáng làm khi:

1. Có **một câu hỏi thật của người xem** nói được bằng lời của họ (`conf(hook_q=...)`). Không nói được thì chưa có đề tài.
2. Trả lời được ít nhất một trong: người xem **đang làm sai** gì (`sai`), **tuần này** có tin (`tin`), **đang xảy ra ở Việt Nam**
   (`vn`). Ghi vào `conf(topic_why={...})`.
3. Biết **lấy hình từ đâu** cho từng loại cảnh: sản phẩm, sự kiện có thật thì hình chính thức; giao diện app thì ảnh trang trợ
   giúp chính thức hoặc mockup vẽ bằng code; còn lại là hình AI (`QUY-TRINH.md` mục "Hình").
4. **Tìm hình trước khi chốt đề tài** (nhánh hình-trước, 17/12/2026): lập kế hoạch hình từng câu trong `tai-nguyen.json` mục
   `"cau"` (`{"y": ..., "hinh": [khóa...]}`, mọi khóa khai trong `"muc"`) rồi chạy `python tai_nguyen.py ../<ten> --du-hinh`.
   **THIẾU HÌNH thì đổi đề tài**, không lấp bằng clip kho chung chung. Máy kiểm (`doc/nguon_hinh.py`): mỗi câu có ít nhất một
   hình chính (ảnh Commons đúng tệp, ảnh sản phẩm thật của hãng, hình AI giống thật); **không ảnh chụp trang chữ làm hình chính** (HỎNG, 18/12/2026); 
   nguồn kiểm chứng ghi ở `research.md`, không đưa lên hình; hình đầu của câu 1 không phải clip kho; từ 15 hình khác nhau; clip kho chỉ phụ,
   tối đa 1/3. Kết quả ghi vào `de-tai.md` khi duyệt đề tài; luật hình AI vẫn theo `QUY-TRINH.md` (được dùng cả ở 3 giây đầu).

**Duyệt đề tài trước khi viết** (skill `duyet-kich-ban` mục 0): ra `de-tai.md` có "Kết luận đề tài: ĐẠT". Đề tài không qua
thì không viết; `check.py` và `run.py` chặn nếu thiếu.

## 2. Viết kịch bản — việc quan trọng nhất

Đọc **`references/kich-ban-ngan.md`** trước khi viết một chữ. Tóm tắt:

- **Tám kỹ thuật** học từ video thật (mẫu Duy Luân): câu hỏi của người xem và gỡ lo ngay; đi từ chỗ người xem bực; một hình ảnh
  so sánh; khoảnh khắc tự nhận ra; số từ việc làm thật; dám cãi ý quen rồi chốt phe; một lý do bất ngờ; kết bằng nhắc lại kết luận.
- **Khung**: mở (câu hỏi + gỡ lo) → gài bất ngờ → giải thích bằng một hình ảnh so sánh → kết theo tình huống.
- **Kết** (`ket`): `chot`, `luu` (video mẹo: mời lưu lại để làm theo), `viec`, `hen` (khi phần sau có thật).
- **Giọng**: `kich-ban.md` có cột Giọng cho mọi câu; ngắt `<#0.4#>` trong `say`, cảm xúc `shot(cam=...)`.
- **Không mơ hồ**: mỗi câu trả lời được ai/cái gì/ở đâu/bằng cách nào, có nguồn, làm theo được ngay.
- **Câu mở luôn bắt đầu bằng lời chào người xem** (luật chủ 18/12/2026): "Chào các bạn, ..." ngắn, rồi vào ngay câu hỏi gây tò mò
  trong cùng một câu. `check.py` chặn nếu thiếu.
- **Câu chữ rõ khi chỉ nghe hoặc đọc riêng** (luật chủ 18/12/2026), không dựa vào hình mới hiểu. Cấm từ chỉ trỏ mơ hồ ("thế này",
  "cái này", "như vậy") khi chưa nói rõ là gì. Sai: "Chào các bạn, quay TV bằng điện thoại thấy sọc chạy thế này?" Đúng: "Chào các
  bạn, có bao giờ quay TV bằng điện thoại mà thấy vệt đen chạy ngang màn hình không?" Viết xong che hình, đọc to từng câu.

Ra ba tệp: `kich-ban.md` (bảng câu + giọng), `script.py`, `title.txt` (tiêu đề qua skill `tieu-de`, phải khớp nội dung).

## 3. Duyệt trước khi tốn credit

Dùng skill **`duyet-kich-ban`**: đọc cả bài, kiểm riêng **3 giây đầu**, **so với số liệu thật của trang**
(`duyet-kich-ban/references/so-lieu-trang.md`), rồi bắt lỗi mơ hồ từng câu. Người duyệt nội dung là **Claude trên mây, ở phiên khác người viết** (chủ chốt 17/12/2026: chủ không duyệt nội dung nữa). Ra `duyet.md`
với **mã kịch bản** do `check.py` in, **Kết luận: ĐẠT/SỬA**, dòng **Người duyệt: Claude mây**. Chủ cũng không xác nhận credit
nữa (chủ chốt 17/12/2026): chỉ ghi số credit chính xác vào báo cáo.

### Vòng duyệt tự động (chủ yêu cầu 21/12/2026: "AI review thay vì tôi", không chuyển lời giữa các phiên)

Reel RAM chờ chủ và chờ chuyển lời giữa các phiên khoảng 15 lần (xem `de-xuat-tang-toc.md` ở gốc repo). Từ nay **người viết tự chạy vòng viết, duyệt, sửa
cho tới khi đạt, mà không dừng chờ chủ**, bằng một **subagent duyệt riêng** (công cụ Agent, `general-purpose`, bối cảnh mới, chỉ đọc):

1. Người viết xong `script.py`, `research.md`, `kich-ban.md`, `title.txt`, chạy `python check.py ../<ten>` tới khi **0 HỎNG** (máy kiểm rẻ nhất, chạy trước).
2. Giao subagent: "Đọc skill `duyet-kich-ban` và các tệp của `<ten>`; **chưa biết gì về cuộc trò chuyện của người viết**; duyệt đúng các mục của skill đó
   (3 giây đầu, so số liệu trang, từng câu mơ hồ, tám kỹ thuật, kết, giọng, tiêu đề khớp); **tự mở xem các nguồn T bằng công cụ của mình**, không tin ghi chú
   của người viết; ghi `duyet.md` (đúng khuôn, mã kịch bản do `check.py` in), dòng `Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)`; **không sửa
   tệp nào khác**; trả về danh sách lỗi theo thứ tự nặng nhẹ và kết luận ĐẠT hoặc SỬA."
3. Kết luận SỬA: người viết sửa **đúng các lỗi nêu**, chạy lại `check.py`, giao **một subagent mới** (không tái dùng) duyệt lại. **Tối đa 3 vòng.** Vòng 3 vẫn SỬA thì
   **dừng và báo chủ** kèm danh sách lỗi còn lại (đây là điểm chủ phải quyết).
4. Hình: sau khi cắt logo và xếp khe (mục 5 và `dung-hinh.md` mục 4C), giao một subagent duyệt hình riêng: xem bảng ảnh `assets/_sheet.jpg`, khung đầu/giữa/cuối từng clip,
   khung quanh mỗi chỗ nối, đối chiếu cột "Hình chứng minh" của `research.md`; kiểm logo, nhân vật cùng một người, vật không nhãn, không chữ đọc được, tay đủ ngón.
5. **Người viết không bao giờ tự ghi hay sửa `duyet.md`** và không tự viết "Người duyệt". Subagent là phiên khác người viết (không có bối cảnh của người viết), nên `run.py`
   vẫn thấy đủ: mã khớp, ĐẠT, người duyệt "Claude mây". Máy kiểm của engine (`check.py`, `fbcheck.py`, `kiem_chuyen_dong.py`) **không bị bỏ**, chỉ chạy trước và chạy lại sau.
6. Hạn chế nói thẳng: subagent cùng họ mô hình với người viết nên có thể cùng điểm mù; **không nghe được giọng** và chỉ xem được vài khung. Vì vậy chủ vẫn xem bản cuối.
   **Quy tắc credit (chủ xác nhận số credit giọng và Flow của từng reel) chưa đổi**: đề xuất "duyệt một lần hạn mức credit mỗi reel" nằm ở `de-xuat-tang-toc.md`, chỉ áp dụng khi chủ đồng ý.

Điểm dừng còn lại với chủ: (a) xác nhận hạn mức credit (theo quy tắc hiện hành), (b) xem video cuối trước khi đăng, (c) vòng duyệt hết 3 lần vẫn SỬA.

## 4. Luật không được phá (tóm tắt; nguyên văn ở `references/luat-chu-chot.md`)

1. **Không bịa.** Mỗi câu lời đọc có dòng trong bảng `research.md`, cột **Mức**: chỉ **T** (đã tự đọc nguồn chính) và **K** (câu
   không nêu dữ kiện, tối đa một phần ba) được dùng. Còn D hay S thì `run.py` chặn (luật 11).
2. **Hình theo loại cảnh** (chủ chốt 17/12/2026, `QUY-TRINH.md` mục "Hình"). Sản phẩm, sự kiện có thật thì dùng hình chính thức,
   **không** dùng hình AI giả làm vật thật, không dùng hình của sự kiện khác. **Không dùng ảnh chụp trang web, tài liệu toàn chữ làm hình** (chủ chốt 18/12/2026,
   `check.py` báo HỎNG); nguồn kiểm chứng ghi ở `research.md` và chú thích. Giao diện app đúng từng bước thì mockup vẽ bằng code. Còn lại hình AI là nguồn chính, kể cả 3 giây đầu. Không ghi nguồn trên video, không ảnh
   CC BY/BY-SA. Mỗi câu có **hình minh họa đúng nội dung câu** (clip kho, ảnh thật của hãng về sản phẩm, hoặc ảnh AI giống thật); nguồn kiểm chứng của câu ghi ở `research.md`.
3. **Credit**: báo con số chính xác cả thẻ cuối (chỉ báo, không chờ chủ), đặt `TTS11MAX_BUDGET` đúng mức làm trần. Chốt lời đọc xong
   mới gen giọng: sửa một chữ là đọc lại cả mục (luật 12).
4. **Chú thích `title.txt`** 10–380 ký tự, tối đa 5 hashtag, không link, không câu mồi, không dòng nguồn (luật 9, `doc/quydinh.py`).
5. **Không báo "xong"** khi chưa có MP4 chạy được, `check.py` và `fbcheck.py` không còn HỎNG.
6. **Claude không nghe được âm thanh**, chỉ xem được vài khung: luôn nói rõ chủ phải tự nghe và xem cả đoạn.
7. **Luôn dựng qua engine `doc/`** (`run.py`, `reel.js`), không viết script dựng riêng.
8. **Không đứng hình, không nhảy cóc cùng cảnh, không "dựt"** (chủ chê reel RAM 21/12/2026; reel Siri cũng bị; `references/dung-hinh.md` mục 4C). Đoạn nguồn phải phủ hết khe **trước khi thu giọng** (clip nguồn dài hơn
   nhu cầu ít nhất 25%); hình liền kề từ cùng video gốc phải liền nhau và `frm = to`; sau khi thu giọng đo khe thật bằng `python kiem_chuyen_dong.py ../<ten>`; sau khi dựng `check.py` quét từng khung
   (HỎNG nếu đứng từ 0,25 giây hoặc "tụt rồi vọt" ở chỗ nối). Không tự sửa bằng cách thu lại giọng.
9. **Kết chuẩn** (chủ 21/12/2026): câu cuối là lời chào kết ("Hẹn gặp lại các bạn nhé.") và phim kết bằng thẻ logo Dealy (`kich-ban-ngan.md` mục 3, "Kết chuẩn").

## 5. Hình

**Thứ tự chọn hình (chủ chốt 17/12/2026 chiều):** ảnh/clip chính thức của sản phẩm (không ảnh chụp trang chữ, chủ chốt 18/12/2026) → clip kho (cảnh chung) →
hình AI giống thật (cảnh chung kho không có; khi đăng bật nhãn AI) → **hình vẽ bằng code chỉ là đường cuối, tối đa 1–2 cảnh mỗi video**. Đừng vẽ khung chat,
giao diện hay thẻ chữ bằng code cho cả bài: reel ChatGPT 17/12 làm 15 cảnh vẽ code bị chê "máy làm" và phải làm lại.

Kỹ thuật hình (3 giây đầu, nhịp cắt 1,5–2 giây, hình chứng minh, `tai-nguyen.json`, clip người, chuyển cảnh, bẫy độ sáng và viền):
**`references/dung-hinh.md`** và `references/giao-dien.md`. Giây 0 nên cho thấy **chính điều câu 1 nói** (cut đầu `vat=True`),
bằng ảnh chính thức, hình AI hay mockup đều được, miễn có chuyển động. Hình AI: `python hinh_ai.py ../<ten> <khoa> "<mô tả tiếng
Anh>"` (chưa chạy thử thật), mặc định giống ảnh thật (chỉ cảnh chung), không để chữ trong hình. Giao diện app: `mockup.py`, chữ do bộ dựng chèn.

**QUY ĐỊNH AI HÌNH VÀ VIDEO (chủ ban hành 19/12/2026, thắng mọi chỗ khác nếu mâu thuẫn): đọc `references/quy-dinh-ai-hinh-video.md` TRƯỚC khi lập kế hoạch hình và trước khi tạo bất kỳ hình hay clip AI nào.** Tóm tắt:
(1) **tìm hình có sẵn trước** (Commons, ảnh chính thức, clip kho có giấy phép), chỉ dùng AI khi không có hình phù hợp, mỗi mục AI ghi `"tim_co_san"`;
(2) **AI phải tạo ảnh chụp thật, cảnh quay thật, KHÔNG 3D, hoạt hình, tranh vẽ** (mẫu prompt trong tệp quy định);
(3) **Google Flow tối đa 90 credit mỗi ngày**: kiểm credit còn lại trước khi tạo, clip 3 giây, 360p rồi nâng 720p, model rẻ nhất đủ chất lượng
(Omni Flash 1.2, bảng credit trong tệp quy định, Claude phải xem lại khi nhà cung cấp đổi giá); hết 90 thì chuyển Gemini Pro (mục 2.2);
(4) Không gắn nhãn "Ảnh minh họa" (hay "Hình minh họa") lên video, không bao giờ (chủ chốt 19/12/2026: "sao lại có chữ đó vậy, loại bỏ ra khỏi video"). Việc báo hình AI chỉ làm bằng nhãn "Thông tin về AI" của Facebook khi đăng. `check.py` báo HỎNG nếu `head`, `kick` hay `label` của beat có chữ "minh họa".
(5) prompt đủ sáu ý (mục đích, bối cảnh, đối tượng và hành động, góc quay, ánh sáng và phong cách, điều cần có và KHÔNG được có), giữ nhất quán giữa các clip, kiểm đầu ra bằng năm câu hỏi, không tạo thử vô ích.

**Ba cách tạo hình AI** (thứ tự cũ 17/12/2026, **đã sửa theo quy định 19/12/2026**: ảnh AI đi Cloudflare, rồi Gemini Pro, rồi Google Flow; clip AI đi Google Flow trước, hết 90 credit thì Gemini Pro; Gemini API trả phí `tao_hinh.py` chỉ khi chủ bật thanh toán):
1. **Cloudflare, `hinh_ai.py`** trước: FLUX.1 schnell, khoảng 3 giây một ảnh, trong gói miễn phí. Ảnh vuông 1024, chất lượng đủ cho tranh
   phẳng minh họa (đã thử 17/12/2026).
2. **Gemini app qua Claude in Chrome** khi cần ảnh đẹp hơn hoặc Cloudflare không ra được. Claude Code **tự làm**, không nhờ chủ thao tác tay:
   dùng extension Claude in Chrome mở `https://gemini.google.com/app` (Chrome của chủ đã đăng nhập Google), gõ mô tả (lấy từ
   `python tai_nguyen.py ../<ten> --gemini`), tải ảnh về `assets/gemini/<khóa>.png`, chạy `--tat-ca` để nhập; credits.json ghi
   `ai: true`, nguồn "Gemini app". Chủ nói gói miễn phí tạo được **khoảng 20 hình** (theo lời chủ, chưa kiểm). Chỉ tạo ảnh, không làm gì khác
   trong tài khoản Google. **Gemini đòi đăng nhập hoặc báo hết lượt thì dừng và báo.** Mục video của Gemini có thể bị khoá: khi đó ảnh tĩnh dọc 9:16 và
   phải thêm chuyển động máy (zoom/lia, `dong` trong `tai-nguyen.json`). Đã chạy thật 18/12/2026 (reel `man-hinh-tv-soc`, 13 ảnh).
   **Luật bỏ logo Gemini (chủ đặt 18/12/2026, bắt buộc):** Gemini gắn logo ngôi sao 4 cánh ở góc dưới bên phải mỗi hình. Chỉ bỏ bằng cách **cắt khung**:
   giữ x từ 0,07 đến 0,93 và y từ 0 đến 0,86 (vẫn 9:16), rồi phóng lại về cỡ gốc. **Không tô đè lên logo, không dùng AI để xóa.** `tai_nguyen.py`
   (`--tat-ca`, hàm `cat_logo_gemini`) tự cắt khi nhập ảnh từ `assets/gemini/` và ghi `cat_logo` vào `credits.json`; `check.py` chặn (HỎNG)
   hình Gemini chưa ghi đã cắt. **Trước khi dựng, mở xem từng hình đã cắt** (`assets/<khóa>.jpg`, và từng clip nếu có) để chắc không còn sót logo
   và không mất nội dung chính (chân người, mép vật thể bị cụt thì báo hoặc chọn khung khác). Khung cận cắt thêm từ ảnh đã cắt thì không cần cắt lại.
3. **Gemini API, `tao_hinh.py`** chỉ khi chủ bật thanh toán Google (tháng 12/2026 khóa hiện có bị 429, hạn mức miễn phí của model ảnh bằng 0).
Những chỗ `references/dung-hinh.md` và `luat-chu-chot.md` đòi "hình thật, không hình tự vẽ" đã được thay bằng bảng chọn nguồn này.

## 6. Dây chuyền


```sh
cd doc
python tai_nguyen.py ../<ten> --du-hinh    # 0. kế hoạch hình "cau" đủ chưa; THIẾU HÌNH thì đổi đề tài
python tai_nguyen.py ../<ten> --gemini     #    (khi dùng ảnh Gemini app) in câu lệnh; Claude Code tự tạo qua Chrome, xem mục 5
python tai_nguyen.py ../<ten> --tat-ca     # hình vẽ code + ảnh Commons + ảnh AI + clip kho, rồi MỞ assets/_sheet.jpg ra xem
python fetch_media.py ../<ten>             # ảnh Commons khai bằng media() (nếu có)
python preview.py ../<ten>                 # XEM THỬ HÌNH, chưa tốn credit  ← luôn làm bước này trước
python check.py ../<ten>                   # kỹ thuật: beat, bảng Mức T/D/S, kiểu kết, ghi chú giọng; in MÃ KỊCH BẢN
#   → skill duyet-kich-ban: duyet.md "Kết luận: ĐẠT", dòng "Người duyệt: Claude mây"
python run.py ../<ten> --only audio        # giọng đọc (TỐN CREDIT), run.py chặn nếu duyet.md chưa đủ
python kiem_chuyen_dong.py ../<ten>        # MIỄN PHÍ: khe thật (từ giọng vừa thu) so với đoạn nguồn; thiếu thì xếp lại tu/den, thêm đoạn chưa dùng, KHÔNG thu lại giọng
python tai_nguyen.py ../<ten> --tat-ca     # cắt lại clip sau khi đổi tu/den (xóa assets/clips/<khóa>.mp4 cũ trước, nếu không nó không cắt lại)
python run.py ../<ten> --only srt
python run.py ../<ten> --only video        # ~1000 khung cho 40 giây, vài phút
python run.py ../<ten> --only check
python run.py ../<ten> --only deliver      # giao hàng + tự chạy fbcheck.py
```

**`preview.py` là bước tiết kiệm nhất.** Với video dạng beat nó chụp khung đầu (ảnh bìa) và một khung
gần cuối mỗi beat, ghép thành `output/_nhap/<chu-de>/xem-thu.jpg`, đo sẵn độ sáng và viền đen. `--video` ra
`output/_nhap/<chu-de>/nhap.mp4`. Nháp mới đè nháp cũ; bản giao thì không bao giờ bị đè.

**Thứ tự chặn trước khi tốn credit** (từ 21/12/2026 thêm: đoạn nguồn phủ khe, mục 4C): `research.md` có bảng `Mức` và không còn câu D/S (luật 11) → cột hình chứng minh đủ →
`check.py` sạch → `kich-ban.md` có ghi chú giọng → **duyệt tổng thể** (`duyet.md` ĐẠT, mã khớp) → báo con số credit (không chờ chủ) → mới chạy giọng.

**Chạy từng bước bằng `--only`**, đừng chạy một mạch, để báo chủ dự án theo mốc của lô:
danh sách móc câu + kịch bản + `research.md` → bản nháp chuyển động cả lô → thời lượng thật + credit còn lại
→ bảng số đo + thư mục giao.

**Giọng luôn là 11max, kể cả bản dựng thử.** Không tự chọn edge-tts vì thiếu khóa, vì muốn tiết kiệm
hay vì đang ở máy chủ đám mây: bản xem thử miễn phí là `preview.py` (không tiếng, không gửi gì lên 11max).
Thiếu `Keys\key.txt` thì dừng ở `preview.py` và báo chủ dự án, không đổi giọng.
Chỉ khi **chủ dự án yêu cầu rõ** giọng máy miễn phí mới đặt `conf(voice='vi-VN-NamMinhNeural', giong_mien_phi=True)`,
và nói rõ đó là bản thử giọng máy. Thiếu `giong_mien_phi=True` thì `check.py` và `run.py` chặn lại.
edge-tts chưa có giấy phép thương mại rõ ràng (xem VIDEOS.md), nên bản đăng luôn dựng bằng 11max.
Không viết dòng `voice=` vào `script.py` của reel mới: để trống là giọng Cừu Ngộ Đạo.
Máy chủ đám mây của Claude chặn việc tải Chromium, nên dựng trên máy Windows của chủ.

### CPU

Chủ dự án yêu cầu CPU không quá 90%. **Luôn dựng qua `run.py`**, không gọi thẳng `render.py`,
không dựng hai video cùng lúc. (`preview.py` chỉ chụp vài khung nên nhẹ.)


## 7. Máy kiểm gì

`check.py` chia ba mục: **LUẬT VIDEO NGẮN** (chặn), **GỢI Ý** (LƯU Ý, người duyệt quyết), **GIỌNG VÀ DUYỆT**. Danh sách luật nào
chặn, luật nào thành gợi ý, luật nào đã bỏ: `QUY-TRINH.md` mục "Máy kiểm gì". Máy **không** biết câu có rõ không, có bất ngờ không:
đó là việc của bước duyệt.

## 8. Sau khi đăng: đo rồi mới làm lô sau

**48 giờ sau khi đăng**, ghi vào bảng "Số liệu 48 giờ" trong `VIDEOS.md` (Meta Business Suite → Nội dung →
mở từng bài; Claude không đọc được, xin chủ chụp màn hình):

- tỉ lệ **lượt xem 3 giây / lượt tiếp cận** (móc câu giữ được người xem không),
- **thời gian xem trung bình** và **% xem hết**,
- **lượt lưu** và **lượt chia sẻ**,
- kiểu móc câu đã dùng (câu hỏi / trái niềm tin / con số bất ngờ).

Lô sau **giữ kiểu móc câu của 2 reel tốt nhất** lô trước. Chưa có số liệu thì nói thẳng là đang đoán.
Chép số mới vào `duyet-kich-ban/references/so-lieu-trang.md` theo mục "Cách cập nhật" ở cuối tệp đó, để bước duyệt so với số mới.


## 9. Còn hạn chế — phải nói thẳng mỗi lần

- **Hình trong kính phóng to** (`lens=`) mới có bốn kiểu về bộ nhớ và là hình vẽ.
- **Không có đoạn phim quay thật của chủ kênh** và sẽ không có. Hình lấy từ nguồn chính thức, hình AI và mockup; clip kho tải theo
  từ khóa nên **phải xem bảng ảnh** mới biết có khớp không.
- **Hình AI chưa chạy thử thật** (chưa có khóa Cloudflare), chưa biết chất lượng thực tế.
- **Người trong clip kho là người lạ, không phải người Việt trong đúng tình huống**, và giấy phép
  Pixabay không bảo đảm người trong hình đã ký đồng ý làm mẫu.
- **Máy chủ đám mây của Claude không tải được clip, không mở được Chrome**: bước tải hình và bước dựng
  chạy trên máy Windows của chủ (`D:\AI_VIDEO`).
- **Chưa biết Meta xếp video "ảnh thật + hoạt hình" vào đâu.** Cách biết chắc duy nhất là xem cột
  Trạng thái của từng bài trong Meta Business Suite.
- **Chưa kiểm chứng quyền dùng thương mại** của 11max và của giọng cộng đồng "Cừu Ngộ Đạo".
- **Cảm xúc giọng (`cam=`) chưa thử trên 11max**: chưa biết 11max có chuyển tiếp trường `emotion` cho MiniMax không.

## 10. Tệp tham khảo

- `references/kich-ban-ngan.md` — **cách viết** (tám kỹ thuật, khung, kết, giọng, tránh mơ hồ, mẫu đã học)
- skill `duyet-kich-ban` — **cách duyệt**, khuôn `kich-ban.md` và `duyet.md`
- `references/luat-chu-chot.md` — luật chủ đã chốt 11–16/12 (đề tài, nguồn, hình, credit, chú thích, làm theo lô, tiêu đề)
- `references/dung-hinh.md` — kỹ thuật hình
- `references/giao-dien.md` — layout beat, vùng an toàn, chữ
- `references/hoat-hinh.md` — `fx` canvas (cách cũ)
- `references/kiem-tien.md` — điều kiện kiếm tiền của Meta
- `references/de-xuat-tin-su-kien.md` — đề xuất chưa áp dụng cho dạng tin sự kiện

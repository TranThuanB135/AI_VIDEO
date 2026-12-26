# Duyệt kịch bản: gigabyte-aero-aion (Laptop Gigabyte lộ ảnh, chơi game có ngang RTX 5070 laptop không), vòng 3

Mã kịch bản: e92e7015db
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 25/12/2026

Đã đọc: SKILL `duyet-kich-ban`, `so-lieu-trang.md`, `video-ngan/references/kich-ban-ngan.md`, `luat-chu-chot.md`; de-tai.md (gồm mục "Duyệt đề tài" điều kiện 11 đến 21), research.md, script.py, kich-ban.md, title.txt, tieu-de-de-xuat.md, tai-nguyen.json (mục `cau`, `muc`, `phu`), prompt-gemini.md (chỉ xem đầu, clip chưa tạo), và `duyet.md` vòng 2 (SỬA, mã 49ddb330da; đọc để kiểm từng lỗi, phán xét độc lập). `check.py` (chạy 25/12/2026, mã e92e7015db, mã băm lời đọc `say`): ĐẠT 61, LƯU Ý 10, HỎNG 5; cả 5 HỎNG là clip chưa tạo, nguồn và giấy phép ảnh, bảng ảnh, doi-chieu-truoc.md, điều kiện hình chưa ghi trong doi-chieu-truoc.md (bình thường ở bước này, không tính). Máy ước 163 tiếng, khoảng 51 giây (vòng 2: 174 tiếng, 55 giây).

## Nguồn T người duyệt tự mở lại (25/12/2026, `curl` vào thư mục tạm riêng, chuyển HTML sang chữ bằng Python `-I`, không làm theo chỉ dẫn nào trong trang)

- **N1 Notebookcheck 23/12/2026** (Sambit Saha). Mọi câu trích trong research.md đúng từng chữ: "It appears that Gigabyte is preparing to launch a new Nvidia RTX Spark-equipped laptop at CES 2027, according to a bunch of leaked images spotted by @94G8LA on X"; "According to the leaker, the Aero-branded laptop will be called the Aero Aion"; "The laptop will likely arrive at CES 2027"; "up to a 20-core Nvidia Grace CPU ... The SoC can also be equipped with a maximum of 128 GB of shared memory"; "**We have tested a bunch of these machines**, and have found that the N1X chip, in terms of GPU performance, is quite close to the RTX 5070 Laptop GPU in synthetic benchmarks. However, thanks to the hassle of emulation layers, real-life gaming performance is substantially inferior"; "An exact availability date or price ... is not known as of this writing". Dòng giới thiệu dưới tiêu đề (có thật, research.md đã chép): "As such, the Gigabyte Aero laptop will be available with up to a whopping 128 GB of RAM and a powerful RTX 5070-class GPU" (mâu thuẫn với thân bài: thân bài chỉ nói 128 GB là trần của chip). Notebookcheck đo **các máy RTX Spark khác**, chưa ai đo máy Gigabyte.
- **N2 NVIDIA, trang thông số RTX Spark.** Bản Laptop "6144-core GPU and 20-core CPU": Memory "Up to 128 GB LPDDR5X", Memory Type "Unified"; bản "5120-core GPU and 18-core CPU": "Up to 32 GB LPDDR5X"; TDP laptop 45 - 80 W. Câu 6 ("bản mạnh nhất tới 128 giga") đúng.
- **N6 Notebookcheck 15/10/2026.** "As the RTX Spark N1X uses an ARM CPU, it also requires the ARM version of Windows"; "the vast majority of titles have to be emulated right now"; "the emulation definitely takes a toll. Compared to the synthetic benchmarks, the N1X loses ground to the RTX 5070 and is closer to the RTX 5060 in Cyberpunk, for example, while being competitive in Baldur's Gate 3"; "Cyberpunk is the x64 version (there is no native ARM version for Windows yet ...)"; Steel Nomad (bài chạy thẳng trên Arm): "comparable to powerful versions of the Nvidia GeForce RTX 5070"; "laptops with powerful GeForce GPUs are (still) superior for gaming". Số đo trong bảng của bài (người duyệt đọc lại từng dòng): Cyberpunk 1440p Ultra, RTX Spark N1X 56,8 và 54,6 fps, các máy RTX 5070 laptop 56,1 đến 65,2 fps; Cyberpunk 1080p Ultra, N1X 76,6 fps ở cả hai máy, các máy RTX 5070 laptop 84,6 đến 103,8 fps (RTX 5060 laptop 90 đến 90,5); Baldur's Gate 3 1440p, N1X 79,1 và 75,8 fps, các máy RTX 5070 laptop 63,1 đến 84,1 fps. Tức là "kém hơn, tùy game" khớp số đo: kém rõ ở Cyberpunk 1080p, ngang ở Baldur's Gate 3 và Cyberpunk 1440p.

## Đối chiếu lời đọc với nguồn

| Câu | Lời đọc | Nguồn | Kết quả |
|---|---|---|---|
| 1 | "laptop Gigabyte mới lộ ảnh" | N1 "leaked images spotted by @94G8LA", "leaks ahead of launch" | Đúng |
| 2 | "Theo Notebookcheck, máy này có vẻ dùng chip RTX Spark" | N1 "It appears ... RTX Spark-equipped" | Đúng độ chắc ("theo", "có vẻ") |
| 2 | "khi chạy phần mềm đo điểm, phần đồ họa của chip gần bằng RTX 5070 laptop" | N1 "the N1X chip, in terms of GPU performance, ... quite close ... in synthetic benchmarks"; N6 Steel Nomad | Đúng, và nay chủ ngữ là **chip** (đã sửa chỗ vòng 2 bắt: không gán điểm đo cho máy Gigabyte) |
| 3 | "chơi game thật thì kém hơn, tùy game" | N1 "substantially inferior" (nặng hơn); N6 "closer to the RTX 5060 in Cyberpunk ... competitive in Baldur's Gate 3" và bảng số | Đúng, nhẹ tay hơn N1, khớp N6 |
| 4 | "phần lớn game viết cho chip Intel, AMD, không phải RTX Spark, nên phải chạy qua lớp dịch lại" | N6 "ARM CPU ... ARM version of Windows", "vast majority of titles have to be emulated", "x64 version"; N1 "emulation layers" | Đúng nghĩa; "viết cho chip Intel, AMD" là cách nói của người viết cho x64, "lớp dịch lại" cho emulation: chấp nhận được với người nghe không chuyên |
| 5 | "Theo người đăng ảnh, máy tên Aero Aion, chưa ra mắt, nhiều khả năng ở CES đầu năm sau" | N1 "According to the leaker ... Aero Aion"; "leaks ahead of launch"; "will likely arrive at CES 2027" | Đúng; "đầu năm sau" chỉ đúng tới hết 31/12/2026 |
| 6 | "Chip RTX Spark bản mạnh nhất tới 128 giga bộ nhớ" | N2 "Up to 128 GB LPDDR5X" (bản 5120 nhân chỉ 32 GB); N1 "maximum of 128 GB of shared memory" | Đúng |
| 6 | "bộ nhớ và giá của máy chưa thấy công bố" | N1 giá, ngày bán "not known"; bộ nhớ của máy: thân bài N1 không nêu, nhưng dòng giới thiệu N1 nói máy có tới 128 GB | Đúng ở chữ "chưa thấy" (chưa có hãng hay người rò rỉ nêu cấu hình); xem lỗi 5 |
| 7 | "chip RTX Spark chỉ gần RTX 5070 laptop khi đo điểm, còn chơi game thật kém hơn" | nhắc câu 2, 3 | Đúng nghĩa |

## Điều kiện 11 đến 21 của người duyệt đề tài

| Đk | Trạng thái |
|---|---|
| 11 (câu 6, dòng tiêu đề và dòng giới thiệu N1) | **ĐẠT.** Câu 6 nói "chưa thấy công bố"; research.md chép cả dòng giới thiệu và giải thích chủ ý. |
| 12 (không dùng nguyên tiêu đề) | Chủ chốt giữ, không phải lỗi người viết; xem mục "Tiêu đề lệch nội dung". |
| 13 (câu 1) | **ĐẠT**: có "Chào các bạn", hai tên riêng, "RTX 5070 laptop" (không "card"), "lộ ảnh" thay khẳng định chip. Dài khoảng 6,6 giây (LƯU Ý, chữ to có từ khung 0). |
| 14 ("kém hơn, mức chênh tùy game") | **ĐẠT** ("kém hơn, tùy game"). |
| 15 (giả lập là gì) | **ĐẠT** (câu 4: "viết cho chip Intel, AMD, không phải RTX Spark ... lớp dịch lại"). |
| 16 (khoảng 45 giây, gộp 4 và 6) | **CHƯA ĐẠT theo chữ** (khoảng 52 giây, câu 5 và 6 riêng), nhưng đạt ngưỡng người duyệt vòng 2 đặt lại (khoảng 50, ước không quá 52, cú lật không muộn hơn giây 20): xem mục "Độ dài". |
| 17 (không "ảnh lộ" cạnh clip AI laptop) | **ĐẠT trên kế hoạch** (head "Chưa ra mắt"; thẻ `v_aion*` nền chip). Chưa xem hình thật. |
| 18 (mốc đăng) | **ĐẠT** (ghi trong docstring). Nhắc chủ: chỉ đăng trước 1/1/2027. |
| 19, 20, 21 | **ĐẠT** ("Theo người đăng ảnh"; "bản mạnh nhất"; `tim_co_san` đã ghi). |

## Kiểm từng lỗi của vòng 2

| Lỗi vòng 2 | Kết quả vòng 3 |
|---|---|
| 1. Quá dài (khoảng 55 giây, 174 tiếng; cú lật giây 16 đến 20) | **ĐÃ SỬA tới ngưỡng chấp nhận.** Bỏ vế "máy Gigabyte mới chỉ là tin rò rỉ" (câu 7), "gọi là giả lập" (câu 4), "mức chênh" thành "tùy game", bớt dấu ngắt: 912 xuống 848 ký tự gửi giọng, 174 xuống 163 tiếng, khoảng 56 xuống khoảng 52 giây. Người duyệt tính lại độc lập (mục "Độ dài"): đúng. Chưa tới mục tiêu 45 đến 50, nhưng dưới trần 60 và đạt ngưỡng vòng 2. |
| 2. Câu 2 quá dày, "phần đồ họa gần bằng" nghe như của máy | **ĐÃ SỬA phần sai nghĩa** ("phần đồ họa **của chip** gần bằng"; khớp N1 "the N1X chip, in terms of GPU performance"). **Mật độ vẫn còn** (một hơi khoảng 10 giây, 30 tiếng, ba vế): xem lỗi 2, không chặn. |
| 3a. Ngắt câu 6 cắt đôi cụm "bộ nhớ và giá của máy" | **ĐÃ SỬA.** `say` nay là "còn bộ nhớ và giá của máy <#0.2#> chưa thấy công bố": ngắt sau "của máy", cụm liền; kich-ban.md khớp. |
| 3b. Head "RAM chưa công bố" trái thẻ "tới 128 GB" | **ĐÃ SỬA.** Head beat `chip` là "Chip [[tới 128 GB]]", không còn trái giọng (còn khả năng head trùng chữ thẻ: lỗi 6). |
| Nhẹ: CES chưa giải thích | **CHƯA SỬA** (lỗi 4), không chặn. |
| Nhẹ: câu 7 thiếu "phần đồ họa" | **CHƯA SỬA** (lỗi 3), không chặn. |
| Nhẹ: research.md nửa "bộ nhớ của máy chưa thấy công bố" ghi mức T | **MỘT PHẦN.** Cột Mức vẫn T, nhưng ô đã nói rõ đây là điều người viết không tìm thấy, độ chắc chỉ là "chưa thấy" (đổi sang S thì `check.py` HỎNG theo luật 11). Chấp nhận (lỗi 5). |
| Nhẹ: "mức chênh tùy game" chưa có số | Giữ "tùy game" theo đk 14; số đo có trong N6, không bắt buộc. |
| Hình (ghi nhận): head trùng chữ thẻ, "lộ ảnh" trên clip laptop AI | **CHƯA KIỂM ĐƯỢC** (chưa có clip): lỗi 6. |

## Độ dài: quyết định của người duyệt

- **Tính độc lập.** Lời gửi giọng sau `phat_am.json`: `say` 688 ký tự và `outro` 160 ký tự, cộng 848 (đúng con số người viết), trong đó 12 dấu ngắt (tổng 2,5 giây); 752 ký tự chữ. Hiệu chỉnh tốc độ bằng giọng 11max **thật đã thu của 25 bản trong repo** (ký tự gửi chia thời lượng mp3): trung vị 16,8 ký tự mỗi giây (15,8 đến 18,3); tính trên chữ không ngắt thì 16,3 (14,3 đến 17,5) cộng 0,25 giây mỗi dấu ngắt. Hai cách cùng ra giọng dài khoảng 49 đến 51 giây; cộng thẻ cuối 1,2 đến 2,4 giây thành **khoảng 52 giây (hợp lý 47 đến 56)**. Khớp con số 52 của người viết và `check.py` (51).
- **Cú lật.** Câu 1 xong khoảng giây 6,6; câu 2 xong khoảng giây 16; "nhưng chơi game thật thì kém hơn" nói khoảng giây 16 đến 19 (kich-ban.md ghi 15 đến 19: khớp). Đạt "không muộn hơn giây 20" của vòng 2, sát mép. Mốc giây 8 đến 12 của bộ B không đạt (xem mục "So với số liệu").
- **Quyết: CHẤP NHẬN ĐƯỢC, không chặn, nhưng ở mép.** Lý do: (1) đúng ngưỡng vòng 2 đã đặt (khoảng 50, ước không quá 52, cú lật không muộn hơn giây 20) và vòng này đã cắt đúng các chỗ vòng 2 chỉ ra; (2) cả trường hợp chậm nhất (khoảng 56) còn dưới trần 60 khoảng 4 giây; (3) số liệu trang không cho thấy độ dài làm tụt tỉ lệ qua 3 giây (bài 55 giây "Quên bật chế độ máy bay" 39%, bài 48 giây 34%); (4) phần còn lại để cắt chủ yếu là nửa đầu câu 6 (128 giga), mà tiêu đề chủ chốt hứa "RAM tới 128 GB" nên nửa đó phải ở lại. Không bắt người viết cắt thêm.
- **Chủ quyết nếu muốn ngắn hơn** (mỗi cách phải duyệt lại vì đổi mã): (a) đổi tiêu đề sang phương án A của `tieu-de-de-xuat.md` rồi bỏ nửa đầu câu 6 (về khoảng 47 giây); (b) bỏ "máy tên Aero Aion," ở câu 5 (khoảng 1,2 giây, kèm bỏ cut `at='Aero'` và dòng "Aero Aion" của thẻ `v_aion0`). Sau khi nghe giọng thật, nếu dài hơn 56 giây thì cắt theo (b) trước.

## Chất lượng nghe của câu 2, 3, 4 (đọc như người chỉ nghe)

- **Câu 3** ("Nhưng chơi game thật thì kém hơn, tùy game."): tốt. Ngắn, nghe một lần là hiểu, "Nhưng" lật đúng ý câu 2, "tùy game" chặn việc nghe thành "máy này tệ". Kém hơn cái gì thì câu 2 vừa nói (RTX 5070 laptop). Nhẹ tay hơn N1 ("substantially inferior") và khớp số đo của N6.
- **Câu 4** ("Vì phần lớn game viết cho chip Intel, AMD, không phải RTX Spark, nên phải chạy qua lớp dịch lại."): tốt, đã sửa các lỗi vòng 1. Nghe riêng hiểu được lý do; "lớp dịch lại" là hình ảnh dễ hiểu; "Vì ... nên" nối đúng với câu 3. Không còn từ chỉ trỏ. "Gọi là giả lập" đã bỏ nên bớt một khái niệm.
- **Câu 2** (ba vế, một hơi): chấp nhận được, vẫn là câu nặng nhất. Nghĩa đã đúng (chủ ngữ là chip); nhưng 30 tiếng, ba tên riêng, "chip" hai lần, và liên từ "mà" sau ngắt hơi gượng, nên người nghe lần đầu phải bám khá chặt. Câu trả lời cho câu hỏi của người xem đến ở cuối câu này (khoảng giây 14 đến 16). Không chặn vì: nghĩa đúng, ba dấu ngắt chia nhịp, kéo theo cú lật ngay sau, và tách câu phải thêm beat nên đòi sửa nhiều chỗ (lỗi 2 ghi cách làm nếu người viết còn sửa vì lý do khác).

## Tiêu đề lệch nội dung (để chủ quyết; tiêu đề do chủ chốt, giữ nguyên, người duyệt không đòi đổi)

Tiêu đề: "Laptop Gigabyte dùng chip Nvidia lộ ảnh trước CES, RAM tới 128 GB và card ngang RTX 5070".

| Chỗ của tiêu đề | Video nói gì | Mức lệch |
|---|---|---|
| "Laptop Gigabyte ... lộ ảnh trước CES" | Câu 1 "mới lộ ảnh"; câu 5 "chưa ra mắt, nhiều khả năng ở CES đầu năm sau" | Khớp |
| "dùng chip Nvidia" (nói chắc) | Câu 2 "có vẻ dùng chip RTX Spark" (theo Notebookcheck); chữ "Nvidia" không có trong lời đọc, thẻ hay head | Nhẹ: hạ độ chắc; người xem không chơi game phải tự nối RTX Spark với Nvidia |
| "RAM tới 128 GB" | Câu 6: 128 giga là của **bản chip mạnh nhất**; "bộ nhớ của máy chưa thấy công bố" | Vừa: con số đúng nhưng gỡ khỏi chiếc máy |
| "card ngang RTX 5070" | Câu 2 "gần bằng" chỉ khi "chạy phần mềm đo điểm"; câu 3 "chơi game thật thì kém hơn, tùy game"; không nói máy có card rời hay không | Nặng vừa: lời hứa "ngang" bị chính nội dung hạ xuống "gần, chỉ khi đo điểm" rồi lật lại ở câu 3 |

Nhận định: **lệch ở độ chắc và mức, không lệch đề tài.** Cả bốn lời hứa đều được video nói tới và trả lời trung thực; hai bị hạ rõ (RAM, ngang RTX 5070), một hạ nhẹ, một khớp. Hai lời hứa bị hạ chính là hai chỗ tiêu đề Notebookcheck (tiêu đề bài và dòng giới thiệu N1) nói hơn thân bài và hơn N2, nên người xem đối chiếu nguồn sẽ thấy video cẩn thận hơn tiêu đề. Đây là mẫu "tiêu đề lệch nội dung" ở mục 5 của skill (người xem thấy lệch, mất tin) ở mức vừa đến nặng vừa; giảm nhẹ nhờ `title.txt` dòng 3 và 5 nói lại đúng độ chắc, nhưng Facebook chỉ hiện vài dòng đầu trước "Xem thêm". **Kết luận của vòng này không dựa vào tiêu đề.** Chủ quyết: giữ (chịu lệch) hoặc đổi sang phương án A của `tieu-de-de-xuat.md` (khớp câu 1, 2, 3, 5, 7 và cho phép rút câu 6).

## Cả bài

1. Câu hỏi của người xem: có, câu 1 = `hook_q`: "laptop Gigabyte mới lộ ảnh, chơi game có ngang RTX 5070 laptop không?" Người lạ biết video trả lời gì. Đạt.
2. Bất ngờ ở câu: **câu 3** ("Nhưng chơi game thật thì kém hơn": đo điểm gần bằng mà chơi thật không bằng; ý "chip mới ngang RTX 5070" bị cãi, kỹ thuật 6) và **câu 4** (lý do không ngờ: game phải qua lớp dịch lại, kỹ thuật 7). Có nguồn T. Rơi khoảng giây 16 đến 19.
3. Đặc thù: có tên (Gigabyte, Aero Aion, RTX Spark, Notebookcheck), kết quả đo, lý do dịch lại, 128 giga là trần của chip chứ không phải máy. Thay đề tài khác thì không đọc được. Điểm mỏng: "tùy game" không kèm tên game; chấp nhận vì số đo không đồng nhất.
4. Hình ảnh so sánh: không có xuyên bài, "lớp dịch lại" là hình ảnh nhỏ; không bắt buộc (bài đã có kỹ thuật 1, 6, 7, 8).
5. Một mạch: 1 hỏi, 2 đáp nửa đầu, 3 lật, 4 lý do, 5 tên máy và tình trạng, 6 chip và điều chưa biết, 7 tóm, 8 chào. Mạch liền; chỗ nối yếu nhất vẫn là 5 sang 6 (nói máy rồi quay lại chip). Câu bỏ được nếu chủ muốn ngắn: nửa đầu câu 6 (khi đổi tiêu đề), "máy tên Aero Aion" (câu 5).
6. Kết: câu 7 nhắc kết luận một câu (`chot`), câu 8 "Hẹn gặp lại các bạn nhé." đúng kết chuẩn; không hỏi mở, không xin tương tác; đúng `conf(ket='chot')`.
7. Tiêu đề khớp nội dung: **lệch vừa đến nặng vừa**, xem mục trên, để chủ quyết.

Tám kỹ thuật: có 1 (câu 1), 6 và 7 (câu 3, 4), 8 (câu 7); 2, 3, 4, 5 mỏng hoặc không có. Đủ điều kiện tối thiểu của skill (có kỹ thuật 1, có chỗ bất ngờ, có kiểu kết).

## 3 giây đầu

Ước theo script.py, tai-nguyen.json và `phat_am.json`; **chưa xem hình thật** (clip chưa tạo).

1. Câu 1 nói: "Chào các bạn, laptop Gigabyte mới lộ ảnh, chơi game có ngang RTX 5070 laptop không?" Một ý (laptop mới lộ ảnh có ngang RTX 5070 laptop không), hai tên riêng, không liệt kê ba thứ. Đọc khoảng 6,6 giây; trong 3 giây đầu người nghe tới "laptop Gigabyte mới lộ ảnh", vế "ngang RTX 5070" nghe xong khoảng giây 6,6 nhưng đã có chữ to từ khung 0.
2. Chữ trên hình: head "Ngang RTX 5070?" (3 tiếng, đọc được trong một giây) từ khung 0, không trùng y lời đọc; phụ đề câu 1 chạy theo giọng. Tắt tiếng chỉ nhìn chữ vẫn hiểu "laptop Gigabyte có ngang RTX 5070 không".
3. Hình 0,1s / 1,5s / 3s: `g_lap0` laptop gaming đen mở nắp, màn hình sáng cảnh game đường núi, ngón tay nâng nắp, chuyển động từ khung đầu / cắt sang `g_lap1` ở chữ "mới" (khoảng 1,6 giây theo `check.py`), tiến vào màn hình sáng / `g_lap1` hoặc `g_lap2` (lia, vòng lên). Chỉ đọc kế hoạch, chưa xem hình.
4. Nghe và nhìn cùng một ý: có (laptop đang chạy game, "chơi game có ngang"). Rủi ro đã biết, không phải lỗi mới: lời nói "laptop Gigabyte mới lộ ảnh" trên clip laptop AI chung (luật chủ cho phép hình chung; chữ trên hình không gán tên máy; bật nhãn "Thông tin về AI" khi đăng).
5. Câu 1 bắt đầu bằng lời chào: có, trong cùng câu: "Chào các bạn, laptop Gigabyte mới lộ ảnh, chơi game có ngang RTX 5070 laptop không?" Không trượt mục 3 giây đầu.

## Đọc như người chỉ nghe (mục 5A, bắt buộc)

Đã che hình, đọc riêng từng câu của `show` (cả 8 câu, kể cả câu 7 và 8 của thẻ cuối). **Không câu nào phải nhìn hình mới hiểu.** Câu 1, 3, 4, 8 nghe riêng hiểu được; câu 2 hiểu được nhưng nặng (một hơi, lỗi 2); câu 5 hiểu được, riêng "CES" người nghe chưa biết thì chỉ đoán là một dịp (lỗi 4); câu 6 hiểu được, ngắt đã sau "của máy" nên không còn nghe thành "bộ nhớ của chip chưa công bố"; câu 7 có chủ ngữ "chip RTX Spark", hiểu được. Từ chỉ trỏ đã soát: chỉ có "này" ở "máy này" (câu 2), trỏ về "laptop Gigabyte" ngay câu liền trước, chấp nhận. Không có "thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này", "chip này", "chip đó".

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026)

1. Mở đầu giống bài: gần nhất "Quên bật chế độ máy bay" (39% qua 3 giây: tiêu đề lớn từ khung đầu) và "Giọt nước lên màn hình" (27%: tiêu đề câu hỏi, hình vật thật); khác ở chỗ hình là AI chung và đề tài hẹp hơn (laptop gaming chưa ra mắt; người xem trang phần lớn nam từ 35 tuổi). Hình 0,1 giây đúng câu 1, sáng, có chuyển động, không người lạ, không khung tối: không trượt mục 3.3. Điểm yếu: câu 1 khoảng 6,6 giây.
2. Độ dài: khoảng 52 giây (47 đến 56), vượt khung 35 đến 45 giây của bộ B, dưới 60 giây. Quyết định và lý do ở mục "Độ dài". Số của trang không cho thấy độ dài làm tụt tỉ lệ 3 giây (55 giây: 39%; 48 giây: 34%); bộ B nói xem hết của bài giải thích chỉ 4 đến 6%, nên phần cuối (câu 5 đến 8, khoảng 20 giây) ít người nghe tới.
3. Bất ngờ ở khoảng giây: câu trả lời đầu ("gần bằng RTX 5070 laptop") khoảng giây 14 đến 16; cú lật câu 3 khoảng giây 16 đến 19. Muộn hơn mốc 8 đến 12 của bộ B, và sau mốc giây 15. Khác số liệu nhưng giữ, vì phải nói trước "máy này có vẻ dùng chip RTX Spark, theo Notebookcheck" (nguồn là tin rò rỉ, điều kiện đề tài 7) rồi mới có nghĩa để lật; câu hỏi mở ở câu 1 và chữ to "Ngang RTX 5070?" giữ người xem trong lúc chờ. Chủ cân nhắc nếu muốn đẩy sớm hơn.
4. Kết hợp dạng: tin có giải thích, không có bước làm theo (ít được lưu theo bộ B); không xin chia sẻ, bình luận. Chấp nhận.
5. Số đã cũ chưa: bộ A, B đọc 16/12/2026, tới 25/12 là 9 ngày, chưa cũ (mốc 14 ngày: qua ngày 30/12 là cũ). Mẫu nhỏ (200 đến 400 lượt mỗi reel), chỉ là xu hướng. Chưa có số cho đề tài tin về chip, laptop; không đoán.

## Từng câu (nặng đến nhẹ)

**Không có lỗi nặng, không có lỗi chặn.** Mọi lỗi dưới đây là nhẹ hoặc ghi nhận; không cái nào đáng đổi mã và duyệt lại nếu chủ muốn chốt.

| # | Câu | Mức | Lỗi | Sửa (nếu người viết còn sửa vì lý do khác) |
|---|---|---|---|---|
| 1 | cả bài | Nhẹ, chủ quyết | Khoảng 52 giây (47 đến 56), trên mục tiêu 45 đến 50 khoảng 2 giây, cú lật sát giây 20. Không còn gì cắt được mà không bỏ lời hứa 128 GB của tiêu đề. | Giữ. Muốn ngắn: chủ đổi tiêu đề sang phương án A rồi bỏ nửa đầu câu 6; hoặc bỏ "máy tên Aero Aion" ở câu 5 (xem mục "Độ dài"). |
| 2 | 2 | Nhẹ (mật độ) | Nghĩa đã đúng nhưng một hơi khoảng 10 giây, 30 tiếng, "chip" hai lần, liên từ "mà" gượng, đáp án tới cuối câu. | Tách hai câu, bỏ "mà" và dấu ngắt thứ hai (bớt ký tự): "Theo Notebookcheck, máy này có vẻ dùng chip RTX Spark. Khi chạy phần mềm đo điểm, phần đồ họa của chip gần bằng RTX 5070 laptop." Phải thêm một beat và một cut, sửa ghi chú giọng và `cau`. Không bắt buộc. |
| 3 | 7 | Nhẹ | "chip RTX Spark chỉ gần RTX 5070 laptop" so chip với card, mất "phần đồ họa"; bỏ "tùy game" nên mạnh hơn câu 3 một chút (vẫn khớp N1 và số đo 1080p của N6, không sai). | "Tóm lại: phần đồ họa của chip RTX Spark chỉ gần RTX 5070 laptop khi đo điểm, còn chơi game thật kém hơn, tùy game." (thêm khoảng 6 tiếng, khoảng 1,3 giây; chỉ làm nếu cắt chỗ khác). |
| 4 | 5 | Nhẹ | "CES" chưa nói là gì với người xem phần lớn từ 35 tuổi (tiêu đề chủ chốt cũng dùng "CES"). | "ở triển lãm CES" (thêm khoảng 0,5 giây), nếu còn chỗ. |
| 5 | 6, research.md câu 6 | Nhẹ | Nửa "bộ nhớ của máy chưa thấy công bố": Notebookcheck (nguồn câu 2 nêu tên) có dòng giới thiệu nói máy "will be available with up to ... 128 GB of RAM"; người mở bài đối chiếu có thể thấy lời đọc đi lệch dòng đó. Đúng ở chữ "chưa thấy" vì đó là suy ra của Notebookcheck từ chip, không phải thông số hãng hay người rò rỉ nêu; research.md ghi mức T trong khi ô giải thích nói đây là điều "không tìm thấy". | Giữ lời đọc (đã chủ ý, đã có chú giải). Muốn rõ hơn: "chưa thấy hãng công bố" (thêm một tiếng). research.md: để nguyên mức T vì S làm `check.py` HỎNG; ô đã nói rõ. |
| 6 | hình (ghi nhận) | Nhẹ | (a) Head trùng chữ thẻ ở `so` ("Đo điểm gần bằng" so với cột "Khi đo điểm: gần bằng"), `gl`, `aion` ("Chưa ra mắt" lặp thẻ), `chip` ("tới 128 GB" lặp thẻ): có thể chồng hay lặp trên hình. (b) Phụ đề "mới lộ ảnh" (câu 1), "người đăng ảnh" (câu 5) chạy trên clip laptop AI chung; thẻ `v_ket` ghi "Chip RTX Spark" trên nền `g_dong` (laptop AI): người xem có thể tưởng clip là máy Gigabyte (thẻ có "chưa ra mắt", nhãn AI khi đăng). | Xem `xem-thu.jpg` khi có clip; nếu chồng thì bỏ head ở beat có thẻ. Ghi điều kiện 17 và các điều kiện hình vào `doi-chieu-truoc.md` trước khi tạo clip. |
| 7 | script.py (hồ sơ) | Nhẹ | Docstring còn ghi "máy ước khoảng 47 giây" và "SỬA vòng 2 theo duyệt vòng 1 (mã 3863669918)": cũ so với khoảng 52 giây và vòng 3; kich-ban.md đã đúng. Mã kịch bản chỉ băm `say` nên sửa docstring không đổi mã. | Cập nhật docstring khi tiện, rồi chạy lại `check.py` để chắc mã vẫn e92e7015db. |

Không còn lỗi ở câu 1 (lời chào, ngắt), câu 3, câu 4, câu 8, và ghi chú giọng về hình thức.

## Giọng (mục 6)

`kich-ban.md` đủ 8 dòng, cột Giọng hợp nghĩa (câu 3 "hạ giọng một nhịp rồi chắc"; câu 5 thận trọng; câu 6 "rõ rồi hạ giọng, thật thà"; câu 8 ấm, nhẹ). Mọi chỗ ngắt ghi trong bảng đều có `<#0.2#>` hay `<#0.3#>` đúng chỗ trong `say` (đã đối chiếu từng câu, kể cả ngắt mới của câu 6). Chưa dùng `cam=` (tùy chọn). Chữ nhấn không truyền được vào 11max, chỉ để chủ so khi nghe. Cách đọc `phat_am.json` (RTX "a ti ích", Spark "xpác", AMD "ây em đi", CES "xi i ét", Gigabyte "gi ga bai", Notebookcheck "nốt búc chếc", Aero "e rô", Aion "ây ôn") và "giga" viết thường **chưa nghe thử**; từ điển đang BẬT cho reel này (`build/phat_am.json`), sai thì sửa `phat_am.json`, không sửa script.py.

## Không kiểm được

- Không nghe được âm thanh, chưa thu giọng; mọi thời gian chỉ là ước (hiệu chỉnh theo 25 bản giọng đã thu của các reel khác trong repo; mp3 của reel này chưa có); cách đọc chữ viết tắt, "giga", tên riêng chưa nghe.
- Chưa xem hình thật: clip Gemini chưa tạo, `xem-thu.jpg` chưa có; 3 giây đầu, chỗ nối, head trùng thẻ, nhãn "ảnh lộ" cạnh clip AI chỉ đọc từ script.py và tai-nguyen.json.
- Video tiếng Việt cùng đề tài trên Facebook, YouTube, TikTok: không tra lại ở vòng này (đề tài đã duyệt; hai vòng trước không thấy bài tiếng Việt, công cụ chỉ phủ web chữ).
- Bài X của @94G8LA, VideoCardz, TweakTown, Wccftech (N3), Borncity (N4): không mở lại (mức D, không dùng trong lời đọc).
- Kho Pixabay, Pexels chưa mở trực tiếp (tai-nguyen.json đã ghi).
- Mốc họp báo 4 đến 5/1/2027 và CES 6 đến 9/1/2027: chỉ từ Borncity (mức D), không có trong lời đọc. Điều kiện đăng: trước 1/1/2027, vì lời đọc nói "đầu năm sau"; từ 1/1/2027 phải đổi thành "CES tháng này" và duyệt lại.
- Giọng 11max đọc "Gigabyte", "Aion" có chuẩn không, "RTX năm không bảy mươi" nghe có trôi không: chỉ biết khi thu.

Kết luận: ĐẠT

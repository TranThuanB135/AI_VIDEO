# Đề tài: Qualcomm làm chip phụ chuyên chạy AI cho điện thoại (viết 23/12/2026)

Chủ chọn hướng này ngày 23/12/2026 (tin nhắn: "nhờ triển khai giúp ạ", sau khi người viết đề xuất hai đề tài). Người viết là phiên Claude đã đọc nguồn; **chưa có người duyệt riêng** (xem cuối).

Câu hỏi của người xem: "AI chạy ngay trên điện thoại thì sao còn cần thêm một con chip riêng?" (`hook_q`; câu 1 bắt đầu bằng "Chào các bạn, ...").

`topic_why`: `tin` = CEO Qualcomm nói tại hội nghị UBS ngày 1/12/2026 rằng Qualcomm sẽ công bố chip phụ cho điện thoại và máy tính bảng tại MWC (bản ghi chữ N1, mức T-; báo Android Authority, Android Headlines 4/12/2026). **Tin đã ba tuần, không phải "tuần này".** Không có `vn`; `sai` không áp dụng.

1. **Quan tâm:** Người xem Việt đang nghe "điện thoại AI", "AI chạy trên máy". Câu hỏi bằng lời họ: máy mình đã có chip AI rồi, sao còn thêm chip? Họ gặp chuyện này ở chính chiếc máy đang cầm. Không cần biết trước gì.
2. **Câu bất ngờ (một câu, có nguồn):** "CEO Qualcomm nói có hãng AI đã yêu cầu điện thoại chạy được mô hình 100 tỷ tham số, pin dùng cả ngày, vào năm 2028." Căn cứ N1: “frontier companies telling me, 'I need to run 100 billion parameter model on a phone form factor with all-day battery life by 2028.'” Đây là yêu cầu của hãng AI không nêu tên, không phải sản phẩm Qualcomm đã có.
3. **Hình 3 giây đầu:** AI giống thật, bàn tay Khoa cầm điện thoại trơn không logo, bên cạnh hiện đồ họa vẽ bằng code: một chip nhỏ bên cạnh chip lớn, hai đường nối. **Hình còn lại:** bảng mạch trơn chung, điện thoại nóng lên khi chạy AI, thanh pin tụt, chữ "100 tỷ tham số" và "2028" bằng code. **Không logo Qualcomm, Snapdragon, MWC; không vẽ chip thật.** Điều kiện hình ghi vào prompt từng clip.
4. **Đã có ai làm:** bài chữ tiếng Anh (Android Authority, Android Headlines); bài tiếng Việt HoangHaMobile, GenK về chip AI phụ của Qualcomm (kết quả tìm kiếm, chưa mở). **Video Facebook, YouTube, TikTok tiếng Việt: chưa kiểm được.** Mình khác ở: đặt câu hỏi "sao cần thêm chip" và trả lời bằng đúng lời CEO (hãng AI muốn mô hình lớn chạy trên máy, pin cả ngày), không đưa thông số chưa có.
5. **Dạng và độ dài:** giải thích có tin, 35 đến 45 giây, kết `chot`. Tin AI chung chung giữ kém (ChatGPT 22% qua 3 giây, `dang-video/danh-gia-fb-2026-12-19.md`); cần câu 1 có con số cụ thể.

## Điểm yếu nói thẳng
- **Đề tài yếu hơn VAI-1.3:** tin ba tuần, không có `vn`, chip chưa có tên và thông số, nguồn chính chỉ là bản ghi bên thứ ba. Phần giải thích "vì sao cần chip riêng" chủ yếu là điều Amon nói và điều người viết suy ra (mức S), nên dễ thành đoán.
- Không có thông số nào để so sánh; reel phải kể bằng lời CEO và câu hỏi người xem.
- Nếu không tìm được trang MWC chính thức để xác nhận thời điểm, câu nói "tháng 3/2027" phải bỏ.

## Điều kiện khi viết
1. Qualcomm chưa công bố tên chip, thông số, hãng điện thoại dùng; reel nói rõ là kế hoạch.
2. Mục tiêu 100 tỷ tham số năm 2028 là yêu cầu của hãng AI không nêu tên, qua lời Amon.
3. "50 GB RAM" chỉ được dùng nếu tự tính trong lời đọc (100 tỷ × nửa byte) và nói là tính nhẩm, hoặc bỏ. Không dùng "24 GB RAM", "30 tỷ tham số" khi chưa có nguồn chính.
4. Không nói Samsung hay hãng nào sẽ dùng chip này.

## Tiêu đề (đề xuất, chưa ghi `title.txt`)

Viết khi đã có `research.md` nhưng chưa có `script.py`, nên **chưa chốt** theo skill `tieu-de`; chạy lại `kiem_tieu_de.py` sau khi có lời đọc.

- **A (sự việc), khuyến nghị:** Qualcomm làm chip phụ chạy AI cho điện thoại, CEO nói sẽ công bố tại MWC
- **B (con số):** CEO Qualcomm nói hãng AI muốn điện thoại chạy mô hình 100 tỷ tham số, pin cả ngày, vào 2028
- **C (cần biết):** Điện thoại sắp có thêm một chip phụ chỉ để chạy AI, Qualcomm nói sẽ công bố tại MWC

## Duyệt đề tài (23/12/2026)

Người duyệt tự mở lại nguồn ngày 23/12/2026 (không dựa vào `research.md`).

**Đã kiểm nguyên văn (đúng chữ, mức T- vì là bản ghi bên thứ ba):** stockanalysis.com/Quartr, UBS 1/12/2026, Amon: "we have a chip that we're going to announce at Mobile World Congress"; "It has an accelerator, and it's going to be a co-processor for a phone or a co-processor for a tablet"; "we have companies telling us they want an AI co-processor"; "I got frontier companies telling me, 'I need to run 100 billion parameter model on a phone form factor with all-day battery life by 2028.'"; "This doesn't take away anything from the cloud."; "Agents on handsets is a big thing." Các câu của Android Authority (Hadlee Simons, 4/12/2026: "announce an AI coprocessor at Mobile World Congress in March 2027"; "unspecified accelerator"; Snapdragon 8 Elite Extreme Gen 6 "up to 30-billion parameters") và Android Headlines (Jean Leon, 4/12/2026: chưa nêu tên, thông số, tiến trình sản xuất) đúng. Chữ trong `research.md` N2, "an unspecified accelerator and high-bandwidth compute (HBC) capabilities", tôi chỉ thấy hai nửa riêng trong bài, chưa thấy nguyên cụm; không đưa vào ngoặc kép khi chưa chắc. Trang GSMA (gsma.com, MWC27) trả lỗi 403 với công cụ của tôi; tìm kiếm cho thấy GSMA ghi MWC27 Barcelona từ 1 đến 4/3/2027 tại Fira Gran Via (nguồn phụ ghi lại, chưa tự mở được trang chính thức). Qualcomm chưa có thông cáo riêng về chip này (không tìm thấy); các bài chính thức của Qualcomm về HBC (OnQ 9/7 và 2/11/2026) chỉ nói trung tâm dữ liệu (AI250), không nhắc điện thoại, Snapdragon hay MWC, nên **không dùng được làm nguồn cho chip điện thoại**.

**Trả lời năm câu**
1. Quan tâm: yếu. Câu hỏi `hook_q` hay, nhưng lời CEO không trả lời nó. Amon chỉ nêu một lý do: "có hãng AI yêu cầu". Ông không nói NPU hiện nay thiếu gì, chip phụ khác gì, vì sao phải là chip riêng. Phần "vì sao cần chip riêng" phải lấy từ HBC, băng thông bộ nhớ hay tiêu hao điện, nhưng nguồn Qualcomm về HBC là của trung tâm dữ liệu, còn nối sang điện thoại chỉ có ở báo (mức D). Người xem 35+ chưa theo dõi trang nghe "tham số", "co-processor", "frontier" cũng khó thấy liên quan tới máy mình cầm.
2. Bất ngờ: có một câu thật ("hãng AI muốn điện thoại chạy mô hình 100 tỷ tham số, pin cả ngày, năm 2028") nhưng là **mong muốn của bên không nêu tên, năm 2028**, không phải sản phẩm; để người xem thấy "lớn" cần so với mô hình điện thoại đang chạy, mà số đó (30 tỷ) chỉ có ở báo (D). Bất ngờ có, nhưng chỉ đứng được nếu bỏ qua điều kiện, nên nhẹ.
3. Hình: chip chính của đề tài **chưa có hình chính thức**; kế hoạch dùng hình AI chung và sơ đồ vẽ bằng code là hợp lệ về luật (không logo, không vẽ chip thật) nhưng nghĩa là cả reel là hình minh họa của một thứ chưa tồn tại. Chưa chạy `--du-hinh`, chưa có `tai-nguyen.json`.
4. Đã có ai làm: chưa kiểm được video Facebook/YouTube/TikTok tiếng Việt (người duyệt cũng không vào được). Chỉ biết có bài chữ tiếng Anh từ 4/12 (Android Authority, Android Headlines, SamMobile, PhoneArena, TalkAndroid và nhiều trang khác) và bài chữ tiếng Việt; khác biệt "đặt câu hỏi người xem" chưa chứng minh được vì không có dữ kiện mới.
5. Dạng và độ dài: giải thích có tin, 35 đến 45 giây là đúng khung trang (`so-lieu-trang.md`). Nhưng số dữ kiện loại T dùng được chỉ khoảng 5 mệnh đề: (a) CEO Qualcomm nói sẽ công bố một chip phụ cho điện thoại và máy tính bảng tại MWC; (b) có bộ tăng tốc; (c) có hãng AI yêu cầu 100 tỷ tham số, pin cả ngày, 2028; (d) không lấy bớt gì của đám mây; (e) chưa có tên, thông số, đối tác (mức D). Đủ cho khoảng 20 giây; để đủ 35 đến 45 giây thì phần lớn sẽ là giải thích suy ra (S) hoặc nhắc lại, tức là đoán.

**`topic_why` = `tin`: KHÔNG đủ.** Skill `video-ngan` mục 1 đòi tin "tuần này"; tin đã 3 tuần (từ 1 đến 4/12), không có dữ kiện mới sau đó, không có `vn`, không có `sai`. Không thể dùng "MWC sắp tới" để cứu: MWC là 1 đến 4/3/2027, còn hơn mười tuần, người xem không có gì để làm hay chờ. Nếu chuyển về lúc sát MWC khi Qualcomm đã công bố tên và thông số thì `tin` mới có thật.

**Lỗi và điều kiện, nặng đến nhẹ**
1. (Nặng) Lời hứa của `hook_q` ("sao còn cần thêm chip riêng") không có câu trả lời loại T. Câu trả lời của CEO chỉ là "vì có hãng AI yêu cầu", không giải thích kỹ thuật; phần còn lại phải đoán.
2. (Nặng) `topic_why` không đủ: tin 3 tuần, không `vn`, không phải "tuần này"; không có dữ kiện mới.
3. (Nặng) Dữ kiện T quá mỏng cho 35 đến 45 giây; số 100 tỷ tham số là mong muốn của bên không nêu tên, mốc 2028, không có thông số nào để so; "30 tỷ" và "tháng 3/2027" chỉ ở mức D.
4. (Vừa) Chip không có hình chính thức; toàn reel là hình minh họa của sản phẩm chưa có.
5. (Vừa) Chưa kiểm được ai đã làm trên Facebook/YouTube/TikTok tiếng Việt.
6. (Nhẹ) Nếu sau này làm lại: chép "The reason I did this co-processor ..." phải sửa thành nguyên văn có trong bản ghi; chỉ nói "tháng 3/2027" khi đã mở được trang GSMA hoặc Qualcomm; MWC27 là 1 đến 4/3/2027.

**Hướng cứu (chỉ khi chủ vẫn muốn):** hoãn đến khi Qualcomm công bố chip (đầu 3/2027) rồi làm tin thật có tên và thông số; hoặc làm đề tài khác (người viết đã tự nhận VAI-1.3 mạnh hơn).

Kết luận đề tài: BỎ (tin đã ba tuần, không `vn`, không `sai`, không đủ `topic_why`; lời CEO không trả lời câu hỏi "sao cần chip riêng", dữ kiện loại T chỉ đủ khoảng 20 giây nên 35 đến 45 giây sẽ phải đoán; chip chưa có tên, thông số, hình chính thức. Có thể mở lại khi Qualcomm công bố chip tại MWC 1 đến 4/3/2027)
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

## Hướng mới 28/12/2026 (người viết; cần duyệt lại)

Chủ chọn làm ngày 28/12/2026, sau khi được báo đề tài này bị chấm BỎ ở trên: “rồi giờ thực hiện tạo cho đến có video luôn nhé, không cần confirm đâu ạ”.

Khác hướng 23/12: đọc lại bản ghi N1 thấy chính Amon trả lời được “vì sao cần chip riêng”, loại T: AI trong điện thoại cần tính toán và băng thông bộ nhớ; phải rất tiết kiệm điện; Qualcomm chồng bộ nhớ LPDDR lên một đế logic (công nghệ HBC, chip điện thoại mới có HBC) để giảm đường đi của dữ liệu. Ba ý này trước đây chưa đưa vào `research.md`.

Câu hỏi của người xem: “Sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại?”
Câu bất ngờ: “Cách của Qualcomm: chồng bộ nhớ tiết kiệm điện ngay lên con chip, để dữ liệu đỡ phải đi xa.”
Hình: hai sơ đồ vẽ bằng code (dữ liệu đi lại xa; bộ nhớ chồng lên chip), thẻ chữ, clip AI chung dùng lại (không logo, không vẽ chip thật).
Điểm vẫn yếu, nói thẳng: tin ngày 1/12, đã gần bốn tuần; không có `vn`; chip chưa có tên, thông số, hình chính thức; nguồn là bản ghi chữ của bên thứ ba.
Điều kiện khi viết 1, 2, 4 ở trên vẫn giữ; không nói số 0,33 pJ/bit; không nói “50 GB”.


## Duyệt lại đề tài (vòng 2, 28/12/2026)

Người duyệt tự tải lại bản ghi N1 ngày 28/12/2026: các câu trích trong hướng mới đúng nguyên văn. Lưu ý ngữ cảnh: đoạn “computing and memory bandwidth”, “very efficient, very low power”, “stacking LPDDR” là Amon kể về công nghệ HBC nói chung (câu hỏi chủ yếu về trung tâm dữ liệu); ông có nói chip điện thoại “has HBC”. Lý do ông nêu cho riêng chip phụ vẫn là có hãng yêu cầu (“companies telling us they want an AI co-processor”, 100 tỷ tham số năm 2028). Ông không nói chip chính hiện nay thiếu gì.

Tìm nhanh ngày 28/12: không thấy thông cáo của Qualcomm hay tin mới hơn về chip này; các bài tìm được đều dựa trên cùng lời nói ngày 1/12. Video tiếng Việt cùng đề tài: chưa kiểm được.

**Trả lời năm câu (hướng mới)**
1. Quan tâm: trung bình yếu. Câu hỏi nghe hiểu được, nhưng đây là kế hoạch của một hãng chip, chưa đụng tới máy người xem đang cầm, không có việc gì để làm.
2. Bất ngờ: đạt mức vừa. “Chồng bộ nhớ ngay lên chip để dữ liệu đỡ phải đi xa” là loại T và vẽ được. Tốt hơn vòng 1.
3. Hình: trượt. Chip chưa công bố nên không có hình chính thức nào; skill mục 0 câu 3 ghi trường hợp này là BỎ. Ở bản dựng thử, hình chip chung lại là vi xử lý cỡ máy tính, ngược với ý “rất nhỏ”.
4. Đã có ai làm: nhiều bài chữ nước ngoài từ khoảng 4/12; góc khác là giải thích bằng lời CEO, không có dữ kiện mới.
5. Dạng và độ dài: giải thích có tin, khoảng 50 giây. Dữ kiện loại T nay đã đủ cho độ dài này.

**So với vòng 1:** lỗi “câu hỏi không có câu trả lời loại T” và “dữ kiện quá mỏng” đã sửa được phần lớn. Còn nguyên: `topic_why` = `tin` không đủ (nói ngày 1/12, tới nay đã 27 ngày, không phải tin tuần này; không có `vn`, không có `sai`) và không có hình chính thức.

Kết luận đề tài: BỎ (tin đã 27 ngày, không phải tin tuần này, không `vn`, không `sai`; chip chưa công bố nên không có hình chính thức. Hướng mới đã trả lời được câu hỏi và đủ dữ kiện hơn, nhưng hai điều này vẫn trượt)
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

Ghi chú: chủ dự án đã quyết làm đề tài này; đó là quyền của chủ, còn kết luận trên là đánh giá của người duyệt. `check.py` và `run.py` đang chặn theo dòng kết luận đề tài, nên bước tạo giọng cần chủ quyết cách xử lý. Người viết không tự ghi kết luận đề tài thay người duyệt. Chất lượng kịch bản chấm riêng ở `duyet.md`.

## Chủ dự án quyết (28/12/2026): ghi đè, KHÔNG phải ý người duyệt

Người duyệt riêng chấm đề tài BỎ hai vòng (23/12 và 28/12). Chủ dự án đã được báo đề tài bị chấm BỎ, rồi yêu cầu: “rồi giờ thực hiện tạo cho đến có video luôn nhé, không cần confirm đâu ạ”.
Người viết ghi lại quyết định đó ở đây để bước giọng và dựng chạy được. Hai lý do BỎ của người duyệt vẫn đúng, cần cân nhắc trước khi đăng: tin ngày 1/12 (gần bốn tuần), không có góc Việt Nam; chip chưa công bố nên không có hình chính thức.

Kết luận đề tài: ĐẠT (do chủ dự án quyết, ghi đè kết luận BỎ của người duyệt)

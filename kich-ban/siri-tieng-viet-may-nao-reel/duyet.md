# Duyệt kịch bản: siri-tieng-viet-may-nao-reel (viết và tự duyệt 20/12/2026)

Mã kịch bản: d1c527c867
Ngày: 20/12/2026
Người duyệt: phiên viết (Claude Code, tự đọc lại; chưa có phiên Claude mây hay phiên khác duyệt độc lập). Skill duyet-kich-ban đòi người duyệt khác người viết, nên bước giọng của `run.py` vẫn bị chặn tới khi có người duyệt độc lập ghi dòng người duyệt của họ.
Kết luận: SỬA. Chữ của chủ được giữ nguyên văn nên không sửa chữ nào; còn các điểm cần chủ quyết (mục "Xung đột luật") và cần đối chiếu máy thật (mục "Điều chưa kiểm"). Chưa phải kết luận ĐẠT của người duyệt độc lập.

## Xung đột luật `check.py` với lời nguyên văn của chủ (chủ quyết; tôi không sửa luật, không sửa lời chủ)

| # | Luật (máy kiểm) | Lời của chủ | Kết quả máy kiểm | Đề xuất |
|---|---|---|---|---|
| 1 | Chữ to đầu beat tối đa 4 tiếng | "iPhone 15 thường: KHÔNG có Siri mới" (7 tiếng) bắt buộc từ giây 0 | HỎNG "tiêu đề beat tối đa 4 tiếng": mo (7 tiếng) | cho phép riêng reel này; hoặc rút thành "15 thường: KHÔNG có Siri mới" (6) vẫn quá |
| 2 | Câu 1 bắt đầu bằng lời chào "Chào các bạn, ..." (luật 18/12/2026) | câu 1 là "iOS 27.3 vừa cho Siri AI nói tiếng Việt, ..." (không chào) | HỎNG | cho phép; hoặc thêm "Chào các bạn," (+3 từ, ~1 giây, dài hơn nữa) |
| 3 | Câu 1 nói thẳng với người xem ("bạn") | câu 1 không có "bạn" | HỎNG | cho phép (câu 3 đã có "máy bạn") |
| 4 | Không xin tương tác (bình luận, thả tim, chia sẻ...) trong lời đọc | "Ghi vào bình luận nhé." | HỎNG "lời đọc và thẻ cuối không xin tương tác" | cho phép riêng reel này. Chủ từng ghi (16–17/12/2026): hơn 10 video kết bằng câu hỏi mở để lấy bình luận không hiệu quả, và Facebook hạ phân phối bài xin tương tác, kể cả trong lời nói |

Câu kết A "Máy bạn đời nào, có Siri mới không?" là câu hỏi nhưng không bị luật "không kết bằng câu hỏi" vì câu cuối thật là "Ghi vào bình luận nhé."

Máy kiểm (`check.py`) đã chạy (20/12/2026): ngoài bốn mục trên, còn mục chờ hình (chưa có clip, chưa nguồn và giấy phép, chưa ghép bảng ảnh) vì chưa tạo hình. Ba mục thiếu tệp đã bổ sung cùng lượt này.

## Điều chưa kiểm
1. **Chưa đối chiếu máy thật việc Siri chọn được ngôn ngữ Tiếng Việt và tên mục "Apple Intelligence và Siri"** (chủ yêu cầu ghi 19/12/2026). Không trang Apple nào đã đọc có tên mục "Apple Intelligence và Siri" hay ô chọn ngôn ngữ Siri riêng; chỉ có đường Cài đặt > Siri và yêu cầu ngôn ngữ máy, Siri phải được hỗ trợ.
2. Câu 1 và 2: chưa thử trên iPhone 15 thường và 15 Pro thật (Siri AI có hay không); căn cứ danh sách Apple N1, N3.
3. Câu 3: tên "Giới thiệu", "Tên kiểu máy" mới ở bản tóm tắt trang Apple tiếng Việt (N5), chưa thấy máy thật.
4. Apple gọi Siri AI là beta, chưa có ở EU (lúc đầu) và Trung Quốc đại lục: lời đọc không nói (chủ giữ nguyên văn).
5. Lời đọc "iPhone 11 đến 15 thường vẫn lên được iOS 27.3": iPhone 11 đến 14 các bản Pro cũng không có Siri mới; câu 4 nói "thường" nên đúng ý.

## Vòng 1: tự đọc từng câu (che hình)

| Câu | Điểm vướng | Xử lý |
|---|---|---|
| 1 | "iOS 27.3 vừa cho Siri AI nói tiếng Việt" rồi "iPhone 15 thường cũng không dùng được": đủ nghĩa khi chỉ nghe | giữ nguyên |
| 2 | danh sách "15 Pro, 15 Pro Max và iPhone 16 trở lên": rõ | giữ |
| 3 | "Xem máy bạn đời nào" rồi tên mục: một việc làm được ngay; "Cài đặt chung" và "Cài đặt" nghe gần nhau, nhưng đúng tên mục Apple | giữ; giọng ngắt 0,2 giây giữa các mục |
| 4 | "iPhone 11 đến 15 thường vẫn lên được iOS 27.3": người có iPhone 15 Pro có thể tưởng nói về mình | giữ (câu 2 đã nói 15 Pro có) |
| cả bài | 91 từ, ước 30,9–33,1 giây: dài hơn mục tiêu 28 giây khoảng 3 giây | báo chủ; lời là nguyên văn chủ nên không cắt |
| nhịp | `check.py`: nhịp cắt TB 1,58 giây trên 15 hình, đạt | giữ |

## Cả bài
1. Câu hỏi của người xem: "Máy iPhone của tôi có dùng được Siri AI nói tiếng Việt không?" Chữ to trả lời ngay từ giây 0.
2. Bất ngờ: iPhone 15 thường lại không có (câu 1).
3. Đặc thù: Siri AI, tiếng Việt, 15 Pro, Tên kiểu máy, iOS 27.3. Thay "iPhone" bằng "Android" là sai ngay.
4. Hình ảnh so sánh: không có; là bảng máy nào có, máy nào không.
5. Một mạch: 1 tin và điều kiện; 2 máy nào có; 3 cách xem máy mình; 4 máy cũ vẫn cập nhật được; 5 mời kể máy mình. Không câu thừa.
6. Kết: `ket='viec'`: mời nói máy mình và Siri mới có hay không (nguyên văn chủ; xem xung đột 4).
7. Tiêu đề khớp: "Siri AI nói tiếng Việt: iPhone 15 thường không có, chỉ từ 15 Pro trở lên" khớp lời đọc; mô tả nhắc đúng các máy.
8. Điểm yếu nói thẳng: hình AI không phải giao diện thật; chưa thử trên máy; không nói beta và vùng; kết xin bình luận có rủi ro giảm phân phối (xung đột 4).

## 3 giây đầu
1. Câu 1 nói: "iOS 27.3 vừa cho Siri AI nói tiếng Việt, nhưng iPhone 15 thường cũng không dùng được." (17 từ, khoảng 5 giây đọc cả ngắt).
2. Chữ trên hình: "iPhone 15 thường: KHÔNG có Siri mới" (7 tiếng, nguyên văn chủ) từ khung 0, cộng phụ đề (chính là câu 1). Tắt tiếng vẫn hiểu.
3. Hình 0,1 s / 1,5 s / 3 s: clip AI người đàn ông cầm iPhone nghiêng đầu về máy như hỏi (màn hình mờ) / vẫn cảnh đó, bắt đầu chau mày (từ "iPhone mười lăm thường", khoảng giây 3) / chau mày nhìn máy. **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo clip.
4. Nghe và nhìn cùng một ý: câu 1 nói iPhone 15 thường không dùng được; hình người bối rối nhìn máy. Hình không cho thấy máy cụ thể (minh họa).
5. Câu 1 không có lời chào (xem xung đột 2).

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (4 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ đã soát: không có ("máy này", "cái này"...). Câu 3 nêu đủ "ở đâu" (Cài đặt, Cài đặt chung, Giới thiệu) và "xem gì" (Tên kiểu máy).

## So với số liệu (references/so-lieu-trang.md, bộ số đọc 16/12/2026, quá 3 ngày)
1. Mở đầu giống bài: bài giữ tốt (44%) mở bằng vật thật đúng đề tài ở 0,1 giây; reel này mở bằng clip AI người cầm điện thoại, đúng đề tài nhưng không phải vật thật: **chưa có số cho kiểu mở bằng clip AI**.
2. Độ dài ước 30,9–33,1 giây (91 từ), dưới 35.
3. Bất ngờ ở câu 1 (giây 0 đến 5), sớm.
4. Dạng: tin ngắn kèm việc làm ngay (xem Tên kiểu máy), có chữ to nêu kết quả từ giây 0.
5. Số đã cũ chưa: bộ A đọc 16/12 (4 ngày); chưa quá 14 ngày.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| (không còn lỗi chữ) | lời của chủ giữ nguyên văn; các điểm vướng ở Vòng 1 chỉ ghi nhận | xem xung đột luật và điều chưa kiểm |

## Hình
Chưa có clip nào (CHƯA tạo). Kế hoạch ở `tai-nguyen.json`, `gemini-prompts.md` và tệp gộp `kich-ban/gemini-prompts-siri-ios-27-3.md`: 15 khóa AI cắt từ 3 video Gemini Pro dài 10 giây (a_hoi_may_pro, a_tay_xem_may, a_may_cu; chủ chốt 20/12/2026: giảm còn 6 clip cho cả hai reel); 0 Flow, 0 clip kho (Pixabay đã tìm: không có cảnh đúng, ghi ở `tim_co_san`).

### Kiểm chi tiết bằng AI từng clip (chủ 19/12/2026: hình AI tổng thể ổn, chi tiết chưa giống thật; cách làm ở `gemini-prompts.md` mục D, công cụ `kiem-chi-tiet.py` trong thư mục reel)
Điền sau khi có clip; mỗi khóa một dòng; một ô trượt là cả khóa không đạt, sửa prompt và tạo lại (tối đa 2 lần mỗi video).

| Khóa | Bàn tay (5 ngón, móng, nếp da, cách cầm) | Mặt và tóc | Điện thoại (đúng đời, cạnh thẳng, số ống kính) | Chữ, logo, giao diện | Vải, ánh sáng, bóng đổ | Đầu, giữa, cuối khung | Kết luận |
|---|---|---|---|---|---|---|---|
| (chưa có clip nào để kiểm) | | | | | | | |

## Điều kiện trước khi thu giọng (chưa làm)
1. Chủ quyết bốn xung đột luật ở trên (cho phép hay sửa lời).
2. Một phiên khác (không phải phiên viết này) đọc lại và ghi dòng người duyệt của họ; sửa một chữ thì mã đổi và phải duyệt lại.
3. Tạo 3 video Gemini Pro (10 giây mỗi video), xem và kiểm chi tiết từng clip, ghi vào bảng Hình.
4. Thu giọng 11max Cừu Ngộ Đạo: 91 từ, 424 ký tự, khoảng 488 credit; chỉ sau khi chủ đồng ý.

## Kiểm chi tiết hình (20/12/2026, Claude tự xem từng khóa, chưa có người duyệt độc lập)
- Cắt khung bỏ dấu sao Gemini, tắt tiếng; không dùng AI xóa. Bản gốc cắt trước khi làm mờ: assets/clips_goc/.
- Làm mờ logo táo (hộp mờ cố định, đã xem lại): a_ba_may (0-2 giây của a_tay_xem_may), a_hang_may_cu (logo lộ từ giây 0, làm mờ cả đoạn), a_cam_may_cu (0-0,55 giây), a_gat_dau, a_nhin_cam (logo mờ trên lưng máy cầm tay).
- Làm mờ thêm thanh trạng thái và tiêu đề trên màn hình: a_cham_icon, a_cuon_ds, a_cham_dong, a_dung_dong; làm mờ logo trên các máy đặt bàn phía sau.
- a_pro_max cắt còn 8-9,4 giây (logo táo mờ ở giây 9,5-10).
- Tay 5 ngón, mặt người, màn hình không chữ đọc được: xem bằng mắt, không thấy lỗi.
- LƯU Ý: máy "iPhone 15 thường" (a_noi_voi_may, a_chau_may, a_nhun_vai, a_gat_dau, a_nhin_cam) trông như máy đời cũ/không đúng chính xác 2 ống kính chéo; a_pro_lung yếu (tay mờ chuyển động). Các vết làm mờ hình chữ nhật còn thấy được khi xem kỹ.
- Chưa đối chiếu máy thật việc Siri chọn được tiếng Việt và tên mục "Apple Intelligence và Siri".

## Sửa giật hình (20/12/2026)
- Nguyên nhân: khe mỗi cảnh trong phim (theo lời đọc) dài hơn clip 2 giây, nên engine giữ khung cuối vài chục khung (chỉ còn phóng nhẹ 1,00 đến 1,04) rồi mới sang cảnh: thấy đứng hình rồi nhảy.
- Cách sửa: cắt lại mọi clip theo đúng độ dài khe (cùng nguồn Gemini, không tạo clip mới, không tốn credit), tính cả 0,3 giây hình cũ còn chạy lúc chuyển cảnh; nguồn không đủ dài (a_hoi_may_pro, a_may_cu) thì làm chậm đều x1,14 và x1,31 có nội suy khung. Làm mờ được tính lại theo giờ nguồn.
- Đo lại: không còn đoạn nào có từ 4 khung liên tiếp gần như đứng yên.

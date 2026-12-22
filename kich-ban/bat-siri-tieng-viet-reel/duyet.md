# Duyệt kịch bản: bat-siri-tieng-viet-reel (viết và tự duyệt 20/12/2026)

Mã kịch bản: 34d4b23c06
Ngày: 20/12/2026
Người duyệt: phiên viết (Claude Code, tự đọc lại; chưa có phiên Claude mây hay phiên khác duyệt độc lập). Skill duyet-kich-ban đòi người duyệt khác người viết, nên bước giọng của `run.py` vẫn bị chặn tới khi có người duyệt độc lập ghi dòng người duyệt của họ.
Kết luận: SỬA. Chữ của chủ được giữ nguyên văn nên không sửa chữ nào; còn các điểm cần chủ quyết (mục "Xung đột luật") và cần đối chiếu máy thật (mục "Điều chưa kiểm"). Chưa phải kết luận ĐẠT của người duyệt độc lập.

## Xung đột luật `check.py` với lời nguyên văn của chủ (chủ quyết; tôi không sửa luật, không sửa lời chủ)

| # | Luật (máy kiểm) | Lời của chủ | Kết quả máy kiểm | Đề xuất |
|---|---|---|---|---|
| 1 | Chữ to đầu beat tối đa 4 tiếng | "Hỏi Siri bằng tiếng Việt được rồi" (7 tiếng) bắt buộc từ giây 0 | HỎNG "tiêu đề beat tối đa 4 tiếng": mo (7 tiếng) | cho phép riêng reel này (các beat sau đã rút còn 4 tiếng) |
| 2 | Không xin tương tác (bình luận...) trong lời đọc | "Bình luận cho mình biết nhé." | HỎNG "lời đọc và thẻ cuối không xin tương tác" | cho phép riêng reel này. Chủ từng ghi (16–17/12/2026): hơn 10 video kết bằng câu hỏi mở để lấy bình luận không hiệu quả, và Facebook hạ phân phối bài xin tương tác, kể cả trong lời nói |
| 3 | Mức nguồn trong research.md phải là T hoặc K, không có S (luật 11) | câu 3 "Apple Intelligence và Siri", "chọn ngôn ngữ Tiếng Việt" | HỎNG (câu 3 mức S vì không tìm thấy nguồn) | chủ đã biết chưa đối chiếu máy thật (19/12/2026): cho phép, hoặc cho tôi một ảnh chụp Cài đặt iPhone 15 Pro để nâng lên T |

Câu kết B kết bằng câu "Bình luận cho mình biết nhé." (câu lệnh), nên không bị luật "không kết bằng câu hỏi".

Máy kiểm (`check.py`) đã chạy (20/12/2026): ngoài ba mục trên, còn mục chờ hình (chưa có clip, chưa nguồn và giấy phép, chưa ghép bảng ảnh) vì chưa tạo hình.

## Điều chưa kiểm
1. **Chưa đối chiếu máy thật việc Siri chọn được ngôn ngữ Tiếng Việt và tên mục "Apple Intelligence và Siri"** (chủ yêu cầu ghi 19/12/2026). Không trang Apple nào đã đọc có tên mục "Apple Intelligence và Siri" hay ô chọn ngôn ngữ Siri riêng; chỉ có đường Cài đặt > Siri và yêu cầu ngôn ngữ máy, Siri phải được hỗ trợ.
2. "Nút bên": Apple Việt Nam viết "nút sườn" (N6, bản tóm tắt); giữ lời chủ.
3. Ví dụ "mai Sài Gòn có mưa không": chưa thử Siri trả lời.
4. Apple gọi Siri AI là beta, chưa có ở EU (lúc đầu) và Trung Quốc đại lục: lời đọc không nói.
5. Hai trang Apple cùng ngày 14/12 mâu thuẫn về tiếng Việt (N1 có, N7 không); theo N1.

## Vòng 1: tự đọc từng câu (che hình)

| Câu | Điểm vướng | Xử lý |
|---|---|---|
| 1 | "iPhone 15 Pro trở lên" gọn nhưng danh sách Apple là 15 Pro, 15 Pro Max, mọi 16 trở lên (kèm Air, Duo); iPhone 15 thường không có | giữ cách nói của chủ (đúng danh sách) |
| 2 | "Một: cập nhật lên iOS 27.3": ngắn, rõ | giữ |
| 3 | "Apple Intelligence và Siri" là tên mục dài, đọc 11max có thể lạ | thử khi thu giọng; sai thì viết theo âm |
| 4 | câu ví dụ trong ngoặc kép: đọc như đang hỏi thật | ghi chú giọng ở `kich-ban.md` |
| 5 | "Apple nói mức này khá cao": đúng ý N2 (nguyên văn "khá cao") | giữ |
| cả bài | 84 từ, ước 28,7–30,7 giây, khớp mục tiêu 30 giây | giữ |
| nhịp | `check.py`: nhịp cắt TB 1,60 giây trên 15 hình, đạt | giữ |

## Cả bài
1. Câu hỏi của người xem: "Muốn hỏi Siri bằng tiếng Việt thì bật ở đâu?" Câu 1 đáp ngay: iPhone 15 Pro trở lên hỏi được rồi.
2. Bất ngờ ở câu 1 và ví dụ ở câu 4 (hỏi chuyện mưa Sài Gòn).
3. Đặc thù: Siri, tiếng Việt, 15 Pro, iOS 27.3, Apple Intelligence và Siri. Thay "iPhone" bằng "Android" là sai ngay.
4. Hình ảnh so sánh: không có.
5. Một mạch: 1 tin; 2 đến 4 ba bước; 5 giới hạn; 6 mời hỏi. Không câu thừa.
6. Kết: `ket='viec'`: mời hỏi Siri câu đầu tiên (nguyên văn chủ; xem xung đột 2).
7. Tiêu đề khớp: "Bật Siri nói tiếng Việt trên iPhone 15 Pro trở lên, chỉ 3 bước" khớp câu 1 đến 4; mô tả nhắc đúng ba bước và giới hạn lượt dùng.
8. Điểm yếu nói thẳng: bước 2 (tên mục, ô chọn ngôn ngữ) chưa kiểm máy thật; hình AI không phải giao diện thật; kết xin bình luận có rủi ro giảm phân phối.

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, iPhone 15 Pro trở lên giờ hỏi Siri bằng tiếng Việt được rồi." (16 từ, khoảng 5 giây đọc cả ngắt).
2. Chữ trên hình: "Hỏi Siri bằng tiếng Việt được rồi" (7 tiếng, nguyên văn chủ) từ khung 0, cộng phụ đề (chính là câu 1). Tắt tiếng vẫn hiểu.
3. Hình 0,1 s / 1,5 s / 3 s: clip AI người phụ nữ nhìn người xem mỉm cười, vẫy chào / (từ "iPhone mười lăm Pro", khoảng giây 1,8) giơ điện thoại nói với máy / vẫn nói với máy. **Chỉ đọc kịch bản, chưa xem hình thật** vì chưa tạo clip.
4. Nghe và nhìn cùng một ý: câu 1 nói hỏi Siri bằng tiếng Việt; hình người nói với điện thoại.
5. Câu 1 bắt đầu bằng lời chào: "Chào các bạn, ..."

## Đọc như người chỉ nghe (mục 5A)
Đã che hình, đọc riêng từng câu (5 câu và câu kết): không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ đã soát: không có. Câu 3 và 4 nêu đủ "ở đâu" (Cài đặt, Apple Intelligence và Siri; nút bên) và "làm sao" (chọn Tiếng Việt; giữ nút, hỏi thử).

## So với số liệu (references/so-lieu-trang.md, bộ số đọc 16/12/2026, quá 4 ngày)
1. Mở đầu giống bài: bài giữ tốt (44%) mở bằng vật thật đúng đề tài ở 0,1 giây; reel này mở bằng clip AI người chào rồi cầm điện thoại, đúng đề tài nhưng không phải vật thật: **chưa có số cho kiểu mở bằng clip AI**.
2. Độ dài ước 28,7–30,7 giây (84 từ), dưới 35, đúng dạng mẹo 30 giây.
3. Dạng: mẹo ba bước làm được ngay (dạng được lưu nhiều nhất), chữ to ba bước.
4. Số đã cũ chưa: bộ A đọc 16/12; chưa quá 14 ngày.

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|
| (không còn lỗi chữ) | lời của chủ giữ nguyên văn; các điểm vướng ở Vòng 1 chỉ ghi nhận | xem xung đột luật và điều chưa kiểm |

## Hình
Chưa có clip nào (CHƯA tạo, chưa tải clip kho). Kế hoạch ở `tai-nguyen.json`, `gemini-prompts.md` và tệp gộp `kich-ban/gemini-prompts-siri-ios-27-3.md`: 14 khóa AI cắt từ 3 video Gemini Pro (b_chao_hoi 10 giây, b_cac_buoc 10 giây, b_giu_nut 10 giây) và 1 clip kho Pixabay (st_mua, id-5277: mưa trên mặt đường ướt, không phải Sài Gòn thật); 0 Flow.

### Kiểm chi tiết bằng AI từng clip (chủ 19/12/2026; cách làm ở `gemini-prompts.md` mục D, công cụ `kiem-chi-tiet.py` trong thư mục reel)
Điền sau khi có clip; mỗi khóa một dòng; một ô trượt là cả khóa không đạt, sửa prompt và tạo lại (tối đa 2 lần mỗi video).

| Khóa | Bàn tay (5 ngón, móng, nếp da, cách cầm) | Mặt và tóc | Điện thoại (đúng đời, cạnh thẳng, số ống kính) | Chữ, logo, giao diện | Vải, ánh sáng, bóng đổ | Đầu, giữa, cuối khung | Kết luận |
|---|---|---|---|---|---|---|---|
| (chưa có clip nào để kiểm) | | | | | | | |

## Điều kiện trước khi thu giọng (chưa làm)
1. Chủ quyết ba xung đột luật ở trên.
2. Một phiên khác (không phải phiên viết này) đọc lại và ghi dòng người duyệt của họ; sửa một chữ thì mã đổi và phải duyệt lại.
3. Tạo 3 video Gemini Pro, tải clip kho st_mua, xem và kiểm chi tiết từng clip, ghi vào bảng Hình.
4. Thu giọng 11max Cừu Ngộ Đạo: 84 từ, 386 ký tự, khoảng 444 credit; chỉ sau khi chủ đồng ý.

## Kiểm chi tiết hình (20/12/2026, Claude tự xem từng khóa, chưa có người duyệt độc lập)
- Cắt khung bỏ dấu sao Gemini, tắt tiếng; không dùng AI xóa. Bản gốc trước khi làm mờ: assets/clips_goc/.
- Làm mờ thanh trạng thái/tiêu đề trên màn hình ở b_cap_nhat, b_cuon_cai_dat, b_cham_dong, b_chon_ngon_ngu (các vệt giống chữ mờ).
- (đã thay thế 20/12 bằng clip Flow, xem mục cuối) b_vien_sang từng thiếu.
- (đã thay thế 20/12 bằng clip Flow, xem mục cuối) b_giu_nut cũ từng yếu.
- st_mua: Pixabay id-5277 (waiguobox, Pixabay Content License): mặt đường đêm ướt phản chiếu đèn, không phải cảnh phố có xe; không chữ, không logo.
- Chưa đối chiếu máy thật việc Siri chọn được tiếng Việt và tên mục "Apple Intelligence và Siri".

## Cập nhật 20/12/2026 (sau kiểm chi tiết): cảnh giữ nút làm lại bằng Google Flow
- Chủ cho dùng 2 clip Flow 720p, 3 giây (tệp Woman_pressing_smartphone_side_… và Woman_pressing_phone_side_button_…), thay cho clip Gemini cũ. Đây là ngoại lệ chủ cho riêng 2 khóa này so với luật "không dùng Flow".
- b_giu_nut = b_giu_nut_flow.mp4, giây 1,0-2,5 (ngón cái đè lên nút sườn). b_vien_sang = b_vien_sang_flow.mp4, giây 1,6-3,0 (viền màn hình nhiều màu). Khóa b_vien_sang đã khôi phục, không còn khóa thiếu.
- Cắt khung bỏ ngôi sao Flow (x 0,07-0,93, y 0-0,86, phóng 1080x1920), tắt tiếng, đã xem lại khung: không còn logo.
- Lưu ý: ở b_vien_sang, viền màu là một nền màu chuyển sắc có hình bầu dục đen giữa màn hình, trông như hiệu ứng Siri chung chung, không phải giao diện thật của Apple.

## Sửa giật hình (20/12/2026)
- Nguyên nhân: khe mỗi cảnh trong phim dài hơn clip (ví dụ b_noi_voi_dt khe 2,67 giây, clip 2 giây), engine giữ khung cuối rồi mới sang cảnh nên thấy đứng hình rồi nhảy.
- Cách sửa: cắt lại clip theo đúng độ dài khe từ cùng nguồn (b_giu_nut.mp4 làm chậm đều x1,32 có nội suy khung vì nguồn chỉ còn 6 giây dùng được), không tạo clip mới, không tốn credit.
- Còn sót: clip Flow b_giu_nut (14,3-16,4 giây) tự nó chuyển động theo nhịp, khoảng 6 khung gần như đứng rồi nhích (có trong tệp gốc), cần tạo lại clip nếu muốn hết.

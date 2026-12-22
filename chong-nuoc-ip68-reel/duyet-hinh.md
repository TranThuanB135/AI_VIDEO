# Duyệt hình clip (22/12/2026): chong-nuoc-ip68-reel

Người duyệt: subagent duyệt riêng (bối cảnh mới, chỉ đọc); tóm tắt do phiên dựng ghi lại. Chỉ xem được vài khung mỗi clip, không xem hết từng giây, không nghe được âm thanh.

Kết luận của subagent: ĐẠT kèm lưu ý. Kết luận của phiên dựng: **DỪNG, chờ chủ quyết điểm 1** (trái điều kiện đề tài 7), chưa thu giọng, chưa dựng.

Đã kiểm, không có lỗi: không còn dấu sao Gemini/Flow ở 15 clip đã cắt (logo ở y khoảng 0,91, bị cắt sạch); không logo hãng thật; Nhi nhất quán; không thấy tay thừa hay thiếu ngón ở khung tĩnh.

Điểm cần chủ quyết:
1. **Kiểu máy giống iPhone, trái `de-tai.md` điều kiện 7 ("không Dynamic Island, không dáng iPhone").** n_tam (cả 5 clip tắm) có viên thuốc Dynamic Island, viền phẳng, 3 nút bên trái giống iPhone 15 Pro; n_ngam0 và n_lau4 có tai thỏ giống iPhone đời cũ. n_cot có lỗ camera tròn (Galaxy/Pixel), ít gắn một hãng. Không có logo hay chữ hãng. Hướng xử lý: (a) chủ chấp nhận vì chỉ cấm logo; (b) tạo lại n_tam, n_ngam, n_lau bằng máy lỗ camera trơn (tốn credit Flow/Gemini).

Lưu ý nhẹ:
- n_tam0, 0b, 1 lộ mặt nghiêng Nhi nhiều hơn mong muốn (mặt không méo).
- n_lau4 giây 0,9 đến 1,58: chữ giả không đọc ra trên màn hình, gần tai thỏ.
- n_ngam0 giây 0 đến 0,35: mảnh bàn tay ở góc trên phải; bắt đầu từ giây 4,85 của nguồn thay vì 4,5 sẽ sạch.
- Mỗi clip cắt dài hơn kế hoạch khoảng 0,3 giây ở đuôi, chồng lên đầu clip kế của cùng nguồn (n_tam0/0b, n_tam1/3/4): kiểm bằng `kiem_chuyen_dong.py` sau khi có giọng.
- Màn hình tắt ở n_lau1 và n_lau4 giây 0 đến 0,7 là hợp lý (đang lau, để khô).

## Cập nhật tối 22/12/2026: tạo lại n_tam, n_ngam, n_lau (Flow, 40 credit) và dựng

- Chủ chọn tạo lại ba clip vì dáng iPhone (điểm 1 ở trên). Bản mới: máy xám một ống kính tròn ở lưng, mặt trước (chỉ thấy ở n_lau4) có lỗ camera tròn, không Dynamic Island, không tai thỏ. Subagent duyệt hình riêng xem lại ba nguồn và chín clip đã cắt: ĐẠT, không lỗi chặn (còn lưu ý nhẹ: máy một ống kính gợi iPhone XR/SE nếu soi kỹ, nằm ngoài danh sách cấm của điều kiện 7).
- n_tam và n_ngam chỉ thấy mặt lưng máy, không có màn hình sáng như `tai-nguyen.json` (minh_hoa) và `script.py` (mô tả 3 giây đầu) còn ghi. Tôi không sửa các mô tả đó để giữ mã kế hoạch đã duyệt (`doi-chieu-truoc.md`). Lời đọc không nhắc màn hình nên `khop-hinh.md` tính ĐẠT.
- Chỉnh khe sau khi có giọng (`kiem_chuyen_dong.py`): n_lau4 bắt đầu từ giây 7,4 của nguồn (thiếu 0,96 giây); n_tam dời ranh giới các đoạn để đoạn máy nằm yên trên kệ (nguồn giây 4,0 đến 4,85) đứng ở đầu n_tam1, không bị quét là đứng hình; n_bien0 kéo tới giây 1,9, n_bien1 bắt đầu từ 1,9 (hết "tụt rồi vọt").
- Giọng thu 22/12/2026, khoảng 910 credit, 48,9 giây.

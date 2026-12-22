# Duyệt kịch bản: 6G là gì, nhanh hơn 5G bao nhiêu, khi nào Việt Nam có (reel 6g-viet-nam)

Mã kịch bản: 3d3e7b7cb2
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 21/12/2026. Vòng duyệt thứ hai.

Phạm vi: đã đọc lại từ đầu `de-tai.md`, `script.py`, `research.md`, `kich-ban.md`, `title.txt`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `duyet.md` vòng 1 và skill `video-ngan`. Chưa có clip (chưa tạo hình), chưa nghe giọng: phần hình chỉ đọc kế hoạch. `check.py`: 0 HỎNG về kịch bản; 3 HỎNG còn lại (thiếu clip, thiếu nguồn ảnh, chưa ghép bảng ảnh) là bình thường vì chưa tạo hình.

## Nguồn mức T đã tự mở lại (không tin ghi chú của người viết)

| Nguồn | Điều đọc được (chữ nguyên văn hoặc sát nguyên văn) |
|---|---|
| ITU-R M.2160-0 (PDF, trích chữ trang 17 bằng pypdf) | "1) Peak data rate. Maximum achievable data rate under ideal conditions per device. The research target ... would be greater than that of IMT-2020(chú thích 6). Values of 50, 100, 200 Gbit/s are given as possible examples applicable for specific scenarios, while other values may also be considered." Chú thích 6: "20 Gbit/s in Recommendation ITU-R M.2083." "2) User experienced data rate. Achievable data rate that is available ubiquitously across the coverage area to a mobile device. ... Values of 300 Mbit/s and 500 Mbit/s are given as possible examples, while other values greater than these examples may also be explored and considered accordingly." Chú thích 8: "100 Mbit/s in Recommendation ITU-R M.2083." Chú thích 7: "ubiquitous" gắn với vùng phủ đang xét, không phải cả nước. Ghi chú hình: "estimated targets for research and investigation". |
| VCCI 05/03/2026 | "Tại Hội nghị di động thế giới - MWC Barcelona 2026"; "thử nghiệm sớm hệ thống và thiết bị tiền thương mại vào năm 2028, đóng góp xây dựng tiêu chuẩn và chuẩn bị cho triển khai thương mại từ năm 2029. Viettel xác định 'thương mại hóa 6G' không chỉ là cung cấp dịch vụ viễn thông 6G trong tương lai mà là kinh doanh các sản phẩm công nghệ 6G ... bao gồm thiết bị mạng, nền ..." |
| VNA/VietnamPlus 04/03/2026 | Công bố ngày 3/3 tại MWC 2026, Barcelona. "plans to conduct early trials of pre-commercial systems and devices by 2028, ... ahead of commercial deployment from 2029"; "'6G commercialisation' extends beyond providing telecom services, but encompasses the development and business of technology products such as network equipment, software platforms, and AI-integrated smart device ecosystems". Tiêu đề bài: "trial rollout of 6G in 2028". |
| 3GPP "Timeline for Release 21" (10/06/2026), mở thêm | Rel-21 (5G-Adv. và 6G): Stage-1 freeze 03/2027, Stage-2 freeze 06/2028, Stage-3 freeze 12/2028. Tức chuẩn 6G đầu tiên chưa xong trước cuối 2028. |
| Tìm lại phát biểu REV-ECIT 19/12 (thử 2027-2028, thiết bị 2030) | Vẫn không tìm được bài gốc (một lượt tìm, không ra tên người hay hội nghị này). Có bài VietnamNet "Viettel to begin 6G equipment testing on real networks by 2028" và một bài nói "2028 đến 2030"; không bài nào có 2027. Người viết đúng khi không dùng. |

## Kiểm lại hai lỗi CHẶN của vòng 1

1. **Câu 3 (lệch nghĩa "thật sự được nhắm tới chỉ")**: ĐÃ SỬA ĐÚNG. Câu mới "ví dụ ITU nêu chỉ là 300 đến 500 megabit mỗi giây, so với 100 của 5G, tức gấp 3 đến 5 lần" khớp chữ nguồn: ITU gọi 300 và 500 là "possible examples" (lời đọc nói "ví dụ"), 100 là của M.2083 (chú thích 8). Phép tính 300/100 = 3, 500/100 = 5: **"tức gấp ba đến năm lần" đúng**. Chữ "chỉ" nay gắn vào "ví dụ ITU nêu", không còn khẳng định đó là trần. Còn một điểm nhỏ: nguồn nói thêm "các giá trị cao hơn có thể được xét" (NÊN 1), không phải lỗi vì đã có chữ "ví dụ". Số 200 và 20 (gấp 10) đúng; "có thể tới" và "mục tiêu nghiên cứu" đúng giọng nguồn.
2. **Câu 4 (so 230 Mbps của Ookla với số ITU)**: ĐÃ BỎ HẲN khỏi `script.py`, `kich-ban.md`, `research.md`, `title.txt`; lời đọc không còn so thước đo nào khác thước đo ITU. Lỗi hết. (Phần còn sót trong `de-tai.md` mục 2, 4 và `topic_why['vn']`: xem NÊN 3.)

## Kiểm các điểm người giao việc nêu riêng

- **Câu 4 mới đúng nguồn không?** Đúng. "Viettel công bố hồi tháng ba năm nay" (3/3/2026 tại MWC, nay là 12/2026, "năm nay" đúng); "thử nghiệm sớm ... vào năm 2028" (VCCI "vào năm 2028"; VNA "by 2028"); "chuẩn bị triển khai thương mại từ năm 2029" (VCCI "chuẩn bị cho triển khai thương mại từ năm 2029", giữ được chữ "chuẩn bị").
- **"Thiết bị 6G" có thay "thiết bị tiền thương mại" được không?** Được, ở mức chấp nhận, không CHẶN. Nguồn: "hệ thống và thiết bị tiền thương mại". "Thử nghiệm sớm thiết bị 6G" là cách nói gọn, và ngay sau đó là "chuẩn bị triển khai thương mại" nên người nghe vẫn hiểu thiết bị chưa bán. Mất hai điều: "hệ thống" và "tiền thương mại". Nguy cơ nhỏ: người nghe tưởng "điện thoại 6G" (NÊN 2).
- **"Chưa phải mạng cho người dùng" có căn cứ không?** Có, nhưng căn cứ ghi trong `research.md` còn mỏng. Đây là câu hiện trạng ("chưa phải"), suy ra từ: Viettel mới nêu thử nghiệm sớm vào 2028; chuẩn 6G đầu tiên của 3GPP chỉ chốt Stage-3 tháng 12/2028 (tôi đã mở lại trang 3GPP); không nguồn nào nói đã có dịch vụ 6G cho người dùng. Thêm nữa, Viettel định nghĩa "thương mại hóa 6G" gồm cả bán thiết bị mạng, phần mềm, thiết bị thông minh, không chỉ dịch vụ cho người dùng, nên "chưa phải mạng cho người dùng" không mâu thuẫn mốc 2029. Giữ được. Cần ghi N4 (3GPP) vào căn cứ câu 5 (NÊN 4).
- **Tiêu đề khớp?** `title.txt` dòng 1: "6G có thể nhanh gấp 10 lần 5G ở tốc độ đỉnh, nhưng ví dụ ITU nêu cho người dùng chỉ gấp 3 đến 5 lần" khớp câu 2, 3; phần chú thích khớp câu 3, 4 (có "hồi tháng 3 năm nay", "ví dụ"). Không còn lệch.

## Cả bài
1. Câu hỏi của người xem: "6G nhanh hơn 5G bao nhiêu, bao giờ Việt Nam có?" (khớp `hook_q`). Người lạ nghe câu 1 biết ngay video trả lời gì.
2. Bất ngờ ở câu: **3** ("Nhưng với người dùng ... chỉ là 300 đến 500 megabit ... tức gấp 3 đến 5 lần"): cãi ý quen "6G gấp mười lần 5G". Lời đọc đã nói sẵn tỉ lệ, không bắt người nghe tự chia (vòng 1 NÊN 1 đã sửa). Rơi khoảng giây 13 đến 16 (câu 1 ~4,5 giây, câu 2 ~8 giây), hơi muộn hơn mốc 8-12 nhưng không ở cuối.
3. Đặc thù: có (ITU M.2160, hai cặp số, công bố Viettel tại MWC, ngày). Thay đề tài khác thì không đọc được.
4. Hình ảnh so sánh: không có (`de-tai.md` nói "có thể bỏ"); chỉ có "trên giấy" làm ý chốt ở câu 5. Chấp nhận với bài tin có số.
5. Một mạch: đỉnh, rồi người dùng, rồi mốc Việt Nam, rồi chốt. Không câu nào thừa; bỏ câu 4 thì mất vế "bao giờ".
6. Kết: câu 5 là kết luận mang đi được (kiểu `chot` đúng với `conf(ket='chot')`), rồi lời chào kết chuẩn. Không hỏi mở, không xin tương tác. Vế "bao giờ Việt Nam có" được trả lời đúng mức nguồn cho phép: có kế hoạch, chưa có mốc cho người dùng.
7. Tiêu đề khớp nội dung: có (xem trên).

## 3 giây đầu
1. Câu 1 nói: "Chào các bạn, 6G nhanh hơn 5G bao nhiêu, bao giờ Việt Nam có?" (14 từ, đọc khoảng 4,5 giây kể cả ngắt 0,2 giây; một ý, hai vế ngắn, không liệt kê ba thứ).
2. Chữ trên hình: "6G [[nhanh hơn?]]" (3 tiếng, đọc được trong một giây, không trùng y lời đọc). Tắt tiếng vẫn hiểu chủ đề.
3. Hình 0,1s / 1,5s / 3s: `g_tay_dt` (Nhi quay lưng giơ điện thoại trơn, phố chiều tà, có chuyển động) / vẫn `g_tay_dt` / `g_pho_lung` (hình 2 bắt đầu ~1,7 giây theo `check.py`). **Chưa xem hình thật** (chưa có clip); cần kiểm độ sáng khung đầu khi có clip (cảnh chiều tà dễ tối).
4. Nghe và nhìn cùng một ý: tương đối (người cầm điện thoại đúng vật "mạng di động"), không có dấu hiệu tốc độ; chấp nhận, chữ lớn bù.
5. Câu 1 bắt đầu bằng lời chào người xem: có. Nguyên câu: "Chào các bạn, 6G nhanh hơn 5G bao nhiêu, bao giờ Việt Nam có?" (một câu, chào ngắn, vào ngay câu hỏi).

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng từng câu của `show`: câu 1 đến 5 và câu chào kết (6 câu). Không câu nào phải nhìn hình mới hiểu. Từ chỉ trỏ đã soát ("thế này", "cái này", "cái đó", "như vậy", "ở đây", "việc này"): không có; "Còn thời điểm cho Việt Nam" (câu 4) rõ vì nối với câu 1. Từ có thể lạ với người xem 35 tuổi trở lên: "gigabit", "megabit" (hơn kém nghìn lần), nhưng tỉ lệ "gấp mười lần", "gấp ba đến năm lần" đã được nói bằng lời nên không cần đổi đơn vị; ghi NÊN 5.

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026, cách hôm nay 5 ngày, chưa cũ)
1. Mở đầu giống bài: gần nhất với bài mở bằng cảnh chung cầm điện thoại giữ kém (bài AI Agent / Gemini 30% ở giây 3, bài "Giọt nước lên màn hình" 27%) hơn hai bài tốt nhất (44%, 39%, vật thật đúng đề tài). Điểm bù: chữ lớn từ khung 0, hình chuyển động. Cỡ mẫu nhỏ, chỉ là xu hướng; chưa có số riêng cho kiểu mở bằng nhân vật AI.
2. Độ dài: `check.py` ước 159 từ, khoảng 50 giây (hình ~42 giây theo cảnh). Dạng giải thích gợi ý 35-45 giây, trần 60: nằm dưới trần, dài hơn gợi ý khoảng 5 giây. Câu bỏ được nếu cần rút: không có câu thừa; có thể rút cụm "Theo mục tiêu nghiên cứu của ITU," nhưng cụm này giữ đúng nghĩa nguồn, nên giữ. Đo thật sau khi thu giọng.
3. Bất ngờ ở khoảng giây 13 đến 16 (câu 3). Muộn hơn mốc 8-12 một chút, giải thích: cần câu 2 để người nghe biết "gấp mười lần" thì cú cãi ở câu 3 mới có sức. Giữ.
4. Kết hợp dạng: giải thích có tin, kiểu `chot`, không phải mẹo nên không cần "lưu". Không xin chia sẻ, bình luận. Phù hợp.
5. Số đã cũ chưa: số đọc 16/12/2026, chưa quá 14 ngày. "Chưa có số" cho các reel mới hơn.

## Hình (đọc kế hoạch, chưa xem hình thật)
- Nhi và Khoa đúng luật nhân vật (chỉ diễn xuất, ít lộ mặt, bộ đồ riêng ghi ở `tai-nguyen.json`). Không giả làm sản phẩm hay thiết bị Viettel thật; không nhãn "minh họa". Khi đăng bật nhãn "Thông tin về AI".
- Khi có clip: kiểm cắt logo ngôi sao, nối khe, nhân vật cùng một người, độ sáng khung đầu (vòng duyệt hình riêng).
- Hình bàn thí nghiệm (`g_lab_*`, `g_lab_mach` ở câu 4, `g_lab_ke` ở câu 5) đi cùng lời "Viettel": đừng để giống phòng thí nghiệm Viettel thật (NÊN 6).

## Từng câu

CHẶN = phải sửa trước khi thu giọng. NÊN = ghi nhận, người viết quyết. **Không có CHẶN.**

| Câu | Mức | Lỗi | Sửa |
|---|---|---|---|
| 3 | NÊN 1 | ITU còn ghi "các giá trị cao hơn các ví dụ này cũng có thể được xét"; chữ "chỉ" có thể gợi 300-500 là trần. Đã có chữ "ví dụ" nên không lệch nghĩa. | Giữ. Nếu muốn chặt hơn: "ví dụ ITU nêu mới là 300 đến 500 megabit ..." (đổi "chỉ là" thành "mới là") và nhấn "ví dụ" trong giọng. Không bắt buộc. |
| 4 | NÊN 2 | "thiết bị 6G" bỏ mất "hệ thống" và "tiền thương mại"; người nghe có thể tưởng điện thoại 6G. | Giữ được; nếu còn chỗ: "thử nghiệm sớm hệ thống và thiết bị 6G chưa bán ra". Lưu ý "triển khai thương mại" theo Viettel gồm cả bán thiết bị mạng, không chỉ dịch vụ cho người dùng (câu 5 đã đỡ bằng "chưa phải mạng cho người dùng"). |
| `de-tai.md`, `script.py` (`topic_why['vn']`, `title=`), `tieu-de-de-xuat.md` | NÊN 3 | Còn sót chữ cũ sau vòng 1: `de-tai.md` mục 2 và 4 vẫn nói câu bất ngờ có "trung vị 230 megabit" và "so tốc độ ... với tốc độ di động Việt Nam đang đạt"; "Điểm yếu" nói về 230; `hook_q` ghi "dùng được" khác lời đọc; mục 5 ghi 152 từ, ước 48 giây (nay 159 từ, ~50 giây); `topic_why['vn']` nói Ookla, `title=` trong `script.py` nói "người dùng chỉ gấp 3 đến 5 lần" không có chữ "ví dụ"; `tieu-de-de-xuat.md` phương án B còn "chỉ nhắm". | Người viết cập nhật cho khớp bản hiện tại (không ảnh hưởng lời đọc; `title=` không hiện lên video). Nhớ `check.py` in mã mới nếu đổi lời đọc, còn đổi `title=` hay `topic_why` có thể cũng đổi mã: chạy `check.py` và duyệt lại nếu mã đổi. |
| 5 | NÊN 4 | `research.md` ghi căn cứ câu 5 chỉ là N1, N3. Vế "chưa phải mạng cho người dùng" cần căn cứ rõ hơn. | Thêm N4 (3GPP: Stage-3 freeze 12/2028, chuẩn 6G đầu tiên chưa chốt) vào hàng câu 5 và mục "Giới hạn". |
| 2, 3 | NÊN 5 | Đơn vị "gigabit"/"megabit" (hơn kém một nghìn lần) có thể lạ với người xem 35 tuổi trở lên. | Không cần sửa: tỉ lệ đã nói bằng lời. Nếu rút chữ được thì thôi. |
| 4, 5 | NÊN 6 | Hình bàn thí nghiệm đi cùng lời "Viettel" dễ bị hiểu là thiết bị thật của Viettel. | Khi chọn hình ưu tiên cảnh người dùng, thành phố; tránh hình có hộp thiết bị gắn thương hiệu; không thêm nhãn "minh họa". |
| Đề tài | NÊN 7 | Mục 4 `de-tai.md` chưa kiểm video Facebook, YouTube, TikTok cùng đề tài (không công cụ nào vào được). | Người có truy cập kiểm 2-3 video "6G nhanh hơn 5G" trước khi đăng. |
| Tiêu đề | NÊN 8 | Dòng 1 `title.txt` dài 99 ký tự (gợi ý 45-90); `check.py` LƯU Ý. | Chấp nhận (đã có hashtag cùng dòng); rút nếu muốn. |

## Điểm đã kiểm và ĐẠT
- Mức T: câu 2 và 3 khớp chữ ITU M.2160 (và đúng phép tính); câu 4 khớp VCCI và VNA; câu 5 là kết luận suy ra từ các dữ kiện đó, có thêm căn cứ 3GPP.
- Hai lỗi CHẶN vòng 1 đã hết; không phát sinh lỗi CHẶN mới.
- Lời chào câu 1, lời chào kết "Hẹn gặp lại các bạn nhé.", kiểu kết `chot`, không câu hỏi mở, không xin tương tác.
- Ghi chú giọng mọi câu có cảm xúc, ngắt, nhấn, hợp nghĩa câu (câu 3 "chậm lại, hơi ngạc nhiên", nhấn "chỉ").
- Không dùng mốc REV-ECIT chưa có bài gốc: đúng. Mốc "hồi tháng ba năm nay" đủ rào chắn đây là công bố cũ.

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

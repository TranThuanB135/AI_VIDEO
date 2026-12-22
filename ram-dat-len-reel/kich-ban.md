# Kịch bản: vì sao bộ nhớ điện thoại, laptop đắt lên và IDC dự báo bao giờ giá mới ổn định (bản sửa 21/12/2026 theo duyet.md)

Câu hỏi của người xem: vì sao bộ nhớ điện thoại và laptop đắt lên, bao giờ giá mới ổn định? Câu 1 chỉ hỏi "vì sao"; "bao giờ" được đáp ở câu 6 (không hứa "rẻ lại": IDC chỉ nói "chưa ổn định, sớm nhất nửa cuối 2028", chừng nào nguồn cung còn căng).
Kiểu kết: chot (nhắc kết luận mang đi được: giá chưa dừng tăng, mốc ổn định chỉ là dự báo của một hãng). Không hỏi mở, không xin bình luận.
Kỹ thuật dùng: 1 (câu hỏi người xem, câu 1), 4 (bất ngờ ở câu 4: mỗi tấm wafer dành cho chip AI là một tấm điện thoại và laptop không còn để dùng), 3 (con số cụ thể: "một nửa công suất sản xuất bộ nhớ"), 8 (kết theo tình huống)
Độ dài: 6 câu và câu kết, `check.py` ước khoảng 38 giây hình, 143 từ đọc (chưa thu giọng nên chưa đo thật). **Bất ngờ (câu 4) ước bắt đầu khoảng giây 11** (0,5 giây lặng đầu, câu 1 khoảng 3,8 giây, câu 2 khoảng 2,9 giây, câu 3 khoảng 3,7 giây, theo 0,296 giây một từ và các ngắt), trong khoảng giây 8 đến 12 của bộ B. Số thật chỉ biết sau khi có giọng.
Giới hạn số: 0 con số bằng chữ số trong lời đọc ("một nửa" nói bằng lời), 1 mốc năm (2028).

| Câu | Phần | Lời đọc (show) | Giọng |
|---|---|---|---|
| 1 | Mở | Chào các bạn, vì sao bộ nhớ điện thoại và laptop đắt lên? | thân mật, nhanh; ngắt 0,2 giây sau "chào các bạn"; câu hỏi lên giọng nhẹ ở "đắt lên" |
| 2 | Tin | Theo IDC, giá chip nhớ quý hai tăng rất mạnh. | rõ, vững; ngắt 0,2 giây sau "theo IDC"; nhấn "rất mạnh" |
| 3 | Dẫn vào bất ngờ | Một nguyên nhân là tấm wafer, tấm silicon làm ra chip nhớ. | chậm hơn một nhịp, hơi tò mò; ngắt 0,2 giây sau "wafer"; nhấn "tấm wafer" |
| 4 | Bất ngờ | IDC nói: mỗi tấm wafer dành làm bộ nhớ cho chip AI Nvidia là một tấm điện thoại và laptop không còn để dùng. | chậm, rõ từng vế, ngạc nhiên nhẹ; ngắt 0,3 giây sau "IDC nói"; nhấn "chip AI Nvidia" và "không còn để dùng" |
| 5 | Mức độ | Hợp đồng nhiều năm và đơn hàng AI đã giữ chỗ trước khoảng một nửa công suất sản xuất bộ nhớ. | đều, nặng ở "một nửa"; không ngắt giữa câu |
| 6 | Dự báo | IDC dự báo: chừng nào nguồn cung còn căng, giá chip nhớ chưa ổn định, sớm nhất cũng phải nửa cuối năm 2028. | cẩn thận, tránh nghe như hứa: nhấn "IDC dự báo", "chừng nào nguồn cung còn căng" và "sớm nhất"; ngắt 0,3 giây sau "dự báo", 0,2 giây sau "còn căng" và sau "ổn định"; đọc "nửa cuối năm hai nghìn không trăm hai mươi tám" đều, không hạ giọng như chốt tin tốt |
| 7 | Kết (chot) | Tóm lại, IDC dự kiến giá chip nhớ chưa dừng tăng, chỉ chậm lại, còn mốc ổn định là dự báo của riêng một hãng. | ấm, chậm, dứt khoát; ngắt 0,2 giây sau "tóm lại" và sau "chậm lại"; hạ giọng ở "một hãng" |

Đọc số: "2028" = "hai nghìn không trăm hai mươi tám". Giọng 11max có thể đọc lạ "IDC", "wafer", "silicon", "Nvidia", "AI": thử câu 2 và câu 4 trước; sai thì viết theo âm ("ai-đi-xi", "uây-phờ", "xi-li-con", "en-vi-đi-a", "ây-ai"). Ghi chú nhấn chỉ ở đây, không truyền được vào 11max; `shot()` không truyền `cam=` nên cảm xúc ngạc nhiên cũng chỉ là ghi chú.

Sửa theo duyet.md (SỬA, mã d88d2acb22): rút câu 2 và 3, câu 1 chỉ một câu hỏi để câu 4 rơi vào khoảng giây 11; câu 2 bỏ "DRAM" và "năm nay", bỏ vế hãng làm máy (rút); câu 4 viết lại cho nghe một lần là hiểu ("không còn để dùng", không "bị mất"); câu 5 nói "công suất sản xuất bộ nhớ" (tiêu đề A đã đổi theo chủ 21/12/2026 thành "công suất sản xuất bộ nhớ" cho khớp); câu 6 giữ "sớm nhất"; câu 7 viết lại: "dự kiến" (IDC viết "expected"), không còn dữ kiện "quý bốn", nhắc kết luận; `conf(title=...)` đã là tiêu đề A; `mo_dau_canh` và điểm bắt đầu `r_lay_ram` (giây 0,9 của clip gốc) đã sửa, **chưa xem lại sau khi cắt khóa**.

Ghi chú theo phiên duyệt đề tài (21/12/2026): không hứa "rẻ lại"; không nói giá Việt Nam đã tăng bao nhiêu; bỏ GearVN khỏi lời đọc; bỏ 28,7% và 16,5%; bất ngờ là cơ chế wafer và "một nửa đã giữ chỗ"; không nói "vừa công bố", không nói người xem hay mua máy dịp Tết.

Chưa duyệt lại: phiên viết không tự duyệt.

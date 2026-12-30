# Đề tài: Màn hình 710 Hz chỉ chạy được 710 Hz khi hạ xuống 720p (viết 30/12/2026)

Người viết chọn ngày 30/12/2026 theo yêu cầu của chủ. Tin: AOC Q27G41SE6, màn hình chơi game 27 inch IPS, ba chế độ: 2560x1440 ở 360 Hz, 1920x1080 ở 480 Hz, 1280x720 ở 710 Hz (TechPowerUp 28/12/2026, trang sản phẩm AOC Trung Quốc). Chưa có reel nào trong repo về tần số quét.

Câu hỏi của người xem: "Màn hình 144 Hz, 360 Hz, giờ có cả 710 Hz, con số Hz đó là gì, có cần không?" (`hook_q`).

`topic_why`: `tin` = AOC 28/12/2026; `sai` = người mua tưởng số Hz to là màn hình lúc nào cũng nhanh vậy, trong khi muốn lên 710 Hz phải bớt điểm ảnh (720p).

1. **Quan tâm:** game thủ và người mua màn hình, laptop chơi game ở Việt Nam (Hz là con số in to trên hộp, bảng giá). Người 35 tuổi trở lên ít chơi game hơn: rủi ro về khán giả.
2. **Câu bất ngờ:** Muốn vẽ 710 hình mỗi giây, màn hình phải hạ xuống 1280x720 điểm ảnh, ít hơn bốn lần so với chế độ 1440p, vì đường truyền chỉ chở được chừng ấy dữ liệu mỗi giây (cần nguồn chính cho lý do băng thông; nếu không có nguồn T thì chỉ nói con số, không nói vì sao).
   Phép tính tự làm: 2560x1440x360 khoảng 1,33 tỷ điểm ảnh mỗi giây; 1280x720x710 khoảng 0,65 tỷ (số tự tính, mức T theo thông số hãng).
3. **Hình 3 giây đầu:** clip AI giống thật: tay rê chuột chơi game bắn súng trên màn hình cong lớn không logo (cảnh game chung, không chép game thật). **Hình còn lại:** ảnh sản phẩm chính thức của AOC nếu tải được; đồ họa code: lưới điểm ảnh co lại, đồng hồ đếm hình mỗi giây; quạt quay chụp chậm (so sánh nhịp).
4. **Đã có ai làm:** nhiều video "Hz là gì" tiếng Việt (chưa kiểm cụ thể); mình khác ở con số mới 710 Hz và cú lật "phải hạ xuống 720p".
5. **Dạng và độ dài:** giải thích có tin, 35 đến 42 giây, kết `chot`.

Rủi ro: khán giả trang (35 tuổi trở lên) có thể không chơi game; trang sản phẩm AOC Trung Quốc có thể khó mở.

## Duyệt đề tài
Duyệt ngày 30/12/2026. Người duyệt không viết đề tài này, đọc trong bối cảnh mới. Đã tự mở ngày 30/12/2026: TechPowerUp "AOC Launches 710 Hz Tri-Mode IPS Gaming Monitor" (techpowerup.com/356201, 28/12/2026); IT之家 qua ifeng "AOC推出Q27G41SE6显示器" (tech.ifeng.com, 28/12/2026, ghi AOC ra mắt ngày 25/12). **Không mở được trang sản phẩm AOC Trung Quốc**: TechPowerUp chỉ ghi nguồn "AOC China" không có đường dẫn, ifeng không dẫn trang AOC hay trang bán; tìm "Q27G41SE6" trên aoc.com chỉ ra các mẫu khác (Q27G41ZE, Q27G40SE...).

**Giải thích công nghệ hay không?** Có (tần số quét, độ phân giải), đúng phạm vi.

**Mức chứng cứ:**
- Mức D (hai bài báo độc lập, chưa thấy trang hãng): Q27G41SE6, 27 inch IPS nhanh, ba chế độ 2560x1440 ở 360 Hz, 1920x1080 ở 480 Hz, 1280x720 ở 710 Hz; chưa có giá quốc tế.
- Không có nguồn cho **lý do** phải hạ xuống 720p: TechPowerUp và ifeng đều không giải thích. Phép tính điểm ảnh mỗi giây (khoảng 1,33 tỷ so với 0,65 tỷ) là số tự tính trên dữ kiện mức D, không phải mức T như người viết ghi, và chính phép tính cho thấy chế độ 710 Hz chở **ít** dữ liệu hơn một nửa chế độ 1440p, tức là băng thông đường truyền không giải thích được vì sao không chạy 1440p ở 710 Hz một mình; giới hạn có thể nằm ở tốc độ quét của tấm nền. Câu bất ngờ người viết đề xuất ("vì đường truyền chỉ chở được chừng ấy") vì vậy chưa đứng được.

1. **Quan tâm:** TRƯỢT. Người mua màn hình chơi game 360 Hz trở lên là nhóm nhỏ; khán giả trang đa số từ 35 tuổi trở lên, chưa theo dõi trang (`so-lieu-trang.md`, bài Azure khoảng 83%). Người viết đã tự nêu rủi ro này. Máy chưa bán ở Việt Nam, chưa có giá.
2. **Câu bất ngờ:** TRƯỢT. Vế "phải hạ xuống 720p" là thông số khô, người mua loại màn này đã biết các màn "hai chế độ"; vế "vì sao" không có nguồn và lý do băng thông người viết đưa ra mâu thuẫn với chính phép tính. Bỏ vế "vì sao" thì không còn câu nào làm người xem khựng lại.
3. **Hình:** TRƯỢT. Sản phẩm chính của đề tài là AOC Q27G41SE6 nhưng không tìm được ảnh chính thức nào (trang AOC Trung Quốc không mở được, không có thông cáo quốc tế). Theo mục 0 câu 3: sản phẩm chính không có hình chính thức thì BỎ. Cảnh game bắn súng AI còn dễ thành chép giao diện game thật.
4. **Đã có ai làm:** "Hz là gì" có rất nhiều video tiếng Việt theo người viết (chưa kiểm cụ thể); cái mới chỉ là con số 710. Repo đã có `man-hinh-tv-soc-reel` nói màn hình làm mới hình nhanh và camera đọc từng hàng, gần một phần ý.
5. **Dạng và độ dài:** giải thích có tin 35 đến 42 giây thì hợp số liệu, nhưng không cứu được ba câu trên.

**Điều kiện (phải làm đúng khi viết...)**: không áp dụng vì đề tài BỎ. Nếu muốn xét lại sau, cần đủ cả ba:
1. Mở được trang sản phẩm chính thức của AOC có đúng ba chế độ và ảnh sản phẩm dùng được (ghi URL, ngày đọc).
2. Có nguồn chính (hãng tấm nền, AOC, hay tiêu chuẩn VESA DisplayPort) cho lý do phải hạ độ phân giải để lên 710 Hz; không tự suy từ phép tính.
3. Đổi câu hỏi sang thứ người xem 35 tuổi trở lên gặp (ví dụ số Hz trên điện thoại họ đang cầm) và kiểm trùng với `man-hinh-tv-soc-reel`.

Kết luận đề tài: BỎ  (khán giả trang 35+ ít chơi game; không có ảnh chính thức và không mở được trang AOC; lý do "hạ 720p vì băng thông" không có nguồn và mâu thuẫn với chính phép tính)
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

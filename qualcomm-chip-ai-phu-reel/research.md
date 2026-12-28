# Nguồn đã đọc (23/12/2026) — reel qualcomm-chip-ai-phu

**Cách đọc:** mức **T** = đã tự mở nguồn chính (hoặc bản ghi nguyên văn lời nói) và thấy đúng chữ. **D** = báo đăng lại, chưa đọc nguồn chính (không dùng trong lời đọc, không dùng trong tiêu đề). **S** = suy ra. **K** = câu không nêu dữ kiện.
Phiên này chỉ đọc nguồn và viết hồ sơ đề tài: **chưa có `script.py`, chưa tạo clip, 0 credit.**

## Bảng nguồn

| Nguồn | Nội dung dùng | Độ chắc |
|---|---|---|
| N1 Bản ghi "30th Annual UBS Global Technology and AI Conference", ngày 1/12/2026, Tim Arcuri (UBS) hỏi, Cristiano Amon (CEO Qualcomm) trả lời; Quartr đăng trên stockanalysis.com (https://stockanalysis.com/stocks/qcom/transcripts/819944-30th-annual-ubs-global-technology-and-ai-conference/; một phiên con đã đọc, 23/12/2026) | “It has an accelerator, and it's going to be a co-processor for a phone or a co-processor for a tablet”. “we have a chip that we're going to announce at Mobile World Congress”. “I did this co-processor because we have companies telling us they want an AI co-processor.” “I got frontier companies telling me, 'I need to run 100 billion parameter model on a phone form factor with all-day battery life by 2028.'” “This doesn't take away anything from the cloud.” “The cloud will continue to grow.” “Agents on handsets is a big thing.” | T- (bản ghi chữ của bên thứ ba, chưa đối chiếu âm thanh; không phải trang của Qualcomm hay UBS) |
| N2 Android Authority, Hadlee Simons, 4/12/2026 (https://www.androidauthority.com/qualcomm-ai-coprocessor-2027-3742869/) | Chip công bố “at Mobile World Congress in March 2027”; có “an unspecified accelerator and high-bandwidth compute (HBC) capabilities”; trích lời Amon trùng N1. Snapdragon 8 Elite Extreme Gen 6 hỗ trợ mô hình MoE tới 30 tỷ tham số. | D |
| N3 Android Headlines, 4/12/2026 (https://www.androidheadlines.com/2026/12/qualcomm-ai-coprocessor-mwc-2027-phones-tablets.html) | “Qualcomm has not shared the coprocessor's official name, exact specs, or manufacturing process ahead of MWC 2027.” Amon không nêu tên hãng đối tác nào. | D |
| N4 Wccftech, 11/10/2026, về phát biểu khác của Amon (Fireside Alpha, 10/10/2026) | Phép tính của tác giả: mô hình 100 tỷ tham số lượng tử hóa 4 bit cần ít nhất 50 GB RAM. **Không phải lời Amon**, không phải đo đạc. | D, S |

## Giới hạn và điều không được nói

1. **Qualcomm chưa công bố tên chip, thông số, tiến trình sản xuất, hãng điện thoại dùng nó** (N3, và N1 không có thông số). Reel nói đây là **kế hoạch Qualcomm báo trước**, không mô tả một sản phẩm đã có. Không nói chip "nhanh bao nhiêu", "mạnh gấp mấy lần".
2. **Mục tiêu "100 tỷ tham số, pin cả ngày, năm 2028" là yêu cầu mà "các công ty AI hàng đầu" (không nêu tên) nói với Amon**, không phải cam kết của Qualcomm (N1; N2, N3 xác nhận không nêu tên). Viết "theo lời CEO Qualcomm, có hãng AI yêu cầu...".
3. **Năm và tháng công bố**: N1 chỉ nói "announce at Mobile World Congress". "Tháng 3/2027" chỉ có ở báo (N2, D). Trước khi viết "tháng 3/2027" phải mở trang MWC chính thức; nếu không thì nói "tại MWC sắp tới".
4. **"50 GB RAM" là phép nhân của một tác giả (N4: 100 tỷ tham số × 4 bit)**, không phải số Qualcomm. Nếu dùng thì tự tính trong lời đọc và nói là tính nhẩm: 100 tỷ tham số × nửa byte = khoảng 50 GB, bỏ bộ nhớ cho ngữ cảnh. "24 GB RAM" chỉ là mức RAM của vài máy Android năm trước (N4), không phải mức hiện tại; **không đưa vào**.
5. "30 tỷ tham số" của NPU Snapdragon 8 Elite Extreme Gen 6 chỉ có ở báo (N2, N3: D). Không dùng cho tới khi mở được trang Qualcomm.
6. Không nói Samsung hay hãng nào sẽ dùng chip này (báo ghi chưa xác nhận).
7. Giọng trung lập: không nói "Qualcomm vượt Apple/Samsung".

## Mục "Hình" (CHƯA tạo)

Chip chưa có hình chính thức. Hình AI chung (bảng mạch trơn không logo, tay cầm điện thoại trơn, hai chip cạnh nhau là cảnh vẽ chung), chữ và số vẽ bằng code. **Không logo Qualcomm, Snapdragon, MWC.** Chưa lập `tai-nguyen.json`.

## Việc còn thiếu trước khi viết kịch bản
- Tìm thông cáo hoặc trang sự kiện chính thức của Qualcomm/MWC để xác nhận thời điểm.
- Tìm video tiếng Việt cùng đề tài trên Facebook, YouTube, TikTok (công cụ mây không vào được).

## Bổ sung 28/12/2026: lý do cần chip riêng (đọc lại bản ghi N1, mức T: bản ghi nguyên văn của bên thứ ba, chưa đối chiếu âm thanh)

Cùng bản ghi N1, Amon nói thêm (phiên này tự tải trang và đọc ngày 28/12/2026):

- “HBC is not only unique to the data center. Actually, we have a chip that we're going to announce at Mobile World Congress” (chip điện thoại dùng công nghệ HBC)
- “It'll be a very tiny chip if I put it in the center of the palm of my hand.” / “This chip has HBC, it has a CPU”
- “We're thinking about how are you going to deal with the amount of computing and memory bandwidth that you need for AI into a phone form factor or the edge.”
- “We needed to find something that is very efficient, very low power, that reduces the data movement between the accelerator engine and the memory.”
- “stacking LPDDR, low-power DDR, with a specially built logic die, and you stack the memory”

Giới hạn: đoạn về HBC là Amon trả lời câu hỏi chung về HBC (cả trung tâm dữ liệu), và chính ông nói chip điện thoại “has HBC”. Chưa có trang chính thức của Qualcomm về chip điện thoại này. Số 0,33 pJ/bit là của dòng trung tâm dữ liệu: **không dùng**.

## Bảng từng câu (kịch bản 28/12/2026)

| Câu | Lời đọc (show) | Mức | Nguồn chính | Hình chứng minh điều gì | Kết luận hình |
|---|---|---|---|---|---|
| 1 | Chào các bạn, sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại? | K (câu hỏi); “định làm chip phụ” là T (“we have a chip that we're going to announce”) | N1 | g_mic0, g_pho0 (người đang dùng điện thoại), u_chip0 (con chip nhỏ trên bo mạch, cảnh chung) | chung: cảnh mở, không chứng minh sản phẩm |
| 2 | CEO Qualcomm, ông Amon, kể lý do: có hãng AI muốn đến năm 2028, điện thoại chạy được mô hình AI rất lớn, cỡ 100 tỷ tham số, mà pin vẫn dùng cả ngày. | T (“I did this co-processor because we have companies telling us they want an AI co-processor”; “I need to run 100 billion parameter model on a phone form factor with all-day battery life by 2028”) | N1 | k_t1, k_t2 (người cầm điện thoại), v_100a, v_100b, v_100c (thẻ chữ: 2028, 100 tỷ tham số, pin cả ngày) | chứng minh: đúng số theo lời Amon |
| 3 | Muốn vậy, điện thoại vừa phải tính rất nhiều, vừa phải đưa dữ liệu giữa bộ nhớ và chip thật nhanh, lại còn phải tiết kiệm điện. | T (“the amount of computing and memory bandwidth that you need for AI into a phone form factor”; “very efficient, very low power”) | N1 | k_t3 (dùng điện thoại), v_can0 (thẻ ba nhu cầu), q_xa (sơ đồ dữ liệu chạy giữa bộ nhớ và chip), k_pin0 (cắm sạc điện thoại: chuyện pin, điện) | một phần: thẻ và sơ đồ minh họa |
| 4 | Cách của Qualcomm: làm một con chip riêng, chồng bộ nhớ tiết kiệm điện ngay lên trên, để dữ liệu đỡ phải đi xa. | T (“stacking LPDDR ... with a specially built logic die”; “reduces the data movement”) | N1 | r_wafer0 (tấm wafer, cảnh chung), k_vi0 (cận chip nhỏ trên bo mạch, clip kho), q_chong (sơ đồ bộ nhớ chồng lên chip) | một phần: sơ đồ vẽ theo lời Amon, không phải hình chip thật |
| 5 | Theo ông Amon, con chip đó rất nhỏ, sẽ làm bộ xử lý phụ cho điện thoại hoặc máy tính bảng. | T (“very tiny chip”; “it's going to be a co-processor for a phone or a co-processor for a tablet”) | N1 | v_phu0, v_phu1 (thẻ vẽ: điện thoại, chip chính và chip phụ rất nhỏ), k_dt0 (người dùng điện thoại, clip kho), k_tab0 (tay cầm máy tính bảng, clip kho) | một phần: hình vẽ minh họa, không phải chip thật |
| 6 | Tóm lại: Qualcomm muốn thêm chip phụ để điện thoại tự chạy được mô hình AI lớn hơn mà vẫn tiết kiệm điện, và sẽ công bố chip tại triển lãm di động MWC. | T (nhắc câu 2, 3, 5 và “we have a chip that we're going to announce at Mobile World Congress”) | N1 | k_t0, s_cs0, u_ban0, t_dem0 (người dùng điện thoại, cảnh chung), v_mwc0 (thẻ: chờ công bố tại MWC) | một phần: nhắc lại kết luận |
| 7 | Hẹn gặp lại các bạn nhé. | K (lời chào kết) | không nêu dữ kiện | s_bc0 (người nhìn bầu trời buổi tối) | chung (lời chào kết) |

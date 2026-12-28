# Duyệt kịch bản: Qualcomm làm chip phụ chạy AI cho điện thoại

Mã kịch bản: 68d22c41f8
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới), 29/12/2026

`check.py` chạy trước khi ghi tệp này: 66 đạt, 11 lưu ý, 0 hỏng.

Bản `duyet.md` trước (cùng mã lời đọc) kết luận SỬA vì hai hình cuối câu 1 chưa thấy điện thoại. Đã sửa: bỏ `s_pho0`, `g_pho0` cắt từ giây 0,6 của clip gốc, thấy điện thoại ngay khung đầu. Lượt này duyệt lại từ đầu.

Đề tài: `de-tai.md` ghi ĐẠT do chủ dự án quyết, ghi đè hai lượt người duyệt chấm BỎ (lời chủ chép trong tệp, người duyệt không kiểm độc lập được). Hai điểm yếu vẫn còn: tin từ 1/12 (đã 4 tuần), không có góc Việt Nam.

## Đối chiếu nguồn
Người duyệt tự tải bản ghi hội nghị UBS ngày 1/12/2026 trên stockanalysis.com (Quartr, bên thứ ba; chưa nghe âm thanh). Đây là nguồn T duy nhất lời đọc dùng.

| Câu | Đối chiếu |
|---|---|
| 1 | Câu hỏi. Nguồn có: "we have a chip that we're going to announce at Mobile World Congress", "co-processor for a phone". |
| 2 | Đúng: "companies telling us they want an AI co-processor"; "I need to run 100 billion parameter model on a phone form factor with all-day battery life by 2028". Lời đọc giữ đúng đây là điều hãng AI muốn. |
| 3 | Đúng ý: "amount of computing and memory bandwidth ... into a phone form factor", "very efficient, very low power". Amon nói đoạn này khi kể về công nghệ HBC chung, và ông nói chip điện thoại "has HBC". |
| 4 | Đúng ý: "stacking LPDDR ... with a specially built logic die ... you stack the memory", "reduces the data movement". |
| 5 | Đúng: "a very tiny chip", "a co-processor for a phone or a co-processor for a tablet". |
| 6 | Nhắc lại câu 2 và 5; có "announce at Mobile World Congress". |
| 7 | Lời chào, không có dữ kiện. |
| `title.txt` | Đúng nguồn, gồm "bộ tăng tốc" ("It has an accelerator"), câu về đám mây ("This doesn't take away anything from the cloud") và "chip chưa ra mắt". |

## Cả bài
1. Câu hỏi của người xem: có. Câu 1 đúng `hook_q`, câu 2 trả lời ngay, câu 4 nói cách làm.
2. Bất ngờ ở câu: 2 (hãng AI muốn điện thoại chạy mô hình 100 tỷ tham số, pin cả ngày) và 4 (chồng bộ nhớ ngay lên chip).
3. Đặc thù: có (Qualcomm, ông Amon, 2028, 100 tỷ tham số, chồng bộ nhớ, MWC). Không thay được tên đề tài khác.
4. Hình ảnh so sánh: không có ẩn dụ xuyên bài, không lẫn ẩn dụ; "dữ liệu đỡ phải đi xa" cụ thể, có sơ đồ đúng ý.
5. Một mạch (câu bỏ được): câu hỏi, lý do, chỗ khó, cách làm, con chip, kết. Câu 6 lặp ý câu 2 và 5, là câu rút ngắn được.
6. Kết: đúng kiểu `chot`, có "Hẹn gặp lại các bạn nhé", không hỏi, không xin tương tác.
7. Tiêu đề khớp nội dung: khớp (chip phụ, AI trên điện thoại, CEO nói sẽ công bố tại MWC).

Tám kỹ thuật: có 1, 7, 8. Giọng: cả 7 câu có ghi chú; các chỗ ngắt ghi trong bảng đều có `<#x#>` trong `say`.

## 3 giây đầu
1. Câu 1 nói: sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại. Một ý. Đọc khoảng 5 giây (ước, chưa có giọng).
2. Chữ trên hình: "Thêm chip riêng?", ba tiếng, có từ khung đầu, đọc được trong một giây, không chép y lời đọc.
3. Hình 0,1s / 1,5s / 3s: người phụ nữ nói vào điện thoại (rõ, sáng, chuyển động) / con chip trên bo mạch (cảnh chung) / vẫn con chip, máy tiến lại gần. Khoảng giây 4 là người cầm điện thoại ngoài phố. Đã xem hình thật.
4. Nghe và nhìn cùng một ý: đạt.
5. Câu 1 bắt đầu bằng lời chào người xem: đạt. "Chào các bạn, sao Qualcomm còn định làm thêm chip riêng cho AI trên điện thoại?"

## Đọc như người chỉ nghe (mục 5A, bắt buộc)
Đã che hình, đọc riêng cả 7 câu: không câu nào phải nhìn hình mới hiểu. "Muốn vậy" (câu 3) rõ nhờ câu 2 liền trước; "con chip đó" (câu 5) rõ nhờ câu 4. Không có "thế này", "cái này", "như vậy", "ở đây".

## So với số liệu (references/so-lieu-trang.md, số đọc ngày 16/12/2026)
1. Mở đầu giống bài: người thật với điện thoại và chữ lớn từ khung đầu, gần "Gõ hai cái vào lưng iPhone" (44% qua 3 giây). Cùng loại tin AI với "AI Agent / Gemini" (30%) nhưng bài đó mở bằng ảnh kho mờ, bài này mở bằng cảnh rõ, đang chuyển động.
2. Độ dài: khoảng 50 đến 57 giây (ước), dài hơn khung giải thích 35 đến 45 giây, dưới mốc 60. Giữ vì mỗi câu là một bước của lời giải thích. Muốn ngắn thì rút câu 6 (đổi lời thì phải đổi mốc `at=` và duyệt lại).
3. Bất ngờ ở khoảng giây: 9 đến 16 (ước, câu 2); con số 100 tỷ rơi hơi muộn so với mốc 8 đến 12.
4. Kết hợp dạng: giải thích có tin, không phải mẹo, không cần bước bấm. Không xin chia sẻ, bình luận.
5. Số đã cũ chưa: cách 13 ngày, chưa quá 14 ngày. Từ 31/12 là cũ; nên xin chủ ảnh số liệu mới.

## Hình
Đã xem khung của cả 25 đoạn, đúng `ss` và `cx`. Không thấy logo thương hiệu thật nhận ra được, không có logo Gemini hay Flow ở góc dưới phải, không có chữ "minh họa", không chép giao diện app thật, không cảnh nào xuất hiện lại lần thứ hai (`v_100a/b/c` và `v_phu0/1` là các đoạn nối tiếp của một cảnh, thẻ chữ hiện dần).

| Hình AI | Nhận xét |
|---|---|
| `g_mic0` | Đạt trong đoạn dùng (ước 0 đến 1,45 giây). Sạch tới khoảng 1,65 giây; từ 1,67 giây hỏng (mảng nhòe, điện thoại biến thành mic tai nghe). |
| `u_chip0` | Đạt: chip chung trên bo mạch, không logo, không nói là chip Qualcomm. |
| `g_pho0` | Đạt: điện thoại thấy từ khung đầu; biển sáng phía xa không nhận ra hãng. |
| `r_wafer0` | Đạt. |
| `v_100a`, `v_100b`, `v_100c` | Đạt: chữ đúng nguồn, có "theo lời CEO Qualcomm"; thanh tiến trình và biểu tượng thư mục trên nền là hình chung. |
| `v_can0` | Đạt: ba ý đúng câu đọc; tay không lỗi. |
| `v_phu0`, `v_phu1` | Đạt: sơ đồ vẽ, chữ đúng. |
| `s_cs0` | Đạt (màn hình gần trắng trơn, xem gợi ý). |
| `u_ban0` | Đạt trong đoạn dùng (khoảng 1 giây). Từ khoảng 2,4 giây máy mọc thêm ống kính, không được dùng tới đó. |
| `t_dem0` | Đạt: màn hình có biểu tượng đồng hồ cát, không chữ. |
| `v_mwc0` | Đạt: thẻ đúng câu đọc; nền là nhà ga (xem gợi ý). |
| `s_bc0` | Đạt. |

Sơ đồ code `q_xa`, `q_chong`: đúng ý nguồn. Clip kho (`k_t0` đến `k_t3`, `k_tab0`, `k_pin0`, `k_vi0`, `k_dt0`): cảnh người dùng điện thoại, máy tính bảng, bo mạch, khớp kiểu minh họa chung. `k_pin0` là iPhone thật đang sạc, không logo.

Chỗ nối và khe: không hai hình chồng cùng đoạn nguồn; các đoạn cùng nguồn (`v_100`, `v_phu`) liền nhau, sẽ cắt lại sau khi có giọng. Kết có "Hẹn gặp lại". Khi đăng phải bật nhãn "Thông tin về AI".

## Từng câu
| Câu | Lỗi | Sửa |
|---|---|---|

Không câu nào có lỗi phải sửa.

## Phải làm sau khi thu giọng (không đổi lời, không chặn bước giọng)
1. Câu 1: chỗ cắt sang `u_chip0` (từ "sao") phải ở trước giây 1,6. Muộn hơn thì đổi thành `at='bạn'`. Khung giữa hình không bắt được lỗi này, phải xem khung cuối của hình đầu.
2. Chạy `kiem_chuyen_dong.py`. Chỗ sát nhất: `t_dem0` (nguồn 2,38 giây), `q_chong` (nguồn 5,0 giây, cần khoảng 4,7; nên tăng `giay` lên 6,5), nền `g_tay` của `v_100` (còn 9,5 giây từ giây 0,5, câu 2 cần gần bằng; thiếu thì đặt `nen.tu` 0).
3. Giữ `u_ban0` dưới 2,3 giây; nền `g_lab` của `v_phu1` không vượt giây 6,2 (đổi cảnh).

## Gợi ý (không bắt buộc)
1. `v_mwc0`: nền nhà ga không phải triển lãm, đây là chỗ người duyệt hình sau dựng dễ hỏi nhất. Có thể thay nền bằng cảnh người dùng điện thoại chưa dùng (`assets/gemini/t_luot.mp4`, khoảng giây 5,8 đến 7,7, sau đó có chữ; bản gốc còn logo Gemini nên phải cắt khung như các nền khác). Không tốn credit.
2. `s_cs0`: màn hình gần trắng trơn, sát luật 0c.3.
3. `k_t1` chạy lúc nói "CEO Qualcomm, ông Amon": một thẻ tên vẽ bằng code sẽ khớp hơn.
4. Nếu chịu đổi lời (mã đổi, phải duyệt lại): "định làm" có thể nói "sắp ra" (nguồn cho thấy chip đã làm, chưa công bố); "AI lớn hơn" chưa nói lớn hơn gì; câu 2 khá dài; người xem lớn tuổi có thể chưa biết Qualcomm là hãng nào (cần nguồn).
5. Dọn hồ sơ: `mo_dau_canh` trong `script.py` và phần đầu `research.md` ("chưa có script.py") đã cũ.

## Chưa kiểm được
Giọng đọc và cách đọc tên (Qualcomm, Amon, "ây ai", "xi i ô", MWC) vì chưa thu; âm thanh gốc của hội nghị; mốc cắt thật sau khi có giọng; video tiếng Việt cùng đề tài; chuyển động của bản dựng cuối (mới xem khung trích và `xem-thu.jpg`).

Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

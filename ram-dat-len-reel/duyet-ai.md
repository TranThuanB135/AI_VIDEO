Mã kịch bản: 63cc120805
Kết luận: ĐẠT
Người duyệt: Claude mây (subagent duyệt riêng, bối cảnh mới)

# Duyệt bản dựng vòng 2: ram-dat-len-reel (output/ram-dat-len-reel-20261221-4/ram-dat-len.mp4, 42,9 giây)

Ngày duyệt: 21/12/2026. Chỉ đọc và đo. Không sửa tệp nào ngoài tệp này, không chạy run.py, không tốn credit.
Vòng 1 (bản -3) kết luận SỬA vì CHẶN-1 (chú thích sai nguồn). Vòng này kiểm lại các chỗ đã sửa và tìm lỗi mới. **Không còn lỗi CHẶN.**

## 1. Mã kịch bản và lời đọc

- `check.py ../ram-dat-len-reel %TEMP%\doc_ram-dat-len --vert` in `mã kịch bản hiện tại: 63cc120805`, khớp `duyet.md`. Kết quả: ĐẠT 78, LƯU Ý 15, HỎNG 0. LƯU Ý thêm một mục so với vòng 1 là "mục chưa dùng trong kế hoạch: f_cho_doi" (đúng ý NÊN-3, không phải lỗi).
- `SAY` và lời kết trong `script.py` không đổi. Âm thanh bản -4 và bản -3 trùng md5 (`0177bc08…`), tức là không thu lại giọng, không tốn credit giọng.
- MP4 giao trùng md5 với `%TEMP%\doc_ram-dat-len\ram-dat-len-doc.mp4` (`a44ee985…`), nên phép đo của `check.py` là phép đo của bản giao.
- So từng khung bản -3 và bản -4 (ảnh xám 216x384): chỉ khác ở dải chữ to 25,0 đến 34,08 giây (đổi head) và hình ở 29,25 đến 31,67 giây (bỏ f_cho_doi, kéo dài r_wafer_ke). Mọi chỗ khác giống hệt bản -3 đã duyệt ở vòng 1.

## 2. title.txt

- Dòng 3 nay là: "IDC nói mỗi tấm wafer dành làm bộ nhớ cho chip AI Nvidia là một tấm điện thoại và laptop không còn để dùng." Tôi tự mở lại nguồn N2 (idc.com/?p=106609, "Global Memory Shortage Crisis…", ngày đăng December 18, 2025): "every wafer allocated to an HBM stack for an Nvidia GPU is a wafer denied to the LPDDR5X module…". Câu chú thích nói cả tấm wafer, ghi IDC là người nói, trùng nguyên văn lời đọc câu 4. **CHẶN-1 đã sửa.**
- Câu sau ("IDC dự báo … sớm nhất cũng phải nửa cuối năm 2028, nếu nguồn cung còn căng.") và câu chốt khớp N1, không đổi so với vòng 1.
- 375 ký tự, 2 hashtag. `fbcheck.py ../output/ram-dat-len-reel-20261221-4`: không có HỎNG (chỉ LƯU Ý tiêu đề 94 ký tự, như vòng 1). `title.txt` trong thư mục reel trùng md5 với bản giao.

## 3. Quét khung 24 đến 35 giây và chỗ nối wafer_ke → mc_ket

Khe thật (`kiem_chuyen_dong.py`, tổng đứng ước 0,10 giây): r_dat_lai 24,89–26,54; f_ke_thua 26,54–28,20; r_lac_dau 28,20–29,17; r_wafer_ke 29,17–31,38 (nguồn r_wafer.mp4 7,84–10,03); r_mc_ket 31,38–34,07.

- **Chênh từng khung** (24 fps, dải giữa khung bỏ chữ): không có đoạn nào dưới 0,5 từ 0,25 giây trở lên trong 24–35 giây. Chỗ thấp nhất: 31,33–31,42 giây (3 khung, mức 0,42–0,50) ở đuôi r_wafer_ke ngay trước chồng mờ; dưới ngưỡng, mắt khó thấy. Đuôi r_lac_dau 29,04–29,17 mức khoảng 1,0 (đã ghi ở vòng 1, nguồn thiếu 0,11 giây), không đổi.
- **Chỗ nối 31,38 giây** (đã xem 12 khung liền 31,21–31,67): wafer đứng gần yên khoảng 0,1 giây, chồng mờ sang hành lang máy chủ, đỉnh chênh 18,7 nằm trong lúc chồng mờ. Hai cảnh khác video gốc nên không cần liền mạch. Không nhảy cóc. Chỗ nối 29,17 giây (12 khung 28,96–29,42): cô gái chồng mờ sang wafer, bình thường.
- **Logo ngôi sao**: góc dưới phải 24–35 giây, mỗi 0,5 giây (22 ô): sạch.
- **Chữ đọc được trong hình AI**: hộp trên kệ trơn, nhãn giá trắng trơn, wafer và tủ máy chủ không chữ. Không thấy.
- **Cô gái**: r_dat_lai, f_ke_thua, r_lac_dau là cùng một người (tóc buộc thấp, tóc mai, áo len xám, áo thun trắng). r_wafer_ke và r_mc_ket không có người.
- `check.py`: không đứng hình từ 0,25 giây, chỗ nối cùng video gốc không tụt rồi vọt, khe được phủ.

## 4. Chữ to "Sớm nhất 2028"

Đã xem khung cắt vùng chữ to: "Sớm nhất **2028**" (2028 màu vàng), dấu đủ, không tràn, không chồng logo Dealy. Hiện mờ vào từ 24,9–25,0 giây và giữ tới 34,07 giây. Chữ "sớm nhất" nói rõ đây là mốc sớm nhất, không ghi như chắc chắn, đúng "not before … at the earliest" của IDC. **NÊN-1 đã sửa.**

## 5. Thẻ "Hẹn gặp lại"

Từ khoảng 41,7 giây chồng mờ sang nền xanh đậm, có logo Dealy và chữ "Hẹn gặp lại" ở giữa khung (đã xem các khung 41,85 / 42,1 / 42,5), rồi mờ về đen ở 42,85 giây. Không xin theo dõi. Giống bản -3, đạt.

## 6. Phụ đề (.srt)

Tệp `.srt` trùng từng byte với bản -3: 20 dòng, không chồng, không dòng nào dưới 0,3 giây. Nối các dòng lại thì đúng y `SHOW` cộng `show` của lời kết (đã so bằng máy). Mốc khớp giọng (giọng không đổi).

## 7. Lỗi mới

Không có lỗi mới. Phần hình chỉ đổi ở 29,25–31,67 giây và chữ to ở 25,0–34,08 giây; các chỗ đổi đã xem ở mục 3 và 4. `info.txt` vẫn nhắc BẬT nhãn "Thông tin về AI". `mo_dau_canh` nay ghi "phụ đề câu 1 từ 0,44 giây", đúng thực tế; `research.md` ghi N4 TrendForce là "KHÔNG DÙNG" (**NÊN-6 đã sửa**).

## Còn lại (không chặn)

| # | Mức | Ở đâu | Ghi chú |
|---|---|---|---|
| NÊN-2 | NÊN | 0–6,1 giây | Vẫn là một cảnh liền từ một video gốc (chưa làm). Không chặn |
| NÊN-3 | đã làm | 29,17–31,38 giây | Bỏ f_cho_doi, r_wafer_ke dài 2,21 giây. Hệ quả nhỏ: cảnh wafer trên giá này gần giống f_wafer_lui ở cuối (38,4–42,9), nên người xem thấy cùng một khung wafer hai lần trong khoảng 10 giây. Chấp nhận |
| NÊN-4 | NÊN (nhẹ) | 16,17 giây | Chưa làm (xung đột NÊN-3 như vòng 1 đã nói). Không chặn |
| NÊN-5 | NÊN (engine) | phụ đề | Thẻ phụ đề vẫn cắt ngang từ ghép ("công \| suất", "sản \| xuất", "rất \| mạnh."). Sửa ở engine sau |
| r_lac_dau | NÊN (nhẹ) | 29,04–29,17 giây | Nguồn thiếu 0,11 giây, như vòng 1; dưới ngưỡng 0,25 |
| Cần credit | — | — | Các mục 1–7 "Cần credit" của vòng 1 (lời chào "Hẹn gặp lại các bạn nhé." bằng giọng, giới thiệu IDC, câu 3, câu 7, chỗ bất ngờ muộn, "quý hai" không năm, hình câu 5) vẫn còn. Chủ quyết |

Kết luận cuối: **ĐẠT để đăng.** CHẶN-1 đã sửa đúng nguồn, NÊN-1, NÊN-3, NÊN-6 đã làm, không có lỗi mới, `check.py` và `fbcheck.py` 0 HỎNG. Khi đăng nhớ BẬT nhãn "Thông tin về AI". Chủ vẫn phải tự nghe cả bài (tôi không nghe được) và xem trên điện thoại.

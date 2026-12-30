# Việc trên máy cho reel whatsapp-hau-luong-tu (giao 30/12/2026)

Phần chữ đã viết: `research.md`, `script.py`, `kich-ban.md`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `title.txt` (phương án A, tạm). `de-tai.md` ĐẠT có điều kiện.
**Sửa 30/12/2026 theo duyệt vòng 1** (`duyet.md` SỬA, `doi-chieu-truoc.md` SỬA): lời đọc đổi (mã kịch bản mới), kế hoạch hình đổi (mã kế hoạch mới). **Phải duyệt vòng 2** (subagent riêng ghi lại `duyet.md` và `doi-chieu-truoc.md`) trước khi tạo clip hay thu giọng. Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng. **Không tạo clip nào khi `doi-chieu-truoc.md` chưa ĐẠT** (`check.py` chặn).

## 0. Trước khi chạy `tai_nguyen.py --tat-ca`: chép cảnh vẽ bằng code

Hai cảnh `wa_chat_khoa` (s_khoa, 1,9 giây) và `wa_chep_tu` (s_tu, 3,4 giây) nằm ở
`whatsapp-hau-luong-tu-reel/canh-de-xuat/whatsapp_hau_luong_tu.py`, đã chép giống hệt vào `doc/canh/whatsapp_hau_luong_tu.py` (sửa thì sửa cả hai). Xem thử:
`python mockup.py wa_chat_khoa ../whatsapp-hau-luong-tu-reel/build/_thu_khoa.png --at 0.8` và `python mockup.py wa_chep_tu ../whatsapp-hau-luong-tu-reel/build/_thu_tu.png --at 2.2` để xem một khung (đã thử khung trên máy mây: nền sáng, hình và chữ trong dải y 540 đến 1250, không đè chữ to của engine ở y 376 đến khoảng 470).
Tên hàm và hằng số đều có tiền tố `wa_`/`WA_`/`_wa_` để không trùng cảnh của reel khác (mockup.py exec mọi tệp trong cùng không gian tên).

## 1. Ảnh Commons (miễn phí, `tai_nguyen.py --tat-ca` tự tải)

| Khóa | Tệp Commons | Tác giả, giấy phép | URL tệp gốc |
|---|---|---|---|
| cm_tulanh (chưa rõ ảnh chụp hay hình dựng 3D: xem dưới bảng) | `File:Dilution Fridge with Quantum Processors Enclosed 008 8K.png` | OJB Quantum, CC BY 4.0 | https://upload.wikimedia.org/wikipedia/commons/9/9e/Dilution_Fridge_with_Quantum_Processors_Enclosed_008_8K.png |
| cm_ibm | `File:IBM Quantum System One.jpg` | OJB Quantum, CC BY 4.0 | https://upload.wikimedia.org/wikipedia/commons/9/91/IBM_Quantum_System_One.jpg |

Giấy phép lấy từ `chip/assets/credits.json` (do `fetch_media.py` đọc từ Commons); máy mây không mở được Commons nên `--du-hinh` chỉ báo LƯU Ý: chạy lại `python tai_nguyen.py ../whatsapp-hau-luong-tu-reel --du-hinh` trên máy chủ để kiểm giấy phép thật.
**cm_tulanh:** mở trang tệp trên Commons, đọc Summary và Categories: mô tả chép được chỉ ghi “dilution refrigerator ... Available in ~8K resolution”, không ghi “photo”, khổ vuông 7860×7860, có thể là hình dựng 3D. Là hình dựng thì vẫn dùng làm minh họa nhưng sửa `research.md` mục Hình thành "hình dựng 3D" và báo chủ; chủ muốn ảnh chụp thì thay một ảnh chụp tủ lạnh pha loãng CC BY hoặc PD (ghi đủ tên tệp, tác giả, giấy phép).
CC BY 4.0 dùng theo ngoại lệ chủ cho phép 18/12/2026: hai mục đã khai `"hien"` (cm_tulanh "Hình: OJB Quantum, Wikimedia Commons, CC BY 4.0", cm_ibm "Ảnh: OJB Quantum, Wikimedia Commons, CC BY 4.0") (dòng tên tác giả hiện trên hình khi ảnh lên màn hình). Nếu `--du-hinh` báo giấy phép khác (BY-SA) thì đổi ảnh, không dùng.
**cm_ibm:** mở xem ảnh. Nếu khung dọc đang dùng có chữ hoặc logo "IBM" thì sửa `frm`/`to` của cut `cm_ibm` trong `script.py` (hiện `[0.5, 0.5, 1.1]` → `[0.5, 0.45, 1.25]`) để chỉ còn phần lõi bên trong, bỏ chữ (điều kiện 9 của `de-tai.md`). Sửa `script.py` thì mã kịch bản đổi: duyệt lại.

## 2. Tạo clip AI (Gemini Pro; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../whatsapp-hau-luong-tu-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Nội dung | Đặt vào |
|---|---|---|
| g_dien_thoai.mp4 | 0 đến 1,8 tay gõ tin (hai ngón cái thấy rõ ở giữa khung ngay dưới bong bóng, bàn phím nhòe hẳn bên dưới); 1,8 đến 3,9 góc thấp bên cạnh bấm gửi; 3,9 đến 5,7 góc qua vai cuộc chat hai người; 5,7 đến 7,8 điện thoại đặt cạnh laptop mở cửa sổ chat trơn; 7,8 đến 10 máy nằm trên bàn (câu 3) | `whatsapp-hau-luong-tu-reel/assets/gemini/g_dien_thoai.mp4` |
| g_hop.mp4 | 0 đến 1,2 cận đưa thư vào hộp; 1,2 đến 3,3 cận mặt trước bấm ổ khóa đồng; 3,3 đến 6,8 cảnh trung góc bên gắn và bấm ổ khóa thứ hai; 6,8 đến 10 từ trên xuống hộp nằm yên | `whatsapp-hau-luong-tu-reel/assets/gemini/g_hop.mp4` |
| g_kho.mp4 | 0 đến 2,4 cảnh trung đặt hộp khóa lên kệ; 2,4 đến 4,5 góc thấp cả kệ cao, vệt nắng trượt, bụi bay, không cận ổ khóa; 4,5 đến 10 toàn kệ gần đứng yên (nền thẻ kết v_chot) | `whatsapp-hau-luong-tu-reel/assets/gemini/g_kho.mp4` |
| g_may_tinh.mp4 | 0 đến 1,5 máy tính bàn thường ban ngày, màn hình ổ khóa và thanh tiến độ gần trống; 1,5 đến 2,4 cận thanh nhích chậm; 2,4 đến 4,4 chạng vạng nhìn từ bên cửa sổ; 4,4 đến 10 màn hình sáng yên (nền thẻ v_giai, v_muon) | `whatsapp-hau-luong-tu-reel/assets/gemini/g_may_tinh.mp4` |

Cả 4 prompt có câu FRAMING: tay, ngón cái, màn hình và mọi vật quan trọng nằm trong 80% trên của khung, xa hai mép bên (15% đáy và hai mép bị cắt khi bỏ logo ngôi sao).

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm theo điều kiện của `de-tai.md`:
- **g_dien_thoai giây 0 đến 4 (3 giây đầu của reel, điều kiện 7, 8):** giây 0 đến 1,8 hai ngón cái phải thấy rõ ở giữa khung ngay dưới bong bóng (sau khi cắt 14% đáy và hai mép để bỏ logo Gemini vẫn còn trọn hai ngón cái), bàn phím nhòe hẳn, không thấy phím có chữ; ngón cái nằm sát đáy hay bị cắt mất, hoặc có chữ cái méo thì báo, không dùng; màn hình sáng, bong bóng chỉ màu trắng và xám, nền trơn; **không** bong bóng xanh lá, **không** nền hoa văn, **không** thanh trên có tên và ảnh đại diện, **không** logo. AI tự vẽ ổ khóa lên màn hình thì vẫn dùng được nếu không giống biểu tượng của app nào (ổ khóa chính thức chèn bằng code ở s_khoa); có chữ đọc được thì báo.
- **Mọi clip (điều kiện 5, 9, 10):** không người trùm mũ, mặt nạ, đầu lâu, mã xanh chạy, đèn báo động đỏ; không hình máy tính lượng tử nào do AI vẽ.
- Không logo, không chữ đọc được trên hộp, ổ khóa, màn hình; tay đủ ngón; màn hình đang dùng phải sáng.
Ghi kết quả vào `gemini-tai-ve.md` (giống `pin-silicon-carbon-reel/gemini-tai-ve.md`). Không đính ảnh tham chiếu (reel này không có nhân vật Nhi, Khoa).

## 3. Dựng (dây chuyền `video-ngan` mục 6)

```
cd doc
python tai_nguyen.py ../whatsapp-hau-luong-tu-reel --du-hinh       # kiểm giấy phép Commons trên máy có mạng
python tai_nguyen.py ../whatsapp-hau-luong-tu-reel --tat-ca        # cắt logo Gemini, cắt từng khóa, dựng s_khoa, s_tu, tải 2 ảnh Commons; rồi MỞ assets/_sheet.jpg
python preview.py ../whatsapp-hau-luong-tu-reel --video
python check.py ../whatsapp-hau-luong-tu-reel
python run.py ../whatsapp-hau-luong-tu-reel --only audio           # giọng 11max Cừu Ngộ Đạo, TỐN CREDIT; run.py chặn nếu duyet.md chưa ĐẠT
python kiem_chuyen_dong.py ../whatsapp-hau-luong-tu-reel
python phu_hinh.py ../whatsapp-hau-luong-tu-reel                   # thẻ chữ v_giai, v_muon, v_chot chồng lên nền (cần timeline.json)
python run.py ../whatsapp-hau-luong-tu-reel --only srt
python run.py ../whatsapp-hau-luong-tu-reel --only video
python run.py ../whatsapp-hau-luong-tu-reel --only check
python khop_hinh.py ../whatsapp-hau-luong-tu-reel                  # rồi subagent riêng duyệt khớp hình, ghi khop-hinh.md
python run.py ../whatsapp-hau-luong-tu-reel --only deliver
```

Khi đăng bật nhãn "Thông tin về AI" của Facebook (có hình AI giống thật).

## Lưu ý riêng reel này
- **Phát âm:** lời đọc có "WhatsApp" (3 lần) và "Meta" (1 lần); `doc/phat_am.json` đã có `"WhatsApp": "oát xáp"`, `"Meta": "mê ta"` (thêm 30/12/2026, chưa nghe thử): nghe bản thu đầu.
- Đoạn giây mỗi khóa tính theo khe ước thật (số tiếng × 0,296 giây cộng ngắt, khoảng lặng đầu 0,4, giữa mục 0,6, cuối phim 1,2; hình cuối chuỗi khai thêm 0,3 giây đuôi cho chồng mờ). Sau khi thu giọng, chạy `kiem_chuyen_dong.py`: lệch thì để `xep_lien` sửa tu/den, không tạo lại clip.
- Câu 8 (chào) dùng `b_chao` 3,2 giây (g_hop 6,8 đến 10): khe ước 3,0 giây gồm 1,2 giây lặng cuối phim.
- `g_kho.mp4` giây 4,5 đến 10 và `g_may_tinh.mp4` giây 4,4 đến 10 làm nền thẻ chữ (tối, nhòe): nếu AI vẽ thêm người hay chữ ở đoạn này thì báo lại.
- `phu` của `v_chot` chiếu nền chậm 1,2 lần (`cham`), `v_giai` và `v_muon` 1,0 (không chậm).
- Hai hình vẽ bằng code (s_khoa, s_tu) là trần 1-2 cảnh code mỗi reel; không thêm cảnh code nào khác.

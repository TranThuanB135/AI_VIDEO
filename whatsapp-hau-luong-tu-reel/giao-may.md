# Việc trên máy cho reel whatsapp-hau-luong-tu (giao 30/12/2026)

Phần chữ đã viết: `research.md`, `script.py`, `kich-ban.md`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `title.txt` (phương án A, tạm). `de-tai.md` ĐẠT có điều kiện.
**CHƯA duyệt:** chưa có `duyet.md` (subagent duyệt riêng ghi) và `doi-chieu-truoc.md` (subagent duyệt kế hoạch hình ghi; bảng để duyệt là `doi-chieu-truoc-bang.md`). Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng. **Không tạo clip nào khi `doi-chieu-truoc.md` chưa ĐẠT** (`check.py` chặn).

## 0. Trước khi chạy `tai_nguyen.py --tat-ca`: chép cảnh vẽ bằng code

Người viết không sửa thư mục dùng chung `doc/canh/`. Hai cảnh `wa_chat_khoa` (s_khoa) và `wa_chep_tu` (s_tu) nằm ở
`whatsapp-hau-luong-tu-reel/canh-de-xuat/whatsapp_hau_luong_tu.py`. Trên máy chủ chép thành `doc/canh/whatsapp_hau_luong_tu.py`, rồi
`python mockup.py wa_chat_khoa ../whatsapp-hau-luong-tu-reel/build/_thu_khoa.png --at 1.5` và `python mockup.py wa_chep_tu ../whatsapp-hau-luong-tu-reel/build/_thu_tu.png --at 2.2` để xem một khung (đã thử khung trên máy mây: nền sáng khoảng 230/255, chữ trong dải y 420 đến 1250).
Tên hàm và hằng số đều có tiền tố `wa_`/`WA_`/`_wa_` để không trùng cảnh của reel khác (mockup.py exec mọi tệp trong cùng không gian tên).

## 1. Ảnh Commons (miễn phí, `tai_nguyen.py --tat-ca` tự tải)

| Khóa | Tệp Commons | Tác giả, giấy phép | URL tệp gốc |
|---|---|---|---|
| cm_tulanh | `File:Dilution Fridge with Quantum Processors Enclosed 008 8K.png` | OJB Quantum, CC BY 4.0 | https://upload.wikimedia.org/wikipedia/commons/9/9e/Dilution_Fridge_with_Quantum_Processors_Enclosed_008_8K.png |
| cm_ibm | `File:IBM Quantum System One.jpg` | OJB Quantum, CC BY 4.0 | https://upload.wikimedia.org/wikipedia/commons/9/91/IBM_Quantum_System_One.jpg |

Giấy phép lấy từ `chip/assets/credits.json` (do `fetch_media.py` đọc từ Commons); máy mây không mở được Commons nên `--du-hinh` chỉ báo LƯU Ý: chạy lại `python tai_nguyen.py ../whatsapp-hau-luong-tu-reel --du-hinh` trên máy chủ để kiểm giấy phép thật.
CC BY 4.0 dùng theo ngoại lệ chủ cho phép 18/12/2026: hai mục đã khai `"hien": "Ảnh: OJB Quantum, Wikimedia Commons, CC BY 4.0"` (dòng tên tác giả hiện trên hình khi ảnh lên màn hình). Nếu `--du-hinh` báo giấy phép khác (BY-SA) thì đổi ảnh, không dùng.
**cm_ibm:** mở xem ảnh. Nếu khung dọc đang dùng có chữ hoặc logo "IBM" thì sửa `frm`/`to` của cut `cm_ibm` trong `script.py` (hiện `[0.5, 0.5, 1.1]` → `[0.5, 0.45, 1.25]`) để chỉ còn phần lõi bên trong, bỏ chữ (điều kiện 9 của `de-tai.md`). Sửa `script.py` thì mã kịch bản đổi: duyệt lại.

## 2. Tạo clip AI (Gemini Pro; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../whatsapp-hau-luong-tu-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Nội dung | Đặt vào |
|---|---|---|
| g_dien_thoai.mp4 | tay gõ và gửi tin trên điện thoại trơn, bong bóng trắng và xám trung tính; góc qua vai cuộc chat hai người; điện thoại cạnh laptop mở cửa sổ chat trơn; máy nằm yên (nền thẻ kết) | `whatsapp-hau-luong-tu-reel/assets/gemini/g_dien_thoai.mp4` |
| g_hop.mp4 | gấp lá thư vào hộp thép trơn, bấm ổ khóa đồng; gắn thêm ổ khóa thép thứ hai; hai ổ khóa; nhìn từ trên xuống hộp nằm yên | `whatsapp-hau-luong-tu-reel/assets/gemini/g_hop.mp4` |
| g_kho.mp4 | phòng lưu trữ: đặt hộp khóa lên kệ; lướt dọc hàng hộp khóa; cận bụi trên ổ khóa; lối đi giữa kệ (nền thẻ) | `whatsapp-hau-luong-tu-reel/assets/gemini/g_kho.mp4` |
| g_may_tinh.mp4 | máy tính bàn thường, màn hình ổ khóa và thanh tiến độ gần trống; cận thanh nhích chậm; đêm xuống nhìn từ bên cửa sổ; màn hình sáng yên (nền thẻ) | `whatsapp-hau-luong-tu-reel/assets/gemini/g_may_tinh.mp4` |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm theo điều kiện của `de-tai.md`:
- **g_dien_thoai giây 0 đến 4 (3 giây đầu của reel, điều kiện 7, 8):** màn hình sáng, bong bóng chỉ màu trắng và xám, nền trơn; **không** bong bóng xanh lá, **không** nền hoa văn, **không** thanh trên có tên và ảnh đại diện, **không** logo. AI tự vẽ ổ khóa lên màn hình thì vẫn dùng được nếu không giống biểu tượng của app nào (ổ khóa chính thức chèn bằng code ở s_khoa); có chữ đọc được thì báo.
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
- **Phát âm (đề xuất, người viết không sửa `doc/phat_am.json` dùng chung):** lời đọc có "WhatsApp" (2 lần) và "Meta" (1 lần), từ điển chưa có. Đề xuất thêm `"WhatsApp": "oát xáp"`, `"Meta": "mê ta"` trước khi thu giọng, hoặc nghe bản thu đầu rồi quyết.
- Câu 8 (chào) dùng `b_chao` 1,8 giây (g_hop 8,2 đến 10): khe chào thật thường khoảng 1,8 đến 2,1 giây; nếu `kiem_chuyen_dong.py` báo thiếu thì dời `b_kep` sớm hơn (6,6 đến 8,0) cho `b_chao` từ 8,0, không thu lại giọng.
- `g_kho.mp4` giây 7,5 đến 10 và `g_may_tinh.mp4` giây 7,4 đến 10 làm nền thẻ chữ (tối, nhòe): nếu AI vẽ thêm người hay chữ ở đoạn này thì báo lại.
- `phu` của `v_chot` chiếu nền chậm 2,2 lần (`cham`), `v_muon` 1,6, `v_giai` 1,2: nền chỉ có 2 đến 2,6 giây; xem có "dựt" không sau khi dựng.
- Hai hình vẽ bằng code (s_khoa, s_tu) là trần 1-2 cảnh code mỗi reel; không thêm cảnh code nào khác.

# Việc trên máy cho reel cam-bien-1-inch (giao 30/12/2026)

Sửa vòng 3 kế hoạch hình (30/12/2026) theo `doi-chieu-truoc.md` vòng 3: k_ong đặt mốc theo khe thật, phần dư dồn về cuối (d_may 0-2,2, d_kinh 2,2-3,7, d_ong 3,7-6,0 thấy trọn chiều dài ống thủy tinh, d_mat 6,0-10); câu FRAMING của k_chip, k_ong chỉ nhắc vật có trong cảnh (không điện thoại, k_ong không tay); a_cum 4,2-6,8, a_nhac 6,8-10. Lời đọc không đổi (mã kịch bản 8302c6e0d5). Phải duyệt lại kế hoạch hình.

Sửa vòng 2 kế hoạch hình (30/12/2026) theo `doi-chieu-truoc.md` vòng 2: bỏ ảnh Commons cm_vidicon (CC BY-SA 3.0), k_ong phủ cả câu 4 (d_kinh 3,0-5,2, d_ong 5,2-7,6); nền thẻ v_hpu từ giây 7,4 của k_dem, chậm 2,5 lần; ảnh Samsung c_hpu là vật hình thấu kính phát sáng, không phải chip; a_cum 4,2-7,2, a_nhac 7,2-10; thêm câu FRAMING vào 4 prompt Gemini. Lời đọc không đổi (mã kịch bản 8302c6e0d5). Phải duyệt lại kế hoạch hình.

Sửa vòng 1 (30/12/2026) theo `duyet.md` và `doi-chieu-truoc.md` vòng 1: lời câu 3, 4, 6, 7; bỏ chữ to bốn beat; k_ong viết lại; nền thẻ Samsung chuyển sang k_dem; bỏ thẻ v_mm; chia lại tu/den cả 4 clip. Phải duyệt lại cả kịch bản và kế hoạch hình.

Phần chữ đã viết: `de-tai.md` ĐẠT (có điều kiện), `research.md`, `script.py`, `kich-ban.md`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `title.txt` (phương án B, tạm). Kịch bản đã duyệt (`duyet.md` ĐẠT, mã kịch bản 8302c6e0d5). Kế hoạch hình phải có `doi-chieu-truoc.md` ĐẠT với mã kế hoạch hiện tại (bảng để duyệt là `doi-chieu-truoc-bang.md`), do subagent riêng duyệt; chưa ĐẠT thì không tạo clip, không thu giọng. Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng.

## 0. Việc phải làm trước (tệp dùng chung, người viết không được sửa khi hai reel khác đang làm song song)

1. Cảnh vẽ bằng code: `cam-bien-1-inch-reel/canh-cam-bien-1-inch.py` đã chép thành `doc/canh/cam_bien_1inch.py` (hai tệp giống hệt, sửa vòng 1: nhãn "1 inch" cuối thanh so, nhãn "phần thu hình: chéo khoảng 2/3"; tên hàm, biến có tiền tố `_cb`, cảnh `cb_khung`, `cb_ong`). Sau đó `python mockup.py --list` phải thấy hai cảnh; `check.py` hết hai LƯU Ý "cảnh chưa có". Đã dựng thử khung trên máy mây: chữ không đè nhau, nằm trong dải y 420-1250.
2. (Đã có trong `doc/phat_am.json`.) Sau sửa vòng 1 lời đọc không còn đọc "ISOCELL HPU"; "RX100" viết thẳng trong `say` là "a ích một trăm". Nghe lại "inch", "camera", "a ích một trăm" ở lần thu đầu.

## 1. Tải ảnh thật

| Khóa | Tệp tải | Đặt vào | Giấy phép, việc phải kiểm |
|---|---|---|---|
| c_hpu | Ảnh key visual của trang Samsung: https://image.semiconductor.samsung.com/image/samsung/p6/semiconductor/products/image-sensor/mobile-image-sensor/isocell-hpu/imagesensor-isocellhpu-kv-pc.png (trang: https://semiconductor.samsung.com/image-sensor/mobile-image-sensor/isocell-hpu/) | `cam-bien-1-inch-reel/assets/chup/hpu_kv.png` | Trang không ghi điều khoản dùng ảnh (“Copyright© Samsung. All rights reserved.”), dùng như ảnh sản phẩm chính thức của hãng, giống các reel trước dùng ảnh newsroom. **Mở xem trước**: chỉnh `khung` / `khung_den` (px của ảnh) để khung cắt chứa trọn vật hình thấu kính phát sáng, không chữ (`co_chu: false`). Chữ chiếm khung mà cắt không hết thì báo lại, không dùng ảnh khác của trang khi chưa duyệt. |

## 2. Tạo clip AI (Gemini Pro trước; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../cam-bien-1-inch-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Nội dung | Đặt vào |
|---|---|---|
| k_thuoc.mp4 | thước thép chỉ vạch mm (không chữ số) đặt cạnh cụm camera lớn của điện thoại trơn úp lưng; lướt dọc vạch; cầm máy xoay; rút thước đi | `cam-bien-1-inch-reel/assets/gemini/k_thuoc.mp4` |
| k_chip.mp4 | phòng thí nghiệm: nhíp gắp chip cảm biến trơn; giơ lên nghiêng thấy ánh cầu vồng; đặt xuống tấm lót đen; chip nằm yên (nền thẻ) | `cam-bien-1-inch-reel/assets/gemini/k_chip.mp4` |
| k_ong.mp4 | máy quay truyền hình cổ không nhãn trên chân đế (lướt dọc toàn thân, rồi cận ống kính lớn); nghiêng xuống bàn: góc ba phần tư thấy trọn chiều dài ống thủy tinh nằm trên bàn gỗ, rồi nhìn thẳng đầu ống, thấy trọn vành ngoài, đẩy vào chậm, vành ống trọn trong khung tới hết clip. Không người, không tay, không điện thoại | `cam-bien-1-inch-reel/assets/gemini/k_ong.mp4` |
| k_dem.mp4 | quán vỉa hè ban đêm: hai điện thoại trơn hiện hai ảnh phố đêm; tay giơ máy chụp phố; đèn phố nhòe không điện thoại (nền thẻ chữ Samsung câu 6) | `cam-bien-1-inch-reel/assets/gemini/k_dem.mp4` |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm không logo, không chữ đọc được, tay đủ ngón, màn hình đang dùng phải sáng. Ghi kết quả vào `gemini-tai-ve.md` (giống `pin-silicon-carbon-reel/gemini-tai-ve.md`). Không đính ảnh tham chiếu nhân vật (reel này không có nhân vật).

## 3. Dựng (dây chuyền `video-ngan` mục 6)

```
cd doc
python tai_nguyen.py ../cam-bien-1-inch-reel --tat-ca      # cắt logo Gemini, cắt từng khóa, dựng hai sơ đồ code; rồi MỞ assets/_sheet.jpg
python preview.py ../cam-bien-1-inch-reel --video
python check.py ../cam-bien-1-inch-reel
python run.py ../cam-bien-1-inch-reel --only audio          # giọng 11max Cừu Ngộ Đạo, TỐN CREDIT; chỉ sau duyet.md ĐẠT
python kiem_chuyen_dong.py ../cam-bien-1-inch-reel
python phu_hinh.py ../cam-bien-1-inch-reel                  # thẻ chữ v_sony, v_hpu chồng lên nền (cần timeline.json)
python run.py ../cam-bien-1-inch-reel --only srt
python run.py ../cam-bien-1-inch-reel --only video
python run.py ../cam-bien-1-inch-reel --only check
python khop_hinh.py ../cam-bien-1-inch-reel                 # rồi subagent riêng duyệt khớp hình, ghi khop-hinh.md
python run.py ../cam-bien-1-inch-reel --only deliver
```

Mọi prompt Gemini có câu FRAMING: vật quan trọng nằm trong 80% trên của khung, xa hai mép bên, vì 15% đáy và hai mép bị cắt khi bỏ logo ngôi sao. Xem khung: thứ quan trọng nằm sát đáy hay sát mép thì báo lại.

Khi đăng bật nhãn "Thông tin về AI" của Facebook.

## Lưu ý riêng reel này

- `k_thuoc.mp4` (giây 0 của reel): thước KHÔNG được có chữ số (điều kiện 6). AI vẽ số lên thước thì không dùng đoạn đó, báo lại (tạo lại tốn lượt).
- `k_chip.mp4`: chip phải trơn, không chữ, không logo (điều kiện 10). Clip này không được dùng ở câu nói về Samsung (điều kiện 9).
- `k_ong.mp4`: ống và máy quay cổ không chữ, không nhãn hãng, không năm (điều kiện 8, 2). Máy quay cổ thật thường có bảng tên hãng: AI vẽ bảng tên hay chữ thì không dùng đoạn đó, báo lại. Không còn dùng làm nền thẻ. Câu 4 nay chỉ dùng clip này (ảnh Commons `File:Vidicon tube.jpg` đã bỏ vì CC BY-SA 3.0: **không tải**): d_may 0-2,2, d_kinh 2,2-3,7 (cận ống kính), d_ong 3,7-6,0 (nghiêng xuống, thấy trọn chiều dài ống thủy tinh, vế "dùng ống thu hình bằng thủy tinh"), d_mat 6,0-10 (nhìn thẳng đầu ống; khoảng 2 giây cuối là lề). (Vòng 2: người duyệt ghi một khóa d_kinh 3,0-7,6; tách hai khóa đúng mốc SEGMENTS vì bỏ ảnh Commons làm `check.py` HỎNG nhịp cắt.) Ước dùng thật khoảng 7,8 đến 8,3 giây; khoảng 1,5 đến 2,0 giây cuối (đuôi d_mat, đẩy vào chậm, vành ống vẫn trọn trong khung) là lề, không gán cảnh khác vì không câu nào thiếu hình; sau `kiem_chuyen_dong.py --xep-lien` phần này nằm cuối clip, không đứng hình. Mốc SEGMENTS đã đặt sát khe ước nên sau `--xep-lien` d_ong vẫn rơi vào đoạn thấy thân ống (từ 4,1), d_mat vào đoạn nhìn thẳng đầu ống: khi xem clip, kiểm khung giữa d_ong là ống thủy tinh (không phải ống kính máy quay); Gemini lệch mốc thì dời tu/den nối tiếp cho đúng, không tạo lại.
- `k_dem.mp4`: e_chup 4,1-7,4 (đuôi 6,6-7,4 là lúc hạ máy, phần lề); giây 7,4-10 (đèn phố nhòe) làm nền thẻ chữ Samsung câu 6 (chiếu chậm `cham` 2,5): nếu còn thấy điện thoại hay AI vẽ chip thì báo lại (điều kiện 9).
- Thẻ `v_sony` chiếu nền `k_chip.mp4` từ giây 5,5 chậm 2,1 lần; thẻ `v_hpu` chiếu nền `k_dem.mp4` từ giây 7,4 chậm 2,5 lần (có nội suy khung). Khe thật sau khi thu giọng có thể khác: `kiem_chuyen_dong.py` báo thì xếp lại tu/den, không thu lại giọng.
- Trang Samsung có dòng mẫu “As of July 31, 2025, this page is no longer available” mâu thuẫn với ngày đăng 28/12/2026: mở lại trang trước khi tải ảnh.

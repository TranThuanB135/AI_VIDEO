# Việc trên máy cho reel cam-bien-1-inch (giao 30/12/2026)

Sửa vòng 1 (30/12/2026) theo `duyet.md` và `doi-chieu-truoc.md` vòng 1: lời câu 3, 4, 6, 7; bỏ chữ to bốn beat; k_ong viết lại; nền thẻ Samsung chuyển sang k_dem; bỏ thẻ v_mm; chia lại tu/den cả 4 clip. Phải duyệt lại cả kịch bản và kế hoạch hình.

Phần chữ đã viết: `de-tai.md` ĐẠT (có điều kiện), `research.md`, `script.py`, `kich-ban.md`, `tai-nguyen.json`, `tieu-de-de-xuat.md`, `title.txt` (phương án B, tạm). **Chưa duyệt kịch bản** (`duyet.md` chưa có), **chưa duyệt kế hoạch hình** (`doi-chieu-truoc.md` chưa có; bảng để duyệt là `doi-chieu-truoc-bang.md`). Hai bước duyệt này do subagent riêng làm trước; chưa ĐẠT thì không tạo clip, không thu giọng. Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng.

## 0. Việc phải làm trước (tệp dùng chung, người viết không được sửa khi hai reel khác đang làm song song)

1. Cảnh vẽ bằng code: `cam-bien-1-inch-reel/canh-cam-bien-1-inch.py` đã chép thành `doc/canh/cam_bien_1inch.py` (hai tệp giống hệt, sửa vòng 1: nhãn "1 inch" cuối thanh so, nhãn "phần thu hình: chéo khoảng 2/3"; tên hàm, biến có tiền tố `_cb`, cảnh `cb_khung`, `cb_ong`). Sau đó `python mockup.py --list` phải thấy hai cảnh; `check.py` hết hai LƯU Ý "cảnh chưa có". Đã dựng thử khung trên máy mây: chữ không đè nhau, nằm trong dải y 420-1250.
2. (Đã có trong `doc/phat_am.json`.) Sau sửa vòng 1 lời đọc không còn đọc "ISOCELL HPU"; "RX100" viết thẳng trong `say` là "a ích một trăm". Nghe lại "inch", "camera", "a ích một trăm" ở lần thu đầu.

## 1. Tải ảnh thật

| Khóa | Tệp tải | Đặt vào | Giấy phép, việc phải kiểm |
|---|---|---|---|
| cm_vidicon | Commons `File:Vidicon tube.jpg` (https://commons.wikimedia.org/wiki/File:Vidicon_tube.jpg, tệp Wikipedia "Video camera tube" dùng) | `tai_nguyen.py --tat-ca` tự tải theo `"file"` | **Máy mây không mở được trang tệp (proxy chặn Commons), chưa biết tác giả và giấy phép.** Mở trang tệp, đọc giấy phép: chỉ dùng nếu phạm vi công cộng hoặc CC0. CC BY hay CC BY-SA thì KHÔNG dùng (luật không ảnh CC BY/BY-SA): bỏ cut `cm_vidicon` ở câu 4 theo `du_phong` trong `tai-nguyen.json`, báo lại để duyệt kế hoạch lại. Mở xem: ảnh phải là ống vidicon thật, không chữ to, không logo. |
| c_hpu | Ảnh key visual của trang Samsung: https://image.semiconductor.samsung.com/image/samsung/p6/semiconductor/products/image-sensor/mobile-image-sensor/isocell-hpu/imagesensor-isocellhpu-kv-pc.png (trang: https://semiconductor.samsung.com/image-sensor/mobile-image-sensor/isocell-hpu/) | `cam-bien-1-inch-reel/assets/chup/hpu_kv.png` | Trang không ghi điều khoản dùng ảnh (“Copyright© Samsung. All rights reserved.”), dùng như ảnh sản phẩm chính thức của hãng, giống các reel trước dùng ảnh newsroom. **Mở xem trước**: chỉnh `khung` / `khung_den` (px của ảnh) để khung cắt chỉ chứa con chip, không chữ (`co_chu: false`). Ảnh không có con chip rõ hoặc chữ chiếm khung thì báo lại, không dùng ảnh khác của trang khi chưa duyệt. |

## 2. Tạo clip AI (Gemini Pro trước; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../cam-bien-1-inch-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Nội dung | Đặt vào |
|---|---|---|
| k_thuoc.mp4 | thước thép chỉ vạch mm (không chữ số) đặt cạnh cụm camera lớn của điện thoại trơn úp lưng; lướt dọc vạch; cầm máy xoay; rút thước đi | `cam-bien-1-inch-reel/assets/gemini/k_thuoc.mp4` |
| k_chip.mp4 | phòng thí nghiệm: nhíp gắp chip cảm biến trơn; giơ lên nghiêng thấy ánh cầu vồng; đặt xuống tấm lót đen; chip nằm yên (nền thẻ) | `cam-bien-1-inch-reel/assets/gemini/k_chip.mp4` |
| k_ong.mp4 | máy quay truyền hình cổ không nhãn trên chân đế (lướt dọc toàn thân, rồi cận ống kính lớn); nghiêng xuống bàn: nhìn thẳng đầu ống thủy tinh nằm trên bàn gỗ, thấy trọn vành ngoài, đẩy vào chậm. Không người, không tay, không điện thoại | `cam-bien-1-inch-reel/assets/gemini/k_ong.mp4` |
| k_dem.mp4 | quán vỉa hè ban đêm: hai điện thoại trơn hiện hai ảnh phố đêm; tay giơ máy chụp phố; đèn phố nhòe không điện thoại (nền thẻ chữ Samsung câu 6) | `cam-bien-1-inch-reel/assets/gemini/k_dem.mp4` |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm không logo, không chữ đọc được, tay đủ ngón, màn hình đang dùng phải sáng. Ghi kết quả vào `gemini-tai-ve.md` (giống `pin-silicon-carbon-reel/gemini-tai-ve.md`). Không đính ảnh tham chiếu nhân vật (reel này không có nhân vật).

## 3. Dựng (dây chuyền `video-ngan` mục 6)

```
cd doc
python tai_nguyen.py ../cam-bien-1-inch-reel --tat-ca      # cắt logo Gemini, cắt từng khóa, dựng hai sơ đồ code, tải Commons; rồi MỞ assets/_sheet.jpg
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

Khi đăng bật nhãn "Thông tin về AI" của Facebook.

## Lưu ý riêng reel này

- `k_thuoc.mp4` (giây 0 của reel): thước KHÔNG được có chữ số (điều kiện 6). AI vẽ số lên thước thì không dùng đoạn đó, báo lại (tạo lại tốn lượt).
- `k_chip.mp4`: chip phải trơn, không chữ, không logo (điều kiện 10). Clip này không được dùng ở câu nói về Samsung (điều kiện 9).
- `k_ong.mp4`: ống và máy quay cổ không chữ, không nhãn hãng, không năm (điều kiện 8, 2). Máy quay cổ thật thường có bảng tên hãng: AI vẽ bảng tên hay chữ thì không dùng đoạn đó, báo lại. Không còn dùng làm nền thẻ.
- `k_dem.mp4`: giây 6,6-10 (đèn phố nhòe) làm nền thẻ chữ Samsung câu 6 (chiếu chậm `cham` 2,15): nếu còn thấy điện thoại hay AI vẽ chip thì báo lại (điều kiện 9).
- Thẻ `v_sony` chiếu nền `k_chip.mp4` từ giây 5,5 chậm 2,1 lần; thẻ `v_hpu` chiếu nền `k_dem.mp4` từ giây 6,6 chậm 2,15 lần (có nội suy khung). Khe thật sau khi thu giọng có thể khác: `kiem_chuyen_dong.py` báo thì xếp lại tu/den, không thu lại giọng.
- Trang Samsung có dòng mẫu “As of July 31, 2025, this page is no longer available” mâu thuẫn với ngày đăng 28/12/2026: mở lại trang trước khi tải ảnh.

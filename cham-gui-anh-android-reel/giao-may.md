# Việc trên máy cho reel cham-gui-anh-android (giao 29/12/2026)

Phần chữ đã xong và đã duyệt: `de-tai.md` ĐẠT, `duyet.md` ĐẠT (mã kịch bản khớp), `doi-chieu-truoc.md` ĐẠT (mã kế hoạch khớp). Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng.

## 1. Tạo clip AI (Gemini Pro trước; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../cham-gui-anh-android-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Đặt vào |
|---|---|
| c_cham.mp4 | `cham-gui-anh-android-reel/assets/gemini/c_cham.mp4` |
| c_thu.mp4 | `cham-gui-anh-android-reel/assets/gemini/c_thu.mp4` |
| c_the.mp4 | `cham-gui-anh-android-reel/assets/gemini/c_the.mp4` |
| c_quan.mp4 | `cham-gui-anh-android-reel/assets/gemini/c_quan.mp4` |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm không logo, không chữ đọc được, tay đủ ngón, màn hình đang dùng phải sáng. Ghi kết quả vào `gemini-tai-ve.md` (giống `tiktok-eu-phat-reel/gemini-tai-ve.md`).
Không đính ảnh tham chiếu nhân vật trong Gemini (bài học reel TikTok 22/12/2026: ảnh đính kèm bị dùng làm khung đầu); chỉ dùng mô tả mặt, tóc, bộ đồ trong prompt.

## 2. Dựng (dây chuyền `video-ngan` mục 6)

```
cd doc
python tai_nguyen.py ../cham-gui-anh-android-reel --tat-ca      # cắt logo Gemini, cắt từng khóa, dựng sơ đồ code; rồi MỞ assets/_sheet.jpg
python preview.py ../cham-gui-anh-android-reel --video
python check.py ../cham-gui-anh-android-reel
python run.py ../cham-gui-anh-android-reel --only audio          # giọng 11max Cừu Ngộ Đạo, TỐN CREDIT
python kiem_chuyen_dong.py ../cham-gui-anh-android-reel
python phu_hinh.py ../cham-gui-anh-android-reel                  # thẻ chữ chồng lên nền (cần timeline.json)
python run.py ../cham-gui-anh-android-reel --only srt
python run.py ../cham-gui-anh-android-reel --only video
python run.py ../cham-gui-anh-android-reel --only check
python khop_hinh.py ../cham-gui-anh-android-reel                 # rồi subagent riêng duyệt khớp hình, ghi khop-hinh.md
python run.py ../cham-gui-anh-android-reel --only deliver
```

Nghe lại các chữ phát âm mới thêm (`doc/phat_am.json` 29/12/2026: MB, mAh, Forum) ở lần thu đầu. Khi đăng bật nhãn "Thông tin về AI" của Facebook.

## Lưu ý riêng reel này (gợi ý không chặn của người duyệt vòng 2)
- `c_quan.mp4` có Nhi và Khoa: bộ đồ riêng reel này (Nhi cardigan len gân hồng đất ngoài áo hai dây kem; Khoa sơ mi oxford xanh nhạt xắn tay), không nhép miệng.
- `c_thu.mp4` giây 0 đến 2,4 (mở khóa): khe thật có thể chỉ khoảng 0,6 đến 1 giây; màn hình khóa không được có đồng hồ số.
- Sau khi có giọng, nếu sơ đồ `cg_noi` hiện Wi-Fi sớm hay muộn so với lời câu 5 thì chỉnh thời điểm trong `doc/canh/cham_gui_anh.py` (không đổi mã kế hoạch).

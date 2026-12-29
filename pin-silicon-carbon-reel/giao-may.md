# Việc trên máy cho reel pin-silicon-carbon (giao 29/12/2026)

Phần chữ đã xong và đã duyệt: `de-tai.md` ĐẠT, `duyet.md` ĐẠT (mã kịch bản khớp), `doi-chieu-truoc.md` ĐẠT (mã kế hoạch khớp). Chưa tạo clip, chưa thu giọng, chưa dựng, chưa đăng.

## 1. Tạo clip AI (Gemini Pro trước; hết lượt thì Google Flow, tối đa 90 credit mỗi ngày, quy định `video-ngan/references/quy-dinh-ai-hinh-video.md`)

In prompt: `python tai_nguyen.py ../pin-silicon-carbon-reel --gemini` (mỗi khóa in cùng prompt của tệp nó thuộc về; mỗi tệp chỉ tạo MỘT lần).

| Tệp cần tạo (10 giây, dọc 9:16) | Đặt vào |
|---|---|
| p_may.mp4 | `pin-silicon-carbon-reel/assets/gemini/p_may.mp4` |
| p_lab.mp4 | `pin-silicon-carbon-reel/assets/gemini/p_lab.mp4` |
| p_bot.mp4 | `pin-silicon-carbon-reel/assets/gemini/p_bot.mp4` |
| p_bb.mp4 | `pin-silicon-carbon-reel/assets/gemini/p_bb.mp4` |

Sau khi tải: xem từng giây so với SEGMENTS trong prompt, kiểm không logo, không chữ đọc được, tay đủ ngón, màn hình đang dùng phải sáng. Ghi kết quả vào `gemini-tai-ve.md` (giống `tiktok-eu-phat-reel/gemini-tai-ve.md`).
Không đính ảnh tham chiếu nhân vật trong Gemini (bài học reel TikTok 22/12/2026: ảnh đính kèm bị dùng làm khung đầu); chỉ dùng mô tả mặt, tóc, bộ đồ trong prompt.

## 2. Dựng (dây chuyền `video-ngan` mục 6)

```
cd doc
python tai_nguyen.py ../pin-silicon-carbon-reel --tat-ca      # cắt logo Gemini, cắt từng khóa, dựng sơ đồ code; rồi MỞ assets/_sheet.jpg
python preview.py ../pin-silicon-carbon-reel --video
python check.py ../pin-silicon-carbon-reel
python run.py ../pin-silicon-carbon-reel --only audio          # giọng 11max Cừu Ngộ Đạo, TỐN CREDIT
python kiem_chuyen_dong.py ../pin-silicon-carbon-reel
python phu_hinh.py ../pin-silicon-carbon-reel                  # thẻ chữ chồng lên nền (cần timeline.json)
python run.py ../pin-silicon-carbon-reel --only srt
python run.py ../pin-silicon-carbon-reel --only video
python run.py ../pin-silicon-carbon-reel --only check
python khop_hinh.py ../pin-silicon-carbon-reel                 # rồi subagent riêng duyệt khớp hình, ghi khop-hinh.md
python run.py ../pin-silicon-carbon-reel --only deliver
```

Nghe lại các chữ phát âm mới thêm (`doc/phat_am.json` 29/12/2026: MB, mAh, Forum) ở lần thu đầu. Khi đăng bật nhãn "Thông tin về AI" của Facebook.

## Lưu ý riêng reel này (gợi ý không chặn của người duyệt vòng 2)
- `p_bot.mp4` giây 6,8 đến 10 làm nền thẻ chữ Honor: xem kỹ, nếu AI tự vẽ thêm điện thoại hay thiết bị nào thì không dùng đoạn đó (điều kiện 8 của `de-tai.md`), báo lại.
- `p_lab.mp4` giây 2,4 đến 5,0: lá điện cực phải là tấm riêng, không phải cảnh xé cục pin vừa nâng.

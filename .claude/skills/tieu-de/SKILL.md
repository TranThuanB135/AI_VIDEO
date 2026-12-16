---
name: tieu-de
description: Đề xuất đúng 3 tiêu đề (dòng đầu title.txt) cho mỗi reel Facebook của kênh Dealy, từ research.md và script.py của chủ đề, theo ba kiểu khác nhau (sự việc, con số, điều người xem cần biết), kèm câu căn cứ trong research.md và một khuyến nghị; chủ dự án chọn một rồi mới ghi vào title.txt. Tiêu đề phải tự nhiên như người Việt nói, có chủ thể cụ thể, không hỏi, không câu mồi, không chữ chung chung, không dẫn nguồn. Dùng sau khi research.md và kịch bản đã xong, trước khi chạy run.py (tốn credit); hoặc khi chủ dự án chê tiêu đề kì cục, muốn đổi tiêu đề, hoặc nhờ nghĩ tiêu đề cho một reel.
---

# Đề xuất tiêu đề cho reel

Tiêu đề là **dòng đầu của `title.txt`**: chữ người ta đọc trước tiên dưới video, và là thứ họ nhìn khi chưa bật tiếng.
Chủ dự án đã thấy có tiêu đề **kì cục**. Việc của skill này là làm cho tiêu đề (1) **đúng**, vì chỉ lấy từ `research.md`,
(2) **tự nhiên**, như một người Việt kể lại chuyện đó cho người quen, và (3) **qua cổng luật** (không hỏi, không mồi, không nguồn).

Skill này **chỉ đề xuất**. Không chọn đề tài, không sửa lời đọc, không tự ghi `title.txt`, không đăng.
Luật chú thích chung (dưới 380 ký tự UTF-16, tối đa 5 hashtag, không link, không câu mồi, không dòng nguồn) vẫn ở
`.claude/skills/video-ngan/SKILL.md` mục 2, luật 9 và 10; skill này chỉ thêm cách nghĩ ra và kiểm riêng dòng đầu.
**Mọi ngưỡng số** (380 ký tự, 5 hashtag, 25/45/90/100 ký tự của tiêu đề, 10–140 giây) nằm ở MỘT chỗ, `doc/quydinh.py`;
`kiem_tieu_de.py`, `check.py`, `run.py` và `fbcheck.py` cùng nhập từ đó. Muốn đổi ngưỡng thì sửa đúng file đó.

## 1. Khi nào chạy, đầu vào, đầu ra

| | |
|---|---|
| **Khi nào** | Sau khi `research.md` và `script.py` đã xong, **trước `run.py`**: `run.py` chặn nếu thiếu `title.txt`, và tiêu đề không được hứa điều video không có nên phải viết khi đã có lời đọc. Cũng chạy lại khi chủ chê tiêu đề của một reel chưa đăng |
| **Đầu vào bắt buộc** | `<chu-de>/research.md` và `<chu-de>/script.py`. Thiếu một trong hai thì **dừng và báo**, không đoán |
| **Từ `research.md`** | chỉ dữ kiện **mức T** theo luật 11 của `video-ngan/SKILL.md` (đã tự mở nguồn chính, thấy đúng chữ hoặc số). Bỏ mọi thứ mức **D** (nguồn người khác chuyển lại, chưa đọc lại), mức **S** (kết luận suy ra), và mục "chưa chắc", "đã bỏ", "không dùng". Đây cũng chính là điều kiện để một dữ kiện được vào lời đọc, nên tiêu đề và kịch bản không bao giờ đánh giá khác nhau về cùng một dữ kiện |
| **Từ `script.py`** | `SAY`/`SHOW` (tiêu đề không hứa điều lời đọc không nói), `hook_kind`, `mo_dau`, `topic_why`, câu 1 (tiêu đề không chép nguyên câu 1) |
| **Đầu ra** | `<chu-de>/tieu-de-de-xuat.md`: đúng 3 phương án A, B, C, mỗi phương án có tiêu đề, kiểu, **căn cứ** (câu trích nguyên văn từ `research.md`), lý do; một mục khuyến nghị; một mục "Chủ dự án chọn" để trống. Mẫu: `references/mau-tieu-de-de-xuat.md` |
| **Sau đó** | Chủ dự án chọn A, B hoặc C (hoặc sửa). **Chỉ khi đó** mới ghi vào dòng đầu `title.txt` |

## 2. Tiêu chí của một tiêu đề

1. **Tự nhiên.** Đọc to lên: nghe như người nói với bạn, không như tiêu đề báo hay mẩu quảng cáo. Dùng động từ thường
   (gập, tắt, lỗi, ra mắt, hao), không nhân hóa ("lén", "học cách"), không nhãn "Chủ đề: ...", không kịch ("A chưa nói. B thì nói:"),
   không dịch từng chữ từ tiếng Anh. Thử: **một người không làm công nghệ nghe có thấy kì không?**
2. **Chủ thể cụ thể.** Có ít nhất một tên thật (sản phẩm, hãng, sự kiện, địa danh) hoặc một con số thật nằm trong `research.md`.
   "Điện thoại", "robot", "ứng dụng" trơ trọi là chưa cụ thể. Tên hãng chỉ vào tiêu đề khi **chính hãng đó làm ra sự việc**
   (CNET gập máy, Microsoft báo lỗi), không dùng dạng dẫn nguồn.
3. **Câu kể, không hỏi.** Không "?", không câu hỏi không dấu ("... có không", "vì sao ... "), không "bạn có dám/muốn", không "chọn A hay B".
4. **Không câu mồi tương tác.** Không bình luận, thả tim, chia sẻ, gắn thẻ, bỏ phiếu; không 👇 👆 mời bấm.
5. **Không chữ chung chung hay giật gân:** "bí mật", "sốc", "bạn không ngờ", "kinh hoàng", "sự thật về", "hóa ra", "ít ai biết"...
   Danh sách đầy đủ ở `kiem_tieu_de.py` (`CHUNG_CHUNG`). Không nói mạnh hơn nguồn: "nhất", "luôn", "không bao giờ", "chắc chắn", "hoàn toàn".
6. **Không sai sự thật.** Con số và tên trong tiêu đề phải có trong `research.md`, đúng độ chắc của nó (nguồn nói "khoảng" thì viết "khoảng";
   nguồn chưa xác lập hai việc có liên quan hay không thì "hai vụ khác nhau" là mức S, **không** viết như sự thật, cũng không viết "vì"). Không dùng dữ kiện mức D hay S.
7. **Không dẫn nguồn, không link, không hashtag** trong tiêu đề. Không "theo X", "(nguồn ...)". Hashtag thêm ở cuối dòng đầu `title.txt`.
8. **Độ dài (chưa tính hashtag):** nhắm **45–90 ký tự**, tối đa **100**, dưới 25 là thiếu chủ thể.
   Đếm theo UTF-16 như `title.txt` (emoji tính 2). Lý do: mô tả Reels trên điện thoại chỉ hiện vài dòng đầu rồi nút "Xem thêm"; ước khoảng
   hai dòng, tức khoảng 90–110 ký tự. **Đây là ước tính, repo chưa đo**: chủ dự án chụp một lần màn hình Reels thật rồi sửa
   `TITLE_LEN_SOFT_MAX` và `TITLE_LEN_HARD_MAX` trong `doc/quydinh.py` cho đúng (một chỗ, mọi công cụ theo). Phần quan trọng nhất (chủ thể và việc chính) phải nằm trong **60 ký tự đầu**.
9. **Một câu, tối đa hai vế.** Hai dấu phẩy trở xuống; tối đa 2 con số; **0 hoặc 1 emoji**, đặt cuối, hợp nghĩa (không 🤯 😱 🔥).
10. **Hợp video.** Tiêu đề không hứa điều video không có (hình, số, kết luận) và không lộ sẵn câu trả lời mà lời đọc giữ tới `answer_at`.

## 3. Ba kiểu, và cách chọn

Mỗi lần đề xuất đủ **ba kiểu khác nhau** (không viết ba bản cùng một ý):

| Mã | Kiểu | Công thức | Ví dụ (từ chủ đề iPhone Duo) |
|---|---|---|---|
| A | **Sự việc** | chủ thể + việc đã xảy ra + chi tiết cụ thể nhất | CNET gập một chiếc iPhone Duo suốt khoảng 7 tuần, đủ 1 triệu lần |
| B | **Con số / hậu quả** | một con số thật và điều nó cho thấy; hai số đặt cạnh nhau tạo cú lật | iPhone Duo qua 1 triệu lần gập, nhưng bản lề yếu đi từ khoảng 400 nghìn lần |
| C | **Điều người xem cần biết** | điều đổi gì cho người đang cầm máy hoặc định mua: máy nào, làm gì, lo gì | Màn hình trong iPhone Duo vẫn chạy bình thường sau 1 triệu lần gập thử |

**Cách làm:** viết ít nhất 6 nháp, bỏ nháp nghe gượng khi đọc to, rồi giữ ba bản mạnh nhất, mỗi kiểu một bản.
Ba bản không mở đầu bằng cùng ba từ, không cùng một câu chốt.

**Cách chọn khuyến nghị** (chấm từng phương án, chọn bản nhiều "có" nhất; hòa thì chọn bản ít rủi ro sai sự thật hơn):

1. Chủ thể và việc chính nằm trong 60 ký tự đầu?
2. Mọi vế đều là dữ kiện mức T, không phải điều suy ra (S) hay chưa đọc lại (D)?
3. Nghe tự nhiên khi đọc to?
4. Khớp `mo_dau` và `hook_kind`: `dang-xay-ra` hoặc tin nóng nghiêng về A; `doan`, con số bất ngờ nghiêng về B; `loi-ich`, `chuyen-cua-ban` nghiêng về C.
5. Không lộ đáp án mà reel giữ tới `answer_at`?

Chủ dự án quyết cuối cùng. Sau 48 giờ đăng, ghi **kiểu nào** (A/B/C) vào bảng số liệu `VIDEOS.md` cùng kiểu móc câu; lô sau nghiêng về kiểu thắng.
Chưa có số liệu thì nói thẳng là đang đoán (chưa reel nào có số liệu tiêu đề).

## 4. Quan hệ với `title.txt`

```
<TIÊU ĐỀ đã chọn> <0-1 emoji> #tag1 #tag2            <- dòng 1: tiêu đề + 2-3 hashtag
                                                     <- dòng trống
<2-3 câu mô tả: chi tiết THỨ HAI, không lặp tiêu đề>
                                                     <- dòng trống
<câu chốt, không hỏi>
                                                     <- dòng trống
#tag4 #tag5                                          <- tối đa 5 hashtag cả tệp
```

- Cả tệp **10–380 ký tự UTF-16**. Ngân sách gợi ý: tiêu đề ≤ 90, hashtag dòng 1 ≈ 30, mô tả ≤ 180, câu chốt ≤ 50, hashtag cuối ≈ 20.
  Tiêu đề dài thì mô tả phải ngắn lại; `kiem_tieu_de.py ... --title-txt` đếm giúp.
- Dòng 1 **phải là một tiêu đề**, không phải cả đoạn mô tả nhét vào một dòng (đã xảy ra: dòng đầu 296 ký tự, xem bảng ví dụ).
  `check.py`, `run.py` (trước khi tốn credit) và `fbcheck.py` **chặn** dòng 1 trên 100 hoặc dưới 25 ký tự (chưa tính hashtag) và nhắc ngoài khoảng 45–90.
- Mô tả bổ sung điều tiêu đề chưa nói (cách làm, giới hạn, điều chưa chắc), không chép lại tiêu đề.
- Câu chốt kết bằng câu khẳng định, **không** hỏi, **không** 👇 mời bình luận (mẫu trong `video-ngan/references/kich-ban-ngan.md` đã bỏ 👇).
- Không ghi nguồn, không link, kể cả `dealy.com.vn`.

## 5. Quy trình từng bước

1. **Kiểm đầu vào.** Có `research.md` và `script.py`? Có mục dữ kiện kèm nguồn? Không đủ thì ghi rõ "chưa thể đề xuất" và dừng.
2. **Lập kho dữ kiện được phép:** chép ra các dòng mức **T** (đã tự đọc nguồn chính) của `research.md`; gạch các mục mức D, mức S, chưa chắc, mâu thuẫn, "đã bỏ".
3. **Đọc `script.py`:** lời đọc, `hook_kind`, `mo_dau`, câu `answer_at`. Ghi lại điều lời đọc **chưa** nói.
4. **Viết ≥ 6 nháp, đọc to, lọc còn 3** (A, B, C). Mỗi bản kèm **căn cứ**: câu nguyên văn trong `research.md`, đặt trong dấu “ ”.
5. **Chạy máy:** `python -X utf8 .claude\skills\tieu-de\kiem_tieu_de.py <chu-de>` (mục 6). Sửa mọi HỎNG; đọc từng LƯU Ý và quyết.
6. **Tự chấm checklist** (mục 7), rồi viết `<chu-de>/tieu-de-de-xuat.md` theo mẫu, có khuyến nghị 1 phương án.
7. **Báo chủ dự án**: 3 tiêu đề, số ký tự, khuyến nghị, và những chỗ máy đã báo LƯU Ý. **Không tự ghi `title.txt`.**
8. **Chủ chọn** → ghi chữ cái vào mục "Chủ dự án chọn", rồi mới đưa vào dòng 1 `title.txt` cùng mô tả, hashtag.
   Chạy lại `kiem_tieu_de.py <chu-de>` (nó tự so `title.txt` với phương án đã chọn), rồi `check.py` và `fbcheck.py` như thường.
9. Reel **đã đăng** (`output/done/...`) thì không đổi tiêu đề bằng cách sửa tệp; chỉ đề xuất cho bản mới.

## 6. Công cụ `kiem_tieu_de.py`

```
python -X utf8 .claude\skills\tieu-de\kiem_tieu_de.py <chu-de>                       # tệp tieu-de-de-xuat.md trong thư mục chủ đề
python -X utf8 .claude\skills\tieu-de\kiem_tieu_de.py <chu-de>\tieu-de-de-xuat.md    # chỉ định tệp
python -X utf8 .claude\skills\tieu-de\kiem_tieu_de.py "Tiêu đề 1" "Tiêu đề 2" --research <chu-de>\research.md
python -X utf8 .claude\skills\tieu-de\kiem_tieu_de.py <chu-de> --title-txt <chu-de>\title.txt
```

Báo **HỎNG** (không được dùng) / **LƯU Ý** (xem lại) cho từng tiêu đề: độ dài UTF-16 và ngưỡng, dấu hỏi và câu hỏi không dấu,
câu mồi tương tác (`doc/check.py engage_hits`, `doc/run.py BAIT`), link, số hashtag, emoji giật gân, chữ chung chung, chữ nói quá,
dẫn nguồn, dấu hiệu nghe không tự nhiên (nhãn mở đầu, nhiều vế, lặp chữ), có chủ thể cụ thể không; và khi có `research.md`:
**con số có trong research.md**, tên riêng có trong research.md, **câu căn cứ có nguyên văn trong research.md**. Cả tệp: đúng 3 phương án,
ba kiểu khác nhau, có khuyến nghị. Với `--title-txt`: tổng độ dài, hashtag, câu chốt, dòng đầu có đúng tiêu đề đã chọn không.
Ngưỡng nhập từ `doc/quydinh.py` (bắt buộc, không có bản sao); luật câu mồi nhập từ `doc/run.py` và `doc/check.py`, không nhập được thì dùng bản sao cùng luật.

**Máy không kiểm được:** tự nhiên hay gượng (chỉ bắt dấu hiệu), tiêu đề có đúng ý `research.md` hay không (chỉ đối chiếu chữ, số, câu trích),
tiêu đề có khiến người ta bấm xem không. Ba việc này người viết phải tự đọc.

## 7. Checklist tự kiểm (trước khi gửi chủ dự án)

- [ ] Có `research.md` và `script.py`; mọi vế của tiêu đề lấy từ dữ kiện mức T, không từ mục "chưa chắc", mức D hay mức S.
- [ ] Đúng **3** phương án, **ba kiểu** khác nhau (sự việc, con số, cần biết); không mở đầu cùng ba từ.
- [ ] Mỗi phương án có **căn cứ nguyên văn** trong `research.md` (máy đối chiếu được).
- [ ] Đọc to từng cái: nghe như người nói, không nhãn, không kịch, không nhân hóa; không ai nghe thấy "kì".
- [ ] Có tên thật hoặc con số thật; chủ thể và việc chính nằm trong 60 ký tự đầu.
- [ ] Câu kể; không "?"; không câu hỏi không dấu; không câu mồi; không 👇.
- [ ] Không "bí mật", "sốc", "bạn không ngờ", "sự thật về"...; không "nhất", "luôn", "chắc chắn" nếu nguồn không nói thế.
- [ ] Không "theo X", không tên nguồn, không link, không hashtag trong tiêu đề; tên hãng chỉ có khi chính hãng làm ra sự việc.
- [ ] 45–90 ký tự (tối đa 100); 0–1 emoji; tối đa 2 con số.
- [ ] Không hứa điều video không có; không lộ đáp án reel giữ tới `answer_at`; không chép nguyên câu 1.
- [ ] Không khẳng định mạnh hơn nguồn (hai vụ có liên quan không, nguyên nhân gốc, "mọi", "luôn").
- [ ] Có **khuyến nghị đúng 1** phương án, kèm lý do; mục "Chủ dự án chọn" để trống.
- [ ] `kiem_tieu_de.py` không còn HỎNG; mọi LƯU Ý đã đọc và quyết.
- [ ] Chưa ghi gì vào `title.txt`.

## 8. Ví dụ tốt và xấu (rút gọn từ các reel đã làm)

Bảng đầy đủ (28 dòng, kèm viết lại và lý do) ở `references/vi-du.md`. Đánh giá là của người viết skill, **không** phải danh sách chủ dự án đã chê;
chủ nên đánh dấu tiêu đề nào mình thấy kì để sửa tiếp bảng.

| Tiêu đề đã dùng | Đánh giá | Vì sao | Viết lại (chỉ dùng dữ kiện trong `research.md` của chính reel) |
|---|---|---|---|
| "Rạng sáng 14/12, kho dữ liệu Azure ... hủy 287 chuyến ✈️ Gần trưa cùng ngày, Facebook ... không phải tấn công mạng." (dòng đầu 296 ký tự) | **Xấu** | cả đoạn mô tả nhét vào dòng đầu, Facebook cắt; hai vụ trong một dòng; "287 chuyến" và "đều không phải tấn công mạng" là dữ kiện loại chưa tự kiểm | Cùng ngày 14/12, Azure của Microsoft lỗi hơn 11 tiếng, Meta lỗi khoảng 3 tiếng |
| "Ngày 14/12, Microsoft và Facebook cùng gặp sự cố, nhưng là hai vụ khác nhau" | **Khá** | tự nhiên, có tên và ngày; yếu ở "gặp sự cố" (chung chung) và "hai vụ khác nhau" (mạnh hơn nguồn) | giữ giọng này, thay vế sau bằng việc đã kiểm (xem dòng trên) |
| "Quên bật chế độ máy bay thì chuyện gì xảy ra?" | **Xấu** | câu hỏi, không tên riêng, không con số | Quên bật chế độ máy bay gần như không làm máy bay rơi, nhưng nhiễu sóng là có thật |
| "Điện thoại không làm rơi máy bay. Nó làm bạn mất 3–5 triệu ✈️" | **Xấu** | nhảy logic ("nó làm bạn mất"), kiểu giật vế sau; điện thoại không lấy tiền, tiền phạt là vì dùng sai | Dùng thiết bị thu phát sóng trên tàu bay khi không được phép bị phạt 3–5 triệu đồng |
| "Ảnh đã lên mây, sao vẫn mất?" | **Xấu** (luật mới) | câu hỏi; chung chung dù giọng tự nhiên | Đang bật đồng bộ mà xóa ảnh trên máy, bản trên mây cũng mất theo |
| "Chạy rung cả người mà video vẫn đứng im: điện thoại đã lén cắt bớt mép hình 🏃" | **Xấu nhẹ** | "lén" gán ý xấu cho máy, hai vế dài | Điện thoại chống rung điện tử bằng cách cắt bớt mép hình, nên góc quay thường hẹp lại |
| "Robot lộn nhào, tự bật dậy khi bị đá. Cầm một cái cốc mới là việc khó nhất của nó 🤖" | **Khá, sai ở một chữ** | "việc khó nhất" nói mạnh hơn nguồn ("cực khó") | Robot ở Thâm Quyến lộn ngược, nhảy xa, nhưng cầm một cái cốc vẫn cực khó |
| "Siri giờ hiểu tiếng Việt, cả giọng Bắc lẫn giọng Nam" | **Tự nhiên nhưng sai** | Siri thường đã nói tiếng Việt từ 2025; đây là Siri AI trên iOS 27.3 | iOS 27.3 vừa ra, Siri AI đã hiểu tiếng Việt, cả giọng Bắc lẫn giọng Nam |
| "Tab ẩn danh không giấu bạn khỏi Google. Chính Chrome ghi điều đó trên màn hình 🕵️" | **Tốt** | câu kể, tên thật; vế sau là điều Chrome tự ghi, kiểm được trong `research.md` (không bắt buộc tiêu đề nào cũng phải có vế đối lập) | giữ nguyên |
| "Con chip bé bằng móng tay mà có nhiều công tắc hơn cả số người trên Trái Đất" | **Tốt** (bỏ 🤯) | một so sánh người nghe hình dung được | giữ, bỏ emoji giật gân |

## 9. Còn hạn chế

- **Số ký tự Reels hiện trọn là ước tính**, chưa đo; ngưỡng 90/100 sửa được trong `kiem_tieu_de.py` sau khi chủ chụp màn hình.
- **Chưa có số liệu** cho thấy kiểu A, B hay C kéo nhiều người xem hơn; khuyến nghị dựa vào lý lẽ, không dựa vào số đo.
- Máy chỉ bắt **dấu hiệu** của tiêu đề gượng; phán đoán cuối là việc đọc to và chủ dự án.
- `video-ngan/SKILL.md` mục "Tiêu đề" đã được đồng bộ (16/12/2026): nó chỉ tóm tắt và trỏ về đây, bảng ví dụ tốt/xấu chỉ có MỘT bản ở mục 8 này.

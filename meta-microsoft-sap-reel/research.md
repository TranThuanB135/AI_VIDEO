# Kiểm chứng: "Meta chưa nói vì sao sập. Microsoft thì nói: một chương trình nhỏ tự tắt"

Làm lại ngày **16/12/2026** theo skill `video-ngan` (khối "Chủ chốt 16/12/2026" và luật 10). Bản đám mây ở nhánh
`origin/claude/project-thread-yjybth` chỉ dùng để tham khảo; mọi dữ kiện dưới đây đọc lại tận nguồn ngày 16/12/2026
(giờ Việt Nam là UTC+7). Hình: không vẽ, không ghi nguồn lên video.

## Vì sao đề tài đáng làm (`topic_why`)

- **tin:** sáng thứ Hai 14/12/2026 Facebook, Messenger, Instagram, WhatsApp trục trặc toàn cầu; cùng đêm 13 rạng 14/12
  Azure Storage của Microsoft lỗi nhiều vùng hơn 11 giờ, một hãng bay Ấn Độ hủy hơn 250 chuyến.
- **vn:** người dùng Việt Nam không gửi được ảnh (VTV, Báo Lâm Đồng, đều 14/12).

## Sự kiện, đối chiếu từng câu lời đọc

| Câu | Nói gì | Nguồn |
|---|---|---|
| 1 | Sáng thứ Hai (14/12), ảnh gửi qua Messenger cứ quay mãi | Báo Lâm Đồng: báo lỗi tăng mạnh khoảng 11h12 giờ VN, "Messenger ... gửi ảnh thì thất bại"; VTV 14:34: "Người dùng vẫn có thể trao đổi tin nhắn văn bản nhưng không thể gửi hình ảnh", app báo "Không thể tải ảnh lên" |
| 2 | Cùng ngày một hãng bay Ấn Độ hủy hơn 250 chuyến vì sự cố của Microsoft | Gulf News: danh sách IndiGo ghi 258 chuyến hủy; AP (ABC7): "gần 300" theo Bộ Hàng không dân dụng Ấn Độ, IndiGo là hãng lớn nhất Ấn Độ; PaidFreeDroid: 268; UptimeRobot: "hơn 250". Lấy mức thấp nhất "hơn 250". IndiGo gọi là "external global outage" (Gulf News); báo gắn với sự cố Azure (AP, Gulf News) |
| 3 | Meta chỉ nhận có sự cố kỹ thuật, chưa công bố hỏng ở đâu | AP/ABC7: người phát ngôn Meta nói "a technical issue". Báo Lâm Đồng (12h20 VN): "Meta chưa giải thích nguyên nhân". Silicon Republic: không nêu nguyên nhân. **Không tìm được bài mổ xẻ (post-mortem) nào của Meta tới 16/12.** |
| 4 | Microsoft nói: một chương trình nhỏ trên máy chủ lưu trữ cứ tự tắt | Trang Azure status history, mục YG6T-SK8: "the Host Agent (RDAgent), a software component responsible for managing the underlying servers supporting Azure Storage. The agent was unexpectedly terminating or failing to start". "Nhỏ" là cách nói của Dealy: đây là một thành phần phụ quản lý máy chủ, không phải cả hệ thống lưu trữ |
| 5 | Dấu hiệu lỗi bộ nhớ; nguyên nhân gốc đang điều tra | Cùng trang: "indications of memory corruption within the agent ... our investigation into the precise change and underlying mechanism responsible for the memory corruption remains ongoing". Cũng: "no evidence that this incident was caused by a cybersecurity event" (không dùng trong lời đọc) |
| 6 | Thiếu chương trình đó, máy chủ không phục vụ được ai | Cùng trang: "causing affected servers to enter an unhealthy state and become unable to serve storage requests" |
| 7 | Máy ảo, cơ sở dữ liệu dựa vào kho đó cũng đứng theo | Cùng trang: "Other Azure services that depend on the impacted storage infrastructure, including virtual machines and database services, also experienced disruption" |
| 8 | Chữa: xóa trạng thái chương trình, bật lại, không cần khởi động cả máy | Cùng trang, mốc 20:11 UTC 13/12: "The procedure cleared the agent's internal state, restarted the agent, and reset server health without requiring a full reboot" |
| Thẻ cuối | Hơn 11 tiếng, bắt đầu từ một chương trình nhỏ tự tắt | Cùng trang: "Between approximately 17:20 UTC on 13 December and 04:30 UTC on 14 December 2026" = 11 giờ 10 phút. "Bắt đầu từ" (không nói "chỉ vì") vì nguyên nhân gốc chưa rõ |

2 con số trong lời đọc (250, 11), 0 mốc năm. Ngày "14/12" chỉ ở `title.txt`.

## Những điều CHƯA biết (không đưa vào video như sự thật)

- **Meta:** nguyên nhân chưa công bố. Một dòng tin Newsquawk (14/12, 12:59 UTC; chỉ thấy tiêu đề) trích phát ngôn viên
  Andy Stone: "a technical issue in an internal system ... not a cyber attack". Chỉ một nguồn thứ cấp, không có bản gốc
  của Meta, nên **không dùng**; lời đọc chỉ nói "sự cố kỹ thuật" (AP).
- **Hai sự cố có liên quan không:** không nguồn nào xác lập. Báo Lâm Đồng ghi rõ Meta lỗi "vài giờ sau" Azure nhưng
  "không xác lập mối liên hệ". Lời đọc nói "cùng ngày", không nói cái này gây ra cái kia.
- **Nguyên nhân gốc của Microsoft:** đang điều tra. Microsoft hẹn bản rà soát sơ bộ (PIR) trong 72 giờ sau khi khắc phục
  (khoảng 17/12). Chưa thấy PIR tới 16/12. Nếu PIR ra trước khi đăng, nghe lại câu 5 và câu cuối.
- **Vùng dự phòng cũng hỏng ("paired regions"):** nguồn thứ cấp (IsDown, UptimeRobot) trích Microsoft nhưng **không có**
  trên trang chính thức tôi đọc. Bản đám mây dùng làm cú lật; **bỏ**.
- **Con số vùng bị ảnh hưởng, "58/64", "37 vùng":** các nguồn thứ cấp mâu thuẫn nhau; bỏ.
- **Giờ Meta khắc phục:** Silicon Republic ghi "7.20am" không nêu múi giờ; bản đám mây suy ra giờ Ireland/14:20 VN. Không dùng.
- Người Việt có bị ảnh hưởng bởi Azure không: **không rõ**; lời đọc không nói vậy.

## Nghiên cứu xem người ta đang nói gì (ngày đọc 16/12/2026)

| Loại | Nguồn | Đọc được gì |
|---|---|---|
| Trang chính thức | [Azure status history, YG6T-SK8](https://azure.status.microsoft/en-us/status/history/) | Đọc nguyên văn, chụp trang. Nguồn gốc cho câu 4-8 |
| Trang chính thức | [Meta status (metastatus.com)](https://metastatus.com/) | Chỉ hiện trạng thái hiện tại ("Updated Dec 15 2026"), không có lịch sử sự cố; không dùng làm nguồn |
| Trang chính thức | [IndiGo press release](https://www.goindigo.in/press-releases/indigo-working-to-minimize-impact-of-global-cloud-software-outage-on-flight-operations.html) | Trang báo lỗi "Something went wrong" khi mở bằng trình duyệt; chỉ đọc qua tóm tắt tìm kiếm (ANI: IndiGo khuyên hành khách không ra sân bay). Không dùng |
| Báo ngoài | [AP qua ABC7, 14/12](https://abc7.com/story/microsoft-meta-products-including-instagram-whatsapp-suffer-outages/20162048/) | Meta "technical issue"; Microsoft không thấy bằng chứng tấn công mạng; gần 300 chuyến IndiGo |
| Báo ngoài | [Gulf News, 14/12](https://gulfnews.com/business/aviation/indigo-hit-by-microsoft-outage-what-passengers-need-to-know-1.500782491) | IndiGo 258 chuyến hủy; "external global outage has been resolved" |
| Báo ngoài | [Silicon Republic, 14/12](https://www.siliconrepublic.com/enterprise/meta-microsoft-azure-instagram-facebook-whatsapp-outages) | Meta không nêu nguyên nhân; Microsoft: Host Agent, memory corruption |
| Báo ngoài | [UptimeRobot, 15/12](https://uptimerobot.com/knowledge-hub/reports-research/azure-outage-december-2026/) | Dòng thời gian UTC khớp trang Azure; IndiGo "hơn 250 chuyến"; PIR trong 72 giờ |
| Báo ngoài | [PaidFreeDroid, 14/12](https://paidfreedroid.com/2026/12/microsoft-azure-storage-outage-host-agent-memory-corruption-copilot-indigo.html) | Số vùng và số chuyến lệch các nguồn khác; chỉ dùng đối chiếu, không dùng số |
| Báo ngoài | [Newsquawk, 14/12](https://www.newsquawk.com/headlines/meta-meta-spokesperson-andy-stone-says-earlier-today-a-technical-issue-in-an-internal-system-disrupted-some-of-its-services-and-it-was-not-a-cyber-attack) | Chỉ tiêu đề; xem mục "Chưa biết" |
| Báo ngoài | [Inc., 14/12](https://www.inc.com/chris-morris/meta-microsoft-down-again-fallout-went-far-beyond-your-phone/91451043) | **Không đọc được** (HTTP 403) |
| Báo Việt | [VTV, 14/12 14:34](https://vtv.vn/facebook-instagram-messenger-gap-su-co-toan-cau-100261214140201921.htm) | Triệu chứng ở Việt Nam, không có nguyên nhân |
| Báo Việt | [Báo Lâm Đồng, 14/12](https://baolamdong.vn/facebook-messenger-instagram-va-whatsapp-cung-gap-loi-nguoi-dung-viet-nam-khong-gui-duoc-anh-478705.html) | 11h12, Meta chưa giải thích; không nối với Azure |
| Video (YouTube, TikTok), Facebook Reels | tìm bằng WebSearch 16/12 | **Không tìm thấy video giải thích nào về sự cố này, và không đọc được lượt xem**: các trang này chặn công cụ đọc hoặc không hiện số khi chưa đăng nhập. Bản kiểm chứng 15/12 của dự án ghi đây là chuyện công nghệ đang lan trên Facebook Việt Nam, tôi không tự kiểm lại được |

Khoảng trống báo Việt (bản đám mây ghi): báo Việt chủ yếu viết về Meta, ít bài nói Azure hay chuyến bay Ấn Độ; phần
"Microsoft nói rõ, Meta chưa nói" là góc Dealy có thể kể. (Suy luận từ vài bài đọc được, chưa quét hết báo Việt.)

## Sáu điều chiều sâu (SKILL.md mục 1)

1. Câu mở dính người xem: ảnh Messenger không đi hôm thứ Hai.
2. Góc Việt Nam: người dùng Việt hôm 14/12 (VTV, Báo Lâm Đồng). Không có người Việt cụ thể trong ngành.
3. Vì sao và chạy thế nào: chương trình quản lý máy chủ tắt, máy chủ không phục vụ lưu trữ, máy ảo và cơ sở dữ liệu đứng theo.
4. Cú lật: Meta chưa nói gì còn Microsoft nói rõ; và cách chữa cũng nhỏ (xóa trạng thái, bật lại).
5. Vật thật người xem tự thử: **không có** (không có thí nghiệm). Thiếu.
6. Đổi gì cho người xem: câu chốt "bắt đầu từ một chương trình nhỏ tự tắt"; không có việc làm được ngay. Yếu.

## Móc câu, 3 giây đầu

- `mo_dau='chuyen-cua-ban'`, câu 1 (11 từ, kiểu `'ban'`): "Sáng thứ Hai, ảnh bạn gửi qua Messenger cứ quay mãi."
- Giây 0: người phụ nữ thật trên phố Việt Nam (Nha Trang), xe máy chạy ngang, cô nhìn điện thoại (`st_mo_dau`, Pixabay id 20896, thay clip tay cầm điện thoại đã dùng ở nhiều reel trước); ~0,9 s: tay gõ điện thoại đang tải (`st_anh_quay`); ~2 s: người thật nhìn điện thoại (`st_nhin_dt`).
- Thắc mắc: máy mình hỏng hay lỗi ở đâu đó. Câu 6 trả lời (55% lời đọc): chương trình nhỏ đó thiếu thì máy chủ không phục vụ được ai.
- Hình cuối (`st_ket`, tay cầm điện thoại) gần giống hình đầu.

## Hình thật (luật 16/12)

Đã tìm, theo thứ tự:

1. **Ảnh/clip báo chí của sự cố:** không có clip hay ảnh sự kiện nào dùng được. Ảnh trên ABC7 (AP/AFP) là ảnh kho logo Meta
   chụp ở hội chợ, không phải ảnh của sự cố và thuộc hãng tin; **không dùng**. Không tìm được ảnh hành khách IndiGo hay
   ảnh phòng máy chủ Azure thật của ngày 14/12.
2. **Wikimedia Commons:** các file đúng đề tài (trụ sở Meta, trung tâm dữ liệu Microsoft ở Wenatchee và Middenmeer, máy bay
   IndiGo VT-IJB, phòng máy Bing Maps) đều là CC BY / CC BY-SA, **video không ghi tên nên không dùng được**. Chỉ có
   `Rear of rack at NERSC data center` là CC0 nhưng không phải máy chủ Microsoft hay Meta. Tìm thêm 5 cụm từ (Azure data
   center, Meta headquarters, IndiGo aircraft, IndiGo check-in, Messenger error): không ra file CC0/phạm vi công cộng.
3. **Ảnh chụp trang trạng thái chính thức (dùng được):** Dealy tự chụp trang Azure status history, mục YG6T-SK8, cuộn trang
   thật bằng Playwright + Edge ngày 16/12/2026. Đây là hồ sơ chính thức của đúng sự cố. 6 clip: `az_ds`, `az_host`, `az_bonho`,
   `az_what`, `az_gio`, `az_xong` (chữ tiếng Anh nhỏ, đúng nguyên văn). Giấy phép: trang công khai của Microsoft, chụp để
   đưa tin; chủ dự án xác nhận 16/12/2026 các nguồn đã được phép dùng, **chưa có văn bản cấp phép riêng**.
4. **Trang Meta status:** chụp được nhưng chỉ có trạng thái hiện tại (15/12), không có lịch sử sự cố: không dùng.
5. **Clip kho Pixabay:** 16 clip làm hình PHỤ (người, máy chủ, sân bay), xem bảng dưới.

**Kết luận về hình thật:** hình của đúng sự kiện chỉ là 6 clip chụp trang Azure (khoảng 12-13 giây trên 44 giây). Phần
còn lại là hình kho chung chung. Không có hình thật nào của phía Meta/Facebook hay của chuyến bay hủy. Đây là điểm yếu
so với luật "hình chính là hình thật của đúng sự kiện": cần chủ quyết định có chấp nhận không.

### Bảng hình

| Khóa | Là gì | Hình thật của sự kiện? |
|---|---|---|
| st_mo_dau | người thật trên phố Việt Nam nhìn điện thoại (giây 0) | phụ (kho) |
| st_anh_quay | tay gõ điện thoại | phụ |
| st_nhin_dt | người nhìn điện thoại | phụ |
| st_hang_cho | hàng chờ ở sân bay | phụ |
| st_bang_bay | hành khách kéo vali ở sân bay | phụ |
| az_ds | cuộn trang Azure status history, mục 13-14/12 | THẬT |
| st_facebook | điện thoại có biểu tượng Facebook/Twitter/YouTube | phụ (sản phẩm có thật nhưng không phải của sự cố) |
| st_nghi_ngo | người đeo kính nhìn laptop | phụ |
| az_host | đoạn "What we know so far?" (Host Agent) | THẬT |
| st_phong_may | bo mạch máy chủ có tản nhiệt | phụ |
| st_bat_tat | ngón tay bấm công tắc ổ cắm | phụ |
| st_ma_nguon | tay gõ laptop có mã | phụ |
| az_bonho | đoạn "memory corruption ... remains ongoing" | THẬT |
| st_may_chu | tủ máy chủ tối, đèn xanh | phụ |
| st_den_may_chu | cáp mạng, đèn switch | phụ |
| az_what | đoạn "What happened?" (VM, cơ sở dữ liệu) | THẬT |
| st_trung_tam | tủ rack nhiều đèn | phụ |
| az_gio | mốc 19:15-20:11 UTC, thủ tục khôi phục | THẬT |
| st_go_phim | tay gõ laptop nhìn từ trên | phụ |
| st_nut_bat_lai | ngón tay bấm nút nguồn màn hình | phụ |
| az_xong | mốc 04:30 UTC 14/12 | THẬT |
| st_ket | tay cầm điện thoại | phụ |

Cách làm `az_*`: Edge (Playwright, màn 540x960, tỉ lệ 2x), mở trang, bấm mở mục YG6T-SK8, cuộn đúng vị trí từng đoạn,
chụp từng khung 24 khung/giây rồi ghép bằng ffmpeg. Cuộn là thật, không vẽ lại. Không `own=True`.

## Nhịp, máy kiểm

`check.py`: 47 ĐẠT, 0 HỎNG (22 hình khác nhau, TB 1,90 giây, 0 ảnh tĩnh, giây 0 là tay người thật, đáp án ở 55%).
Nháp không tiếng `output/_nhap/meta-microsoft-sap-reel/nhap.mp4`, 43,9 giây (ước theo số tiếng; thời lượng thật sẽ
lệch khi có giọng). Chưa dựng giọng, chưa chạy `fbcheck.py`.

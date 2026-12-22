# Kiểm chứng: video ngắn "Microsoft và Meta cùng sự cố ngày 14/12/2026" (bản v5, BẢN NHÁP KHÔNG TIẾNG)

Dựng ngày **16/12/2026** theo `.claude/skills/video-ngan/SKILL.md` (khối "Chủ chốt 16/12/2026" và luật 10).
Lời đọc là **22 câu nguyên văn trong `loi-doc.txt` do chủ dự án giao** (không sửa, không cắt, không đổi chữ). `SHOW` = đúng các câu đó
(số viết bằng chữ số); `SAY` chỉ đổi các con số sang chữ để giọng đọc đúng (14/12, 7 giờ 28, 97,8%, 287 trên 2.253, 11 giờ 30, "Gần 11 giờ").
Thẻ cuối (câu 23) do người dựng viết, không phải câu hỏi, không thêm dữ kiện: "Hai sự cố riêng, nhưng cả hai nằm ở tầng bên trong mà người dùng không thấy."

## Ghi chú về nguồn báo chí (QUAN TRỌNG)

Các dữ kiện không nằm trên trang trạng thái đã chụp (tên hãng, số chuyến IndiGo, số khách, "cấp thẻ bằng tay", lời Meta nói về "hệ thống nội bộ"
và "không phải tấn công mạng", câu "nhiều người không đăng nhập/không gửi được ảnh") **do phiên điều phối cung cấp từ các bài báo; người dựng bản này
CHƯA tự đọc lại các bài đó**. Cột "Nguồn" bên dưới ghi rõ cái nào tự kiểm trên trang đã chụp (T), cái nào chỉ là nguồn do điều phối cung cấp (D):

| Mã | Nguồn | Ngày | Trạng thái |
|---|---|---|---|
| AZ | [Azure status history, tracking ID YG6T-SK8](https://azure.status.microsoft/en-us/status/history/) | trang chụp 16/12/2026, sự cố 13-14/12 | **T**: đọc lại trên các clip `ms_az_*` |
| MS | [metastatus.com](https://metastatus.com/) (Ads Manager history, WhatsApp Business Platform history) | chụp 16/12/2026, mục 14/12 | **T**: đọc lại trên `mt_status_*`, `mt_cl_*` |
| TR | TechRepublic, news-microsoft-azure-storage-outage-indigo | 14/12/2026 | **D**, chưa tự đọc |
| VD | Verdict (qua Yahoo Finance) | 14/12/2026 | **D**, chưa tự đọc |
| BS | Business Standard / PTI | 14/12/2026 | **D**, chưa tự đọc |
| EU | Euronews, instagram-whatsapp-facebook-down-in-major-global-meta-outage | 14/12/2026 | **D**, chưa tự đọc |
| AR | Archyde (dẫn BBC, CNBC, Andy Stone của Meta) | 14/12/2026 | **D**, chưa tự đọc |
| CN | Cybersecurity News | 14/12/2026 | **D**, chưa tự đọc |

Không đọc được các mạng xã hội/video trong phiên này; `topic_why` dựa vào tin 14/12 và trang trạng thái, chưa có phân tích viral riêng cho bản v5
(đề tài đã được chủ chốt, tiếp nối `meta-microsoft-sap-reel`, và đã có reel 16/12 về đúng sự cố này; **bản v5 là bản dài, đào sâu hơn**).

## Tự kiểm lại trên trang đã chụp (giờ UTC -> giờ Việt Nam = +7)

- **97,8% lúc 7 giờ 28 sáng giờ VN**: clip `ms_az_978` thấy nguyên văn "00:28 UTC on 14 December 2026 - We had restored approximately 97.8% of the affected
  storage nodes through automated recovery". 00:28 UTC = 07:28 VN. ĐÚNG.
- **11 giờ 30 trưa xử lý xong, sau hơn mười một tiếng**: `ms_az_0430` thấy "04:30 UTC on 14 December 2026 - The validated recovery procedure was deployed across the
  remaining affected infrastructure ... recovered". 04:30 UTC = 11:30 VN. Khởi đầu "17:20 UTC on 13 December" (`ms_az_khuvuc`) = 00:20 VN 14/12 ("rạng sáng 14/12" đúng);
  17:20 -> 04:30 = 11 giờ 10 phút ("hơn mười một tiếng" đúng).
- **"Hai tiếng sau, Microsoft tìm ra Host Agent... dừng mọi đợt triển khai"**: `ms_az_nghi`/`ms_az_dung`: 19:15 UTC "identified a suspected failure mechanism involving the Host Agent",
  19:20 UTC "paused deployment activity ... to prevent further expansion". 17:20 -> 19:15 = 1 giờ 55 phút ("hai tiếng" đúng, làm tròn).
- **Host Agent, lỗi bộ nhớ, tự tắt hoặc không khởi động được**: `ms_az_host`, `ms_az_cyber`, `ms_az_mem`: "Host Agent (RDAgent) ... unexpectedly terminating or failing to start",
  "indications of memory corruption within the agent".
- **Không thấy dấu hiệu tấn công mạng; còn đang tìm thay đổi gây lỗi**: `ms_az_cyber` ("we found no evidence that this incident was caused by a cybersecurity event"),
  `ms_az_change` ("our investigation into the precise change and underlying mechanism ... remains ongoing").
- **Dọn trạng thái và khởi động lại**: `ms_az_restart` ("cleared the agent's internal state, restarted the agent, and reset server health without requiring a full reboot").
- **Nhiều công ty thuê kho này; máy ảo và cơ sở dữ liệu cũng bị**: `ms_az_what` ("Other Azure services that depend on the impacted storage infrastructure, including virtual machines and database services").
- **Nhiều khu vực**: tiêu đề thẻ "Azure Storage experiencing issues across multiple regions" (`ms_az_card`) và "multiple Azure regions" (`ms_az_khuvuc`).
- **Meta: Ads Manager lỗi 10:50 sáng GMT+7 (= "gần 11 giờ trưa giờ VN")**: ảnh `mt_status_ads` thấy "Dec 14 2026 10:50 AM GMT+7: High disruptions"
  và "Resolved" lúc 1:54 PM và 2:19 PM GMT+7 (tức khoảng 3 giờ đến 3,5 giờ sau: "Khoảng ba tiếng sau" đúng với Ads Manager).
- **WhatsApp Business Platform (Cloud API)**: `mt_cl_wa_scroll`, `mt_cl_wa_expand`, `mt_status_wa_loi`: "12:24 PM GMT+7: High disruptions ... sending messages on WhatsApp Cloud API", "2:07 PM GMT+7: Resolved".
  **Lệch giờ so với Ads Manager (12:24 so với 10:50) nên KHÔNG gắn với câu 15.** Đây là trang "WhatsApp Business Platform", không phải WhatsApp bản người dùng thường:
  câu 18 (người dùng không gửi được ảnh và video) KHÔNG có hình thật, chỉ có hình kho.

## Hình thật (mục bắt buộc 16/12/2026)

Đề tài có hình thật của chính nó, nhưng **không phủ hết 22 câu**. Không có cảnh vẽ, mockup, `own=True`.

**Hình thật, phía Microsoft (13 clip, ~32 giây ước):** `ms_az_card` (cắt `ss=0.7` để bỏ rìa thẻ DNS JR7S-M18 ở đầu clip), `ms_az_what`, `ms_az_host`, `ms_az_mem`, `ms_az_khuvuc`,
`ms_az_nghi`, `ms_az_dung`, `ms_az_restart`, `ms_az_978`, `ms_az_0430`, `ms_az_next`, `ms_az_cyber`, `ms_az_change`. Cuộn trang Azure status history thật, Dealy chụp bằng Playwright + Edge 16/12/2026,
1080x1920, 24 khung/giây. **Không dùng `ms_az_top`** (cuối clip lộ thẻ DNS JR7S-M18, sự cố khác). Chữ trên hình là chữ tiếng Anh gốc của trang.
Giấy phép: trang công khai của Microsoft, chủ dự án xác nhận nguồn được phép dùng 16/12/2026, chưa có văn bản riêng.

**Hình thật, phía Meta (6 hình, ~11 giây ước):** trang Meta Status ngày 14/12: `mt_status_ads` (ảnh, zoom), `mt_cl_ads_scroll` (clip cuộn, Ads Manager), `mt_cl_wa_scroll`, `mt_cl_wa_expand` (clip,
WhatsApp Business), `mt_status_wa_list` (ảnh danh sách đã "Resolved"), `mt_status_wa_loi` (ảnh, thẻ Cloud API). **Không dùng `mt_status_wa_bar`** (ô đỏ/cam không ghi ngày).
Chữ tiếng Anh gốc. Giấy phép: trang công khai, chủ dự án xác nhận nguồn được phép 16/12/2026, chưa có văn bản riêng.

**Ảnh báo chí CHUNG của Meta (9 ảnh, ~10,7 giây ước), KHÔNG phải ảnh sự cố:** `mt_dc_*` từ Meta Media Gallery (nút Media download công khai, không nêu điều khoản; chủ dự án xác nhận nguồn được phép).
Chỉ đặt ở câu 20 đến 22 (và không câu nào nói "đây là hệ thống lỗi"). Trong `mt_dc_ky_su_odense` laptop dán sticker Facebook, Instagram, WhatsApp: chỉ là ảnh nhân viên Meta, không phải kỹ sư xử lý sự cố này.

**Hình kho (Pixabay Content License) chỉ làm PHỤ:** 38 cắt, ~69 giây ước (56%). Dựng bằng 19 clip gốc (`st_ms_*`, `st_mt_*`) và **19 đoạn cắt thêm từ chính các clip dài đó**
(đặt tên `_b`, `_c`, `_d`, tệp mới cắt bằng ffmpeg từ đoạn KHÁC của cùng clip, tệp gốc giữ nguyên; xem `tai-nguyen.json`). Lý do: `check.py` đòi nhịp 1,5 đến 2 giây một hình, khoảng 61 hình khác nhau cho ~122 giây,
mà hình thật chỉ có 19 hình/clip. Đoạn thêm chỉ lấy ở chỗ hình khác hẳn đoạn kia (ví dụ `st_ms_vali`: phi công, tiếp viên, du khách đi ngang; `st_mt_mxh2`: màn hình chính, logo tải, bảng tin).
Chủ dự án nên biết: một số hình kho vẫn là cùng một cuộn phim quay.

**Câu CHỈ có hình kho (chưa có hình thật):** 1, 10, 11, 14, 16, 17, 18 (cả câu). Câu 5 (đêm đó, phần mềm lỗi) và 19 (quảng cáo) có hình thật ngắn xen với hình kho.
Hình kho đều là người lạ/đồ vật chung chung; không phải IndiGo, không phải sân bay Ấn Độ, không phải máy chủ Azure/Meta, không phải màn hình Facebook/Instagram/WhatsApp thật của sự cố
(clip `st_mt_mxh2*` có thấy một ứng dụng Facebook đang chạy trên điện thoại của người quay, không liên quan sự cố).

**Tổng giây (ước theo số tiếng): hình thật của chính sự cố ~42,9 giây (35%): Azure ~31,8 + Meta Status ~11,1; ảnh báo chí chung của Meta ~10,7 giây (9%); hình kho ~69,0 giây (56%).**
Ảnh tĩnh (12 ảnh, mỗi ảnh ≤ 1,5 giây, đều có zoom/lia): ~14,3 giây ước = 11,7% thời lượng (luật: ≤ 25%).

## Vì sao đề tài này đáng làm (`topic_why`)

- **tin:** 14/12/2026: Azure Storage lỗi nhiều vùng hơn 11 tiếng (trang Azure status, TR, VD, BS), IndiGo hủy 287 chuyến; Facebook, Instagram, WhatsApp gián đoạn cùng ngày (metastatus.com, EU, AR).
- **vn:** trang Meta Status ghi giờ GMT+7: Ads Manager lỗi lúc 10:50 sáng giờ Việt Nam; người dùng Facebook/Messenger ở Việt Nam nằm trong số bị ảnh hưởng
  (VTV, Báo Lâm Đồng 14/12 đã dùng ở reel `meta-microsoft-sap-reel`; chưa tự kiểm lại trong bản v5, không đưa vào lời đọc).
- Thuộc nhóm "giải thích công nghệ": Host Agent là gì, vì sao một phần mềm quản lý nhỏ làm cả kho dữ liệu đứng.

## 3 giây đầu (`mo_dau='dang-xay-ra'`)

- Giây 0: người thật (phi công, tiếp viên, hành khách) kéo vali trong hành lang sân bay (`st_ms_vali`, `nguoi=True`, clip kho). Không chữ.
- Giây ~1,2: sảnh làm thủ tục đông người ở quầy (`st_ms_hall`). Giây ~1,8: người đứng trước bảng chuyến bay (`st_ms_bang`).
- Người trên hình là người lạ trong clip kho, không phải nhân viên hay hành khách IndiGo.

## Từng câu: nguồn và hình

Mức theo **luật 11 của `video-ngan/SKILL.md`** (một cách phân loại cho lời đọc, chú thích và tiêu đề): **T** = đã tự đọc nguồn chính (ở đây: trang trạng thái đã chụp);
**D** = từ phiên điều phối, chưa tự đọc lại nguồn gốc; **S** = kết luận suy ra, không nguồn nào nói. Chỉ T được dùng trong chú thích và tiêu đề.

| Câu | Lời đọc (SHOW) | Nguồn | Hình (thật/kho) |
|---|---|---|---|
| 1 | Hãng bay lớn nhất Ấn Độ phải cấp thẻ bằng tay. | D: TR, BS | **chỉ kho**: `st_ms_vali`, `st_ms_hall`, `st_ms_bang` |
| 2 | Rạng sáng 14/12, lỗi không nằm ở sân bay, mà ở kho dữ liệu đám mây của Microsoft, tên là Azure Storage. | T: AZ (17:20 UTC 13/12 = 00:20 VN 14/12; "Azure Storage experiencing issues across multiple regions") | kho `st_ms_ghe`, `st_ms_vali_b`, `st_ms_may_chu`; **thật** `ms_az_card` |
| 3 | Rất nhiều công ty thuê kho này để chứa dữ liệu cho máy chủ và cơ sở dữ liệu của họ. | T: AZ ("virtual machines and database services"); "nhiều công ty thuê" là diễn đạt chung về dịch vụ đám mây | kho `st_ms_ky_su`, `st_ms_switch`; **thật** `ms_az_what` |
| 4 | Trên các máy trong kho có một phần mềm tên Host Agent, lo quản lý từng máy chủ. | T: AZ ("Host Agent (RDAgent), a software component responsible for managing the underlying servers") | kho `st_ms_phong_may`; **thật** `ms_az_host` |
| 5 | Đêm đó, phần mềm này bị lỗi bộ nhớ, tự tắt hoặc không bật lên được, và máy chủ ngừng hoạt động bình thường. | T: AZ ("unexpectedly terminating or failing to start", "memory corruption") | kho `st_ms_phong_may_b`, `st_ms_terminal`; **thật** `ms_az_mem` (ngắn) |
| 6 | Lỗi xảy ra cùng lúc ở nhiều khu vực của Azure trên thế giới. | T: AZ ("multiple Azure regions"; "trên thế giới" là diễn đạt, trang chỉ nói nhiều vùng Azure) | **thật** `ms_az_khuvuc`; kho `st_ms_trung_tam` |
| 7 | Hai tiếng sau, Microsoft tìm ra Host Agent là nghi phạm và dừng mọi đợt triển khai mới để lỗi không lan thêm. | T: AZ (19:15 và 19:20 UTC) | kho `st_ms_ky_su_b`; **thật** `ms_az_nghi`, `ms_az_dung` |
| 8 | Họ phải dọn trạng thái và khởi động lại phần mềm này trên từng cụm máy. | T: AZ (20:11 UTC; "từng cụm máy" là diễn đạt của "multiple affected servers/storage clusters") | **thật** `ms_az_restart`; kho `st_ms_terminal_b` |
| 9 | Tới 7 giờ 28 sáng giờ Việt Nam, khoảng 97,8% máy đã chạy lại. | T: AZ (00:28 UTC 14/12 = 07:28 VN; "97.8% of the affected storage nodes") | **thật** `ms_az_978` (chữ nổi "97,8%"); kho `st_ms_ky_su_c` |
| 10 | Khách muốn chuyển gấp sang kho dự phòng cũng có rủi ro, vì phần dữ liệu chưa kịp sao chép có thể mất. | **D** (một bài báo qua điều phối; trang Azure không nói điều này), **chưa tự kiểm** | **chỉ kho**: `st_ms_ky_su_d`, `st_ms_phong_may_c`, `st_ms_phong_may_d` |
| 11 | Ở Ấn Độ, 287 trên 2.253 chuyến IndiGo bị hủy, hơn năm mươi mốt nghìn khách bị ảnh hưởng. | **D**: TR, BS/PTI, **chưa tự kiểm** các số 287, 2.253, 51 nghìn | **chỉ kho**: `st_ms_bang_b`, `st_ms_hall_b`, `st_ms_vali_c`, `st_ms_hall_c` |
| 12 | Tới 11 giờ 30 trưa, sau hơn mười một tiếng, Microsoft mới báo xử lý xong. | T: AZ (04:30 UTC 14/12 = 11:30 VN; 17:20 tới 04:30 = 11 giờ 10) | **thật** `ms_az_0430`, `ms_az_next` |
| 13 | Microsoft nói không thấy dấu hiệu tấn công mạng, và vẫn đang tìm thay đổi nào gây ra lỗi. | T: AZ ("no evidence ... cybersecurity event"; "investigation into the precise change ... remains ongoing") | **thật** `ms_az_cyber`, `ms_az_change` |
| 14 | Cùng ngày, Facebook, Instagram và WhatsApp cũng gặp sự cố, nhưng là một vụ hoàn toàn khác. | D: EU, AR, TR; **S**: "hoàn toàn khác" là kết luận của điều phối (hai nhà cung cấp, hai trang trạng thái riêng, không có nguồn nào nói liên quan) | **chỉ kho**: `st_mt_mxh2`, `st_mt_mxh2_b`, `st_mt_phone_ket` |
| 15 | Gần 11 giờ trưa giờ Việt Nam, trang trạng thái của Meta bắt đầu báo lỗi. | T: MS (Ads Manager "10:50 AM GMT+7: High disruptions"); không dùng WhatsApp 12:24 | kho `st_mt_mxh2_c`; **thật** `mt_cl_ads_scroll`, `mt_status_ads` |
| 16 | Trên Facebook, nhiều người không đăng nhập được hoặc không đăng được bài mới. | D: EU, AR | **chỉ kho**: `st_mt_mxh2_d`, `st_mt_quay` |
| 17 | Instagram báo lỗi khi tải bảng tin, ảnh và video không tải lên được. | D: EU, AR | **chỉ kho**: `st_mt_mxh`, `st_mt_chup`, `st_mt_mxh_b` |
| 18 | WhatsApp thì nhiều người không gửi được ảnh và video, dù có người vẫn nhắn chữ được. | D: EU, AR | **chỉ kho**: `st_mt_chup_b`, `st_mt_chat_b`, `st_mt_chat` |
| 19 | Trình quản lý quảng cáo của Facebook và WhatsApp Business cũng bị gián đoạn. | T: MS (Ads Manager "High disruptions"; WhatsApp Business Platform 12:24 GMT+7) | kho `st_mt_quang_cao`; **thật** `mt_cl_wa_scroll` |
| 20 | Khoảng ba tiếng sau, Meta báo đã khắc phục. | T: MS (Ads Manager 10:50 tới 1:54 PM/2:19 PM GMT+7 = 3 tới 3,5 giờ; WhatsApp 12:24 tới 2:07 PM) | **thật** `mt_status_wa_list` ("Resolved"); ảnh chung `mt_dc_ky_su_odense` |
| 21 | Meta nói đây là lỗi kỹ thuật ở một hệ thống nội bộ, không phải tấn công mạng, nhưng chưa nói là hệ thống nào. | **D**: AR (Andy Stone), EU, CN, **chưa tự kiểm** | ảnh chung `mt_dc_ky_su_papillion`, `mt_dc_may_chu`, `mt_dc_tu_may`, `mt_dc_lam_mat`; kho `st_mt_phong_may`, `st_mt_ky_su` |
| 22 | Hai sự cố riêng, cùng một ngày, đều bắt đầu từ một hệ thống bên trong mà người dùng không nhìn thấy. | **S**: tổng kết của điều phối từ câu 5 và 21. "Hệ thống bên trong" của Meta **chưa được Meta nói rõ** (câu 21); điều này là so sánh hình thức, không phải nguyên nhân giống nhau | ảnh chung `mt_dc_quat`, `mt_dc_clonee`, `mt_dc_prineville`, `mt_dc_odense`; kho `st_mt_quang_cao_b` |
| Thẻ cuối | Hai sự cố riêng, nhưng cả hai nằm ở tầng bên trong mà người dùng không thấy. | Rút từ câu 22; không hỏi, không thêm dữ kiện | **thật** `mt_status_wa_loi`, `mt_cl_wa_expand` |

## Điều chưa xác minh hoặc cần chủ dự án nhìn

- **Phân loại theo luật 11 (rà 16/12/2026, sau khi gộp skill):** mức D ở các câu 1, 10, 11, 14 (phần "Facebook, Instagram, WhatsApp"), 16, 17, 18, 21; mức S ở câu 14 ("hoàn toàn khác") và câu 22 ("hai sự cố riêng"). Reel này **dựng trước khi luật 11 gộp lại**, lời đọc đã đọc xong (đã tốn credit). Theo luật mới những câu D/S này chỉ được đăng nếu tự đọc lại nguồn gốc và nâng lên T, hoặc chủ duyệt ngoại lệ. `title.txt` hiện tại (dòng đầu 296 ký tự, có "Hai vụ riêng biệt, đều không phải tấn công mạng") **không đạt luật 9 và 11**; phương án tiêu đề ở `tieu-de-de-xuat.md` chờ chủ chọn.

- Các câu 1, 10, 11, 14, 16, 17, 18, 21 dựa hoàn toàn vào nguồn do điều phối cung cấp (D), người dựng chưa tự đọc. Số 287, 2.253, 51 nghìn, "cấp thẻ bằng tay", "hãng bay lớn nhất Ấn Độ" cần kiểm lại.
- Câu 22 nói "đều bắt đầu từ một hệ thống bên trong": với Microsoft là Host Agent trong kho lưu trữ (đã công bố), với Meta là "hệ thống nội bộ" chưa nêu tên. Hai chỗ khác bản chất; lời đọc do chủ dự án viết.
- "Nhiều công ty thuê kho này", "trên thế giới", "từng cụm máy": diễn đạt gần nghĩa của trang Azure, không phải nguyên văn.
- Trang Meta Status là của WhatsApp **Business Platform** (API cho doanh nghiệp), không phải WhatsApp thường: câu 18 không có hình thật.
- Chữ trên mọi hình thật là tiếng Anh gốc; giờ trên trang Azure là UTC, trang Meta là GMT+7. Lời đọc dùng giờ Việt Nam. Chữ trên trang quá nhỏ để đọc hết trên điện thoại; phụ đề nằm đè lên chữ của trang ở nhiều cảnh.
- Hình kho có người lạ (kỹ sư trong `st_ms_ky_su*` trông bực bội, hành khách, tiếp viên): không gán lỗi gì cho họ.
- Không ghi nguồn trên video và `title.txt` (chủ chốt 16/12/2026). Hồ sơ nguồn: `assets/credits.json`.

## Ngoại lệ luật skill (16/12/2026, chủ dự án duyệt: "Giữ lời, duyệt 2.303")

Reel kể hai vụ liên tiếp, nhiều số, nên 4 mục của `check.py` HỎNG do chính lời đọc và được bỏ qua RIÊNG cho reel này (không sửa `check.py` hay skill):
- tối đa 2 con số (lời có 11 số);
- câu 1 theo một trong ba kiểu mở (câu 1 không có "bạn", không có lời cấm);
- sau đáp án chỉ 1–3 câu (có 8 câu);
- số lớn quy ra vật quen thuộc (câu 11: 2.253).
Mọi mục khác phải đạt. Cách bỏ qua: tập lệnh bọc ngoài, không nằm trong repo, lọc đúng 4 nhãn đó khỏi bước kiểm trước khi chạy và bước giao hàng; kết quả `check.py` thật vẫn được chạy và ghi lại.

# Kiểm chứng — video ngắn "Messenger kẹt ảnh trưa 14/12 không phải lỗi máy bạn"

Viết theo skill `video-ngan` (bản 15/12/2026: chỉ đề tài công nghệ, nghiên cứu nhiều nguồn, chú thích dưới 380 ký tự,
luật 3 giây đầu). Ngày đọc nguồn: **15/12/2026** (giờ Việt Nam là UTC+7).

**Hình:** chủ dự án chốt 15/12/2026 "video tự vẽ thì vứt". Hình chính là **clip người và vật thật** (Pixabay).
Phần hình tự làm (`mk_*`, đủ một phần ba theo luật) **chỉ là màn hình điện thoại vẽ lại** kiểu `bill-gia-reel/`:
khung chat, hộp báo lỗi, danh sách chuyến bay, bảng trạng thái máy chủ, biểu đồ báo lỗi. Không nhân vật, không robot,
không đồ vật vẽ tay. Mọi màn hình vẽ đều có nhãn "Hình minh họa", không logo, không màu thương hiệu.

## Vì sao đề tài này đáng làm (`topic_why`)

- **tin:** 14/12/2026 Meta (Facebook, Instagram, WhatsApp, Messenger) trục trặc toàn cầu; cùng ngày dịch vụ lưu trữ
  đám mây Azure của Microsoft lỗi ở nhiều vùng gần 11 giờ (MS-ST, AP, INC). Bản kiểm chứng 15/12 của dự án ghi
  "Facebook và Microsoft sập ngày 14/12" là chuyện công nghệ đang lan trên Facebook Việt Nam.
- **vn:** trưa 14/12 người dùng Việt không gửi được ảnh qua Messenger, không đăng được ảnh lên Facebook (VTV, BLD).

## Sự cố, tận nguồn gốc

### Meta (Facebook, Instagram, WhatsApp, Messenger)

- **Giờ Việt Nam:** báo cáo lỗi tăng mạnh khoảng 11:12 trưa thứ Hai 14/12 (BLD); 11:45 vẫn tăng (VTV). Ở Mỹ là tối
  Chủ nhật 13/12: Instagram đỉnh hơn 34 nghìn báo cáo lúc 23:50 giờ miền Đông (AP).
- **Triệu chứng ở Việt Nam:** Facebook báo "Không thể tải ảnh lên"; Messenger gửi được chữ nhưng không gửi được ảnh;
  WhatsApp không gửi được ảnh, nhãn dán (VTV, BLD).
- **Kết thúc:** trang trạng thái Meta ghi đã xử lý xong lúc 7:20 sáng giờ Ireland, tức khoảng 14:20 giờ Việt Nam
  (SR). VTV 14:34: người dùng bắt đầu gửi lại được ảnh, một số tính năng chưa ổn định.
- **Nguyên nhân chính thức:** người phát ngôn Meta Andy Stone: "a technical issue in an internal system disrupted some
  of our services. This was not a cyber attack" (INC; newsquawk). **Meta chưa nói hệ thống nào hỏng.** Kịch bản
  không đoán: chỉ nói "một hệ thống nội bộ bị lỗi, không phải tấn công".
- **Liên quan tới Microsoft không:** chưa nguồn nào xác nhận. Hai công ty nói hai nguyên nhân riêng (INC). Kịch bản
  nói "cũng hôm đó", không nói sự cố này gây ra sự cố kia.

### Microsoft Azure (lưu trữ đám mây)

- **Thời gian:** "Between approximately 17:20 UTC on 13 December and 04:30 UTC on 14 December 2026" (MS-ST), tức
  00:20 tới 11:30 thứ Hai 14/12 giờ Việt Nam, khoảng 11 giờ 10 phút. Lời đọc: "gần nửa ngày".
- **Cái gì hỏng:** Host Agent (RDAgent), "a software component responsible for managing the underlying servers
  supporting Azure Storage"; "The agent was unexpectedly terminating or failing to start" (MS-ST). Lời đọc: "một
  chương trình nhỏ quản lý máy chủ lưu trữ bỗng tự tắt, không bật lại được". "Nhỏ" là cách nói của Dealy: một
  thành phần phụ chạy trên máy chủ, không phải cả hệ thống lưu trữ.
- **Vì sao nó tắt:** "indications of memory corruption within the agent" (MS-ST); bản cập nhật trực tiếp ghi "the
  failures may be associated with a recent software or configuration change" (ISD). Microsoft vẫn đang điều tra thay
  đổi cụ thể; bản rà soát sơ bộ hẹn trong 72 giờ (khoảng 17/12). Lời đọc dùng chữ **"nghi"**.
- **Dự phòng cũng hỏng:** cập nhật 21:49 UTC 13/12: "several Azure paired regions are also experiencing storage
  failures" (ISD, UR). Vùng ghép đôi (paired region) là vùng dự phòng của nhau.
- **Lan vì thay đổi phần mềm:** "We paused deployment activity across our standard deployment systems to prevent
  further expansion of the incident" (MS-ST); 20:53 UTC "we have observed the rate of new server failures stabilize"
  (ISD). Câu đáp án "phần mềm đó chạy trên mọi máy, kể cả máy dự phòng" là **giải thích của Dealy** rút từ hai ý
  trên (cùng thành phần chạy trên máy chủ lưu trữ ở cả vùng chính lẫn vùng ghép đôi, và cả hai cùng hỏng);
  Microsoft chưa viết nguyên câu này.
- **Ảnh hưởng:** máy ảo và cơ sở dữ liệu dựa trên kho đó cũng gián đoạn (MS-ST). IndiGo, hãng bay lớn nhất Ấn Độ,
  hủy **258 chuyến** theo danh sách hãng công bố (GN), "gần 300" theo Bộ Hàng không dân dụng Ấn Độ (AP). Lời đọc
  lấy mức thấp: **"hơn 250 chuyến"**.
- **Vùng bị ảnh hưởng:** bản sao cập nhật liệt kê vùng ở Mỹ, Canada, châu Âu, Tây Ấn Độ, Đông Nhật Bản; **không có
  vùng Đông Nam Á** (ISD). Kịch bản không nói người Việt bị ảnh hưởng bởi Azure.

## Con số và mốc năm (`check.py`: tối đa 2 số, 1 năm)

- 1 con số: 250 (chuyến bay). 0 mốc năm. Ngày "14/12" chỉ có trong tiêu đề và chú thích, không trong lời đọc
  (lời đọc nói "trưa thứ Hai vừa rồi", đúng với bài đăng 16–18/12).

## Móc câu, 3 giây đầu

- `mo_dau='chuyen-cua-ban'`: chính người xem trưa thứ Hai gửi ảnh không đi.
- Câu 1 (9 từ, kiểu `'ban'`): "Bạn gửi ảnh qua Messenger, nó cứ quay mãi." Chưa có đáp án.
- Giây 0: tay người thật cầm điện thoại gõ (clip `st_tay_go_dien_thoai`); giây ~0,9: màn hình chat vẽ lại, ngón chạm
  nút gửi ảnh; giây ~2: ảnh trong khung chat quay vòng "Đang gửi…".
- Người xem thắc mắc: máy mình lỗi hay sao, và vì sao một lỗi lại làm kẹt cả thế giới cùng lúc?
- Câu 9 trả lời (bắt đầu ở khoảng 61% lời đọc): Microsoft nghi một thay đổi phần mềm mới, phần mềm đó chạy trên mọi
  máy, kể cả máy dự phòng.
- Cú lật (câu 8): đáng lẽ còn vùng dự phòng, nhưng vùng dự phòng cũng hỏng.
- Việc tự thử được (câu 10): ảnh kẹt thì mở trang theo dõi sự cố (Downdetector), số báo lỗi vọt lên là lỗi ở phía họ.
  Downdetector là trang VTV và AP dùng để đếm báo cáo trong sự cố này.
- Câu kết đảo: Internet to vậy, có lúc chỉ treo trên một chương trình nhỏ. Hình cuối là khung chat kẹt ảnh, gần giống
  hình đầu.

## Sáu điều chiều sâu (SKILL.md mục 1)

1. Câu mở dính tới người xem: ảnh Messenger không đi trưa thứ Hai.
2. Góc Việt Nam: người dùng Việt trưa 14/12 (VTV, BLD); người cụ thể: hãng bay IndiGo và hành khách.
3. Vì sao và chạy thế nào: một thành phần quản lý máy chủ tắt, kho đứng, mọi dịch vụ dựa vào kho đứng theo.
4. Cú lật: có dự phòng mà dự phòng cũng hỏng.
5. Vật thật, tự thử được: trang theo dõi sự cố trên chính điện thoại người xem.
6. Đổi gì cho người xem: lần sau ảnh kẹt, kiểm trước khi gỡ app, đổi mạng.

## Nghiên cứu xem người ta đang nói gì (14 ngày)

- **Báo trong nước (đọc được):** VTV "Facebook, Instagram, Messenger gặp sự cố toàn cầu" (14/12 14:34); Báo Lâm Đồng
  (14/12 14:00); các bài trên Báo Mới lấy từ VTC News, VietnamPlus, Tiền Phong, An Ninh Thủ Đô, Báo Đà Nẵng cùng ngày.
  Báo Việt chỉ viết về Meta, gần như không bài nào nói Azure hay chuyến bay Ấn Độ: đó là phần Dealy có thể kể thêm.
- **Báo nước ngoài (đọc được):** AP qua ABC7, Inc., Silicon Republic, International Finance, Gulf News, UptimeRobot.
  Inc. đặt tiêu đề "the fallout went far beyond your phone" (chuyện chuyến bay): góc "lỗi nhỏ, hậu quả ngoài đời"
  đang được báo lớn dùng.
- **Facebook Việt Nam:** bản kiểm chứng 15/12 của dự án (xuhuong24h, mục "chuyện công nghệ đang lan") ghi "Facebook và
  Microsoft sập ngày 14/12". Không đọc được lượt xem reel vì Facebook chặn khi không đăng nhập.
- **YouTube, TikTok:** trang tìm kiếm YouTube chặn công cụ đọc trang (robots), TikTok không hiện lượt xem khi không
  đăng nhập: **chưa đọc được video nào về sự cố này đang lên bao nhiêu**. Mẫu chung từ bản kiểm chứng 15/12: tin sự cố
  công nghệ ở Việt Nam trung vị 115 nghìn lượt (1 mục), video giải thích có cú lật và vật thật mạnh nhất.

## Nguồn

| Mã | Trang | Ngày |
|---|---|---|
| MS-ST | [Azure status history, tracking ID YG6T-SK8](https://azure.status.microsoft/en-us/status/history/) | đọc 15/12/2026 |
| ISD | [IsDown: bản sao các cập nhật trực tiếp của Microsoft cho sự cố này](https://isdown.app/status/azure/incidents/710509-azure-storage-experiencing-issues-across-multiple-regions) | 13–14/12/2026 |
| UR | [UptimeRobot: Inside the Azure Storage Outage That Disrupted IndiGo Flights](https://uptimerobot.com/knowledge-hub/reports-research/azure-outage-december-2026/) | 15/12/2026 |
| AP | [ABC7 (AP): Microsoft and Meta products, including Instagram and WhatsApp, suffer outages](https://abc7.com/story/microsoft-meta-products-including-instagram-whatsapp-suffer-outages/20162048/) | 14/12/2026 |
| INC | [Inc.: Meta and Microsoft Went Down Again. This Time, the Fallout Went Far Beyond Your Phone](https://www.inc.com/chris-morris/meta-microsoft-down-again-fallout-went-far-beyond-your-phone/91451043) | 14/12/2026 |
| SR | [Silicon Republic: Meta and Microsoft report service outages](https://www.siliconrepublic.com/enterprise/meta-microsoft-azure-instagram-facebook-whatsapp-outages) | 14/12/2026 |
| IF | [International Finance: Meta outage hits Instagram, Facebook, WhatsApp as Microsoft Azure reports disruptions](https://internationalfinance.com/technology/meta-outage-hits-instagram-facebook-whatsapp-as-microsoft-azure-reports-disruptions/) | 14/12/2026 |
| GN | [Gulf News: IndiGo hit by Microsoft outage: What passengers need to know](https://gulfnews.com/business/aviation/indigo-hit-by-microsoft-outage-what-passengers-need-to-know-1.500782491) | 14/12/2026 |
| VTV | [VTV: Facebook, Instagram, Messenger gặp sự cố toàn cầu](https://vtv.vn/facebook-instagram-messenger-gap-su-co-toan-cau-100261214140201921.htm) | 14/12/2026 |
| BLD | [Báo Lâm Đồng: Facebook, Messenger, Instagram và WhatsApp cùng gặp lỗi, người dùng Việt Nam không gửi được ảnh](https://baolamdong.vn/facebook-messenger-instagram-va-whatsapp-cung-gap-loi-nguoi-dung-viet-nam-khong-gui-duoc-anh-478705.html) | 14/12/2026 |
| NQ | [Newsquawk: lời Andy Stone, người phát ngôn Meta](https://www.newsquawk.com/headlines/meta-meta-spokesperson-andy-stone-says-earlier-today-a-technical-issue-in-an-internal-system-disrupted-some-of-its-services-and-it-was-not-a-cyber-attack) | 14/12/2026 (chỉ thấy tiêu đề trong kết quả tìm) |

Các trang đọc qua công cụ tải trang (bản tóm tắt kèm câu trích), chưa mở bằng trình duyệt. The Hill và RTÉ chặn
công cụ đọc trang. Nếu Microsoft đăng bản rà soát sơ bộ (khoảng 17/12) trước khi đăng reel, đọc lại câu 9: nếu
Microsoft nói rõ thay đổi nào thì sửa chữ "nghi".

## Màn hình vẽ lại (`doc/canh/meta_microsoft_sap.py`)

Chữ trên các màn hình là minh họa, không đọc thành lời: "Không thể tải ảnh lên" theo VTV; lời Meta dịch sát câu của
Andy Stone; giờ trên bảng sự cố đổi từ giờ UTC của Microsoft sang giờ Việt Nam; tên thành phố trên danh sách chuyến
bay là ví dụ, không phải chuyến hủy thật.

## Ảnh thật đúng sự kiện: ứng viên (15/12, chưa kiểm giấy phép)

Chủ dự án muốn hình thật của đúng sự kiện/sản phẩm và không muốn chữ ghi nguồn hiện trong video. Máy chủ đám mây
của Claude không mở được Wikimedia Commons (bị chặn), nên mới có tên file từ kết quả tìm kiếm, **chưa đọc được giấy
phép**. Commons phần lớn là CC BY / CC BY-SA, mà `reel.js` tự ghi tên tác giả lên khung: muốn khung sạch thì chỉ
nhận file CC0 / phạm vi công cộng, hoặc clip Pixabay (không bắt ghi tên).

| Cảnh | File Commons | Ghi chú |
|---|---|---|
| Trụ sở Meta | File:Meta_Headquarters_Sign.jpg; File:Meta_HQ_2023.png; Category:Facebook's_Menlo_Park_Headquarters | biển tên Meta thật |
| Trung tâm dữ liệu Azure | File:Wenatchee_washington_azure_datacenter_aerial_1.jpg; File:Microsoft_Data_Center_Middenmeer,_the_Netherlands_-_1.jpg; File:20210925_Microsoft_datacenter_i_Staffanstorp_60_(51515782920).jpg | tòa nhà Microsoft thật |
| Phòng máy chủ Microsoft | File:Microsoft_Bing_Maps'_datacenter_-_Flickr_-_Robert_Scoble.jpg | Flickr, thường CC BY |
| Máy bay IndiGo | File:IndiGo_VT-IJB_A320neo_Mumbai_Apr22_R16_05934.jpg; Category:VT-IZX_(aircraft) | máy bay hãng thật |
| Phòng máy chủ chung | File:Rear_of_rack_at_NERSC_data_center_-_closeup.jpg (NERSC là phòng thí nghiệm nhà nước Mỹ, có thể là phạm vi công cộng) | |

Ảnh báo chí (AP, Reuters) của sự cố có bản quyền, không dùng.

## Hình, chốt 16/12 (giờ Việt Nam)
Chủ chọn "Không ghi tên": không dùng ảnh Commons CC BY/BY-SA (bắt in tên tác giả trên hình). Bỏ hết 10 cảnh màn hình
điện thoại vẽ lại (mk_*) và file doc/canh/meta_microsoft_sap.py. Toàn bộ 25 hình là clip người/vật thật từ Pixabay.
reel.js thôi in dòng "Video: tác giả · Pixabay/Pexels" lên khung, vì hai giấy phép này không bắt ghi tên
(credits.json vẫn ghi đủ). Hệ quả: check.py báo HỎNG mục "ít nhất 1/3 thời lượng là hình tự làm" (0%), mục này
trái với yêu cầu của chủ, chờ sửa luật trong skill; run.py sẽ dừng ở mục này trước bước tốn credit cho tới khi sửa.

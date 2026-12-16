# Nguồn đã tự đọc lại (mức T), 16/12/2026: vì sao Facebook báo mất mạng dù wifi vẫn đầy

Tiêu đề chủ đưa: "Vì sao Facebook báo mất mạng dù wifi vẫn đầy — Start here". **Cách hiểu:** "Start here" là nhãn của video (video mở đầu chuỗi), không phải một phần lời đọc hay tiêu đề đăng; xem `tieu-de-de-xuat.md`/`title.txt` (tạm). Chủ sửa nếu hiểu khác.

Mọi nguồn bên dưới do người dựng **tự mở và đọc nguyên văn** (curl về HTML rồi đọc, và chụp cuộn bằng Playwright + Edge) ngày 16/12/2026. Không dùng bài báo tổng hợp.

| Mã | Nguồn | Ngày ghi trên trang | Trạng thái |
|---|---|---|---|
| AP | [Apple Platform Support, mục "Connected to Wi-Fi but no internet access"](https://support.apple.com/guide/platform-support/supc4380e13e/web) | "Published Date: October 21, 2026" | **T** |
| CP | [Apple Support, "Use captive Wi-Fi networks on your iPhone or iPad"](https://support.apple.com/en-us/102554) | "Published Date: December 15, 2026" | **T** |
| WI | [Android Developers, WifiInfo.getRssi()](https://developer.android.com/reference/android/net/wifi/WifiInfo) | không ghi ngày | **T** |
| WM | [Android Developers, WifiManager.calculateSignalLevel()](https://developer.android.com/reference/android/net/wifi/WifiManager) | không ghi ngày | **T** |
| NC | [Android Developers, NetworkCapabilities](https://developer.android.com/reference/android/net/NetworkCapabilities) | không ghi ngày | **T** |
| MT | [Engineering at Meta, "More details about the October 4 outage"](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) | "POSTED ON OCTOBER 5, 2021" | **T** |

## Dữ kiện (nguyên văn, cắt ≤125 ký tự)

| Dữ kiện | Mức | Nguyên văn |
|---|---|---|
| Android đo cường độ sóng của mạng wifi đang nối | T | WI: "Returns the received signal strength indicator of the current 802.11 network, in dBm." |
| Android đổi số đo thành mức sóng để hiện cho người dùng | T | WI: "Use WifiManager.calculateSignalLevel(int) to convert this number into an absolute signal level which can be displayed to a user." |
| Mức sóng xếp từ yếu tới mạnh | T | WM: "the RSSI signal quality rating, in the range [0, getMaxSignalLevel()], where 0 is the lowest (worst signal)" |
| Android ghi riêng việc đã thấy kết nối internet thật hay chưa | T | NC: "NET_CAPABILITY_VALIDATED bit indicates that the system found actual connectivity to the general Internet the last time it checked." |
| Mạng cấu hình để ra internet vẫn có thể không có kết nối | T | NC: "The NET_CAPABILITY_INTERNET capability means that the network is configured to reach the general Internet. It may or may not actually provide connectivity" |
| Máy nối được wifi nhưng không ra được internet, do DHCP, DNS hoặc sự cố mạng | T | AP: "The device successfully connects to the Wi-Fi network but can’t reach internet services, often due to DHCP configuration issues, DNS problems, or network outages." |
| Máy hiện "No Internet Connection" dưới tên wifi | T | AP: "“No Internet Connection” appears below the network name in Settings > Wi-Fi." |
| Wifi công cộng có đăng nhập, ở quán cà phê, khách sạn, sân bay | T | CP: "Captive networks are public networks that you subscribe to and pay for." "You can find these networks in coffee shops, internet cafes, hotels, airports" |
| Hủy đăng nhập thì máy báo mạng không nối với internet | T | CP: "If you joined the network from the Wi-Fi screen and saw the More Info button, a message says that the network isn't connected to the internet." (mục "If you cancel before you log in to the network") |
| Lệnh bảo trì làm đứt mạng nối các trung tâm dữ liệu | T | MT: "a command was issued ... which unintentionally took down all the connections in our backbone network, effectively disconnecting Facebook data centers globally." |
| Ngày sự cố | T | MT: tiêu đề "More details about the October 4 outage"; đăng "OCTOBER 5, 2021" ("yesterday’s outage") |
| DNS là cuốn danh bạ của internet | T | MT: "DNS is the address book of the internet, enabling the simple web names we type into browsers to be translated into specific server IP addresses." |
| Máy chủ DNS của Facebook không truy cập được, cả internet không tìm ra | T | MT: "our DNS servers became unreachable even though they were still operational. This made it impossible for the rest of the internet to find our servers." |
| Cách thử | T | AP: "Test the same Wi-Fi network with another device to determine if the issue affects multiple devices." "Try connecting the device to a different Wi-Fi network" |

- **Trang KHÔNG nói (không viết trong video):** ứng dụng Facebook quyết định hiện "mất mạng" bằng cách nào (trang trợ giúp Facebook cần đăng nhập, không đọc được); iPhone tính số vạch wifi ra sao (chỉ đọc tài liệu Android); sự cố nào ngày 14/12/2026 làm Facebook báo mất mạng (trang Meta Status chỉ có Ads Manager và WhatsApp Business, đã dùng ở reel khác).
- **Không dùng:** "Facebook báo mất mạng khi Android kiểm tra thất bại" (suy ra, mức S, không nguồn nào nói); mọi số liệu "bao nhiêu phần trăm lỗi là do DNS" (không có nguồn).
- Lời đọc nói rõ "Android" ở câu 2 và 3 vì chỉ đọc tài liệu Android; không nói iPhone làm giống.

## Từng câu: nguồn, mức, hình (luật 11 và luật hình chứng minh)

Mức: T = đã đọc nguồn chính; K = câu không nêu dữ kiện. Câu 6 đáp án (53% lời đọc). Hình: `wf_*` là ảnh chụp cuộn trang công khai, câu đang đọc **tô vàng** trên chính trang; `st_*` là clip kho (phụ).

| Câu | Lời đọc (SHOW) | Mức | Nguồn | Hình chứng minh điều gì | Kết luận hình |
|---|---|---|---|---|---|
| 1 | Wifi nhà bạn đầy vạch mà Facebook vẫn báo mất mạng. | K | câu mở, không nêu dữ kiện | st_tay_wifi: tay người cầm điện thoại (kho, không thấy biểu tượng wifi); wf_ap_look_a: trang Apple tô vàng "appears below the network name" (dòng "No Internet Connection" dưới tên wifi); wf_ap_hdr_a: tiêu đề mục "Connected to Wi-Fi but no internet access". Cho thấy đúng tình huống wifi nối mà không có internet, nhưng không phải màn hình Facebook báo lỗi | một phần |
| 2 | Android đo cường độ sóng của mạng wifi đang nối để hiện cho bạn, và ghi riêng việc đã thấy kết nối internet thật hay chưa. | T | WI, WM, NC | wf_wi_rssi: getRssi "received signal strength indicator of the current 802.11 network" tô vàng; wf_wm_level: "RSSI signal quality rating"; wf_wi_conv: "convert this number into an absolute signal level which can be displayed to a user"; wf_wm_range: "should be used any time a signal is being shown"; wf_nc_val2: NET_CAPABILITY_VALIDATED "successfully validated" | chứng minh |
| 3 | Vì một mạng được cấu hình để ra internet vẫn có thể không có kết nối. | T | NC | wf_nc_cap: "It may or may not actually provide connectivity" tô vàng; wf_ap_hdr_b: tiêu đề mục Apple "Connected to Wi-Fi but no internet access" | chứng minh |
| 4 | Apple mô tả đúng tình huống này: máy nối được wifi nhưng không ra được internet, thường do lỗi DHCP, lỗi DNS hoặc sự cố mạng. | T | AP | wf_ap_what: "reach internet services" tô vàng; wf_ap_dns: "DHCP configuration issues, DNS problems, or network outages" tô vàng; wf_ap_look_b: dòng "No Internet Connection" dưới tên wifi | chứng minh |
| 5 | Wifi quán cà phê, khách sạn, sân bay thường có trang đăng nhập, và hủy đăng nhập thì máy báo mạng không nối với internet. | T | CP | st_quan: người dùng điện thoại ở quán cà phê (kho, phụ); wf_cp_places: "coffee shops, internet cafes, hotels, airports" tô vàng; wf_cp_what_a: "Captive networks are public networks" tô vàng; wf_cp_login: "wait for a login screen to appear"; wf_cp_msg: "the network isn't connected to the internet"; wf_cp_after: "you should be able to access the internet" | chứng minh |
| 6 | Có khi mạng nhà bạn ổn và Facebook mới là bên mất kết nối: ngày 4/10/2021, một lệnh bảo trì vô tình làm đứt toàn bộ mạng nối các trung tâm dữ liệu của họ. | T | MT | wf_mt_top: đầu bài "More details about the October 4 outage"; st_may_chu: phòng máy chủ (kho, phụ, không phải của Facebook); wf_mt_cmd: "unintentionally took down all the connections in our backbone network" tô vàng; wf_mt_disc: "effectively disconnecting Facebook data centers globally" tô vàng | chứng minh |
| 7 | Máy chủ DNS của Facebook trở nên không truy cập được, và cả internet không còn tìm ra máy chủ của họ. | T | MT | wf_mt_dns_a và wf_mt_dns_b: "DNS is the address book of the internet" tô vàng; wf_mt_bgp: "our DNS servers became unreachable even though they were still operational" tô vàng; wf_mt_find: "impossible for the rest of the internet to find our servers" tô vàng | chứng minh |
| 8 | Muốn biết lỗi ở đâu, thử cùng wifi đó trên một thiết bị khác, rồi thử máy bạn trên một wifi khác. | T | AP | wf_ap_test_a và wf_ap_test_b: "Test the same Wi-Fi network with another device" / "determine if the issue affects multiple devices" tô vàng; wf_ap_other: "Try connecting the device to a different Wi-Fi network" (tô "networking functionality") | chứng minh |
| Thẻ cuối | Bạn thử hai cách đó rồi bình luận xem lỗi nằm ở đâu nhé. | K | câu chốt mời thử (luật mời thử, `cho_thu=True`) | st_tay_hai: tay người cầm điện thoại bấm (kho, phụ) | chung |

## Hình thật (luật 2)

Đề tài **có** hình thật của chính nó: 29 clip chụp cuộn các trang tài liệu/blog công khai của Apple, Android Developers và Engineering at Meta, câu đang đọc tô vàng (chỉ tô, không đổi chữ). Chữ trên hình là tiếng Anh gốc của trang. **Không có** màn hình ứng dụng Facebook báo "mất mạng": Facebook không công bố tài liệu và không có clip dùng được giấy phép, nên hình ở câu 1 chỉ cho thấy đúng tình huống qua trang Apple.
Clip kho (Pixabay, chỉ phụ): `st_tay_wifi` (tay cầm điện thoại), `st_quan` (quán cà phê), `st_may_chu` (phòng máy chủ), `st_tay_hai` (thẻ cuối). Đã loại 2 clip kho không khớp (một clip đèn sân khấu, một người đi đường).
Giấy phép: ba trang công khai của Apple, Google (Android Developers) và Meta; các trang không cấp giấy phép riêng. **CHỦ CẦN XÁC NHẬN LẠI** cho Apple và Meta (xác nhận chung trước đây chỉ nêu tư liệu chính thức của Google và Microsoft). Không ghi nguồn trên video.

## Điều chưa xác minh hoặc cần chủ dự án nhìn

- 11max có thể đọc lệch "DHCP", "DNS", "wifi", "Android". Chủ tự nghe bản đọc thử.
- Hook "Facebook vẫn báo mất mạng" là tình huống người xem gặp; reel không khẳng định ứng dụng báo lỗi theo cơ chế nào.
- Câu 6 dùng sự cố 4/10/2021 làm ví dụ (một mốc năm); reel không nói sự cố 14/12/2026 vì chưa có nguồn gốc về ứng dụng Facebook.
- `topic_why` ở `script.py` thuộc khóa `sai` (người xem hiểu sai nguyên nhân); không có tin tuần này.
- Nhãn "Start here": xem đầu tệp.

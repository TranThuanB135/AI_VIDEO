# Đề xuất tiêu đề: đợt tăng giá card Radeon tháng 12 được cho là hoãn (25/12/2026)

- Làm ngày 25/12/2026 theo skill `tieu-de`. Đầu vào: `research.md` (nguồn N1 PC Gamer, N2 NoobFeed đã tự đọc) và `script.py` (6 câu thân bài, câu kết và câu chào, `mo_dau` dang-xay-ra).
- **Tiêu đề chủ chốt (giữ nguyên trong `title.txt` và `script.py`):** "AMD hoãn tăng giá card đồ họa dịp cuối năm, nhưng đợt tăng năm 2027 có thể mạnh hơn".
- **Người duyệt đề tài (subagent riêng, 25/12/2026) khuyên đổi**, ba lỗi: (a) "AMD hoãn": PC Gamer ("led by the AIBs"), Wccftech 20/12, FPS Review 21/12 và Club386 đều nói bên bán card (hãng đối tác) hoãn; chỉ bài Wccftech 16/12 và MemoryZone 16/12 nói AMD hoãn; không bài nào nói AMD xác nhận; (b) nói như sự thật, không có "được cho là", trong khi mọi nguồn gọi là tin chưa xác nhận; (c) "mạnh hơn" là nhận định của PC Gamer, không có số. Lời lẽ: video nói bị động và "được cho là"; mô tả `title.txt` ghi rõ tin chưa xác nhận và nguồn chưa thống nhất ai hoãn. Nếu chủ giữ tiêu đề cũ thì video đang LỆCH tiêu đề.
- Chỉ dùng dữ kiện mức **T**. Không dùng: giá GDDR6 50 lên 60 đô, tên hãng làm card, giá ở Việt Nam, khuyên mua hay chờ.

## Phương án A

**Tiêu đề:** Đợt tăng giá card Radeon tháng 12 được cho là hoãn, đầu năm sau có thể tăng mạnh hơn
**Kiểu:** sự việc
**Căn cứ:** “The proposed December Radeon graphics card price increase has reportedly been postponed” và “it might well be even more significant than was being proposed in December”
**Vì sao:** giữ đúng độ chắc ("được cho là", "có thể"), không nói ai hoãn; khớp câu 2 và 3. Đề xuất của người duyệt đề tài.

## Phương án B

**Tiêu đề:** Giá card đồ họa tăng khoảng 6% trong tháng 12 và 50% cả năm, dù đợt tăng Radeon được cho là hoãn
**Kiểu:** con số
**Căn cứ:** “GPU prices have increased by another 6% during December”; “approximately 50% more expensive throughout 2026”
**Vì sao:** khớp câu 5. Rủi ro: hai số là giá card nói chung (10 thị trường), dễ đọc thành giá Radeon hoặc giá ở Việt Nam.

## Phương án C

**Tiêu đề:** Đợt tăng giá card Radeon dịp cuối năm được cho là hoãn, nhưng đợt tăng năm 2027 có thể mạnh hơn
**Kiểu:** cần biết
**Căn cứ:** “has reportedly been postponed”; “it might well be even more significant than was being proposed in December”
**Vì sao:** gần nguyên văn tiêu đề chủ chốt, chỉ đổi "AMD hoãn" thành "được cho là hoãn" và nói bị động. Khoảng 95 ký tự.

## Khuyến nghị

Chọn: phương án A. Chủ quyết cuối. Máy kiểm `kiem_tieu_de.py` (25/12/2026): ba phương án không HỎNG sau khi rút ngắn; tiêu đề chủ chốt cũng không HỎNG về độ dài và câu mồi (lệch là lệch nguồn, máy không bắt được).

## Chủ dự án chọn

**Phương án A** (chủ chọn 25/12/2026: "Sửa tiêu đề rồi làm tiếp", theo khuyến nghị của người duyệt). Đã ghi vào `title.txt` và `script.py`. Tiêu đề chốt ban đầu bị bỏ: "AMD hoãn tăng giá card đồ họa dịp cuối năm, nhưng đợt tăng năm 2027 có thể mạnh hơn".

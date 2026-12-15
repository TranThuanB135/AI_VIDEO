# -*- coding: utf-8 -*-
# Mỗi dòng: (lời đọc, chữ to trên màn hình, các cảnh)
LINES = [
 ("Bị IShowSpeed đá ngã, robot tự bật dậy.",
  "Bị đá ngã|vẫn [[tự bật dậy]]", ["kick", "getup"]),
 ("Nhưng đưa nó một cái cốc thì sao?",
  "Còn cầm|[[một cái cốc]]?", ["cupq"]),
 ("Ngày mười tháng mười hai ở Thâm Quyến, robot lộn ngược, nhảy xa gần bốn mét.",
  "Thâm Quyến, [[10/12]]", ["map", "flip", "jump"]),
 ("Vậy mà theo giới nghiên cứu, cầm cái cốc vẫn cực khó với robot.",
  "Cầm cốc: [[cực khó]]", ["cupfail", "quote"]),
 ("Đó là nghịch lý Moravec: việc ta thấy dễ nhất lại khó nhất với máy.",
  "Nghịch lý [[Moravec]]", ["scale", "scale2"]),
 ("Da tay bạn có khoảng mười bảy nghìn đầu dò cảm giác.",
  "Tay bạn: [[~17.000]]|đầu dò cảm giác", ["handdots", "tipzoom"]),
 ("Tay robot thường chỉ có ít cảm biến, hầu như chỉ để biết đã chạm hay chưa.",
  "Tay robot: [[chạm hay chưa]]", ["robothand", "binary"]),
 ("Thử đeo găng tay dày rồi nhặt một cây tăm, bạn sẽ hiểu robot thấy gì.",
  "[[Thử ngay:]] găng dày|nhặt cây tăm", ["glove", "glove2"]),
 ("Nhưng gây tê đầu ngón tay, chính con người cũng không còn bóp vừa lực.",
  "Tê ngón tay:|[[người cũng vụng]]", ["numb", "gauge"]),
 ("Còn dữ liệu: chữ dạy chatbot, một người đọc trăm nghìn năm mới hết. Dữ liệu cầm nắm cho robot ít hơn rất nhiều.",
  "Dữ liệu: [[100.000 năm]]|đọc chữ", ["books", "books2", "compare"]),
 ("Robot Việt Motion 2 của VinMotion cũng đấm bốc, nhảy múa. Còn nhà máy cần đôi tay nhấc, giữ linh kiện.",
  "Robot Việt cũng|[[đấm bốc, nhảy múa]]", ["vn", "dance", "factory"]),
 ("Nên những việc cần tay khéo, như nấu ăn hay dọn nhà, sẽ là việc robot làm được muộn nhất.",
  "Tay khéo:|việc [[máy làm muộn nhất]]", ["cook", "clean", "end"]),
]
SOURCES = "Nguồn: UC Berkeley (Goldberg, 2025) · Vallbo & Johansson 1984|Fabisch và cộng sự 2025 · Johansson & Flanagan 2009 · tin 10/12/2026"

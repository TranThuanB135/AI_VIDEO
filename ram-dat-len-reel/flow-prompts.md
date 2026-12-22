# Prompt Google Flow: 4 clip lấp khe thiếu hình (viết 21/12/2026, CHƯA tạo)

Theo skill `prompt-video-chi-tiet` và chỉ thị của chủ 21/12/2026: "Tạo flow chứ ko dùng gemini. Lưu ý khớp bối cảnh." Lời đọc không đổi (mã kịch bản `63cc120805`). Việc tạo clip làm ở phiên có Chrome.

## 1. Vì sao cần bốn clip này (từ `do-khe.md`, khe đo thật sau khi thu giọng)

| Chỗ thiếu | Hiện có | Đổi thành |
|---|---|---|
| Cuối câu 6 (giây 27,8 đến 33,9, khoảng 6,1 giây): `r_lung_dt` thiếu 2,2 giây, cô gái đứng hình cầm điện thoại | `r_lung_dt` (đoạn bàn làm việc 3,6 đến 6,1) | **hai clip Flow mới F1 và F2** thay `r_lung_dt` |
| Thẻ cuối: `r_hai_may` thiếu 0,2 giây **và lặp** đoạn bàn làm việc 5,2 đến 7,0 với `r_nhin_hai_may` | `r_hai_may` | **F3** thay `r_hai_may` (hết lặp) |
| Hình cuối `r_wafer_chong` thiếu 1,3 giây (khe 4,6 giây, clip 3,3 giây) | `r_wafer_chong` | **F4** thay `r_wafer_chong` |

Các chỗ thiếu nhỏ còn lại (`r_lat_ram` 0,7; `r_wafer_cau_vong` 0,7; `r_mc_tien` 0,5; `r_mo_laptop` 0,5; `r_wafer_vien` 0,4; `r_dat_lai` thiếu nếu cắt dài) **không cần clip mới**: sau khi F4 thay `r_wafer_chong` thì wafer giây 6,7 đến 10 trống, `r_lung_dt` và `r_hai_may` bỏ ra thì bàn làm việc giây 3,6 đến 7 trống, nên dời khe `tu/den` trong `tai-nguyen.json` và chỉnh điểm `at` trong `script.py`, rồi đo lại. Việc đó làm sau khi có F1 đến F4, không tốn credit.

## 2. Độ dài từng clip (tính từ khe thật, cộng 0,3 giây chuyển cảnh, làm tròn lên số giây nguyên vì Flow tạo theo giây)

Mốc theo `timeline.json` của bản giọng đã thu (giây trong phim). Điểm cắt `at` dự kiến ở cột cuối (trừ 0,06 giây như `reel.js`).

| Mã | Khóa dự kiến | Câu | Khe trong phim | Khe (giây) | Khe + 0,3 | **Tạo (giây)** | Điểm `at` dự kiến |
|---|---|---|---|---|---|---|---|
| F1 | `f_ke_thua` | 6 | 27,8 đến 30,3 | 2,5 | 2,8 | **3** | "giá chip" |
| F2 | `f_cho_doi` | 6 | 30,3 đến 33,9 | 3,6 | 3,9 | **4** | "nửa cuối" (lấp cả khoảng lặng cuối câu 6) |
| F3 | `f_gat_dau` | thẻ cuối | 36,3 đến 38,3 | 2,0 | 2,3 | **3** | "chưa dừng" |
| F4 | `f_wafer_lui` | thẻ cuối | 38,3 đến 42,9 | 4,6 | 4,9 | **5** | "còn mốc" |

Ghi chú: sau F1 và F2, câu 6 còn `r_dat_lai` (24,5 đến 26,1; clip 2,0 giây, đủ) và `r_lac_dau` (26,1 đến 27,8; clip 2,2 giây, đủ). Thẻ cuối còn `r_nhin_hai_may` (33,9 đến 36,3; clip 2,4 giây, đủ). Khoảng lặng cuối câu 6 (giọng nói xong khoảng giây 31,3, thẻ cuối bắt đầu nói giây 34,0) khoảng 2,6 giây: F2 phải đứng được trong lúc đó (người yên, thở, chớp mắt).

## 3. Khớp bối cảnh: dùng ảnh tham chiếu

Đã trích bốn khung từ các clip đã cắt logo vào `assets/flow_ref/` (JPG 1080x1920). Khi tạo ở Flow, **đưa khung tham chiếu vào làm ảnh khởi đầu hoặc "thành phần" (nếu Flow có)**; nếu Flow không có thì vẫn tả đủ trong prompt dưới đây.

| Tệp tham chiếu | Dùng cho | Khung này cho thấy |
|---|---|---|
| `ref_cua_hang_cuoi_lac_dau.jpg` | F1 | cô gái ở cửa hàng linh kiện, nhìn sang trái ra cửa sổ, kệ hộp carton nâu trơn bên trái, ánh sáng cửa sổ từ trái |
| `ref_ban_mo_laptop.jpg` | F2, F3 | bàn gỗ sáng, tường trắng ngà, laptop bạc trơn, điện thoại đen tắt màn trên bàn, ánh sáng từ trái |
| `ref_ban_nhin_dien_thoai.jpg` | F2, F3 (tư thế, khung hình) | cùng cô gái, cùng bàn, điện thoại mặt lưng đen hai ống kính |
| `ref_wafer_cuoi.jpg` | F4 | tấm wafer bóng trên đế xám, hai tấm xếp sau, bàn phòng thí nghiệm đen mờ, vân cầu vồng |

**Nhân vật (giống hệt mọi clip của reel):** phụ nữ Việt Nam khoảng 38 tuổi, tóc đen thẳng ngang vai buộc đuôi thấp, vài sợi tóc rời, áo len cardigan cotton xám nhạt khoác ngoài áo thun trắng trơn, không trang sức, không đồng hồ.

## 4. Thông số chung khi tạo ở Flow

- Model **Omni Flash 1.2**, **360p**, khổ **dọc 9:16**, một video mỗi prompt, **tắt tiếng sau khi tải** (không cần âm thanh).
- Độ dài đúng như cột "Tạo (giây)" ở mục 2 (3, 4, 3, 5 giây).
- Sau khi tải: cắt khung bỏ dấu sao Flow nếu có (x 0,07 đến 0,93, y 0 đến 0,86, phóng 1080x1920) bằng đường `tai_nguyen.py` như clip Gemini, ghi `cat_logo=True` ở `credits.json`; xem khung đầu, giữa, cuối từng clip rồi mới dùng.
- Không tạo lại clip trượt nếu chưa hỏi chủ (skill mục 6).

## 5. Bốn prompt (tiếng Anh; mỗi clip MỘT hành động chính)

Khối STYLE, REALISM DETAILS và MUST NOT APPEAR giống nhau cho cả bốn, chép từ prompt Gemini đã dùng để hình giống nhau. Ghi một lần ở cuối mục này (mục 5.5); mỗi prompt ghép đầu + khối chung.

### F1 `f_ke_thua` (3 giây)

Tiêu đề: Woman's fingertips glide along a nearly empty shelf in a computer parts shop.
PURPOSE: show that supply is tight: a shelf with only a few boxes and wide empty gaps, one hand touching it. Not showing any price.
SCENE: the same small computer-parts shop as the reference image, daytime, plain light-grey walls, glass shelves holding only three plain brown cardboard boxes with no printing, spaced far apart with wide empty gaps of bare shelf between them, a white blank price tag at the shelf edge with no writing, soft daylight from the shop window on her left.
SUBJECT AND ACTION: the same woman as in the reference image (Vietnamese, about 38, straight black shoulder-length hair tied in a low ponytail with a few loose strands, light grey cotton cardigan over a plain white t-shirt, no jewelry, no watch). ONE action: her right hand, fingers lightly extended, glides slowly from left to right along the front edge of the shelf, her fingertips passing over the bare gaps between the boxes, for the whole 3 seconds. Her body is partly in frame (shoulder, arm and cheek), her gaze follows her hand.
CAMERA: one continuous vertical 9:16 take, medium close-up at shelf height from the front-left, very slow sideways drift following the hand, shelf and hand always in the frame.
LIGHT AND COLOR: soft natural daylight from the window on her left, gentle shadows, neutral warm tones, the same as the reference image.
DURATION: 3 seconds, one continuous shot, the action starts at once, no cut, no fade.

### F2 `f_cho_doi` (4 giây)

Tiêu đề: Woman rests her chin on her hand and looks toward the window, waiting.
PURPOSE: show waiting (price will not settle soon) with a calm, still person; must stay natural while almost still for 4 seconds.
SCENE: the same tidy home desk as the reference image, daytime, light wooden desk, plain pale warm-white wall, a small potted green plant at the edge, a closed thin silver aluminium laptop with a plain lid and a slim dark smartphone lying screen-down on the desk (plain matte glass back with two round lenses, no logo), soft daylight from a window on her left.
SUBJECT AND ACTION: the same woman as in the reference image. ONE action: her right elbow is on the desk and her right hand supports her chin; she turns her gaze from the desk toward the window on her left and keeps looking there, breathing naturally and blinking once or twice, otherwise still, for the whole 4 seconds. The left hand rests on the desk near the laptop.
CAMERA: one continuous vertical 9:16 take, medium close-up from the front at desk height slightly above the devices, very slow push-in, her face, hand and the edge of the laptop always in frame.
LIGHT AND COLOR: soft natural daylight from the window on her left, gentle shadows, neutral warm tones, the same as the reference image.
DURATION: 4 seconds, one continuous shot, no cut, no fade.

### F3 `f_gat_dau` (3 giây)

Tiêu đề: Woman looks at her dark laptop screen and gives one slow nod.
PURPOSE: a closing "I understand" beat for the last sentence; one clear nod, face clearly visible.
SCENE: the same tidy home desk as the reference image (light wooden desk, pale warm-white wall, small potted green plant at the edge), a thin silver aluminium laptop with a plain lid, OPEN, its screen completely dark (or only a soft blurred glow), a slim dark smartphone lying screen-down on the desk beside it, soft daylight from a window on her left.
SUBJECT AND ACTION: the same woman as in the reference image. ONE action: she looks at the dark laptop screen and gives one slow downward-and-up nod of the head, then holds still; her hands rest on the desk edge, not moving.
CAMERA: one continuous vertical 9:16 take, medium close-up from the front at desk height, very slow push-in, her face, shoulders, hands and laptop edge always in frame.
LIGHT AND COLOR: soft natural daylight from the window on her left, gentle shadows, neutral warm tones, the same as the reference image.
DURATION: 3 seconds, one continuous shot, no cut, no fade.

### F4 `f_wafer_lui` (5 giây)

Tiêu đề: Slow camera pull-back from a polished silicon wafer to reveal wafers stacked behind it.
PURPOSE: the closing image of the reel, the same wafer as in the other wafer clips: one polished wafer in front, more waiting behind.
SCENE: the same clean laboratory table as the reference image: dark matte surface, a single mirror-polished 300 mm silicon wafer lying flat on a plain grey holder, a fine regular grid of identical rectangular chip areas on it with soft rainbow diffraction colours; behind it a second and third wafer stand in a plain grey carrier. No people, no hands.
ACTION: ONE camera move: the camera pulls back slowly and steadily in a straight line, starting with the wafer filling most of the frame and ending with the whole wafer and the carrier with the stacked wafers behind it in the frame, for the whole 5 seconds.
CAMERA: one continuous vertical 9:16 take, smooth slider movement, no hands, no people, always keeping the wafer in frame.
LIGHT AND COLOR: one soft white light from above left, cool neutral tones, gentle reflections on the polished surface, the same as the reference image.
DURATION: 5 seconds, one continuous shot, no cut, no fade.

### 5.5 Khối chung (ghép vào cuối mỗi prompt)

STYLE (always): photorealistic live-action footage, real people and real materials, shot on a full-frame cinema camera with a 35mm lens at f/2.8, 24 fps, natural motion blur, realistic shallow depth of field with soft round bokeh, very fine film grain. NOT 3D, NOT CGI, NOT animation, NOT cartoon, NOT illustration, NOT painting, NOT a render, NOT a video-game look.
Cho F1, F2, F3 (có người): REALISM DETAILS: HANDS exactly five fingers on each hand, natural finger lengths, visible fingernails with natural shape, fine skin creases at the knuckles, a relaxed natural grip, slow deliberate hand movements, no sudden speed-ups. SKIN AND HAIR: visible pores, fine lines, natural skin-tone variation and slight asymmetry, moist eyes with small catchlights, individual hair strands with a few flyaways, matte skin (never plastic, waxy or airbrushed). CLOTHES: visible cotton weave, natural folds and creases where the body bends. DEVICES: correct thin proportions of a real device, straight flat edges with the same thickness all around, nothing bending, melting or changing shape between frames. LIGHT: one clear light source with soft natural shadows and gentle falloff, believable reflections on glass and metal, no glowing halos.
Cho F4 (không người): REALISM DETAILS: real glass, metal and silicon materials with accurate reflections, no melting, warping or flicker between frames. LIGHT: one clear light source with soft natural shadows and gentle falloff, believable reflections on glass and metal, no glowing halos.
MUST NOT APPEAR (F1, F2, F3): logos or brand marks (every product plain and unbranded), readable text or letters or digits, fake or garbled text, Chinese characters, watermark, interface icons, app windows or UI overlays; screens stay dark, blank or only a soft blurred glow; extra or missing or fused fingers, twisted wrists, floating or duplicated objects, plastic or waxy skin, distorted or melting devices, faces or hands morphing between frames, no extra people.
MUST NOT APPEAR (F4): logos or brand marks, readable text or letters or digits, fake or garbled text, Chinese characters, watermark, interface icons, UI overlays, people, hands, reflections of a camera crew, floating or duplicated objects, distorted or melting objects, flicker, sudden jumps between frames.


## 6. Rà prompt trước khi bấm (skill mục 5)

1. **Độ dài clip bằng hoặc dài hơn khe?** Có: F1 3 giây cho khe 2,5; F2 4 giây cho khe 3,6; F3 3 giây cho khe 2,0; F4 5 giây cho khe 4,6 (đều cộng ít nhất 0,3 giây).
2. **Một hành động chính?** F1 tay lướt dọc kệ; F2 chống cằm nhìn ra cửa sổ; F3 một cái gật đầu; F4 máy quay lùi một đường. Có.
3. **Thứ phải thấy rõ trong khung?** F1 các khoảng trống của kệ và bàn tay; F2 mặt và bàn tay chống cằm; F3 mặt và màn hình laptop tối; F4 tấm wafer đầy khung rồi cả đế wafer chồng ở phía sau. Đã tả.
4. **Có khối chi tiết giống thật và danh sách cấm?** Có (mục 5.5).
5. **Điện thoại đúng đời máy?** Chỉ F2 và F3 có điện thoại nằm úp màn hình trên bàn, mặt lưng kính mờ hai ống kính tròn, không logo, đúng như các clip bàn làm việc đã có; lời đọc không nói riêng đời máy nào.

## 7. Chi phí Flow dự kiến (chưa tạo, chưa tốn)

- **4 clip, tổng 15 giây** (3 + 4 + 3 + 5), Omni Flash 1.2 ở 360p: **1 credit mỗi giây** theo bảng trong `quy-dinh-ai-hinh-video.md` (trang Google, đọc 19/12/2026): khoảng **15 credit** nếu cả bốn đạt ngay lần đầu.
- Trần ngày 90 credit: còn dư khoảng 75 credit cho tối đa năm lần tạo lại. Một lần tạo lại tốn bằng độ dài clip đó (F1 và F3: 3 credit, F2: 4, F4: 5).
- **Phải kiểm số credit còn lại ở Flow trước khi tạo** và ghi vào bảng tải; bảng giá cần xem lại ở Flow vì tài liệu ghi không có ngày cập nhật. Bước "nâng 720p miễn phí" chỉ cho gói AI Plus, Pro, Ultra; chưa biết tài khoản của chủ có không, **không dựa vào** (nếu cần thì tạo thẳng 360p, vì engine sau đó phóng về 1080x1920 như clip Gemini).
- Hai việc sau khi tạo (không tốn credit): thêm bốn mục vào `tai-nguyen.json` (`"nguon": "flow"`, `credit_flow` = 3, 4, 3, 5, `tim_co_san` ghi lý do dùng Flow) và sửa `script.py`: bỏ `r_lung_dt`, `r_hai_may`, `r_wafer_chong`, thêm `f_ke_thua`, `f_cho_doi`, `f_gat_dau`, `f_wafer_lui` ở các điểm `at` ở mục 2, rồi đo lại bằng `timeline.json`. Việc này không đổi lời đọc nên mã kịch bản vẫn `63cc120805`.

## 8. Bảng tải (điền khi tạo)

| Thứ tự | Khóa | Tệp đích | Đoạn dùng được (giây) | Lỗi cần cắt hoặc làm mờ | Credit trước | Credit sau |
|---|---|---|---|---|---|---|
| 1 | f_ke_thua | assets/flow/f_ke_thua.mp4 | | | | |
| 2 | f_cho_doi | assets/flow/f_cho_doi.mp4 | | | | |
| 3 | f_gat_dau | assets/flow/f_gat_dau.mp4 | | | | |
| 4 | f_wafer_lui | assets/flow/f_wafer_lui.mp4 | | | | |

## 9. Kiểm năm câu hỏi cho từng clip (điền sau khi tạo; skill mục 6)

Với mỗi clip xem khung đầu, giữa, cuối: tay (đủ năm ngón), mặt không biến dạng, vật không logo, không chữ đọc được, màn hình tối, cùng nhân vật và cùng bối cảnh với các clip Gemini đã dùng, và hành động chính đúng. Clip trượt không tự tạo lại: báo chủ lỗi gì và lần làm lại tốn bao nhiêu credit.

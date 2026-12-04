# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

*Phát hiện từ việc đối chiếu app hiện tại (`preclass-online.com`) với bản xuất data ngày 30/11/2026: trên app hiện tại đã có thêm các tính năng mới chưa xuất hiện trong bộ data 30/11 như **Chuỗi ngày học (streak)** trên thanh tiêu đề, **Ghi chú của bạn (ghi chú tự do)** trong Sổ hiểu bài, nút **Nhập bằng giọng nói**, và nút **Ghi chú của Dino**.*

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 1. Đăng nhập & mở màn hình `Trang chủ` → vào `Lớp học AI` | `02_app_sessions.csv` · `logged_in`, `session_started`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `thiet_bi`, `man_hinh` (`home`, `classroom`) | **Nói được:** người học vào app lúc mấy giờ, dùng thiết bị gì, mở màn hình nào.<br>**Không nói được:** người học có thật sự bắt đầu học hay chỉ mở tab để đó rồi chuyển việc khác. |
| 2. Mở bài giảng `Ngày 1 · Phần 1` và bấm phát / dừng / tua bài giảng | `04_video_events.csv` · `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended` | `video`, `ngay_hoc`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab`, `toc_do_phat` | **Nói được:** các khoảng giây trình phát đã chạy, số lần dừng/chuyển tab, tốc độ phát.<br>**Có thể nói sai:** để bài tự phát ở tab nền vẫn sinh `cac_doan_da_xem` và `video_ended`; hoặc tua thẳng tới cuối vẫn nổ `video_ended` dù chưa xem thật. |
| 3. Hỏi trợ giảng **Snoop** một câu về nội dung Phần 1 | `05_tutor_chat.csv` · một dòng tin nhắn (`kenh = video_question`, `kieu = question`) | `ma_tin`, `ngay_hoc`, `vi_tri_trong_video_giay`, `agent_tra_loi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** nội dung câu hỏi, vị trí bài giảng lúc hỏi, câu trả lời của Snoop và độ trễ.<br>**Không nói được:** người học có đọc hết câu trả lời không, có bấm vào các mốc trích dẫn `04:14`–`05:13` không, và sau đó đã hiểu bài chưa. |
| 4. Bạn học AI (*Ducky, Naveen, Cụt, Dino*) tự lên tiếng và người học trả lời hoặc `@tên` | `06_ai_classmate_messages.csv` (lời AI hiện ra) & `05_tutor_chat.csv` (`kenh = video_discussion_reply`, `kieu = reply` / `mention`) | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay`, `dang_tra_loi_loi_ai_ma` | **Nói được:** lời bạn học AI đã xuất hiện ở giây nào và người học có gửi phản hồi hay không.<br>**Không nói được:** người học có đọc lời bạn học AI trước khi bỏ qua không; câu trả lời ngắn có thật sự xuất phát từ việc hiểu bài hay chỉ gõ cho qua. |
| 5. Mở tab **Sổ hiểu bài**, bấm `Nghe lại từ 02:09`, viết ý chính và bấm `Nhờ Snoop nhận xét` | `08_notebook_events.csv` (`so_hieu_bai_opened`, `so_hieu_bai_nghe_lai`, `so_hieu_bai_reviewed`, `so_hieu_bai_closed`) & `07_notebook_entries.csv` | `module`, `y_chinh`, `che_do`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `so_giay` | **Nói được:** người học mở sổ bao lâu, đã viết bản cuối cùng như thế nào và nhờ Snoop nhận xét mấy lần.<br>**Không nói được:** các bản nháp trung gian trước bản cuối cùng, hoặc việc người học mở sổ rồi đọc lướt mà không sửa lại sau nhận xét. |
| 6. *(Không để lại dấu vết trong data 30/11)* Tự viết vào mục **Ghi chú của bạn** hoặc xem **Chuỗi ngày học** | Không có sự kiện tương ứng trong bộ data 30/11 | *(Không có)* | Data xuất ngày 30/11 chưa ghi nhận các tính năng mới phát hành sau mốc xuất này; cũng không ghi các thao tác người học tự ghi chép ra giấy/Notion bên ngoài app. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp):

![](./img/snoop-1.png)

- **Câu đã hỏi Snoop (tại `Ngày 1 · Phần 1`):** *“Vì sao AI đã xuất hiện từ nhiều thập kỷ trước nhưng phải đến gần đây mới thực sự bùng nổ với các mô hình LLM?”*
- **Câu trả lời đó có giúp bạn hiểu không, vì sao:** **Có.** Snoop bám sát đúng nội dung bài giảng (`Theo video`), đi thẳng vào nút thắt gốc rễ (ý tưởng có từ 1956 nhưng hệ thống luật thủ công vướng *bùng nổ tổ hợp*; đến khi dữ liệu lớn + GPU mạnh hội tụ ở mốc 2012 AlexNet, 2017 Transformer và 2022 ChatGPT thì mới bùng nổ), đồng thời gắn **5 mốc thời gian bấm nhảy thẳng về đoạn giảng** (`04:14`, `04:25`, `04:46`, `05:01`, `05:13`) giúp đối chiếu lại ngay mà không phải tự tua dò.

---

## Core Action Card (Bước 2)

**Core job của người học:** Trước buổi học trên lớp, người học muốn nắm được các khái niệm cốt lõi của bài mới và gỡ xong những chỗ mình còn mơ hồ trong thời gian ngắn, để vào lớp không bị ngợp và theo kịp phần thực hành.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| **Cả Preclass** | Người học tự xem trọn vẹn nội dung bài giảng của ngày học và chủ động xử lý chỗ chưa hiểu (hỏi/phản biện AI hoặc tự diễn đạt lại ý chính) cho tới khi hoàn thành phần bài trước giờ lên lớp | Hoàn thành thực xem video bài giảng (đạt ngưỡng % độ dài thực phát không trùng) **kèm** ít nhất một tương tác kiến tạo/hiểu bài (hỏi đào sâu/nêu ý riêng với AI hoặc viết & nhận xét ý chính trong Sổ hiểu bài) | “Đăng nhập” hay “mở app” chỉ là thao tác vào cửa; người học mở tab rồi rời đi không thu được hiểu biết nào trước buổi lớp. |
| **Xem video** | Người học xem liền mạch và thực sự phát qua phần lớn nội dung một video bài giảng của ngày học (không chỉ tua lướt tới cuối) | Tổng thời lượng các đoạn duy nhất (đã gộp đoạn trùng) đạt ngưỡng hoàn thành (ví dụ ≥ 80% độ dài video) | “Bấm mở video (`video_opened`)” hay để chạy nền/tua thẳng tới cuối nổ `video_ended` chỉ là output giao diện, không chứng minh người học đã tiếp nhận nội dung. |
| **Trợ giảng AI** | Người học tự đặt câu hỏi thật sự thắc mắc hoặc trả lời đào sâu/phản biện lại Snoop & bạn học AI cho đến khi gỡ được điểm vướng trong bài | Gửi tin nhắn tự viết có nội dung học tập thực chất (`tu_hoi`, `hoi_sau`, hoặc `neu_y_rieng` theo Bộ nhãn A), không tính tin bấm nút tự điền hay tin cộc lốc | “Gửi một tin nhắn” hoặc bấm nút gợi ý sẵn (`bam_nut`) chỉ là số lượt gọi model (output); đôi khi số tin tăng mạnh chỉ vì AI trả lời khó hiểu khiến người học phải hỏi lại. |
| **Sổ hiểu bài** | Người học tự diễn đạt lại ý chính của bài bằng lời của mình, nhờ Snoop nhận xét và chỉnh sửa/ôn lại phần còn thiếu | Viết ≥ 1 ý chính (`07_notebook_entries.csv`) và nhận phản hồi từ Snoop (`so_hieu_bai_reviewed`), mạnh hơn nữa là có sửa lại (`so_lan_nho_nhan_xet >= 2`) hoặc hoàn thành lượt ôn tập (`che_do = on_tap`) | “Mở tab Sổ hiểu bài (`so_hieu_bai_opened`)” chỉ thể hiện sự tò mò xem thử giao diện, chưa tạo ra quá trình tự hồi tưởng và kiểm chứng mức độ hiểu bài. |

---

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **xem bài giảng và chuẩn bị trước buổi học** thường xảy ra **theo từng đợt gắn với lịch buổi học trong tuần (chủ yếu từ Thứ Hai đến Thứ Sáu, tập trung ngay trước giờ lớp hoặc tối hôm trước)**, vì **nhu cầu học pre-class chỉ phát sinh khi sắp có buổi học mới chứ không phát sinh đều mỗi ngày cuối tuần**. Vì vậy nhịp đo hợp là **theo tuần (WAU / theo đợt ngày học)**, không phải **theo ngày (DAU)**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`:**
- Toàn bộ `02_app_sessions.csv` trải từ `25/09/2026` đến `30/11/2026` (5.560 dòng của 611 tài khoản trên 62 ngày; sau khi lọc 79 tài khoản test/UAT ở Chặng 2 còn **5.276 dòng của 601 học viên thật trên 57 ngày có log**), phân bố **dồn mạnh vào ngày trong tuần** (trên 5.276 dòng sau lọc): **Thứ Hai cao nhất (1.149 sự kiện)**, tiếp theo là **Thứ Sáu (960)** và **Thứ Ba (859)**; trong khi cuối tuần tụt mạnh (**Thứ Bảy chỉ 418**, **Chủ Nhật 610** — thấp hơn khoảng 2–3 lần so với Thứ Hai).
- Theo giờ Việt Nam, hoạt động tạo 2 đỉnh lớn vào **09:00 sáng (956 sự kiện)** và **14:00 chiều (533 sự kiện)** — ngay sát giờ học chính thức — kèm một nhịp tự học buổi tối lúc **22:00 (346 sự kiện)**.
- Đối chiếu `04_video_events.csv` (`video_opened`), từng bài `ngay_hoc` bùng lên đúng theo nhịp tuần tự lịch học trong tuần rồi nghỉ cuối tuần (`ngay_hoc=1, 2` đỉnh `09–10/11`; `ngay_hoc=3` đỉnh `11/11`; `ngay_hoc=5` đỉnh `12/11`; `ngay_hoc=6` đỉnh `13/11`; `ngay_hoc=8` đỉnh Thứ Hai `16/11`), và bật tăng đợt mới vào `27/11` (465 sự kiện phiên, `ngay_hoc=1` tăng lại 284 lượt). Điều này xác nhận nhịp tự nhiên là **theo đợt buổi học / theo tuần**, không phải hàng ngày.

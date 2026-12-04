# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Mở video, xem từ đầu tới cuối | `04` · `video_opened` → `video_segments_flushed` → `video_ended` | `mo_tu_giay` (mở từ giây nào), `cac_doan_da_xem` (các đoạn đã phát), `ly_do_ghi`, `toc_do_phat` | Nói được: mở từ giây 0, phát những đoạn nào, chạy tới giây cuối. Không nói được: mình có nhìn màn hình, có hiểu bài không. |
| Xem lại, tua từ đầu tới gần cuối | `04` · `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | Nói được: nhảy 0→240s, vượt qua 1 câu hỏi. Không nói được: vì sao tua. **Có thể nói sai:** tua gần cuối rồi để chạy nốt vẫn sinh `video_ended` → trông như "xem hết". Muốn biết xem thật phải cộng `cac_doan_da_xem`. |
| Hỏi Snoop (3 câu nối nhau) | `05` · `kenh = video_question`, `kieu = question` | `ngay_hoc`, `vi_tri_trong_video_giay`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | Nói được: hỏi gì, ở giây nào, AI trả lời gì, mất bao lâu. Không nói được: AI có giúp hiểu không. Mình hỏi 3 lần vì chưa hiểu, log chỉ thấy "hỏi nhiều". Cột `video` ở 05 không trùng mã video ở 04. |
| Trả lời Cụt Tinh Nghịch | `06` (lời Cụt hiện ra) + `05` · `kenh = video_discussion_reply`, `kieu = reply` | 06: `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` · 05: `dang_tra_loi_loi_ai_ma` (nối sang `loi_ai_ma`), `cau_hoc_vien_viet` | Nói được: trả lời lời AI nào, ở giây nào. Không nói được: "đúng rồi" là đồng ý thật hay gõ cho xong. |
| Trả lời câu hỏi bật lên giữa video | **Không có file nào ghi** | (chỉ `tua_qua_cau_hoi` ở 04 nếu tua qua) | Không có dấu vết: log không biết mình trả lời đúng hay sai. Mất đúng tín hiệu gần "hiểu bài" nhất. |
| Sổ hiểu bài: viết 1 ý, nhờ nhận xét | `08` · `so_hieu_bai_opened` → `so_hieu_bai_reviewed` → `so_hieu_bai_closed`; `07` (1 dòng/ý) | 08: `so_y_da_viet`, `lan_nho_nhan_xet`, `so_giay` · 07: `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | Nói được: viết ý nào, nhờ nhận xét mấy lần, mở sổ bao lâu. Không nói được: 07 chỉ giữ **bản cuối**, không thấy bản đầu sai gì, sửa ra sao. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao: Có, vì trước khi có câu trả lời tôi đang hiểu sđt gắn với 1 khách, nhưng thực tế video đang nói về key chứ ko phải exact number. 

## Core Action Card (Bước 2)

**Core job của người học:** hiểu được ý chính của bài **trước khi vào buổi lớp**, đủ để tự giải thích lại và theo kịp buổi học.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · học bài của một ngày học · bằng video + AI + sổ · xong khi đã **xem hết ≥90% một video** (đoạn không trùng, `cac_doan_da_xem`) **và** có ít nhất một hành động tự tạo ra ý (tin tự viết cho AI hoặc viết 1 ý trong sổ) trong cùng tuần | Người học tự giải thích lại được ý chính (gần nhất: sổ được Snoop nhận xét "đã đúng"; câu hỏi bật lên trả lời đúng **không có trong log**) | "Mở app", "mở video" chỉ cho biết app được dùng (output). Mở rồi bỏ đi không mang lại hiểu bài |
| Xem video | Người học · xem · một video bài giảng · xong khi phần đã phát (đoạn không trùng) ≥90% độ dài | Nội dung bài được tiếp nhận đủ (proxy: ≥90% đã phát) | `video_opened` chỉ là mở; `video_ended` có thể sinh ra khi tua tới cuối (bản đồ dấu vết dòng 2) |
| Trợ giảng AI | Người học · tự viết câu hỏi / ý của mình · cho Snoop hoặc bạn học AI · xong khi hỏi tiếp cùng ý (`hoi_sau`) hoặc nêu được ý riêng (`neu_y_rieng`) sau câu trả lời | Chỗ vướng được gỡ: người học không còn hỏi lại cùng ý, nêu lại được bằng lời mình | "Gửi tin cho AI" gồm cả tin **bấm nút** tự điền và "hi" – AI trả lời xong chưa chắc người học hiểu (Hiếu hỏi 3 lần mới hiểu) |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình · trong Sổ · xong khi đã nhờ Snoop nhận xét (`so_hieu_bai_reviewed`) | Bản viết được nhận xét đúng, hoặc viết lại sau nhận xét (`lan_nho_nhan_xet` ≥2) | `so_hieu_bai_opened` chỉ là mở tab – 113 người mở nhưng chỉ 25 người viết |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (xem hết video + hỏi/viết về bài) thường xảy ra **theo đợt, vào ngày trong tuần, quanh lịch học từng ngày học**, vì người học vào app để chuẩn bị cho buổi lớp chứ không phải mỗi ngày. Vì vậy nhịp đo hợp là **theo tuần**, không phải **theo ngày (DAU)**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`:**
- `session_started` theo thứ trong tuần (T2→CN): 440 · 382 · 255 · 262 · 325 · 163 · 112 → dồn vào T2–T3, cuối tuần thấp.
- Theo giờ: đỉnh 9h (380 phiên) và 14h (198) – giờ học/làm việc.
- Video của cùng một ngày học được mở rải nhiều tuần (ví dụ ngày học 4: lần đầu 06/10, trung vị 10/11, cuối 30/11) → người học xem lại theo đợt, không theo lịch cố định từng ngày.
- Trung vị số ngày hoạt động của một người: 2 ngày trong 8 tuần → DAU sẽ trông rất thấp dù người học vẫn dùng đúng nhịp của họ.

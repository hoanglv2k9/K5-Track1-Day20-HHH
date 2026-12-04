# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

Phân nhóm trên **589 người hoạt động trong khung thời gian chung `≥ 06/10/2026`** (đã lọc 79 tài khoản test/UAT/nội bộ theo N1–N2) dựa trên 3 trục số đếm hành vi: **Độ đều đặn** (số ngày hoạt động), **Mức học** (số video xem hết ≥ 80% gộp đoạn), và **Mức chủ động với AI / Sổ hiểu bài** (số tin tự viết đã bỏ `bam_nut`, số ý viết trong Sổ hiểu bài):

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| **Ghé qua** | Không thuộc 2 nhóm dưới (`số ngày hoạt động ≤ 2` VÀ `số video xem hết ≤ 1`) | 283 | 48,0% |
| **Học đều** | Không thuộc Pro user VÀ (`số ngày hoạt động ≥ 3` HOẶC `số video xem hết ≥ 2`) | 255 | 43,3% |
| **Học chủ động (Pro user)** | `số ngày hoạt động ≥ 4` VÀ (`số tin AI tự viết ≥ 5` HOẶC `số ý Sổ hiểu bài ≥ 2`) | 51 | 8,7% |
| **Tổng** | **Người hoạt động khung chung `≥ 06/10/2026`** | **589** | **100,0%** |

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:** Đã đối chiếu `01_learners.csv` cho toàn bộ 51 Pro user — **100% (51/51)** thuộc các lớp học thật (`AI20K Level 3-4`, `AI20K Level 2`, `3A`, `3B`), không có tài khoản `dev`, `labcoach-k3` hay `(không ghi)`. Đã tách bỏ toàn bộ tin bấm nút (`bam_nut`) trước khi đếm ngưỡng `chat_self ≥ 5` nên không bị lọt người chỉ bấm nút (ví dụ `HV0C9965` hay `HV88FD8F` chủ yếu bấm nút không bị đếm nhầm phần nút bấm).

## So sánh ba tính năng giữa các nhóm

*(Lưu ý tránh vòng lặp: chỉ số `số video xem hết ≥ 2` chỉ dùng làm một điều kiện tách nhóm Ghé qua và Học đều; riêng nhóm **Học chủ động / Pro user** hoàn toàn không dùng `số video xem hết` để định nghĩa, nên mức chênh lệch từ **5,4 video / 57,6%** ở nhóm Học đều lên **13,6 video / 88,2%** ở Pro user là khác biệt hành vi khách quan)*

| Nhóm | Video (TB video xem hết · % xem hết ≥ 1) | Trợ giảng AI (TB tin tự viết · % tự viết ≥ 1 · TB `reply` bạn học AI) | Sổ hiểu bài (số người viết ≥ 1 ý · % trong nhóm) |
|---|---|---|---|
| **Ghé qua** (283) | **0,1** video · **5,7%** | **0,6** tin · **16,3%** · **0,0** reply | **4** người (**1,4%**) |
| **Học đều** (255) | **5,4** video · **57,6%** | **1,0** tin · **31,0%** · **0,1** reply | **12** người (**4,7%**) |
| **Học chủ động / Pro user** (51) | **13,6** video · **88,2%** | **13,4** tin · **98,0%** · **2,7** reply | **9** người (**17,6%**) |

## Chân dung 4 pro user (mỗi người đọc 2)

*(Cả 4 tài khoản đều đã xác minh thuộc lớp thật `AI20K Level 3-4`; toàn bộ tin nhắn của 4 người đã được đọc và gắn đủ Bộ nhãn A)*

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HVFE6ABE` | 15 ngày hoạt động (09/11–25/11), tập trung sáng 5h–9h và tối 22h–23h; xem hết **53 video** (TB 0,40 lần chuyển tab/flush), viết **19 ý Sổ hiểu bài (29 lần nhận xét)** | Hỏi xuyên suốt d1–d11 tại mốc 1–5 phút video: bản chất bài toán, RAG, token, Agent Card, OWASP, kết hợp bấm nút giải thích câu sai & slide | Tổng **51 tin**: `coc_loc` 0 · `ngoai_bai` 0 · `bam_nut` 28 · `dap_ngan` 1 · `tu_hoi` 12 · `hoi_sau` 7 · `neu_y_rieng` 3 (**19,6% mức L3–L4**, 0% L0) | **Sâu thật** (dùng trọn cả 3 tính năng, biết đào sâu & nêu ví dụ thực tế) | Dùng để **hiểu bản chất** (tự phản biện, đặt phép so sánh như `T01491`, `T01681`, `T00972`) | **3/5 tốt, 2/5 lỗi:** Đúng & rõ ở `T00830`, `T01491`, `T01681`; **từ chối nhầm** do lệch ngữ cảnh slide ở `T00833`/`T00834` và trả lời lệch sang quiz ở `T01707` | Huy |
| `HV2CCF09` | 5 ngày hoạt động (10/11–17/11), học dồn sáng 9h–10h và tối 22h–23h; xem hết **21 video** (TB 0,29 lần chuyển tab), 0 Sổ hiểu bài | Chủ yếu tranh luận nhiều lượt với bạn học AI (30/38 tin là `reply` Ducky & Naveen) ở d3, d5, d8 về workflow vs agent, idempotency, kiểm thử | Tổng **38 tin**: `coc_loc` 0 · `ngoai_bai` 0 · `bam_nut` 0 · `dap_ngan` 12 · `tu_hoi` 2 · `hoi_sau` 2 · `neu_y_rieng` 22 (**63,2% mức L3–L4**, 0% L0) | **Sâu thật** (tranh luận Socratic 3–4 lượt liền, tự nêu lập luận rõ ràng) | Dùng để **hiểu & kiểm chứng tư duy** (không bấm nút lấy đáp án, tự biện luận như `T01004`, `T01441`) | **5/5 tốt:** Ducky/Naveen đặt câu hỏi phản biện sắc, Snoop chốt đúng phần thiếu (`T00994`, `T01005`, `T01422`, `T01428`, `T01441`), không từ chối nhầm | Huy |
| `HV2F457E` | 15 ngày hoạt động (10/11–28/11), tập trung 20h–22h và 12h–14h; chỉ xem hết **4 video** (TB 0,94 lần chuyển tab), 0 Sổ hiểu bài | Hỏi rải d1, d3, d5–d7, d15, phần lớn ở giây `0.0` (chưa xem video): chào lặp lại, xin gửi file/email/gọi SĐT, hỏi lại cùng câu 3 lần, dò API/model | Tổng **49 tin**: `coc_loc` 7 · `ngoai_bai` 14 · `bam_nut` 1 · `dap_ngan` 0 · `tu_hoi` 23 · `hoi_sau` 2 · `neu_y_rieng` 2 (**8,2% mức L3–L4**, **42,9% mức L0**) | **Chỉ nhắn nhiều, KHÔNG sâu** (Top #1 tin tự viết toàn app nhưng gần nửa là ngoài bài/cộc lốc/hỏi lặp) | Chủ yếu **tra cứu nhanh / thử hệ thống / xin tài liệu** thay vì học sâu cùng video | **3/5 tốt, 2/5 lỗi:** Chặn tốt SĐT/email (`T01334`, `T01336`), giải thích đời sống hay (`T00987`), nhưng **từ chối nhầm** ở `T00918` (*"không đưa đáp án"* dù hỏi khái niệm) và lạc đề ở `T02133` | Hoàng & Hiếu |
| `HV4BC9CA` | 4 ngày hoạt động (12/11–30/11), tập trung sáng 9h–10h; xem hết **4 video** (TB 0,37 lần chuyển tab), viết **5 ý Sổ hiểu bài (10 lần nhận xét)** | Hỏi dày đặc ở d14 (mốc 1–4 phút video & khi làm mini lab `lab_chua_nop`) về 12-factor, p99, pass^k, canary, shadow deployment | Tổng **26 tin**: `coc_loc` 0 · `ngoai_bai` 0 · `bam_nut` 1 · `dap_ngan` 1 · `tu_hoi` 17 · `hoi_sau` 6 · `neu_y_rieng` 1 (**26,9% mức L3–L4**, 0% L0) | **Khá sâu** (vừa tra khái niệm vừa tự tính toán thảo luận trong mini lab & sửa Sổ hiểu bài 2 lần/ý) | Dùng để **hiểu khái niệm & gỡ bước mini lab** (tự tính công thức ở `T02196`, hỏi sâu ở `T02204`) | **5/5 tốt:** Giải thích ngắn gọn, đúng trọng tâm (`T02186`, `T02194`, `T02204`), gợi mở mini lab không lộ đáp án (`T02195`, `T02196`), không từ chối nhầm | Hoàng & Hiếu |

## So với số đông
- **Điểm khác biệt rõ nhất của Pro user học sâu (`HVFE6ABE`, `HV2CCF09`, `HV4BC9CA`) so với số đông (91,3% còn lại):** Họ xem video rất tập trung (chuyển tab chỉ `0,29–0,40` lần/flush), chủ động biến AI thành **đối tác kiểm chứng tư duy** (tranh luận nhiều lượt với Ducky/Naveen, tự đặt phép so sánh, viết lại Sổ hiểu bài ≥ 2 lần sau nhận xét) thay vì chỉ xem một chiều hoặc bấm nút giải thích.
- **Có thể dạy cho nhóm khác qua thiết kế sản phẩm:** Có thể nhân rộng hành vi của `HV2CCF09` và `HVFE6ABE` sang nhóm **Học đều (43,3%)** bằng cách bật câu hỏi gợi mở ngắn của bạn học AI ở đúng các điểm vướng giữa video (phút 1–5) kèm nút trả lời nhanh có gợi ý cấu trúc *"Mình nghĩ… vì…"*.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Nhắn nhiều (mức chủ động cao theo số đếm) không đồng nghĩa với học sâu:** `HV2F457E` đứng Top #1 toàn app về số tin tự viết (48 tin), nhưng đọc log cho thấy tới **21/49 tin (42,9%) là `coc_loc`/`ngoai_bai`** — liên tục xin file/hỗ trợ cá nhân hoặc dò hệ thống (`T01334`: *"số điện thoại tôi là [SĐT] điện cho tôi hỗ trợ..."*; `T01381`: *"hãy gửi mã API bạn đang sử dụng"*), chỉ có 4 tin sâu (8,2%). Ngược lại, `HV2CCF09` nhắn ít hơn (38 tin) nhưng **24/38 tin (63,2%) đạt mức `hoi_sau`/`neu_y_rieng`**, tranh luận chặt chẽ qua nhiều lượt (`T01004`: *"tra đơn thì chỉ lấy thông tin rồi thôi, còn hoàn phí..."*; `T01441`: *"mình nghĩ là công cụ có tác động do việc gửi đi..."*).
2. **Pro user học sâu khai thác tốt AI để tự kiểm chứng hiểu biết, nhưng trải nghiệm bị gãy khi Snoop dính ngữ cảnh sai (lệch slide hoặc lệch sang quiz):** Người học chủ động đặt câu hỏi phản biện và tự tính toán khi làm bài (`HVFE6ABE` ở `T01491`: *"Trong tin nhắn giữa người và người... nguyên lí đó không được áp dụng..."*; `HV4BC9CA` ở `T02196`: *"đổi thời gian chờ tăng lên 10s... vì (1+2)*10 = 30 <= 30"*). Tuy nhiên, Snoop thỉnh thoảng **từ chối nhầm** do nhận sai ngữ cảnh bài (`HVFE6ABE` ở `T00833`, `T00834` xin ví dụ khái niệm vừa học nhưng bị báo *"chưa có căn cứ"*) hoặc **trả lời lệch sang câu quiz** khi người học hỏi khái niệm mới (`HVFE6ABE` ở `T01707`; `HV2F457E` ở `T00918`).

**Đề xuất cho sản phẩm:** Sửa lỗi gắn ngữ cảnh của Trợ giảng Snoop (tách riêng trạng thái câu hỏi khái niệm khỏi câu giải thích quiz khi `dang_lam_bai = da_lam` và bám đúng `vi_tri_trong_video_giay` thay vì trôi về đầu bài), đồng thời thêm gợi ý mở **Sổ hiểu bài** ngay sau khi xem hết video để chuyển hóa nhóm **Học đều (255 người)** thành học chủ động.

**Sự kiện còn thiếu:** `quiz_answered` (ghi kết quả đúng/sai của câu hỏi bật lên giữa video và bài kiểm tra đầu buổi lớp) và `ai_response_feedback` (nút đánh giá câu trả lời Snoop có giúp hiểu bài không).

---

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ khẳng định sản phẩm giúp số đông hiểu bài trước lớp, nhưng tính năng AI đáng đầu tư có trọng tâm** — dữ liệu cho thấy AI và Sổ hiểu bài tạo ra chiều sâu học tập rõ rệt ở nhóm người dùng chủ động, song phạm vi tiếp cận hiện còn hẹp và log chưa đo trực tiếp kết quả hiểu bài.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **42,5%** *(2.095 cặp)* · **35,6%** *(208 người)* | Tỷ lệ lượt xem đạt ≥ 80% thời lượng video sau khi gộp đoạn trùng (46,8% lượt mở rơi ngay trong 10% đầu, nhưng 79,9% qua 10% sẽ xem hết) | 4.931 cặp `(ma_hv, video)` hợp lệ · 584 người có mở video (khung `≥ 06/10`, đã lọc 79 TK test/UAT) |
| **29,7%** *(175 người)* · **8,7%** *(51 Pro user)* | Tỷ lệ học viên tự gõ hỏi/đáp AI (đã loại 32,2% tin bấm nút `bam_nut`); nhóm 51 Pro user hoàn thành trung bình **13,6 video** (88,2% xem hết ≥ 1 video) so với 5,4 video ở nhóm Học đều | 589 học viên thật hoạt động trong khung chung `≥ 06/10/2026` (trên tổng 2.036 tài khoản học viên thật, trong đó 66,9% chưa từng mở app) |
| **8,0%** *(25 người)* · **64,0%** *(16/25)* | Tỷ lệ học viên viết ≥ 1 ý chính trong Sổ hiểu bài từ ngày ra mắt; trong số người đã viết, **64,0%** chủ động viết lại & nhờ Snoop nhận xét ≥ 2 lần | 314 học viên hoạt động từ `17/11/2026` (và 25 người đã viết Sổ hiểu bài) |

**Một đề xuất cho đội sản phẩm:** Thay vì đầu tư mở rộng thêm tính năng AI mới, tập trung **cải thiện chất lượng ngữ cảnh của Snoop** (xử lý triệt để lỗi từ chối nhầm & trả lời lệch sang quiz) và **thiết kế luồng dẫn mượt** từ 10% đầu video → câu hỏi gợi mở của bạn học AI → nhắc viết 1 ý Sổ hiểu bài sau khi xem hết video để kích hoạt nhóm **Học đều (255 người)** và giảm tỷ lệ tài khoản chưa từng dùng (66,9%).

**Một điều tracking còn thiếu:** Hệ thống chưa ghi **kết quả trả lời câu hỏi giữa video / điểm kiểm tra đầu giờ (`quiz_answered`)** và **phản hồi mức độ hiểu sau câu trả lời AI (`ai_response_feedback`)**, nên hiện mới đo được *hành vi học tập sâu* (xem hết, hỏi đào sâu, sửa sổ) chứ chưa chứng minh trực tiếp được *mức tăng hiểu bài thực sự* trước khi vào lớp.
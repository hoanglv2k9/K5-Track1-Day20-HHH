# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Nhóm dùng chung cửa sổ 06/10–30/11 và luật xem hết ở N3 (≥ 80% sau gộp đoạn trùng). Một người mở lại cùng video chỉ tính là một cặp `(ma_hv, video)` duy nhất. Với chỉ số theo tuần, một người học nhiều bài cũng chỉ tính một lần.

| Metric | Cách tính | File và cột | Loại | Vì sao đo |
|---|---|---|---|---|
| Activation trong 7 ngày | **169/534 (31,6%)** — Trong số người có đủ 7 ngày quan sát từ lần đầu xuất hiện trong khung chung, bao nhiêu người xem hết video đầu tiên (≥ 80%) trong 7 ngày đó? Mốc hoàn thành là lần ghi đoạn xem đầu tiên đưa tổng độ phủ lên 80%. | 02/04/05/08: `ma_hv`, `thoi_diem_vn`; 03: `do_dai_giay`; 04: `video`, `cac_doan_da_xem` | Outcome gần đúng, **chỉ báo sớm** | Có người được tạo tài khoản từ trước khi lớp bắt đầu. Đếm từ lần học đầu hợp lý hơn; chỉ số này nhích sớm trước Retention và North Star. |
| Tỷ lệ cặp xem hết | **2.095/4.931 (42,5%)** cặp người × video có độ dài hợp lệ đạt 80% sau khi gộp các đoạn trùng. | 03–04: `video`, `ma_hv`, `su_kien`, `cac_doan_da_xem`, `do_dai_giay` | Outcome gần đúng | Cho biết người học đã đi qua bao nhiêu nội dung. |
| Tỷ lệ tự hỏi AI | **175/589 (29,7%)** người hoạt động có ít nhất một tin ngoài hai mẫu nút tự điền. | 05: `ma_hv`, `cau_hoc_vien_viet`, `thoi_diem_vn`; mẫu số theo N2 | Output | Đo mức dùng trợ giảng. Một câu tự gõ vẫn có thể chỉ là lời chào. |
| Tỷ lệ viết Sổ | **25/314 (8,0%)** người hoạt động từ 17/11 có ít nhất một ý đã viết. | 07: `ma_hv`, `hoc_vien_viet`, `tao_luc_vn`; mẫu số theo N4 | Outcome gần đúng | Đây là lúc người học thử diễn đạt lại bài bằng lời mình. |
| Retention tuần 1 và 2 | **Tuần 1: 65/166 (39,2%) · Tuần 2: 26/144 (18,1%)** — Tỷ lệ người đã activation trong 7 ngày quay lại xem hết thêm ít nhất một video trong tuần đích (chỉ tính người có trọn tuần đích trước 30/11). | 03–04, cùng luật độ phủ và thời điểm đạt ngưỡng như activation | Outcome gần đúng | Tách việc quay lại học khỏi việc mở lại tab. |
| North Star theo tuần | **Tuần 16–22/11: 9 · Tuần 23–29/11: 10 · Ngày 30/11: 2** *(tổng 20 người duy nhất từ 17/11)* — Số người vừa xem hết một video vừa viết ít nhất một ý trong Sổ hoặc hỏi sâu/nêu ý riêng về cùng ngày học trong tuần đó. | 03–05, 07: `ma_hv`, `ngay_hoc`, thời điểm, độ phủ, `ma_tin` nối nhãn A | Outcome gần đúng, **North Star** | Ghép dấu vết xem và tự diễn đạt. Hiện mới gắn nhãn mẫu 300 tin chat nên số đếm qua nhánh AI là cận dưới. |
| Tỷ lệ tin do nút điền | **526/1.636 (32,2%)** tin trong khung chung khớp mẫu nút. Theo dõi cùng tỷ lệ tự hỏi AI. | 05: `cau_hoc_vien_viet`, `thoi_diem_vn`, `ma_hv` | Output, **chỉ số canh chừng** | Nút dễ bấm có thể làm lượng chat tăng dù người học ít đặt câu hỏi hơn. |

**Retention.** (1) Lấy học viên thật đạt activation trong 7 ngày. (2) Tuần đạt activation là tuần 0. (3) Quay lại khi xem hết thêm một video, ghi nhận ở thời điểm lần đầu đạt ngưỡng của cặp. (4) Tuần tính từ thứ Hai đến Chủ nhật theo giờ Việt Nam. (5) Đo riêng tuần 1 và tuần 2. (6) Mẫu số từng kỳ chỉ gồm người có trọn tuần đích trước khi log kết thúc ngày 30/11. Vì thế tỷ lệ 400/589 quay lại vào hai ngày khác nhau trên dashboard trả lời một câu hỏi riêng.

## Ba giả thuyết

1. Trong những cặp đã xem qua 10% đầu, hơn một nửa sẽ xem tới 80%. Nếu đúng, 30 giây đầu đáng xem lại trước tiên.
2. Tin bấm nút chiếm hơn một nửa số tin gửi trợ giảng trong khung chung. Nếu đúng, tổng số tin sẽ chủ yếu phản ánh vị trí đặt nút.
3. Dưới một nửa số người mở Sổ bắt đầu viết, nhưng hơn một nửa số người viết quay lại xin nhận xét lần hai cho ít nhất một ý. Bước khó có thể nằm ở lúc bắt đầu viết.

---

## Lọc tài khoản (Bước 2)

> *(Phần phụ trách chính của Lê Văn Hoàng – Issue #2)*

Từ `01_learners.csv` (tổng **2.115 tài khoản**) đối chiếu với hoạt động trên `02`, `04`, `05`, `07`, `08`, nhóm phát hiện và lọc ra **79 tài khoản** không phải học viên lớp học chính thức (còn lại **2.036 tài khoản học viên thật**):

| Nhóm bị lọc (`nhom_lop`) | Số tài khoản | Số có hoạt động | Lý do lọc (dựa vào cột & hành vi bất thường) |
|---|---:|---:|---|
| `dev` | 5 | 3 | Tài khoản kỹ sư phát triển. Dù chỉ có 3 tài khoản hoạt động nhưng phát sinh tới **228 sự kiện phiên**, **1.278 sự kiện video** và **134 tin chat** — riêng `HV11B9E8` (81 tin, có các câu thử guardrail ngoài bài như hỏi chủ quyền biển đảo) và `HV3A97C8` (53 tin) đứng **Top #1 và Top #4** nhắn nhiều nhất toàn hệ thống. |
| `labcoach-k3` | 21 | 0 | Tài khoản giảng viên/trợ giảng (coach), không phải học viên; toàn bộ tạo ngày 10/09 và không có hoạt động học. |
| `(không ghi)` | 53 | 9 | Không gắn tên lớp; 47/53 tài khoản tạo ngày lẻ `15/09`, một số tạo ngày `13/10` và `17/11` (đúng ngày ra mắt Sổ hiểu bài, gõ thử *“hi”* hoặc hỏi *“slide này ai làm”* như `HV730E6C`, `HV5C2EE7`) — mang rõ hành vi UAT/nội bộ ngoài danh sách lớp. |
| **Tổng lọc bỏ** | **79** | **12** | **Còn lại 2.036 tài khoản học viên thật** (`AI20K Level 3-4`: 721, `AI20K Level 2`: 362, `3A`: 329, `3B`: 328, `2B`: 148, `2A`: 148). |

*Kiểm tra thêm hành vi bất thường trong các lớp thật:* Soi Top người nhắn nhiều nhất trong `AI20K Level 3-4` (`HV0C9965` 72 tin, `HV4EDC94` 57 tin, `HVFE6ABE` 51 tin, `HV88FD8F` 47 tin) cho thấy họ là **học viên thật** (không phải tester phá hệ thống), nhưng `HV0C9965` và `HV88FD8F` chủ yếu bấm nút tự điền *“giải thích giúp mình đoạn này…”* — do đó **giữ lại tài khoản**, nhưng phải tách riêng tin bấm nút (`bam_nut`) khi đo mức chủ động với AI.

*Lưu ý về tài khoản chưa từng dùng:* Trong 2.036 tài khoản học viên thật, có tới **1.362 tài khoản (66,9%) chưa có bất kỳ dấu vết hoạt động nào** (đặc biệt lớp `2A`: 0/148 hoạt động, lớp `2B`: 1/148 hoạt động). Nhóm **vẫn giữ** họ trong tổng tài khoản học viên thật nhưng tách rõ mẫu số *“người hoạt động”* khi tính tỷ lệ dùng tính năng.

**Các số chính thay đổi bao nhiêu sau khi lọc 79 tài khoản:**
- Tổng tài khoản: **2.115 → 2.036** (-3,7%).
- Người có bất kỳ hoạt động nào (toàn kỳ): **686 → 674** (-12 người).
- Tổng tin nhắn chat (`05_tutor_chat.csv`): **2.213 → 2.049 tin** (-164 tin, tức **-7,4%**; riêng 3 tài khoản `dev` đã chiếm 6,1% tổng số tin toàn app!).
- Người viết ≥ 1 ý trong Sổ hiểu bài (`07_notebook_entries.csv`): **28 → 25 người** (-3 người).

---

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---:|---|---:|---|
| **N1** | **Lọc tài khoản** | Lọc `dev` (5) + `labcoach-k3` (21) + `(không ghi)` (53) = lọc 79 TK, giữ 2.036 học viên thật | **674** người hoạt động · **2.049** tin chat · **25** người viết sổ | Không lọc (giữ cả 2.115 TK) / hoặc chỉ lọc `dev` + `labcoach-k3` (còn 2.089 TK) | Không lọc: **686** người · **2.213** tin · **28** viết sổ *(Chỉ lọc dev+coach: **683** người · **2.079** tin · **27** viết sổ)* | 3 tài khoản `dev` tạo 6,1% tổng tin chat (chiếm Top 1 & Top 4 chatter); nhóm `(không ghi)` tạo lệch đợt (`15/09`) mang đặc trưng UAT nên lọc sạch để tránh nhiễu phân khúc và Pro user. |
| **N2** | **Ai là người hoạt động, trong khoảng thời gian nào** | Có dấu vết ở bất kỳ file nào trong **khung thời gian chung từ `06/10/2026` trở đi** (khi cả `02`, `04`, `05` đều đã bật ghi) cho các tỷ lệ so chéo video/chat | **589** người hoạt động (từ `06/10`) *(trùng khớp 100% với 589 người có phiên ở `02` từ `06/10`)* | Tính toàn kỳ `16/09 → 30/11` trên mọi file, hoặc chỉ lấy người có phiên ở `02_app_sessions.csv` toàn kỳ | Toàn kỳ mọi file: **674** người *(trong đó có **73 người** chỉ có tin chat trước `25/09` mà không có phiên trong `02`)* · Chỉ `02` toàn kỳ: **601** người | File `05` ghi từ `16/09`, `02` từ `25/09`, còn `04` video mới ghi từ `06/10`. Nếu lấy mẫu số `674` để chia tỷ lệ xem video sẽ bị lệch 73 người ở giai đoạn chưa ghi log video. |
| **N3** | **Thế nào là “xem hết” (và một lượt xem là gì)** | Đơn vị là **cặp `(ma_hv, video)` duy nhất** có `do_dai_giay` hợp lệ (4.931 cặp, bỏ 6 video thiếu độ dài); tính “xem hết” khi tổng giây **sau khi gộp đoạn trùng (`merge intervals`) ≥ 80%** độ dài video | **2.095 / 4.931 cặp (42,5%)** · **208 / 584 người xem video (35,6%)** có ≥ 1 video xem hết | (a) Dùng sự kiện `video_ended`; hoặc (b) Cộng thô `cac_doan_da_xem` không gộp đoạn trùng; hoặc đếm theo lượt `video_opened` (9.661 lượt) | (a) `video_ended`: **1.977 / 4.931 cặp (40,1%)** *(dính **61 cặp** nổ `video_ended` dù thực phát < 50% do tua thẳng tới cuối!)* · (b) Cộng thô ≥ 80%: **2.140 / 4.931 cặp (43,4%)** *(có **948 cặp** vượt >100% độ dài video)* | Đếm `video_opened` bị trùng khi 1 người mở lại nhiều lần; `video_ended` dính bẫy tua tới cuối (61 ca <50%); cộng thô không gộp đoạn bị đội quá 100% (948 ca). Gộp khoảng trùng ≥ 80% phản ánh sát nhất phần nội dung thực sự đã phát. |
| **N4** | **Ai dùng Sổ hiểu bài, mẫu số** | Tính là “dùng” khi **viết ≥ 1 ý chính** (`07_notebook_entries.csv`); mẫu số là **người hoạt động từ ngày ra mắt `17/11/2026`** (314 người) | **25 / 314 = 8,0%** *(24/25 người đã nhờ Snoop nhận xét)* | (a) Tính cả người chỉ mở tab (`so_hieu_bai_opened`); hoặc (b) Chia cho toàn bộ người hoạt động cả kỳ (674) / tổng tài khoản sau lọc (2.036) | (a) Mở tab / hoạt động ≥ 17/11: **113 / 314 = 36,0%** · (b) Viết / hoạt động cả kỳ: **25 / 674 = 3,7%** · Viết / tổng TK: **25 / 2.036 = 1,2%** | 88/113 người mở tab Sổ hiểu bài chỉ xem thử rồi đóng mà không viết gì — tính mở tab sẽ phóng đại gấp 4,5 lần. Mẫu số phải tính từ `17/11` (ngày tính năng ra mắt) mới công bằng. |
| **N5** | **Thế nào là “quay lại”** | Đếm **số ngày dương lịch khác nhau có hoạt động (`≥ 2 ngày`)** trên tất cả file hành vi | Khung chung `≥ 06/10`: **400 / 589 = 67,9%** *(Toàn kỳ: **412 / 674 = 61,1%**)* | Đếm **số sự kiện `session_started >= 2`** trong `02_app_sessions.csv` | Khung chung `≥ 06/10`: **327 / 589 = 55,5%** *(Toàn kỳ: **327 / 674 = 48,5%**; trên 601 người có phiên = **54,4%**)* | Có tới **107 người** hoạt động ở ≥ 2 ngày khác nhau nhưng chỉ có ≤ 1 lần `session_started` (do để nguyên tab trình duyệt qua nhiều ngày không đăng xuất, hoặc hoạt động trước `25/09`). Đếm theo số ngày thực hoạt động phản ánh đúng hành vi quay lại học. |

---

## Kiểm tay 10 cặp người × video (Bước 4)

Lấy ngẫu nhiên 10 cặp `(ma_hv, video)` hợp lệ từ tập đã lọc (`random.seed(42)`) và đọc từng dòng sự kiện trong `04_video_events.csv` để so với luật `merge intervals ≥ 80%`:

| # | `ma_hv` | `video` | Độ dài | Gộp đoạn (`merged`) | Cộng thô (`raw`) | `video_ended` | Chuyển tab | Kết luận luật | Đánh giá đọc tay | Khớp? |
|---|---|---|---:|---:|---:|---|---:|---|---|---|
| 1 | `HV2FBEA3` | `d01-r1-v05` | 277s | 277s (100,0%) | 277s (100,0%) | Có | 3 | Xem hết | Xem liền mạch từ 0s → 276,8s, không tua bỏ đoạn → **Xem hết** | Khớp |
| 2 | `HV09D5E7` | `d01-r1-v02` | 370s | 0s (0,0%) | 0s (0,0%) | Không | 5 | Chưa hết | Mở lên rồi chuyển tab, không có đoạn nào được phát → **Chưa hết** | Khớp |
| 3 | `HV683AD6` | `d09-r2-v01` | 262s | 0s (0,0%) | 0s (0,0%) | Không | 0 | Chưa hết | Chỉ mở video, không phát đoạn nào → **Chưa hết** | Khớp |
| 4 | `HV5B3DD6` | `d03-r2-v01` | 229s | 229s (100,0%) | **572s (249,3%)** | Có | **39** | Xem hết | Phát đủ 100% khung hình nhưng **chuyển tab tới 39 lần** và tua đi tua lại dày đặc → **Nghi ngờ xem đứt quãng / mở nền** | **Lệch (cảnh báo)** |
| 5 | `HV54F4B8` | `d08-r1-v01` | 280s | 280s (100,0%) | 436s (155,8%) | Có | 1 | Xem hết | Tua lùi nghe lại vài đoạn quan trọng, chỉ 1 lần chuyển tab → **Xem hết** | Khớp |
| 6 | `HV365409` | `d06-r1-v02` | 230s | 230s (100,0%) | 267s (115,9%) | Có | 0 | Xem hết | Xem tập trung (0 chuyển tab), tua lùi đoạn 66s→30s nghe lại → **Xem hết** | Khớp |
| 7 | `HV2CCF09` | `d05-r2-v06` | 190s | 190s (100,0%) | 190s (100,0%) | Có | 0 | Xem hết | Xem một mạch 0s → 189,8s, 0 lần chuyển tab → **Xem hết** | Khớp |
| 8 | `HVE3033F` | `d15-r1-v01` | 190s | 0s (0,0%) | 0s (0,0%) | Không | 0 | Chưa hết | Chỉ có `video_opened`, không có đoạn phát → **Chưa hết** | Khớp |
| 9 | `HV28F4D1` | `d05-r2-v01` | 289s | 0s (0,0%) | 0s (0,0%) | Không | 5 | Chưa hết | Mở lên không phát đoạn nào → **Chưa hết** | Khớp |
| 10 | `HVFE6ABE` | `d06-r1-v04` | 213s | 213s (100,0%) | 213s (100,0%) | Có | 5 | Xem hết | Phát đủ từ 0s → 212,9s theo 4 đoạn nối tiếp → **Xem hết** | Khớp |

- **Kết quả kiểm tay:** **Khớp 9 / 10** (về kỹ thuật phát đủ khung hình là 10/10, nhưng đọc tay phát hiện **1 trường hợp lệch/đáng ngờ** là `#4 HV5B3DD6 | d03-r2-v01` chuyển tab tới **39 lần** trong một video 3,8 phút và cộng thô lên tới `249,3%`).
- **Bài học rút ra:** Luật `merge intervals ≥ 80%` khắc phục tốt hoàn toàn lỗi cộng thô >100% (thấy rõ ở ca `#4`, `#5`, `#6`), nhưng vẫn **không phân biệt được người học tập trung với người bật video rồi liên tục nhảy tab**. Nếu cải tiến thêm có thể đặt chỉ số canh chừng theo `so_lan_chuyen_tab`.

---

## Đối chiếu với AI (Bước 4)

**Câu hỏi 1:** *"Bao nhiêu % người học xem hết video?"*
- **Câu trả lời của AI (dán nguyên khi hỏi thẳng trên data gốc chưa đặt luật ngã rẽ):**
  > “Trong 2.115 tài khoản ở `01_learners.csv`, có 214 người học có sự kiện `video_ended` trong `04_video_events.csv` (10,1% tổng tài khoản, hoặc 214/594 = 36,0% số người có mở video). Tính theo lượt cặp người × video thì có 2.001/5.063 cặp có `video_ended` (39,5%).”
- **Số của chúng tôi:**
  - Theo **cặp `(ma_hv, video)` hợp lệ** sau lọc 79 TK test/UAT và gộp khoảng trùng ≥ 80%: **2.095 / 4.931 cặp = 42,5%**.
  - Theo **số người học** có ≥ 1 video thực xem ≥ 80%: **208 / 584 người xem video = 35,6%** (trên 589 người hoạt động khung chung `≥ 06/10` là **35,3%**; trên 2.036 tổng học viên thật là **10,2%**).
- **Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:** Câu trả lời mặc định của AI dính **3 lỗi**: (1) chưa lọc 79 tài khoản `dev`/`labcoach`/`(không ghi)` (thừa 6 người và 132 cặp); (2) dùng `video_ended` nên dính **61 cặp tua thẳng tới cuối dù thực phát <50%** và bỏ sót người xem ≥ 80–95% nhưng đóng trước vài giây cuối (kéo tỷ lệ theo cặp tụt xuống `39,5%` thay vì `42,5%`); (3) ném ra con số `10,1%` trên 2.115 mà không cảnh báo 66,9% tài khoản nhập danh sách chưa từng mở app. Số của nhóm đúng hơn theo tiêu chí **đo đúng nội dung thực tiếp nhận và đồng nhất mẫu số**.

**Câu hỏi 2:** *"Bao nhiêu % người học dùng trợ giảng AI?"*
- **Câu trả lời của AI (dán nguyên khi hỏi thẳng trên data gốc chưa đặt luật ngã rẽ):**
  > “Có 299 người học từng gửi tin nhắn trong `05_tutor_chat.csv` trên tổng số 2.115 tài khoản, tương đương 14,1%.”
- **Số của chúng tôi:**
  - **Trong khung chung `≥ 06/10` (`589` người hoạt động):** **205 / 589 = 34,8%** có gửi ít nhất 1 tin (nếu bỏ tin bấm nút tự điền `bam_nut`, chỉ còn **175 / 589 = 29,7%** tự gõ câu hỏi/trả lời).
  - **Tính toàn kỳ `16/09 → 30/11` (`674` người hoạt động):** **291 / 674 = 43,2%** gửi ít nhất 1 tin, và **261 / 674 = 38,7%** tự gõ ít nhất 1 tin (trên 2.036 tổng học viên thật là **14,3%** mọi tin và **12,8%** tự gõ). Trong toàn bộ 2.049 tin sau lọc, có tới **526 tin (25,7%)** là câu do app tự điền khi bấm nút.
- **Khác ở đâu, vì sao:** AI mặc định không lọc 3 tài khoản `dev` (chiếm 134 tin) và 9 tài khoản `(không ghi)` (30 tin), chia thẳng cho 2.115 tài khoản (lẫn 1.362 người chưa từng vào app), đồng thời gộp cả **25,7% tin bấm nút tự điền** như thể người học chủ động hỏi AI.

---

## Dashboard (Bước 5)

> *(Phần phụ trách chính của Nguyễn Quang Huy – Issue #4)*

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| 1. Học viên hoạt động (`≥ 06/10`) | **589 (28,9%)** | Số học viên thật có ≥ 1 sự kiện hành vi trong khung chung `≥ 06/10/2026` (so với toàn kỳ `16/09–30/11`: 674/2.036 = 33,1%) | 2.036 tài khoản học viên thật (đã lọc 79 TK test/UAT/nội bộ) | Output |
| 2. Tỷ lệ xem hết video (`≥ 80%`) | **42,5%** *(2.095 cặp)* · **35,6%** *(208 người)* | Cặp `(ma_hv, video)` có tổng thời lượng thực phát sau gộp đoạn trùng ≥ 80% `do_dai_giay` (hoặc người xem hết ≥ 1 video) | 4.931 cặp `(ma_hv, video)` hợp lệ · 584 người có mở video (`≥ 06/10`) | **Outcome** |
| 3. Tỷ lệ quay lại (`≥ 2 ngày`) | **67,9%** *(400 người)* | Số học viên có hoạt động ở ≥ 2 ngày dương lịch khác nhau (cao hơn mức 55,5% nếu đếm `session_started >= 2`) | 589 người hoạt động khung chung `≥ 06/10` | **Outcome** |
| 4. Tự gõ hỏi/đáp Trợ giảng AI | **29,7%** *(175 người)* | Số học viên gửi ≥ 1 tin **tự viết** (đã loại **526/1.636 = 32,2%** tin bấm nút tự điền `bam_nut`; nếu tính cả bấm nút là 205/589 = 34,8%) | 589 người hoạt động khung chung `≥ 06/10` | Output |
| 5. Viết Sổ hiểu bài (`≥ 1 ý`) | **8,0%** *(25 người)* | Số học viên viết ≥ 1 ý chính trong `07_notebook_entries.csv` (trong đó **16/25 = 64,0%** sửa & nhờ Snoop nhận xét ≥ 2 lần; mở tab là 113/314 = 36,0%) | 314 người hoạt động từ ngày ra mắt `17/11/2026` | **Outcome** |
| 6. Tỷ lệ Học chủ động (Pro user) | **8,7%** *(51 người)* | Học viên hoạt động ≥ 4 ngày VÀ (tự viết ≥ 5 tin AI hoặc viết ≥ 2 ý Sổ hiểu bài) | 589 người hoạt động khung chung `≥ 06/10` | **Outcome** |

### B. Theo tính năng
- **Video (đường bỏ dở 0–100% trên 4.931 cặp):** Tụt dốc mạnh nhất ngay trong **10% đầu tiên** — từ 100,0% (4.931 cặp) rơi thẳng xuống **53,2%** (2.622 cặp). Tuy nhiên, một khi đã vượt qua mốc 10%, đường cong gần như phẳng: **79,9%** số cặp qua 10% (`2.095 / 2.622`) xem trọn tới ≥ 80% (và 37,5% đạt 100%).
- **Trợ giảng AI (scatter theo vị trí video & `ngay_hoc`, khung `≥ 06/10`, 1.636 tin):** Đã tách rõ **526 tin bấm nút (32,2%)** và **1.110 tin tự viết (67,8%)** (`1.446 question`, `167 reply`, `23 mention`). Tin nhắn tập trung dày nhất ở `ngay_hoc 1` (496 tin), `4` (208), `3` (176), `2` (140), `5` (124); vị trí hỏi dồn ở phút thứ 1–5 của video (**trung vị 166 giây**, Q1 = 81s, Q3 = 210s; 903/1.321 tin có tọa độ rơi vào khoảng 60–300 giây). Trên mẫu 300 tin toàn kỳ, model gắn 91 tin `bam_nut` (30,3%). Mẫu này khác khung 1.636 tin trên dashboard, nên chênh lệch chưa cho biết luật chuỗi bỏ sót bao nhiêu tin.
- **Sổ hiểu bài (theo ngày từ `17/11` đến `30/11`):** Số người mở tab duy trì 4–11 người/ngày và tăng vọt ngày `27/11` (**45 người mở**, 9 người nhờ nhận xét, 7 người viết lại ≥ 2 lần). Tổng cộng 113 người mở tab nhưng chỉ **25 người viết (22,1% chuyển đổi từ mở sang viết)**; điểm sáng là **16/25 người viết (64,0%)** đã chỉnh sửa và nhờ Snoop nhận xét từ 2 lần trở lên (tổng 101 ý, 5 lượt ôn tập `on_tap`).

### C. Phân nhóm người dùng (điền ở Chặng 4)
Chia 589 người hoạt động khung chung `≥ 06/10` thành 3 nhóm: **Ghé qua** (283 người – 48,0%), **Học đều** (255 người – 43,3%), và **Học chủ động / Pro user** (51 người – 8,7%). Chi tiết ngưỡng, so sánh 3 tính năng và chân dung 4 Pro user trình bày tại `work/4-segments.md` và biểu đồ **C1–C2** trên `dashboard/dashboard.png`.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **46,8% lượt mở video rơi rụng ngay trong 10% đầu** (4.931 → 2.622 cặp), nhưng **79,9% số lượt qua mốc 10% xem hết ≥ 80%** (2.095/2.622). | Nhiều học viên mở video để kiểm tra bài/tìm đoạn cần xem hoặc bị mất tập trung ngay đầu bài; khi đã thực sự vào mạch giảng thì nội dung đủ gọn (3–5 phút) để xem trọn. | Tối ưu 30 giây mở đầu video (nêu rõ mục tiêu bài & câu hỏi dẫn) và kiểm tra xem nhóm rơi 0–10% có phải do mở trên điện thoại hay chỉ bấm lướt mục lục. |
| 2 | **32,2% tin nhắn AI trong khung `≥ 06/10` (526/1.636 tin) là tin bấm nút tự điền**, và tin tự hỏi dồn vào đoạn giữa video (60–300s, trung vị 166s) ở các ngày đầu (`ngay_hoc 1–5`). | Nút bấm giải thích slide/câu sai giúp giảm rào cản bắt đầu, nhưng nếu đếm chung sẽ làm ảo hóa mức độ chủ động; điểm nghẽn kiến thức tập trung mạnh ở các bài nền tảng đầu khoá. | Luôn tách riêng tin `bam_nut` trên dashboard; rà soát lại các slide ở mốc 1–5 phút của `ngay_hoc 1–4` để làm rõ ví dụ ngay trong bài giảng. |
| 3 | **Sổ hiểu bài có tỷ lệ chuyển đổi mở → viết thấp (25/113 = 22,1%, tương đương 8,0% trên 314 người hoạt động từ 17/11)**, nhưng **64,0% người đã viết (16/25) sửa lại và nhờ Snoop nhận xét ≥ 2 lần**. | Người học ngại bắt đầu từ ô trống ("blank page friction") hoặc chưa hiểu rõ lợi ích khi vừa ra mắt; nhưng khi đã viết thử và nhận phản hồi chi tiết từ Snoop thì họ thấy hữu ích và chủ động cải thiện câu trả lời. | Thêm gợi ý khung ý ngắn (prompt starter) ngay trong tab Sổ hiểu bài và nhắc mở sổ ngay khi vừa xem hết video (`video_ended`) thay vì để tab bị động. |

**Đối chiếu giả thuyết.** H1 đúng trên các cặp quan sát được (2.095/2.622 = 79,9%). H2 sai theo luật nhận diện hai mẫu nút (526/1.636 = 32,2%). H3 phù hợp với hai tỷ lệ 25/113 và 16/25. Log chưa cho biết vì sao người mở Sổ dừng trước khi viết.

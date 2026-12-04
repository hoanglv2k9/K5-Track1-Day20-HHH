# Chặng 2 · Đo và dựng dashboard

Mọi số dưới đây tính bằng `work/analysis/metrics.py` (chạy từ gốc repo: `python work/analysis/metrics.py`; kết quả thô ở `work/analysis/results.json`). Trừ khi ghi khác: **đã lọc** `dev`, `labcoach-k3`, `(không ghi)`; **cửa sổ** 07/10–30/11/2026 (khoảng mọi file 02, 04, 05, 06 đều đang ghi).

**Luật chung dùng lại nhiều lần**
- **Xem hết** một video = với một cặp người × video, gộp mọi đoạn trong `cac_doan_da_xem` (`video_segments_flushed`), đoạn trùng chỉ tính một lần, chia cho `do_dai_giay` (file 03) **≥ 90%**. 6 video không có độ dài bị bỏ.
- **Tin tự viết** = tin trong 05 **không** bắt đầu bằng "giải thích giúp mình đoạn này trong bài giảng" hoặc "Vì sao mình chọn sai câu này?" (hai câu do nút tự điền).
- **Core action trong tuần** = có ít nhất một: xem hết 1 video · 1 tin tự viết · 1 lần Snoop nhận xét sổ (`so_hieu_bai_reviewed`).
- **Người hoạt động** = có ≥1 dấu vết trong 02, 04, 05 hoặc 08 trong cửa sổ → **588 người**.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation 7 ngày | % người hoạt động xem hết video đầu tiên trong 7 ngày kể từ dấu vết đầu tiên | 02/04/05/08 `thoi_diem_vn`; 04 `cac_doan_da_xem` + 03 `do_dai_giay` | Outcome (gần) | Lần đầu nhận đủ nội dung một bài, không phải lần đầu đăng nhập |
| 2 | Retention tuần 1, tuần 2 | Xem 6 thành phần bên dưới | như #1 + 05, 08 | Outcome | Nhịp tuần (Chặng 1) |
| 3 | North Star: người học có core action mỗi tuần | Số người có ≥1 core action trong tuần | 04, 05, 08 | Outcome | Đi theo việc học thật, không theo số click |
| 4 | Tỷ lệ cặp người × video xem hết | Cặp xem hết / cặp đã mở | 04 + 03 | Outcome (video) | Metric tính năng Video; gốc của "người học có tiếp nhận bài" |
| 5 | Người dùng AI (tự viết) | Người có ≥1 tin tự viết / người hoạt động | 05 `cau_hoc_vien_viet` | Output (dùng) | Metric tính năng AI, bỏ tin bấm nút |
| 6 | Người viết Sổ | Người có ≥1 ý trong 07 / người hoạt động từ 17/11 | 07 `ma_hv`; 08 cho mở sổ | Outcome (sổ) | Metric tính năng Sổ, mẫu số công bằng với ngày ra mắt |
| 7 | Engagement: số ngày hoạt động / người | Trung vị số ngày có dấu vết | 02/04/05/08 `thoi_diem_vn` | Output | Tần suất; độ sâu xem ở #4, độ rộng ở Chặng 4 |
| 8 | Canh chừng: % tin bấm nút + độ trễ AI | Tin bấm nút / tổng tin; trung vị `do_tre_ms` | 05 | Guardrail | Đẩy "dùng AI" lên dễ bằng nút tự điền → số tin tăng mà không ai chủ động hơn |

**Activation:** sự kiện bắt đầu = **dấu vết đầu tiên** của người đó trong cửa sổ (không dùng `ngay_tao_tai_khoan` vì tạo hàng loạt 10/09 và 05/11) · sự kiện activation = **xem hết video đầu tiên** · khung thời gian = **7 ngày**. Kết quả: **165/588 = 28,1%**.

**Retention (6 thành phần):**
1. Ai: người học đã lọc (bỏ dev, labcoach-k3, (không ghi)) **đã activation** trong cửa sổ.
2. Mốc bắt đầu: tuần của lần xem hết video đầu tiên (tuần 0).
3. Hành vi tính là "quay lại": có ≥1 **core action** (không chỉ đăng nhập).
4. Nhịp: **tuần** (T2–CN).
5. Kỳ đo: tuần 1 và tuần 2 sau tuần 0.
6. Mẫu số: người activation có tuần 0 + k vẫn nằm trong data (tuần 0 + k ≤ tuần 30/11) → kỳ chưa trọn không bị tính là bỏ.
Kết quả: **tuần 1 = 67/194 = 34,5%** · **tuần 2 = 33/174 = 19,0%**.

**North Star:** số người học có core action mỗi tuần (09–15/11: 144 · 16–22/11: 104 · 23–29/11: 90) · **Chỉ báo sớm:** activation 7 ngày (28,1%) · **Chỉ số canh chừng:** % tin bấm nút (25,7% trên 2.049 tin) và độ trễ AI (trung vị 2,4 s).

## Ba giả thuyết

1. **H1:** Người học có tự viết tin cho AI thì xem hết video nhiều hơn, vì hỏi được chỗ vướng nên không bỏ dở.
2. **H2:** Phần lớn "dùng AI" là bị động (bấm nút, chào hỏi), vì nút tự điền dễ hơn tự viết.
3. **H3:** Sổ hiểu bài được mở nhiều nhưng ít người viết, vì viết lại bằng lời mình tốn công.

## Lọc tài khoản (Bước 2)

| Nhóm | Số tk | Lọc? | Dựa vào đâu |
|---|---|---|---|
| `dev` | 5 | **Bỏ** | Tên nhóm là đội phát triển; 1 tk (HV11B9E8) là người nhắn nhiều nhất toàn data (81 tin), 2 tk dev có 134 tin, 228 dòng phiên chỉ từ 3 người |
| `labcoach-k3` | 21 | **Bỏ** | Coach/người hỗ trợ, không phải người học (không có dấu vết nào) |
| `(không ghi)` | 53 | **Bỏ** | 47/53 tạo ngày **15/09** – không phải ngày nhập lớp (10/09, 05/11) → giống lô tài khoản UAT; tin có kiểu thử hệ thống |
| Các lớp còn lại | 2.036 | Giữ | AI20K Level 3-4, Level 2, 2A, 2B, 3A, 3B |

- **Số đổi:** tin chat 2.079 → **2.049**; người hoạt động trong cửa sổ 595 → **588**.
- **Tài khoản chưa từng dùng:** **1.362/2.036 (66,9%)** tài khoản giữ lại không có dấu vết nào (lớp 2A, 2B, Level 2 gần như không hoạt động) → **không chia cho tổng tài khoản**; mẫu số là người hoạt động.
- **Tử số / mẫu số cùng khoảng:** mọi tỷ lệ dùng cửa sổ 07/10–30/11; Sổ dùng từ 17/11.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ dev + labcoach-k3 + (không ghi) | 2.036 tk · 588 hoạt động · 2.049 tin | Chỉ bỏ `dev` | 2.110 tk · 595 hoạt động · 2.079 tin | Lô (không ghi) tạo ngày lạ, không thuộc lớp; số đổi nhỏ nên giữ an toàn |
| N2 | Người hoạt động, khoảng thời gian | Có dấu vết 02/04/05/08 **trong 07/10–30/11** | **588** | Dấu vết bất kỳ, **toàn bộ data** (10/09–30/11) | **674** | Trước 07/10 chỉ file 05 ghi → người "chỉ chat" bị đếm khác giai đoạn sau. 73 người chỉ có chat mà không có phiên 02 – vẫn tính (file 02 bắt đầu muộn) |
| N3 | Thế nào là "xem hết" | Cặp người × video, đoạn không trùng **≥90%** | **41,2%** của 4.931 cặp | (a) có `video_ended` · (b) cộng thẳng đoạn ≥90% | (a) **40,1%** · (b) **42,4%** | `video_ended` sinh ra cả khi tua tới cuối: **61 cặp có `video_ended` nhưng xem <50%**. Cộng thẳng tính trùng đoạn xem lại. "Lượt" = mỗi cặp, không phải mỗi lần mở (9.661 lần mở – mở lại nhiều lần sẽ kéo tỷ lệ xuống) |
| N4 | Ai là người dùng Sổ | **Viết ≥1 ý** / người hoạt động **từ 17/11** | **25/314 = 8,0%** | (a) **mở sổ** / hoạt động từ 17/11 · (b) viết / tổng tk | (a) **113/314 = 36,0%** · (b) **1,2%** | Mở tab chưa phải dùng (Core Action Card); chia cho tổng tk thì phạt tính năng mới ra mắt |
| N5 | Thế nào là "quay lại" | **Số ngày** có hoạt động ≥2 | **67,7%** người hoạt động | Số **phiên** `session_started` ≥2 | **55,6%** | Một phiên có thể để mở cả tuần; 73 người không có phiên dù có chat. Ngày khớp nhịp học hơn |

**Thẻ "dùng trợ giảng AI":** **không tính** tin bấm nút: **175/588 = 29,8%**. Nếu tính cả bấm nút: **205/588 = 34,9%**. Theo nhãn model ở Chặng 3, tin cộc lốc (`coc_loc` 7,3%) vẫn đang được tính là "dùng" – ghi chú trên thẻ.

## Kiểm tay 10 cặp người × video (Bước 4)

Chọn ngẫu nhiên (`pairs.sample(10, random_state=7)`). Cột "Kết luận tay" **người trong nhóm tự đọc từng dòng 04 rồi điền** (không dùng AI).

| Người | Video | Độ dài (s) | Số lần mở | Tua | `video_ended` | % đoạn không trùng | Luật (≥90%) | Kết luận tay | Khớp? |
|---|---|---|---|---|---|---|---|---|---|
| HV7D8D45 | d06-r1-v04 | 212.9 | 1 | 0 | có | 100% | xem hết | | |
| HV9E4F4A | d01-r1-v01 | 343.8 | 1 | 0 | không | 0% | chưa | | |
| HV566E01 | d07-r2-v03 | 169.3 | 3 | 0 | không | 0% | chưa | | |
| HV25B666 | d08-r1-v02 | 182.4 | 1 | 0 | không | 0% | chưa | | |
| HVF85641 | d04-v01-four-part-prompt | 462.4 | 1 | 0 | không | 0% | chưa | | |
| HVC41B42 | d01-r1-v02 | 369.8 | 1 | 0 | không | 4% | chưa | | |
| HV2F457E | d03-r2-v03 | 158.8 | 1 | 0 | có | 100% | xem hết | | |
| HV0C9965 | d05-r2-v01 | 288.9 | 4 | 0 | không | 0% | chưa | | |
| HVFA5331 | d08-r1-v05 | 239.4 | 1 | 0 | có | 100% | xem hết | | |
| HV702F6E | d08-r1-v03 | 220.3 | 1 | 0 | có | 100% | xem hết | | |

**Số khớp:** … /10 (điền sau khi kiểm tay). Ghi chú: mẫu này không có cặp tua tới cuối; ca "`video_ended` mà xem <50%" (61 cặp) đáng kiểm thêm.

## Đối chiếu với AI (Bước 4)

> **Cần nhóm tự làm:** mở một công cụ AI khác (chế độ không lấy dữ liệu huấn luyện), đưa data, hỏi đúng 2 câu dưới, **dán nguyên văn** câu trả lời. Không được bịa câu trả lời.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
Câu trả lời của AI (dán nguyên văn):
Số của nhóm: **41,2%** cặp người × video (đoạn không trùng ≥90%, đã lọc, cửa sổ 07/10–30/11). Khác vì: … (điển hình AI dùng `video_ended` → ~40%, hoặc chia cho tổng lượt mở / tổng tài khoản, không lọc dev).

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
Câu trả lời của AI (dán nguyên văn):
Số của nhóm: **29,8%** (175/588, tin tự viết). Khác vì: … (mẫu số tổng 2.115 tk → ~10%; có tính tin bấm nút → 34,9%).

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `work/analysis/metrics.py` (chỉ in số tổng hợp, không chứa chữ người học)

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Số | Định nghĩa một dòng | Mẫu số | So với |
|---|---|---|---|---|
| Activation 7 ngày | 28,1% | Xem hết video đầu trong 7 ngày từ dấu vết đầu | 588 người hoạt động | – |
| Retention tuần 1 (outcome) | 34,5% | Có core action ở tuần sau tuần activation | 194 người activation có đủ tuần 1 | Tuần 2: 19,0% |
| Cặp xem hết (outcome) | 41,2% | Đoạn không trùng ≥90% | 4.931 cặp người × video | `video_ended`: 40,1% |
| Dùng AI (tự viết) | 29,8% | ≥1 tin tự viết, bỏ bấm nút | 588 người hoạt động | Kể cả nút: 34,9% |
| Viết Sổ hiểu bài | 8,0% | ≥1 ý viết | 314 người hoạt động từ 17/11 | Mở sổ: 36,0% |
| Canh chừng: tin bấm nút | 25,7% | Tin do nút tự điền | 2.049 tin | Độ trễ AI trung vị 2,4 s |

### B. Theo tính năng
- **Video bỏ dở ở đâu:** đường "số cặp đã xem ≥ x%" tụt mạnh ngay từ 0–5% (nhiều cặp mở mà không phát đoạn nào), sau đó đi gần ngang tới 90–100% → người học bỏ **ngay đầu**, không bỏ giữa chừng.
- **Trợ giảng AI dùng lúc nào:** scatter vị trí trong video × ngày học; tin bấm nút (đỏ) dồn ở **giây ~130–230, ngày học 1–11** (đoạn giữa bài, chỗ có slide/câu hỏi); tin tự viết (xanh) có một cột dày ở **giây 0** (hỏi trước khi xem: "hôm nay học gì", "tóm tắt").
- **Sổ:** đỉnh 27/11 (45 người mở, 9 người viết) – một ngày đột biến, còn lại 4–11 người mở/ngày.
- **Sổ hiểu bài từ 17/11:** mỗi ngày: số người mở sổ, số người viết + nhờ nhận xét, số người viết lại sau nhận xét → khoảng cách lớn giữa mở và viết.

### C. Phân nhóm người dùng (điền ở Chặng 4)
Xem `4-segments.md`; biểu đồ phần C trong `dashboard.png`.

### Ba insight

1. **Điều thấy:** người có tự viết tin cho AI có tỷ lệ cặp xem hết trung bình **33,3%**, người không dùng AI **9,9%** (588 người hoạt động). **Vì sao có thể:** người chịu hỏi là người vốn chăm hơn – **chưa phải nhân quả** (H1 chưa đủ data để nói AI gây ra việc xem hết). **Kiểm tiếp:** so cùng người trước/sau lần đầu hỏi AI.
2. **Điều thấy:** **25,7%** tin là bấm nút; theo nhãn model trên mẫu 300 tin, chỉ **16,3%** là hỏi sâu hoặc nêu ý riêng (`hoi_sau` 11,3% + `neu_y_rieng` 5,0%), còn `coc_loc` + `ngoai_bai` = 20,3%. **Vì sao:** nút tự điền và câu gợi ý trên slide dễ bấm/chép hơn tự nghĩ. **Kết luận:** H2 **đúng** trên mẫu. **Làm gì:** sau câu trả lời cho tin bấm nút, gợi ý một câu hỏi tiếp để kéo lên `hoi_sau`.
3. **Điều thấy:** từ 17/11, **113** người mở sổ nhưng chỉ **25** người viết (8,0% người hoạt động); trong 101 ý đã viết, 36 lần nhờ nhận xét ≥2 lần. **Vì sao:** viết lại bằng lời mình tốn công; người đã viết thì quay lại sửa. **Kết luận:** H3 **đúng**. **Làm gì:** gợi ý một câu mở đầu ý ngay khi mở sổ; theo dõi tỷ lệ mở → viết.

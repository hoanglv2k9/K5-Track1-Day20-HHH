# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Tính bằng `work/analysis/metrics.py` (phần "Chặng 4"). Người hoạt động = 588 (đã lọc, cửa sổ 07/10–30/11).

## Định nghĩa nhóm

Hai trục: **độ đều đặn** (số ngày có dấu vết 02/04/05/08) và **mức chủ động** (số tin tự viết, bỏ bấm nút, file 05; hoặc có viết Sổ, file 07).

| Nhóm | Định nghĩa (tính được) | Số người | % người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày hoạt động | 302 | 51,4% |
| Học đều | ≥ 3 ngày, không đạt điều kiện pro | 231 | 39,3% |
| Học chủ động (pro) | ≥ 4 ngày **và** (≥ 5 tin tự viết **hoặc** ≥ 1 ý trong Sổ) | 55 | 9,4% |

Đã kiểm: cả 3 nhóm chỉ gồm lớp học (đã bỏ dev – nơi có tài khoản nhắn nhiều nhất toàn data – labcoach-k3, (không ghi)).

## So sánh ba tính năng giữa các nhóm

| Nhóm | Ngày hoạt động (trung vị) | **Video:** % cặp xem hết (TB) | **Video:** số video xem hết (trung vị) | **AI:** tin tự viết (trung vị) | **Sổ:** % có viết |
|---|---|---|---|---|---|
| Ghé qua | 1 | 4,3% | 0 | 0 | 2,0% |
| Học đều | 4 | 25,7% | 1 | 0 | 2,6% |
| Học chủ động (pro) | 7 | 47,4% | 7 | 10 | 23,6% |

Tránh vòng lặp: số ngày, tin tự viết, Sổ là **chỉ số dùng để chia nhóm** nên không dùng để kết luận nhóm khác nhau. Chỉ số **không** dùng để chia là **xem hết video**: pro 47,4% so với học đều 25,7%, ghé qua 4,3% → khác thật về hành vi học.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn: pro user có 8–30 tin tự viết (bỏ người quá ít để đọc và người quá nhiều), lấy ngẫu nhiên 4 (`random.seed(20)`). Cả 4 thuộc **AI20K Level 3-4** (không phải tài khoản test). Nhãn A gắn cho **mọi tin** của 4 người (model, cùng prompt v1).

| Người | Học lúc nào, bao lâu | Hỏi gì, ở đâu | Nhãn A (số tin) | Hiểu hay lấy đáp án? |
|---|---|---|---|---|
| HV34D7BF | 9 ngày chat, 17 ngày xem video, 157 lần mở video; ngày học 1–5, 15; giờ trung vị 10h | Mở đầu bằng "hi" ở giây 0 (T00628, T00658), dán đề quiz và bấm "vì sao sai" | bam_nut 8 · coc_loc 5 · tu_hoi 5 · dap_ngan 2 · hoi_sau 2 (22) | Chủ yếu **lấy đáp án**/hỏi khái niệm ngoài bài; ít đào sâu |
| HV4BC9CA | 1 ngày, ngày học 14, buổi sáng; 26 tin liên tục; có dùng Sổ (5 ý) | Hỏi thuật ngữ deploy (12-factor, p99, SLI); chuỗi tính p99 (T02196–T02198) | bam_nut (nghi chép câu gợi ý) 13 · tu_hoi 6 · hoi_sau 5 · neu_y_rieng 1 · dap_ngan 1 (26) | **Hiểu**: tự tính, AI xác nhận phép tính (T02196) rồi hỏi tiếp |
| HV6C5012 | 3 ngày, ngày học 1, 4, 9, đầu giờ chiều | Gần như toàn câu gợi ý slide về attention, temperature (T01054, T01061) | bam_nut (nghi chép) 9 · tu_hoi 2 · hoi_sau 1 (12) | **Chủ động bề mặt**: nhiều tin nhưng chép câu gợi ý |
| HV91EA4D | 2 ngày, ngày học 4, đêm (giờ trung vị 0h) | 9 tin liên tiếp ở **cùng giây 181** về few-shot (T00810–T00816) | hoi_sau 9 · bam_nut 6 (15) | **Hiểu**: đào sâu một ý, xin ví dụ ngoài bài |

**Tổng 75 tin của 4 người:** bam_nut 36 (48%) · hoi_sau 17 (23%) · tu_hoi 13 · coc_loc 5 · dap_ngan 3 · neu_y_rieng 1. → **2/4 người sâu thật** (HV4BC9CA, HV91EA4D), **2/4 chỉ nhắn nhiều** (HV34D7BF, HV6C5012).

**Tự chấm câu trả lời AI** (rút gọn, cần nhóm mở lại nguyên văn để xác nhận):
- T00923 (HV34D7BF hỏi đánh giá model): AI đáp "nằm ngoài đoạn bài" → **từ chối nhầm** nhẹ, chủ đề eval có trong khoá.
- T01063 (HV6C5012, câu gợi ý trên slide về Q/K/V): AI mở bằng "Phần này ngoài bài giảng, mình bổ sung" dù câu do chính slide gợi ý → **gắn nhầm "ngoài bài"**.
- T02196 (HV4BC9CA): AI kiểm phép tính (1+2)×10 = 30, đúng điều được hỏi, rõ.
- T00811–T00813 (HV91EA4D): người học hỏi ví dụ 3 lần, AI lặp lại "ba loại đó là zero-shot, few-shot…" → **trả lời chưa đúng điều được hỏi** (xin ví dụ, nhận định nghĩa).
- T00649 (HV34D7BF "chưa hiểu mỗi bước…"): AI giải thích đúng chỗ "nấc" được hỏi.

## So với số đông

Trên mẫu 300 tin của mọi người: hoi_sau 11,3%, neu_y_rieng 5,0%. Ở 4 pro user: hoi_sau **23%**. Điều pro user làm mà số đông không làm: **hỏi tiếp cùng một ý ở cùng một mốc video** thay vì hỏi một câu rồi đi. Điều này **dạy được** qua thiết kế: sau mỗi câu trả lời, gợi ý sẵn 1–2 câu hỏi tiếp ("Cho ví dụ ngoài bài?", "Nếu … thì sao?").

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **"Chủ động" theo số đếm bị thổi phồng bởi câu gợi ý chép lại.** 2/4 pro user có phần lớn tin là chép nguyên câu gợi ý trên slide: HV6C5012 9/12 (T01054, T01061), HV4BC9CA 13/26 (T02186, T02203). Luật "tin tự viết" ở Chặng 2 không bắt được kiểu này → số "dùng AI tự viết" (29,8%) cao hơn thực tế.
2. **Độ sâu thật xuất hiện thành chuỗi hỏi tiếp tại một mốc video, khi AI đáp lại bằng một bước cụ thể.** HV91EA4D: 7 tin hoi_sau liên tiếp tại giây 181 (T00810, T00815); HV4BC9CA: tự tính rồi hỏi tiếp khi AI xác nhận phép tính (T02196, T02197). Ngược lại, khi AI lặp định nghĩa (T00812, T00813), người học phải hỏi lại 3 lần.

**Đề xuất cho sản phẩm:** đánh dấu câu hỏi đến từ gợi ý slide như một sự kiện riêng, và sau mỗi câu trả lời hiện 1–2 câu hỏi tiếp cùng ý (ví dụ ngoài bài / "nếu … thì sao") để kéo người học từ bam_nut lên hoi_sau.

**Sự kiện còn thiếu:** `quiz_answered` (câu hỏi bật lên giữa video: đáp án chọn, đúng/sai, lần thử) – tín hiệu gần "hiểu bài" nhất nhưng log không ghi; và cờ `goi_y_slide_clicked` / dán vs gõ cho tin chat.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ** để nói Preclass giúp *hiểu* bài; có dấu hiệu tốt ở nhóm nhỏ dùng AI chủ động, nên **đáng đầu tư tiếp có điều kiện** – đầu tư vào việc kéo người học hỏi sâu, không vào việc tăng số tin.

**Ba con số chứng minh:**
1. **41,2%** cặp người × video được xem hết (đoạn không trùng ≥ 90% độ dài; mẫu số 4.931 cặp người × video đã mở, người học đã lọc, 07/10–30/11). Hơn nửa lượt mở không xem đủ bài.
2. **Retention tuần 1 = 34,5%** (có core action ở tuần sau tuần activation; mẫu số 194 người đã activation và có đủ tuần 1).
3. **16,3%** tin nhắn AI là hỏi sâu hoặc nêu ý riêng (`hoi_sau` + `neu_y_rieng`, nhãn model; mẫu số 300 tin ngẫu nhiên đã lọc), trong khi **25,7%** tin là bấm nút (mẫu số 2.049 tin). Người dùng AI tự viết xem hết 33,3% video so với 9,9% ở người không dùng – tương quan, chưa phải nhân quả.

**Một đề xuất cho đội sản phẩm:** thêm gợi ý câu hỏi tiếp cùng ý sau mỗi câu trả lời của Snoop, và đo thành công bằng % tin `hoi_sau`/`neu_y_rieng`, không bằng số tin.

**Một điều tracking còn thiếu:** kết quả câu hỏi bật lên giữa video (`quiz_answered`: đáp án, đúng/sai) – thiếu nó thì không đo được "hiểu bài", chỉ đo được "đã xem".

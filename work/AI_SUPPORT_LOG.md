# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| 1 | Claude Code (Claude Opus 5.5): gợi ý khung bản đồ dấu vết, Core Action Card, đếm phiên theo thứ/giờ cho kết luận nhịp | Bản đầu gộp "hỏi Snoop" vào dòng `video_seeked` (sai file); ghi "không rõ thời điểm" dù file 06 có `vi_tri_trong_video_giay` | Tách thành dòng riêng theo file 05; thêm dòng "câu hỏi bật lên: không có dấu vết" |
| 2 | Claude Code viết `work/analysis/metrics.py` (pandas, matplotlib): lọc tài khoản, 5 ngã rẽ hai phương án, retention, dashboard | Luật "tin tự viết" chỉ bắt 2 câu nút cố định, **bỏ sót câu chép nguyên gợi ý slide** (Chặng 3–4 mới phát hiện); thẻ KPI chữ nhỏ, tràn ô | Giữ luật chuỗi cho dashboard nhưng ghi rõ giới hạn; dùng nhãn model để báo phần bị sót (30,3% vs 25,7%). Kiểm tay 10 cặp do người làm |
| 3 | Claude Code làm model gắn nhãn A + B cho 300 tin mẫu và 30 tin phiếu; gợi ý bộ nhãn B | Lưỡng lự `hoi_sau` vs `tu_hoi` khi có "thế/vậy" nhưng sang ý khác; nhãn "khác" 11% (> 10%) | Nhãn tay do người gắn, không AI; prompt v2 sửa sau khi so với nhãn chốt (15 đầu sửa, 15 sau chấm) |
| 4 | Claude Code đọc toàn bộ tin của 4 pro user, gắn nhãn A, tìm pattern kèm mã tin | Tự chấm câu trả lời AI dựa trên bản rút gọn – có thể sót ngữ cảnh | Nhóm mở lại nguyên văn các mã tin dẫn chứng trước khi bảo vệ |

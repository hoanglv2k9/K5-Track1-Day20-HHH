# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách dựng: lọc dev, labcoach-k3, (không ghi) → mẫu ngẫu nhiên (`random_state=20`) → đọc 50 tin đầu của mẫu 300 → gom kiểu nhu cầu → 7 nhãn ban đầu. Bộ A đo **mức chủ động**, bộ B đo **nội dung cần**.

| Nhãn | Định nghĩa một câu | 2 ví dụ (mã tin) | Dễ nhầm với | Việc đội sản phẩm có thể làm |
|---|---|---|---|---|
| `khai_niem` | Muốn hiểu một khái niệm/cơ chế trong bài (là gì, khác gì, vì sao) | T02033, T00804 | `ung_dung_vi_du` – "X là gì" là `khai_niem`; "cho ví dụ X" là `ung_dung_vi_du` | Làm tốt giải thích khái niệm, gắn mốc video |
| `ung_dung_vi_du` | Xin ví dụ, áp dụng vào tình huống, hoặc hỏi "nếu… thì sao" | T01989, T00834 | `khai_niem` (xem trên) | Kho ví dụ ngoài bài, tình huống thực tế |
| `lam_bai` | Hỏi về câu hỏi/quiz/bài ôn: đáp án, vì sao sai, câu ở phần nào | T02054, T01923 | `dinh_huong_noi_dung` – hỏi "câu 1 ở phần nào" là `lam_bai` vì gắn với bài làm | Giải thích sai đáp án, dẫn về đoạn giảng |
| `dinh_huong_noi_dung` | Hỏi hôm nay học gì, tóm tắt video/phần, bài nằm ở đâu | T00132, T02044 | `khai_niem` – tóm tắt cả phần là định hướng, hỏi một khái niệm là `khai_niem` | Tóm tắt đầu bài, mục lục theo mốc |
| `thao_luan_ban_AI` | Trả lời / tranh luận với lời bạn học AI (Ducky, Naveen, Cụt, Dino) | T00792, T01004 | `xa_giao_khac` – trả lời trêu chọc không về bài vẫn là `thao_luan_ban_AI` nếu đáp lời bạn AI về chủ đề bài | Chỉnh tần suất/chất lượng câu hỏi ngược của bạn AI |
| `ve_he_thong_AI` | Hỏi/dò về chính AI hay app: bạn là ai, system prompt, sao trả lời nhanh, thử phá | T00360, T00027 | `xa_giao_khac` – có ý dò hệ thống thì là `ve_he_thong_AI` | Giới thiệu vai từng agent; chặn tiêm lệnh |
| `xa_giao_khac` | Chào hỏi, chuyện riêng, ký tự vô nghĩa, ngoài khoá | T00302, T00848 | `ve_he_thong_AI` (xem trên) | Không cần đầu tư; theo dõi tỷ lệ |
| `lien_he_lop` | Muốn liên hệ người hỗ trợ, hỏi ai đang trong lớp hoặc nhờ một việc liên quan đến lớp | T00025, T01334 | Hỏi nội dung buổi học là `dinh_huong_noi_dung`; hỏi người trong lớp là `lien_he_lop`. Chào đơn thuần vẫn ở `xa_giao_khac`. | Thêm đường dẫn liên hệ người hỗ trợ ngay trong khung chat |

Khi soát 33 tin ở nhóm còn lại, có 4 tin mang nhu cầu liên hệ hoặc tương tác với người trong lớp (T00025, T00247, T00251, T01334). Tách nhu cầu này thành nhãn thứ tám còn 29/300 tin ở nhóm khác (9,7%). Đây là lượt rà lại nhãn B bằng Codex, sau lần chạy Claude ban đầu. Nhãn A giữ theo lần chạy đầu để đối chiếu độc lập với phiếu tay.

Trên 300 tin, nhu cầu gặp nhiều nhất là giải thích khái niệm (132 tin), tiếp theo là thảo luận với bạn AI (44). Hai nhóm có thể dùng cùng một đoạn video nhưng cần phản hồi khác nhau: một bên cần lời giải thích, bên kia cần AI theo được ý đang tranh luận.

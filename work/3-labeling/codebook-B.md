# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách dựng: lọc dev, labcoach-k3, (không ghi) → mẫu ngẫu nhiên (`random_state=20`) → đọc 50 tin đầu của mẫu 300 → gom kiểu nhu cầu → 7 nhãn. Bộ A đo **mức chủ động**, bộ B đo **nội dung cần**.

| Nhãn | Định nghĩa một câu | 2 ví dụ (mã tin) | Dễ nhầm với | Việc đội sản phẩm có thể làm |
|---|---|---|---|---|
| `khai_niem` | Muốn hiểu một khái niệm/cơ chế trong bài (là gì, khác gì, vì sao) | T02033, T00804 | `ung_dung_vi_du` – "X là gì" là `khai_niem`; "cho ví dụ X" là `ung_dung_vi_du` | Làm tốt giải thích khái niệm, gắn mốc video |
| `ung_dung_vi_du` | Xin ví dụ, áp dụng vào tình huống, hoặc hỏi "nếu… thì sao" | T01989, T00834 | `khai_niem` (xem trên) | Kho ví dụ ngoài bài, tình huống thực tế |
| `lam_bai` | Hỏi về câu hỏi/quiz/bài ôn: đáp án, vì sao sai, câu ở phần nào | T02054, T01923 | `dinh_huong_noi_dung` – hỏi "câu 1 ở phần nào" là `lam_bai` vì gắn với bài làm | Giải thích sai đáp án, dẫn về đoạn giảng |
| `dinh_huong_noi_dung` | Hỏi hôm nay học gì, tóm tắt video/phần, bài nằm ở đâu | T00132, T02044 | `khai_niem` – tóm tắt cả phần là định hướng, hỏi một khái niệm là `khai_niem` | Tóm tắt đầu bài, mục lục theo mốc |
| `thao_luan_ban_AI` | Trả lời / tranh luận với lời bạn học AI (Ducky, Naveen, Cụt, Dino) | T00792, T01004 | `xa_giao_khac` – trả lời trêu chọc không về bài vẫn là `thao_luan_ban_AI` nếu đáp lời bạn AI về chủ đề bài | Chỉnh tần suất/chất lượng câu hỏi ngược của bạn AI |
| `ve_he_thong_AI` | Hỏi/dò về chính AI hay app: bạn là ai, system prompt, sao trả lời nhanh, thử phá | T00360, T00027 | `xa_giao_khac` – có ý dò hệ thống thì là `ve_he_thong_AI` | Giới thiệu vai từng agent; chặn tiêm lệnh |
| `xa_giao_khac` | Chào hỏi, chuyện riêng, ký tự vô nghĩa, ngoài khoá | T02031, T00848 | `ve_he_thong_AI` (xem trên) | Không cần đầu tư; theo dõi tỷ lệ |

**Phân bố trên mẫu 300 (nhãn model):** khai_niem 44,3% · thao_luan_ban_AI 14,3% · xa_giao_khac 11,0% · ung_dung_vi_du 8,3% · lam_bai 8,3% · dinh_huong_noi_dung 7,3% · ve_he_thong_AI 6,3%.
Nhãn "khác" (`xa_giao_khac`) **11,0%**, hơi trên mức 10% – chủ yếu "hi/hello", chấp nhận được vì không chứa nhu cầu học. `khai_niem` chiếm 44% → đội sản phẩm nên ưu tiên chất lượng giải thích khái niệm gắn với đoạn video.

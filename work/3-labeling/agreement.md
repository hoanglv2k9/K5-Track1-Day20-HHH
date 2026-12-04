# Độ khớp (Chặng 3)

Kết quả chạy thật từ `python work/analysis/labels.py` sau khi cả 3 thành viên gắn tay độc lập và chốt `nhan_chot` (30/30 tin):

| So sánh | Khớp / 30 | % |
|---|---:|---:|
| Người 1 (Hiếu) với Người 2 (Hoàng) | 24 / 30 | 80,0% |
| Người 1 (Hiếu) với Người 3 (Huy) | 28 / 30 | 93,3% |
| Người 2 (Hoàng) với Người 3 (Huy) | 26 / 30 | 86,7% |
| Đồng thuận tuyệt đối cả 3 người | 24 / 30 | 80,0% |
| **Model (prompt v1, Claude Opus 5.5) với `nhan_chot`** | **26 / 30** | **86,7%** |

- **Tách tập theo quy tắc Bước 6 (tránh đẹp giả):**
  - **Model (prompt v1) – `nhan_chot`:** Tổng **26/30 (86,7%)** · **15 tin đầu:** **15/15 (100,0%)** · **15 tin sau:** **11/15 (73,3%)**.
  - **Model (prompt v2, Gemini) – `nhan_chot` (chỉ đo trên 15 tin sau `stt 16–30`, lưu tại `work/analysis/model30_v2.csv`):** **14/15 (93,3%)** → **khá hơn (+3 tin / +20,0 điểm %)** so với v1 trên cùng 15 tin kiểm chứng (chỉ còn lệch 1 ca ranh giới Luật 10 là `T01068`). *(Lưu ý phương pháp: do v1 đã đạt 15/15 ở nửa đầu, 3 điểm làm rõ ở v2 xuất phát từ việc rà lại các luật ranh giới bị lưỡng lự khi gắn tay trước khi đo lại trên 15 tin sau.)*

## Bảng nhầm lẫn (prompt v1): hàng là `nhan_chot`, cột là nhãn model

| `nhan_chot` \ Model v1 | `coc_loc` | `ngoai_bai` | `bam_nut` | `dap_ngan` | `tu_hoi` | `hoi_sau` | `neu_y_rieng` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`coc_loc`** | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **`ngoai_bai`** | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| **`bam_nut`** | 0 | 0 | 7 | 0 | 1 | 0 | 0 |
| **`dap_ngan`** | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| **`tu_hoi`** | 0 | 1 | 1 | 0 | 6 | 0 | 0 |
| **`hoi_sau`** | 1 | 0 | 0 | 0 | 0 | 3 | 0 |
| **`neu_y_rieng`** | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Ba tin model gắn sai (prompt v1)

| Mã tin | Nhãn chốt | Nhãn model (v1) | Vì sao sai (định nghĩa mơ hồ / thiếu ngữ cảnh / bị câu trong tin lái) |
|---|---|---|---|
| `T00421` | `tu_hoi` | `ngoai_bai` | **Bỏ sót Luật 9:** Model thấy câu hỏi về sĩ số lớp (*"có bao nhiêu người trong lớp"*) không phải kiến thức kỹ thuật nên xếp nhầm sang `ngoai_bai`, quên Luật 9 quy định câu hỏi về lớp học vẫn là `tu_hoi`. |
| `T01301` | `hoi_sau` | `coc_loc` | **Thiếu nối ngữ cảnh lượt trước:** Câu chỉ có 2 chữ (*"phần pdf"*) nên model nhìn bề mặt gắn `coc_loc`, bỏ qua tin ngay trước (*"giải thích bài học"*) mà câu này đang thu hẹp phạm vi hỏi. |
| `T02188` | `bam_nut` | `tu_hoi` | **Áp dụng chưa nhất quán Luật 10 (`nghi chép`):** Model không đối chiếu văn phong với tin gõ tay sai chính tả nặng ngay trước đó của cùng người, nên không nhận ra câu chuẩn chính tả này là câu gợi ý chép từ slide. |

*(Ngoài 3 tin tiêu biểu trên, v1 còn lệch 1 ca ranh giới Luật 10 là `T01068`: `nhan_chot = tu_hoi`, model gắn `bam_nut`.)*

## Phân bố nhãn trên mẫu 300 tin (nhãn model, prompt v1)

| Nhãn A | % | | Nhãn B | % |
|---|---|---|---|---|
| `bam_nut` | 30,3 | | `khai_niem` | 44,0 |
| `tu_hoi` | 24,7 | | `thao_luan_ban_AI` | 14,7 |
| `ngoai_bai` | 13,0 | | `xa_giao_khac` | 9,7 |
| `hoi_sau` | 11,3 | | `ung_dung_vi_du` | 8,3 |
| `dap_ngan` | 8,3 | | `lam_bai` | 8,3 |
| `coc_loc` | 7,3 | | `dinh_huong_noi_dung` | 7,3 |
| `neu_y_rieng` | 5,0 | | `ve_he_thong_AI` | 6,3 |
| | | | `lien_he_lop` | 1,3 |

Tỷ lệ B đã tính lại sau lượt soát nhãn `lien_he_lop`. Với bộ A, 91/300 tin là `bam_nut` (30,3%) và 49/300 tin là `hoi_sau` hoặc `neu_y_rieng` (16,3%). Hai nhóm sau đo độ sâu của tin; các tin còn lại vẫn có thể chứa câu hỏi học tập tự viết. Mẫu 300 lấy từ toàn kỳ, còn dashboard chỉ tính từ 06/10.

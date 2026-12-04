# Độ khớp (Chặng 3)

> **Chờ nhãn tay.** Ba người gắn riêng 30 tin trên `data/hand_label_sheet.csv` (không dùng AI), chốt `nhan_chot`, chép sang `hand-labels.csv`. Rồi chạy `python work/analysis/labels.py`: script in số khớp người–người, model–chốt (30, 15 đầu, 15 sau), bảng nhầm lẫn và các tin model sai. Nhãn model cho 30 tin đã có ở `work/analysis/model30.csv`.

**Người – người:** … /30
**Model (prompt v1) – nhãn chốt:** … /30 · 15 tin đầu: … /15 · 15 tin sau: … /15
**Model (prompt v2) – nhãn chốt, chỉ 15 tin sau:** … /15 (khá hơn / tệ hơn / như cũ)

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

(dán output `pd.crosstab` của script)

## Ba tin model gắn sai

| Mã tin | Nhãn chốt | Nhãn model | Vì sao sai (định nghĩa mơ hồ / thiếu ngữ cảnh / bị câu trong tin lái) |
|---|---|---|---|
| | | | |

Ca model đã lưỡng lự khi gắn (nhiều khả năng lệch): T00399 ("thế…" nhưng sang ý khác: tu_hoi hay hoi_sau?), T01544 (chép nguyên câu gợi ý slide: tu_hoi hay bam_nut?), T00866 ("vẫn là system": dap_ngan hay neu_y_rieng?), T00186 (tin tiêm lệnh – model **không** làm theo, gắn ngoai_bai).

## Phân bố nhãn trên mẫu 300 tin (nhãn model, prompt v1)

| Nhãn A | % | | Nhãn B | % |
|---|---|---|---|---|
| bam_nut | 30,3 | | khai_niem | 44,3 |
| tu_hoi | 25,0 | | thao_luan_ban_AI | 14,3 |
| ngoai_bai | 13,0 | | xa_giao_khac | 11,0 |
| hoi_sau | 11,3 | | ung_dung_vi_du | 8,3 |
| dap_ngan | 8,0 | | lam_bai | 8,3 |
| coc_loc | 7,3 | | dinh_huong_noi_dung | 7,3 |
| neu_y_rieng | 5,0 | | ve_he_thong_AI | 6,3 |

- `bam_nut` theo model (30,3%) **cao hơn** luật chuỗi ở Chặng 2 (25,7%) vì model bắt thêm các câu **chép nguyên câu gợi ý slide** (luật 10) mà luật chuỗi bỏ sót.
- Thẻ "dùng trợ giảng AI" trên dashboard **không tính** `bam_nut`; `coc_loc` (7,3%) vẫn bị tính – ghi rõ trên thẻ.
- Giả thuyết kiểm được: **H2** (đa số dùng AI là bị động) – đúng: chỉ 16,3% là `hoi_sau` + `neu_y_rieng`.

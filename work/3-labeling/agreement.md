# Độ khớp (Chặng 3)

Kết quả hiện tại từ `python work/analysis/labels.py` trên phiếu của nhóm.

```text
nhan_nguoi_1 /nhan_nguoi_2: có đủ hai nhãn ở 0/30 dòng, chưa chấm.
nhan_nguoi_1 / nhan_nguoi_3: có đủ hai nhãn ở 0/30 dòng, chưa chấm.
nhan_nguoi_2 / nhan_nguoi_3: có đủ hai nhãn ở 0/30 dòng, chưa chấm.
Nhãn chốt: 0/30. Chưa tính độ khớp model.
```

**Model (prompt v1) – nhãn chốt:** … /30 · 15 tin đầu: … /15 · 15 tin sau: … /15
**Model (prompt v2) – nhãn chốt, chỉ 15 tin sau:** … /15 (khá hơn / tệ hơn / như cũ)

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

(dán output `pd.crosstab` của script)

## Ba tin model gắn sai

| Mã tin | Nhãn chốt | Nhãn model | Vì sao sai (định nghĩa mơ hồ / thiếu ngữ cảnh / bị câu trong tin lái) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên mẫu 300 tin (nhãn model, prompt v1)

| Nhãn A | % | | Nhãn B | % |
|---|---|---|---|---|
| bam_nut | 30,3 | | khai_niem | 44,0 |
| tu_hoi | 24,7 | | thao_luan_ban_AI | 14,7 |
| ngoai_bai | 13,0 | | xa_giao_khac | 9,7 |
| hoi_sau | 11,3 | | ung_dung_vi_du | 8,3 |
| dap_ngan | 8,3 | | lam_bai | 8,3 |
| coc_loc | 7,3 | | dinh_huong_noi_dung | 7,3 |
| neu_y_rieng | 5,0 | | ve_he_thong_AI | 6,3 |
| | | | lien_he_lop | 1,3 |

Tỷ lệ B đã tính lại sau lượt soát nhãn liên hệ lớp. Với bộ A, 91/300 tin là `bam_nut` và 49/300 tin là `hoi_sau` hoặc `neu_y_rieng`. Hai nhóm sau đo độ sâu của tin; các tin còn lại vẫn có thể chứa câu hỏi học tập tự viết. Mẫu 300 lấy từ toàn kỳ, còn dashboard chỉ tính từ 06/10.

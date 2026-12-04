"""Ghi labels.csv (300 tin) + model30.csv; nếu hand-labels.csv đã có nhan_chot thì tính độ khớp. Chạy từ gốc repo."""
import pandas as pd
A = dict(cl="coc_loc", nb="ngoai_bai", bn="bam_nut", dn="dap_ngan", th="tu_hoi", hs="hoi_sau", ny="neu_y_rieng")
B = dict(kn="khai_niem", ud="ung_dung_vi_du", lb="lam_bai", th="dinh_huong_noi_dung", tl="thao_luan_ban_AI", ht="ve_he_thong_AI", xg="xa_giao_khac")
def load(p):
    rows = [x.split() for x in open(p, encoding="utf-8").read().strip().split(",")]
    return pd.DataFrame([(i, A[a], B[b]) for i, a, b in rows], columns=["ma_tin", "nhan_A", "nhan_B"])
d = "work/analysis/"; out = "work/3-labeling/"
lab = load(d + "model_labels_raw.txt"); lab.to_csv(out + "labels.csv", index=False)
m30 = load(d + "model30_raw.txt"); m30.to_csv(d + "model30.csv", index=False)
print(lab.nhan_A.value_counts(normalize=True).round(3).to_string()); print(lab.nhan_B.value_counts(normalize=True).round(3).to_string())
h = pd.read_csv("data/hand_label_sheet.csv")
if h.nhan_chot.notna().sum() == 30:
    x = h.merge(m30, on="ma_tin")
    print("nguoi1-nguoi2:", (h.nhan_nguoi_1 == h.nhan_nguoi_2).sum(), "/30")
    print("model-chot:", (x.nhan_chot == x.nhan_A).sum(), "/30; nua dau", (x.nhan_chot == x.nhan_A)[:15].sum(), "/15; nua sau", (x.nhan_chot == x.nhan_A)[15:].sum(), "/15")
    print(pd.crosstab(x.nhan_chot, x.nhan_A))
    print(x[x.nhan_chot != x.nhan_A][["ma_tin", "nhan_chot", "nhan_A"]].to_string())
else:
    print("Chưa có đủ nhan_chot trên phiếu tay → chưa tính độ khớp.")

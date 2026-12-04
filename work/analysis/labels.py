"""Ghi labels.csv (300 tin) + model30.csv và tính độ khớp từ work/3-labeling/hand-labels.csv (không ghi đè rỗng khi data/hand_label_sheet.csv ở nguyên mẫu).
Chạy từ gốc repo: python work/analysis/labels.py"""
from itertools import combinations
from pathlib import Path

import pandas as pd

A = dict(cl="coc_loc", nb="ngoai_bai", bn="bam_nut", dn="dap_ngan", th="tu_hoi", hs="hoi_sau", ny="neu_y_rieng")
B = dict(kn="khai_niem", ud="ung_dung_vi_du", lb="lam_bai", th="dinh_huong_noi_dung", tl="thao_luan_ban_AI", ht="ve_he_thong_AI", xg="xa_giao_khac")

def load(p):
    rows = [x.split() for x in open(p, encoding="utf-8").read().strip().split(",")]
    result = pd.DataFrame([(i, A[a], B[b]) for i, a, b in rows], columns=["ma_tin", "nhan_A", "nhan_B"])
    classroom = {"T00025", "T00247", "T00251", "T01334", "T00421"}
    result.loc[result.ma_tin.isin(classroom), "nhan_B"] = "lien_he_lop"
    return result

d = "work/analysis/"
out = "work/3-labeling/"
lab = load(d + "model_labels_raw.txt")
for old, new, label_a, label_b in [
    ("T00318", "T00319", "dap_ngan", "thao_luan_ban_AI"),
    ("T00017", "T00016", "coc_loc", "xa_giao_khac"),
]:
    lab.loc[lab.ma_tin == old, ["ma_tin", "nhan_A", "nhan_B"]] = [new, label_a, label_b]
lab.to_csv(out + "labels.csv", index=False)

m30 = load(d + "model30_raw.txt")
m30.to_csv(d + "model30.csv", index=False)
print(lab.nhan_A.value_counts(normalize=True).round(3).to_string())
print(lab.nhan_B.value_counts(normalize=True).round(3).to_string())

# Đọc từ work/3-labeling/hand-labels.csv nếu đã có nhãn (tránh ghi đè rỗng từ bản nguyên mẫu data/hand_label_sheet.csv)
h_out = Path(out + "hand-labels.csv")
h_src = pd.read_csv(h_out, keep_default_na=False) if h_out.exists() else pd.read_csv("data/hand_label_sheet.csv", keep_default_na=False)
h = h_src.sort_values("stt")
raters = [name for name in h.columns if name.startswith("nhan_nguoi_")]
if h.stt.tolist() != list(range(1, 31)) or h.ma_tin.duplicated().any() or set(h.ma_tin) != set(m30.ma_tin):
    raise ValueError("Kiểm lại STT và mã tin trên phiếu 30 tin.")
for col in [*raters, "nhan_chot"]:
    if not h[col].isin(["", *A.values()]).all():
        raise ValueError(f"Nhãn ngoài bộ A trong {col}")

for left, right in combinations(raters, 2):
    complete = h[left].ne("") & h[right].ne("")
    if complete.all():
        print(f"{left} / {right}: {h[left].eq(h[right]).sum()} /30")
    else:
        print(f"{left} / {right}: có đủ hai nhãn ở {complete.sum()}/30 dòng, chưa chấm.")

if h.nhan_chot.ne("").all():
    x = h.merge(m30, on="ma_tin", validate="one_to_one").sort_values("stt")
    matched = x.nhan_chot.eq(x.nhan_A)
    print(f"Model v1: {matched.sum()}/30; 15 đầu: {matched.iloc[:15].sum()}/15; 15 sau: {matched.iloc[15:].sum()}/15")
    print(pd.crosstab(x.nhan_chot, x.nhan_A))
    print(x.loc[~matched, ["ma_tin", "nhan_chot", "nhan_A"]].to_string(index=False))

    v2_path = Path(d + "model30_v2.csv")
    if v2_path.exists():
        m30_v2 = pd.read_csv(v2_path)
        x2 = h.iloc[15:].merge(m30_v2, on=["stt", "ma_tin"], validate="one_to_one").sort_values("stt")
        m2 = x2.nhan_chot.eq(x2.nhan_A_v2)
        print(f"Model v2 (15 sau): {m2.sum()}/15 ({m2.mean()*100:.1f}%)")
        if (~m2).any():
            print(x2.loc[~m2, ["ma_tin", "nhan_chot", "nhan_A_v2"]].to_string(index=False))
else:
    print(f"Nhãn chốt: {h.nhan_chot.ne('').sum()}/30. Chưa tính độ khớp model.")

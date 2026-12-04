"""Chặng 2 + 4: tính metric, 5 ngã rẽ, dashboard. Chạy từ gốc repo: python work/analysis/metrics.py
Chỉ in số tổng hợp, không in chữ người học."""
import json, random
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = "data/"
L = pd.read_csv(D + "01_learners.csv")
S = pd.read_csv(D + "02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
VID = pd.read_csv(D + "03_videos.csv")
V = pd.read_csv(D + "04_video_events.csv", parse_dates=["thoi_diem_vn"])
C = pd.read_csv(D + "05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
E = pd.read_csv(D + "07_notebook_entries.csv")
N = pd.read_csv(D + "08_notebook_events.csv", parse_dates=["thoi_diem_vn"])
R = {}

# ---------- N1 lọc tài khoản ----------
DROP_MAIN = {"dev", "labcoach-k3", "(không ghi)"}   # dev + coach + lô 47 tk tạo 15/09 (không phải ngày nhập lớp)
DROP_ALT = {"dev"}
keep_main = set(L[~L.nhom_lop.isin(DROP_MAIN)].ma_hv)
keep_alt = set(L[~L.nhom_lop.isin(DROP_ALT)].ma_hv)

# ---------- tin tự viết vs bấm nút ----------
BTN = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
C["bam_nut"] = BTN.str.startswith("giải thích giúp mình đoạn này trong bài giảng") | BTN.str.startswith("vì sao mình chọn sai câu này")

# ---------- N2 ai là người hoạt động ----------
W0, W1 = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-12-01")  # khoảng mọi file 02/04/05/06 đều đang ghi
def traces(t0=None):
    parts = [S[["ma_hv", "thoi_diem_vn"]], V[["ma_hv", "thoi_diem_vn"]], C[["ma_hv", "thoi_diem_vn"]], N[["ma_hv", "thoi_diem_vn"]]]
    T = pd.concat(parts)
    if t0 is not None:
        T = T[(T.thoi_diem_vn >= W0) & (T.thoi_diem_vn < W1)]
    return T
T_all, T_win = traces(), traces(True)
active_main = set(T_win.ma_hv) & keep_main
active_alt = set(T_all.ma_hv) & keep_main
R["N1"] = {"tk_tong": len(L), "giu_main": len(keep_main), "giu_alt": len(keep_alt),
           "active_win_main": len(active_main), "active_win_altfilter": len(set(T_win.ma_hv) & keep_alt),
           "msg_main": int(C.ma_hv.isin(keep_main).sum()), "msg_alt": int(C.ma_hv.isin(keep_alt).sum()),
           "tk_khong_dau_vet": len(keep_main - set(T_all.ma_hv))}
R["N2"] = {"active_window_07-10_30-11": len(active_main), "active_toan_bo_data": len(active_alt),
           "chi_co_chat_khong_session": len((set(C.ma_hv) - set(S.ma_hv)) & keep_main)}

# ---------- N3 xem hết ----------
dur = VID.set_index("video").do_dai_giay
def coverage(segs):
    iv = []
    for s in segs:
        for p in str(s).split(";"):
            if "-" in p:
                a, b = p.split("-")[:2]
                try: iv.append((float(a), float(b)))
                except ValueError: pass
    iv.sort(); tot = 0; cur = None; raw = sum(b - a for a, b in iv)
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    if cur: tot += cur[1] - cur[0]
    return tot, raw
Vk = V[V.ma_hv.isin(keep_main)]
fl = Vk[Vk.su_kien == "video_segments_flushed"].dropna(subset=["cac_doan_da_xem"])
pv = fl.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(list).reset_index()
pv[["uniq", "raw"]] = pv.cac_doan_da_xem.apply(lambda x: pd.Series(coverage(x)))
pv["dur"] = pv.video.map(dur)
pv = pv.dropna(subset=["dur"])
pv["pct"] = (pv.uniq / pv.dur).clip(upper=1)
pv["pct_raw"] = pv.raw / pv.dur
ended = set(map(tuple, Vk[Vk.su_kien == "video_ended"][["ma_hv", "video"]].values))
opened = Vk[Vk.su_kien == "video_opened"][["ma_hv", "video"]].drop_duplicates()
pairs = opened.merge(pv[["ma_hv", "video", "pct", "pct_raw"]], how="left").fillna({"pct": 0, "pct_raw": 0})
pairs = pairs[pairs.video.isin(dur.dropna().index)]
pairs["ended"] = [(a, b) in ended for a, b in zip(pairs.ma_hv, pairs.video)]
R["N3"] = {"cap_nguoi_video": len(pairs),
           "pct_xem_het_luat_doan>=90": round(100 * (pairs.pct >= .9).mean(), 1),
           "pct_xem_het_video_ended": round(100 * pairs.ended.mean(), 1),
           "pct_xem_het_cong_tho>=90 (tinh trung)": round(100 * (pairs.pct_raw >= .9).mean(), 1),
           "ended_nhung_doan<50%": int((pairs.ended & (pairs.pct < .5)).sum()),
           "luot_mo": int((Vk.su_kien == "video_opened").sum()),
           "nguoi_co_>=1_video_xem_het": int(pairs[pairs.pct >= .9].ma_hv.nunique())}
pairs["done"] = pairs.pct >= .9

# ---------- N4 người dùng Sổ ----------
LAUNCH = pd.Timestamp("2026-11-17")
act_post = set(T_win[T_win.thoi_diem_vn >= LAUNCH].ma_hv) & keep_main
nb_open = set(N[N.su_kien == "so_hieu_bai_opened"].ma_hv) & keep_main
nb_write = set(E.ma_hv) & keep_main
R["N4"] = {"mo_so": len(nb_open), "viet>=1": len(nb_write), "active_tu_17_11": len(act_post),
           "pct_viet/active_sau_17_11": round(100 * len(nb_write) / len(act_post), 1),
           "pct_mo/active_sau_17_11": round(100 * len(nb_open) / len(act_post), 1),
           "pct_viet/tong_tk": round(100 * len(nb_write) / len(keep_main), 1),
           "nho_nhan_xet>=2_lan": int((E[E.ma_hv.isin(keep_main)].so_lan_nho_nhan_xet >= 2).sum()),
           "so_y": int(E.ma_hv.isin(keep_main).sum())}

# ---------- N5 quay lại + retention tuần ----------
Tk = T_win[T_win.ma_hv.isin(keep_main)].copy()
Tk["day"] = Tk.thoi_diem_vn.dt.normalize(); Tk["week"] = Tk.thoi_diem_vn.dt.to_period("W-SUN")
days = Tk.groupby("ma_hv").day.nunique()
sess = S[(S.su_kien == "session_started") & S.ma_hv.isin(active_main)].groupby("ma_hv").size()
R["N5"] = {"pct_quay_lai_>=2_ngay": round(100 * (days >= 2).mean(), 1),
           "pct_quay_lai_>=2_phien": round(100 * (sess.reindex(list(active_main)).fillna(0) >= 2).mean(), 1),
           "trung_vi_ngay": float(days.median())}
# core action theo tuần: xem hết 1 video (đoạn >=90%) hoặc tin tự viết hoặc viết sổ
last_flush = fl.groupby(["ma_hv", "video"]).thoi_diem_vn.max().reset_index()
done_t = pairs[pairs.done].merge(last_flush)[["ma_hv", "thoi_diem_vn"]]
own_t = C[(~C.bam_nut) & C.ma_hv.isin(keep_main)][["ma_hv", "thoi_diem_vn"]]
nbw_t = N[(N.su_kien == "so_hieu_bai_reviewed") & N.ma_hv.isin(keep_main)][["ma_hv", "thoi_diem_vn"]]
CA = pd.concat([done_t, own_t, nbw_t]); CA = CA[(CA.thoi_diem_vn >= W0) & (CA.thoi_diem_vn < W1)]
CA["week"] = CA.thoi_diem_vn.dt.to_period("W-SUN")
first = done_t.groupby("ma_hv").thoi_diem_vn.min()  # activation = lần đầu xem hết 1 video
first = first[(first >= W0) & (first < W1)]
fw = first.dt.to_period("W-SUN")
wk = CA.groupby("ma_hv").week.apply(set)
lastw = pd.Timestamp("2026-11-30").to_period("W-SUN")
ret = {}
for k in (1, 2):
    elig = fw[fw + k <= lastw]
    ret[k] = (len(elig), int(sum((fw[u] + k) in wk.get(u, set()) for u in elig.index)))
R["retention"] = {f"tuan{k}": f"{b}/{a} = {round(100*b/a,1)}%" for k, (a, b) in ret.items()}
# activation: mốc bắt đầu = dấu vết đầu tiên trong cửa sổ; activation = xem hết 1 video trong 7 ngày
start = Tk.groupby("ma_hv").thoi_diem_vn.min()
act7 = sum(1 for u, t in start.items() if u in first.index and first[u] - t <= pd.Timedelta(days=7))
R["activation"] = f"{act7}/{len(start)} = {round(100*act7/len(start),1)}%"
nsw = CA.groupby("week").ma_hv.nunique()
R["north_star_weekly"] = {str(k): int(v) for k, v in nsw.items()}

# ---------- AI ----------
Ck = C[C.ma_hv.isin(keep_main)]
Cw = Ck[(Ck.thoi_diem_vn >= W0) & (Ck.thoi_diem_vn < W1)]
R["AI"] = {"tin": len(Ck), "pct_bam_nut": round(100 * Ck.bam_nut.mean(), 1),
           "nguoi_tu_viet>=1/active": f"{Cw[~Cw.bam_nut].ma_hv.nunique()}/{len(active_main)} = {round(100*Cw[~Cw.bam_nut].ma_hv.nunique()/len(active_main),1)}%",
           "nguoi_ke_ca_bam_nut/active": f"{Cw.ma_hv.nunique()}/{len(active_main)} = {round(100*Cw.ma_hv.nunique()/len(active_main),1)}%",
           "do_tre_trung_vi_s": round(Ck.do_tre_ms.median() / 1000, 1),
           "pct_tin_hoi_lai(lan>=2)": round(100 * (Ck.lan_hoi_thu_ve_cung_cau >= 2).sum() / Ck.lan_hoi_thu_ve_cung_cau.notna().sum(), 1)}
# hypothesis: người dùng AI tự viết có tỷ lệ xem hết cao hơn?
aiu = set(Cw[~Cw.bam_nut].ma_hv)
pp = pairs[pairs.ma_hv.isin(active_main)].groupby("ma_hv").done.mean()
R["H1_xem_het_TB"] = {"dung_AI": round(100 * pp[pp.index.isin(aiu)].mean(), 1), "khong_AI": round(100 * pp[~pp.index.isin(aiu)].mean(), 1)}

# ---------- Chặng 4: phân nhóm ----------
own_n = Cw[~Cw.bam_nut].groupby("ma_hv").size()
nbw = E[E.ma_hv.isin(keep_main)].groupby("ma_hv").size()
seg = pd.DataFrame(index=sorted(active_main))
seg["days"] = days.reindex(seg.index).fillna(0); seg["own"] = own_n.reindex(seg.index).fillna(0)
seg["nb"] = nbw.reindex(seg.index).fillna(0); seg["done_rate"] = pp.reindex(seg.index).fillna(0)
seg["n_done"] = pairs[pairs.done].groupby("ma_hv").size().reindex(seg.index).fillna(0)
seg["seg"] = "Học đều"
seg.loc[seg.days <= 2, "seg"] = "Ghé qua"
seg.loc[(seg.days >= 4) & ((seg.own >= 5) | (seg.nb >= 1)), "seg"] = "Học chủ động (pro)"
g = seg.groupby("seg").agg(nguoi=("days", "size"), ngay_TV=("days", "median"), xem_het_TB=("done_rate", "mean"),
                          video_xem_het_TV=("n_done", "median"), tin_tu_viet_TV=("own", "median"), pct_dung_so=("nb", lambda x: (x > 0).mean()))
g["pct"] = (100 * g.nguoi / g.nguoi.sum()).round(1); g["xem_het_TB"] = (100 * g.xem_het_TB).round(1); g["pct_dung_so"] = (100 * g.pct_dung_so).round(1)
R["segments"] = g.reset_index().to_dict("records")
pro = seg[seg.seg == "Học chủ động (pro)"]
cand = pro[(pro.own >= 8) & (pro.own <= 30)].index.tolist()
random.seed(20); R["pro4"] = sorted(random.sample(cand, 4))
R["pro4_nhom"] = L.set_index("ma_hv").loc[R["pro4"], "nhom_lop"].tolist()

# ---------- Dashboard ----------
fig = plt.figure(figsize=(16, 15))
fig.suptitle("Preclass · Dashboard (đã lọc dev, labcoach-k3, (không ghi); cửa sổ 07/10–30/11/2026)", fontsize=14, weight="bold")
cards = [
    ("Activation 7 ngày", R["activation"], "xem hết ≥90% 1 video trong 7 ngày từ dấu vết đầu / người có dấu vết"),
    ("Retention tuần 1", R["retention"]["tuan1"], "có core action tuần sau tuần activation / người activation"),
    ("Cặp người×video xem hết", f"{R['N3']['pct_xem_het_luat_doan>=90']}%", f"đoạn không trùng ≥90% / {R['N3']['cap_nguoi_video']} cặp đã mở (video_ended: {R['N3']['pct_xem_het_video_ended']}%)"),
    ("Dùng AI (tự viết)", R["AI"]["nguoi_tu_viet>=1/active"], "≥1 tin tự viết, bỏ tin bấm nút / người hoạt động"),
    ("Viết Sổ hiểu bài", f"{R['N4']['pct_viet/active_sau_17_11']}%", f"≥1 ý viết / {len(act_post)} người hoạt động từ 17/11"),
    ("Canh chừng: tin bấm nút", f"{R['AI']['pct_bam_nut']}%", f"tin AI do nút tự điền / {R['AI']['tin']} tin"),
]
for i, (t, v, d) in enumerate(cards):
    ax = fig.add_axes([0.02 + i * 0.163, 0.83, 0.155, 0.1]); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, transform=ax.transAxes))
    ax.text(.5, .78, t, ha="center", fontsize=10, weight="bold"); ax.text(.5, .45, v, ha="center", fontsize=13, color="#1f4e79")
    ax.text(.5, .12, d, ha="center", fontsize=6.5, wrap=True)
fig.text(0.02, 0.8, "A. Tổng quan", fontsize=12, weight="bold"); fig.text(0.02, 0.765, "B. Theo tính năng", fontsize=12, weight="bold")
ax = fig.add_axes([0.05, 0.47, 0.27, 0.27])
xs = [i / 20 for i in range(21)]; ax.plot([x * 100 for x in xs], [(pairs.pct >= x).sum() for x in xs], marker="o")
ax.set_title("Video: số cặp người×video đã xem ≥ x% (đoạn không trùng)"); ax.set_xlabel("% độ dài video"); ax.set_ylabel("số cặp")
ax = fig.add_axes([0.38, 0.47, 0.27, 0.27])
cc = Cw.dropna(subset=["vi_tri_trong_video_giay"])
ax.scatter(cc.vi_tri_trong_video_giay, cc.ngay_hoc, s=6, c=cc.bam_nut.map({True: "#d62728", False: "#1f77b4"}), alpha=.5)
ax.set_title("Trợ giảng AI: tin theo vị trí trong video (đỏ = bấm nút)"); ax.set_xlabel("giây trong video"); ax.set_ylabel("ngày học")
ax = fig.add_axes([0.71, 0.47, 0.27, 0.27])
Nk = N[N.ma_hv.isin(keep_main)].copy(); Nk["d"] = Nk.thoi_diem_vn.dt.date
op = Nk[Nk.su_kien == "so_hieu_bai_opened"].groupby("d").ma_hv.nunique()
rv = Nk[Nk.su_kien == "so_hieu_bai_reviewed"].groupby("d").ma_hv.nunique()
rv2 = Nk[(Nk.su_kien == "so_hieu_bai_reviewed") & (Nk.lan_nho_nhan_xet >= 2)].groupby("d").ma_hv.nunique()
for s_, lb in ((op, "mở sổ"), (rv, "viết + nhờ nhận xét"), (rv2, "viết lại sau nhận xét")):
    ax.plot([str(x)[5:] for x in s_.index], s_.values, marker="o", label=lb)
ax.legend(fontsize=7); ax.tick_params(axis="x", rotation=60, labelsize=7); ax.set_title("Sổ hiểu bài từ 17/11: số người/ngày")
fig.text(0.02, 0.4, "C. Phân nhóm người dùng (người hoạt động)", fontsize=12, weight="bold")
ax = fig.add_axes([0.05, 0.05, 0.4, 0.3])
ax.bar(g.index, g.nguoi, color=["#999", "#2ca02c", "#1f77b4"]); ax.set_title("Số người mỗi nhóm")
for i, (n, p) in enumerate(zip(g.nguoi, g.pct)): ax.text(i, n, f"{n} ({p}%)", ha="center", va="bottom")
ax = fig.add_axes([0.55, 0.05, 0.42, 0.3]); ax.axis("off")
tb = g[["nguoi", "ngay_TV", "xem_het_TB", "video_xem_het_TV", "tin_tu_viet_TV", "pct_dung_so"]]
t = ax.table(cellText=tb.values, rowLabels=tb.index, colLabels=["người", "ngày TV", "% cặp xem hết TB", "video xem hết TV", "tin tự viết TV", "% dùng sổ"], loc="center")
t.scale(1, 2); ax.set_title("So ba tính năng giữa các nhóm")
fig.savefig("work/dashboard/dashboard.png", dpi=110)
json.dump(R, open("work/analysis/results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(R, ensure_ascii=False, indent=1, default=str))

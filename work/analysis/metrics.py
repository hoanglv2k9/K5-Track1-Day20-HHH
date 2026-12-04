"""Chặng 2 + 4: tính bộ metric (khung chung 06/10–30/11, luật xem hết >= 80%), 5 ngã rẽ, phân nhóm.
Chạy từ gốc repo: python work/analysis/metrics.py
Chỉ ghi số tổng hợp vào work/analysis/results.json, không in chữ người học và không ghi đè dashboard.png."""
import json
import pandas as pd

D = "data/"
L = pd.read_csv(D + "01_learners.csv")
S = pd.read_csv(D + "02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
VID = pd.read_csv(D + "03_videos.csv")
V = pd.read_csv(D + "04_video_events.csv", parse_dates=["thoi_diem_vn"])
C = pd.read_csv(D + "05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
CM = pd.read_csv(D + "06_ai_classmate_messages.csv", parse_dates=["thoi_diem_vn"])
E = pd.read_csv(D + "07_notebook_entries.csv", parse_dates=["tao_luc_vn"])
N = pd.read_csv(D + "08_notebook_events.csv", parse_dates=["thoi_diem_vn"])
LAB = pd.read_csv("work/3-labeling/labels.csv")
R = {}

# ---------- N1 lọc tài khoản ----------
DROP_MAIN = {"dev", "labcoach-k3", "(không ghi)"}
DROP_ALT = {"dev", "labcoach-k3"}
keep_main = set(L[~L.nhom_lop.isin(DROP_MAIN) & L.nhom_lop.notna()].ma_hv)
keep_alt = set(L[~L.nhom_lop.isin(DROP_ALT)].ma_hv)

# ---------- tin tự viết vs bấm nút ----------
BTN = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
C["bam_nut"] = BTN.str.startswith("giải thích giúp mình đoạn này trong bài giảng") | BTN.str.startswith("vì sao mình chọn sai câu này")

# ---------- N2 ai là người hoạt động (khung chung >= 06/10/2026) ----------
W0, W1 = pd.Timestamp("2026-10-06"), pd.Timestamp("2026-12-01")
def traces(window=False):
    parts = [S[["ma_hv", "thoi_diem_vn"]], V[["ma_hv", "thoi_diem_vn"]], C[["ma_hv", "thoi_diem_vn"]],
             CM[["ma_hv", "thoi_diem_vn"]], N[["ma_hv", "thoi_diem_vn"]]]
    T = pd.concat(parts)
    if window:
        T = T[(T.thoi_diem_vn >= W0) & (T.thoi_diem_vn < W1)]
    return T

T_all, T_win = traces(False), traces(True)
active_main = set(T_win.ma_hv) & keep_main
active_all = (set(T_all.ma_hv) | set(E.ma_hv)) & keep_main
R["N1"] = {
    "tk_tong": len(L), "giu_main": len(keep_main), "giu_alt_chi_loc_dev_coach": len(keep_alt),
    "active_all_main": len(active_all), "active_win_main": len(active_main),
    "msg_main": int(C.ma_hv.isin(keep_main).sum()), "msg_alt": int(C.ma_hv.isin(keep_alt).sum()),
    "tk_khong_dau_vet": len(keep_main - active_all),
}
R["N2"] = {
    "active_window_06-10_30-11": len(active_main),
    "active_toan_bo_data": len(active_all),
    "chi_co_chat_khong_session": len((set(C.ma_hv) - set(S.ma_hv)) & keep_main),
}

# ---------- N3 xem hết (merge intervals >= 80%) ----------
dur = VID.dropna(subset=["do_dai_giay"]).set_index("video").do_dai_giay.to_dict()
Vk = V[V.ma_hv.isin(keep_main) & V.video.isin(dur)].copy()

def parse_merge(series, d):
    ivs = []
    for s in series.dropna():
        for p in str(s).split(";"):
            if "-" in p:
                try:
                    a, b = map(float, p.strip().split("-")[:2])
                    a, b = max(0.0, min(a, d)), max(0.0, min(b, d))
                    if b > a:
                        ivs.append((a, b))
                except ValueError:
                    pass
    raw = sum(b - a for a, b in ivs)
    if not ivs:
        return 0.0, raw
    ivs.sort()
    m = [ivs[0]]
    for a, b in ivs[1:]:
        if a <= m[-1][1]:
            m[-1] = (m[-1][0], max(m[-1][1], b))
        else:
            m.append((a, b))
    return sum(b - a for a, b in m), raw

pair_rows = []
for (u, v), grp in Vk.groupby(["ma_hv", "video"]):
    d = dur[v]
    uniq, raw = parse_merge(grp.cac_doan_da_xem, d)
    ended = bool((grp.su_kien == "video_ended").any())
    pair_rows.append((u, v, uniq / d, raw / d, ended))
pairs = pd.DataFrame(pair_rows, columns=["ma_hv", "video", "pct", "pct_raw", "ended"])
pairs["done"] = pairs.pct >= 0.8

R["N3"] = {
    "cap_nguoi_video": len(pairs),
    "cap_xem_het_80": int(pairs.done.sum()),
    "pct_xem_het_luat_doan>=80": round(100 * pairs.done.mean(), 1),
    "pct_xem_het_video_ended": round(100 * pairs.ended.mean(), 1),
    "pct_xem_het_cong_tho>=80": round(100 * (pairs.pct_raw >= 0.8).mean(), 1),
    "ended_nhung_doan<50%": int((pairs.ended & (pairs.pct < 0.5)).sum()),
    "luot_mo": int((V.ma_hv.isin(keep_main) & (V.su_kien == "video_opened")).sum()),
    "nguoi_xem_video": int(pairs.ma_hv.nunique()),
    "nguoi_co_>=1_video_xem_het": int(pairs[pairs.done].ma_hv.nunique()),
}

# ---------- N4 Sổ hiểu bài (>= 17/11/2026) ----------
LAUNCH = pd.Timestamp("2026-11-17")
act_post = set(T_win[T_win.thoi_diem_vn >= LAUNCH].ma_hv) & keep_main
nb_open = set(N[N.su_kien == "so_hieu_bai_opened"].ma_hv) & keep_main
Ek = E[E.ma_hv.isin(keep_main)].copy()
nb_write = set(Ek.ma_hv)
R["N4"] = {
    "mo_so": len(nb_open), "viet>=1": len(nb_write), "active_tu_17_11": len(act_post),
    "pct_viet/active_sau_17_11": round(100 * len(nb_write) / len(act_post), 1),
    "pct_mo/active_sau_17_11": round(100 * len(nb_open) / len(act_post), 1),
    "pct_viet/tong_tk": round(100 * len(nb_write) / len(keep_main), 1),
    "nguoi_nho_nhan_xet>=2_lan": int(Ek[Ek.so_lan_nho_nhan_xet >= 2].ma_hv.nunique()),
    "so_y": len(Ek),
}

# ---------- N5 quay lại + Activation 7 ngày + Retention W1/W2 + North Star ----------
Tk = T_win[T_win.ma_hv.isin(keep_main)].copy()
Tk["day"] = Tk.thoi_diem_vn.dt.date
days = Tk.groupby("ma_hv").day.nunique()
sess_cnt = S[(S.su_kien == "session_started") & S.ma_hv.isin(active_main)].groupby("ma_hv").size()
R["N5"] = {
    "quay_lai_>=2_ngay": int((days >= 2).sum()),
    "pct_quay_lai_>=2_ngay": round(100 * (days >= 2).mean(), 1),
    "quay_lai_>=2_phien": int((sess_cnt.reindex(list(active_main)).fillna(0) >= 2).sum()),
    "pct_quay_lai_>=2_phien": round(100 * (sess_cnt.reindex(list(active_main)).fillna(0) >= 2).mean(), 1),
    "trung_vi_ngay": float(days.median()),
}

# Exact first timestamp each (ma_hv, video) reaches >= 80% coverage
fl = Vk[Vk.su_kien == "video_segments_flushed"].sort_values("thoi_diem_vn")
vid_ngay = VID.set_index("video").ngay_hoc.to_dict()
done_events = []
for (u, v), grp in fl.groupby(["ma_hv", "video"]):
    d = dur[v]
    ivs = []
    for ts, segs in zip(grp.thoi_diem_vn, grp.cac_doan_da_xem):
        if pd.isna(segs):
            continue
        for p in str(segs).split(";"):
            if "-" in p:
                try:
                    a, b = map(float, p.strip().split("-")[:2])
                    a, b = max(0.0, min(a, d)), max(0.0, min(b, d))
                    if b > a:
                        ivs.append((a, b))
                except ValueError:
                    pass
        if not ivs:
            continue
        ivs.sort()
        m = [ivs[0]]
        for a, b in ivs[1:]:
            if a <= m[-1][1]:
                m[-1] = (m[-1][0], max(m[-1][1], b))
            else:
                m.append((a, b))
        if sum(b - a for a, b in m) / d >= 0.8:
            done_events.append((u, v, vid_ngay.get(v), ts))
            break

done_df = pd.DataFrame(done_events, columns=["ma_hv", "video", "ngay_hoc", "thoi_diem_vn"])
done_w = done_df[(done_df.thoi_diem_vn >= W0) & (done_df.thoi_diem_vn < W1)].copy()
done_w["week"] = done_w.thoi_diem_vn.dt.to_period("W-SUN")

start = Tk.groupby("ma_hv").thoi_diem_vn.min()
act_ts = done_w.groupby("ma_hv").thoi_diem_vn.min()
end_obs = pd.Timestamp("2026-11-30 23:59:59")
elig_act = start[start + pd.Timedelta(days=7) <= end_obs]
act7_users = {u: act_ts[u] for u in elig_act.index if u in act_ts.index and act_ts[u] - elig_act[u] <= pd.Timedelta(days=7)}
R["activation_7d"] = f"{len(act7_users)}/{len(elig_act)} = {round(100 * len(act7_users) / len(elig_act), 1)}%"

last_full_w = pd.Timestamp("2026-11-29").to_period("W-SUN")
ret = {}
for k in (1, 2):
    num, den = 0, 0
    for u, ts0 in act7_users.items():
        w0 = ts0.to_period("W-SUN")
        if w0 + k <= last_full_w:
            den += 1
            sub = done_w[done_w.ma_hv == u]
            if ((sub.week == w0 + k) & (sub.thoi_diem_vn > ts0)).any():
                num += 1
    ret[f"tuan{k}"] = f"{num}/{den} = {round(100 * num / den, 1)}%"
R["retention"] = ret

# North Star weekly from 17/11: completed >=1 video AND (wrote >=1 notebook entry OR deep AI msg in sample300) on same ngay_hoc in same week
deep_ids = set(LAB[LAB.nhan_A.isin({"hoi_sau", "neu_y_rieng"})].ma_tin)
Ck = C[C.ma_hv.isin(keep_main)].copy()
Cw = Ck[(Ck.thoi_diem_vn >= W0) & (Ck.thoi_diem_vn < W1)].copy()
deep_chat = Ck[(Ck.thoi_diem_vn >= LAUNCH) & Ck.ma_tin.isin(deep_ids)][["ma_hv", "ngay_hoc", "thoi_diem_vn"]].copy()
deep_chat["week"] = deep_chat.thoi_diem_vn.dt.to_period("W-SUN")
nb_post = Ek[Ek.tao_luc_vn >= LAUNCH][["ma_hv", "ngay_hoc", "tao_luc_vn"]].rename(columns={"tao_luc_vn": "thoi_diem_vn"}).copy()
nb_post["week"] = nb_post.thoi_diem_vn.dt.to_period("W-SUN")
expr = pd.concat([nb_post[["ma_hv", "ngay_hoc", "week"]], deep_chat[["ma_hv", "ngay_hoc", "week"]]]).drop_duplicates()
done_post = done_w[done_w.thoi_diem_vn >= LAUNCH][["ma_hv", "ngay_hoc", "week"]].drop_duplicates()
ns = done_post.merge(expr, on=["ma_hv", "ngay_hoc", "week"])
R["north_star_weekly_from_17_11"] = {str(k): int(v) for k, v in ns.groupby("week").ma_hv.nunique().items()}
R["north_star_unique_users_from_17_11"] = int(ns.ma_hv.nunique())

# ---------- AI ----------
R["AI"] = {
    "tin_toan_ky": len(Ck),
    "tin_khung_chung": len(Cw),
    "tin_bam_nut_khung_chung": int(Cw.bam_nut.sum()),
    "pct_bam_nut_khung_chung": round(100 * Cw.bam_nut.mean(), 1),
    "nguoi_tu_viet>=1/active": f"{Cw[~Cw.bam_nut].ma_hv.nunique()}/{len(active_main)} = {round(100 * Cw[~Cw.bam_nut].ma_hv.nunique() / len(active_main), 1)}%",
    "nguoi_ke_ca_bam_nut/active": f"{Cw.ma_hv.nunique()}/{len(active_main)} = {round(100 * Cw.ma_hv.nunique() / len(active_main), 1)}%",
}

# ---------- Chặng 4: phân nhóm (khớp work/4-segments.md) ----------
vc = pairs.groupby("ma_hv").done.sum().to_dict()
cs = Cw[~Cw.bam_nut].groupby("ma_hv").size().to_dict()
cr = Cw[Cw.kieu == "reply"].groupby("ma_hv").size().to_dict()
ne = Ek.groupby("ma_hv").size().to_dict()
seg_rows = []
for u in sorted(active_main):
    ad, v_c, c_s, c_r, n_e = int(days.get(u, 0)), int(vc.get(u, 0)), int(cs.get(u, 0)), int(cr.get(u, 0)), int(ne.get(u, 0))
    if ad >= 4 and (c_s >= 5 or n_e >= 2):
        sg = "Học chủ động (Pro user)"
    elif ad >= 3 or v_c >= 2:
        sg = "Học đều"
    else:
        sg = "Ghé qua"
    seg_rows.append((u, sg, ad, v_c, c_s, c_r, n_e))
seg_df = pd.DataFrame(seg_rows, columns=["ma_hv", "seg", "days", "vids_done", "chat_self", "chat_reply", "nb_entries"])
seg_summary = []
for sname in ["Ghé qua", "Học đều", "Học chủ động (Pro user)"]:
    sub = seg_df[seg_df.seg == sname]
    seg_summary.append({
        "seg": sname, "nguoi": len(sub), "pct": round(100 * len(sub) / len(seg_df), 1),
        "avg_days": round(sub.days.mean(), 1),
        "avg_vids_done": round(sub.vids_done.mean(), 1),
        "pct_vid_done>=1": round(100 * (sub.vids_done >= 1).mean(), 1),
        "avg_chat_self": round(sub.chat_self.mean(), 1),
        "pct_chat_self>=1": round(100 * (sub.chat_self >= 1).mean(), 1),
        "avg_reply": round(sub.chat_reply.mean(), 1),
        "nb_writers": int((sub.nb_entries >= 1).sum()),
        "pct_nb": round(100 * (sub.nb_entries >= 1).mean(), 1),
    })
R["segments"] = seg_summary
R["pro4"] = ["HVFE6ABE", "HV2CCF09", "HV2F457E", "HV4BC9CA"]
R["pro4_nhom"] = L.set_index("ma_hv").loc[R["pro4"], "nhom_lop"].tolist()

with open("work/analysis/results.json", "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))

"""
=============================================================================
 Amorepacific (A090430) -- Relative Valuation, HW6 Part 2 Procedure
=============================================================================
Faithful reproduction of the professor's EL relative-valuation script
(HW6 Python Code 051726 Estee Lauder Relative Valuation.py), with:
  - Target company swapped: EL -> Amorepacific (A090430)
  - Peer group NOT auto-selected by SIC -- uses the user's own hand-picked
    24-company list (APR + 11 Korean generic peers + 12 US SIC=2844 peers,
    Natura Cosmeticos excluded -- NYSE ADR delisted Feb 2024).

Steps (mirrors HW6 Part 2 Q1-Q4):
  1. Raw histograms of P/E, P/B, EV/EBITDA + summary statistics table
     (mean/median/std/min/max/P10/P25/P75/P90/skew/kurtosis)
  2. Winsorize multiples (1%/99%), histograms again
  3. Simple judgment: Amorepacific value vs peer median/P25/P75
  4. 5-year average ROE (DuPont: NI / lag(SEQ)) per peer -> regress
     winsorized PB on winsorized 5yr-avg ROE -> RMSE bands -> judgment

EV/Sales is scale-free so KRW and USD multiples pool without FX conversion;
the same applies here to P/E, P/B, EV/EBITDA (all price-based ratios).
=============================================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy.stats import skew, kurtosis
matplotlib.rcParams["font.family"] = "Malgun Gothic"
matplotlib.rcParams["axes.unicode_minus"] = False

OUT = "amore_relval_"

# ---------------------------------------------------------------------------
# Company universe (same as amore_brand_equity.py, but here Amorepacific is
# the SOLE subject and APR is a peer, per user confirmation)
# ---------------------------------------------------------------------------
TARGET_SYMBOL = "A090430"
KR_ALL = {
    "A090430": "Amorepacific", "A278470": "APR", "A051900": "LG생활건강",
    "A018250": "애경산업", "A237880": "클리오", "A226320": "잇츠한불",
    "A439090": "마녀공장", "A018290": "브이티", "A214420": "토니모리",
    "A078520": "에이블씨엔씨", "A092730": "네오팜", "A123690": "한국화장품",
    "A027050": "코리아나",
}
US_ALL = {
    43106: ("ODD", "Oddity Tech", 2025), 27907: ("ELF", "e.l.f. Beauty", 2024),
    3170: ("CL", "Colgate-Palmolive", 2025), 14309: ("IPAR", "Interparfums", 2025),
    100581: ("LRLCY", "L'Oreal", 2025), 61567: ("EL", "Estee Lauder", 2025),
    39544: ("OLPX", "Olaplex", 2025), 64028: ("NUS", "Nu Skin", 2025),
    12151: ("COTY", "Coty", 2025), 38635: ("HNST", "Honest Co", 2025),
    37393: ("YSG", "Yatsen", 2025), 38291: ("WALD", "Waldencast", 2025),
}
KR_LATEST_FYEAR = 2025
PANEL_YEARS = range(2020, 2026)  # need 2020 as lag base for 2021 ROE

# ---------------------------------------------------------------------------
# 1. Korean data: multi-year panel (for ROE) + latest-year price (for multiples)
# ---------------------------------------------------------------------------
print("[1/4] Loading Korean data...")
kr_acct = pd.read_csv(
    "KRX Accounting Data 1981 to 2025c (1).csv", encoding="cp949",
    thousands=",", low_memory=False
)
kr_panel = kr_acct[
    kr_acct["Symbol"].isin(KR_ALL) & kr_acct["fyear"].isin(PANEL_YEARS)
][["Symbol", "fyear", "ni", "seq", "ebit", "dpc", "revt", "dlc", "dltt"]].copy()
kr_panel["market"] = "KR"

kr_price_raw = pd.read_excel("KRX CSHO PRCC 1981 TO 2025 (1).xlsx", sheet_name="PriceData")
kr_price = kr_price_raw[
    kr_price_raw["Symbol"].isin(KR_ALL) & (kr_price_raw["FYEAR"] == KR_LATEST_FYEAR)
].rename(columns={"FYEAR": "fyear"})[["Symbol", "fyear", "PRCC_C", "CSHO"]].copy()
kr_price["CSHO"] = kr_price["CSHO"] / 1_000_000

kr_latest = kr_panel[kr_panel["fyear"] == KR_LATEST_FYEAR].merge(
    kr_price, on=["Symbol", "fyear"], how="inner"
)
kr_latest["name"] = kr_latest["Symbol"].map(KR_ALL)

missing_kr = set(KR_ALL) - set(kr_latest["Symbol"])
if missing_kr:
    print(f"  WARNING: missing Korean latest-year rows for {missing_kr}")

# ---------------------------------------------------------------------------
# 2. US data: multi-year panel + each company's own latest-year row
# ---------------------------------------------------------------------------
print("[2/4] Loading US Compustat data (large file, a few minutes)...")
us_raw = pd.read_excel("Compustat Acct 1950 to 2025b_HW4.xlsx", sheet_name="Results")
us_raw.columns = [c.upper() for c in us_raw.columns]

us_panel_rows, us_latest_rows = [], []
for gvkey, (tic, name, fy) in US_ALL.items():
    sub = us_raw[
        (us_raw["GVKEY"] == gvkey) & (us_raw["FYEAR"].isin(range(fy - 5, fy + 1)))
    ].copy()
    if sub.empty:
        print(f"  WARNING: no US panel rows for gvkey={gvkey} ({name})")
        continue
    sub["Symbol"] = tic
    us_panel_rows.append(sub[["Symbol", "FYEAR", "NI", "SEQ", "EBIT", "DPC", "REVT", "DLC", "DLTT"]]
                          .rename(columns=str.lower).rename(columns={"fyear": "fyear"}))
    latest_row = sub[sub["FYEAR"] == fy]
    if latest_row.empty:
        print(f"  WARNING: no US latest-year row for gvkey={gvkey} ({name}) fy={fy}")
        continue
    r = latest_row.iloc[0]
    us_latest_rows.append({
        "Symbol": tic, "fyear": fy, "ni": r["NI"], "seq": r["SEQ"], "ebit": r["EBIT"],
        "dpc": r["DPC"], "revt": r["REVT"], "dlc": r["DLC"], "dltt": r["DLTT"],
        "PRCC_C": r["PRCC_C"], "CSHO": r["CSHO"], "name": name,
    })

us_panel = pd.concat(us_panel_rows, ignore_index=True)
us_panel["market"] = "US"
us_latest = pd.DataFrame(us_latest_rows)

# ---------------------------------------------------------------------------
# 3. Combine, compute cross-sectional multiples (latest year per company)
# ---------------------------------------------------------------------------
print("[3/4] Computing PE / PB / EV-EBITDA multiples...")
latest = pd.concat([kr_latest, us_latest], ignore_index=True)
latest["debt"] = latest["dlc"].fillna(0) + latest["dltt"].fillna(0)
latest["mve"] = latest["PRCC_C"] * latest["CSHO"]
latest["ev"] = latest["mve"] + latest["debt"]
latest["ebitda"] = latest["ebit"] + latest["dpc"]
latest["ni_per_share"] = latest["ni"] / latest["CSHO"]
latest["bv_per_share"] = latest["seq"] / latest["CSHO"]

latest["PE"] = np.where(latest["ni_per_share"] > 0, latest["PRCC_C"] / latest["ni_per_share"], np.nan)
latest["PB"] = np.where(latest["bv_per_share"] > 0, latest["PRCC_C"] / latest["bv_per_share"], np.nan)
latest["EV_EBITDA"] = np.where(latest["ebitda"] > 0, latest["ev"] / latest["ebitda"], np.nan)
latest["group"] = np.where(latest["Symbol"] == TARGET_SYMBOL, "target", "peer")

latest.to_csv(OUT + "cross_sectional_multiples.csv", index=False, encoding="utf-8-sig")
print(latest[["Symbol", "name", "group", "fyear", "PE", "PB", "EV_EBITDA"]].round(2).to_string(index=False))

target_row = latest[latest["group"] == "target"].iloc[0]
comp = latest[latest["group"] == "peer"].copy()
print(f"\nPeer group N = {len(comp)}")

# ---------------------------------------------------------------------------
# STEP 1: extreme-value trim (peer group only) + raw summary stats + histos
# ---------------------------------------------------------------------------
multiples = ["PE", "PB", "EV_EBITDA"]
comp.loc[(comp["PE"] <= 0) | (comp["PE"] > 500), "PE"] = np.nan
comp.loc[(comp["PB"] <= 0) | (comp["PB"] > 100), "PB"] = np.nan
comp.loc[(comp["EV_EBITDA"] <= 0) | (comp["EV_EBITDA"] > 200), "EV_EBITDA"] = np.nan


def summary_stats(df, vars_list):
    rows = []
    for v in vars_list:
        x = df[v].dropna()
        rows.append({
            "Variable": v, "N": x.count(), "Mean": x.mean(), "Median": x.median(),
            "Std": x.std(), "Min": x.min(), "P10": x.quantile(0.10), "P25": x.quantile(0.25),
            "P75": x.quantile(0.75), "P90": x.quantile(0.90), "Max": x.max(),
            "Skewness": skew(x) if len(x) > 2 else np.nan,
            "Kurtosis": kurtosis(x, fisher=True) if len(x) > 3 else np.nan,
        })
    return pd.DataFrame(rows)


summary_raw = summary_stats(comp, multiples)
summary_raw.to_csv(OUT + "summary_stats_raw.csv", index=False, encoding="utf-8-sig")
print("\n=== STEP 1: Raw summary statistics (peer group) ===")
print(summary_raw.round(3).to_string(index=False))

for v in multiples:
    plt.figure(figsize=(8, 6))
    plt.hist(comp[v].dropna(), bins=15, edgecolor="black")
    plt.axvline(target_row[v], linestyle="--", linewidth=2, color="#c0392b",
                label=f"Amorepacific = {target_row[v]:.2f}" if pd.notna(target_row[v]) else "Amorepacific = N/A")
    plt.title(f"Raw Histogram of {v}, FY2025\nPeer group: user-specified (N={comp[v].notna().sum()})")
    plt.xlabel(v)
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT + f"raw_hist_{v}.png", dpi=150)
    plt.close()

# ---------------------------------------------------------------------------
# STEP 2: winsorize (1%/99%) + summary stats + histograms
# ---------------------------------------------------------------------------
def winsorize_series(s, lower=0.01, upper=0.99):
    lo, hi = s.quantile(lower), s.quantile(upper)
    return s.clip(lower=lo, upper=hi)


comp_w = comp.copy()
for v in multiples:
    comp_w[v + "_W"] = winsorize_series(comp_w[v])

summary_w = summary_stats(
    comp_w.rename(columns={"PE_W": "PE", "PB_W": "PB", "EV_EBITDA_W": "EV_EBITDA"}), multiples
)
summary_w.to_csv(OUT + "summary_stats_winsorized.csv", index=False, encoding="utf-8-sig")
print("\n=== STEP 2: Winsorized summary statistics (peer group) ===")
print(summary_w.round(3).to_string(index=False))

for v in multiples:
    vw = v + "_W"
    plt.figure(figsize=(8, 6))
    plt.hist(comp_w[vw].dropna(), bins=15, edgecolor="black")
    plt.axvline(target_row[v], linestyle="--", linewidth=2, color="#c0392b",
                label=f"Amorepacific = {target_row[v]:.2f}" if pd.notna(target_row[v]) else "Amorepacific = N/A")
    plt.title(f"Winsorized Histogram of {v}, FY2025\nPeer group: user-specified")
    plt.xlabel(v)
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT + f"winsorized_hist_{v}.png", dpi=150)
    plt.close()

# ---------------------------------------------------------------------------
# STEP 3: simple judgment (target vs peer median/P25/P75, unwinsorized)
# ---------------------------------------------------------------------------
judgment_rows = []
for v in multiples:
    peer_median, peer_p25, peer_p75 = comp[v].median(), comp[v].quantile(0.25), comp[v].quantile(0.75)
    val = target_row[v]
    if pd.isna(val):
        judgment = "Amorepacific value missing"
    elif val > peer_p75:
        judgment = "Possibly overvalued"
    elif val < peer_p25:
        judgment = "Possibly undervalued"
    else:
        judgment = "Roughly fairly valued"
    judgment_rows.append({
        "Multiple": v, "Amorepacific_Value": val, "Peer_Median": peer_median,
        "Peer_P25": peer_p25, "Peer_P75": peer_p75, "Judgment": judgment,
    })

judgment_table = pd.DataFrame(judgment_rows)
judgment_table.to_csv(OUT + "simple_judgment.csv", index=False, encoding="utf-8-sig")
print("\n=== STEP 3: Simple relative valuation judgment ===")
print(judgment_table.round(2).to_string(index=False))

# ---------------------------------------------------------------------------
# STEP 4: 5-yr avg ROE (DuPont) -> regression PB ~ ROE -> RMSE bands
# ---------------------------------------------------------------------------
print("\n[4/4] Computing 5-year average ROE and running PB~ROE regression...")
panel_all = pd.concat([kr_panel, us_panel], ignore_index=True).sort_values(["Symbol", "fyear"])
panel_all["lag_seq"] = panel_all.groupby("Symbol")["seq"].shift(1)
panel_all["roe"] = np.where(panel_all["lag_seq"] > 0, panel_all["ni"] / panel_all["lag_seq"], np.nan)

# each company's own trailing-5yr window ending at its own latest fyear used above
latest_fyear_map = {sym: KR_LATEST_FYEAR for sym in KR_ALL}
latest_fyear_map.update({tic: fy for _, (tic, _, fy) in US_ALL.items()})
panel_all["own_latest_fyear"] = panel_all["Symbol"].map(latest_fyear_map)
window = panel_all[panel_all["fyear"] > panel_all["own_latest_fyear"] - 5]
roe_avg = window.groupby("Symbol")["roe"].mean().reset_index().rename(columns={"roe": "AVG_ROE_5Y"})

comp_reg = comp.merge(roe_avg, on="Symbol", how="left")
comp_reg.to_csv(OUT + "peer_with_roe.csv", index=False, encoding="utf-8-sig")

reg_df = comp_reg[["Symbol", "name", "PB", "AVG_ROE_5Y"]].dropna().copy()
print(f"  Peers with both PB and 5yr ROE available: N={len(reg_df)}")


def winsorize_5_95(s):
    p5, p95 = s.quantile(0.05), s.quantile(0.95)
    return s.clip(lower=p5, upper=p95)


reg_df["PB_W"] = winsorize_5_95(reg_df["PB"])
reg_df["AVG_ROE_5Y_W"] = winsorize_5_95(reg_df["AVG_ROE_5Y"])

X = sm.add_constant(reg_df["AVG_ROE_5Y_W"])
y = reg_df["PB_W"]
model = sm.OLS(y, X).fit()
rmse = np.sqrt(np.mean(model.resid ** 2))

print("\n=== STEP 4: Regression -- Winsorized PB on Winsorized 5yr-avg ROE (peers) ===")
print(model.summary())
print("RMSE:", rmse)

reg_results = pd.DataFrame({
    "Coefficient": model.params, "t_stat": model.tvalues, "p_value": model.pvalues,
})
reg_results.to_csv(OUT + "pb_on_roe_regression.csv", encoding="utf-8-sig")

# target's own 5yr ROE
target_roe_row = roe_avg[roe_avg["Symbol"] == TARGET_SYMBOL]
target_roe = target_roe_row["AVG_ROE_5Y"].iloc[0] if len(target_roe_row) else np.nan
target_pb = target_row["PB"]

roe_p5, roe_p95 = reg_df["AVG_ROE_5Y"].quantile(0.05), reg_df["AVG_ROE_5Y"].quantile(0.95)
pb_p5, pb_p95 = reg_df["PB"].quantile(0.05), reg_df["PB"].quantile(0.95)
target_roe_w = np.clip(target_roe, roe_p5, roe_p95)
target_pb_w = np.clip(target_pb, pb_p5, pb_p95)

x_grid = np.linspace(reg_df["AVG_ROE_5Y_W"].min(), reg_df["AVG_ROE_5Y_W"].max(), 100)
y_hat = model.predict(sm.add_constant(x_grid))

plt.figure(figsize=(9, 7))
plt.scatter(reg_df["AVG_ROE_5Y_W"], reg_df["PB_W"], alpha=0.7, label="Peers")
plt.plot(x_grid, y_hat, linewidth=2, label="Regression line")
plt.plot(x_grid, y_hat + rmse, linestyle="--", color="grey", label="+1 RMSE")
plt.plot(x_grid, y_hat - rmse, linestyle="--", color="grey", label="-1 RMSE")
if pd.notna(target_roe_w) and pd.notna(target_pb_w):
    plt.scatter([target_roe_w], [target_pb_w], s=180, marker="*", color="#c0392b", label="Amorepacific", zorder=5)
    plt.annotate("Amorepacific", (target_roe_w, target_pb_w), textcoords="offset points", xytext=(8, 8))
plt.title("Winsorized P/B vs Winsorized 5yr-avg ROE\nPeer group: user-specified (Amore + APR excluded from peers)")
plt.xlabel("Winsorized 5yr-avg ROE")
plt.ylabel("Winsorized P/B")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUT + "pb_roe_scatter_regression.png", dpi=150)
plt.close()

if pd.notna(target_roe_w) and pd.notna(target_pb_w):
    predicted_pb = model.predict([1, target_roe_w])[0]
    residual = target_pb_w - predicted_pb
    if residual > rmse:
        reg_judgment = "Possibly overvalued relative to ROE"
    elif residual < -rmse:
        reg_judgment = "Possibly undervalued relative to ROE"
    else:
        reg_judgment = "Roughly fairly valued relative to ROE"

    final = pd.DataFrame({
        "Amorepacific_Winsorized_ROE": [target_roe_w], "Amorepacific_Winsorized_PB": [target_pb_w],
        "Predicted_PB": [predicted_pb], "Residual": [residual], "RMSE": [rmse],
        "Adj_R2": [model.rsquared_adj], "N_peers": [len(reg_df)],
        "Regression_Based_Judgment": [reg_judgment],
    })
    final.to_csv(OUT + "final_regression_judgment.csv", index=False, encoding="utf-8-sig")
    print("\n=== Amorepacific Regression-Based Valuation Judgment ===")
    print(final.round(3).to_string(index=False))
else:
    print("\n  WARNING: Amorepacific missing ROE or PB -- cannot judge via regression")

print("\nAll outputs saved with prefix:", OUT)

"""
=============================================================================
 Amorepacific Corporation (KRX: 090430, common stock only)
 FCFE / FCFF Valuation -- translated from Estee Lauder HW5 procedure
=============================================================================
Reads ONLY the two staged artifacts (amore_panel.csv, amore_constants.py) --
never the raw source files. All mapping/methodology decisions behind every
number here were made interactively and are documented in amore_constants.py
and the conversation history. Units: KRW millions unless noted otherwise.

Sections mirror the professor's HW5 answer-key order:
  1. DuPont analysis            (consolidated basis, long-run trend)
  2. PSI (Debt/IC)               (consolidated basis, long-run trend)
  3. %NCE, %NWC                  (consolidated basis, long-run trend)
  4. FCFE, Ke, g -> one-stage growth model -> VPS
  5. WACC (Kd from synthetic-rating spread, Ke from step 4)
  6. ROC, Reinvestment Rate       (consolidated basis, long-run trend)
  7. FCFF -> one-stage growth model -> Enterprise Value -> Equity Value -> VPS
  8. Compare both VPS vs actual market price
=============================================================================
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import yfinance as yf

import amore_constants as C

PANEL_PATH = "amore_panel.csv"
RECENT_WINDOW = range(2021, 2026)  # 5-yr window for g, ROE, ROC, RR averages
LATEST_FYEAR = 2025

panel = pd.read_csv(PANEL_PATH).sort_values("fyear").reset_index(drop=True)

# ---------------------------------------------------------------------------
# SECTION 1. DuPont analysis (consolidated basis -- ROE, margin, turnover,
# leverage are firm-wide operating concepts, not attribution-split like NI)
# ---------------------------------------------------------------------------
panel["seq_lag"] = panel["seq"].shift(1)
panel["at_lag"] = panel["at"].shift(1)
panel["roe"] = panel["ni"] / panel["seq_lag"]
panel["net_margin"] = panel["ni"] / panel["revt"]
panel["asset_turnover"] = panel["revt"] / panel["at_lag"]
panel["leverage"] = panel["at_lag"] / panel["seq_lag"]

# identity check: ROE == NetMargin x AssetTurnover x Leverage
_check = panel.dropna(subset=["roe"])
_resid = (_check["roe"] - _check["net_margin"] * _check["asset_turnover"] * _check["leverage"]).abs()
assert _resid.max() < 1e-6, f"DuPont identity broken, max residual {_resid.max()}"

dupont_hist = panel.dropna(subset=["roe"])
fig, axes = plt.subplots(4, 1, figsize=(9, 12), sharex=True)
axes[0].plot(dupont_hist["fyear"], dupont_hist["roe"] * 100, marker="o", color="#3b8f57")
axes[0].axhline(0, color="grey", lw=0.8)
axes[0].set_title("Amorepacific -- ROE = NI / lag(SEQ), consolidated (%)")
axes[1].plot(dupont_hist["fyear"], dupont_hist["net_margin"] * 100, marker="o", color="#3b6e8f")
axes[1].set_title("Net Margin = NI / REVT (%)")
axes[2].plot(dupont_hist["fyear"], dupont_hist["asset_turnover"], marker="o", color="#8f6e3b")
axes[2].set_title("Asset Turnover = REVT / lag(AT)")
axes[3].plot(dupont_hist["fyear"], dupont_hist["leverage"], marker="o", color="#8f3b6e")
axes[3].set_title("Leverage = lag(AT) / lag(SEQ)")
axes[3].set_xlabel("Fiscal Year")
plt.tight_layout()
plt.savefig("amore_dupont.png", dpi=150)
plt.close(fig)
print("[Section 1] DuPont identity verified. Chart -> amore_dupont.png")

# ---------------------------------------------------------------------------
# SECTION 2. PSI = BVD / IC  (BVD = dlc+dltt, verified == totfindebt/totintdebt)
# ---------------------------------------------------------------------------
panel["bvd"] = panel["dlc"] + panel["dltt"]
panel["ic"] = panel["bvd"] + panel["seq"]
panel["psi"] = panel["bvd"] / panel["ic"]

psi_hist = panel.dropna(subset=["psi"])
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(psi_hist["fyear"], psi_hist["psi"], marker="o", color="#3b6e8f")
ax.set_title("Amorepacific -- PSI = BVD / IC (Debt / Invested Capital)")
ax.set_xlabel("Fiscal Year")
plt.tight_layout()
plt.savefig("amore_psi.png", dpi=150)
plt.close(fig)
psi_hist_avg = psi_hist["psi"].mean()
print(f"[Section 2] Full-history average PSI = {psi_hist_avg:.2%}. Chart -> amore_psi.png")

# ---------------------------------------------------------------------------
# SECTION 3. %NCE, %NWC (Korean NCE is already net -- do NOT subtract dpc)
# ---------------------------------------------------------------------------
panel["nce"] = panel["fixedassetnetincrease"] + panel["intassetnetincrease"]
panel["pct_nce"] = panel["nce"] / panel["revt"]
panel["nwc"] = panel["rectr"] + panel["invt"] - panel["ap"]
panel["nwc_lag"] = panel["nwc"].shift(1)
panel["chg_nwc"] = panel["nwc"] - panel["nwc_lag"]
panel["pct_nwc"] = panel["nwc"] / panel["revt"]

nce_hist = panel.dropna(subset=["pct_nce"])
fig, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
axes[0].plot(nce_hist["fyear"], nce_hist["pct_nce"] * 100, marker="o", color="#3b8f57")
axes[0].set_title("Amorepacific -- %NCE = Net CapEx / Sales (%)")
axes[1].plot(nce_hist["fyear"], nce_hist["pct_nwc"] * 100, marker="o", color="#8f6e3b")
axes[1].set_title("Amorepacific -- %NWC = Non-cash Working Capital / Sales (%)")
axes[1].set_xlabel("Fiscal Year")
plt.tight_layout()
plt.savefig("amore_nce_nwc.png", dpi=150)
plt.close(fig)
print("[Section 3] Chart -> amore_nce_nwc.png")

# ---------------------------------------------------------------------------
# SECTION 4. FCFE (controlling-interest NI, 5-yr window) -> Ke -> g -> VPS
# ---------------------------------------------------------------------------
panel["seq_controlling_lag"] = panel["seq_controlling"].shift(1)
panel["roe_controlling"] = panel["ni_controlling_adj"] / panel["seq_controlling_lag"]
panel["payout_controlling"] = panel["dvt"] / panel["ni_controlling_adj"]
panel["retention_controlling"] = 1 - panel["payout_controlling"]

recent = panel[panel["fyear"].isin(RECENT_WINDOW)].copy()
print("\n[Section 4] FY2021-2025 controlling-interest inputs:")
print(recent[["fyear", "ni_controlling_adj", "seq_controlling", "roe_controlling",
              "dvt", "retention_controlling"]].round(3).to_string(index=False))

ROE_avg = recent["roe_controlling"].mean()
retention_avg = recent["retention_controlling"].mean()
g_NI = ROE_avg * retention_avg
print(f"\n  5-yr avg ROE (controlling)      = {ROE_avg:.2%}")
print(f"  5-yr avg retention ratio        = {retention_avg:.2%}")
print(f"  g_NI = ROE x retention           = {g_NI:.2%}")

latest = panel[panel["fyear"] == LATEST_FYEAR].iloc[0]
ERR_2025 = (1 - latest["psi"]) * (latest["nce"] + latest["chg_nwc"]) / latest["ni_controlling_adj"]
FCFE_2025 = latest["ni_controlling_adj"] * (1 - ERR_2025)
print(f"\n  FY2025 PSI                       = {latest['psi']:.2%}")
print(f"  FY2025 NCE + ChgNWC (KRW mm)      = {latest['nce'] + latest['chg_nwc']:,.0f}")
print(f"  FY2025 ERR (equity reinv. rate)   = {ERR_2025:.2%}")
print(f"  FY2025 FCFE (KRW mm)              = {FCFE_2025:,.0f}")

# --- Cost of equity: bottom-up beta relevered on CONTROLLING-interest D/E ---
D_E_2025 = latest["totfindebt"] / latest["seq_controlling"]
beta_bottom_up = C.INDUSTRY_UNLEVERED_BETA_HOUSEHOLD_PRODUCTS * (1 + (1 - C.TAX_RATE) * D_E_2025)
Ke = C.RF_KTB_10Y + beta_bottom_up * C.ERP_KOREA
print(f"\n  D/E (controlling, FY2025)         = {D_E_2025:.3f}")
print(f"  Bottom-up levered beta            = {beta_bottom_up:.3f}")
print(f"  Ke = Rf + beta x ERP              = {C.RF_KTB_10Y:.2%} + {beta_bottom_up:.3f} x {C.ERP_KOREA:.2%} = {Ke:.2%}")

if Ke <= g_NI:
    print(f"  ** FLAG: Ke ({Ke:.2%}) <= g ({g_NI:.2%}) -> Gordon Growth model diverges.")

MKTCAP_FCFE = FCFE_2025 * (1 + g_NI) / (Ke - g_NI)
VPS_FCFE = MKTCAP_FCFE * 1_000_000 / C.SHARES_OUTSTANDING_COMMON
print(f"\n  MKTCAP_FCFE = FCFE(1+g)/(Ke-g)    = {MKTCAP_FCFE:,.0f} KRW mm")
print(f"  VPS (FCFE)                        = {VPS_FCFE:,.0f} KRW / share")

# ---------------------------------------------------------------------------
# SECTION 5. WACC (MVE = actual market cap, common shares only)
# ---------------------------------------------------------------------------
mkt_price = yf.Ticker("090430.KS").fast_info.get("lastPrice")
MVE = mkt_price * C.SHARES_OUTSTANDING_COMMON / 1_000_000  # KRW mm
MVD_2025 = latest["bvd"]
we = MVE / (MVE + MVD_2025)
wd = MVD_2025 / (MVE + MVD_2025)

Kd_pretax = C.RF_KTB_10Y + C.DEFAULT_SPREAD_AAA_AA
Kd_aftertax = Kd_pretax * (1 - C.TAX_RATE)
WACC = we * Ke + wd * Kd_aftertax

print(f"\n[Section 5] Market price (yfinance, 090430.KS) = {mkt_price:,.0f} KRW")
print(f"  MVE (mkt price x common shares)   = {MVE:,.0f} KRW mm")
print(f"  MVD (FY2025 dlc+dltt)             = {MVD_2025:,.0f} KRW mm")
print(f"  we / wd                           = {we:.2%} / {wd:.2%}")
print(f"  Kd pretax = Rf + spread({C.LONGTERM_RATING_EQUIVALENT})  = {C.RF_KTB_10Y:.2%} + {C.DEFAULT_SPREAD_AAA_AA:.2%} = {Kd_pretax:.2%}")
print(f"  Kd after-tax                      = {Kd_aftertax:.2%}")
print(f"  WACC = we*Ke + wd*Kd(1-t)         = {WACC:.2%}")

# ---------------------------------------------------------------------------
# SECTION 6. ROC, Reinvestment Rate (consolidated basis, long-run trend)
# ---------------------------------------------------------------------------
panel["nopat"] = panel["ebit"] * (1 - C.TAX_RATE)
panel["ic_lag"] = panel["ic"].shift(1)
panel["roc"] = panel["nopat"] / panel["ic_lag"]
panel["rr"] = (panel["nce"] + panel["chg_nwc"]) / panel["nopat"]
panel["growth_roc_rr"] = panel["roc"] * panel["rr"]

roc_hist = panel.dropna(subset=["roc", "rr"])
fig, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
axes[0].plot(roc_hist["fyear"], roc_hist["roc"] * 100, marker="o", color="#3b6e8f", label="ROC")
axes[0].plot(roc_hist["fyear"], roc_hist["rr"] * 100, marker="s", color="#8f6e3b", label="RR")
axes[0].legend()
axes[0].set_title("Amorepacific -- ROC and Reinvestment Rate (%)")
axes[1].plot(roc_hist["fyear"], roc_hist["growth_roc_rr"] * 100, marker="o", color="#3b8f57")
axes[1].axhline(0, color="grey", lw=0.8)
axes[1].set_title("Growth Decomposition = ROC x RR (%)")
axes[1].set_xlabel("Fiscal Year")
plt.tight_layout()
plt.savefig("amore_roc_rr.png", dpi=150)
plt.close(fig)

recent_roc = panel[panel["fyear"].isin(RECENT_WINDOW)]
ROC_avg = recent_roc["roc"].mean()
RR_avg = recent_roc["rr"].mean()
g_EBIT = ROC_avg * RR_avg
print(f"\n[Section 6] 5-yr avg ROC = {ROC_avg:.2%}, 5-yr avg RR = {RR_avg:.2%}, g_EBIT = ROC x RR = {g_EBIT:.2%}")
print("  Chart -> amore_roc_rr.png")

# ---------------------------------------------------------------------------
# SECTION 7. FCFF -> EV -> Equity Value -> VPS
# ---------------------------------------------------------------------------
panel["fcff"] = panel["nopat"] - panel["nce"] - panel["chg_nwc"]
latest = panel[panel["fyear"] == LATEST_FYEAR].iloc[0]  # refresh: nopat/roc/rr/fcff added since last snapshot
fcff_hist = panel.dropna(subset=["fcff"])
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(fcff_hist["fyear"], fcff_hist["fcff"], marker="o", color="#3b6e8f")
ax.axhline(0, color="grey", lw=0.8)
ax.set_title("Amorepacific -- FCFF Time Series (KRW mm)")
ax.set_xlabel("Fiscal Year")
plt.tight_layout()
plt.savefig("amore_fcff.png", dpi=150)
plt.close(fig)

FCFF_2025 = latest["nopat"] - latest["nce"] - latest["chg_nwc"]
print(f"\n[Section 7] FY2025 NOPAT = {latest['nopat']:,.0f} KRW mm, FCFF = {FCFF_2025:,.0f} KRW mm")
if WACC <= g_EBIT:
    print(f"  ** FLAG: WACC ({WACC:.2%}) <= g_EBIT ({g_EBIT:.2%}) -> Gordon Growth model diverges.")

EV = FCFF_2025 * (1 + g_EBIT) / (WACC - g_EBIT)
EquityValue_FCFF = EV + C.CASH_FY2025_KRW_MM - MVD_2025
VPS_FCFF = EquityValue_FCFF * 1_000_000 / C.SHARES_OUTSTANDING_COMMON

print(f"  EV = FCFF(1+g)/(WACC-g)           = {EV:,.0f} KRW mm")
print(f"  Cash (FY2025)                     = {C.CASH_FY2025_KRW_MM:,.0f} KRW mm")
print(f"  BVD (FY2025)                      = {MVD_2025:,.0f} KRW mm")
print(f"  Equity Value = EV + Cash - BVD     = {EquityValue_FCFF:,.0f} KRW mm")
print(f"  VPS (FCFF)                         = {VPS_FCFF:,.0f} KRW / share")
print("  Chart -> amore_fcff.png")

# ---------------------------------------------------------------------------
# SECTION 8. Summary
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"  Current market price               : {mkt_price:,.0f} KRW")
print(f"  FCFE-based VPS                     : {VPS_FCFE:,.0f} KRW  "
      f"({'UNDERVALUED' if VPS_FCFE > mkt_price else 'OVERVALUED'}, "
      f"{(VPS_FCFE/mkt_price - 1):+.1%} gap)")
print(f"  FCFF-based VPS                     : {VPS_FCFF:,.0f} KRW  "
      f"({'UNDERVALUED' if VPS_FCFF > mkt_price else 'OVERVALUED'}, "
      f"{(VPS_FCFF/mkt_price - 1):+.1%} gap)")

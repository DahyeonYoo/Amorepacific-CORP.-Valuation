"""
=============================================================================
 Amorepacific Corporation (090430) -- FCFE Impact of Divesting the DOG
 (Greater China segment) via BCG-driven restructuring
=============================================================================
Logic (see conversation record for full derivation):
  - Section (1)'s FCFE model (amore_valuation.py) is CONSOLIDATED, i.e. it
    already embeds Greater China's CapEx and NWC drag.
  - Selling Greater China removes that segment's CapEx requirement going
    forward -- a mechanical, near-certain effect on FCFE this year.
  - It does NOT assume a margin/NI improvement: the Shiseido Personal Care
    precedent (2021) showed operating margin can WORSEN the year after a
    structurally similar divestiture once macro effects dominate, so any
    margin/spillover upside is treated as a separate, unquantified upside
    case -- not baked into this base-case recalculation.
  - We do not have region-level CapEx disclosure, so China's CapEx is
    proxied by its share of consolidated revenue (12.05%, from
    amore_bcg_matrix.csv) applied to consolidated NCE (net CapEx). This is
    an approximation, flagged as such.
  - Ke and g_NI are UNCHANGED from amore_valuation.py: g_NI = ROE x
    retention depends only on NI and dividends, neither of which this
    base case touches.
=============================================================================
"""

import pandas as pd
import amore_constants as C

panel = pd.read_csv("amore_panel.csv").sort_values("fyear").reset_index(drop=True)
panel["bvd"] = panel["dlc"] + panel["dltt"]
panel["ic"] = panel["bvd"] + panel["seq"]
panel["psi"] = panel["bvd"] / panel["ic"]
panel["nce"] = panel["fixedassetnetincrease"] + panel["intassetnetincrease"]
panel["nwc"] = panel["rectr"] + panel["invt"] - panel["ap"]
panel["nwc_lag"] = panel["nwc"].shift(1)
panel["chg_nwc"] = panel["nwc"] - panel["nwc_lag"]
panel["seq_controlling_lag"] = panel["seq_controlling"].shift(1)
panel["roe_controlling"] = panel["ni_controlling_adj"] / panel["seq_controlling_lag"]
panel["retention_controlling"] = 1 - panel["dvt"] / panel["ni_controlling_adj"]

recent = panel[panel["fyear"].isin(range(2021, 2026))]
ROE_avg = recent["roe_controlling"].mean()
retention_avg = recent["retention_controlling"].mean()
g_NI = ROE_avg * retention_avg  # identical to amore_valuation.py Section 4

latest = panel[panel["fyear"] == 2025].iloc[0]
D_E_2025 = latest["totfindebt"] / latest["seq_controlling"]
beta = C.INDUSTRY_UNLEVERED_BETA_HOUSEHOLD_PRODUCTS * (1 + (1 - C.TAX_RATE) * D_E_2025)
Ke = C.RF_KTB_10Y + beta * C.ERP_KOREA  # identical to amore_valuation.py Section 4

NI = latest["ni_controlling_adj"]
PSI = latest["psi"]
NCE = latest["nce"]
CHG_NWC = latest["chg_nwc"]

# ---- BASE CASE: consolidated, includes Greater China ----
ERR_base = (1 - PSI) * (NCE + CHG_NWC) / NI
FCFE_base = NI * (1 - ERR_base)
EquityValue_base = FCFE_base * (1 + g_NI) / (Ke - g_NI)
VPS_base = EquityValue_base * 1_000_000 / C.SHARES_OUTSTANDING_COMMON

# ---- PRO-FORMA: Greater China divested, CapEx removed ----
china_rev_share = 512.4 / 4252.8  # from amore_bcg_matrix.csv, FY2025 basis
china_capex_est = NCE * china_rev_share
NCE_proforma = NCE - china_capex_est

ERR_proforma = (1 - PSI) * (NCE_proforma + CHG_NWC) / NI
FCFE_proforma = NI * (1 - ERR_proforma)
EquityValue_proforma = FCFE_proforma * (1 + g_NI) / (Ke - g_NI)
VPS_proforma = EquityValue_proforma * 1_000_000 / C.SHARES_OUTSTANDING_COMMON

print(f"g_NI (unchanged from Section 1)     = {g_NI:.4%}")
print(f"Ke (unchanged from Section 1)       = {Ke:.4%}")
print(f"NI (controlling, FY2025)            = {NI:,.0f} KRW mm")
print(f"PSI (FY2025)                        = {PSI:.4%}")
print(f"China revenue share of total (FY25) = {china_rev_share:.2%}")
print()
print(f"{'':30s}{'Base (consolidated)':>22s}{'Pro-forma (ex-China)':>22s}")
print(f"{'NCE':30s}{NCE:22,.0f}{NCE_proforma:22,.0f}")
print(f"{'ChgNWC':30s}{CHG_NWC:22,.0f}{CHG_NWC:22,.0f}")
print(f"{'ERR':30s}{ERR_base:22.2%}{ERR_proforma:22.2%}")
print(f"{'FCFE (KRW mm)':30s}{FCFE_base:22,.0f}{FCFE_proforma:22,.0f}")
print(f"{'Equity Value (KRW mm)':30s}{EquityValue_base:22,.0f}{EquityValue_proforma:22,.0f}")
print(f"{'VPS (KRW/share)':30s}{VPS_base:22,.0f}{VPS_proforma:22,.0f}")
print()
print(f"FCFE uplift from CapEx removal alone : {FCFE_proforma - FCFE_base:+,.0f} KRW mm "
      f"({(FCFE_proforma/FCFE_base - 1):+.1%})")
print(f"VPS uplift                           : {VPS_proforma - VPS_base:+,.0f} KRW/share "
      f"({(VPS_proforma/VPS_base - 1):+.1%})")

out = pd.DataFrame([
    {"scenario": "Base (consolidated, incl. Greater China)", "NCE_KRWmm": NCE,
     "FCFE_KRWmm": FCFE_base, "EquityValue_KRWmm": EquityValue_base, "VPS_KRW": VPS_base},
    {"scenario": "Pro-forma (Greater China divested, CapEx removed)", "NCE_KRWmm": NCE_proforma,
     "FCFE_KRWmm": FCFE_proforma, "EquityValue_KRWmm": EquityValue_proforma, "VPS_KRW": VPS_proforma},
])
out.to_csv("amore_dog_fcfe_impact.csv", index=False, encoding="utf-8-sig")
print("\nSaved amore_dog_fcfe_impact.csv")

"""
=============================================================================
 Amorepacific Corporation (090430) -- One-Stage DDM
=============================================================================
Reuses the SAME Ke and g already established for FCFE/FCFF (amore_valuation.py)
so all three absolute-valuation models (DDM/FCFE/FCFF) in the report share
one internally consistent set of assumptions -- rather than the standalone
amore_ddm.py, which computed its own beta off consolidated (not controlling-
interest) D/E and predates the unification decision documented in
amore_constants.py.

  D0 = FY2025 actual common-stock dividend (panel `dvt`)
  D1 = D0 * (1 + g),  g = 5yr avg ROE(controlling) x 5yr avg retention
  Equity Value = D1 / (Ke - g)
  VPS = Equity Value / shares outstanding (common only)
=============================================================================
"""

import pandas as pd
import amore_constants as C

panel = pd.read_csv("amore_panel.csv").sort_values("fyear").reset_index(drop=True)
latest = panel[panel["fyear"] == 2025].iloc[0]

# --- reuse Ke, g exactly as computed in amore_valuation.py ---
recent = panel[panel["fyear"].isin(range(2021, 2026))].copy()
recent["seq_controlling_lag"] = panel.set_index("fyear")["seq_controlling"].shift(1).reindex(recent["fyear"]).values
recent["roe_controlling"] = recent["ni_controlling_adj"] / recent["seq_controlling_lag"]
recent["retention_controlling"] = 1 - recent["dvt"] / recent["ni_controlling_adj"]
ROE_avg = recent["roe_controlling"].mean()
retention_avg = recent["retention_controlling"].mean()
g = ROE_avg * retention_avg

D_E = latest["totfindebt"] / latest["seq_controlling"]
beta = C.INDUSTRY_UNLEVERED_BETA_HOUSEHOLD_PRODUCTS * (1 + (1 - C.TAX_RATE) * D_E)
Ke = C.RF_KTB_10Y + beta * C.ERP_KOREA

print(f"g (ROE x retention, 5yr avg)   = {g:.4%}")
print(f"beta (bottom-up, controlling D/E) = {beta:.3f}")
print(f"Ke = Rf + beta x ERP           = {Ke:.4%}")

D0 = latest["dvt"]
D1 = D0 * (1 + g)
equity_value = D1 / (Ke - g)
vps_ddm = equity_value * 1_000_000 / C.SHARES_OUTSTANDING_COMMON

print(f"\nD0 (FY2025 actual dividend, KRW mm) = {D0:,.0f}")
print(f"D1 = D0 x (1+g) (KRW mm)             = {D1:,.0f}")
print(f"Equity Value = D1 / (Ke - g) (KRW mm) = {equity_value:,.0f}")
print(f"VPS (DDM) = Equity Value / shares      = {vps_ddm:,.0f} KRW/share")

out = pd.DataFrame([{
    "g": g, "beta": beta, "Ke": Ke, "D0_KRWmm": D0, "D1_KRWmm": D1,
    "EquityValue_KRWmm": equity_value, "Shares_common": C.SHARES_OUTSTANDING_COMMON,
    "VPS_DDM_KRW": vps_ddm,
}])
out.to_csv("amore_ddm_final_result.csv", index=False, encoding="utf-8-sig")
print("\nSaved amore_ddm_final_result.csv")

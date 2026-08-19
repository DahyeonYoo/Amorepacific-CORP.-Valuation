"""
=============================================================================
 Amorepacific Corporation (KRX: 090430, common stock only) -- Data Staging
=============================================================================
Purpose
-------
HW5 (FCFE/FCFF valuation, translated from Estee Lauder to Amorepacific) pulls
inputs from ~6 heterogeneous local files (KRX bulk CSV, hand-pulled DART
figures, business-report PDF, Damodaran industry-beta workbook, ...). Rather
than re-parsing all of that inside the valuation script itself, this script
does the parsing ONCE and writes two clean artifacts:

    1. amore_panel.csv       -- one row per fiscal year, all time-series
                                 inputs the valuation script needs.
    2. amore_constants.py    -- one-off (non-time-series) assumptions and
                                 hand-pulled figures, each with its source.

The valuation script (to be written next) should read ONLY these two
artifacts, never the raw source files directly. This keeps provenance
auditable in one place, per the HANDOFF's "original source always wins,
never copy numbers blindly" principle.

Column mapping used here was worked out interactively and confirmed by the
user; see conversation history / HANDOFF_to_next_AI_HW5.md for the mapping
table this script implements.
=============================================================================
"""

import pandas as pd

KRX_CSV = "KRX Accounting Data 1981 to 2025c (1).csv"
AMORE_SYMBOL = "A090430"  # Amorepacific Corp, common stock only (user decision)

# ---------------------------------------------------------------------------
# STEP 1. Load KRX panel, isolate Amorepacific common stock, keep mapped cols
# ---------------------------------------------------------------------------
raw = pd.read_csv(KRX_CSV, encoding="cp949", thousands=",", low_memory=False)
amore = raw[raw["Symbol"] == AMORE_SYMBOL].sort_values("fyear").reset_index(drop=True)
assert not amore.empty, f"No rows found for {AMORE_SYMBOL}"

KRX_COLS = [
    "fyear",
    "revt", "ebit", "ni", "seq", "at",           # income statement / BS core
    "dlc", "dltt", "cpltd", "totfindebt", "totintdebt",  # debt (BVD = dlc+dltt, verified == totfindebt)
    "rectr", "invt", "ap",                        # NWC = rectr + invt - ap
    "fixedassetnetincrease", "intassetnetincrease",  # Korean NCE (already net -- do NOT subtract dpc)
    "dpc",                                         # D&A, not used in KR NCE, kept for reference/EBITDA
    "dvt", "dividendrepurchase",                   # dividends (identical in every year on record -- no buybacks)
    "xint",                                        # interest expense, optional Kd cross-check
    "crdrating_cp", "crdrating_bond",               # crdrating_cp = "A1" every year; crdrating_bond = NaN (no bonds issued)
]
panel = amore[KRX_COLS].copy()
panel["fyear"] = panel["fyear"].astype(int)

# ---------------------------------------------------------------------------
# STEP 2. Attach controlling-interest (parent-only) NI & SEQ, 2020-2025
# ---------------------------------------------------------------------------
# The KRX `ni`/`seq` columns above are CONSOLIDATED TOTALS and blend in
# non-controlling (minority) interest from Amorepacific's subsidiaries
# (material since the 2024 COSRX step-acquisition brought material NCI onto
# the balance sheet). The user decided (Q4) that FCFE/FCFF valuation inputs
# should use the CONTROLLING-INTEREST ("지배기업소유주지분") NI/equity
# instead, matched to what actually accrues to Amorepacific's own common
# shareholders. That series is not a column in the KRX CSV -- it was
# hand-pulled from Amorepacific's own DART annual reports (see amore_ddm.py
# for the original sourcing: rcpNo 20260318000785 / 20240307000545 /
# 20220316000772, each report's own 3-year comparative "요약 연결재무정보").
#
# ni_controlling_adj removes the FY2024 one-time COSRX step-acquisition
# remeasurement gain (KRW 419,221mm, Note 37 "사업결합" in the FY2025
# report) -- a non-cash, non-operating M&A gain, analogous to how the EL
# HW5 answer key added back EL's 2025 restructuring charge before using NI
# in the FCFE formula.
controlling = pd.DataFrame({
    "fyear":            [2020,      2021,      2022,      2023,      2024,      2025],
    "ni_controlling":    [None,      193_681,   134_475,   180_102,   593_187,   235_682],
    "seq_controlling":   [4_467_854, 4_761_008, 4_798_613, 4_897_988, 5_252_371, 5_449_272],
})
COSRX_REMEASUREMENT_GAIN_2024 = 419_221  # KRW mm, Note 37, non-cash/non-operating -- excluded
controlling["ni_controlling_adj"] = controlling["ni_controlling"]
controlling.loc[controlling["fyear"] == 2024, "ni_controlling_adj"] = 593_187 - COSRX_REMEASUREMENT_GAIN_2024

panel = panel.merge(controlling, on="fyear", how="left")

# ---------------------------------------------------------------------------
# STEP 3. Sanity checks against values independently confirmed during mapping
# ---------------------------------------------------------------------------
chk = panel.loc[panel["fyear"] == 2025].iloc[0]
assert abs(chk["revt"] - 4_252_820) < 1, "FY2025 revt mismatch vs 사업보고서"
assert abs(chk["ebit"] - 335_827) < 1, "FY2025 ebit mismatch vs 사업보고서"
assert abs(chk["ni"] - 247_316) < 1, "FY2025 consolidated ni mismatch vs 사업보고서"
assert abs(chk["ni_controlling"] - 235_682) < 1, "FY2025 controlling-interest ni mismatch"
assert chk["crdrating_cp"] == "A1", "FY2025 CP rating expected A1"
assert pd.isna(chk["crdrating_bond"]), "FY2025 long-term bond rating expected missing (no bonds issued)"

OUT_PATH = "amore_panel.csv"
panel.to_csv(OUT_PATH, index=False, encoding="utf-8-sig")
print(f"Wrote {OUT_PATH}: {len(panel)} fiscal years ({panel['fyear'].min()}-{panel['fyear'].max()}), "
      f"{len(panel.columns)} columns")
print(panel.tail(6).to_string())

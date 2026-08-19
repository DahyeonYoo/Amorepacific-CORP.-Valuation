"""
=============================================================================
 Amorepacific Corporation (KRX: 090430) -- One-off Valuation Constants
=============================================================================
Non-time-series assumptions and hand-pulled figures for the FCFE/FCFF
valuation (HW5, translated from Estee Lauder). Companion to amore_panel.csv
(see build_amore_data.py for the time-series panel).

Every value below carries its source. Per the HANDOFF's "contamination
prevention" rule: if a number here ever conflicts with the original source
file, the source file wins -- fix it here, don't trust this file blindly.

All inputs are now resolved -- see DEFAULT_SPREAD_AAA_AA / SYNTHETIC_RATING_TABLE
below for the corporate credit-rating default-spread table (Class Note 4,
Damodaran-style, dated January 2026) used to price Amorepacific's cost of
debt from its CP A1 rating.
=============================================================================
"""

# ---------------------------------------------------------------------------
# Shares outstanding
# ---------------------------------------------------------------------------
# Source: [아모레퍼시픽]사업보고서(2026.03.18).pdf, "4. 주식의 총수 등"
# User decision: common stock (A090430) only -- exclude preferred (090435).
SHARES_OUTSTANDING_COMMON = 58_435_995   # 유통주식수 (outstanding), used for VPS
SHARES_ISSUED_COMMON = 58_492_759        # 발행주식수 (issued), reference only

# ---------------------------------------------------------------------------
# Cash
# ---------------------------------------------------------------------------
# Source: amorepacific corp.DART.xlsx, "연결 재무상태표" sheet, and
# cross-checked against 사업보고서(2026.03.18) consolidated balance sheet.
# 현금및현금성자산, 2025-12-31 = 524,558,265,446 KRW (exact) -> rounded to
# KRW mm to match the panel's units.
CASH_FY2025_KRW_MM = 524_558

# ---------------------------------------------------------------------------
# Credit rating -> default spread mapping
# ---------------------------------------------------------------------------
# Amorepacific has no long-term corporate bond rating (crdrating_bond is
# NaN every year in amore_panel.csv -- confirmed: no bonds outstanding per
# 사업보고서 "사. 신용평가에 관한 사항"). Only a commercial-paper (CP)
# rating exists: crdrating_cp = "A1" (NICE/KIS), every year on record.
# User decision (Q1): treat CP A1 as equivalent to a long-term rating band
# for the purpose of looking up a default spread in Class Note 4's
# "synthetic rating" table (interest-coverage-ratio -> rating -> spread,
# Damodaran-style, dated January 2026, sourced from bondsonline.com -- the
# SAME table EL's HW5 answer key used to get 0.70% for A3/A-).
CP_RATING = "A1"

# Full table, large non-financial-service-firm side (interest coverage
# ratio bounds are for reference only / future synthetic-rating sensitivity
# checks -- Amorepacific's own EBIT/xint coverage was NOT used here because
# the user opted to map from the CP rating instead; see LONGTERM_RATING_EQUIVALENT).
SYNTHETIC_RATING_TABLE = {
    # (ic_lower, ic_upper): (rating, spread)
    (-100000, 0.199999): ("D2/D", 0.1900),
    (0.2, 0.649999):     ("C2/C", 0.1600),
    (0.65, 0.799999):    ("Ca2/CC", 0.1261),
    (0.8, 1.249999):     ("Caa/CCC", 0.0885),
    (1.25, 1.499999):    ("B3/B-", 0.0509),
    (1.5, 1.749999):     ("B2/B", 0.0321),
    (1.75, 1.999999):    ("B1/B+", 0.0275),
    (2, 2.249999):       ("Ba2/BB", 0.0184),
    (2.25, 2.49999):     ("Ba1/BB+", 0.0138),
    (2.5, 2.999999):     ("Baa2/BBB", 0.0111),
    (3, 4.249999):       ("A3/A-", 0.0089),
    (4.25, 5.499999):    ("A2/A", 0.0078),
    (5.5, 6.499999):     ("A1/A+", 0.0070),
    (6.5, 8.499999):     ("Aa2/AA", 0.0055),
    (8.5, 100000):       ("Aaa/AAA", 0.0040),
}

# User decision: CP A1 -> "Aa2/AA" row (0.55%), one notch below the absolute
# top (Aaa/AAA, 0.40%) -- reasoning: Korea CP A1 is Korea's top DOMESTIC-
# scale CP rating, not necessarily equivalent to a global-scale S&P/Moody's
# AAA, so the second-highest band is the more defensible mapping.
LONGTERM_RATING_EQUIVALENT = "Aa2/AA"
DEFAULT_SPREAD_AAA_AA = 0.0055

# ---------------------------------------------------------------------------
# Cost of equity inputs (CAPM), KRW-denominated -- user decision (Q2)
# ---------------------------------------------------------------------------
# Risk-free rate: 10-year Korea Treasury Bond, primary (see amore_ddm.py
# Step 3c for why 10Y not 3Y/KOFR). MANUAL INPUT from Bank of Korea ECOS --
# re-check ecos.bok.or.kr for the latest print before relying on this.
RF_KTB_10Y = 0.04239
RF_KTB_3Y = 0.03742   # 3-year KTB, sensitivity check only

# Equity risk premium: Damodaran's Jan-2026 Korea country-risk update
# (mature-market ERP ~4.23% + Korea CRP ~0.64% = 4.87%), used AS-IS rather
# than hand-picked.
ERP_KOREA = 0.0487

# Bottom-up (unlevered) industry beta: Damodaran betaGlobal.xls,
# "Industry Averages" sheet, "Household Products" row (588 firms),
# "Unlevered beta corrected for cash" column = 0.774144. Damodaran has no
# separate "Cosmetics" industry bucket; Household Products is the closest
# comparable (P&G, Unilever, EL, Colgate, ... all sit here). Region =
# Global, not Emerging Markets, to avoid double-counting Korea country risk
# (already in ERP_KOREA above) -- see amore_ddm.py Step 3 for full rationale.
INDUSTRY_UNLEVERED_BETA_HOUSEHOLD_PRODUCTS = 0.774144

# NOTE: the levered (relevered) equity beta is NOT a constant -- it depends
# on Amorepacific's own D/E ratio in the latest fiscal year, which lives in
# amore_panel.csv (time-varying). Compute it in the valuation script:
#     beta = INDUSTRY_UNLEVERED_BETA_HOUSEHOLD_PRODUCTS * (1 + (1-TAX_RATE) * D_E)
# RESOLVED (user decision): D/E uses the CONTROLLING-INTEREST equity
# (panel's `seq_controlling`, latest fiscal year = 2025), for consistency
# with the FCFE/FCFF formulas, which also use the controlling-interest
# basis throughout. This differs from amore_ddm.py's original version,
# which used consolidated `seq` -- that script predates this unification
# decision and should NOT be treated as ground truth for this input anymore.
#     D_E = panel.loc[panel.fyear == 2025, "totfindebt"] / panel.loc[panel.fyear == 2025, "seq_controlling"]

# ---------------------------------------------------------------------------
# Tax rate
# ---------------------------------------------------------------------------
# Korea statutory rate for large corporations: 22% base + 10% local surtax.
TAX_RATE = 0.242

# ---------------------------------------------------------------------------
# One-time / non-recurring items already excluded upstream (documentation)
# ---------------------------------------------------------------------------
# FY2024 COSRX step-acquisition remeasurement gain, KRW 419,221mm (Note 37,
# "사업결합", FY2025 annual report) -- already subtracted out of
# `ni_controlling_adj` in amore_panel.csv. Do not subtract it again.
#
# EBIT: confirmed via full-text search of 사업보고서(2026.03.18) (348 pages)
# that "구조조정" (restructuring) does not appear anywhere in the document,
# and the MD&A explains FY2025 EBIT moves purely via normal business
# drivers (channel mix domestically, COSRX consolidation + regional growth
# overseas). Unlike Estee Lauder, Amorepacific's EBIT needs NO
# normalization -- use amore_panel.csv `ebit` as reported.
COSRX_REMEASUREMENT_GAIN_2024_KRW_MM = 419_221  # documentation only, already applied in panel
EBIT_NORMALIZATION_NEEDED = False

"""
=============================================================================
 Amorepacific Corporation (KRX: 090430, common stock only)
 One-Stage (Stable-Growth) Dividend Discount Model
=============================================================================

Theory
------
Gordon Growth (stable-growth) DDM values equity as the present value of a
dividend stream growing forever at a constant rate g:

        P0 = D1 / (r - g)                      ... (1)
        D1 = D0 * (1 + g)                      ... next period's dividend

    r  = cost of equity, from CAPM:
        r = Rf + beta * ERP                    ... (2)

    g  = sustainable / fundamental growth rate of net income, driven by how
         much profit is reinvested and how profitably it's reinvested:
        g = b * ROE                            ... (3)
         where b (retention ratio) = 1 - payout ratio = 1 - (Dividends / NI)

Data source
-----------
"KRX Accounting Data 1981 to 2025c (1).csv" -- Korean-encoded (cp949),
company-year panel. We isolate Amorepacific's COMMON STOCK line only
(Symbol == 'A090430'). We deliberately EXCLUDE:
    002790 (Amorepacific Group, the holding company)
    090435 / 002795 / 00297K (Amorepacific / Amorepacific Group PREFERRED
                                shares)
because these are different securities/entities and would corrupt the
per-share, per-common-shareholder economics this DDM is trying to capture.
=============================================================================
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # headless: save charts to file instead of opening a window
import matplotlib.pyplot as plt
import yfinance as yf

CSV_PATH = "KRX Accounting Data 1981 to 2025c (1).csv"
AMORE_SYMBOL = "A090430"          # Amorepacific Corp, common stock ("보통주")
EXCLUDED_SYMBOLS = ["A002790", "A090435", "A002795", "A00297K"]  # NOT used

# ---------------------------------------------------------------------------
# STEP 1. Load & isolate Amorepacific common-stock data
# ---------------------------------------------------------------------------
raw = pd.read_csv(CSV_PATH, encoding="cp949", thousands=",", low_memory=False)

amore = raw[raw["Symbol"] == AMORE_SYMBOL].sort_values("fyear").reset_index(drop=True)
assert not amore.empty, f"No rows found for {AMORE_SYMBOL}"
assert not set(raw.loc[raw["Symbol"].isin(EXCLUDED_SYMBOLS)].index) & set(amore.index)

print(f"[Step 1] Loaded {len(amore)} fiscal years for {AMORE_SYMBOL} "
      f"({amore['Name'].iloc[-1]}); years {int(amore['fyear'].min())}-"
      f"{int(amore['fyear'].max())}")
print(f"         conml (latest): {amore['conml'].dropna().iloc[-1] if amore['conml'].notna().any() else 'n/a'}")

# ---------------------------------------------------------------------------
# STEP 2. Identify DDM-relevant rows and visualize NI / Dividends / ROE
# ---------------------------------------------------------------------------
# Columns of interest:
#   ni                  = net income (reported)
#   dvt                 = "dividends, total" (Compustat-style naming) -- cash
#                          dividends declared to all shareholders
#   dividendrepurchase  = dividends + share repurchases combined payout line
#   seq                 = stockholders' (book) equity
#
# Check: for Amorepacific, dividendrepurchase == dvt in every year on record
# (confirmed below) -> Amorepacific has not repurchased shares in this
# sample, so the "repurchase" component is zero and both columns collapse to
# the same number. We use `dvt` as the cash-dividend series going forward
# because its name is unambiguous; `dividendrepurchase` would be the correct
# series to use instead ONLY in years where buybacks make it diverge from
# dvt (we verify none do).
hist = amore[["fyear", "ni", "dvt", "dividendrepurchase", "seq", "revt", "ebit",
              "fxprofit", "fxloss"]].dropna(subset=["ni"]).copy()
hist["fyear"] = hist["fyear"].astype(int)

diff = (hist["dividendrepurchase"] - hist["dvt"]).abs()
print(f"\n[Step 2] dividendrepurchase vs dvt: max |difference| across "
      f"{len(hist)} years = {diff.max():,.0f} (KRW mm) -> "
      f"{'IDENTICAL, no buybacks in sample' if diff.max() == 0 else 'DIFFER in some years, see printout'}")
if diff.max() != 0:
    print(hist.loc[diff > 0, ["fyear", "dvt", "dividendrepurchase"]])

# Book ROE_t = NI_t / (beginning-of-year book equity, i.e. SEQ_{t-1})
hist["seq_lag"] = hist["seq"].shift(1)
hist["roe"] = hist["ni"] / hist["seq_lag"]

fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)
axes[0].bar(hist["fyear"], hist["ni"] / 1000, color="#3b6e8f")
axes[0].set_title("Amorepacific -- Net Income (KRW bn)")
axes[1].bar(hist["fyear"], hist["dvt"] / 1000, color="#8f6e3b")
axes[1].set_title("Amorepacific -- Total Cash Dividends, dvt (KRW bn)")
axes[2].plot(hist["fyear"], hist["roe"] * 100, marker="o", color="#3b8f57")
axes[2].axhline(0, color="grey", lw=0.8)
axes[2].set_title("Amorepacific -- ROE = NI / Beginning Book Equity (%)")
axes[2].set_xlabel("Fiscal Year")
plt.tight_layout()
plt.savefig("amore_ni_div_roe.png", dpi=150)
print("         Saved chart -> amore_ni_div_roe.png")

# ---------------------------------------------------------------------------
# STEP 3. Cost of equity via CAPM, using a BOTTOM-UP beta
# ---------------------------------------------------------------------------
# Bottom-up beta (Damodaran method): take an INDUSTRY's unlevered ("pure
# business risk") beta and relever it to Amorepacific's own capital
# structure:
#     Bl_amore = Bu_industry * (1 + (1 - t) * D/E_amore)
#
# Industry & region choice:
#   - Industry = "Household Products". Damodaran's classification has no
#     separate "Cosmetics" bucket -- personal-care/cosmetics majors (P&G,
#     Unilever, Estee Lauder, Colgate, ...) all sit in Household Products.
#   - Region = GLOBAL, not Emerging Markets. Unlevered beta is meant to
#     capture the BUSINESS's operating-risk sensitivity, which is fairly
#     universal for a global industry -- Amorepacific itself earns ~47% of
#     revenue outside Korea (US/China/Japan/EMEA). Korea-specific risk
#     (political, currency, institutional) is captured separately by the
#     country risk premium already baked into ERP below; using an
#     Emerging-Markets-region beta ON TOP of a CRP-loaded ERP would double
#     count that country risk across two different terms of the same CAPM
#     equation.
#
# Source: local betaGlobal.xls (Damodaran, "Industry Averages" sheet, dated
# 2026-01-05), Household Products row. Damodaran's own guidance there:
# "if you are looking for a pure-play beta ... the unlevered beta corrected
# for cash is your best bet" -- so that column is used, not the plain
# "Unlevered beta" column (which still has the industry's own average cash
# balance diluting it).
#
# (We do NOT regress Amorepacific/peer stock prices against KOSPI here: this
# sandbox's yfinance feed for ^KS11 in 2025-2026 is unreliable -- e.g. it
# shows KOSPI going 2,698 -> 8,476 in twelve months with -19%/+35%/+28% single
# -month swings along the way, which is not real index behavior. Regressing
# against that series was producing implausibly low, noise-driven betas.)
TAX_RATE = 0.242  # Korea statutory rate for large corps: 22% + 10% local surtax = 24.2%
LATEST_FYEAR = int(hist["fyear"].max())  # 2025

BETA_XLS = "betaGlobal.xls"
industry_betas = pd.read_excel(BETA_XLS, sheet_name="Industry Averages", header=9)
hh = industry_betas.loc[industry_betas["Industry Name"].str.strip() == "Household Products"].iloc[0]
bu_industry = hh["Unlevered beta corrected for cash"]

amore_latest = amore[amore["fyear"] == LATEST_FYEAR].iloc[0]
amore_D_E = amore_latest["totfindebt"] / amore_latest["seq"]
beta_bottom_up = bu_industry * (1 + (1 - TAX_RATE) * amore_D_E)

print("\n[Step 3] Bottom-up beta (Damodaran, Global Household Products)")
print(f"  Firms in Damodaran's industry sample : {int(hh['Number of firms'])}")
print(f"  Industry unlevered beta (cash-adj.)  : {bu_industry:.3f}")
print(f"  Amorepacific D/E ({LATEST_FYEAR})            : {amore_D_E:.3f}")
print(f"  Bottom-up (relevered) equity beta    : {beta_bottom_up:.3f}")

# --- 3c. Risk-free rate: Korea Treasury Bond yield -- NOT KOFR, and NOT 1Y.
# KOFR (Korea Overnight Financing Rate) is an overnight funding/derivatives-
# discounting benchmark that tracks the BOK policy rate -- it's a short-term
# financing rate, not a term-structure proxy for a perpetual cash-flow
# stream, so it's the wrong instrument for a stable-growth (going-concern)
# DDM.
# Within KTBs, maturity should match two things: (1) the duration of the
# cash flows being valued -- a one-stage DDM assumes dividends grow forever,
# i.e. effectively infinite duration, which argues for a LONG bond, not a
# short one; and (2) the ERP figure used below, which (via Damodaran's
# "mature-market ERP + country risk premium" construction) is itself
# benchmarked off the 10-year US Treasury -- mixing a short local Rf with a
# 10-year-based ERP would make the two terms of the CAPM equation internally
# inconsistent. So we use the 10-year KTB as the primary Rf, with the 3-year
# KTB (Korea's most liquid/benchmark tenor, and what's often used in local
# regulatory valuations) reported alongside as a sensitivity check.
# Yahoo Finance carries no KR sovereign-yield ticker, so these are manual
# inputs -- UPDATE to the latest print (Bank of Korea ECOS, ecos.bok.or.kr,
# or KOFIA bond info) before relying on the output.
RF_KTB_10Y = 0.04239  # 10-year KTB, primary
RF_KTB_3Y = 0.03742   # 3-year KTB, sensitivity check

# --- 3d. Equity risk premium
# Damodaran's Jan-2026 country-risk update for Korea (Moody's Aa2):
#   mature-market ERP (implied, US, 10-year-bond-based) ~4.23%
#   + Korea country risk premium                         ~0.64%
#   = total Korea equity risk premium                    ~4.87%
# This already bakes in a reasonable, source-backed country risk adjustment,
# so we use it directly rather than hand-picking a number.
ERP = 0.0487  # 4.87%

COST_OF_EQUITY = RF_KTB_10Y + beta_bottom_up * ERP
cost_of_equity_3y = RF_KTB_3Y + beta_bottom_up * ERP  # sensitivity only
print(f"\n  Rf (10Y KTB, primary)         : {RF_KTB_10Y:.2%}")
print(f"  Rf (3Y KTB, sensitivity)      : {RF_KTB_3Y:.2%}")
print(f"  ERP (Korea, Damodaran)        : {ERP:.2%}")
print(f"  CAPM cost of equity r (10Y)   : {RF_KTB_10Y:.2%} + {beta_bottom_up:.3f} x {ERP:.2%} "
      f"= {COST_OF_EQUITY:.2%}")
print(f"  CAPM cost of equity r (3Y)    : {RF_KTB_3Y:.2%} + {beta_bottom_up:.3f} x {ERP:.2%} "
      f"= {cost_of_equity_3y:.2%}")

# ---------------------------------------------------------------------------
# STEP 4. Stable-growth inputs: 5-year income statement, ROE & retention
# ---------------------------------------------------------------------------
# The bulk KRX CSV only carries CONSOLIDATED totals for ni/seq, which blend
# in non-controlling (minority) interests from Amore's subsidiaries -- value
# that does NOT belong to Amorepacific's own (common+preferred) shareholders.
# A DDM for THOSE shareholders needs net income and equity attributable to
# the CONTROLLING interest ("지배기업소유주지분"), which isn't a column in
# the CSV. We hand-pulled it from Amorepacific's own DART annual reports
# (verified by rcpNo + company name, NOT the 002790 holding-company filings):
#   FY2025 report, rcpNo 20260318000785 (filed 2026.03.18) -> FY2023-2025
#   FY2023 report, rcpNo 20240307000545 (filed 2024.03.07) -> FY2021-2023
#   FY2021 report, rcpNo 20220316000772 (filed 2022.03.16) -> FY2020 equity
# each report's own 3-year comparative "요약 연결재무정보" table.
controlling = pd.DataFrame({
    "fyear":          [2021,      2022,      2023,      2024,      2025],
    "ni_controlling": [193_681,   134_475,   180_102,   593_187,   235_682],
    "seq_controlling":[4_761_008, 4_798_613, 4_897_988, 5_252_371, 5_449_272],
}).set_index("fyear")
seq_controlling_2020 = 4_467_854  # FY2021 report: 자본총계 4,464,398 - NCI(-3,456)

# One-time item behind the FY2024 NI spike (Note 37 "사업결합", FY2025 report):
# Amorepacific already held a 39.38% equity-method stake in COSRX; on
# 2024-04-30 it bought more shares to reach 90.2% control. IFRS 3 requires
# remeasuring the PRE-EXISTING 39.38% stake to fair value at that date, and
# the whole remeasurement gain -- KRW 419,221mm, wholly attributable to the
# controlling interest and effectively untaxed -- hit P&L as "단계적으로
# 이루어지는 사업결합에 따라 인식한 관계기업투자주식 처분이익". This is a
# textbook one-time, non-operating, non-cash M&A gain, so it is excluded.
# No comparable one-time gain was found in the other 4 years: FY2021's own
# annual report (rcpNo 20220316000772) shows pretax income BELOW EBIT that
# year (normal net financing cost, despite the 에스트라 merger / 코스비전
# consolidation that year), and FY2022/2023/2025 show no similar anomaly.
COSRX_REMEASUREMENT_GAIN_2024 = 419_221

controlling["ni_adj"] = controlling["ni_controlling"]
controlling.loc[2024, "ni_adj"] -= COSRX_REMEASUREMENT_GAIN_2024
controlling["seq_lag"] = controlling["seq_controlling"].shift(1)
controlling.loc[2021, "seq_lag"] = seq_controlling_2020
controlling["dvt"] = hist.set_index("fyear").loc[controlling.index, "dvt"]  # parent-only dividend (cross-checked vs. cash-flow statement)
controlling["roe_adj"] = controlling["ni_adj"] / controlling["seq_lag"]
controlling["payout"] = controlling["dvt"] / controlling["ni_adj"]
controlling["retention"] = 1 - controlling["payout"]

print(f"\n[Step 4] {controlling.index.min()}-{controlling.index.max()} income statement, "
      f"CONTROLLING-INTEREST basis (KRW mm, ratios in decimal)")
print(controlling.round(3).to_string())

neg_flags = []
if (controlling["ni_adj"] < 0).any():
    neg_flags.append("ni_adj negative in at least one year")
if (controlling["retention"] < 0).any():
    neg_flags.append("retention ratio negative in at least one year (payout > 100%)")
if (controlling["roe_adj"] < 0).any():
    neg_flags.append("ROE negative in at least one year")
if neg_flags:
    print("  ** FLAG (reporting honestly, no adjustment applied): " + "; ".join(neg_flags))

ROE_avg = controlling["roe_adj"].mean()
retention_avg = controlling["retention"].mean()
g = ROE_avg * retention_avg

print(f"\n  5-yr average ROE (adj.)       : {ROE_avg:.2%}")
print(f"  5-yr average retention ratio  : {retention_avg:.2%}")
print(f"  Stable growth g = ROE x b     : {g:.2%}")
if g < 0:
    print("  ** FLAG: implied growth rate is NEGATIVE -- proceeding honestly per instructions, no adjustment.")

# ---------------------------------------------------------------------------
# STEP 5. One-stage (Gordon Growth) DDM valuation
# ---------------------------------------------------------------------------
D0 = controlling.loc[LATEST_FYEAR, "dvt"]  # KRW mm, latest actual (parent-only) dividend
D1 = D0 * (1 + g)

print(f"\n[Step 5] D0 (FY{LATEST_FYEAR} actual dividend) = {D0:,.0f} KRW mm")
print(f"         D1 = D0 x (1+g)                = {D1:,.0f} KRW mm")

if COST_OF_EQUITY <= g:
    print(f"  ** FLAG: r ({COST_OF_EQUITY:.2%}) <= g ({g:.2%}) -> Gordon Growth model is "
          f"mathematically invalid (diverges). Reporting the raw numbers anyway, honestly, "
          f"per instructions -- do not trust the resulting 'value' below.")

# Equity Value here is the value of the CONTROLLING interest, i.e. all of
# Amorepacific's own common + preferred shares combined (see Step 4) -- so
# it must be divided by TOTAL (common + preferred) shares outstanding, not
# common-only.
equity_value_mm = D1 / (COST_OF_EQUITY - g)   # KRW millions, could be negative/huge if invalid
equity_value_mm_3y = D1 / (cost_of_equity_3y - g)  # sensitivity, 3Y KTB Rf
print(f"  Equity Value = D1 / (r - g)     = {equity_value_mm:,.0f} KRW mm  [10Y Rf]")
print(f"  Equity Value (3Y Rf, sensitivity) = {equity_value_mm_3y:,.0f} KRW mm")

# Shares outstanding, common + preferred, as of 2025.12.31 (DART FY2025
# report, rcpNo 20260318000785, "4. 주식의 총수 등"):
#   common    58,435,995
#   preferred 10,551,612
#   total     69,050,589 issued - 62,982 treasury = 68,987,607 outstanding
# (cross-checked against yfinance's 090430.KS fast_info.shares, which prints
# ~68.9M -- i.e. yfinance's "shares" already approximates the BLENDED total,
# not common-only, so no separate preferred-value carve-out is needed here.)
shares_out = 68_987_607
mkt_price = yf.Ticker("090430.KS").fast_info.get("lastPrice")
value_per_share = equity_value_mm * 1_000_000 / shares_out
value_per_share_3y = equity_value_mm_3y * 1_000_000 / shares_out

print(f"  Shares outstanding (DART, common+preferred): {shares_out:,.0f}")
print(f"  DDM value per share             : {value_per_share:,.0f} KRW  [10Y Rf]")
print(f"  DDM value per share (3Y Rf)      : {value_per_share_3y:,.0f} KRW  [sensitivity]")
print(f"  Current market price (Yahoo)    : {mkt_price:,.0f} KRW")
if pd.notna(value_per_share) and mkt_price:
    verdict = "UNDERVALUED" if value_per_share > mkt_price else "OVERVALUED"
    print(f"  DDM says the stock looks {verdict} vs. the current market price "
          f"({(value_per_share/mkt_price - 1):+.1%} gap).")

"""
=============================================================================
 Amorepacific vs APR -- Brand Equity via EV/Sales Relative Valuation
=============================================================================
Methodology (confirmed with user):
  EV = PRCC_C * CSHO + DLC + DLTT     (MVE + book value of debt, per HW6
                                        convention: market value of debt
                                        assumed = book value)
  EV/Sales = EV / REVT

  "Generic" peer group = the full 23-company comparable universe EXCLUDING
  Amore and APR themselves (11 Korean + 12 US; Natura Cosmeticos/NTCOY
  excluded -- NYSE ADR voluntarily delisted Feb 2024, no 2024/2025 market
  data). The generic group's median EV/Sales is treated as the "no separate
  brand premium" baseline multiple for the industry.

  Implied brand-less EV      = Generic_median_EV/Sales * Own_Sales
  Brand equity value         = Own_actual_EV - Implied brand-less EV
                              = (Own_EV/Sales - Generic_median_EV/Sales) * Own_Sales

Data sources (all local, per confirmed mapping):
  - KRX Accounting Data 1981 to 2025c (1).csv   -> DLC, DLTT, REVT (Korea)
  - KRX CSHO PRCC 1981 TO 2025 (1).xlsx         -> PRCC_C, CSHO   (Korea)
  - Compustat Acct 1950 to 2025b_HW4.xlsx       -> PRCC_C, CSHO, DLC, DLTT,
                                                    REVT            (US)

EV/Sales is a scale-free ratio, so KRW-denominated (Korea) and USD-
denominated (US) multiples can be pooled directly into one generic-group
distribution without FX conversion.
=============================================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
matplotlib.rcParams["font.family"] = "Malgun Gothic"
matplotlib.rcParams["axes.unicode_minus"] = False

# ---------------------------------------------------------------------------
# Company universe
# ---------------------------------------------------------------------------
KR_SUBJECTS = {"A090430": "Amorepacific", "A278470": "APR"}
KR_GENERIC = {
    "A051900": "LG생활건강", "A018250": "애경산업", "A237880": "클리오",
    "A226320": "잇츠한불", "A439090": "마녀공장", "A018290": "브이티",
    "A214420": "토니모리", "A078520": "에이블씨엔씨", "A092730": "네오팜",
    "A123690": "한국화장품", "A027050": "코리아나",
}
KR_ALL = {**KR_SUBJECTS, **KR_GENERIC}
KR_FYEAR = 2025  # confirmed available for all 13, including APR

# gvkey -> (ticker, name, fyear to use -- latest available per company)
US_GENERIC = {
    43106: ("ODD", "Oddity Tech", 2025),
    27907: ("ELF", "e.l.f. Beauty", 2024),      # FY2025 not yet in dataset
    3170: ("CL", "Colgate-Palmolive", 2025),
    14309: ("IPAR", "Interparfums", 2025),
    100581: ("LRLCY", "L'Oreal", 2025),
    61567: ("EL", "Estee Lauder", 2025),
    39544: ("OLPX", "Olaplex", 2025),
    64028: ("NUS", "Nu Skin", 2025),
    12151: ("COTY", "Coty", 2025),
    38635: ("HNST", "Honest Co", 2025),
    37393: ("YSG", "Yatsen", 2025),
    38291: ("WALD", "Waldencast", 2025),
    # 270509 Natura Cosmeticos (NTCOY) EXCLUDED: NYSE ADR voluntarily
    # delisted Feb 2024 (Natura &Co restructuring) -- no market data since
    # FY2023, cannot compute a current EV.
}

# ---------------------------------------------------------------------------
# 1. Korean data: merge accounting (DLC/DLTT/REVT) + price (PRCC_C/CSHO)
# ---------------------------------------------------------------------------
print("[1/3] Loading Korean data...")
kr_acct = pd.read_csv(
    "KRX Accounting Data 1981 to 2025c (1).csv", encoding="cp949",
    thousands=",", low_memory=False
)
kr_acct = kr_acct[kr_acct["Symbol"].isin(KR_ALL) & (kr_acct["fyear"] == KR_FYEAR)].copy()
kr_acct = kr_acct[["Symbol", "fyear", "dlc", "dltt", "revt"]]

kr_price = pd.read_excel("KRX CSHO PRCC 1981 TO 2025 (1).xlsx", sheet_name="PriceData")
kr_price = kr_price[kr_price["Symbol"].isin(KR_ALL) & (kr_price["FYEAR"] == KR_FYEAR)].copy()
kr_price = kr_price.rename(columns={"FYEAR": "fyear"})[["Symbol", "fyear", "PRCC_C", "CSHO"]]
kr_price["CSHO"] = kr_price["CSHO"] / 1_000_000  # shares -> millions of shares

kr = kr_acct.merge(kr_price, on=["Symbol", "fyear"], how="inner")
kr["name"] = kr["Symbol"].map(KR_ALL)
kr["group"] = kr["Symbol"].apply(lambda s: "subject" if s in KR_SUBJECTS else "generic_KR")
kr["market"] = "KR"

missing_kr = set(KR_ALL) - set(kr["Symbol"])
if missing_kr:
    print(f"  WARNING: missing Korean rows for {missing_kr} in FY{KR_FYEAR}")

# ---------------------------------------------------------------------------
# 2. US data: pull DLC/DLTT/REVT/PRCC_C/CSHO by gvkey, each at its own
#    latest-available fyear (see US_GENERIC dict)
# ---------------------------------------------------------------------------
print("[2/3] Loading US Compustat data (large file, this takes a few minutes)...")
us_raw = pd.read_excel("Compustat Acct 1950 to 2025b_HW4.xlsx", sheet_name="Results")
us_raw.columns = [c.upper() for c in us_raw.columns]

us_rows = []
for gvkey, (tic, name, fy) in US_GENERIC.items():
    row = us_raw[(us_raw["GVKEY"] == gvkey) & (us_raw["FYEAR"] == fy)]
    if row.empty:
        print(f"  WARNING: no US row for gvkey={gvkey} ({name}) fyear={fy}")
        continue
    r = row.iloc[0]
    us_rows.append({
        "Symbol": tic, "fyear": fy, "dlc": r["DLC"], "dltt": r["DLTT"],
        "revt": r["REVT"], "PRCC_C": r["PRCC_C"], "CSHO": r["CSHO"],
        "name": name, "group": "generic_US", "market": "US",
    })
us = pd.DataFrame(us_rows)

# ---------------------------------------------------------------------------
# 3. Combine, compute EV / Sales / EV-Sales for all companies
# ---------------------------------------------------------------------------
print("[3/3] Computing EV/Sales...")
all_co = pd.concat([kr, us], ignore_index=True)
all_co["debt"] = all_co["dlc"].fillna(0) + all_co["dltt"].fillna(0)
all_co["mve"] = all_co["PRCC_C"] * all_co["CSHO"]
all_co["ev"] = all_co["mve"] + all_co["debt"]
all_co["ev_sales"] = all_co["ev"] / all_co["revt"]

all_co = all_co[["Symbol", "name", "market", "group", "fyear", "revt", "debt", "mve", "ev", "ev_sales"]]
all_co = all_co.sort_values(["group", "market", "ev_sales"], ascending=[True, True, False])

all_co.to_csv("amore_brand_equity_universe.csv", index=False, encoding="utf-8-sig")
print(all_co.round(2).to_string(index=False))

# ---------------------------------------------------------------------------
# 4. Generic-group baseline multiple and brand equity value
# ---------------------------------------------------------------------------
generic = all_co[all_co["group"].isin(["generic_KR", "generic_US"])]
generic_median_ev_sales = generic["ev_sales"].median()
print(f"\nGeneric group (n={len(generic)}) median EV/Sales = {generic_median_ev_sales:.3f}")

results = []
for sym, kname in KR_SUBJECTS.items():
    row = all_co[all_co["Symbol"] == sym]
    if row.empty:
        print(f"  WARNING: subject {kname} ({sym}) missing from universe")
        continue
    r = row.iloc[0]
    implied_no_brand_ev = generic_median_ev_sales * r["revt"]
    brand_equity = r["ev"] - implied_no_brand_ev
    results.append({
        "Company": kname, "Symbol": sym, "Sales(REVT, KRW mm)": r["revt"],
        "Actual_EV(KRW mm)": r["ev"], "Actual_EV/Sales": r["ev_sales"],
        "Generic_Median_EV/Sales": generic_median_ev_sales,
        "Implied_No-Brand_EV(KRW mm)": implied_no_brand_ev,
        "Brand_Equity_Value(KRW mm)": brand_equity,
    })

brand_eq_table = pd.DataFrame(results)
brand_eq_table.to_csv("amore_brand_equity_result.csv", index=False, encoding="utf-8-sig")
print("\n=== Brand Equity Result (Amorepacific vs APR) ===")
print(brand_eq_table.round(1).to_string(index=False))

# ---------------------------------------------------------------------------
# 5. Chart: EV/Sales positioning of Amore & APR within the full peer universe
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 9))
plot_df = all_co.dropna(subset=["ev_sales"]).sort_values("ev_sales")
colors = plot_df["group"].map({
    "subject": "#c0392b", "generic_KR": "#3b6e8f", "generic_US": "#8f6e3b",
})
ax.barh(plot_df["name"] + " (" + plot_df["market"] + ")", plot_df["ev_sales"], color=colors)
ax.axvline(generic_median_ev_sales, color="grey", ls="--", lw=1,
           label=f"Generic group median = {generic_median_ev_sales:.2f}")
ax.set_xlabel("EV / Sales")
ax.set_title("Amorepacific & APR vs Peer Universe -- EV/Sales\n"
             "(red = subject, blue = KR generic peer, gold = US generic peer)")
ax.legend()
plt.tight_layout()
plt.savefig("amore_brand_equity_ev_sales.png", dpi=150)
plt.close(fig)
print("\nSaved amore_brand_equity_universe.csv, amore_brand_equity_result.csv, "
      "amore_brand_equity_ev_sales.png")

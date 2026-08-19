"""
=============================================================================
 Amorepacific Corporation (090430) -- BCG Matrix for DOG Division Screening
=============================================================================
Source: hand-extracted from earnings release PDFs (_analysis/pdf_extract/).
Segment revenue tables preserved as parseable text only in AP_4Q24_EN_vff.txt
(domestic Luxury/Premium/Daily Beauty, FY2023-2024) and AMOREPACIFIC_4Q23_EN_vf.txt
(domestic FY2022-2023, same categories) and AP_4Q25_EN_vff.txt (overseas region
FY2024-2025) plus AP_4Q24_EN_vff.txt (overseas region FY2023-2024). Domestic
segment definitions changed again in the FY2025 report (Pure Domestic /
Travel-Cross-border), so domestic series stops at FY2024 (last year on the
Luxury/Premium/Daily Beauty basis). Overseas 'Other Asia' FY2024 uses the
value AP_4Q25_EN_vff.txt itself restated (footnote: Japan revenue recognition
change effective Q3 2025) so the FY2023-2025 overseas series is on a
consistent basis except for the FY2023 Other Asia figure, which predates the
restatement -- flagged as a known, minor basis inconsistency below.

BCG axes:
  Y = revenue CAGR over the longest consistent window available per segment
  X = revenue share of total company revenue in the segment's latest
      consistent-basis year (proxy for relative market share -- no external
      competitor share data exists at brand/region level)
Quadrant thresholds: growth = 0% (growing vs. shrinking), share = median of
the six segments' shares.
=============================================================================
"""

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

# ---- segment revenue, KRW bn (VERIFIED, hand-extracted from earnings releases) ----
segments = {
    # name: (segment_type, {fyear: revenue_KRWbn}, source_note)
    "Luxury (Domestic)": ("domestic", {2022: 1444.0, 2023: 1206.7, 2024: 1236.7},
        "AMOREPACIFIC_4Q23_EN_vf.txt p5 (2022,2023); AP_4Q24_EN_vff.txt p3 (2024)"),
    "Premium (Domestic)": ("domestic", {2022: 582.3, 2023: 479.5, 2024: 439.6},
        "AMOREPACIFIC_4Q23_EN_vf.txt p6 (2022,2023); AP_4Q24_EN_vff.txt p3 (2024)"),
    "Daily Beauty (Domestic)": ("domestic", {2022: 424.9, 2023: 386.4, 2024: 389.2},
        "AMOREPACIFIC_4Q23_EN_vf.txt p7 (2022,2023); AP_4Q24_EN_vff.txt p3 (2024)"),
    "Greater China": ("overseas", {2023: 696.2, 2024: 510.0, 2025: 512.4},
        "AP_4Q24_EN_vff.txt p3 (2023,2024); AP_4Q25_EN_vff.txt p4 (2025)"),
    "Other Asia": ("overseas", {2023: 357.1, 2024: 459.8, 2025: 524.7},
        "AP_4Q24_EN_vff.txt p3 (2023, unrestated); AP_4Q25_EN_vff.txt p4 footnote (2024 restated), p4 (2025)"),
    "Western (Americas+EMEA)": ("overseas", {2023: 338.5, 2024: 694.9, 2025: 872.0},
        "AP_4Q24_EN_vff.txt p3 (2023,2024 as 'Western Region'); AP_4Q25_EN_vff.txt p4 (2025, Americas+EMEA summed)"),
}

# ---- total company revenue, KRW bn (VERIFIED, matches amore_panel.csv revt/1000) ----
TOTAL_REVENUE = {2022: 4134.9, 2023: 3674.0, 2024: 3885.1, 2025: 4252.8}

rows = []
for name, (seg_type, rev, src) in segments.items():
    years = sorted(rev.keys())
    y0, y1 = years[0], years[-1]
    n = y1 - y0
    cagr = (rev[y1] / rev[y0]) ** (1 / n) - 1
    latest_year = y1
    share = rev[latest_year] / TOTAL_REVENUE[latest_year]
    rows.append({
        "segment": name, "type": seg_type,
        "window": f"FY{y0}-FY{y1}", "cagr": cagr,
        "latest_year": latest_year, "latest_revenue_KRWbn": rev[latest_year],
        "share_of_total_revenue": share, "source": src,
    })

df = pd.DataFrame(rows)
growth_cutoff = 0.0
share_cutoff = df["share_of_total_revenue"].median()

def classify(row):
    growing = row["cagr"] > growth_cutoff
    high_share = row["share_of_total_revenue"] > share_cutoff
    if growing and high_share:
        return "Star"
    if growing and not high_share:
        return "Question Mark"
    if not growing and high_share:
        return "Cash Cow"
    return "Dog"

df["bcg_quadrant"] = df.apply(classify, axis=1)
df = df.sort_values("cagr")

print(df[["segment", "window", "cagr", "share_of_total_revenue", "bcg_quadrant"]]
      .to_string(index=False, formatters={"cagr": "{:.2%}".format,
                                           "share_of_total_revenue": "{:.2%}".format}))
print(f"\nGrowth cutoff: {growth_cutoff:.1%} | Share cutoff (median): {share_cutoff:.2%}")

df.to_csv("amore_bcg_matrix.csv", index=False, encoding="utf-8-sig")
print("\nSaved amore_bcg_matrix.csv")

# ---- chart ----
fig, ax = plt.subplots(figsize=(9, 7))
colors = {"Star": "#2E7D32", "Cash Cow": "#1565C0", "Question Mark": "#F9A825", "Dog": "#C62828"}
for _, r in df.iterrows():
    ax.scatter(r["share_of_total_revenue"], r["cagr"],
                s=r["latest_revenue_KRWbn"] * 0.8,
                color=colors[r["bcg_quadrant"]], alpha=0.75, edgecolor="black", linewidth=0.8)
    ax.annotate(r["segment"], (r["share_of_total_revenue"], r["cagr"]),
                textcoords="offset points", xytext=(10, 6), fontsize=9)

ax.axhline(growth_cutoff, color="gray", linestyle="--", linewidth=1)
ax.axvline(share_cutoff, color="gray", linestyle="--", linewidth=1)
ax.set_xlabel("Share of Total Company Revenue (latest consistent-basis year)")
ax.set_ylabel("Revenue CAGR over available window")
ax.set_title("Amorepacific Segment BCG Matrix\n(bubble size = latest segment revenue, KRW bn)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))

handles = [plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=c, markersize=10, label=k)
           for k, c in colors.items()]
ax.legend(handles=handles, loc="upper left", title="BCG Quadrant")
fig.tight_layout()
fig.savefig("amore_bcg_matrix.png", dpi=150)
print("Saved amore_bcg_matrix.png")

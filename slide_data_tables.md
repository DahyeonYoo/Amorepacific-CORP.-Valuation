# Slide Data Tables

Source data for a 5-slide deck covering Absolute Valuation, Relative Valuation,
Brand Equity, and Investment Risk. Numbers pulled directly from the CSVs in
this repo; see each slide's source note. Existing PNGs are named where they
can be reused as-is; everything else needs a new small chart or table built
in Excel from the data given here.

---

## Slide 1. Absolute Valuation

**Title**: Absolute Valuation Points to SELL
**Subtitle A**: Three Models, One Direction
**Subtitle B**: Growth, Not the Discount Rate, Is the Culprit

**Layout**: Full-width model table across the top. Below it, left side carries
the DuPont driver table, right side carries the SELL call and its condition.
Read top to bottom: numbers, then cause, then call.

**Must include**: the three-model table, the DuPont breakdown (both margin and
turnover, not turnover alone), the condition under which SELL fails.

**Table 1, model comparison**

| Model | Value per share (KRW) | vs Current Price | Verdict |
|---|---|---|---|
| DDM | 25,786 | -80.6% | SELL |
| FCFE | 70,185 | -47.1% | SELL |
| FCFF | 97,170 | -26.8% | SELL |

Current price: 132,800 KRW.

**Table 2, DuPont breakdown (consolidated basis)**

| Component | Pre-2017 avg (2007-2016) | 2021-2025 avg | Change |
|---|---|---|---|
| ROE | 17.86% | 5.48% | -69.3% |
| Net Margin | 11.12% | 6.58% | -40.8% |
| Asset Turnover | 1.176x | 0.690x | -41.3% |
| Leverage | 1.353x | 1.252x | -7.5% |

Margin and turnover fell by almost the same proportion. Leverage barely moved.
The ROE collapse is not a turnover story alone; it is margin and turnover
together. (Note: this table uses consolidated-basis ROE, matching
`amore_dupont.png`. The 3.79% ROE used in the FCFE growth calculation is on
a controlling-interest, COSRX-gain-adjusted basis and is not directly
comparable to the 5.48% here.)

**Reusable chart**: `amore_dupont.png` (full DuPont time series, all four
components, 1981-2025).

---

## Slide 2. Relative Valuation and Brand Equity

**Title**: Peers Say Fair, Brand Says Unrewarded
**Subtitle A**: Cheap Relative to Peers Facing the Same China Slowdown
**Subtitle B**: The Market Barely Pays for the Brand Portfolio

**Layout**: Left half is relative valuation (multiple table plus regression
chart, HOLD). Right half is brand equity (EV/Sales bar chart plus the two
named causes). Bottom strip reconciles with Slide 1.

**Must include**: HOLD verdict, the multiple table, both stated causes of the
Amorepacific-APR brand equity gap (growth differential, not just the absence
of a brand premium).

**Table 3, simple multiples**

| Multiple | Amorepacific | Peer Median | Peer P25 | Peer P75 |
|---|---|---|---|---|
| P/E | 28.26 | 20.89 | 16.15 | 29.70 |
| P/B | 1.27 | 1.66 | 0.86 | 5.00 |
| EV/EBITDA | 12.15 | 13.78 | 9.94 | 21.26 |

**Table 4, brand equity**

| | Sales (KRW mm) | EV/Sales | Brand Equity (KRW bn) |
|---|---|---|---|
| Amorepacific | 4,252,820 | 1.73x | 726.9 |
| APR | 1,527,345 | 5.73x | 6,372.4 |

Generic baseline EV/Sales: 1.55x.

**Table 5, the two causes behind the 9x gap (fix: previously only the second
cause made it into the slide plan)**

| Cause | Amorepacific | APR |
|---|---|---|
| FY2024-FY2025 revenue growth | +9.5% | +111% |
| Own EV/Sales vs generic baseline (1.55x) | 1.73x, barely above | 5.73x, well above |

Growth explains part of the gap. The rest is that Amorepacific's own multiple
sits just above the no-brand baseline, meaning the market is not pricing the
brand portfolio much above a generic manufacturer.

**Reusable charts**: `amore_relval_pb_roe_scatter_regression.png` (N=12
regression, APR excluded), `amore_brand_equity_ev_sales.png`.

---

## Slide 3. Investment Risk, Portfolio and the Case for Selling Greater China

**Title**: Greater China Is the Dog, and It Is Sellable
**Subtitle A**: BCG Says Sell, Only One Segment Actually Can Be Sold
**Subtitle B**: Sale Proceeds Move FCFE, Not Yet the Rating

**Layout**: Top left, BCG matrix with Greater China highlighted. Top right,
sale valuation and buyer. Bottom, full-width FCFE bridge.

**Must include**: why only Greater China is sellable among the three Dog
segments, the implied sale price, the FCFE bridge, and the caveat that this
assumes no margin recovery.

**Table 6, BCG matrix**

| Segment | CAGR | Revenue Share | Quadrant |
|---|---|---|---|
| Greater China | -14.2% | 12.0% | Dog, sellable |
| Premium (Domestic) | -13.1% | 11.3% | Dog, not a sellable unit |
| Daily Beauty (Domestic) | -4.3% | 10.0% | Dog, not a sellable unit |
| Luxury (Domestic) | -7.5% | 31.8% | Cash Cow |
| Other Asia | +21.2% | 12.3% | Star |
| Western (Americas+EMEA) | +60.5% | 20.5% | Star |

**Table 6 caption**: Three segments fall into the Dog quadrant but only
Greater China can actually be sold. Premium and Daily Beauty are price tiers
spanning brands under separate legal entities, not tradable as one unit.
Greater China runs as its own regional business with its own stores and
distribution, and its decline is the steepest of the three.

**Table 7, sale price comps**

| Comp | EV/Sales | Implied EV (KRW bn) |
|---|---|---|
| Nu Skin | 0.52x | 265.8 |
| Yatsen | 0.64x | 325.5 |
| LG H&H | 0.67x | 340.9 |
| Average | 0.61x | 310.7 |

**Table 7 caption (updated with cited evidence)**: These three carry
documented China exposure right now, not just a low multiple. Nu Skin's
mainland China revenue fell 24.5% in Q3 2024 and 21.1% in Q4. LG H&H, where
China and duty free together make up 46% of beauty revenue, posted an 8.8%
revenue decline and a 65.4% profit decline in Q2 2025, citing China weakness
directly. Yatsen owns Perfect Diary and sells almost entirely to Chinese
consumers by construction, so its exposure needs no separate proof. Their
average multiple of 0.61x implies a sale price near W310.7bn. Among possible
buyers, financial capacity barely differentiates them, so synergy decides the
winner. Hillhouse Capital already owns Chinese beauty and retail platforms
and can integrate Greater China's stores directly, giving it the strongest
case to bid above the comp based price.

**Table 8, FCFE bridge**

| Step | VPS (KRW) |
|---|---|
| FCFE base (Greater China included) | 70,185 |
| + CapEx removal effect | 72,322 |
| + sale proceeds per share (+5,317) | 77,639 |
| Gap to current price | -47.1% to -41.5% |

**Table 8 caption**: Removing Greater China's CapEx lifts FCFE from W232.7bn
to W239.8bn and VPS from W70,185 to W72,322. Adding the sale proceeds per
share brings the combined value to W77,639, narrowing the gap to the current
price from 47.1% to 41.5%. This reflects only the mechanical CapEx effect.
No margin recovery is assumed, since Shiseido's comparable sale saw margin
fall, not rise, the following year.

**Caveat, must at minimum go in speaker notes**: this bridge assumes no
margin or spillover improvement, only the mechanical CapEx effect. Shiseido's
2021 sale of a similarly-sized, similarly-motivated division saw operating
margin fall the following year, not rise, because COVID and reinvestment
costs outweighed the structural benefit within one fiscal year. The same
risk applies here.

**Reusable chart**: `amore_bcg_matrix.png` (can substitute for Table 6 if a
scatter is preferred over a table).

---

## Slide 4. Investment Risk, Capital Allocation and Structural Headwinds

**Title**: Capital Discipline and a Five Year Pattern
**Subtitle A**: Reinvesting Below the Cost of Capital
**Subtitle B**: Five Years of Disclosure Point to the Same Cause

**Layout**: Left half quantitative (spread table), right half qualitative
(four bullets sourced from company disclosure). No chart needed.

**Must include**: the ROE/ROC vs Ke/WACC spread, the "lowering dependency on
Greater China" management quote, and that growth concentrates in COSRX and
the West.

**Table 9, capital allocation spread**

| Metric | 5yr avg | Benchmark | Spread |
|---|---|---|---|
| ROE (controlling) | 3.79% | Ke 8.19% | -4.40pp |
| ROC | 3.54% | WACC 8.00% | -4.46pp |
| Retention ratio | 62.87% | - | - |
| FY2025 retained NI | 148.2bn KRW | - | - |

**Right side, four bullets (text only, no table)**
1. Greater China's decline shows up in five consecutive years of MD&A with
   five different stated causes, all pointing the same way.
2. Management wrote directly that it is "lowering its dependence on the
   Greater China market."
3. Currency exposure grew alongside the overseas revenue share, from 37.9%
   to 44.9% of total revenue FY2024 to FY2025.
4. Growth is concentrated in COSRX and the Star-quadrant regions, not spread
   across the legacy brand portfolio.

---

## Slide 5. Bottom Line

**Title**: Where This Leaves the Call
**Subtitle A**: Three Lenses, One Consistent Story
**Subtitle B**: What Would Change the Answer

**Layout**: Central bridge visual, current price down to the absolute-value
floor, up by the divestiture effect, ending on the remaining gap. One line
below on why HOLD and SELL coexist. One line at the bottom on the condition
that would flip SELL.

**Must include**: the final bridge numbers, the HOLD/SELL reconciliation
line, and the condition for SELL to fail.

**Table 10, bottom-line bridge**

| Point | Value (KRW) |
|---|---|
| Current price | 132,800 |
| Absolute valuation (FCFE base) | 70,185 |
| + Greater China divestiture effect | 77,639 |
| Remaining gap | -41.5% |

No separate table needed beyond this bridge.

---

## Source files

`amore_ddm_final_result.csv`, `amore_panel.csv` (DuPont recomputation),
`amore_relval_simple_judgment.csv`, `amore_relval_pb_on_roe_regression.csv`,
`amore_relval_final_regression_judgment.csv`, `amore_brand_equity_result.csv`,
`amore_bcg_matrix.csv`, `amore_dog_divestiture_valuation.csv`,
`amore_dog_fcfe_impact.csv`.

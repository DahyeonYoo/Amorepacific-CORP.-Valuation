# Valuation

We value Amorepacific three ways. Absolute valuation against the company's own five-year trailing fundamentals. Relative valuation against 25 peers facing the same industry conditions. A brand-equity comparison against APR that isolates what the market actually pays for brand power. Each lens answers a different question, and where they disagree matters as much as where they agree.

## (1) Absolute Valuation (DDM / FCFE / FCFF)

All three models run on a one-stage, stable-growth framework that holds Amorepacific's five-year historical averages flat going forward. That is the methodology the assignment requires. Cost of equity comes from CAPM. Beta relevers Damodaran's global unlevered beta for Household Products to Amorepacific's own controlling-interest debt ratio, then applies Korea's equity risk premium. WACC adds an after-tax cost of debt to that, priced off the CP A1 credit rating through a synthetic-rating spread table. None of the three models assumes growth from outside. Each derives it endogenously, ROE times retention for the equity models, ROC times reinvestment rate for FCFF.

![DuPont decomposition](amore_dupont.png)

| Model | FY2025 Base Cash Flow (KRW mm) | Equity Value (KRW mm) | Value Per Share | vs. Current Price¹ | Verdict |
|---|---|---|---|---|---|
| DDM | D0 = 85,508 | 1,506,854 | W25,786 | −80.6% | SELL |
| FCFE | 232,734 | 4,101,317 | W70,185 | −47.1% | SELL |
| FCFF | 251,421 | 5,678,199 | W97,170 | −26.8% | SELL |

¹ Current price: W132,800 (090430 KS, live).

All three models point the same way, but a gap of roughly W27,000 opens up between FCFE and FCFF. Retention runs at 63%, so D0 captures only a slice of FCFE. DDM's W25,786 is a floor, not a central estimate. FCFE and FCFF diverge because the two models capitalize at different growth rates and different discount rates. FCFE capitalizes at 1/(Ke − g_NI), 1/(8.19% − 2.38%), about 17.2x. FCFF capitalizes at 1/(WACC − g_EBIT), 1/(8.00% − 3.28%), about 21.2x. The FCFF multiple runs roughly 23% larger before debt or cash even enters the picture, because g_EBIT (3.28%) beats g_NI (2.38%) while WACC sits fractionally below Ke. Growth and discount rate drive the gap, not capital structure. PSI under 6% is a separate fact. It just means the bridge from enterprise value to equity value, adding cash, subtracting debt, moves the number by only a little.

Two things worth flagging behind these averages. Dividends did not grow smoothly. They rose from W31.1bn in 2006 to a peak of W109.0bn in 2016, fell for four straight years to W54.9bn in 2020, then recovered to W85.5bn in 2025. That decline tracks the post-THAAD China collapse already discussed, so it backs up the five-year-average approach rather than undercutting it. Separately, FY2024 FCFE actually went negative, minus W92.1bn on a COSRX-gain-adjusted basis. The cause was not higher CapEx. ΔNWC swung sharply positive, W187.4bn, as COSRX's inventory and receivables entered full consolidation. NCE itself peaked in FY2023 and has fallen every year since. FY2025, the base year this model uses, escapes that swing. The five-year average just smooths over a genuinely volatile path.

One driver sits behind the undervaluation in all three models, and it is growth, not the discount rate. Ke at 8.19% and WACC at 8.00% look ordinary for a Korean consumer staples name. Growth does not. Five-year average ROE of 3.79% and ROC of 3.54% run at about a fifth of pre-2017 levels, a collapse that traces back to Greater China demand after THAAD. The DuPont decomposition, on a consolidated basis, splits that drop almost evenly between margin and turnover. Net margin fell from 11.1% to 6.6%. Asset turnover fell from 1.18x to 0.69x. Both down about 41%. Leverage barely moved, 1.35x to 1.25x. Neither margin nor turnover has recovered. Under the status-quo assumption, that impaired profitability just carries forward. The market's actual price sits above all three models, which reads as the market pricing in an ROE and ROC recovery the trailing five-year average has not yet delivered.

![ROC and reinvestment rate](amore_roc_rr.png)
![FCFF time series](amore_fcff.png)

**Recommendation: SELL, on a status-quo basis.** The three models span W25,786 to W97,170. Read that as a range, not a point estimate. Investment Risks covers this further, but the conclusion depends on ROE and ROC normalizing at their past five-year average. If the COSRX acquisition and the premiumization push actually lift ROE and ROC above that average, the SELL call stops holding.

Additional supporting exhibits:

![Debt / Invested Capital (PSI)](amore_psi.png)
![Net CapEx and working capital as % of sales](amore_nce_nwc.png)
![Net income, dividends, and ROE](amore_ni_div_roe.png)

*Source files: `amore_panel.csv`, `amore_constants.py`, `amore_ddm_final.py` → `amore_ddm_final_result.csv`; `amore_valuation.py`*

## (2) Relative Valuation (Peer Multiples + PB~E(ROE) Regression)

We analyze 25 of the 26 peers the Industry Overview section defines, dropping Natura. Natura delisted from the NYSE in February 2024, so it carries no FY2024-2025 data and no current market cap to compute. Thirteen of the 25 are KOSPI-listed, and KOSPI itself runs close to 40% semiconductor-weighted. Its swings, and the broader Korea discount that comes with them, reflect that cyclicality more than any single non-tech constituent's own fundamentals. To the extent this compresses Korean peer multiples for reasons that have nothing to do with Amorepacific, it could make Amorepacific look fairer-valued against this blended peer set than it would against a purely global one.

For each peer we compute P/E, P/B, and EV/EBITDA on an FY2025 basis, FY2024 for e.l.f. Beauty, strip out extreme values, then winsorize at the 1st and 99th percentiles. Each peer's five-year average ROE, net income over prior-year-end equity, becomes the expected-ROE variable in a regression of winsorized P/B on winsorized expected ROE. The 13 Korean peers report under K-IFRS, the 12 US peers under US GAAP, and the two are not fully interchangeable. Lease accounting is the main practical gap here. Post-2019, IFRS 16 strips lease cost out of EBITDA entirely, splitting it into depreciation and interest, while ASC 842 often leaves operating-lease expense sitting above the EBITDA line. Store-heavy K-IFRS reporters can therefore show mechanically lower EV/EBITDA than equivalent US GAAP peers. P/E, P/B, and EV/Sales hold up better against this.

**Simple multiple comparison (peer N=25)**

| Multiple | Amorepacific | Peer Median | Peer P25 | Peer P75 | Verdict |
|---|---|---|---|---|---|
| P/E | 28.26 | 20.89 | 16.15 | 29.70 | Fair |
| P/B | 1.27 | 1.66 | 0.86 | 5.00 | Fair |
| EV/EBITDA | 12.15 | 13.78 | 9.94 | 21.26 | Fair |

![P/E raw histogram](amore_relval_raw_hist_PE.png)
![P/B raw histogram](amore_relval_raw_hist_PB.png)
![EV/EBITDA raw histogram](amore_relval_raw_hist_EV_EBITDA.png)
![P/E winsorized histogram](amore_relval_winsorized_hist_PE.png)
![P/B winsorized histogram](amore_relval_winsorized_hist_PB.png)
![EV/EBITDA winsorized histogram](amore_relval_winsorized_hist_EV_EBITDA.png)

**PB~E(ROE) Regression**

The simple multiple table above deals in trading multiples, Amorepacific's actual observed P/E, P/B, and EV/EBITDA set against what peers actually trade at. This regression aims for something closer to a justified multiple, the fundamentals-implied multiple a closed-form model such as Justified P/B = (ROE − g)/(Ke − g) would produce for one company. We just build it empirically instead, off the cross-sectional ROE~P/B relationship across peers, then apply it to Amorepacific's own ROE.

The first pass, run on the 13 peers with both values available, gave PB = 1.499 + 7.260 × E(ROE), adjusted R² 0.461, RMSE 2.578. That RMSE runs too large for a P/B scale clustered around 1 to 2. One peer explains it. APR, even winsorized, posts a P/B near 13.3, completely apart from the rest of the group, mostly 1 to 5, so a single point was effectively steering the whole regression line. Section (3) already treats APR as its own brand-premium case study, so we drop it here rather than count it as an ordinary peer.

**PB = 1.415 + 3.766 × E(ROE), N=12, adjusted R² 0.495, coefficient p-value 0.006, RMSE 1.217.**

Dropping APR shrank the sample from 13 to 12, but RMSE fell from 2.578 to 1.217, more than half, and adjusted R² rose from 0.461 to 0.495. One fewer observation and a better fit at the same time only happens when that observation was distorting the relationship to begin with.

Amorepacific's own winsorized expected ROE comes to 3.76%, the five-year average NI over prior-year-end equity, with the FY2024 COSRX step-acquisition remeasurement gain (W419.2bn) stripped out, the same definition used in the Absolute Valuation subsection. Feed that into the new regression and predicted P/B comes to 1.56. Actual winsorized P/B is 1.27, a residual of −0.29, comfortably inside the ±1 RMSE band.

1.217 is still not a small RMSE against this P/B scale. But it now reflects the normal spread of the 12 remaining peers, not distortion from one outlier, and the ±1 RMSE range has narrowed sharply from roughly 5 points to something far tighter, so the test has real discriminatory power now. Some room for modest mispricing in either direction remains. The HOLD call below leans on this regression alongside the three multiples above, 25 peers, P25 to P75 bands, not on the regression by itself.

![P/B vs 5yr average ROE regression](amore_relval_pb_roe_scatter_regression.png)

**Recommendation: HOLD.** The three multiples and the improved ROE regression all point the same way. Amorepacific sits inside its peers' normal range, a milder call than the Absolute Valuation subsection's SELL. The two do not contradict each other. Absolute Valuation asks whether the current price is justified by Amorepacific's own past fundamentals. This section asks whether Amorepacific trades expensive against peers facing the same China slowdown and margin pressure. Both questions come back no. Reaching different conclusions is not a contradiction. It means the post-COVID China slowdown has pressed valuations down across Korean and global cosmetics, not Amorepacific alone.

*Source files: `amore_relative_valuation.py`, `amore_relval_cross_sectional_multiples.csv`, `amore_relval_summary_stats_raw.csv`, `amore_relval_summary_stats_winsorized.csv`, `amore_relval_simple_judgment.csv`, `amore_relval_peer_with_roe.csv`, `amore_relval_pb_on_roe_regression.csv`, `amore_relval_final_regression_judgment.csv` (updated 2026-08: target ROE recalculated excluding the COSRX remeasurement gain; APR excluded from the regression, N=13→12, RMSE 2.578→1.217, adjusted R² 0.461→0.495)*

## (3) Brand Equity, Amorepacific vs. APR

We build the generic baseline from the 24 companies in the Industry Overview section's 26-company universe, leaving out Amorepacific and APR. Their median EV/Sales is 1.55x, the price the market pays for cosmetics revenue carrying no particular brand power. The brand premium is the gap between that baseline multiple applied to a company's own sales and its actual enterprise value, Damodaran's standard method for isolating brand value from a peer group.

![Brand equity, EV/Sales comparison](amore_brand_equity_ev_sales.png)

| | Sales (KRW mm) | Actual EV (KRW mm) | Actual EV/Sales | Implied No-Brand EV | Brand Equity |
|---|---|---|---|---|---|
| Amorepacific | 4,252,820 | 7,339,966 | 1.73x | 6,613,049 | **~W726.9bn** |
| APR | 1,527,345 | 8,747,367 | 5.73x | 2,374,991 | **~W6,372.4bn** |

APR's implied brand equity runs about nine times Amorepacific's on roughly a third the revenue. Two things explain that. First, growth. APR's revenue grew more than 111% between FY2024 and FY2025 against 9.5% for Amorepacific, and EV/Sales prices growth expectations as much as brand power. Second, the absence of a brand premium. Amorepacific's own multiple, 1.73x, barely clears the 1.55x generic baseline, and despite a portfolio running from Sulwhasoo to Laneige to Innisfree to now COSRX, the market prices it close to an unbranded manufacturer. Whatever brand equity these houses built over decades, the market is not paying for it today. That lands in the same place as the Absolute Valuation subsection's conclusion. That subsection explained the gap between current price and DCF as the market pricing in an ROE and ROC recovery. This multiple analysis shows the premium is not coming from brand value either. What the market pays Amorepacific for is not the brand. It is the expectation of an earnings recovery.

The DDM, FCFE, and FCFF models show the current price running ahead of past fundamentals. This section shows the market assigning almost no premium to Amorepacific's brand portfolio. A long-history prestige name like Sulwhasoo is supposed to work as a moat, carrying a company through cycles like this one. Falling short of that points to a real risk, that the brand is not actually buffering pricing power through a downturn like the current one. We return to this in Investment Risks, alongside the COSRX-versus-legacy brand mix and the case for divesting the weakest division.

*Source files: `amore_brand_equity.py`, `amore_brand_equity_universe.csv`, `amore_brand_equity_result.csv`*

---

# Investment Risks

This section covers three risks to the investment thesis above, spanning operations, finance, and industry-wide conditions. First, identifying the Dog division and the case for selling it. Second, capital allocation and reinvestment discipline. Third, qualitative industry and macro risk drawn from five years of the company's own disclosures.

Before getting into portfolio risk, it helps to see how Amorepacific's 21 in-house brands sit relative to each other. Each brand sits on two axes, average retail price on a log scale, premium versus entry, and a channel score built from where it distributes, classic channels like department stores and door-to-door sales on one end, progressive channels like Olive Young, Sephora, and cross-border e-commerce on the other. That spread, from Sulwhasoo's department-store prestige position to entry-price mass brands sold through Daiso, is the portfolio the rest of this section's risk questions apply to.

![Brand portfolio positioning map](amore_brand_map.png)

## (1) Operational Risk: Portfolio Structure and the Case for Divesting Greater China

We classify Amorepacific's business segments on a BCG matrix, Star, Question Mark, Cash Cow, Dog, to identify which one is dragging down the five-year average ROE and ROC modeled in the Absolute Valuation subsection. The growth axis is each segment's revenue CAGR over the longest period disclosed on a consistent basis. The share axis is each segment's share of total company revenue in the latest consistent-basis year. No external competitor-share data exists at this level, so share of total revenue stands in as a proxy. Domestic segments, Luxury, Premium, Daily Beauty, run FY2022 through FY2024. Starting with the FY2025 release the company reclassified that split into Domestic and Travel Retail & Cross-border, so the table below stops at the last year before that change. Overseas segments, Greater China, Other Asia, Western, run FY2023 through FY2025 on a consistent regional basis.

![BCG matrix by segment](amore_bcg_matrix.png)

| Segment | Window | CAGR | Revenue Share | Quadrant |
|---|---|---|---|---|
| Greater China | FY2023–FY2025 | −14.2% | 12.1% | Dog |
| Premium (Domestic) | FY2022–FY2024 | −13.1% | 11.3% | Dog |
| Luxury (Domestic) | FY2022–FY2024 | −7.5% | 31.8% | Cash Cow |
| Daily Beauty (Domestic) | FY2022–FY2024 | −4.3% | 10.0% | Dog |
| Other Asia | FY2023–FY2025 | +21.2% | 12.3% | Star |
| Western (Americas+EMEA) | FY2023–FY2025 | +60.5% | 20.5% | Star |

Three segments land in the Dog quadrant, but only Greater China qualifies as a divestiture candidate. Premium and Daily Beauty are price-tier labels spanning brands under separate legal entities, Laneige, Ryo, Illiyoon, so no buyer could trade "Premium" as one business. Greater China is different. It runs as a single regional operation with its own store network, distribution infrastructure, and P&L, so selling it to an outside buyer is structurally possible. Its decline is also the steepest of the three, from W696.2bn in FY2023 to W510.0bn in FY2024, recovering only slightly to W512.4bn in FY2025, a number the company itself credits to a low base from the prior year's restructuring rather than a genuine turnaround.

**Valuation.** A single-region carve-out cannot support its own cash-flow projection, so we lean on EV/Sales multiples instead of DCF. The relevant comparables are not all 25 peers from the Relative Valuation subsection but three names carrying documented China exposure right now, not just a low multiple. Nu Skin's mainland China revenue fell 24.5% in Q3 2024 and 21.1% in Q4. LG H&H, where China and duty-free together account for 46% of beauty revenue, posted an 8.8% revenue decline and a 65.4% profit decline in Q2 2025 and named China weakness directly. Yatsen owns Perfect Diary and sells almost entirely to Chinese consumers by construction, so its exposure needs no separate proof. Their multiples average 0.61x, Nu Skin 0.52x, Yatsen 0.64x, LG H&H 0.67x. Apply that average to Greater China's FY2025 sales of W512.4bn and the implied enterprise value lands near W310.7bn, ranging W265.8bn to W340.9bn. Amorepacific's own consolidated EV/Sales, 1.73x from the Brand Equity subsection, mixes in growing Western and Other Asia operations, so treat it as a ceiling, not a target.

| Comparable | EV/Sales | Implied EV (KRW bn) |
|---|---|---|
| Nu Skin | 0.52x | 265.8 |
| Yatsen | 0.64x | 325.5 |
| LG H&H | 0.67x | 340.9 |
| **Average** | **0.61x** | **310.7** |

**Buyer.** Financial capacity barely separates the field. Morgan Stanley PE, MBK Partners, KKR, and Hillhouse Capital could each absorb a deal this size without strain. Synergy is what actually separates them. Hillhouse Capital, a China-focused investor already holding local beauty and retail platforms, can plug Greater China's store network and distribution straight into what it owns, which gives it the strongest case for bidding above the comp-based price. KKR ranks second on the strength of its Asian consumer deal experience. Morgan Stanley PE, a financial sponsor with no adjacent beauty portfolio, brings the least synergy of the four.

One constraint applies no matter who buys it. This sale transfers distribution and retail infrastructure, not brand IP. Without a contract guaranteeing continued supply of Amorepacific-branded product through those stores and platforms after closing, the asset is worth nothing to the buyer, the same logic that sinks a manufacturing-subsidiary sale without a long-term supply agreement. That is a precondition for the ~W310.7bn estimate above, not a footnote to it. No secured supply means the comp-based price does not hold, so in an actual negotiation this agreement becomes the variable that decides the final number.

**Spillover and FCFE impact.** Two precedents inform how a sale might hit the remaining business. Shiseido sold its Personal Care division, Tsubaki, Senka, to CVC Capital for $1.5bn in 2021, close in scale and logic to this case, shedding a lower-margin, non-core business worth about 15% of revenue to focus on higher-margin skincare. Its operating margin still fell, from 10.2% to 6.2% the following year, not because the sale failed but because COVID-driven demand collapse and reinvestment costs swamped the structural improvement inside one fiscal year. Natura & Co's 2023 sale of Aesop for $2.6bn tells a different story. Gross margin rose 410bp and EBITDA margin rose 310bp the same year, and net debt to EBITDA swung from 3.5x to a net cash position. But Aesop was a Star sold to fix a balance sheet, not a Dog sold for portfolio reasons, and the margin gain reflects several initiatives firing at once. Shiseido is the closer match here, on scale and on logic. Its lesson stands regardless of how sound the structural argument sounds. A shock like COVID, or reinvestment costs, can bury that effect inside a single fiscal year. Assuming near-term margin improvement after this sale carries real risk.

On that basis, the FCFE recalculation captures only the certain, mechanical piece available this year, Greater China's CapEx requirement disappearing, and treats margin or spillover improvement as separate, unconfirmed upside. No region-level CapEx disclosure exists, so we approximate Greater China's CapEx as its 12.05% share of consolidated revenue applied to FY2025 net CapEx. Strip that W75.4bn out of NCE, hold NI, PSI, and the change in working capital fixed, and FCFE rises from W232,734mm to W239,822mm. Ke and g_NI, the same inputs as the Absolute Valuation subsection's FCFE model, move only with NI and dividends, so neither shifts. The entire VPS move comes off the CapEx line alone.

| | Base (consolidated, incl. Greater China) | Pro-forma (Greater China sold) |
|---|---|---|
| NCE (KRW mm) | 62,574 | 55,035 |
| FCFE (KRW mm) | 232,734 | 239,822 |
| VPS | W70,185 | W72,322 (+3.0%) |

Assume the sale proceeds go entirely to shareholders and W5,317 per share gets added, bringing the combined figure to W77,639. The gap to the current price of W132,800 narrows from −47.1% to −41.5%. That gap still runs large, so this restructuring on its own does not flip the Absolute Valuation subsection's SELL to HOLD. What it does show is a directional improvement built on a mechanical effect, not a hope, with room for more if Amorepacific handles the margin transition better than Shiseido did.

*Caveats: Greater China's CapEx is a revenue-share proxy, not a disclosed figure. The combined per-share estimate assumes full distribution of sale proceeds to shareholders. Domestic segment data stops at FY2024 due to the FY2025 disclosure reclassification, which does not affect the Greater China conclusion.*

*Source files: `amore_bcg_matrix.py` → `amore_bcg_matrix.csv`, `amore_bcg_matrix.png`; `amore_dog_divestiture_valuation.csv`; `amore_dog_buyer_scorecard.csv`; `amore_dog_fcfe_impact.py` → `amore_dog_fcfe_impact.csv`*

## (2) Financial Policy Risk: Reinvestment Below the Cost of Capital

The Absolute Valuation subsection showed Amorepacific's five-year average ROE, 3.79%, running well below its cost of equity of 8.19%, and its ROC, 3.54%, below an 8.00% WACC. Both spreads sit near −4.4pp. Over the same stretch the company kept 62.87% of net income rather than paying it out. That negative spread is not a one-year accident. It is a capital allocation choice the company makes over and over, every year. FY2025 retained earnings alone came to about W148.2bn, money going back into the business at a 3.79% return when shareholders require 8.19%.

This is a different problem from the SELL conclusion in Absolute Valuation. That conclusion came from asking whether the market's price is too rich for the cash flows Amorepacific already generates. This section asks something else. Where does the company put the money it earns every year? Over the past five years, more than half of it has gone into reinvestment that destroys value.

The BCG analysis in the Operational Risk subsection above also shows this reinvestment efficiency is not uniform across segments. Western and Other Asia sit in the Star quadrant, plausibly earning above the cost of capital. Greater China sits in the opposite quadrant, Dog. The Greater China sale proceeds, about W310.7bn, become a test of whether management fixes this. Redeploy them into Western and Other Asia expansion and the reinvestment logic holds up. Pay them out to shareholders and at least the five-year negative spread stops compounding. Either way, the Greater China business as it stands needs to go.

| Metric | 5-yr avg | Benchmark | Spread |
|---|---|---|---|
| ROE (controlling) | 3.79% | Ke 8.19% | −4.40pp |
| ROC | 3.54% | WACC 8.00% | −4.46pp |
| Retention ratio | 62.87% | — | — |
| FY2025 retained NI | W148.2bn | — | — |

*Source: derived from the Absolute Valuation subsection's existing outputs (`amore_valuation.py`), no new data collection.*

## (3) Qualitative Industry and Macro Risk

This section draws on five consecutive years of DART annual-report MD&A, Section IV, Management's Discussion and Analysis, FY2021 through FY2025. Not a single snapshot, but a running record of the reasons the company itself gave, year by year, for its own results.

**Greater China's weakness reads as structural, not cyclical, across five separate management narratives.** FY2022 blamed COVID's resurgence and China's zero-COVID policy for a China revenue decline past 30%. FY2023 cited brand renewal, offline-store efficiency, and channel inventory reduction for a mid-20s percent decline, a different cause, a similar size. FY2024 reported another mid-20s percent decline, this time from e-commerce restructuring and store-count adjustments, though Asia overall fell only 7% as Japan and other Asian markets cushioned it. That year's filing carries the clearest admission. Management wrote directly that it was lowering its dependence on the Greater China market while pushing into India, Turkey, and other emerging markets. FY2025 finally reported a China turnaround, but the filing credits a low base from the prior year's restructuring and structural health improvement, not demand recovery. Five years, five different explanations, all pointing to the same place. That independently backs the BCG conclusion in the Operational Risk subsection above, and it comes from the company's own account, not our numbers.

**Currency exposure grew alongside the overseas revenue share.** The won weakened against the dollar every year in this window, from W1,185.5 in FY2021 to W1,470.0 in FY2024, a cumulative depreciation near 24%. Overseas revenue climbed from 37.9% of the total in FY2024 to 44.9% in FY2025. A bigger share of consolidated results now rides on a currency the company does not control.

**Competitive intensity shows up as a constant across all five filings, not a single year's complaint.** Every MD&A from FY2021 to FY2025 repeats some version of the same warning, fast-changing consumer preferences, a steady stream of new indie brands built on emotional marketing and content collaborations, rising interest in dermo-cosmetics, men's grooming, and clean beauty. What matters is that management flags this every single year without ever describing a durable response beyond another round of new-product investment.

**The offsetting growth is concentrated, not broad.** Western revenue growth accelerated sharply after the COSRX acquisition, from 83% in FY2023 to more than tripling in EMEA by FY2024, and the FY2025 filing credits that momentum specifically to COSRX's RX line and hair-category expansion, not the legacy prestige brands. Industrywide, Korean cosmetics exports crossed $10bn for the first time in FY2024, a K-beauty tailwind lifting the whole sector. Within Amorepacific's own portfolio, though, growth sits in COSRX and the Star-quadrant regions identified above, not spread across the legacy brands. The parts of the business carrying growth right now are the newest, untested through a full cycle. The parts with the longest track record, Luxury and the China business built on it, are moving the other way, down.

*Source: `[아모레퍼시픽]사업보고서(2022.03.16~2026.03.18).pdf`, Section IV, FY2021–FY2025.*

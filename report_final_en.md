# Valuation

We value Amorepacific through three lenses: absolute valuation (DDM/FCFE/FCFF) against the company's own five-year trailing fundamentals, relative valuation against 25 peers facing the same industry conditions, and a brand-equity comparison against APR that isolates what the market pays for brand power specifically. Each subsection answers a different question, and where their conclusions diverge turns out to matter as much as where they agree.

## (1) Absolute Valuation (DDM / FCFE / FCFF)

All three models use a one-stage (stable-growth) framework, holding Amorepacific's five-year historical averages constant going forward. This is the methodology the assignment requires. Cost of equity comes from CAPM. Beta relevers Damodaran's global unlevered beta for the Household Products industry to Amorepacific's own controlling-interest debt ratio, then applies Korea's equity risk premium. WACC combines this cost of equity with an after-tax cost of debt, derived by mapping the CP A1 credit rating to a synthetic-rating spread table. None of the three models assumes growth externally; each derives it endogenously. The equity-value models apply ROE × retention ratio; FCFF applies ROC × reinvestment rate.

![DuPont decomposition](amore_dupont.png)

| Model | FY2025 Base Cash Flow (KRW mm) | Equity Value (KRW mm) | Value Per Share | vs. Current Price¹ | Verdict |
|---|---|---|---|---|---|
| DDM | D0 = 85,508 | 1,506,854 | W25,786 | −80.6% | SELL |
| FCFE | 232,734 | 4,101,317 | W70,185 | −47.1% | SELL |
| FCFF | 251,421 | 5,678,199 | W97,170 | −26.8% | SELL |

¹ Current price: W132,800 (090430 KS, live).

All three models point the same direction, but a gap of about W27,000 shows up between FCFE and FCFF. Because the retention ratio runs at 63%, D0 reflects only a fraction of FCFE. So DDM's W25,786 is an underestimate — a floor, not a central estimate. The difference between FCFE and FCFF comes from the two models being capitalized at different growth rates and discount rates. FCFE capitalizes at 1/(Ke − g_NI) = 1/(8.19% − 2.38%) ≈ 17.2x. FCFF capitalizes at 1/(WACC − g_EBIT) = 1/(8.00% − 3.28%) ≈ 21.2x. The FCFF multiple runs about 23% larger than FCFE's before debt or cash enters the picture. That's because g_EBIT (ROC × reinvestment rate, 3.28%) exceeds g_NI (ROE × retention, 2.38%), while WACC sits slightly below Ke. The gap comes from the growth-rate and discount-rate combination, not from capital structure. PSI running under 6% is a separate fact: it means the step converting enterprise value to equity value (adding cash, subtracting debt) moves the number by only a small amount.

Two data checks worth flagging behind these averages. Dividends did not grow smoothly: they rose steadily from W31.1bn (2006) to a peak of W109.0bn (2016), then fell for four straight years to W54.9bn (2020) before recovering to W85.5bn (2025). That decline lines up exactly with the post-THAAD China collapse already discussed above, so it corroborates rather than undermines the five-year-average approach. Separately, FY2024 FCFE was actually negative (−W92.1bn on a COSRX-gain-adjusted basis), not because of higher CapEx but because ΔNWC swung sharply positive (W187.4bn) as COSRX's inventory and receivables entered full consolidation. NCE itself peaked in FY2023 and has fallen every year since. FY2025, the base year this model uses, is unaffected, but the five-year average smooths over a genuinely volatile path.

The common driver behind the undervaluation in all three models is the growth input, not the discount rate. Ke (8.19%) and WACC (8.00%) are typical for a Korean consumer staples company. Growth is different: five-year average ROE of 3.79% and ROC of 3.54% sit at about a fifth of pre-2017 levels. This traces to the collapse in Greater China demand after THAAD. The DuPont decomposition (consolidated basis) shows the drop split almost evenly between margin and turnover: net margin fell from 11.1% to 6.6%, and asset turnover fell from 1.18x to 0.69x, both down about 41%, while leverage barely moved (1.35x to 1.25x). Neither has reversed. Under the status-quo assumption, this impaired profitability carries forward unchanged. The market's actual price exceeds all three models, which reads as the market pricing in an ROE and ROC recovery that the trailing five-year average does not yet show.

![ROC and reinvestment rate](amore_roc_rr.png)
![FCFF time series](amore_fcff.png)

**Recommendation: SELL (status-quo basis).** The three models span W25,786 to W97,170 and should be read as a range, not a single point estimate. As Investment Risks covers further, this conclusion requires ROE and ROC to normalize at their past five-year average. If the COSRX acquisition and premiumization strategy actually push ROE and ROC above that five-year average, this SELL call no longer holds.

Additional supporting exhibits:

![Debt / Invested Capital (PSI)](amore_psi.png)
![Net CapEx and working capital as % of sales](amore_nce_nwc.png)
![Net income, dividends, and ROE](amore_ni_div_roe.png)

*Source files: `amore_panel.csv`, `amore_constants.py`, `amore_ddm_final.py` → `amore_ddm_final_result.csv`; `amore_valuation.py`*

## (2) Relative Valuation (Peer Multiples + PB~E(ROE) Regression)

We analyze 25 of the 26 peers the Industry Overview section defines, excluding Natura. Natura delisted from the NYSE in February 2024, so it has no FY2024-2025 data and no current market cap to compute. Thirteen of the 25 are KOSPI-listed. The KOSPI index itself runs close to 40% semiconductor-weighted, and its swings, plus the broader "Korea discount," reflect that cyclicality more than any single non-tech constituent's fundamentals. To the extent this compresses Korean peer multiples for reasons unrelated to Amorepacific's own business, it could make Amorepacific look fairer-valued against the blended peer set than it would against a purely global one.

For each peer, we compute P/E, P/B, and EV/EBITDA on an FY2025 basis (FY2024 for e.l.f. Beauty), remove extreme values, then winsorize at the 1st and 99th percentiles. We use each peer's five-year average ROE (net income ÷ prior-year-end equity) as the expected-ROE variable in a regression of winsorized P/B on winsorized expected ROE. The 13 Korean peers report under K-IFRS and the 12 US peers under US GAAP, and the two are not fully interchangeable. Lease accounting is the main practical gap for this set: post-2019, IFRS 16 strips lease cost out of EBITDA entirely (split into depreciation and interest), while ASC 842 often leaves operating-lease expense sitting above the EBITDA line, so store-heavy K-IFRS reporters can show mechanically lower EV/EBITDA than equivalent US GAAP peers. P/E, P/B, and EV/Sales are comparatively more robust to this.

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

The simple multiple comparison above uses trading multiples: Amorepacific's actual observed P/E, P/B, and EV/EBITDA set against peers' actual observed values. This regression is closer to a justified multiple, the fundamentals-implied multiple a closed-form model like Justified P/B = (ROE − g)/(Ke − g) would produce for a single company, except we derive it empirically from the cross-sectional ROE~P/B relationship across peers rather than from a closed-form formula, then apply it to Amorepacific's own ROE.

The first regression, run on the 13 peers with both values available, gave PB = 1.499 + 7.260 × E(ROE), adjusted R² 0.461, RMSE 2.578. That RMSE is too large relative to a P/B scale clustered around 1-2. The cause traced to one peer: APR. Even winsorized, APR's P/B sits near 13.3, completely separate from the rest of the peers (mostly 1-5), so the regression line was effectively being driven by that single point. APR is already treated as its own brand-premium case study in Section (3), so we exclude it here rather than treat it as an ordinary peer.

**PB = 1.415 + 3.766 × E(ROE), N=12, adjusted R² 0.495, coefficient p-value 0.006, RMSE 1.217.**

Excluding APR cut the sample from 13 to 12, but RMSE dropped from 2.578 to 1.217 — more than half — while adjusted R² improved from 0.461 to 0.495. Removing one observation and getting better explanatory power at the same time means that one observation was distorting the relationship itself.

Amorepacific's own winsorized expected ROE is 3.76%. This is the five-year average NI ÷ prior-year-end equity, excluding the FY2024 COSRX step-acquisition remeasurement gain (W419.2bn), defined the same way as in the Absolute Valuation subsection. Plugging this into the new regression gives a predicted P/B of 1.56. Actual winsorized P/B is 1.27 — a residual of −0.29, comfortably inside the ±1 RMSE band.

RMSE of 1.217 is still not small relative to the P/B scale. But it now reflects the normal dispersion of the 12 remaining peers rather than distortion from a single one, and the ±1 RMSE range is far narrower than before (about 5 points), so discriminatory power has genuinely improved. Some possibility of modest mispricing in either direction remains, so the HOLD conclusion below rests on this regression together with the three multiples above (25 peers, P25-P75 bands), not on the regression alone.

![P/B vs 5yr average ROE regression](amore_relval_pb_roe_scatter_regression.png)

**Recommendation: HOLD.** The three multiples and the improved ROE regression all point the same way. Amorepacific sits inside its peers' normal range — a milder conclusion than the Absolute Valuation subsection's SELL. The two conclusions don't contradict each other. The Absolute Valuation subsection asks whether the current price is justified by Amorepacific's own past fundamentals. This section asks whether Amorepacific trades expensive relative to peers facing the same China slowdown and margin pressure. Both questions come back "no." The two sections reaching different conclusions isn't a contradiction — it means the post-COVID China slowdown has pressed down valuations across Korean and global cosmetics, not just Amorepacific.

*Source files: `amore_relative_valuation.py`, `amore_relval_cross_sectional_multiples.csv`, `amore_relval_summary_stats_raw.csv`, `amore_relval_summary_stats_winsorized.csv`, `amore_relval_simple_judgment.csv`, `amore_relval_peer_with_roe.csv`, `amore_relval_pb_on_roe_regression.csv`, `amore_relval_final_regression_judgment.csv` (updated 2026-08: target ROE recalculated excluding the COSRX remeasurement gain; APR excluded from the regression, N=13→12, RMSE 2.578→1.217, adjusted R² 0.461→0.495)*

## (3) Brand Equity, Amorepacific vs. APR

We build the generic baseline from the 24 companies in the Industry Overview section's 26-company universe, excluding Amorepacific and APR. Their median EV/Sales is 1.55x — the price the market pays for cosmetics revenue with no particular brand power attached. The brand premium the market pays is the difference between the generic baseline EV/Sales multiple (1.55x) applied to a company's own sales, and its actual enterprise value. This applies Damodaran's standard method for isolating brand value using a peer group.

![Brand equity, EV/Sales comparison](amore_brand_equity_ev_sales.png)

| | Sales (KRW mm) | Actual EV (KRW mm) | Actual EV/Sales | Implied No-Brand EV | Brand Equity |
|---|---|---|---|---|---|
| Amorepacific | 4,252,820 | 7,339,966 | 1.73x | 6,613,049 | **~W726.9bn** |
| APR | 1,527,345 | 8,747,367 | 5.73x | 2,374,991 | **~W6,372.4bn** |

APR's implied brand equity runs about nine times Amorepacific's, on roughly a third the revenue. Two things explain this. First, growth: APR's revenue grew more than 111% between FY2024 and FY2025, against 9.5% for Amorepacific over the same period. EV/Sales reflects growth expectations as much as brand power. Second is the absence of a brand premium. Amorepacific's own multiple (1.73x) barely clears the generic baseline (1.55x), and despite a portfolio spanning Sulwhasoo, Laneige, Innisfree, and now COSRX, the market prices it close to an unbranded cosmetics manufacturer. Whatever brand equity these houses built over decades, the market isn't currently paying for it. This points to the same place as the Absolute Valuation subsection's conclusion. That subsection explained the gap between the current price and DCF as the market pricing in an ROE/ROC recovery; this multiple analysis shows that premium isn't coming from brand value. In other words, what the market pays Amorepacific for isn't the brand — it's the expectation of an earnings recovery.

The DDM, FCFE, and FCFF models show the current price running ahead of past fundamentals. This section says the market assigns very little premium to Amorepacific's brand portfolio. A long-history prestige brand like Sulwhasoo is supposed to act as a moat that carries a company through cycles like this one. Failing to do so points to a risk: the brand may not actually be functioning as a buffer that protects pricing power during a downturn like the current one. We pick this up again in Investment Risks, alongside the COSRX-versus-legacy brand mix and the case for divesting the weakest division.

*Source files: `amore_brand_equity.py`, `amore_brand_equity_universe.csv`, `amore_brand_equity_result.csv`*

---

# Investment Risks

This section covers three risks to the investment thesis in Valuation above, spanning operations, finance, and industry-wide conditions. First, identifying the Dog division and assessing the case for its sale. Second, capital allocation and reinvestment discipline. Third, qualitative industry and macro risk drawn from five years of the company's own disclosures.

Before turning to portfolio risk, it helps to see how Amorepacific's 21 in-house brands sit relative to each other. We map each brand on two axes: average retail price (log scale, premium versus entry) and a channel score built from where each brand distributes, from classic channels like department stores and door-to-door sales on one end to progressive channels like Olive Young, Sephora, and cross-border e-commerce on the other. The resulting spread, from Sulwhasoo's department-store prestige positioning to entry-price mass brands sold through Daiso, is the portfolio this section's risk questions apply to.

![Brand portfolio positioning map](amore_brand_map.png)

## (1) Operational Risk: Portfolio Structure and the Case for Divesting Greater China

We classify Amorepacific's business segments on a BCG matrix — Star, Question Mark, Cash Cow, Dog. The goal is to identify which segment is dragging down the five-year average ROE and ROC (consolidated basis) modeled in the Absolute Valuation subsection. The growth axis uses each segment's revenue CAGR over the longest period disclosed on a consistent basis. The y-axis is each segment's share of total company revenue in the latest year with a consistent basis; at this level there's no external competitor-share data, so we use this as a proxy for relative market share. Domestic segments (Luxury, Premium, Daily Beauty) run FY2022 through FY2024. Starting with the FY2025 earnings release, this Luxury/Premium/Daily Beauty classification changed to a "Domestic (Pure Domestic)" and "Travel Retail & Cross-border" basis, and the table below covers only the years before that change. Overseas segments (Greater China, Other Asia, Western) run FY2023 through FY2025 on a consistent regional basis.

![BCG matrix by segment](amore_bcg_matrix.png)

| Segment | Window | CAGR | Revenue Share | Quadrant |
|---|---|---|---|---|
| Greater China | FY2023–FY2025 | −14.2% | 12.1% | Dog |
| Premium (Domestic) | FY2022–FY2024 | −13.1% | 11.3% | Dog |
| Luxury (Domestic) | FY2022–FY2024 | −7.5% | 31.8% | Cash Cow |
| Daily Beauty (Domestic) | FY2022–FY2024 | −4.3% | 10.0% | Dog |
| Other Asia | FY2023–FY2025 | +21.2% | 12.3% | Star |
| Western (Americas+EMEA) | FY2023–FY2025 | +60.5% | 20.5% | Star |

Three segments fall in the Dog quadrant, but only Greater China qualifies as a divestiture candidate. Premium and Daily Beauty are price-tier classifications mixing brands under separate legal entities — Laneige, Ryo, Illiyoon — so no one could trade "Premium" as a single business. Greater China, by contrast, runs as a single regional operation with its own store network, distribution infrastructure, and P&L, so it is structurally possible to sell to an outside buyer. Its decline is also the steepest of the three: from W696.2bn in FY2023 to W510.0bn in FY2024, recovering only slightly to W512.4bn in FY2025 — a figure the company itself attributes to a low base from the prior year's restructuring, not a genuine turnaround.

**Valuation.** A single-region carve-out can't support an independent cash-flow projection, so we use EV/Sales multiples instead of DCF. The relevant comparables aren't all 25 peers from the Relative Valuation subsection, but three names carrying documented China exposure right now, not just a low multiple. Nu Skin's mainland China revenue fell 24.5% in Q3 2024 and 21.1% in Q4. LG H&H, where China and duty-free together make up 46% of beauty revenue, posted an 8.8% revenue decline and a 65.4% profit decline in Q2 2025, citing China weakness directly. Yatsen owns Perfect Diary and sells almost entirely to Chinese consumers by construction, so its exposure needs no separate proof. Their multiples average 0.61x (Nu Skin 0.52x, Yatsen 0.64x, LG H&H 0.67x). Applying that average to Greater China's FY2025 sales (W512.4bn) implies an enterprise value near W310.7bn, ranging W265.8bn–W340.9bn. Amorepacific's own consolidated EV/Sales (1.73x, from the Brand Equity subsection) mixes in growing Western and Other Asia operations, so it's best read as a reference ceiling.

| Comparable | EV/Sales | Implied EV (KRW bn) |
|---|---|---|
| Nu Skin | 0.52x | 265.8 |
| Yatsen | 0.64x | 325.5 |
| LG H&H | 0.67x | 340.9 |
| **Average** | **0.61x** | **310.7** |

**Buyer.** Financial capacity offers little differentiation among buyers. Morgan Stanley PE, MBK Partners, KKR, and Hillhouse Capital could all absorb a deal this size without strain. The difference comes from synergy. Hillhouse Capital, a China-focused investor that already holds local beauty and retail platforms, can integrate Greater China's store network and distribution infrastructure directly, which gives it the strongest case for bidding above the pure comp-based price. KKR is the runner-up, on the strength of its Asian consumer deal experience. Morgan Stanley PE, a financial sponsor with no adjacent beauty portfolio, has the weakest synergy.

One structural constraint applies regardless of buyer. This sale transfers distribution and retail infrastructure, not brand IP. Without a contract guaranteeing continued supply of Amorepacific-branded product through the stores and platforms after the sale, the asset has no value to the buyer — the same logic behind why a manufacturing-subsidiary sale falls apart without a long-term supply agreement. This constraint is also a precondition for the sale price estimated above (~W310.7bn). If the buyer can't secure supply, the comp-based price itself doesn't hold, so in an actual negotiation, whether this agreement exists becomes the key variable determining the final sale price.

**Spillover and FCFE impact.** Two precedents inform how a sale might affect the remaining business. Shiseido sold its Personal Care division (Tsubaki, Senka) to CVC Capital for $1.5bn in 2021 — similar in scale and logic to this case, shedding a lower-margin, non-core business worth about 15% of revenue to focus on higher-margin skincare. Even so, Shiseido's operating margin fell from 10.2% to 6.2% the following year — not because the sale failed, but because COVID-driven demand collapse and reinvestment costs overwhelmed the structural improvement within a single fiscal year. Natura & Co's 2023 sale of Aesop ($2.6bn) shows a different outcome: gross margin rose 410bp and EBITDA margin rose 310bp the same year, and net debt/EBITDA swung from 3.5x to a net cash position. But Aesop was a Star sold to repair the balance sheet, not a Dog sold for portfolio reasons, and the margin gain reflects several initiatives running at once. Shiseido is the closer match on both scale and logic. As Shiseido shows, no matter how sound the structural-improvement logic is, an external shock like COVID or reinvestment costs can fully obscure that effect within a single fiscal year. Assuming near-term margin improvement after this sale therefore carries real risk.

On that basis, the FCFE recalculation reflects only the certain, mechanical effect available this year — Greater China's CapEx requirement disappearing — and leaves margin or spillover improvement as a separate, unconfirmed upside. There's no region-level CapEx disclosure, so we approximate Greater China's CapEx using its share of consolidated revenue (12.05%) applied to FY2025 net CapEx. Removing this W75.4bn from NCE, while holding NI, PSI, and the change in working capital fixed, raises FCFE from W232,734mm to W239,822mm. Ke and g_NI (the same inputs as the FCFE model in the Absolute Valuation subsection) move only with NI and dividends, so they don't change, and the entire VPS shift comes from the CapEx line.

| | Base (consolidated, incl. Greater China) | Pro-forma (Greater China sold) |
|---|---|---|
| NCE (KRW mm) | 62,574 | 55,035 |
| FCFE (KRW mm) | 232,734 | 239,822 |
| VPS | W70,185 | W72,322 (+3.0%) |

Assuming full distribution of the sale proceeds to shareholders adds W5,317 per share, bringing the combined figure to W77,639. The gap to the current price (W132,800) narrows from −47.1% to −41.5%. A large gap remains, so this restructuring alone doesn't move the Absolute Valuation subsection's SELL call to HOLD. What it shows is a directional improvement grounded in a mechanical effect rather than a hope, with further upside if Amorepacific manages the margin transition better than Shiseido did.

*Caveats: Greater China's CapEx is a revenue-share proxy, not a disclosed figure. The combined per-share estimate assumes full distribution of sale proceeds to shareholders. Domestic segment data stops at FY2024 due to the FY2025 disclosure reclassification, which does not affect the Greater China conclusion.*

*Source files: `amore_bcg_matrix.py` → `amore_bcg_matrix.csv`, `amore_bcg_matrix.png`; `amore_dog_divestiture_valuation.csv`; `amore_dog_buyer_scorecard.csv`; `amore_dog_fcfe_impact.py` → `amore_dog_fcfe_impact.csv`*

## (2) Financial Policy Risk: Reinvestment Below the Cost of Capital

The Absolute Valuation subsection showed Amorepacific's five-year average ROE (3.79%) running well below its cost of equity (8.19%), and its ROC (3.54%) below WACC (8.00%). Both spreads sit near −4.4pp. Over the same period the company retained 62.87% of net income rather than paying it out. That means this negative spread isn't a one-year accident — it's a capital allocation decision the company makes repeatedly, every year. FY2025 retained earnings alone came to about W148.2bn. This money is being reinvested at the five-year average return (3.79%), below what shareholders require (Ke, 8.19%).

This is a different problem from the Absolute Valuation subsection's SELL conclusion. That conclusion came from asking whether the current price the market sets is too expensive relative to the cash flows Amorepacific already generates. This section asks a different question: where is the company putting the money it earns each year? The past five years show more than half of it being reinvested in a value-destroying direction.

The BCG analysis in the Operational Risk subsection above also shows this reinvestment efficiency isn't uniform across segments. Western and Other Asia sit in the Star quadrant, plausibly earning above the cost of capital, while Greater China sits in the opposite, Dog quadrant. The Greater China sale proceeds (~W310.7bn) will be a test of management's ability to fix this. Redeploying them into Western/Other Asia expansion continues the reinvestment logic; paying them out to shareholders at least puts a brake on a spread that's been negative for five straight years. Either way, the current Greater China business needs to go.

| Metric | 5-yr avg | Benchmark | Spread |
|---|---|---|---|
| ROE (controlling) | 3.79% | Ke 8.19% | −4.40pp |
| ROC | 3.54% | WACC 8.00% | −4.46pp |
| Retention ratio | 62.87% | — | — |
| FY2025 retained NI | W148.2bn | — | — |

*Source: derived from the Absolute Valuation subsection's existing outputs (`amore_valuation.py`), no new data collection.*

## (3) Qualitative Industry and Macro Risk

This section draws on five consecutive years of DART annual-report MD&A (Section IV, Management's Discussion and Analysis), FY2021 through FY2025 — not a single snapshot, but a running record of the reasons the company gave, year by year, for its own results.

**Greater China's weakness reads as structural, not cyclical, across five separate management narratives.** FY2022 pointed to COVID's resurgence and China's zero-COVID policy for a China revenue decline exceeding 30%. FY2023 cited brand renewal, offline-store efficiency, and channel inventory reduction for a mid-20s percent decline — a different stated cause, a similar magnitude. FY2024 again reported a mid-20s percent decline, this time from e-commerce channel restructuring and store-count adjustments, though Asia overall fell only 7% as Japan and other Asian markets cushioned the drop. That year's filing contains the clearest admission: management wrote directly that it was "lowering its dependence on the Greater China market" while actively developing emerging markets like India and Turkey. FY2025 finally reported a China turnaround, but the filing itself attributes this to a low base from the prior year's restructuring and "structural health improvement" — not to demand recovery. Five years, five different explanations, pointing to the same place. This independently supports the BCG conclusion in the Operational Risk subsection above, coming from the company's own qualitative account rather than our numbers.

**Currency exposure grew alongside the overseas revenue share.** The won weakened against the dollar every year in this window, from W1,185.5 in FY2021 to W1,470.0 in FY2024, a cumulative depreciation near 24%. Overseas revenue grew from 37.9% of the total in FY2024 to 44.9% in FY2025, so a larger share of consolidated results now depends on a currency the company doesn't control.

**Competitive intensity shows up as a constant across all five filings, not a single year's complaint.** Every MD&A from FY2021 to FY2025 repeats some version of the same warning: fast-changing consumer preferences, a steady stream of new indie brands built on emotional marketing and content collaborations, and rising interest in dermo-cosmetics, men's grooming, and clean beauty. What matters is that management flags this every year without describing a durable response beyond continued new-product investment.

**The offsetting growth is concentrated, not broad.** Western revenue growth accelerated sharply after the COSRX acquisition, from 83% in FY2023 to more than tripling in EMEA by FY2024, and the FY2025 filing explicitly credits that momentum to COSRX's "RX" line and hair-category expansion, not the legacy prestige brands. Industrywide, Korean cosmetics exports crossed $10bn for the first time in FY2024, a K-beauty tailwind. But within Amorepacific's own portfolio, growth concentrates in COSRX and the Star-quadrant regions identified in the Operational Risk subsection above, not across the legacy brand portfolio. The parts of the business carrying growth right now are the newest, not yet tested through a full cycle; the parts with the longest track record — Luxury, and the China business built on it — are moving the opposite direction, downward.

*Source: `[아모레퍼시픽]사업보고서(2022.03.16~2026.03.18).pdf`, Section IV, FY2021–FY2025.*

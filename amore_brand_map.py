"""
=============================================================================
 Amorepacific Corporation (090430) -- Brand Positioning Map
=============================================================================
Reproduces the EL 10-K brand-map exercise (Premium/Entry x Classic/Progressive)
for AP Corp's own directly-run brand portfolio, using the user-compiled
Brand map_Amore CORP.xlsx (hero SKUs + prices + channels sourced from
2021-2026 quarterly IR decks).

Unlike EL's map (a company-disclosed subjective self-assessment), this map
is ANALYST-CONSTRUCTED (INFERRED):
  - Y axis (Premium <-> Entry): objective -- log(mean USD price) across each
    brand's recorded hero SKUs (KRW/GBP converted to USD at fixed approx
    rates; this is a relative-positioning aid, not a live FX rate).
  - X axis (Classic <-> Progressive): a channel-mix proxy. Each hero SKU's
    "주력 채널" is scored +1 (digital-native/global-trend channel: Amazon,
    TikTok Shop, Qoo10, Tmall, Sephora, KICKS, Space NK, Olive Young,
    multi-brand shop, official online store, cross-border online) or -1
    (heritage/legacy-format channel: department store, door-to-door/New
    Commerce, Aritaum single-brand stores, limited-luxury drops), 0 for
    neutral/omni (온/오프라인, 옴니채널, Daiso). A brand's score is the mean
    across all its recorded channel mentions.
This is a proxy, not a consumer-perception survey -- treat as INFERRED.
=============================================================================
"""

import re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from adjustText import adjust_text
matplotlib.rcParams["font.family"] = "Malgun Gothic"
matplotlib.rcParams["axes.unicode_minus"] = False

SRC = "Brand map_Amore CORP.xlsx"
FX_TO_USD = {"KRW": 1 / 1380, "USD": 1.0, "GBP": 1.27, "CNY": 1 / 7.2}

# Manual price override where the price cell is not a clean "CUR amount" token
PRICE_OVERRIDES = {
    ("B.Ready", "Prep by B.Ready (라인, 총 6 종)"): "KRW 5,000",
}

# B.Ready's own-brand lip balm and its Daiso sub-line "Prep by B.Ready" sit
# at very different price points (10,000 vs ~5,000 KRW) and channels
# (Olive Young vs Daiso) -- user split these into two separate map entries
# rather than averaging them into one misleading "B.Ready" point.
BRAND_RENAME_BY_SKU = {
    ("B.Ready", "Prep by B.Ready (라인, 총 6 종)"): "Prep by B.Ready",
}
EXCLUDE_BRANDS = ["Vital Beautie"]  # user decision: drop from this map

## Scored as PROGRESSIVE only when the channel itself is a third-party,
## trend-curated / viral-discovery platform (Olive Young, Amazon bestseller
## rankings, TikTok Shop, Qoo10 awards, Sephora/KICKS/Space NK multi-brand
## specialty, Tmall/Rakuten/@cosme regional trend platforms). A brand's own
## official store/app ("공식몰", generic "온라인") is table stakes for every
## brand today and is NOT treated as a positioning signal -- left neutral.
PROGRESSIVE_CHANNELS = [
    "amazon", "tiktok", "qoo10", "tmall", "sephora", "kicks", "space nk",
    "olive young", "멀티브랜드숍", "mbs", "크로스보더", "rakuten", "apac",
    "new commerce", "@cosme",
]
CLASSIC_CHANNELS = ["백화점", "방문판매", "aritaum", "럭셔리 한정"]
# neutral / not scored: 온/오프라인, 옴니채널, 온라인(자사몰), 공식몰, daiso
# (value-format, not a classic-vs-progressive image signal)

df = pd.read_excel(SRC)
df = df.dropna(subset=["brand", "price"]).copy()
df = df[df["brand"].str.strip() != ""]


def parse_price_usd(row):
    text = row["price"]
    key = (row["brand"], row["hero_SKU"])
    if key in PRICE_OVERRIDES:
        text = PRICE_OVERRIDES[key]
    if not isinstance(text, str):
        return np.nan
    m = re.search(r"(KRW|USD|GBP|CNY)\s*([\d,]+(?:\.\d+)?)", text)
    if not m:
        return np.nan
    cur, amt = m.group(1), float(m.group(2).replace(",", ""))
    return amt * FX_TO_USD[cur]


def channel_score(channel_text):
    if not isinstance(channel_text, str):
        return []
    tokens = re.split(r"[/,]", channel_text)
    scores = []
    for t in tokens:
        t_norm = t.strip().lower()
        if not t_norm:
            continue
        if any(k in t_norm for k in PROGRESSIVE_CHANNELS):
            scores.append(1)
        elif any(k in t_norm for k in CLASSIC_CHANNELS):
            scores.append(-1)
        else:
            scores.append(0)
    return scores


df["price_usd"] = df.apply(parse_price_usd, axis=1)
df["chan_scores"] = df["주력 채널"].apply(channel_score)

df["brand_effective"] = [
    BRAND_RENAME_BY_SKU.get((b, sku), b) for b, sku in zip(df["brand"], df["hero_SKU"])
]
df = df[~df["brand_effective"].isin(EXCLUDE_BRANDS)]

rows = []
for brand, g in df.groupby("brand_effective"):
    prices = g["price_usd"].dropna()
    all_scores = [s for lst in g["chan_scores"] for s in lst]
    if prices.empty or not all_scores:
        print(f"  SKIP {brand}: prices={len(prices)}, channel_scores={len(all_scores)}")
        continue
    rows.append({
        "brand": brand,
        "price_usd": prices.mean(),
        "n_sku_priced": len(prices),
        "classic_progressive": np.mean(all_scores),
        "n_channel_mentions": len(all_scores),
    })

pos = pd.DataFrame(rows).sort_values("price_usd", ascending=False)
print(pos.round(2).to_string(index=False))
pos.to_csv("amore_brand_map_coords.csv", index=False, encoding="utf-8-sig")

# ---------------------------------------------------------------------------
# Plot
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(13, 10))

x = pos["classic_progressive"]
y = np.log10(pos["price_usd"])

ax.scatter(x, y, s=45, color="#3b6e8f", zorder=3)

texts = [
    ax.text(xi, yi, name, fontsize=10.5, fontweight="bold", zorder=4)
    for xi, yi, name in zip(x, y, pos["brand"])
]
adjust_text(
    texts, x=x.values, y=y.values, ax=ax,
    arrowprops=dict(arrowstyle="-", color="#999999", lw=0.7),
    expand=(1.3, 1.6), force_text=(0.4, 0.6), force_points=(0.3, 0.5),
)

ax.axhline(np.log10(pos["price_usd"]).mean(), color="grey", lw=0.6, ls="--")
ax.axvline(0, color="grey", lw=0.6, ls="--")

yticks = [1, 3, 10, 30, 100, 300, 750]
ax.set_yticks([np.log10(v) for v in yticks])
ax.set_yticklabels([f"${v}" for v in yticks])

ax.set_xlim(-1.3, 1.3)
ax.set_xlabel("<-- Classic / Heritage channel        Digital-native / Trend-led channel -->", fontsize=11)
ax.set_ylabel("Entry Price Point <--   mean hero-SKU price (log, USD)   --> Premium", fontsize=11)
ax.set_title(
    "Amorepacific Corp (090430) -- Brand Positioning Map (analyst-constructed, INFERRED)\n"
    "Source: hero SKUs from 4Q21-2Q26 IR decks, user-compiled (Brand map_Amore CORP.xlsx)",
    fontsize=12,
)

plt.tight_layout()
plt.savefig("amore_brand_map.png", dpi=150)
plt.close(fig)
print("\nSaved amore_brand_map.png and amore_brand_map_coords.csv")

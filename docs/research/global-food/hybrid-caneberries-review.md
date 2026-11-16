# Hybrid Caneberries Crop Knowledge Review (`w1-c2-brambles-ribes`)

- **Score (`I/S/F/C/Q/T/D/G/O/N`):** `4/4/4/4/3/4/4/4/4/4`
- **Primary OKF files:**
  - `skills/steelthumb-almanac/references/crops/hybrid-caneberries.md`
  - `skills/steelthumb-almanac/references/procedures/establish-hybrid-caneberries.md`
  - `skills/steelthumb-almanac/references/procedures/prune-and-train-hybrid-caneberries.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-hybrid-caneberries.md`
  - `skills/steelthumb-almanac/references/sources/hybrid-caneberries-research.md`

## Narrative Walk

The Hybrid Caneberries package separates true interspecific trailing *Rubus* hybrids (Loganberry, Boysenberry, and Tayberry) from `'Marion'` (botanically a `'Chehalem' × 'Olallie'` trailing blackberry carrying introgressed red-raspberry ancestry), keeping horticultural grouping explicit without erasing botanical pedigree (`Du, Finn & Qian 2010`, `UC ANR`, `GRIN #32482`). Management instructions consistently isolate these long trailing crown-only biennials from both erect/semi-erect blackberries (summer-tipped, root-suckering) and raspberries (core-free hollow detachment).

Establishment captures PNW two-wire spacing (`4–6 ft` in-row, split by Boysenberry `4 ft` vs. Marionberry `5–6 ft`) alongside wider UK RHS horizontal fan walls (`2.4–3 m`), pre-plant sulfur/lime timing to `pH 5.6–6.5`, raised beds against *Phytophthora*, and the critical `3–5 year` Solanaceae/strawberry isolation window for *Verticillium*-prone Boysenberry. Training & pruning contrasts mild maritime August–September post-harvest wire tying against cold-zone late-February un-mulching (`5–13 °F` winter cane limit), bans summer primocane topping (`Ask Extension #439387`, `OSU EC 1303`), and highlights canopy separation (fan V-center vs. row-floor bundle) plus `CSU #762`'s cold-site translocation caveat against immediate rust sanitation (`UC IPM`, `RHS`). Harvest specifies cultivar-by-cultivar color shifts (`claret-red` Logan, `4 cm purple-red` Tay, `dull maroon-black` Boysen, `charcoal-black` Marion), receptacle-in removal, `2-day` SWD harvest intervals, and the short `2–3 day` fresh window at `31–32 °F` (`SP768-F`).

## Rubric Evaluation (`a`–`j`)

| Code | Dimension | Rating | Notes |
| :---: | :--- | :---: | :--- |
| `a / I` | Identity & Scope | **4** | Cleanly partitions Loganberry, Boysenberry, and Tayberry interspecific hybrids from `'Marion'` trailing blackberry pedigree (`Du et al. 2010`), plus preserves `RHS`/`WSU Skagit` vs. `WSU Ch. 9` `'Tayberry'` thorniness discrepancy. |
| `b / S` | Structure & Navigation | **4** | Hub-and-spoke layout with `establish`, `prune-and-train`, `harvest`, and `sources` files, complete `applies_to` visibility, and clear cross-links to `blackberry` and `raspberry`. |
| `c / F` | Factuality & Grounding | **4** | Every claim mapped strictly to 26 HTTP 200 verified USDA-ARS, university extension, UK RHS, IPM, and postharvest PDFs/pages. |
| `d / C` | Coverage Across Lifecycle | **4** | Covers site rotation, soil pH/raised beds, Year-1 bundling, trellis wire configurations, biennial cane separation, winter protection, diagnostics, and cold chain. |
| `e / Q` | Quantitative Precision | **3** | Strong quantified targets (`pH 5.6–6.5`, `3–5 yr` *Verticillium* gap, `4–6 ft` / `2.4–3 m` spacing, `5–13 °F` winter injury, `8–12` canes, `2-day` pick, `31–32 °F` `2–3 d`), though cultivar-level Brix/acid and Tayberry/Loganberry-specific storage days remain thinly documented. |
| `f / T` | Training & Lifecycle Mechanics | **4** | Explains crown-only trailing primocanes, no-summer-tipping rule, alternate-side/central-V fans, row-floor winter mulch, and disease vs. carbohydrate-translocation floricane removal. |
| `g / D` | Diagnostics & IPM Triage | **4** | Separates redberry mite (hard sour vivid-red drupelets) from sunscald, cane & leaf rust (floricane pustules) from systemic orange rust (spindly primocanes), SWD monitoring, and *Verticillium*. |
| `h / G` | Geography & Climate Qualification | **4** | Explicitly bounds unprotected production to maritime PNW/UK/coastal CA (`~10 °F` injury limit) while contrasting cold-region ground overwintering and `PSU` eastern marginality. |
| `i / O` | OKF v0.2 Conformance | **4** | Quoted YAML ontology `'0.2'`, matched claim `<a id>` anchors, synchronized `sources[]` / footnotes, valid `quantity` schemas, and clean relative internal links. |
| `j / N` | Next Actions & Gap Clarity | **4** | Separates missing fresh shelf-life data for Loganberry/Tayberry and Zone 5–6 covered winter trial yields cleanly for future work. |

## Validation & Remaining Research Gaps

- **Pending checks:** `audit_crop.py blackberry hybrid-caneberries gooseberry jostaberry` and bundle conformance checks run after completing all cluster slugs.
- **Remaining gaps:** Missing postharvest storage-duration trials specifically isolating fresh Tayberry and Loganberry (`Boysenberry` = `2–3 days` baseline in `SP768-F`), Zone 5–6 protected overwintering yield data, and quantitative cultivar harvest Brix/acidity thresholds.

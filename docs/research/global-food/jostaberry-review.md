# Jostaberry Crop Knowledge Review (`w1-c2-brambles-ribes`)

- **Score (`I/S/F/C/Q/T/D/G/O/N`):** `4/4/4/4/3/4/4/4/4/4`
- **Primary OKF files:**
  - `skills/steelthumb-almanac/references/crops/jostaberry.md`
  - `skills/steelthumb-almanac/references/procedures/establish-jostaberry.md`
  - `skills/steelthumb-almanac/references/procedures/prune-jostaberry.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-jostaberry.md`
  - `skills/steelthumb-almanac/references/sources/jostaberry-research.md`

## Narrative Walk

The Jostaberry package anchors *Ribes × nidigrolaria* (`GRIN #318352`) in its verified tri-species origin (`R. nigrum × R. divaricatum × R. uva-crispa`), emphasizing what separates it practically from both parents: **thornless handling**, **extreme bush vigor requiring wide `5 × 10–12 ft` spacing (`and precluding compact cordons`)**, and **unexpected pollination caveats** (`'Josta'` setting erratically alone despite "self-fertile" catalog labels, plus `'Jostine'`/`'Jogranda'` partial self-sterility).

A major pruning pitfall—mistaking jostaberry for blackcurrant due to blackcurrant parentage and dark berries—is explicitly addressed in `prune-jostaberry.md`, grounding the **1-to-3-year fruiting spur cycle (`9–12` balanced canes, `3–4` each across 1-, 2-, and 3-year wood, cutting `≥4-yr` wood cleanly at ground and skipping routine heading cuts)**. On diseases and regulation, the collection highlights jostaberry's lowest ranking for powdery mildew among *Ribes* (`UI BUL 855`) while refusing to overstate WPBR immunity: **Cox (2014)** documented *vCr* resistance breakdown on NH jostaberries, and blanket statutory bans/permits (`ME Chapter 1`, `RI 250-RICR-40-10-2`, `NHBugs`) govern genus *Ribes* broadly. Harvest documents `2–3×` red-currant berry dimensions, `2–4 wk` hang windows, `4–8 qt/bush` yields, the genuine flavor conflict (`OSU`/`UMN` sweet praise vs `NHBugs` `"bland flavor"`), and transparent cold-chain *Ribes* proxy labeling (`UMaine #4135`).

## Rubric Evaluation (`a`–`j`)

| Code | Dimension | Rating | Notes |
| :---: | :--- | :---: | :--- |
| `a / I` | Identity & Scope | **4** | Establishes *Ribes × nidigrolaria* tri-species hybrid taxonomy and clean separation from blackcurrant and thorny gooseberry. |
| `b / S` | Structure & Navigation | **4** | Consistent hub (`Crop`) + three `Procedure` files (`establish`, `prune`, `harvest`) + `Source` log, with complete `applies_to` visibility and sibling cross-links. |
| `c / F` | Factuality & Grounding | **4** | Every claim verified cleanly against 14 HTTP 200 primary USDA-ARS, university extension, statutory quarantine, and pathology sources. |
| `d / C` | Coverage Across Lifecycle | **4** | Covers WPBR permits, companion pairing, soil pH/KCl avoidance, 1-to-3-yr cane renewal, disease/pest resistance boundaries, harvest cues, and proxy cold storage. |
| `e / Q` | Quantitative Precision | **3** | Strong operational targets (`pH 5.5–7.0`, `5 × 10–12 ft` / `3.5–4.5 × 6–8 ft`, `9–12` cane cohorts, `4–8 qt/bush`, `2–4 wk` hang, `31–32 °F` proxy), while noting absence of dedicated jostaberry controlled-storage and USDA nutrient datasets. |
| `f / T` | Training & Lifecycle Mechanics | **4** | Explains `2–3 yr` fruiting spur biology vs blackcurrant `1-yr` wood, why vigors break narrow cordons, and no-heading maintenance cuts. |
| `g / D` | Diagnostics & IPM Triage | **4** | Distinguishes superior mildew/leaf-spot resistance from virulent *vCr* blister-rust susceptibility, plus pollination-set diagnosis for lone bushes. |
| `h / G` | Geography & Climate Qualification | **4** | Accounts for continental afternoon shade needs (`CSU`), state regulatory heterogeneity (`ME`, `RI`, `NH`, `OH`), and regional palate disputes. |
| `i / O` | OKF v0.2 Conformance | **4** | Clean YAML typing (`'0.2'`), exact `<a id>` anchors matching `claims[]`, zero orphan footnotes, and internal-only links. |
| `j / N` | Next Actions & Gap Clarity | **4** | Clearly identifies missing *R. × nidigrolaria* storage life trials, paired cultivar yield data, and crop-specific nutritional assays. |

## Validation & Remaining Research Gaps

- **Pending checks:** `audit_crop.py blackberry hybrid-caneberries gooseberry jostaberry` and standalone bundle checks right after file completion.
- **Remaining gaps:** Dedicated cold-storage respiration/shelf-life trials separating *Ribes × nidigrolaria* from blackcurrant and gooseberry proxies (`UMaine #4135`), replicated co-planting fruit-set trials (`'Josta'`, `'Jostine'`, `'Jogranda'`), and USDA-grade nutritional composition tables.

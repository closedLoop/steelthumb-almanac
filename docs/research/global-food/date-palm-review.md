# Date Palm

First-pass Wave 1 collection (`status: draft`) authored from USDA ARS GRIN taxonomy, eight inspected chapters of FAO Plant Production and Protection Paper 156 Rev. 1 (*Date Palm Cultivation*), and University of Arizona Cooperative Extension (*AZ2021-2023*), capturing monocot single-meristem biology, true-to-type clonal offshoots and tissue culture, manual spathe pollination, bunch thinning/protection, and *khalal*/*rutab*/*tamr* harvest and moisture stabilization.

## Coverage Walkthrough

- **Crop overview (`crops/date-palm.md`)**: Establishes *Phoenix dactylifera* dioecious single-apical-meristem anatomy, why seedling propagation (~50% males, <10% acceptable females) is rejected in favor of clonal offshoots and hardened tissue culture, temperature/rain/salinity tolerances (`7 C` rest, `32 C` optimum, `>=2 m` leaching soil, `<50 mm/month` harvest rain), `1:50` (`2%`) manual spathe pollination, and the *hababouk* / *kimri* / *khalal* / *rutab* / *tamr* (*tamar*) harvest continuum.
- **Establishment (`procedures/establish-date-palm.md`)**: Details clonal offshoot (`3–5 yr`, `20–35 cm`, `10–25 kg`, `10–12 mo` nursery rooting) and tissue-culture (`4-pinnae` leaf hardening) selection, `9x9 m` / `10x8 m` vs humid `10x10 m` spacing, greatest-bulb-diameter planting depth (protecting the heart from waterlogging rot), open-top sun/wind shading, avoiding young-stipe fertilizer burn, and single-meristem saw disinfection.
- **Manual Pollination & Bunch Thinning (`procedures/pollinate-date-palm.md`)**: Covers pre-bloom dethorning, Khamedj-free male spathe harvesting and `CaCl2` cold pollen storage (`500–1,000 g/male`), warm midday (`10:00–15:00`, `>=18 C`) spathe pollination within `2–4 days` (noting `'Medjool'` `3-day` vs `'Deglet Nour'` `7–12 day` receptivity), `2–3` fresh strand tying or `1:4–1:10` dried pollen dusting, `'Fard No. 4'` metaxenia maturity acceleration, `10 leaves/bunch` thinning (`~1/3` inside strands with `5–6 cm` stubs), and two-rope fruitstalk tying.
- **Harvest, Rain Protection & Diagnostics (`procedures/harvest-date-palm.md`)**: Guides Kimri-to-Khalal breathable netting and waxed kraft paper sleeves, citrus/alfalfa intercrop humidity avoidance, cultivar stage cues (`'Barhee'` `khalal 50–85%` at `1 C`; `'Medjool'`/`'Deglet Nour'` `rutab 30–45%`; shelf-stable `tamr <20%` [`15–20%`, `EMC <65%`]), packinghouse *Aspergillus niger*/souring culls, and field triage across *Bayoud* quarantine wilt, old-frond K deficiency, young-bud *Phytophthora* rot, *Graphiola* smut, and *blacknose*.

## 10-Dimension Task-Completion Review

| Crop | Ratings (`I/S/F/C/Q/T/D/G/O/N`) | Research `/40` | Usefulness `/40` | Structure `/20` | Total `/100` | Notes / Primary Gaps |
| --- | --- | --- | --- | --- | --- | --- |
| `date-palm` | `4/4/4/3/4/4/4/4/4/4` | 38.75 | 40.0 | 20.0 | 98.75 | Rich quantitative clonal offshoot, manual pollination, metaxenia, *khalal/rutab/tamr* moisture, and diagnostic coverage (`Q/T/D/G/O/N=4`); minor depth concentration (`C=3`) due to reliance on FAO 2002 compendium alongside AZ extension rather than modern Coachella/Gulf drip & post-MeBr updates. |

## Validation & Remaining Gaps

- All cited FAO chapters (`y4360e05`, `e08`, `e09`, `e0a`, `e0c`, `e0d`, `e0f`, `e0g`), GRIN-Global ID 28046, and University of Arizona Extension `az2021-2023.pdf` were inspected directly at HTTP 200 via `fetch_source.py`.
- Remaining research actions for Wave 2: replace legacy FAO methyl bromide (`CH3Br`) references with current approved postharvest disinfestation/cold/phosphide protocols and layer modern Coachella Valley or MENA drip-fertigation ET schedules (`C=4`).

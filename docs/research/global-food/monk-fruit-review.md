# Monk Fruit Knowledge Collection Review (`monk-fruit`)

Reviewed OKF v0.2 bundle files:

- [Monk fruit profile](../../../skills/steelthumb-almanac/references/crops/monk-fruit.md)
- [Establish monk fruit](../../../skills/steelthumb-almanac/references/procedures/establish-monk-fruit.md)
- [Harvest monk fruit](../../../skills/steelthumb-almanac/references/procedures/harvest-monk-fruit.md)
- [Monk fruit research notes](../../../skills/steelthumb-almanac/references/sources/monk-fruit-research.md)

## Evidence-Reading Walk

Because *Siraitia grosvenorii* has almost no English land-grant extension bulletins outside Asia, this collection rests directly on inspected peer-reviewed horticultural, developmental, and food-drying literature alongside USDA-ARS GRIN taxonomy: Ma & Fang (2024) for misty limestone mountain ecology (50-800 m, 15-30 C, RH >=75%, 6-7 h sun, pH 5.5 and cadmium immobilization above pH 4.0); Shivani et al. (2021, *Sci. Rep.* / PMC7973523) for 40 C x 24 h seed hydropriming, 0% unassisted fruit set, Stage III 2-day female receptivity, and 70-80+ DAP mogroside-V jump; Ma et al. (2024, PMC10986896) for Canadian greenhouse seed-coat peeling, 18-32 C / 75% RH control, and early-morning paintbrush pollination; and Li et al. (2026, PMC12841080) + Hong et al. (2022, PMC9108421) for enzymatic bounds and 70 C vs 45-70 C vs >90 C kiln drying.

Crucially, where unverified cultivation lore suggests "afternoon pollination," the review explicitly refuses to back-fit unverified claims into the verified citations—reporting the verified Stage III / morning greenhouse paintbrush findings cleanly while marking field diurnal timing and open-field commercial arbor spacing as open empirical gaps.

## Reader-Task Walk

- **Climate & acid-soil gating:** Growers quickly spot two dealbreakers before planting: low humidity (<75% RH) or scorching open sun stunts flowering, and overly acidic ground (<pH 4.0) mobilizes toxic cadmium.
- **Seed breaking & sex sorting:** Exact 40 C x 24 h hydropriming (vs 72 h soak harm) and bleach sterilization give realistic ~77% emergence, plus clear morphological guidance for sorting dioecious male vs female blossoms.
- **Tag-guided harvest & clean drying:** Tying bloom dates prevents picking huge bitter unripe gourds (mogroside IIE) too early, and drying down from ~74.5% to <=15% moisture around 70 C prevents both mold spoilage and >90 C charcoal bitterness.

## Rubric

Compact 10-dimension summary (`I/S/F/C/Q/T/D/G/O/N`): `8.5/8.5/2.0/8.0/8.5/8.5/8.0/8.5/8.5/8.0` -> Core agronomic foundation **27.0/40** (`I+S+F+C`), Precision & operational safety **33.0/40** (`Q+T+D+G`), Provenance & synthesis **16.5/20** (`O+N`), Total **76.5/100**; Release blocker status: `passed` (draft agronomic corpus grounded in open-access primary science; low `F` reflects zero verified SteelThumb grower logs).

| Dim | Criterion | Score | Notes |
| --- | --- | --- | --- |
| I | Intent & scope clarity | 8.5/10 | Clearly spans botany, dioecious pollination, mountain ecology, DAP harvest, and drying |
| S | Source rigor & traceability | 8.5/10 | 7 verified HTTP 200 GRIN and peer-reviewed horticultural/drying papers; zero blocked URLs |
| F | Field/firsthand observations | 2.0/10 | Zero invented field logs (`status: draft`); awaits backyard/greenhouse US/global reports |
| C | Context & applicability | 8.0/10 | Clearly contrasts subtropical mountain misty slopes with greenhouse climate control |
| Q | Quantitative clarity | 8.5/10 | Exact 40 C/24 h priming, pH 4.0-6.5/5.5, RH >=75%, 70-85 DAP, 74.5% -> 15% moisture, 70 C drying |
| T | Temporal & phenological rigor | 8.5/10 | 12 d germination, 2-day female bloom window, and steep post-70 DAP mogroside-V curve |
| D | Diagnostics & triage | 8.0/10 | Links aborted fruitlets to zero insect/wind set; flags immature bitter MIIE and <pH 4.0 Cd stress |
| G | Gaps & conflict honesty | 8.5/10 | Explicitly isolates morning vs unconfirmed afternoon timing plus missing field trellis spacing |
| O | OKF structural conformance | 8.5/10 | Valid v0.2 Crop, 2 Procedures, and Source documents with exact anchors and footnotes |
| N | Reader navigability | 8.0/10 | Logical chronological workflow from seed priming through paintbrush set to kiln storage |

## Validation

- Passed `python3 .../audit_crop.py sugarcane sugar-beet agave-food-cultivars monk-fruit sugar-maple` (exit code 0) with zero `monk-fruit` errors reported by `check_bundle.py skills/steelthumb-almanac/references`.
- Priority gaps: primary Guangxi/USDA field trellis spacing data, tuber division propagation, and morning-vs-afternoon field pollination trials.

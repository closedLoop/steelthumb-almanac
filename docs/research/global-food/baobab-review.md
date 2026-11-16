# Baobab (*Adansonia digitata*) — Editorial Review & Rubric Assessment

## Scope & Bundle Files

- Profile: `skills/steelthumb-almanac/references/crops/baobab.md`
- Establishment: `skills/steelthumb-almanac/references/procedures/establish-baobab.md`
- Harvest & Processing: `skills/steelthumb-almanac/references/procedures/harvest-baobab.md`
- Source Synthesis: `skills/steelthumb-almanac/references/sources/baobab-research.md`

## Five-Decision Field Walkthrough

1. **Site, Climate & Soil Selection**: Growers filter strictly for frost-free to `<=1 frost day/yr` arid/semi-arid lowlands (0–1500 m, 250–1000 mm rain, full sun) with sandy topsoil over cohesive loamy subsoil and water-table reach—avoiding waterlogged clay and deep loose sands that fail to anchor pachycauls. The genuine pH conflict (`<6.5` acidic in ICRAF vs `Neutral` in SANBI) is flagged openly.
2. **Taxonomy, Dormancy & Nursery Propagation**: GRIN confirms *Adansonia digitata* (with *A. kilima* synonymized). Rather than relying on untreated sowing (~1% germination) or unsafe strong sulfuric acid, growers choose manual nicking (74%), hilum-side sawing (61.7% emergence, 63.6% intact cotyledons), 70 °C hot water for 40 min (62%), or 5 min dry oven 100 °C (78%)—while enforcing the lethal 40 min `>=100 °C` ceiling (0%) and sequential 3-step nursery shade hardening (`8 d` shade -> `4–7 d` half-shade -> sun, transplant at `40–50 cm`).
3. **Canopy, Agroforestry Companions & Pollination**: Trees rely on nocturnal bat and bushbaby (*Galago*) pollinators (Oct–Dec flowering southern Africa), must be excluded from *Theobroma cacao* systems (cocoa mealybug/capsid host), and need livestock/elephant protection on juvenile boles.
4. **Diagnostics & Field Troubleshooting**: Recognizes episodic drought/groundwater-stress **"sooty baobab syndrome"**, elephant debarking, *Aneleptes trifasciata* stem-girdling longhorn beetles, and pollarding-induced `>=2 yr` fruiting pause.
5. **Dual Harvest & Seed-Oil Food Safety**: Separates leaf coppice/selective picking (up to 2,903 mg/100 g Ca and 17.17 mg/100 g Fe DM; phytate/oxalate caveat) from fruiting crowns; harvests naturally dried >120 mm intact capsules clean to minimize Malawi-scale 7.78% PHLs; and enforces strict WHO/FAO exclusion against raw dietary use of crude baobab seed oil containing 2.16–2.46% carcinogenic/mutagenic CPFAs unless refined at `200–250 °C`.

## Rubric Scorecard (`w4-c1-african-indigenous-fruits` — `baobab`)

Rubric scores (`I/S/F/C/Q/T/D/G/O/N`): `3/4/3/4/4/3/3/3/4/4`

| Dimension | Score (0–4) | Justification |
| --- | --- | --- |
| **I** Identifiable & taxonomic precision | 3 | Grounded in USDA GRIN (*A. kilima* synonymy verified), SANBI, and ICRAF; omits direct Kew POWO HTTP fetch (HTTP 403). |
| **S** Source groundability | 4 | 11 open-access sources verified HTTP 200 (GRIN, ICRAF, SANBI, PFAF, PMC, Frontiers, JARTS, Research Square preprint clearly marked). |
| **F** Field/practice fidelity | 3 | 31-setup dormancy matrix, exact lethal heat boundary, 3-stage shading, and 2.16–2.46% CPFA thermal breakdown data; misses open-access grafting % and leaf-garden spacing. |
| **C** Conflict & uncertainty handling | 4 | Preserves ICRAF (`<6.5`) vs SANBI (`Neutral`) soil pH conflict, distinguishes unrefereed preprint Tr7 from peer-reviewed Lautenschläger trials, and separates raw topical seed oil from thermal CPFA limits. |
| **Q** Quick Reference completeness | 4 | Full 8-row synthesis including Safety/Toxins (CPFA + phytate/oxalate), Diagnostics, Dual Harvest, and Gaps. |
| **T** Task-aligned procedures | 3 | Clear establishment (`establish-baobab.md`) and dual leaf/pod/seed-safety (`harvest-baobab.md`) workflows. |
| **D** Diagnostic utility | 3 | Distinguishes "sooty baobab syndrome", elephant trunk damage, *Aneleptes* longhorn girdling, cocoa pest vectoring, and pollarding fruiting arrest. |
| **G** Explicit research gaps | 3 | Clearly documents missing clonal grafting take rates, intensive leaf-garden spacing/pruning intervals, and leaf mineral bioaccessibility data. |
| **O** OKF v0.2 conformance | 4 | Valid OKF v0.2 frontmatter, quoted YAML, unique anchors, valid quantities, visible `applies_to` links, and clean footnote alignment. |
| **N** No unverified claims or fluff | 4 | Zero fabricated verification flags or ungrounded numbers; preprint and WHO/FAO boundaries accurately represented. |

- **Weighted breakdown** (`I*10+S*10+F*15+C*5 = 135/4 = 33.75/40`; `Q*10+T*15+D*10+G*5 = 130/4 = 32.5/40`; `O*10+N*10 = 80/4 = 20.0/20`): **Total = 86.25 / 100**.

## Identified Research Gaps (`missing fact -> affected decision -> next evidence`)

1. **Clonal propagation survival rates (top-cleft vs side-veneer grafting onto seedling rootstocks) -> Preserving elite sweet-pulp or high-vitamin-C mother genotypes -> Open-access horticultural grafting trial (e.g., ICRAF/Sahelian tree domestication repository).**
2. **Leaf-garden high-density planting spacing and harvest-cycle regrowth intervals (`m × m`, days between cuts) -> Designing dedicated vegetable baobab beds separate from orchard fruiting trees -> Open-access West African baobab vegetable garden agronomic study.**
3. **In vitro iron and calcium bioavailability (phytate/oxalate molar ratios after cooking) -> Validating dietary iron delivery targets from dried leaf sauces -> Open-access human nutrition bioaccessibility assay on *A. digitata* leaves.**

## Validation Note

- Structural conformance, claim anchors, footnotes, and verified URLs checked via `audit_crop.py baobab` and `check_bundle.py skills/steelthumb-almanac/references`.

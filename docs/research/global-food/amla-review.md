# Amla (`Phyllanthus emblica`) — Global Food Knowledge Review

- **Target slug:** `amla` (`fruit-and-nut`)
- **Collection files:**
  - `skills/steelthumb-almanac/references/crops/amla.md` (`Crop`)
  - `skills/steelthumb-almanac/references/procedures/establish-amla.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/care-for-amla.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/harvest-amla.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/sources/amla-research.md` (`Source`)
- **Rubric Rating:** `9/9/14/5/9/14/9/4/9/8` (**90 / 100**)

## Rubric Scorecard

| Code | Dimension | Score | Max | Basis in Collection |
| --- | --- | --- | --- | --- |
| I | Identity, Taxonomy & Scope | 9 | 10 | *Phyllanthus emblica* L. (`Emblica officinalis` syn., Phyllanthaceae); cross-linked explicitly against unrelated *Ribes* gooseberry (`crops/gooseberry.md`, `Grossulariaceae`) |
| S | Site, Climate & Soil | 9 | 10 | `630–800 mm` ideal rainfall, `<3 yr` wind/frost shelter vs mature `46 C` tolerance, moderate salinity/alkalinity vs `pH 8.0` chlorosis risk |
| F | Flowering, Pollination & Phenology | 14 | 15 | Monoecious determinate shoot flowers, sporophytic self-incompatibility (`NA-7` `2.35%` selfed vs `61.43%` open), `70%` unpollinated drop, compatible pollinizer pairings (`NA-6`, `Krishna`, `Chakaiya`) |
| C | Cultivars & Propagation | 5 | 5 | `Banarasi`, `Chakaiya`, `Francis`, `NA-4/5/6/7/10`, `BSR-1`; float-tested sinker rootstocks; Forkert/patch (`85–100%`) & shield/chip budding vs poor air-layer/inarch (`25–30%`); March `1.2 m` top-working |
| Q | Planting & Orchard Layout | 9 | 10 | May–June solarized pits (`15–20 d`), July–August planting, explicit preservation of `4.5 m`, `6.0 x 6.0 m`, and `9.0–12.0 m` spacings |
| T | Training, Care & Inputs | 14 | 15 | Modified central leader (`0.75–1.0 m` clearance, `2–5` wide-angle scaffolds) for brittle limbs; `Dec` vs `Mar–Apr` regional pruning divergence; `25–30 L/tree/day` `Oct–Dec` drip + straw mulch |
| D | Diagnostics, Pests & Diseases | 9 | 10 | Normal winter **determinate branchlet shedding** vs wilt, **boron fruit necrosis** (`Francis` internal corky spots, `Sep–Oct` borax), *Indarbela* bark borer, shoot-gall caterpillar, *Ravenelia emblicae* rust |
| G | Harvest, Storage & Culinary Prep | 4 | 5 | Dull/translucent greenish-yellow hard-flesh pick, shaking/hook poles, *Penicillium islandicum* storage mold, `65%` sun-dry vitamin C loss vs `2 C` / vacuum drying, brining/blanching/*murabba* |
| O | Safety, Lookalikes & Food Chemistry | 9 | 10 | Three genomic ascorbate pathways (`467–1,814 mg/100 g`), `13` tannins + chronic crude-extract caution, woody hexagonal stone warning, *Ribes* separation |
| N | Source Quality & Evidence Traceability | 8 | 10 | Nine inspected HTTP-200 sources (`GRIN`, `Morton`, `TNAU`, `eAgri`, `NParks`, `PMC10505619`, `Agri Magazine`, `Purdue Famine Foods`, `ICAR` metadata) |

## Narrative Walk

The amla collection resolves three high-stakes misunderstandings in general garden writing: (1) mistaking "Indian gooseberry" (*Phyllanthus emblica*, a `8–18 m` tropical/subtropical Phyllanthaceae tree) for temperate spiny *Ribes* gooseberries (`crops/gooseberry.md`); (2) misreading winter shedding of entire slender leafy **determinate branchlets** as root rot or frost death; and (3) planting a single grafted clone such as `'NA-7'` or `'Banarasi'` alone without compatible pollinizers (`'NA-6'`, `'Krishna'`, `'Chakaiya'`), triggering severe self-incompatible flower drop. Postharvest and nutrition sections keep fresh `L-galactose/galacturonate/myo-inositol` vitamin C super-concentrations realistic by pairing them with Morton's `65–72%` thermal/solar degradation losses and astringent tannin mitigation through brining, blanching, and preserving.

## Remaining Actionable Gaps

- **Primary quantitative tables for cultivars outside North India:** Original `Singh et al. 2001` full PDF was not directly fetchable here -> pollination numbers rely on secondary synthesis (`priyanka_2025_si`) and `morton_1987_emblic` -> obtain full ICAR *Indian J. Agric. Sci.* PDF for cultivar-by-cultivar S-allele compatibility matrices.
- **Cold-hardiness of specific budded clones in non-Indian zones:** Need controlled freeze ratings (`C`) for `'NA-7'`, `'BSR-1'`, and `'Kanchan'` in USDA Zones `9b–10a`.

## Validation Note

Validated via `audit_crop.py` across the assigned cluster (`0` errors on `amla` in `check_bundle.py`; unrelated files from parallel clusters in the shared repo fail global `check_bundle.py`). Every cited URL returned HTTP `200` and was verified in session logs prior to authoring.

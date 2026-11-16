# Marula (*Sclerocarya birrea*) — Editorial Review & Rubric Assessment

## Scope & Bundle Files

- Profile: `skills/steelthumb-almanac/references/crops/marula.md`
- Establishment: `skills/steelthumb-almanac/references/procedures/establish-marula.md`
- Harvest & Postharvest: `skills/steelthumb-almanac/references/procedures/harvest-marula.md`
- Source Synthesis: `skills/steelthumb-almanac/references/sources/marula-research.md`

## Five-Decision Field Walkthrough

1. **Site, Climate & Soil Selection**: A grower in semi-arid southern or Sudanian Africa evaluates frost exposure (young trees are severely frost-sensitive, needing north-facing sheltered microclimates in cool-winter border zones), annual rainfall (200–1600 mm with a dry season), well-drained sandy or sandy-loam profiles at pH 4.5–6.5, and fire exclusion around saplings. Verified across SANBI PlantZAfrica and PFAF/ICRAF–Ecocrop limits.
2. **Taxonomy, Propagule Choice & Establishment**: Growers separate *subsp. afra* (orth. var. *caffra*) from *subsp. birrea* and address dioecy head-on: planting only unsexed seedlings wastes roughly half the orchard on male trees. Using early-spring hardwood truncheons or grafted females paired with scattered male pollinator trees avoids this loss, while rootstock/agroforestry nursery runs break stony operculum dormancy via either manual decapping (70–85% emergence in 7–14 days) or low-labor 60-hour hydro-priming in open sandy beds (77.5% vs 42.5% control) or `4 TS : 4 S : 2 CM` cattle-manure mix (49.39% vs 29.02% topsoil control).
3. **Canopy, Pollination & Stress Care**: Young plants grow rapidly (up to 1.5 m/yr) in sunny positions and tolerate salinity once established, but require insect pollinator presence and multi-year winter frost protection outside strictly frost-free belts.
4. **Diagnostics & Troubleshooting**: Distinguishing causes of zero yield on 7+ year trees centers on floral sex verification (panicles lacking ovaries indicate a male tree requiring top-working or female stock additions). Fruit-fly larval damage (*Ceratitis cosyra*) and defoliation by Saturniid moth caterpillars (*Argema mimosae*) give actionable visual triggers and cull sanitation steps.
5. **Harvest, Fermentation & Kernel Extraction**: Growers harvest daily after green abscission (Feb–June) onto clean tarps, stage-sort up to yellow ripeness (16.1 °Brix, pH 4.6) to avoid ~50% spoilage losses, choose between raw pressing (95.11 mg/100 mL Vitamin C) and whole-fruit steaming (2× yield, 75.67 mg/100 mL), control or harness wild *Pichia*/*Saccharomyces* fermentation (0.9–5.5% v/v beer), and shade-dry spent stones 7 days (~4.1–4.2% kernel moisture) before cracking 51.6–57.7% oil kernels (~73% oleic acid).

## Rubric Scorecard (`w4-c1-african-indigenous-fruits` — `marula`)

Rubric scores (`I/S/F/C/Q/T/D/G/O/N`): `3/4/3/3/3/3/3/3/4/4`

| Dimension | Score (0–4) | Justification |
| --- | --- | --- |
| **I** Identifiable & taxonomic precision | 3 | Resolves GRIN *subsp. afra* vs *caffra* orthography and distinguishes *subsp. birrea*; omits direct Kew POWO live fetch (HTTP 403). |
| **S** Source groundability | 4 | All 12 citations verified HTTP 200 (USDA GRIN, SANBI, PFAF, Frontiers, PMC); claim-level evidence and locators bound cleanly. |
| **F** Field/practice fidelity | 3 | Quantitative 2025–2026 hydro-priming, manure media, maturity Brix/pH, steaming Vitamin C, yeast ecology, and kernel FAME tables. Clonal grafting % and orchard spacing remain open-access gaps. |
| **C** Conflict & uncertainty handling | 3 | Explains field-bed vs container hydro-priming divergence (77.5% vs 45%), raw-vs-steamed Vitamin C/yield trade-off, and medicinal extract toxicity vs food bounds. |
| **Q** Quick Reference completeness | 3 | Full 8-row matrix covering taxonomy, climate/soil, dioecy/propagation, care, diagnostics, harvest/processing, safety, and gaps. |
| **T** Task-aligned procedures | 3 | Clear separation of dioecious establishment/dormancy workflows from harvest/juice/fermentation/kernel cracking workflows. |
| **D** Diagnostic utility | 3 | Covers unfruited mature male canopies, *Ceratitis cosyra* fruit-fly fruit drop symptoms, *Argema mimosae* caterpillars, and frost/fire sapling sensitivity. |
| **G** Explicit research gaps | 3 | Clearly logs missing grafting survival %, truncheon sizing, orchard spacing/pollinator ratios, and fruit-fly action thresholds. |
| **O** OKF v0.2 conformance | 4 | Valid `ontology_version: '0.2'`, `status: draft`, quoted YAML strings, unique `<a id>` claim anchors, valid `quantity` bounds, `applies_to` + link, no external bundle links. |
| **N** No unverified claims or fluff | 4 | Zero fabricated verification flags, reviews, or paywalled guesses; open-access boundaries strictly observed. |

- **Weighted breakdown** (`I*10+S*10+F*15+C*5 = 130/4 = 32.5/40`; `Q*10+T*15+D*10+G*5 = 120/4 = 30.0/40`; `O*10+N*10 = 80/4 = 20.0/20`): **Total = 82.5 / 100**.

## Identified Research Gaps (`missing fact -> affected decision -> next evidence`)

1. **Optimal grafting technique & hardwood truncheon rooting survival (`% take by diameter and season`) -> Choosing between field grafting seed rootstocks vs planting large female truncheons -> Open-access clonal propagation trial from ARC/ICRAF or open repository.**
2. **Minimum orchard male-to-female pollinator ratio and tree spacing (`m × m` and `male:female` count) -> Orchard layout and yield-per-hectare budgeting -> Open-access southern African marula agroforestry spacing bulletin.**
3. **Field monitoring and baiting action thresholds for *Ceratitis cosyra* -> Deciding when orchard bait sprays vs fruit-drop sanitation suffice -> Open-access horticultural IPM extension leaflet for Anacardiaceae fruit flies.**

## Validation Note

- Checked structural conformance and cross-file links with `audit_crop.py marula` and `check_bundle.py skills/steelthumb-almanac/references` upon completion.

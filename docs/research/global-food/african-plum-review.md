# African Plum (*Vitex doniana*) — Editorial Review & Rubric Assessment

## Scope & Bundle Files

- Profile: `skills/steelthumb-almanac/references/crops/african-plum.md`
- Establishment: `skills/steelthumb-almanac/references/procedures/establish-african-plum.md`
- Harvest & Processing: `skills/steelthumb-almanac/references/procedures/harvest-african-plum.md`
- Source Synthesis: `skills/steelthumb-almanac/references/sources/african-plum-research.md`

## Five-Decision Field Walkthrough

1. **Site, Climate & Soil Selection**: Targets sub-Saharan savanna, riverine woodland, and coastal agroforestry belts (`0–1,850 m`, `750–2,000 mm` rain, `10–30 °C` MAT, pH `5.5–7.0`, alluvial soils with watertable access) while explicitly flagging ICRAF/PFAF's unverified root nitrogen-fixation claim as uncorroborated in Lamiaceae.
2. **Taxonomic Safety & Seed Propagation**: Separates *Vitex doniana* (Lamiaceae: opposite 5-foliolate compound leaves, `~2–3 cm` sweet black drupe) strictly from burseraceous *Dacryodes edulis* (safou: imparipinnate, savory boiled/roasted fruit) AND Afromontane *Prunus africana* (Rosaceae: simple serrated leaves smelling of bitter almonds, toxic bark/foliage/10 mm fruits). Explains the stark pericarp-driven germination divergence (whole uncleaned fruit fails `0%` with mold in enclosed jars vs high emergence on clean 10 h sun-dried seeds, vs dormancy in air-dry stored stones) and sapling stem grading (`>=30 mm` `ISBD3` reaching `122.4 cm` at 3 mo).
3. **Canopy Design & Pollination Management**: Separates short-rotation vegetable coppices (`C20`/`C40` 100% survival) from uncut fruit/timber trees (`110.5–143.3 mm` diameter), and designs around total insect-pollination dependence (`0%` spontaneous selfing despite hermaphrodite flowers, `Dec–Apr`) by encouraging wild bees and hanging bark beehives.
4. **Diagnostics & Troubleshooting**: Covers dry-season flower drop (missing Hymenoptera pollinators), poor third-cut vegetable shoot recovery (January moisture deficit / thin `<25 mm` stock), uncleaned fruit fungal damping-off (`0%`), and high-elevation lookalike safety triage (`Prunus africana`).
5. **Harvest, Leaf Pruning & Processing**: Implements `60-day` rainy-season leafy shoot harvests (`9.06–21.82%` edible, `32% DM`) resting through peak dry periods, clean ground gathering of non-bruising dropped black fruits (`~65%` moisture, `7.13%` Pwani vs `21.73%` Tanga protein), easily spreadable jam, dark syrup, roasted-seed coffee substitute, and wine fermentation (`10.5%` inoculated vs `5%` spontaneous).

## Rubric Scorecard (`w4-c1-african-indigenous-fruits` — `african-plum`)

Rubric scores (`I/S/F/C/Q/T/D/G/O/N`): `4/4/3/4/4/3/3/3/4/4`

| Dimension | Score (0–4) | Justification |
| --- | --- | --- |
| **I** Identifiable & taxonomic precision | 4 | Resolves GRIN Lamiaceae vs older ICRAF Verbenaceae assignment and supplies a side-by-side morphological & safety key separating *V. doniana*, *D. edulis*, and toxic *P. africana*. |
| **S** Source groundability | 4 | 9 primary HTTP 200 sources verified (GRIN, ICRAF *Vitex* & *Prunus*, SANBI *Prunus*, PFAF, PMC4972488, PMC7598648, PMC10667314, PMC4422408). |
| **F** Field/practice fidelity | 3 | Concrete 20/40 cm coppicing, 60-day intervals, ISBD `>=30 mm` grading, 10 h sun-dry extraction hygiene, and fermented beverage yields; misses cutting % & orchard tree yield/spacing metrics. |
| **C** Conflict & uncertainty handling | 4 | Reconciles whole-fruit fungal failure vs clean extracted seed vs air-dry stored stone dormancy, flags uncorroborated N-fixation in Lamiaceae, and notes 3× regional fruit protein spread (`7.13–21.73%`). |
| **Q** Quick Reference completeness | 4 | Complete 8-row matrix including critical *Prunus africana* lookalike/poison row, diagnostics, coppice vs standard split, and explicit gaps. |
| **T** Task-aligned procedures | 3 | Clear separation of establishment/coppice layout (`establish-african-plum.md`) from 60-day shoot & non-bruising fruit harvest (`harvest-african-plum.md`). |
| **D** Diagnostic utility | 3 | Actionable diagnosis of unpollinated blossom drop, dry-season coppice slump, moldy whole-fruit flat failure, and *Prunus* lookalike checks. |
| **G** Explicit research gaps | 3 | Documents missing paired bare-seed vs pyrene storage scarification rates, stem/root-cutting %, and orchard `m × m` spacing/kg yield benchmarks. |
| **O** OKF v0.2 conformance | 4 | Valid OKF v0.2 frontmatter, quoted YAML, unique anchors, valid quantities, `applies_to` visible links, and zero external bundle links. |
| **N** No unverified claims or fluff | 4 | Zero fabricated verification metadata or inaccessible JAEID/paywalled estimates; unverified N-fixation explicitly challenged. |

- **Weighted breakdown** (`I*10+S*10+F*15+C*5 = 145/4 = 36.25/40`; `Q*10+T*15+D*10+G*5 = 130/4 = 32.5/40`; `O*10+N*10 = 80/4 = 20.0/20`): **Total = 88.75 / 100**.

## Identified Research Gaps (`missing fact -> affected decision -> next evidence`)

1. **Paired germination trial comparing freshly extracted clean seeds vs scarified stored pyrenes (`% across 0, 6, 12 mo storage`) -> Choosing seed storage protocol vs abrasion step -> Open-access seed biology study bridging Sinébou (2016) and ICRAF.**
2. **Vegetative cutting and induced root-sucker propagation rates (`% rooted by IBA dose`) -> Multiplying superior sweet-pulp genotypes without seed segregation -> Open-access horticultural trial (JAEID or West African forestry preprint repository).**
3. **Orchard planting spacing and mature annual fruit yield (`m × m`, `kg fruit/tree/yr`) -> Calculating orchard revenue vs coppice vegetable plots -> Open-access agroforestry yield inventory for *V. doniana*.**

## Validation Note

- Structural conformance, claim anchors, footnotes, and verified URLs checked via `audit_crop.py african-plum` and `check_bundle.py skills/steelthumb-almanac/references`.

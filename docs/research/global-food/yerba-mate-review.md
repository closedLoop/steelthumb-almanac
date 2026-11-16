# Yerba mate research and author review

2026-11-14; uncommitted working tree. Scope: cultivated *Ilex paraguariensis* establishment across Brazilian Sistema Erva 20 and Misiones Argentina Ultisol/Oxisol agroforestry, 180-day seed stratification vs. clonal mini-cuttings, herbicide/fungicide-free silvicultural IPM, 18-month pruning harvests, *sapeco* enzyme blanching, and unsmoked indirect drying vs. direct smoke PAH exposure.

## Evidence and reader task walk

Inspected USDA-ARS GRIN taxonomy, four primary Embrapa Florestas/SENAR-PR manuals and cultivar sheets, Misiones Ultisol/Oxisol agroforestry trial data (Frontiers 2024), UFPR 180-day pyrene dormancy trials, UFSM/CONICET mini-cutting and serial rejuvenation trials, Santa Catarina industrial *sapeco*/dryer thermal engineering, USP pharmacopoeia grading, and peer-reviewed PAH/urinary-biomarker cancer epidemiology. Preserved genuine regional and technical disagreements rather than flattening them: intensive full-sun/<=35% shade Erva 20 tonnage (`BRS 408/409/Aupaba/Yari`) vs. `>=50% PAR` thinned timber agroforestry buffering 2021–2022 heat/drought and halving pests; UFSM's recommendation to omit `2,000 mg/L IBA` on routine mini-cuttings vs. Duarte et al.'s serial rejuvenation cycles (`S1–S4`) for recalcitrant adult mother trees; and high-smoke rotary drum kilns vs. indirect clean-air conveyor drying for PAH reduction.

Reader route: match provenance and cloned/progeny cultivars to Cfa/Cfb frost zones (`500–1,500 m`); select deep well-drained clay (`>=15%` clay, subsoiled Ultisols/red Oxisols); start either from `180-day` stratified clean seed in disinfected nurseries or `2.0 cm` clonal mini-cuttings; space `3 x 1.5 m` (or `1.5 x 1.5 m` paired rows + 3 m alleys under thinned `>=50% PAR` timber); keep a `1.0 m` weed-free ring for `180 days` with living interrow cover and zero herbicides; scout *Gyropsylla* shoot galls, basal pupae (*Thelosia*), borer frass (*Hedypathes*), and nursery *Colletotrichum* avoiding summer harvests and excess ammonium sulfate; cut on `~18-month` intervals; *sapeco* blanch to `~35%` moisture and indirect-air dry to `~6%` avoiding direct flue smoke and scalding `>65 °C` sipping.

## Rubric

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| --- | --- | --- | --- | --- | --- | --- |
| Yerba mate crop hub | 4/4/4/4/3/3/3/4/4/4 | 40.0 | 31.25 | 20 | 91.25 | Add soil-test Ca/Mg/lime saturation schedule and Argentine INTA cultivar profiles |
| Establish procedure | 4/4/4/4/4/3/3/4/4/4 | 40.0 | 33.75 | 20 | 93.75 | Add multi-site clonal rooting comparison table beyond UFSM/CONICET lots |
| Harvest & cure procedure | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 36.25 | 20 | 96.25 | Add post-drying *soque*/*estacionamento* (aging) warehouse temperature/RH targets |
| Source catalog | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20 | 100.0 | Add INTA Montecarlo/Cerro Azul Spanish pruning manuals and organic certification rules |

No release blocker found in the declared scope. Exact Brazilian lime-and-gypsum saturation formulas and industrial aging-chamber microclimate schedules remain unassessed.

## Validation

Verified via `audit_crop.py yerba-mate guayusa yaupon-holly` (`PASS`) and an isolated `check_bundle.py` run over committed `HEAD` references plus all three cluster collections (`PASS: 2051 documents, 6555 claims, 13438 local references`). Full working-tree `check_bundle.py` reports errors only on unrelated concurrent crop drafts outside cluster ownership.

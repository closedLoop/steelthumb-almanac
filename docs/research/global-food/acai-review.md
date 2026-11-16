# Acai

Wave 3 OKF v0.2 crop knowledge collection (`status: draft`) built from USDA ARS GRIN-Global taxonomy (`id=16475`), Embrapa technical publications (`CPAC-2025` *Cultivo do Açaizeiro em Terra Firme*, *Plantas para o Futuro — Região Norte*, and Nogueira et al. 1998 thinning trials), SciELO *várzea* ecology and thermal blanching studies, and peer-reviewed Open Access literature on oral Chagas disease (*Trypanosoma cruzi*), `<24-hour` anthocyanin perishability, and Atlantic Forest *Euterpe edulis* conservation.

## Coverage Walkthrough

- **Crop overview (`crops/acai.md`)**: Explains how clustering *Euterpe oleracea* thrives in both tidally submerged *várzea* floodplains (56% stand share, emergent pneumatophores, lenticels, root aerenchyma, `20-day` seed and `16-day` seedling total anoxia survival) and irrigated upland *terra firme* orchards (`>2,000 mm/yr` moisture, `>80% RH`). Explicitly preserves the irrigated `3 stems/clump` (`BRS Pará`, `BRS Pai d'Égua`) vs rainfed Belém `4 stems/clump` (`4,166 kg/ha` in Nogueira et al. 1998) thinning divergence, warns of `<24 h` cold-chain perishability protecting `cyanidin-3-O-rutinoside` (~89%) and `cyanidin-3-O-glucoside` (~6.2%), mandates `200 ppm Cl₂` + `80–90 °C × 10 s` blanching against *T. cruzi* oral Chagas transmission (~20% PCR positivity in surveyed commercial samples), and separates clustering *E. oleracea* from single-stemmed *E. precatoria* and endangered *E. edulis* introgression risk.
- **Establishment (`procedures/establish-acai.md`)**: Details Atlantic Forest biosecurity checks against *E. edulis* introgression, **50% nursery shading**, `40 × 40 × 40 cm` to `50 × 50 × 50 cm` pits, `5 × 5 m` (`400 clumps/ha`) or `14 × 7 m` agroforestry SAF layouts, upland dry-season micro-sprinklers and boron vigilance, and selective sucker thinning (*desbaste*) to 3–4 adult stems/clump.
- **Harvest, Cold Chain & Food Safety (`procedures/harvest-acai.md`)**: Covers staggered multi-stem bunch collection (`4–8 bunches/yr`, up to `15 t/ha/yr` cultivated fruit, surplus *palmito* only from year 5 onward), ground-tarp sanitation keeping baskets clear of triatomines, strict `<24 h` cold-chain freezing, validated `200 ppm Cl₂` + `80–90 °C` 10-second blanching + `2 min` quench protocol, and diagnostic triage across skipped *desbaste*, upland boron/irrigation stress, postharvest fermentation, and non-sprouting single-stemmed *Euterpe* lookalikes.

## 10-Dimension Task-Completion Review

| Crop | Ratings (`I/S/F/C/Q/T/D/G/O/N`) | Research `/40` | Usefulness `/40` | Structure `/20` | Total `/100` | Notes / Primary Gaps |
| --- | --- | --- | --- | --- | --- | --- |
| `acai` | `4/4/4/4/4/4/4/3/4/4` | 40.0 | 38.75 | 20.0 | 98.75 | Captures multi-stem clump physiology, anoxia adaptations, 3- vs 4-stem thinning divergence, `<24 h` anthocyanin cold-chain, `200 ppm Cl₂ + 80–90 °C` Chagas blanching, and *E. edulis* introgression risk; standardized leaf-boron ppm thresholds and extra-Amazonian frost margins (`G=3`) remain light. |

## Validation & Remaining Gaps

- All cited URLs returned HTTP 200 via `fetch_source.py` and were inspected directly prior to authoring.
- Remaining enrichment actions: incorporate quantitative foliar boron critical cutoffs from upland fertilization trials and non-Amazonian subtropical humid orchard survival limits (`G=4`).

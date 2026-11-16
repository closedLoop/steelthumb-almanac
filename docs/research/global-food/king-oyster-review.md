---
title: King oyster mushroom crop knowledge collection review
description: Rubric evaluation and practitioner task walkthrough for the OKF v0.2 king-oyster collection.
---

# King oyster mushroom (*Pleurotus eryngii*) — crop collection review

Collection audited:
- Crop hub: [king-oyster.md](../../../skills/steelthumb-almanac/references/crops/king-oyster.md)
- Establish & collar procedure: [establish-king-oyster.md](../../../skills/steelthumb-almanac/references/procedures/establish-king-oyster.md)
- Harvest & handling procedure: [harvest-king-oyster.md](../../../skills/steelthumb-almanac/references/procedures/harvest-king-oyster.md)
- Source dossier: [king-oyster-research.md](../../../skills/steelthumb-almanac/references/sources/king-oyster-research.md)

## Practitioner task walkthrough

1. **Task 1 — Substrate preparation & cool initiation**: A grower checks [king-oyster.md](../../../skills/steelthumb-almanac/references/crops/king-oyster.md) and sees that *P. eryngii* is a saprotrophic fungus (not a plant) allied wild with *Eryngium*/*Carduus* roots whose slow mycelium cannot outcompete molds in bulk open-cooled straw. [establish-king-oyster.md](../../../skills/steelthumb-almanac/references/procedures/establish-king-oyster.md) gives an explicit sterilized supplemented recipe (C/N 30–40, 10–20% bran/meal, 65–70% moisture, 121 °C / 2 h), 25 °C dark spawn run, up to 4-week cold deferral, and 50–65 °F fruiting window with 10–12 h/d light.
2. **Task 2 — Collar opening, CO2/RH conflict, & diagnostics**: A grower opens a top-fruiting bag using the `top-fruiting-collar` step (wait for 0.5–1 in pins before trimming back to a 4–6 in collar), applies the `co2-stipe-balance` stage (elevated ~3,000 ppm for 2–3 d -> 1,200–2,000 ppm FAE), and resolves the genuine Field & Forest (<65% room RH) vs North Spore/Yue (85–95% tent RH) discrepancy cleanly by keeping cap surfaces dry against *Pseudomonas* bacterial blotch. Spindly stems + tiny caps immediately trace to excess CO2; rust-brown sticky caps trace to excess heat (>62–65 °F) or water droplets.
3. **Task 3 — Harvest, single-flush turnover, storage, & lung PPE**: [harvest-king-oyster.md](../../../skills/steelthumb-almanac/references/procedures/harvest-king-oyster.md) pins picking at 14–21 days before cap edges wave and drop heavy spores, enforces tent exhaust + NIOSH N95/N100 respirator use against 1–5 um *Pleurotus* spore allergens, recommends single-flush block disposal (~0.5–2 lb / ~20% BE) to break *Pseudomonas tolaasii*, and cites the 12-day 4 °C storage benchmark plus cooking guidance.

## Rubric scoring

Composite score vector: `2/2/2/2/2/2/2/1/2/2` = **19.5 / 20.0**

| Dim | Code | Weight | Score | Weighted | Evidence summary |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Identification & biology | `I` | 10 | 2 | 2.0 | Explicitly states cultivated fungi fruiting bodies (not plants), binomial *Pleurotus eryngii*, *Eryngium*/*Carduus* wild ecology, slow mycelial growth rate, and non-applicable plant seed/hydroponics. |
| Site & substrate | `S` | 10 | 2 | 2.0 | Sterilized supplemented hardwood/corncob/straw recipes, 65–70% moisture, C/N 30–40, 121 °C 2 h sterilization, and cool 50–65 °F fruiting limit clearly quantified. |
| Failure & diagnostics | `F` | 15 | 2 | 3.0 | Distinct failure modes: bulk open-air straw contamination, spindly stem/tiny cap high-CO2 symptom, rust-brown *Pseudomonas* blotch (>62–65 °F or wet caps), and dark pin-differentiation failure. |
| Contraindications & conflicts | `C` | 5 | 2 | 1.0 | Contrasts Field & Forest `<65%` collar-room RH vs North Spore/Yue `85–95%` chamber RH (`contradicts` evidence), notes >62–65 °F pinning stop, and contrasts chill-tolerant *P. eryngii* with chill-killed *P. djamor*. |
| Quantitative precision | `Q` | 10 | 2 | 2.0 | Structured `quantity` objects cover substrate moisture (65–70%), colonization temp (25 °C), collar height (4–6 in), fruiting temp (50–65 °F), maturation CO2 (1,200–2,000 ppm), RH (85–95%), harvest cycle (14–21 d), yield (0.5–2.0 lb), and shelf life (12 d). |
| Procedure completeness | `T` | 15 | 2 | 3.0 | Two full sequential procedures (`establish-king-oyster.md`, `harvest-king-oyster.md`) cover setup, top-pinning collar opening, CO2 tuning, harvest timing, block disposal, cold storage, and respiratory PPE. |
| Domain safety | `D` | 10 | 2 | 2.0 | Explicit Hypersensitivity Pneumonitis ("Mushroom Worker's Lung") warning for enclosed tents, mechanical outdoor exhaust, fitted NIOSH N95/N100 respirator, bacterial spoilage/cooking guidance, and single-flush *Pseudomonas* turnover. |
| Global generalizability | `G` | 5 | 1 | 0.5 | Incorporates US tabletop/tent suppliers, European Mycelia bag practice, Turkish container trials, and East Asian bottle factory parameters; home DIY non-autoclaved straw yields remain less well quantified. |
| OKF v0.2 structure | `O` | 10 | 2 | 2.0 | Valid `status: draft`, `steelthumb.ontology_version: '0.2'`, `steelthumb.license: MIT`, unique `<a id="..."></a>` claim anchors, matching `[^source_id]` footnotes, and `applies_to` links to `../crops/king-oyster.md`. |
| Navigation & gaps | `N` | 10 | 2 | 2.0 | Hub quick-reference card and source dossier explicitly document unresolved home straw pasteurization BE rates and wrapped home-fridge shelf-life windows. |

## Open gaps and validation record

- **Open gaps**: Home-kitchen wrapping comparisons vs 12-day commercial cold storage; non-sterilized lime/heat-pasteurized straw yields at elevated home spawn rates.
- **Checks run**: `audit_crop.py king-oyster` and `check_bundle.py` (see final run verification after all cluster edits).

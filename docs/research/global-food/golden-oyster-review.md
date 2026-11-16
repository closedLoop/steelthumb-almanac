---
title: Golden oyster mushroom crop knowledge collection review
description: Rubric evaluation and practitioner task walkthrough for the OKF v0.2 golden-oyster collection.
---

# Golden oyster mushroom (*Pleurotus citrinopileatus*) — crop collection review

Collection audited:
- Crop hub: [golden-oyster.md](../../../skills/steelthumb-almanac/references/crops/golden-oyster.md)
- Establish & containment procedure: [establish-golden-oyster.md](../../../skills/steelthumb-almanac/references/procedures/establish-golden-oyster.md)
- Harvest & biosecure disposal procedure: [harvest-golden-oyster.md](../../../skills/steelthumb-almanac/references/procedures/harvest-golden-oyster.md)
- Source dossier: [golden-oyster-research.md](../../../skills/steelthumb-almanac/references/sources/golden-oyster-research.md)

## Practitioner task walkthrough

1. **Task 1 — Non-native biosecurity screening & indoor containment**: Checking [golden-oyster.md](../../../skills/steelthumb-almanac/references/crops/golden-oyster.md) immediately warns that *P. citrinopileatus* is a saprotrophic fungus (not a plant) and an active invasive forest competitor across at least 25 US states, southern Canada, and UK sites (~50% loss of native deadwood fungi on invaded elms). [establish-golden-oyster.md](../../../skills/steelthumb-almanac/references/procedures/establish-golden-oyster.md) explicitly prohibits outdoor hardwood log inoculation or unfiltered outdoor exhaust, advising native oyster alternatives outside East Asia and specifying HEPA/P100 exhaust capture + NIOSH N95/N100 respirators wherever indoor blocks remain in use.
2. **Task 2 — Warm fruiting parameters & collar opening**: For permitted indoor cultivation on pasteurized straw or sawdust, growers open top-seam 2–3 in slits leaving ~4 in sidewalls after pinning and run 65–80 °F (up to 90 °F), 88–95% fruitbody RH, CO2 <1,000 ppm, and ~12 h/d light for 7–21 d pinning/fruiting.
3. **Task 3 — Pre-shatter fragile harvest, storage, & non-composting disposal**: [harvest-golden-oyster.md](../../../skills/steelthumb-almanac/references/procedures/harvest-golden-oyster.md) tells pickers to cut intact bouquets early before convex yellow caps flatten, fade whitish, drop massive whitish/pale-lilac spores, and shatter in shallow storage (~4 °C chilled; 1–3 d ambient vs 5–7 d general *Pleurotus* chilled). Spent blocks are **never composted outdoors**: they are sealed, solarized/pulverized, and disposed into municipal landfill trash.

## Rubric scoring

Composite score vector: `2/2/2/2/1/2/2/2/2/2` = **19.0 / 20.0**

| Dim | Code | Weight | Score | Weighted | Evidence summary |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Identification & biology | `I` | 10 | 2 | 2.0 | Explicitly states cultivated fungi fruiting bodies (not plants), taxonomy (*P. cornucopioides* var. *citrinopileatus* syn.), native East Asian vs invaded North American/UK range, and gill/spore traits. |
| Site & substrate | `S` | 10 | 2 | 2.0 | Pasteurized wheat straw, cottonseed hulls, sawdust; clear indoor-only spatial restriction outside Asia; 65–90 °F thermal niche, 88–95% RH, and <1,000 ppm CO2. |
| Failure & diagnostics | `F` | 15 | 2 | 3.0 | Diagnoses cap shattering/crumbling from late flattened picks, heavy indoor allergenic dust loads, outdoor feral spore escape vectors, and wild *Omphalotus illudens*/*Armillaria* confusion. |
| Contraindications & conflicts | `C` | 5 | 2 | 1.0 | Incorporates North Spore outdoor plug suspension and Field & Forest RTF kit suspension, reconciles white vs pale-lilac vs whitish-pink spore print descriptions cleanly, and flags native East Asian vs invasive non-native constraints. |
| Quantitative precision | `Q` | 10 | 1 | 1.0 | Quantitative `quantity` fields cover retained collar sidewall (4 in), fruiting temp (65–80 °F), cap diameter (3–8 cm), and general *Pleurotus* ambient baseline (1–3 d); dedicated *P. citrinopileatus* shatter-spoilage shelf-life curves are only available at genus level. |
| Procedure completeness | `T` | 15 | 2 | 3.0 | Two full sequential procedures cover biosecurity check, indoor setup, environmental tuning, filtered exhaust, pre-shatter picking, gentle single-layer cold handling, and sealed landfill block disposal. |
| Domain safety | `D` | 10 | 2 | 2.0 | Strong dual safety coverage: NIOSH N95/N100 + HEPA/P100 spore capture against Mushroom Worker's Lung AND ecological non-composting containment + toxic *Omphalotus* lookalike warnings. |
| Global generalizability | `G` | 5 | 2 | 1.0 | Synthesizes North American extension/invasive risk monitoring, UK GB NNSS RRA, European EPPO reporting, South Asian morphological studies, and postharvest food science reviews. |
| OKF v0.2 structure | `O` | 10 | 2 | 2.0 | Valid OKF v0.2 frontmatter, quoted YAML scalars, `steelthumb.relations` `applies_to` visibility, verified HTTP 200 footnotes/sources, and unique `<a id="..."></a>` claim anchors. |
| Navigation & gaps | `N` | 10 | 2 | 2.0 | Seed-packet reference table cross-links to non-invasive oyster alternatives and transparently logs solarization kill-curve and cultivar-specific shatter-shelf-life gaps. |

## Open gaps and validation record

- **Open gaps**: Empirical minimum temperature/duration curves for solarizing bagged spent blocks across cool northern summer latitudes; *P. citrinopileatus*-specific cold-chain shatter-loss days vs *P. ostreatus*.
- **Checks run**: `audit_crop.py golden-oyster`, full cluster `audit_crop.py`, and `check_bundle.py`.

---
type: Source
title: Garden Angelica Research Summary
description: Synthesized botanical, extension, toxicology, and commercial agronomic literature supporting Angelica archangelica cultivation, furocoumarin handling, and Apiaceae lookalike safety.
status: draft
sources:
- id: grin-angelica
  title: Taxon Angelica archangelica L. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3415
- id: ncsu-angelica
  title: Angelica archangelica — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/angelica-archangelica/
- id: rhs-angelica-grow
  title: How to grow angelica — Royal Horticultural Society
  resource: https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica
- id: rhs-angelica-details
  title: Angelica archangelica — Royal Horticultural Society Plant Details
  resource: https://www.rhs.org.uk/plants/1274/angelica-archangelica/details
- id: ufl-angelica
  title: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS
  resource: https://journals.flvc.org/edis/en/article/download/139436/144494
- id: kylin-2010
  title: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010)
  resource: https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf
- id: ema-angelica-furocoumarin
  title: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf
- id: umn-poison-hemlock
  title: Poison Hemlock (Conium maculatum) — University of Minnesota Extension
  resource: https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/poison-hemlock
- id: psu-water-hemlock
  title: Not So Nice Native Plants (Water Hemlock & Cow Parsnip) — Penn State Extension
  resource: https://extension.psu.edu/not-so-nice-native-plants
- id: ucipm-poison-hemlock
  title: Poison Hemlock (Conium maculatum) Weed Gallery — UC IPM
  resource: https://ipm.ucanr.edu/weeds-identification-gallery/poison-hemlock/
- id: cfr-182-10
  title: '21 CFR 182.10: Spices and Other Natural Seasonings and Flavorings (GRAS) — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/182.10
- id: cfr-182-20
  title: '21 CFR 182.20: Essential Oils, Oleoresins, and Natural Extractives (GRAS) — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/182.20
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: synthesis-cultivation-disagreements
    kind: descriptive
    statement: 'Horticultural and European MAP trials disagree on sowing rates (4 kg/ha Bavarian precision drilling vs 18–20 kg/ha broadcast), seed dormancy methods (RHS fresh surface sow vs 4–6 wk 4 °C dry-chilled vs 1–4 wk 5–10 °C pre-swelled), and regional root yields (0.6–2 t/ha Nordic vs 8–22 t/ha fresh / 1.6–6 t/ha dry Central European).'
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Sections 10.1, 10.6.3, 10.8.2, and 11 Discussion (pp. 32, 38, 41, 52)
    - source_id: rhs-angelica-grow
      relation: qualifies
      locator: Propagation section (fresh surface sow and 4–6 week chilling)
  - id: synthesis-safety-toxicology
    kind: descriptive
    statement: 'Safety risks for Angelica archangelica combine direct skin phytophotodermatitis from furocoumarins (5-MOP, 8-MOP, imperatorin, angelicin) with acute misidentification risk against fatal Conium maculatum (coniine) and Cicuta maculata (cicutoxin), even while food flavorings remain GRAS in 21 CFR 182.10 and 182.20.'
    evidence:
    - source_id: ema-angelica-furocoumarin
      relation: supports
      locator: Sections 2–4 Furocoumarin content, phototoxicity, and genotoxicity (pp. 3–6)
    - source_id: umn-poison-hemlock
      relation: supports
      locator: Conium maculatum diagnostic traits
    - source_id: psu-water-hemlock
      relation: supports
      locator: Cicuta maculata diagnostic traits
    - source_id: ucipm-poison-hemlock
      relation: supports
      locator: Conium alkaloid hazard
    - source_id: cfr-182-10
      relation: supports
      locator: Spices and natural seasonings
    - source_id: cfr-182-20
      relation: supports
      locator: Essential oils and natural extractives
---

# Garden Angelica Research Summary

This synthesis underpins the reference profile for [Garden Angelica](../crops/angelica.md) and its companion procedures ([Establish Garden Angelica](../procedures/establish-angelica.md), [Harvest and Dry Garden Angelica](../procedures/harvest-angelica.md)).

## Source inventory & quality assessment

- **Taxonomy & biogeography:** USDA-ARS GRIN-Global (`id=3415`) anchors accepted nomenclature (*Angelica archangelica* L., syn. *Archangelica officinalis*) and broad Euro-Siberian/Caucasian native distribution[^grin-angelica]. RHS Plant Details (`#1274`) and NC State Extension Toolbox confirm tall monocarpic/biennial stature (`1.5–2.5 m`), USDA Zones `4–9`, and moist partial-shade adaptation, while UF/IFAS EDIS (`HS587`) documents cool-season southern US garden cultivation[^rhs-angelica-details][^ncsu-angelica][^ufl-angelica].
- **Primary European agronomic corpus:** Mikaela Kylin's SLU thesis synthesis (*Angelica archangelica L.*) consolidates Bavarian LfL (Bomme 2001), Finnish (Galambosi 1994), Norwegian (Dragland 2000), Hungarian (Hornok 1992), German (Heeger 1989; Dachler & Pelzmann 1999), and Canadian (Charbonneau 1993; Tremblay 1995) trials covering pre-swelled stratification, soil pH/sand failure, transplant size, *Sclerotinia* rotation, *Dasypolia templi* exclusion, coarse washing, and `35–45 °C` root drying[^kylin-2010].
- **Regulatory & lookalike toxicology corpus:** EMA/HMPC reflection paper `EMA/HMPC/317913/2006` characterizes psoralen/angelicin levels and clinical phytophotodermatitis/photogenotoxicity alerts[^ema-angelica-furocoumarin]. Extension weed/poison bulletins from UMN, Penn State, and UC IPM supply unambiguous stem-spot and leaf-venation checks distinguishing *Conium maculatum* and *Cicuta maculata* from cultivated angelica[^umn-poison-hemlock][^psu-water-hemlock][^ucipm-poison-hemlock]. US FDA GRAS entries (`21 CFR 182.10` and `182.20`) confirm culinary/extract acceptance for identified true *A. archangelica* plant parts[^cfr-182-10][^cfr-182-20].

## Cross-source disagreements and literature limits

<a id="synthesis-cultivation-disagreements"></a>Commercial European sources diverge meaningfully across growing regimes[^kylin-2010][^rhs-angelica-grow]:
- **Seed dormancy breaking:** Home-garden RHS instructions prioritize immediate surface sowing of fresh seed or `4–6 weeks` near `4 °C`, whereas German commercial growers soak seeds `24 h` and hold damp at `5–10 °C` for `1–4 weeks` (or cycle `30/20 °C`)[^rhs-angelica-grow][^kylin-2010].
- **Sowing rate & root yield:** High-precision German field seeding uses `4 kg/ha` against `18–20 kg/ha` in older European manuals, and regional root yields swing widely from `0.6–2 t/ha` (Nordic trials) to `8–22 t/ha` fresh (`1.6–6 t/ha` dry) in Central Europe depending on cultivar, stand density (`30 × 30 cm` vs `62.5 × 30 cm`), and Year 1 vs Year 2 harvest[^kylin-2010].

<a id="synthesis-safety-toxicology"></a>Toxicology and legal status show clean complementarity across regulatory and extension sources[^ema-angelica-furocoumarin][^umn-poison-hemlock][^psu-water-hemlock][^ucipm-poison-hemlock][^cfr-182-10][^cfr-182-20]:
- **Missing empirical evidence (`gaps`):** (1) Modern side-by-side cultivar trials comparing registered named selections (`subsp. archangelica` vs `subsp. litoralis`) for root essential oil and candied-stem fiber/furocoumarin levels; (2) controlled container-depth threshold studies quantifying root-binding yield loss beyond RHS's blanket container exclusion; and (3) finished-food residual furocoumarin assays in blanched/candied culinary petioles.

[^grin-angelica]: Taxon Angelica archangelica L. — USDA-ARS GRIN-Global — [npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3415)
[^ncsu-angelica]: Angelica archangelica — NC State Extension Gardener Plant Toolbox — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/angelica-archangelica/)
[^rhs-angelica-grow]: How to grow angelica — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica)
[^rhs-angelica-details]: Angelica archangelica — Royal Horticultural Society Plant Details — [rhs.org.uk](https://www.rhs.org.uk/plants/1274/angelica-archangelica/details)
[^ufl-angelica]: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS — [journals.flvc.org](https://journals.flvc.org/edis/en/article/download/139436/144494)
[^kylin-2010]: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010) — [stud.epsilon.slu.se](https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf)
[^ema-angelica-furocoumarin]: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006 — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf)
[^umn-poison-hemlock]: Poison Hemlock (Conium maculatum) — University of Minnesota Extension — [extension.umn.edu](https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/poison-hemlock)
[^psu-water-hemlock]: Not So Nice Native Plants (Water Hemlock & Cow Parsnip) — Penn State Extension — [extension.psu.edu](https://extension.psu.edu/not-so-nice-native-plants)
[^ucipm-poison-hemlock]: Poison Hemlock (Conium maculatum) Weed Gallery — UC IPM — [ipm.ucanr.edu](https://ipm.ucanr.edu/weeds-identification-gallery/poison-hemlock/)
[^cfr-182-10]: 21 CFR 182.10 Spices and Other Natural Seasonings and Flavorings — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/182.10)
[^cfr-182-20]: 21 CFR 182.20 Essential Oils, Oleoresins, and Natural Extractives — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/182.20)

---
type: Source
title: Breadfruit Research Summary
description: Synthesized botanical, NTBG Breadfruit Institute, UH-CTAHR postharvest and fermentation, USDA nutrition, and Pacific agroforestry literature supporting Artocarpus altilis cultivation guidance.
status: draft
sources:
- id: grin-breadfruit
  title: Taxon Artocarpus altilis (Parkinson) Fosberg — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4319
- id: ragone-2006
  title: "Artocarpus altilis (breadfruit) — Ragone (2006), Species Profiles for Pacific Island Agroforestry"
  resource: https://agroforestry.org/images/pdfs/A.altilis-breadfruit.pdf
- id: ntbg-guide-2014
  title: "Breadfruit Production Guide (2nd ed.) — Elevitch, Ragone, & Cole (2014)"
  resource: https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf
- id: ctahr-fn37
  title: "Breadfruit: Postharvest Quality-Maintenance Guidelines (F_N-37) — Paull & Chen (2014)"
  resource: https://www.growables.org/information/TropicalFruit/documents/BreadfruitCTAHR3.pdf
- id: ctahr-fn36
  title: "Harvest and Postharvest Tips (F_N-36) — Love, Chen, & Paull (2014)"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: ctahr-fn68
  title: "Making Mā: Fermented Breadfruit (FN-68) — Lincoln et al. (2026)"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/FN-68.pdf
- id: ntbg-cooking
  title: Breadfruit Cooking & Preparation Guide — NTBG Breadfruit Institute
  resource: https://ntbg.org/breadfruit/food/cooking/
- id: ntbg-agroforestry
  title: Breadfruit Agroforestry — NTBG Breadfruit Institute
  resource: https://ntbg.org/work/breadfruit-agroforestry/
- id: usda-sr28-breadfruit
  title: USDA SR28 Nutrient Profile (#09059, Raw Breadfruit)
  resource: https://www.growables.org/information/TropicalFruit/documents/Breadfruit.pdf
- id: morton-breadfruit
  title: "Breadfruit — Morton (1987), Fruits of Warm Climates"
  resource: https://hort.purdue.edu/newcrop/morton/breadfruit.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: synthesis-clonal-seedless-propagation
    kind: descriptive
    statement: "Pacific and Hawaiʻi extension sources explain that sterile triploid seedless clones must be propagated via nursery-conditioned root suckers (3–6 mo vs ~25% direct-plant survival), 3–4 cm subsurface root cuttings (75–85% rooting in non-saline media), splinted air-layers, grafts, or micropropagated Maʻafala plantlets."
    evidence:
    - source_id: ragone-2006
      relation: supports
      locator: Seedless triploidy and propagation survival metrics (pp. 7–9)
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Root sucker/cutting/tissue culture establishment workflows (pp. 5–8)
    - source_id: grin-breadfruit
      relation: supports
      locator: Taxon Artocarpus altilis distinction
    - source_id: morton-breadfruit
      relation: supports
      locator: Cultivar and seedless botany overview
  - id: synthesis-postharvest-cooling-divergence
    kind: descriptive
    statement: "Cooling methods diverge cleanly by outlet: CTAHR commercial guidelines recommend dry air/room cooling to 12–14 °C to minimize cosmetic skin browning and surface rot, whereas on-farm production guides endorse 10–15 min ice-water baths for rapid field-heat removal prior to immediate processing or home cold use (accepting superficial brown scald below 12 °C)."
    evidence:
    - source_id: ctahr-fn37
      relation: supports
      locator: Commercial 12–14 °C dry holding and hydrocooling caution
    - source_id: ntbg-guide-2014
      relation: supports
      locator: On-farm 10–15 min ice-water hydrocooling and home-refrigeration sap note (pp. 19, 22)
    - source_id: ctahr-fn36
      relation: supports
      locator: Pre-wash latex draining step (p. 3)
---

# Breadfruit Research Summary

Inspected 2026-11-14. Supporting research synthesis for [breadfruit](../crops/breadfruit.md), [establishment & shallow-root care](../procedures/establish-breadfruit.md), and [harvest & latex handling](../procedures/harvest-breadfruit.md).

## Taxonomy, sterility, and clonal propagation literature

<a id="synthesis-clonal-seedless-propagation"></a>
- **USDA-ARS GRIN-Global (`#4319`)**, **Ragone (2006)** (`17 pp.`), and **Morton (1987)** establish *Artocarpus altilis* (Parkinson) Fosberg nomenclature, trace Polynesian triploid sterile clones (`2n = 3x ≈ 84`) distinct from seeded breadnut (*A. camansi*) and fertile *A. altilis × A. mariannensis* hybrids, and quantify `~25%` direct-sucker survival vs `75–85%` misted subsurface root cutting success (`3–4 cm × 12–30 cm`, rejecting saline sand and dry surface runners).[^grin-breadfruit][^ragone-2006][^morton-breadfruit]
- **Breadfruit Production Guide (Elevitch, Ragone, & Cole 2014)** (`34 pp.`) and **NTBG Agroforestry** contribute `4.5–5.5 m` pruning height caps, `8–14 m` spacing, `16–20 cm` organic mulching over dense shallow feeder roots, strict systemic-herbicide bans on connected root suckers, tissue-culture propagation (`'Maʻafala'`), and *Phellinus noxius* stump sanitation.[^ntbg-guide-2014][^ntbg-agroforestry]

## Postharvest cooling divergence, latex draining, and uses

<a id="synthesis-postharvest-cooling-divergence"></a>
- **UH-CTAHR `F_N-37` (Paull & Chen 2014)** and **`F_N-36` (Love, Chen, & Paull 2014)** establish Stage 3–4 maturity indices, **pre-wash stem-down latex draining** (`~1 h` to overnight), `12–14 °C / 90–95% RH` (`~20 d`) storage limits, `<12 °C` chilling scald thresholds, and the operational divergence between commercial dry room cooling and on-farm ice-water cooling (`ntbg-guide-2014`).[^ctahr-fn37][^ctahr-fn36][^ntbg-guide-2014]
- **NTBG Cooking Guide**, **USDA SR28 (`#09059`)**, and **UH-CTAHR `FN-68` (Lincoln et al. 2026)** provide kitchen knife-wash hygiene, post-cooking peeling, gluten-free `~27.1 g/100 g` starch composition, and controlled `pH 3.5–4.0` lactic fermentation (`mā`).[^ntbg-cooking][^usda-sr28-breadfruit][^ctahr-fn68]

## Remaining coverage gaps

Standardized foliar nutrient sufficiency curves (calcium, iron, nitrogen, phosphorus, potassium) across volcanic vs alkaline coralline soils and paired cultivar hydrocooling skin-scald trials require further controlled field evidence.

[^grin-breadfruit]: [USDA-ARS GRIN-Global — Artocarpus altilis (Parkinson) Fosberg](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4319)
[^ragone-2006]: [Ragone (2006) — Artocarpus altilis (breadfruit)](https://agroforestry.org/images/pdfs/A.altilis-breadfruit.pdf)
[^ntbg-guide-2014]: [Elevitch, Ragone, & Cole (2014) — Breadfruit Production Guide, 2nd ed.](https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf)
[^ctahr-fn37]: [Paull & Chen (2014) — Breadfruit Postharvest Guidelines, UH-CTAHR F_N-37](https://www.growables.org/information/TropicalFruit/documents/BreadfruitCTAHR3.pdf)
[^ctahr-fn36]: [Love, Chen, & Paull (2014) — Harvest and Postharvest Tips, UH-CTAHR F_N-36](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^ctahr-fn68]: [Lincoln et al. (2026) — Making Mā: Fermented Breadfruit, UH-CTAHR FN-68](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/FN-68.pdf)
[^ntbg-cooking]: [NTBG Breadfruit Institute — Cooking & Preparation Guide](https://ntbg.org/breadfruit/food/cooking/)
[^ntbg-agroforestry]: [NTBG Breadfruit Institute — Breadfruit Agroforestry](https://ntbg.org/work/breadfruit-agroforestry/)
[^usda-sr28-breadfruit]: [USDA SR28 Nutrient Profile (#09059) — Raw Breadfruit](https://www.growables.org/information/TropicalFruit/documents/Breadfruit.pdf)
[^morton-breadfruit]: [Morton (1987) — Breadfruit, Fruits of Warm Climates](https://hort.purdue.edu/newcrop/morton/breadfruit.html)

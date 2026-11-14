---
type: Crop
title: Black fonio (iburu)
description: Species-specific grain reference with Nigerian seed selection and partial field guidance.
status: draft
sources:
- id: fonio-genomics
  title: Kaczmarek et al. 2025 — Independent domestication and cultivation histories of two West African
    indigenous fonio millet crops
  resource: https://www.nature.com/articles/s41467-025-59454-2
- id: black-fonio-prota
  title: Brink 2006 — Digitaria iburua (PROTA)
  resource: https://plantuse.plantnet.org/en/Digitaria_iburua_(PROTA)
- id: fonio-nigeria-2026
  title: 'Muawiyya et al. 2026 — Fonio in Nigeria: Regional cultivation patterns, landrace diversity,
    and farmer knowledge'
  resource: https://nph.onlinelibrary.wiley.com/doi/full/10.1002/ppp3.70256
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Black fonio is Digitaria iburua; white fonio is D. exilis.
    applicability:
      conditions: Cultivated grain species; not a wild-grass identification key.
    evidence:
    - source_id: fonio-genomics
      relation: supports
      locator: Introduction, first crop-identity paragraph
  - id: food
    kind: descriptive
    statement: PROTA records black fonio as a Birom staple on the Jos Plateau and describes porridge and
      couscous uses.
    applicability:
      conditions: Historical food-use account, not a preparation or nutritional protocol.
    evidence:
    - source_id: black-fonio-prota
      relation: supports
      locator: Uses
  - id: market-identity
    kind: descriptive
    statement: The Nigerian survey found that traders could not reliably distinguish the two species in
      dehusked market grain.
    applicability:
      conditions: Surveyed markets; not all vendors or authenticated planting seed.
    evidence:
    - source_id: fonio-nigeria-2026
      relation: supports
      locator: Methods 2.1 and Results 3.1
---

# Black fonio (iburu)

<a id="identity"></a>
Black fonio is Digitaria iburua; white fonio is D. exilis.[^fonio-genomics]

<a id="food"></a>
PROTA records black fonio as a Birom staple on the Jos Plateau and describes porridge and couscous uses.[^black-fonio-prota]

<a id="market-identity"></a>
The Nigerian survey found that traders could not reliably distinguish the two species in dehusked market grain.[^fonio-nigeria-2026]

Use authenticated planting seed with species, local name and provenance retained. A food-grain trade name alone does not resolve planting identity. [White fonio](fonio.md) remains a separate crop route.

## Quick reference

| Decision | Supported guidance or next input |
| --- | --- |
| Named material | [NCRIACH 1](../cultivars/ncriach-1.md), NCRI-listed black fonio; confirm current seed access and local suitability |
| Season | [Local rain onset](../procedures/plan-black-fonio-establishment.md#season); no universal calendar |
| Arrangement | [30 cm drilled rows](../procedures/plan-black-fonio-establishment.md#rows), from guidance for both species |
| Seed amount | [25–30 kg/ha](../procedures/plan-black-fonio-establishment.md#rate); obtain lot viability and calibrated depth |
| Depth / emergence | Not established; obtain black-fonio lot instructions before sowing |
| Site / water / nutrition | Field route only; regional soil, irrigation and nutrient inputs remain to be selected |
| Care | [Hand-weeding observation route](../procedures/plan-black-fonio-establishment.md#weeding) |
| Harvest | [Sickle collection](../procedures/plan-black-fonio-harvest.md#cut), after locally confirmed maturity |
| Containers / protected / soilless | No evaluated route or transferable nutrient/lighting prescription yet |

[Establishment and care plan](../procedures/plan-black-fonio-establishment.md) · [Harvest plan](../procedures/plan-black-fonio-harvest.md) · [Source inspections](../sources/black-fonio-research.md).

This is a partial growing reference. Resolve placement depth and observable harvest readiness before treating it as an end-to-end protocol. Cooking, measured drying/storage, climate transfer and comparative yield remain research work.


[^fonio-genomics]: [Kaczmarek et al. 2025 — Independent domestication and cultivation histories of two West African indigenous fonio millet crops](https://www.nature.com/articles/s41467-025-59454-2).
[^black-fonio-prota]: [Brink 2006 — Digitaria iburua (PROTA)](https://plantuse.plantnet.org/en/Digitaria_iburua_(PROTA)).
[^fonio-nigeria-2026]: [Muawiyya et al. 2026 — Fonio in Nigeria: Regional cultivation patterns, landrace diversity, and farmer knowledge](https://nph.onlinelibrary.wiley.com/doi/full/10.1002/ppp3.70256).

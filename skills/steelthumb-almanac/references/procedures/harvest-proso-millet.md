---
type: Procedure
title: Assess and harvest proso millet grain
description: Regional readiness cues, swathing and explicit household separation and storage gaps.
status: draft
sources:
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah
    and C. Tara Satyavathi, ICAR-IIMR, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: unl-proso
  title: Producing and Marketing Proso Millet in the Great Plains — Lyon and colleagues, Nebraska Extension
    EC137, 2008
  resource: https://extensionpubs.unl.edu/publication/ec137/2008/pdf/view/ec137-2008.pdf
- id: msu-millets
  title: Growing Millet in Montana — Dennis Cash, Duane Johnson and David Wichman, MSU
  resource: https://animalrangeextension.montana.edu/range/grazing-management/gm-millet.html
- id: adaptive-juosves
  title: Millet, Juosves — Adaptive Seeds
  resource: https://www.adaptiveseeds.com/product/grains/millet-juosves-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: indian-ripe
    kind: recommendation
    statement: The Indian manual recommends harvest when about two-thirds of seeds are ripe.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Harvesting and threshing, printed p. 93
  - id: swath
    kind: recommendation
    statement: Swath when the main head’s top seeds mature; a starchy center indicates maturity.
    applicability:
      conditions: Nebraska EC137, 2008 Great Plains field guidance; not a current cultivar trial.
    evidence:
    - source_id: unl-proso
      relation: supports
      locator: Printed p. 15, Harvesting Proso
  - id: shatter
    kind: descriptive
    statement: Ripe proso sheds seed easily, even in light wind.
    applicability:
      conditions: Nebraska EC137, 2008 Great Plains field guidance; not a current cultivar trial.
    evidence:
    - source_id: unl-proso
      relation: supports
      locator: Printed p. 15, Harvesting Proso
  - id: hulls
    kind: descriptive
    statement: Most inner hulls remain attached after proso is threshed.
    applicability:
      conditions: Montana proso grain description; threshing is not complete dehulling.
    evidence:
    - source_id: msu-millets
      relation: supports
      locator: Proso millet species paragraph
  - id: juosves-ripe
    kind: descriptive
    statement: For Juosves, the supplier waits for dry seed and plants that are no longer green.
    applicability:
      conditions: Adaptive Seeds Juosves proso selection; supplier directions, not an independent regional
        trial.
    evidence:
    - source_id: adaptive-juosves
      relation: supports
      locator: Harvest and Seed Saving
  - id: juosves-separate
    kind: recommendation
    statement: Rub or flail seed from the heads, then winnow to clean.
    applicability:
      conditions: Adaptive Seeds Juosves proso selection; supplier directions, not an independent regional
        trial.
    evidence:
    - source_id: adaptive-juosves
      relation: supports
      locator: Harvest and Seed Saving
  relations:
  - predicate: applies_to
    target: /crops/proso-millet.md
---

# Assess and harvest proso millet grain

## Prepare for uneven ripening

Retain the cultivar and lot identity for [proso millet](../crops/proso-millet.md). Arrange harvest and separation equipment before ripening. Sample heads across the plot and inspect upper and lower seeds separately; do not substitute a generic day count for seed condition.

<a id="indian-ripe"></a>
The Indian manual recommends harvest when about two-thirds of seeds are ripe.[^iimr-gap]

<a id="swath"></a>
Swath when the main head’s top seeds mature; a starchy center indicates maturity.[^unl-proso]

<a id="shatter"></a>
Ripe proso sheds seed easily, even in light wind.[^unl-proso]

These are regional alternatives, not equivalent numerical thresholds. Choose the local cultivar's harvest route. Swathing cuts the standing crop and lays it in a windrow for later pickup/threshing. A home plot needs an appropriate hand-cutting and clean collection arrangement; this adaptation has not been demonstrated by the cited field sources. Confirm that handling with a local small-grain grower before relying on it. Record seed shedding and uneven ripening when selecting timing.

## Separate grain and plan food processing

<a id="hulls"></a>
Most inner hulls remain attached after proso is threshed.[^msu-millets]

The Nebraska route uses combine pickup and machine-specific settings; consult the equipment manual and operator. The Juosves option below adds hand separation; household dehulling remains a blocking input for food use. Inspect a small processed sample for attached hulls and grain losses; do not equate separated seed with a finished edible ingredient.

## Juosves hand-separation option

<a id="juosves-ripe"></a>
For Juosves, the supplier waits for dry seed and plants that are no longer green.[^adaptive-juosves]

<a id="juosves-separate"></a>
Rub or flail seed from the heads, then winnow to clean.[^adaptive-juosves]

The supplier readiness wording differs from earlier cutting in the field references. It does not prove that Juosves resists shattering. Inspect ripening and shedding and obtain cultivar-specific timing advice before waiting for the whole plant to lose green color. Do not average the cues or treat bird activity as a moisture measurement.

Work over clean collection material as an editorial handling adaptation. Winnowing separates lighter debris with airflow; test a small batch and inspect the discarded fraction for lost grain. The supplier supplies no airflow, screen aperture or hand-cutting details. Rubbing and flailing loosen grain from heads; they do not demonstrate hull removal.

Obtain a proso-calibrated moisture method, sampling procedure, drying plan and storage conditions. Historical field threshing percentages are not adopted as an executable home-storage endpoint. Keep damaged or suspect material separate for advice. No storage lifetime, open-fire drying recommendation, fermentation method or universal food yield is established here. [Sources](../sources/proso-millet-research.md).


[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah and C. Tara Satyavathi, ICAR-IIMR, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).
[^unl-proso]: [Producing and Marketing Proso Millet in the Great Plains — Lyon and colleagues, Nebraska Extension EC137, 2008](https://extensionpubs.unl.edu/publication/ec137/2008/pdf/view/ec137-2008.pdf).
[^msu-millets]: [Growing Millet in Montana — Dennis Cash, Duane Johnson and David Wichman, MSU](https://animalrangeextension.montana.edu/range/grazing-management/gm-millet.html).

[^adaptive-juosves]: [Millet, Juosves — Adaptive Seeds](https://www.adaptiveseeds.com/product/grains/millet-juosves-organic/).

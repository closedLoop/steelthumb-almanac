---
type: Cultivar
title: BlackGold sweet cherry
description: Named self-fertile selection with a scoped pollen-donor recommendation.
status: draft
sources:
- id: ipm-black
  title: International Plant Management — BlackGold
  resource: https://www.intplant.com/index.php/cultivars/cherries/blackgold
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: BlackGold is a self-fertile sweet cherry with dark-purple fruit.
    applicability:
      conditions: Named selection; retain nursery scion and rootstock labels.
    evidence:
    - source_id: ipm-black
      relation: supports
      locator: Cultivar description
  - id: donor
    kind: descriptive
    statement: International Plant Management names BlackGold as a pollen donor for Regina.
    applicability:
      conditions: Promoter recommendation; local bloom overlap and successful pollen transfer still require
        confirmation.
    evidence:
    - source_id: ipm-black
      relation: supports
      locator: Cultivar description
  relations:
  - predicate: cultivar_of
    target: /crops/sweet-cherry.md
---

# BlackGold sweet cherry

<a id="identity"></a>
BlackGold is a self-fertile sweet cherry with dark-purple fruit.[^ipm-black]

<a id="donor"></a>
International Plant Management names BlackGold as a pollen donor for Regina.[^ipm-black]

## Decide before planting

Use the [Iowa selection guide](../guides/sweet-cherry-selection-iowa.md) to distinguish tree survival from reliable cropping. This cultivar is a candidate for local assessment, not evidence that sweet cherries will crop across every cold region. Request nursery evidence for the actual rootstock, local winter survival, bloom dates and fruit set.

The donor claim has a direction: BlackGold supplies pollen to Regina. It does not establish the reverse pairing, synchronized bloom in every climate or a need for BlackGold to have a second cultivar. No recommendation to add bee colonies or substitute hand pollination follows from self-fertility alone.

The [crop hub](../crops/sweet-cherry.md) links establishment, care, bird protection and harvest. Its UK container dimensions and California planting instructions retain their original scopes. Confirm mature fruit appearance for the supplied stock; colour description alone is not a complete harvest test. No cultivar-specific rootstock spacing, chilling requirement, yield or protected/soilless protocol is supplied. [Evidence limits](../sources/sweet-cherry-iowa-research.md).


[^ipm-black]: [International Plant Management — BlackGold](https://www.intplant.com/index.php/cultivars/cherries/blackgold).

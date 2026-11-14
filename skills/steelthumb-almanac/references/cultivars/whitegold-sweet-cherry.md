---
type: Cultivar
title: WhiteGold sweet cherry
description: Named self-fertile selection with a scoped pollen-donor recommendation.
status: draft
sources:
- id: ipm-white
  title: International Plant Management — WhiteGold
  resource: https://www.intplant.com/index.php/cultivars/cherries/whitegold
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: WhiteGold is a self-fertile sweet cherry with yellow flesh.
    applicability:
      conditions: Named selection; retain nursery scion and rootstock labels.
    evidence:
    - source_id: ipm-white
      relation: supports
      locator: Cultivar description
  - id: donor
    kind: descriptive
    statement: International Plant Management names WhiteGold as a pollen donor for Emperor Francis.
    applicability:
      conditions: Promoter recommendation; local bloom overlap and successful pollen transfer still require
        confirmation.
    evidence:
    - source_id: ipm-white
      relation: supports
      locator: Cultivar description
  relations:
  - predicate: cultivar_of
    target: /crops/sweet-cherry.md
---

# WhiteGold sweet cherry

<a id="identity"></a>
WhiteGold is a self-fertile sweet cherry with yellow flesh.[^ipm-white]

<a id="donor"></a>
International Plant Management names WhiteGold as a pollen donor for Emperor Francis.[^ipm-white]

## Decide before planting

Use the [Iowa selection guide](../guides/sweet-cherry-selection-iowa.md) to distinguish tree survival from reliable cropping. This cultivar is a candidate for local assessment, not evidence that sweet cherries will crop across every cold region. Request nursery evidence for the actual rootstock, local winter survival, bloom dates and fruit set.

The donor claim has a direction: WhiteGold supplies pollen to Emperor Francis. It does not establish the reverse pairing, synchronized bloom in every climate or a need for WhiteGold to have a second cultivar. No recommendation to add bee colonies or substitute hand pollination follows from self-fertility alone.

The [crop hub](../crops/sweet-cherry.md) links establishment, care, bird protection and harvest. Its UK container dimensions and California planting instructions retain their original scopes. Confirm mature fruit appearance for the supplied stock; colour description alone is not a complete harvest test. No cultivar-specific rootstock spacing, chilling requirement, yield or protected/soilless protocol is supplied. [Evidence limits](../sources/sweet-cherry-iowa-research.md).


[^ipm-white]: [International Plant Management — WhiteGold](https://www.intplant.com/index.php/cultivars/cherries/whitegold).

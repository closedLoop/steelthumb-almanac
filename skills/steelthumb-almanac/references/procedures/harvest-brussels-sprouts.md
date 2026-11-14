---
type: Procedure
title: Harvest individual Brussels sprouts
description: Readiness and physical picking from the bottom of the stalk upward.
status: draft
sources:
- id: umd-brussels2023
  title: University of Maryland Extension — Growing Brussels Sprouts in a Home Garden; updated February
    20, 2023
  resource: https://extension.umd.edu/resource/growing-brussels-sprouts-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: Harvest hard, compact sprouts about 1–1½ inches across before associated leaves yellow.
    applicability:
      conditions: Maryland readiness guidance; size is paired with compactness, not guaranteed days to
        maturity.
    evidence:
    - source_id: umd-brussels2023
      relation: supports
      locator: Harvesting Brussels sprouts
    quantity:
      property: sprout_diameter_at_harvest
      unit: in
      min: 1
      max: 1.5
      basis: Approximate individual sprout diameter, not whole-plant height.
  - id: pick
    kind: recommendation
    statement: Start with the lowest mature sprouts and twist or snap them off the stalk.
    applicability:
      conditions: Individual-sprout harvest, not whole-stalk storage.
    evidence:
    - source_id: umd-brussels2023
      relation: supports
      locator: Harvesting Brussels sprouts
  relations:
  - predicate: applies_to
    target: /crops/brussels-sprouts.md
---

# Harvest individual Brussels sprouts

Use on established identified [Brussels sprouts](../crops/brussels-sprouts.md). Maryland harvest guidance is linked editorially to the Minnesota establishment route. Inspect the actual crop rather than relying only on a packet calendar.

<a id="readiness"></a>
Harvest hard, compact sprouts about 1–1½ inches across before associated leaves yellow.[^umd-brussels2023]

<a id="pick"></a>
Start with the lowest mature sprouts and twist or snap them off the stalk.[^umd-brussels2023]

Editorial follow-up: inspect remaining buds at later visits and record compactness, diameter and position. If buds are loose before reaching useful size, use the [heat/moisture investigation](tend-brussels-sprouts.md); do not keep waiting solely to hit a diameter. This procedure neither requires exposure to a damaging freeze nor establishes universal outdoor holding temperatures.

The grower should separately resolve washing, cooking and storage. Whole-stalk hanging, freezing and pickling need their own conditions and evidence and are not implied by the physical picking task. [Source notes](../sources/brussels-sprouts-research.md).


[^umd-brussels2023]: [University of Maryland Extension — Growing Brussels Sprouts in a Home Garden; updated February 20, 2023](https://extension.umd.edu/resource/growing-brussels-sprouts-home-garden).

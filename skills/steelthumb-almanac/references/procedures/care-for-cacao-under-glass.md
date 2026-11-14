---
type: Procedure
title: Care for cacao under glass
description: Partial protected maintenance guidance with explicit container and climate inputs.
status: draft
sources:
- id: rhs-cacao
  title: RHS — Theobroma cacao
  resource: https://www.rhs.org.uk/plants/18106/theobroma-cacao/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: environment
    kind: recommendation
    statement: Use a warm, humid, heated greenhouse with partial shade.
    applicability:
      conditions: Theobroma cacao; UK protected horticultural guidance.
    evidence:
    - source_id: rhs-cacao
      relation: supports
      locator: Position; How to Grow — Cultivation
  - id: medium
    kind: recommendation
    statement: Use well-drained, slightly acidic growing soil with well-rotted organic matter.
    applicability:
      conditions: Theobroma cacao; UK protected horticultural guidance.
    evidence:
    - source_id: rhs-cacao
      relation: supports
      locator: How to Grow — Cultivation
  - id: feed
    kind: recommendation
    statement: Apply balanced fertilizer every couple of weeks during the growing season.
    applicability:
      conditions: Theobroma cacao; UK protected horticultural guidance.
    evidence:
    - source_id: rhs-cacao
      relation: supports
      locator: How to Grow — Cultivation
    quantity:
      property: feeding_interval
      unit: week
      value: 2
      basis: Approximate RHS growing-season interval; actual product dilution required.
  relations:
  - predicate: applies_to
    target: /crops/cacao.md
---

# Care for cacao under glass

Begin with an identified established cacao in a suitable drained container and access to a heated growing space. Obtain mature container dimensions, medium proportions, irrigation instructions and product-specific feed concentration for the actual plant. The inspected RHS profile does not complete those inputs.

<a id="environment"></a>
Use a warm, humid, heated greenhouse with partial shade.[^rhs-cacao]

<a id="medium"></a>
Use well-drained, slightly acidic growing soil with well-rotted organic matter.[^rhs-cacao]

<a id="feed"></a>
Apply balanced fertilizer every couple of weeks during the growing season.[^rhs-cacao]

Editorial care record: inspect medium moisture and drainage before watering, log room temperature and humidity, and retain the actual fertilizer label and dilution used. Do not copy Florida landscape watering intervals into a container without checking its water retention. The RHS temperature sentence contains a stray additional temperature, so no numerical controller range is adopted from that sentence.

## Check poor growth or absent pods

Record whether the problem is leaf decline, failure to flower, or flowers without developing pods. Inspect medium moisture, drainage and visible pests, and compare the recorded environment with locally supported cacao requirements. Refer persistent symptoms for diagnosis. If flowers occur without pods, investigate [material compatibility and pollen transfer](hand-pollinate-cacao.md); this does not exclude temperature, water or other causes.

Observe new growth and later fruit set after any documented change. Neither ornamental height control nor the RHS hardiness category proves productive suitability. A complete container establishment and fruiting protocol still requires geometry, climate, pruning and irrigation evidence. [Cacao](../crops/cacao.md) · [Sources](../sources/cacao-research.md).


[^rhs-cacao]: [RHS — Theobroma cacao](https://www.rhs.org.uk/plants/18106/theobroma-cacao/details).

---
type: Procedure
title: Direct sow culinary nigella
description: Establish the Adaptive Seeds seed-spice route without mixing supplier spacings.
status: draft
sources:
- id: adaptive-nigella
  title: Adaptive Seeds — Nigella, Black-Seeded Culinary (Organic), Growing and Seed Saving; date unspecified
  resource: https://www.adaptiveseeds.com/product/herbs/nigella-black-seeded-culinary-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: For Adaptive Seeds culinary nigella, direct sow after frost danger, 1/8 inch deep in rows
      12 inches apart.
    applicability:
      conditions: Adaptive Seeds Black-Seeded Culinary Nigella sativa product directions; supplier route,
        not a worldwide field trial.
    evidence:
    - source_id: adaptive-nigella
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: sowing_depth
      unit: inch
      value: 0.125
      basis: Supplier direct-sowing depth; row spacing retained in statement.
  - id: thin
    kind: recommendation
    statement: Thin this supplier’s culinary nigella seedlings to 3–4 inches between plants.
    applicability:
      conditions: Adaptive Seeds Black-Seeded Culinary Nigella sativa product directions; supplier route,
        not a worldwide field trial.
    evidence:
    - source_id: adaptive-nigella
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: final_plant_spacing
      unit: inch
      min: 3
      max: 4
      basis: Within-row spacing after thinning; not pot depth.
  relations:
  - predicate: applies_to
    target: /crops/nigella-seed.md
---

# Direct sow culinary nigella

Use botanically labeled [culinary nigella](../crops/nigella-seed.md) seed with supplier/lot records and the [site requirements](tend-culinary-nigella.md). Match local frost risk and available seed-ripening season before planting. This is one supplier's route, not a comparison showing an optimal density.

<a id="sow"></a>
For Adaptive Seeds culinary nigella, direct sow after frost danger, 1/8 inch deep in rows 12 inches apart.[^adaptive-nigella]

<a id="thin"></a>
Thin this supplier’s culinary nigella seedlings to 3–4 inches between plants.[^adaptive-nigella]

Editorial execution: prepare a fine, weed-cleared surface, mark rows, sow and cover to the stated depth. The source gives no initial seeds-per-length rate; distribute thinly using the actual packet's instructions, then apply the final thinning target. Check seedbed moisture during emergence without leaving standing water; irrigation amount/frequency remains a local input. Record emergence and thinning rather than assuming every seed establishes.

For gaps, compare lot age/germination information, depth, soil moisture and surface crust before resowing. Supplier directions allow indoor transplanting but do not give a complete nursery protocol here. Chiltern’s wider final spacing and RHS autumn option remain separate alternatives in [source notes](../sources/nigella-research.md); they are not merged into this layout.

Continue [care](tend-culinary-nigella.md) and retain flowers for [seed harvest](harvest-culinary-nigella.md). Pot dimensions and medium are unresolved.


[^adaptive-nigella]: [Adaptive Seeds — Nigella, Black-Seeded Culinary (Organic), Growing and Seed Saving; date unspecified](https://www.adaptiveseeds.com/product/herbs/nigella-black-seeded-culinary-organic/).

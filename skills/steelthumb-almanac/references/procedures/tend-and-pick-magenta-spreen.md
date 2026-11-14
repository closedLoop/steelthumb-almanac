---
type: Procedure
title: Tend and pick magenta spreen
description: Support inspection and repeated leaf harvest with moisture and nutrition gaps.
status: draft
sources:
- id: rhs-spreen
  title: RHS — Chenopodium giganteum, tree spinach; accessed 2026-09-28
  resource: https://www.rhs.org.uk/plants/163712/chenopodium-giganteum/details
- id: johnnys-spreen
  title: 'Johnny’s Selected Seeds — Magenta Spreen: Key Growing Information; accessed 2026-09-28'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/magenta-spreen-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: RHS recommends fertile, well-drained soil in sun or partial shade for tree spinach.
    applicability:
      conditions: UK horticultural guidance for Chenopodium giganteum.
    evidence:
    - source_id: rhs-spreen
      relation: supports
      locator: 'How to Grow: Cultivation'
  - id: support
    kind: recommendation
    statement: RHS advises that rapidly growing tall tree-spinach plants may need staking.
    applicability:
      conditions: Support decision for tall plants; no universal support height specified.
    evidence:
    - source_id: rhs-spreen
      relation: supports
      locator: 'How to Grow: Cultivation'
  - id: pick
    kind: recommendation
    statement: Johnny’s advises picking magenta spreen leaves when plants reach 6–8 inches tall or more,
      after which they continue producing young leaves.
    applicability:
      conditions: Supplier repeated-leaf route; standing plant height, not cutting height.
    evidence:
    - source_id: johnnys-spreen
      relation: supports
      locator: HARVEST
    quantity:
      property: harvest_plant_height
      unit: inches
      min: 6
      max: 8
      basis: Supplier starting cue; taller plants also permitted, not a maximum harvest height.
  relations:
  - predicate: applies_to
    target: /crops/magenta-spreen.md
---

# Tend and pick magenta spreen

For established [magenta spreen](../crops/magenta-spreen.md) following the [direct-sowing route](sow-magenta-spreen.md). Combining RHS site/support advice with supplier sowing and picking settings is editorial, not a tested package.

<a id="site"></a>
RHS recommends fertile, well-drained soil in sun or partial shade for tree spinach.[^rhs-spreen]

<a id="support"></a>
RHS advises that rapidly growing tall tree-spinach plants may need staking.[^rhs-spreen]

<a id="pick"></a>
Johnny’s advises picking magenta spreen leaves when plants reach 6–8 inches tall or more, after which they continue producing young leaves.[^johnnys-spreen]

Editorial care: inspect soil moisture and drainage before watering, and obtain a soil/product-specific nutrient plan. Fertile soil does not specify a fertilizer dose. Inspect tall plants for lean or stem damage; install support without tightly constricting growing stems. No numeric support geometry is established.

Remove selected young leaves with fingers or clean scissors, leaving growing foliage and checking new growth before returning. Do not infer a numerical harvest fraction or fixed cutting interval. If a plant leans, distinguish an intact leaning stem from a broken stem or root-zone failure before tying it. For poor regrowth, review removal intensity and inspect moisture, drainage and damage; suspend further picking while investigating and record recovery. Persistent decline needs local diagnosis.

No microgreen tray density, nutrient-solution recipe, storage duration or seed-food preparation is established. Container listing alone does not give pot dimensions or a complete feeding route. [Sources](../sources/magenta-spreen-research.md).


[^rhs-spreen]: [RHS — Chenopodium giganteum, tree spinach; accessed 2026-09-28](https://www.rhs.org.uk/plants/163712/chenopodium-giganteum/details).
[^johnnys-spreen]: [Johnny’s Selected Seeds — Magenta Spreen: Key Growing Information; accessed 2026-09-28](https://www.johnnyseeds.com/growers-library/vegetables/greens/magenta-spreen-key-growing-information.html).

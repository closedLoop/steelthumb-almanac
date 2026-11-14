---
type: Procedure
title: Tend and pick garden orach leaves
description: Dry-weather care and repeated young-leaf picking.
status: draft
sources:
- id: rhs-orach
  title: Royal Horticultural Society — Atriplex hortensis, garden orache; accessed 2026-09-28
  resource: https://www.rhs.org.uk/plants/84645/atriplex-hortensis/details
- id: johnnys-orach
  title: 'Johnny’s Selected Seeds — Orach (Mountain Spinach): Key Growing Information; accessed 2026-09-28'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/orach-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: RHS recommends full sun and well-drained soil for garden orache, with ample watering during
      dry weather to discourage bolting.
    applicability:
      conditions: UK horticultural guidance; no fixed irrigation volume or guarantee against flowering.
    evidence:
    - source_id: rhs-orach
      relation: supports
      locator: 'How to Grow: Cultivation'
  - id: pick
    kind: recommendation
    statement: Johnny’s advises beginning leaf picking when orach plants reach at least 1 foot tall, with
      further young leaves produced afterward.
    applicability:
      conditions: Supplier repeated-leaf route; plant height, not leaf length or cutting height.
    evidence:
    - source_id: johnnys-orach
      relation: supports
      locator: HARVEST
    quantity:
      property: harvest_plant_height
      unit: feet
      value: 1
      basis: Minimum plant-height cue for beginning leaf picking.
  relations:
  - predicate: applies_to
    target: /crops/orach.md
---

# Tend and pick garden orach leaves

For established [orach](../crops/orach.md) following the [sowing route](sow-orach.md). The RHS care and supplier harvest combination is an editorial adaptation, not a tested package.

<a id="site"></a>
RHS recommends full sun and well-drained soil for garden orache, with ample watering during dry weather to discourage bolting.[^rhs-orach]

<a id="pick"></a>
Johnny’s advises beginning leaf picking when orach plants reach at least 1 foot tall, with further young leaves produced afterward.[^johnnys-orach]

Editorial care: inspect root-zone moisture and drainage, then adjust watering to drying conditions without leaving standing water. Obtain a soil- and product-specific nutrient plan; neither inspected source establishes an orach fertilizer rate. Use fingers or clean scissors to remove selected young tender leaves, retaining growing foliage. No numerical harvest fraction or return interval is established; inspect new growth before picking again.

If leaf production slows, distinguish a developing flowering stalk from damage or wilt without flowering. Review recent dry periods and root-zone condition; restore suitable moisture where deficient and observe subsequent growth. Do not promise that watering reverses an already reproductive plant. For poor regrowth after picking, record the amount removed and allow recovery while investigating. Persistent damage or decline needs local diagnosis rather than assuming the plant is pest-proof.

Record leaf condition, flowering stage and subsequent growth. Storage, repeated-cut yield, seed saving and container feeding remain unresolved. [Sources](../sources/orach-research.md).


[^rhs-orach]: [Royal Horticultural Society — Atriplex hortensis, garden orache; accessed 2026-09-28](https://www.rhs.org.uk/plants/84645/atriplex-hortensis/details).
[^johnnys-orach]: [Johnny’s Selected Seeds — Orach (Mountain Spinach): Key Growing Information; accessed 2026-09-28](https://www.johnnyseeds.com/growers-library/vegetables/greens/orach-key-growing-information.html).

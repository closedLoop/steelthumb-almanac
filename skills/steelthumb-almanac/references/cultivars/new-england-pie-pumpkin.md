---
type: Cultivar
title: New England Pie pumpkin
description: Named culinary pumpkin identity and direct-seeded maturity estimate.
status: draft
sources:
- id: johnnys-new-england-pie
  title: Johnny’s Selected Seeds — New England Pie, product 592G.11
  resource: https://www.johnnyseeds.com/vegetables/pumpkins/pie-pumpkins/new-england-pie-organic-pumpkin-seed-592G.11.html
- id: rhs-new-england-pie
  title: Royal Horticultural Society — Cucurbita pepo New England Pie
  resource: https://www.rhs.org.uk/plants/364568/cucurbita-pepo-new-england-pie/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Johnny’s sells New England Pie as an open-pollinated Cucurbita pepo pie pumpkin.
    applicability:
      conditions: Named supplier stock; no inference about other pumpkin cultivars.
    evidence:
    - source_id: johnnys-new-england-pie
      relation: supports
      locator: Quick Facts; product description
  - id: maturity
    kind: descriptive
    statement: Johnny’s lists 105 days from direct seeding for New England Pie.
    applicability:
      conditions: Supplier planning estimate, not a guaranteed harvest date.
    evidence:
    - source_id: johnnys-new-england-pie
      relation: supports
      locator: Quick Facts; Growing Information — Days to maturity
    quantity:
      property: days_to_maturity
      unit: day
      value: 105
      basis: From direct seeding; not transplanting.
---

# New England Pie pumpkin

<a id="identity"></a>
Johnny’s sells New England Pie as an open-pollinated Cucurbita pepo pie pumpkin.[^johnnys-new-england-pie]

<a id="maturity"></a>
Johnny’s lists 105 days from direct seeding for New England Pie.[^johnnys-new-england-pie]

A named selection of the [food-pumpkin category](../crops/pumpkin.md). Retain the supplier label with the planting record. Follow [direct sowing](../procedures/sow-food-pumpkin.md), shared [care](../procedures/care-for-winter-squash.md) and [harvest](../procedures/harvest-food-pumpkin.md). Use maturity observations as well as the supplier estimate.

RHS has a same-name entry but marks its name status unresolved; it is not treated here as taxonomic confirmation.[^rhs-new-england-pie] The [named supplier layout](../procedures/sow-food-pumpkin.md#spacing) now resolves the bed-spacing decision. Final container design and local performance still need evidence. No superiority, geographic origin history or regional trial performance is asserted. [Source review](../sources/pumpkin-research.md).


[^johnnys-new-england-pie]: [Johnny’s Selected Seeds — New England Pie, product 592G.11](https://www.johnnyseeds.com/vegetables/pumpkins/pie-pumpkins/new-england-pie-organic-pumpkin-seed-592G.11.html).

[^rhs-new-england-pie]: [Royal Horticultural Society — Cucurbita pepo New England Pie](https://www.rhs.org.uk/plants/364568/cucurbita-pepo-new-england-pie/details).

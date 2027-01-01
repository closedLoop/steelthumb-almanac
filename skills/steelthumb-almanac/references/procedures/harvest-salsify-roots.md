---
type: Procedure
title: Lift salsify roots carefully
description: Regional harvest timing and a physical method that limits breakage.
status: draft
sources:
- id: rhs-salsify
  title: RHS Advice Team — How to Grow Salsify
  resource: https://www.rhs.org.uk/vegetables/salsify/grow-your-own
- id: johnny-salsify
  title: Johnny’s Selected Seeds — Mammoth Sandwich Island salsify, item 520
  resource: https://www.johnnyseeds.com/vegetables/salsify/mammoth-sandwich-island-salsify-seed-520.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: In the RHS UK route, root harvest begins around mid-autumn and can extend into early spring.
    applicability:
      conditions: Regional spring-sown crop, not an exact maturity date.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Harvesting
  - id: lift
    kind: recommendation
    statement: Ease roots out with a fork instead of pulling; slender roots break readily.
    applicability:
      conditions: Cultivated salsify root harvest.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Harvesting
  - id: frozen-ground
    kind: recommendation
    statement: Johnny’s advises late-fall digging before ground freezes, with spring harvest from retained
      roots in mild areas.
    applicability:
      conditions: Supplier seasonal branch; overwintering is conditional, not universal frost survival.
    evidence:
    - source_id: johnny-salsify
      relation: supports
      locator: Growing Information — HARVEST
  relations:
  - predicate: applies_to
    target: /crops/salsify.md
---

# Lift salsify roots carefully

For established [salsify](../crops/salsify.md), retain the sowing date and stock label. Have a garden fork and collection surface ready. Use the regional season and inspect a sample root before harvesting the whole planting.

<a id="season"></a>
In the RHS UK route, root harvest begins around mid-autumn and can extend into early spring.[^rhs-salsify]

<a id="lift"></a>
Ease roots out with a fork instead of pulling; slender roots break readily.[^rhs-salsify]

<a id="frozen-ground"></a>
Johnny’s advises late-fall digging before ground freezes, with spring harvest from retained roots in mild areas.[^johnny-salsify]

Editorial sequence: insert the fork beside the root zone, loosen beneath it and lever gently while supporting the root. Avoid spearing or bending it; lift once the surrounding soil releases. Record usable size and any branching or breakage, then use those observations in the [next crop's preparation](sow-care-salsify-uk.md#investigate).

Do not assume prolonged waterlogging or frozen ground is an acceptable holding system. Use the [winter harvest and storage guide](../guides/salsify-winter-harvest-storage.md) to compare regional cutoffs and storage requirements. Complete protection and packing/monitoring remain unresolved. For kitchen use, see the separately sourced [purée task](cook-salsify-puree.md). No storage duration is claimed. [Evidence](../sources/salsify-research.md).


[^rhs-salsify]: [RHS Advice Team — How to Grow Salsify](https://www.rhs.org.uk/vegetables/salsify/grow-your-own).
[^johnny-salsify]: [Johnny’s Selected Seeds — Mammoth Sandwich Island salsify, item 520](https://www.johnnyseeds.com/vegetables/salsify/mammoth-sandwich-island-salsify-seed-520.html).

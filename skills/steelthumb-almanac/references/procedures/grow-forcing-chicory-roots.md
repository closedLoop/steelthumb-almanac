---
type: Procedure
title: Grow roots for forcing chicory
description: UK root establishment with explicitly attributed supplier soil and cultivation guidance.
status: draft
sources:
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
- id: johnny-witloof-pdf
  title: Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: In the UK, sow forcing chicory outdoors in May–June.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Sowing — When to sow
  - id: sow
    kind: recommendation
    statement: Sow 1 cm deep in rows 30 cm apart; thin forcing plants to 15 cm apart.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: UK forcing branch; 30 cm rows and 15 cm final plants.
  - id: site
    kind: recommendation
    statement: Use full sun and loose, well-drained soil with moderate fertility.
    applicability:
      conditions: Supplier Belgian endive root-production guidance; combined here with RHS UK calendar.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 1 — SITE SELECTION AND SOIL PREPARATION
  - id: water
    kind: recommendation
    statement: Water thoroughly during dry weather.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Watering
  - id: weed
    kind: recommendation
    statement: Control weeds with shallow cultivation; avoid excessive hilling.
    applicability:
      conditions: Supplier root-production guidance; excessive hilling is associated with crown rot in
        wet weather.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 1 — GROWING ON
  relations:
  - predicate: applies_to
    target: /crops/chicory-forcing.md
---

# Grow roots for forcing chicory

Have labeled forcing-chicory seed, prepared ground, water and row markers. This route combines an RHS UK calendar/layout with supplier soil and cultivation advice; it is not a field-tested combined treatment. Use actual soil information before selecting fertilizer; no universal application rate is established.

<a id="season"></a>
In the UK, sow forcing chicory outdoors in May–June.[^rhs-chicory]

<a id="sow"></a>
Sow 1 cm deep in rows 30 cm apart; thin forcing plants to 15 cm apart.[^rhs-chicory]

<a id="site"></a>
Use full sun and loose, well-drained soil with moderate fertility.[^johnny-witloof-pdf]

<a id="water"></a>
Water thoroughly during dry weather.[^rhs-chicory]

<a id="weed"></a>
Control weeds with shallow cultivation; avoid excessive hilling.[^johnny-witloof-pdf]

## Observe the root crop

Editorial checks: retain variety, sowing date, thinning and irrigation records. Distinguish a flowering stalk from normal leaf growth and inspect moisture and recent weather if growth stalls. RHS warns that early cold exposure and hot/dry conditions can promote bolting.[^rhs-chicory] Correct identified dryness using the water instruction, but do not assume a flowering plant returns to the intended root condition. Crown damage or unexplained decline needs local diagnosis.

Proceed to [root preparation](prepare-chicory-for-forcing.md) at the applicable seasonal stage, checking roots rather than treating foliage harvest as completion. Numeric bag depth, root-production pot count and named-cultivar timing remain unresolved. [Crop hub](../crops/chicory-forcing.md).


[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).
[^johnny-witloof-pdf]: [Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf).

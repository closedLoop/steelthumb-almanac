---
type: Procedure
title: Care for and investigate endive
description: Moisture, optional feeding and distinct bolting or emergence checks.
status: draft
sources:
- id: rhs-endive
  title: RHS Advice Team — How to Grow Endive (undated)
  resource: https://www.rhs.org.uk/vegetables/endive/grow-your-own
- id: johnny-endive
  title: 'Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water regularly, especially containers, and remove competing weeds.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Feeding is usually unnecessary; light soils and containers may receive fortnightly liquid
      feed in summer.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Feeding
    quantity:
      property: optional_feeding_interval
      unit: week
      value: 2
      basis: General-purpose organic liquid feed; use product dilution.
  - id: bolting
    kind: descriptive
    statement: Heat, dryness or cold exposure when young can promote bolting.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Problem Solving
  - id: heat-dormancy
    kind: descriptive
    statement: Johnny’s warns of seed thermal dormancy above 77°F and gives 60–68°F as its germination
      optimum.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: THERMAL DORMANCY
    quantity:
      property: thermal_dormancy_threshold
      unit: degF
      value: 77
      basis: Above this temperature; separate supplier optimum 60–68°F.
  relations:
  - predicate: applies_to
    target: /crops/endive.md
---

# Care for and investigate endive

Use established [endive or escarole](../crops/endive.md) from the [sowing route](sow-endive.md). Retain cultivar, sowing conditions, watering history and the medium/fertilizer label.

<a id="water"></a>
Water regularly, especially containers, and remove competing weeds.[^rhs-endive]

<a id="feed"></a>
Feeding is usually unnecessary; light soils and containers may receive fortnightly liquid feed in summer.[^rhs-endive]

<a id="bolting"></a>
Heat, dryness or cold exposure when young can promote bolting.[^rhs-endive]

<a id="heat-dormancy"></a>
Johnny’s warns of seed thermal dormancy above 77°F and gives 60–68°F as its germination optimum.[^johnny-endive]

Follow the chosen feed’s dilution and application label rather than infer a dose from the interval. Inspect moisture and drainage separately; extra watering is not an automatic response to every wilted plant. The supplier germination threshold is a supplementary diagnostic reference, not a replacement for the UK seasonal window.

Distinguish failure to emerge from an established plant sending up a flower stem. For poor emergence, review seedbed heat, moisture, depth and seed condition; for flowering, review the plant’s early cold and later heat/drought history. Correct observed stress for remaining plants or the next sowing, without promising to reverse bolting. Chewed leaves or decay require direct inspection rather than a temperature-only diagnosis. Record follow-up observations separately from proposed explanations.

At mature-head stage, select [optional blanching](blanch-endive.md) or go to [harvest](harvest-endive.md). Full pest/disease treatment and nutrient-solution settings are not established.


[^rhs-endive]: [RHS Advice Team — How to Grow Endive (undated)](https://www.rhs.org.uk/vegetables/endive/grow-your-own).
[^johnny-endive]: [Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html).

---
type: Procedure
title: Direct-sow seeded watermelon in Iowa gardens
description: One regional hill-sowing branch with temperature, depth, layout and thinning.
status: draft
sources:
- id: isu-watermelon
  title: Aaron Steil — Growing Watermelon in the Home Garden, Iowa State Extension, reviewed July 2024
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-watermelon-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use full sun and fertile, well-drained ground.
    applicability:
      conditions: Iowa home-garden route.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: Site Requirements
  - id: temperature
    kind: recommendation
    statement: Sow after frost danger passes and soil warms to 60–70 °F.
    applicability:
      conditions: Iowa outdoor planting condition, not an optimum germination range.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: When to Plant
    quantity:
      property: planting_soil_temperature
      unit: degF
      min: 60
      max: 70
      basis: Source planting range; frost danger must also pass.
  - id: sow
    kind: recommendation
    statement: Sow four or five seeds per hill, 1 inch deep.
    applicability:
      conditions: Seeded watermelon direct-sowing route.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: How to Plant
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Four or five seeds per hill.
  - id: layout
    kind: recommendation
    statement: Space hills 2–3 feet apart and rows 6–8 feet apart.
    applicability:
      conditions: Iowa hill layout; not individual-plant spacing.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: How to Plant
    quantity:
      property: hill_spacing
      unit: ft
      min: 2
      max: 3
      basis: Rows 6–8 ft apart; retained plants per hill specified separately.
  - id: thin
    kind: recommendation
    statement: At one or two true leaves, retain two or three healthy, well-spaced seedlings per hill.
    applicability:
      conditions: Direct-sown hills, not nursery pots.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: How to Plant
    quantity:
      property: retained_plants
      unit: plant/hill
      min: 2
      max: 3
      basis: Thin at one or two true leaves.
  relations:
  - predicate: applies_to
    target: /crops/watermelon.md
---

# Direct-sow seeded watermelon in Iowa gardens

Gather labeled seeded [watermelon](../crops/watermelon.md) seed, a soil thermometer, measuring tools and water. Before sowing, compare the packet's maturity basis with the local warm season. Resolve soil amendment needs using a soil test and product directions. Seedless stock needs a separate germination and pollenizer plan; this procedure does not supply one.

<a id="site"></a>
Use full sun and fertile, well-drained ground.[^isu-watermelon]

<a id="temperature"></a>
Sow after frost danger passes and soil warms to 60–70 °F.[^isu-watermelon]

<a id="sow"></a>
Sow four or five seeds per hill, 1 inch deep.[^isu-watermelon]

<a id="layout"></a>
Space hills 2–3 feet apart and rows 6–8 feet apart.[^isu-watermelon]

<a id="thin"></a>
At one or two true leaves, retain two or three healthy, well-spaced seedlings per hill.[^isu-watermelon]

Editorial sequence: prepare the selected area, mark rows and hills, sow at the stated depth, cover and water gently. Label the variety and sowing date. Inspect emergence and thin at the stated leaf stage. The inspected passage does not prescribe a mound height; do not invent one from the word hill. Check moisture and temperature if emergence is uneven, and inspect a failed seed before assuming the whole lot is dead.

Follow [care](care-watermelon.md), then [harvest](harvest-watermelon.md). Fertilizer dose depends on the soil-test interpretation and product; no generic dose is implied. Transplanting, protected early planting and container establishment are separate incomplete branches. [Sources](../sources/watermelon-research.md).


[^isu-watermelon]: [Aaron Steil — Growing Watermelon in the Home Garden, Iowa State Extension, reviewed July 2024](https://yardandgarden.extension.iastate.edu/how-to/growing-watermelon-home-garden).

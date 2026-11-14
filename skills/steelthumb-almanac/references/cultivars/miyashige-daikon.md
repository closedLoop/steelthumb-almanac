---
type: Cultivar
title: Miyashige daikon
description: Fall-harvest selection with supplier-defined root dimensions and maturity basis.
status: draft
sources:
- id: johnny-miyashige
  title: Johnny’s Selected Seeds — Miyashige, item 625
  resource: https://www.johnnyseeds.com/vegetables/radishes/miyashige-radish-seed-625.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fall-type
    kind: descriptive
    statement: Miyashige is sold as a Japanese-type fall-harvest daikon.
    applicability:
      conditions: Johnny’s item 625; seasonal recommendation must be matched to location.
    evidence:
    - source_id: johnny-miyashige
      relation: supports
      locator: Description
  - id: size
    kind: recommendation
    statement: The supplier describes average roots as 16–18 inches long and 2½–3 inches wide.
    applicability:
      conditions: Miyashige description, not guaranteed size or minimum container dimensions.
    evidence:
    - source_id: johnny-miyashige
      relation: supports
      locator: Description
    quantity:
      property: root_length
      unit: in
      min: 16
      max: 18
      basis: Supplier average length; width 2.5–3 inches.
  - id: timing
    kind: recommendation
    statement: Johnny’s lists about 50 days from direct seeding to harvest for Miyashige.
    applicability:
      conditions: Supplier planning estimate, not a promise under other climates.
    evidence:
    - source_id: johnny-miyashige
      relation: supports
      locator: Quick Facts; Growing Information — DAYS TO MATURITY
    quantity:
      property: days_to_harvest
      unit: day
      value: 50
      basis: From direct seeding; approximate cultivar estimate.
  relations:
  - predicate: cultivar_of
    target: /crops/daikon.md
---

# Miyashige daikon

<a id="fall-type"></a>
Miyashige is sold as a Japanese-type fall-harvest daikon.[^johnny-miyashige]

<a id="size"></a>
The supplier describes average roots as 16–18 inches long and 2½–3 inches wide.[^johnny-miyashige]

<a id="timing"></a>
Johnny’s lists about 50 days from direct seeding to harvest for Miyashige.[^johnny-miyashige]

A [daikon](../crops/daikon.md) selection supplied as Johnny’s item 625. Retain the lot/packet. The supplier's July/early-August sowing description is a regional seasonal lead, not a worldwide calendar. Confirm local sowing timing before using the [growing route](../procedures/sow-care-miyashige-daikon.md).

Use the root description to inspect a sample at [harvest](../procedures/harvest-daikon.md), not to infer a required container volume or force every root to reach an advertised size. Pickling/storage marketing is not a preservation recipe. [Evidence](../sources/daikon-research.md).


[^johnny-miyashige]: [Johnny’s Selected Seeds — Miyashige, item 625](https://www.johnnyseeds.com/vegetables/radishes/miyashige-radish-seed-625.html).

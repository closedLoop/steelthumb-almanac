---
type: Procedure
title: Establish summer savory
description: Direct sow a frost-relative ground crop or plant rooted nursery stock.
status: draft
sources:
- id: johnny-summer-savory
  title: 'Johnny’s Selected Seeds — Summer Savory: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/herbs/savory/summer-savory-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: recommendation
    statement: After the last frost, sow summer savory shallowly at 1–2 seeds per inch, leaving access
      to light; keep the seedbed moist through germination.
    applicability:
      conditions: Summer savory, Johnny’s frost-relative direct-seed route.
    evidence:
    - source_id: johnny-summer-savory
      relation: supports
      locator: 'Sowing: Direct seed'
    quantity:
      property: seed_density
      unit: seed/in
      min: 1
      max: 2
      basis: Linear seed row, not area; exact cover depth unspecified.
  - id: thin
    kind: recommendation
    statement: Thin summer savory to 8 inches between plants in rows 18 inches apart, keeping young seedlings
      well watered.
    applicability:
      conditions: Summer savory, Johnny’s frost-relative direct-seed route.
    evidence:
    - source_id: johnny-summer-savory
      relation: supports
      locator: 'Sowing: Direct seed'
    quantity:
      property: plant_spacing
      unit: in
      value: 8
      basis: After thinning; row spacing 18 inches.
  - id: site
    kind: recommendation
    statement: Choose sun and medium-rich, sandy soil for summer savory.
    applicability:
      conditions: Summer savory, Johnny’s frost-relative direct-seed route.
    evidence:
    - source_id: johnny-summer-savory
      relation: supports
      locator: Light Preference; Soil Requirements
  relations:
  - predicate: applies_to
    target: /crops/summer-savory.md
---

# Establish summer savory

Have labeled Satureja hortensis seed, a known local last-frost date and a prepared seedbed. The supplier gives shallow sowing with light access rather than a numeric burial depth; obtain packet clarification if the sowing equipment requires one.

<a id="seed"></a>
After the last frost, sow summer savory shallowly at 1–2 seeds per inch, leaving access to light; keep the seedbed moist through germination.[^johnny-summer-savory]

<a id="thin"></a>
Thin summer savory to 8 inches between plants in rows 18 inches apart, keeping young seedlings well watered.[^johnny-summer-savory]

<a id="site"></a>
Choose sun and medium-rich, sandy soil for summer savory.[^johnny-summer-savory]

Mark the row and date. Inspect moisture and emergence; avoid treating missing seedlings as proof of poor seed before reviewing temperature, drying and burial. The supplier reports germination at 18–21°C but separately specifies warmer daytime conditions for its indoor branch; these are not interchangeable settings. This procedure uses the outdoor branch, not a combined nursery schedule.

For a container, begin with labeled rooted nursery stock and use the [shared planting and pot setup](care-for-savory.md#plant). This does not establish a seed density for that pot. The one-plant pot layout is explicitly editorial. Follow [water checks](care-for-savory.md#water), then [fresh shoot harvest](harvest-savory-leaves.md). Indoor propagation and year-round controlled production remain uncompleted routes.

[Crop](../crops/summer-savory.md) · [Sources](../sources/savory-research.md).


[^johnny-summer-savory]: [Johnny’s Selected Seeds — Summer Savory: Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/savory/summer-savory-key-growing-information.html).

---
type: Procedure
title: Plant soybean for mature grain
description: Scoped Tamil Nadu establishment with cultivar and soil inputs kept explicit.
status: draft
sources:
- id: tnau-soy
  title: TNAU — Soybean crop production, updated 10 June 2013
  resource: https://agritech.tnau.ac.in/agriculture/pulses_soybean.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: TNAU sows soybean 2–3 cm deep, with 30 cm rows and 5 cm between plants.
    applicability:
      conditions: Tamil Nadu field guidance; not a universal cultivar density.
    evidence:
    - source_id: tnau-soy
      relation: supports
      locator: Management of Field Operations, Sowing; Rainfed Soyabean, Spacing
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Depth below soil surface; row and plant distances retained in statement.
  - id: water
    kind: recommendation
    statement: Irrigate immediately after sowing.
    applicability:
      conditions: TNAU irrigated establishment branch; water amount depends on the actual soil.
    evidence:
    - source_id: tnau-soy
      relation: supports
      locator: Water Management
  - id: nutrition
    kind: recommendation
    statement: Use soil-test fertilizer recommendations where available.
    applicability:
      conditions: TNAU rainfed branch; no blanket dose transferred to another soil.
    evidence:
    - source_id: tnau-soy
      relation: supports
      locator: Rainfed Soyabean, Fertilizer Application
  relations:
  - predicate: applies_to
    target: /crops/soybean-grain.md
---

# Plant soybean for mature grain

## Prerequisites

Confirm a labeled food-purpose soybean cultivar and local planting window. Use the [maturity-selection boundary](../crops/soybean-grain.md#maturity), actual seed germination and treatment label. Prepare a measured bed with drainage, water access, depth marker and labels. Obtain local light/exposure guidance and a soil assessment. Confirm whether a compatible soybean inoculant is needed and follow its current product directions; no generic inoculant dose is established here.

<a id="sow"></a>
TNAU sows soybean 2–3 cm deep, with 30 cm rows and 5 cm between plants.[^tnau-soy]

<a id="water"></a>
Irrigate immediately after sowing.[^tnau-soy]

<a id="nutrition"></a>
Use soil-test fertilizer recommendations where available.[^tnau-soy]

Editorial execution: choose the applicable irrigated or rainfed branch, mark rows and intended final plant positions, sow at the supported depth, cover and label the date. Plant spacing is not a promise of final establishment; record emerged plants and gaps before deciding whether repair is needed. Resolve a failed-emergence patch by checking missing versus rotted or ungerminated seed, soil moisture and seed-lot information. Seek seed-supplier or local advice before resowing the same conditions.

TNAU's seasonal table offers multiple named varieties and production contexts; this page does not export its calendar worldwide. Its rainfed nutrition advice and irrigated sowing/water branch are identified separately. Local nutrient quantities, germination-adjusted seed rate, inoculant compatibility and subsequent water amount remain unresolved. Do not borrow the denser or wider layout of an unrelated edamame selection without evidence. Continue [care](care-for-soybean-grain.md) and [harvest](harvest-soybean-grain.md). [Crop hub](../crops/soybean-grain.md).


[^tnau-soy]: [TNAU — Soybean crop production, updated 10 June 2013](https://agritech.tnau.ac.in/agriculture/pulses_soybean.html).

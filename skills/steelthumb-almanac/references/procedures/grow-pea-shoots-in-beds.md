---
type: Procedure
title: Grow pea shoots in beds
description: Pacific Northwest field row route for a shoot-first crop.
status: draft
sources:
- id: pnw-shoots
  title: Miles, O’Dea, Daniels and King — Pea Shoots, PNW567
  resource: https://wpcdn.web.wsu.edu/extension/uploads/sites/25/PNW567.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Avoid waterlogged or compacted soil, and use a soil test to determine fertility amendments.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 2 — Soils; Soil Testing and Nutrient Applications
  - id: season
    kind: recommendation
    statement: For spring field sowing, wait for soil at 40°F and dry enough to work.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 7 — Planting
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degF
      value: 40
      basis: Pacific Northwest spring field route; a threshold, not an air-temperature target.
  - id: sow
    kind: recommendation
    statement: Sow 1–1½ inches deep, 2–4 inches apart in rows at least 6 inches apart.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 7 — Planting
    quantity:
      property: sowing_depth
      unit: in
      min: 1
      max: 1.5
      basis: PNW row branch; within-row spacing 2–4 inches and minimum row spacing 6 inches.
  - id: weeds
    kind: recommendation
    statement: Control weeds before and during establishment so they are not collected with shoots.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF pp. 7–8 — Weed Control
  - id: water
    kind: recommendation
    statement: Reduce irrigation when water pools; persistent pooling calls for improved drainage before
      future plantings.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 9 — Irrigation
  relations:
  - predicate: applies_to
    target: /crops/pea-shoots.md
---

# Grow pea shoots in beds

Choose identified culinary peas, shoot-first versus pod-first purpose, a reachable bed and locally appropriate sowing conditions. Obtain soil-test recommendations and assess pea disease history. The source describes cultivar differences; this draft does not assign every snow pea or snap pea the same resistance.

<a id="site"></a>
Avoid waterlogged or compacted soil, and use a soil test to determine fertility amendments.[^pnw-shoots]

<a id="season"></a>
For spring field sowing, wait for soil at 40°F and dry enough to work.[^pnw-shoots]

<a id="sow"></a>
Sow 1–1½ inches deep, 2–4 inches apart in rows at least 6 inches apart.[^pnw-shoots]

<a id="weeds"></a>
Control weeds before and during establishment so they are not collected with shoots.[^pnw-shoots]

<a id="water"></a>
Reduce irrigation when water pools; persistent pooling calls for improved drainage before future plantings.[^pnw-shoots]

Editorial field walk: prepare the assessed bed, mark accessible rows, sow and cover at the selected depth, and provide moisture for establishment when rainfall is insufficient. Inspect emergence, weed contamination and soil condition. Adjust irrigation to rainfall, soil and stage rather than copying a greenhouse watering frequency. Keep any nutrient inputs specific to the soil report and product.

For yellowing or stunting, check drainage, compaction and root condition before attributing it to nutrient shortage. Similar above-ground signs can have different causes; persistent decline needs plant-health diagnosis. Record any response and subsequent growth. A treatment labeled only for harvested pea pods may not address shoot harvest; resolve the actual crop use before applying it.

This is the source's row branch. Its much denser bed option, winter high-tunnel settings and repeated-harvest fertility require separate decisions. No field inoculant protocol is transferred to short-cycle trays. Continue to [field tip harvest](harvest-field-pea-shoots.md). [Crop](../crops/pea-shoots.md) · [Sources](../sources/pea-shoots-research.md).


[^pnw-shoots]: [Miles, O’Dea, Daniels and King — Pea Shoots, PNW567](https://wpcdn.web.wsu.edu/extension/uploads/sites/25/PNW567.pdf).

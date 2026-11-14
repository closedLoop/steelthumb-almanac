---
type: Procedure
title: Direct sow garden orach
description: Supplier seed depth and final spacing for leaf production.
status: draft
sources:
- id: johnnys-orach
  title: 'Johnny’s Selected Seeds — Orach (Mountain Spinach): Key Growing Information; accessed 2026-09-28'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/orach-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Johnny’s advises sowing orach seed 1–2 inches apart and covering it 1/4 inch deep.
    applicability:
      conditions: Johnny’s culinary orach supplier directions; no named cultivar or geographically universal
        calendar.
    evidence:
    - source_id: johnnys-orach
      relation: supports
      locator: CULTURE
    quantity:
      property: sowing_depth
      unit: inches
      value: 0.25
      basis: Covering depth; initial seed spacing separately retained.
  - id: thin
    kind: recommendation
    statement: Use rows 18–30 inches apart and thin orach to 6–10 inches between plants.
    applicability:
      conditions: Johnny’s culinary orach supplier directions; no named cultivar or geographically universal
        calendar.
    evidence:
    - source_id: johnnys-orach
      relation: supports
      locator: CULTURE
    quantity:
      property: plant_spacing
      unit: inches
      min: 6
      max: 10
      basis: Final within-row spacing; row spacing separately retained.
  relations:
  - predicate: applies_to
    target: /crops/orach.md
---

# Direct sow garden orach

For labeled [orach](../crops/orach.md) seed. Johnny’s identifies early spring through midsummer as its planting window; map that seasonal wording to local conditions before sowing rather than assign it to every climate.[^johnnys-orach] Use the [sunny, drained site](tend-and-pick-orach.md#site), retaining packet and lot details.

<a id="sow"></a>
Johnny’s advises sowing orach seed 1–2 inches apart and covering it 1/4 inch deep.[^johnnys-orach]

<a id="thin"></a>
Use rows 18–30 inches apart and thin orach to 6–10 inches between plants.[^johnnys-orach]

Editorial execution: prepare and mark the bed, sow and cover to depth, then inspect seedbed moisture while waiting for emergence. Thin after seedlings can be distinguished reliably; no exact thinning age or seedling height is established. No germination temperature or time interval is promised.

If emergence is patchy, compare sowing depth, crusting, actual temperature, moisture distribution and seed-lot condition before resowing. Distinguish a seed failing to emerge from a seedling lost after emergence. Obtain lot-specific germination advice where needed. Continue [care and picking](tend-and-pick-orach.md). Nursery transplanting, substrate choice and container dimensions require additional evidence. [Sources](../sources/orach-research.md).


[^johnnys-orach]: [Johnny’s Selected Seeds — Orach (Mountain Spinach): Key Growing Information; accessed 2026-09-28](https://www.johnnyseeds.com/growers-library/vegetables/greens/orach-key-growing-information.html).

---
type: Procedure
title: Direct sow magenta spreen
description: Supplier spring sowing with explicit density and germination gaps.
status: draft
sources:
- id: johnnys-spreen
  title: 'Johnny’s Selected Seeds — Magenta Spreen: Key Growing Information; accessed 2026-09-28'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/magenta-spreen-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Johnny’s advises early-spring direct sowing as soon as soil can be worked, covering magenta
      spreen seed 1/2 inch deep.
    applicability:
      conditions: Johnny’s magenta spreen seed instructions; seasonal supplier guidance, not a named local
        trial.
    evidence:
    - source_id: johnnys-spreen
      relation: supports
      locator: CULTURE, direct-seeding paragraph
    quantity:
      property: sowing_depth
      unit: inches
      value: 0.5
      basis: Seed covering depth for direct sowing.
  - id: density
    kind: recommendation
    statement: The supplier specifies 20 seeds per foot of row, with rows 18–30 inches apart.
    applicability:
      conditions: Johnny’s magenta spreen seed instructions; seasonal supplier guidance, not a named local
        trial.
    evidence:
    - source_id: johnnys-spreen
      relation: supports
      locator: CULTURE, direct-seeding paragraph
    quantity:
      property: linear_seeding_rate
      unit: seeds/foot
      value: 20
      basis: Initial linear sowing rate, not final plant density.
  relations:
  - predicate: applies_to
    target: /crops/magenta-spreen.md
---

# Direct sow magenta spreen

Use labeled [magenta spreen](../crops/magenta-spreen.md) seed and the [selected site](tend-and-pick-magenta-spreen.md#site). Interpret spring locally; do not assign a northern-hemisphere month to every region.

<a id="sow"></a>
Johnny’s advises early-spring direct sowing as soon as soil can be worked, covering magenta spreen seed 1/2 inch deep.[^johnnys-spreen]

<a id="density"></a>
The supplier specifies 20 seeds per foot of row, with rows 18–30 inches apart.[^johnnys-spreen]

Editorial execution: mark the rows, sow and cover to depth, then inspect surface and root-zone moisture rather than impose a fixed watering interval. Record emergence over time before filling apparent gaps. The source supplies no final thinning distance for this direct-sown route; obtain lot/purpose-specific guidance before designing a widely spaced mature-plant stand. Do not borrow orach spacing merely because both are salad crops.

For uneven emergence, inspect sowing depth, crusting, temperature, wet/dry patches and lot condition. Supplier nursery instructions mention a cold treatment, but this is not automatically required for every direct-sown lot. Diagnose the actual route before treating or discarding seed. Keep unresolved emergence duration explicit.

Continue [care and leaf picking](tend-and-pick-magenta-spreen.md). The source also discusses nursery and winter-protected branches; these are not complete procedures here because transplant readiness, final layout and winter environmental controls require further inspection. [Sources](../sources/magenta-spreen-research.md).


[^johnnys-spreen]: [Johnny’s Selected Seeds — Magenta Spreen: Key Growing Information; accessed 2026-09-28](https://www.johnnyseeds.com/growers-library/vegetables/greens/magenta-spreen-key-growing-information.html).

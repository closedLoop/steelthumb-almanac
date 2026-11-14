---
type: Procedure
title: Establish DB3 African eggplant transplants
description: Northern Tanzania nursery and field establishment with explicit layout inputs.
status: draft
sources:
- id: trellis-tanzania-vegetables
  title: Horticulture Innovation Lab Trellis Fund / HORTI Tengeru project — Improved Vegetable Production
    and Mulching Technology in Northern Tanzania; date unspecified
  resource: https://horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/Improved-vegetable-production-mulching-manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow seed 1 cm deep and water immediately.
    applicability:
      conditions: Northern Tanzania training manual focused on DB3 African eggplant with Tanya tomato
        and local nightshade; selected general nursery steps applied within that stated scope.
    evidence:
    - source_id: trellis-tanzania-vegetables
      relation: supports
      locator: Printed p. 13, Seed Preparation and Sowing
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Seed covering depth in trays, pots or seedbeds.
  - id: water
    kind: recommendation
    statement: Keep nursery medium moist and well drained without standing water.
    applicability:
      conditions: Northern Tanzania training manual focused on DB3 African eggplant with Tanya tomato
        and local nightshade; selected general nursery steps applied within that stated scope.
    evidence:
    - source_id: trellis-tanzania-vegetables
      relation: supports
      locator: Printed pp. 8–9, Water Management
  - id: ready
    kind: recommendation
    statement: Transplant eggplant seedlings with 4–7 true leaves and a height of 10–15 cm.
    applicability:
      conditions: Northern Tanzania training manual focused on DB3 African eggplant with Tanya tomato
        and local nightshade; selected general nursery steps applied within that stated scope.
    evidence:
    - source_id: trellis-tanzania-vegetables
      relation: supports
      locator: Printed p. 15, Timing
    quantity:
      property: transplant_height
      unit: cm
      min: 10
      max: 15
      basis: Height with stated true-leaf criterion, not age alone.
  - id: harden
    kind: recommendation
    statement: Harden seedlings by reducing watering and removing nursery shade before transplanting.
    applicability:
      conditions: Northern Tanzania training manual focused on DB3 African eggplant with Tanya tomato
        and local nightshade; selected general nursery steps applied within that stated scope.
    evidence:
    - source_id: trellis-tanzania-vegetables
      relation: supports
      locator: Printed p. 15, Hardening off
  - id: move
    kind: recommendation
    statement: Move seedlings in morning or evening, preserve roots, keep them moist and shaded, and water
      after planting.
    applicability:
      conditions: Northern Tanzania training manual focused on DB3 African eggplant with Tanya tomato
        and local nightshade; selected general nursery steps applied within that stated scope.
    evidence:
    - source_id: trellis-tanzania-vegetables
      relation: supports
      locator: Printed p. 15, Field Preparation and Transplanting
  relations:
  - predicate: applies_to
    target: /crops/african-eggplant.md
---

# Establish DB3 African eggplant transplants

For labeled DB3, a fruit-purpose [African eggplant](../crops/african-eggplant.md). Retain the seed packet and lot, and select a locally suitable field window. This regional route is not a worldwide calendar or a method for Shum leaves or gboma.

Before sowing, obtain clean nursery containers or a prepared seedbed, an aerated seed-starting medium, reliable water and a protected nursery position. Select a field layout with local crop advice: the manual gives a broad square-spacing range, without explaining which condition selects each density. Do not treat the [research trial spacing](../guides/african-eggplant-establishment-evidence.md#layout) as a proven optimum. A [Mvomero regional layout report](../guides/african-eggplant-establishment-evidence.md#regional-layout) is now available, but does not identify DB3 or establish optimal density. Complete a soil/product-specific nutrient plan before field planting.

<a id="sow"></a>
Sow seed 1 cm deep and water immediately.[^trellis-tanzania-vegetables]

<a id="water"></a>
Keep nursery medium moist and well drained without standing water.[^trellis-tanzania-vegetables]

<a id="ready"></a>
Transplant eggplant seedlings with 4–7 true leaves and a height of 10–15 cm.[^trellis-tanzania-vegetables]

<a id="harden"></a>
Harden seedlings by reducing watering and removing nursery shade before transplanting.[^trellis-tanzania-vegetables]

<a id="move"></a>
Move seedlings in morning or evening, preserve roots, keep them moist and shaded, and water after planting.[^trellis-tanzania-vegetables]

Editorial execution: use the actual seed/medium instructions for seed number per cell and feeding. During acclimation inspect plants frequently; reduced watering does not mean allowing destructive wilt. Keep date, leaf count, height and root condition records. Make a planting hole that accommodates the root ball, preserving its nursery level and avoiding burial of the stem; this simplified handling instruction is an editorial adaptation. Check moisture and survival after planting.

For wilt, distinguish dry medium from wet poorly drained medium and inspect roots/stems for injury. Persistent collapse needs local diagnosis. The [Tanzanian study](../guides/african-eggplant-establishment-evidence.md) did not establish one universal wilt cause. Do not apply fungicide or extra fertilizer solely from a colour or wilt symptom. Nursery temperature, hardening duration, exact field layout and container production remain unresolved inputs. Continue [care and fruit harvest](tend-and-harvest-db3-african-eggplant.md). [Sources](../sources/african-eggplant-research.md).


[^trellis-tanzania-vegetables]: [Horticulture Innovation Lab Trellis Fund / HORTI Tengeru project — Improved Vegetable Production and Mulching Technology in Northern Tanzania; date unspecified](https://horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/Improved-vegetable-production-mulching-manual.pdf).

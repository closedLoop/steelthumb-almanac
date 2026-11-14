---
type: Procedure
title: Raise celery seedlings for outdoor planting
description: Johnny’s Tango product-page nursery route, with explicit outdoor handoff.
status: draft
sources:
- id: johnny-tango
  title: Johnny’s Selected Seeds — Tango Organic Celery Seed, 647G (undated)
  resource: https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celery/tango-organic-celery-seed-647G.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lead-time
    kind: recommendation
    statement: Start seed 10–12 weeks before planned outdoor transplanting.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: sowing_lead_time
      unit: week
      min: 10
      max: 12
      basis: Before transplant date; choose the local planting window first.
  - id: sow
    kind: recommendation
    statement: Sow six seeds per inch, ⅛ inch deep, in open flats or plug trays.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: sowing_depth
      unit: in
      value: 0.125
      basis: Product-page nursery sowing; density is linear, not per cell.
  - id: germinate
    kind: recommendation
    statement: Keep the medium moist and, if possible, maintain 70–75°F during germination.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: germination_temperature
      unit: degF
      min: 70
      max: 75
      basis: Source does not specify sensor position.
  - id: grow-on
    kind: recommendation
    statement: After emergence, temperatures can be reduced to 60–70°F.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: seedling_temperature
      unit: degF
      min: 60
      max: 70
      basis: After emergence, not cold hardening.
  - id: pot-on
    kind: recommendation
    statement: At two true leaves, move seedlings into 72-cell plug trays.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: potting_leaf_count
      unit: leaf
      value: 2
      basis: True leaves, not cotyledons; source tray specification retained in statement.
  - id: harden
    kind: recommendation
    statement: Reduce watering for 7–10 days when hardening; do not harden celery by lowering temperature.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: BOLTING
    quantity:
      property: hardening_duration
      unit: day
      min: 7
      max: 10
      basis: Reduced watering before outdoor transplanting; not complete withholding.
  - id: field-layout
    kind: recommendation
    statement: In warm, settled weather, plant 6–8 inches apart in rows 24–36 inches apart.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: plant_spacing
      unit: in
      min: 6
      max: 8
      basis: Johnny’s field layout; row range separately stated.
  relations:
  - predicate: applies_to
    target: /crops/celery.md
  - predicate: applies_to
    target: /cultivars/celery-tango.md
---

# Raise celery seedlings for outdoor planting

This is a nursery branch for [stalk celery](../crops/celery.md). Use labeled [Tango celery](../cultivars/celery-tango.md), suitable seed-starting medium, open flats or plug trays, a thermometer, water, light and a place where temperature can be managed. Select a local frost-safe planting window before scheduling sowing. This supplier branch differs from RHS surface sowing; do not mix depths without recording the chosen method.

<a id="lead-time"></a>
Start seed 10–12 weeks before planned outdoor transplanting.[^johnny-tango]

<a id="sow"></a>
Sow six seeds per inch, ⅛ inch deep, in open flats or plug trays.[^johnny-tango]

<a id="germinate"></a>
Keep the medium moist and, if possible, maintain 70–75°F during germination.[^johnny-tango]

<a id="grow-on"></a>
After emergence, temperatures can be reduced to 60–70°F.[^johnny-tango]

<a id="pot-on"></a>
At two true leaves, move seedlings into 72-cell plug trays.[^johnny-tango]

Editorial nursery checks: inspect medium moisture and emergence, provide adequate light as plants grow, and follow the actual medium’s nutrient directions. The source does not specify lighting intensity, photoperiod or seedling feed rate. Those remain inputs for an automated nursery. The linear sowing density is easiest to interpret in an open flat; it is not a six-seed-per-cell instruction.

## Harden and plant

<a id="harden"></a>
Reduce watering for 7–10 days when hardening; do not harden celery by lowering temperature.[^johnny-tango]

<a id="field-layout"></a>
In warm, settled weather, plant 6–8 inches apart in rows 24–36 inches apart.[^johnny-tango]

Reduced watering is not an instruction to dry the medium completely. Retain the [celery moisture requirement](care-for-celery.md#water) and check plants during the transition. Use the [container-level planting depth](plant-celery.md#depth), an explicit San Diego reference transfer. The [UK young-plant cold condition](plant-celery.md#cold) and the supplier’s warning against cold hardening are compatible cautions, not interchangeable numerical exposure tests.

Continue with [care](care-for-celery.md) and [harvest](harvest-celery.md). Record dates, seed lot, chosen layout and deviations. If using the UK block spacing instead of the supplier rows, label that adaptation. No container volume, greenhouse finishing program or soilless nutrient solution is established.


[^johnny-tango]: [Johnny’s Selected Seeds — Tango Organic Celery Seed, 647G (undated)](https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celery/tango-organic-celery-seed-647G.html).

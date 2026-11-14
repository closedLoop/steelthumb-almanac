---
type: Procedure
title: Sow and plant celeriac
description: Raise celeriac seedlings and transplant to a prepared outdoor bed.
status: draft
sources:
- id: johnny-brilliant-celeriac
  title: Johnny’s Selected Seeds — Brilliant Celeriac Seed, 245 (undated)
  resource: https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celeriac-celery-root/brilliant-celeriac-seed-245.html
- id: rhs-celeriac
  title: RHS Advice Team — How to Grow Celeriac (undated)
  resource: https://www.rhs.org.uk/vegetables/celeriac/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lead-time
    kind: recommendation
    statement: Sow 10–12 weeks before planned outdoor transplanting.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: sowing_lead_time
      unit: week
      min: 10
      max: 12
      basis: Before outdoor transplant date.
  - id: sow
    kind: recommendation
    statement: Sow six seeds per inch, ⅛ inch deep, in open flats or plug trays.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: sowing_depth
      unit: in
      value: 0.125
      basis: Linear seed density, not seeds per cell.
  - id: germinate
    kind: recommendation
    statement: Keep medium moist at 70–75°F if possible; after emergence, reduce to 60–70°F.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: germination_temperature
      unit: degF
      min: 70
      max: 75
      basis: Post-emergence range separately stated; sensor position unspecified.
  - id: pot-on
    kind: recommendation
    statement: At two true leaves, move seedlings to 72-cell plug trays.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: potting_leaf_count
      unit: leaf
      value: 2
      basis: True leaves; not cotyledons.
  - id: harden
    kind: recommendation
    statement: Harden by reducing water for 7–10 days, without lowering temperature.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: BOLTING
    quantity:
      property: hardening_duration
      unit: day
      min: 7
      max: 10
      basis: Reduced watering, not total withholding.
  - id: plant-season
    kind: recommendation
    statement: RHS plants out after frost danger, usually late May or early June, delaying if still cold.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: rhs-celeriac
      relation: supports
      locator: Planting
  - id: plant-layout
    kind: recommendation
    statement: Space plants 30 cm apart in rows 40–45 cm apart; leave the crown unburied with stem base
      at soil level.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: rhs-celeriac
      relation: supports
      locator: Planting
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: RHS field spacing; row range separately stated.
  relations:
  - predicate: applies_to
    target: /crops/celeriac.md
---

# Sow and plant celeriac

Use labeled [celeriac](../crops/celeriac.md), here the [Brilliant selection](../cultivars/celeriac-brilliant.md), seed-starting medium, a flat, plug tray, light, thermometer and water. Choose the local planting window before counting backward to sowing. The nursery follows Johnny’s product page; field season and layout follow RHS and are an explicit combination of sources.

## Raise seedlings

<a id="lead-time"></a>
Sow 10–12 weeks before planned outdoor transplanting.[^johnny-brilliant-celeriac]

<a id="sow"></a>
Sow six seeds per inch, ⅛ inch deep, in open flats or plug trays.[^johnny-brilliant-celeriac]

<a id="germinate"></a>
Keep medium moist at 70–75°F if possible; after emergence, reduce to 60–70°F.[^johnny-brilliant-celeriac]

<a id="pot-on"></a>
At two true leaves, move seedlings to 72-cell plug trays.[^johnny-brilliant-celeriac]

<a id="harden"></a>
Harden by reducing water for 7–10 days, without lowering temperature.[^johnny-brilliant-celeriac]

Editorial nursery checks: inspect moisture and emergence, provide light for developing seedlings and use the medium label for nutrient inputs. Linear seed density is not a per-cell prescription. Reduced watering during hardening must not become complete drying; retain the [moisture requirement](care-for-celeriac.md#moisture). A calibrated lighting/feeding program for an automated nursery is not established.

## Plant outside

<a id="plant-season"></a>
RHS plants out after frost danger, usually late May or early June, delaying if still cold.[^rhs-celeriac]

<a id="plant-layout"></a>
Space plants 30 cm apart in rows 40–45 cm apart; leave the crown unburied with stem base at soil level.[^rhs-celeriac]

Prepare the bed using the [soil guidance](care-for-celeriac.md#soil); settle the roots and water in. Keep the crown visible through later mulching. This is the chosen UK layout, not Johnny’s different row arrangement; retain the distinction in any field record. Record label, sowing/emergence/planting dates, cold exposure and deviations. Continue [care](care-for-celeriac.md). Do not transfer this schedule to tropical lowlands or winter greenhouse production without local evidence.


[^johnny-brilliant-celeriac]: [Johnny’s Selected Seeds — Brilliant Celeriac Seed, 245 (undated)](https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celeriac-celery-root/brilliant-celeriac-seed-245.html).
[^rhs-celeriac]: [RHS Advice Team — How to Grow Celeriac (undated)](https://www.rhs.org.uk/vegetables/celeriac/grow-your-own).

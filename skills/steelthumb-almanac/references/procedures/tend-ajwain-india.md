---
type: Procedure
title: Tend ajwain through establishment
description: Weeding, thinning and moisture checks without invented field-to-pot conversions.
status: draft
sources:
- id: dasd-ajwain
  title: Directorate of Arecanut and Spices Development — Nursery practices for Ajwain; date unspecified
  resource: https://spicenurseries.in/variety-description.php?PL=T936a96d3c8bd1f8f2ff3M9bf31c7ff062U&View=description
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weeds
    kind: recommendation
    statement: Weed and thin ajwain around 30 days after sowing; repeat manual weeding about monthly as
      needed.
    applicability:
      conditions: DASD Indian ajwain field guidance; distinguish northern-plains rabi from other seasons
        and irrigated from rainfed layouts.
    evidence:
    - source_id: dasd-ajwain
      relation: supports
      locator: Weed management
    quantity:
      property: first_weeding_and_thinning_time
      unit: days
      value: 30
      basis: Days after sowing; subsequent intervention depends on weeds.
  - id: water
    kind: recommendation
    statement: For irrigated ajwain, DASD gives subsequent irrigations 15–25 days apart depending on climate
      and soil.
    applicability:
      conditions: DASD Indian ajwain field guidance; distinguish northern-plains rabi from other seasons
        and irrigated from rainfed layouts.
    evidence:
    - source_id: dasd-ajwain
      relation: supports
      locator: Irrigation
    quantity:
      property: subsequent_irrigation_interval
      unit: days
      min: 15
      max: 25
      basis: Irrigated field guidance after establishment; no application volume.
  relations:
  - predicate: applies_to
    target: /crops/ajwain.md
---

# Tend ajwain through establishment

For [ajwain](../crops/ajwain.md), use the selected [sowing route](sow-ajwain-india.md) and retain its region, water system and cultivar record.

<a id="weeds"></a>
Weed and thin ajwain around 30 days after sowing; repeat manual weeding about monthly as needed.[^dasd-ajwain]

<a id="water"></a>
For irrigated ajwain, DASD gives subsequent irrigations 15–25 days apart depending on climate and soil.[^dasd-ajwain]

Thin toward the [owning spacing claim](sow-ajwain-india.md#spacing), keeping the chosen row spacing unchanged. Editorial moisture check: inspect the seedbed and root zone rather than waiting blindly for a calendar date. Germinating seed needs its own moisture checks; the subsequent-field interval is not a first-watering prescription. Determine irrigation volume from the site's soil and rainfall, and obtain a soil-based nutrient programme before assuming feeding is complete.

For yellowing/wilt, compare drainage and moisture and examine roots of an affected plant where practical; for visible colonies or white coatings, obtain pest/disease identification. Do not equate every wilt with drought or adopt a spray from a symptom alone. Record the intervention and subsequent survival/growth. This is preliminary investigation, not a full diagnosis protocol.

Continue observing umbels using [harvest guidance](harvest-ajwain.md). Ground schedules do not size irrigation for a pot or nutrient solution. [Sources](../sources/ajwain-research.md).


[^dasd-ajwain]: [Directorate of Arecanut and Spices Development — Nursery practices for Ajwain; date unspecified](https://spicenurseries.in/variety-description.php?PL=T936a96d3c8bd1f8f2ff3M9bf31c7ff062U&View=description).

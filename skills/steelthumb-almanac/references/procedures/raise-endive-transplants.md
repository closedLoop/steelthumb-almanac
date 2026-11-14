---
type: Procedure
title: Raise endive and escarole transplants
description: A supplier flat-sown nursery route with explicit field-establishment gaps.
status: draft
sources:
- id: johnny-endive
  title: 'Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: schedule
    kind: recommendation
    statement: Sow 3–4 weeks before the intended outdoor transplant date.
    applicability:
      conditions: Johnny’s generic Cichorium endivia nursery guidance; endive/escarole intended for outdoor
        transplanting.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: TRANSPLANTING (RECOMMENDED)
    quantity:
      property: nursery_lead_time
      unit: week
      min: 3
      max: 4
      basis: Before outdoor transplanting, not days to harvest.
  - id: flats
    kind: recommendation
    statement: For the flat-sown route, sow 4 seeds per inch and barely cover with fine vermiculite.
    applicability:
      conditions: Johnny’s generic Cichorium endivia nursery guidance; endive/escarole intended for outdoor
        transplanting.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: TRANSPLANTING (RECOMMENDED)
    quantity:
      property: flat_sowing_density
      unit: seed/in
      value: 4
      basis: Linear sowing density in flats; no row interval specified.
  - id: cool
    kind: recommendation
    statement: Until germination, shade flats on warm sunny days as needed to keep the soil surface below
      75°F (24°C).
    applicability:
      conditions: Johnny’s generic Cichorium endivia nursery guidance; endive/escarole intended for outdoor
        transplanting.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: TRANSPLANTING (RECOMMENDED)
    quantity:
      property: soil_surface_upper_threshold
      unit: degF
      value: 75
      basis: Keep below this value until germination; source approximate conversion 24°C.
  - id: prick-out
    kind: recommendation
    statement: About two weeks after flat sowing, move seedlings 1–2 inches apart into flats, pots or
      cells.
    applicability:
      conditions: Johnny’s generic Cichorium endivia nursery guidance; endive/escarole intended for outdoor
        transplanting.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: TRANSPLANTING (RECOMMENDED)
    quantity:
      property: pricked_seedling_spacing
      unit: in
      min: 1
      max: 2
      basis: Nursery spacing after about two weeks, not final field layout.
  - id: harden
    kind: recommendation
    statement: Reduce watering and temperature for 2–3 days before outdoor planting to harden seedlings.
    applicability:
      conditions: Johnny’s generic Cichorium endivia nursery guidance; endive/escarole intended for outdoor
        transplanting.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: TRANSPLANTING (RECOMMENDED)
    quantity:
      property: hardening_duration
      unit: day
      min: 2
      max: 3
      basis: Supplier nursery guidance; no exact reduced temperature or water volume given.
  relations:
  - predicate: applies_to
    target: /crops/endive.md
---

# Raise endive and escarole transplants

## Prepare

Select labeled Cichorium endivia seed and a locally appropriate outdoor planting date. Have seed-starting medium, flats, fine vermiculite, water, a soil-surface thermometer and a suitable place for potting on and hardening. This procedure uses the supplier’s flat-sown branch; it does not infer tray dimensions or cell counts from its separate plug option.

<a id="schedule"></a>
Sow 3–4 weeks before the intended outdoor transplant date.[^johnny-endive]

<a id="flats"></a>
For the flat-sown route, sow 4 seeds per inch and barely cover with fine vermiculite.[^johnny-endive]

<a id="cool"></a>
Until germination, shade flats on warm sunny days as needed to keep the soil surface below 75°F (24°C).[^johnny-endive]

<a id="prick-out"></a>
About two weeks after flat sowing, move seedlings 1–2 inches apart into flats, pots or cells.[^johnny-endive]

<a id="harden"></a>
Reduce watering and temperature for 2–3 days before outdoor planting to harden seedlings.[^johnny-endive]

## Observe and finish the nursery task

Editorial checks: record emergence and actual temperatures, then seedling condition after potting on and hardening. For poor emergence, inspect moisture and measured heat against the maintained [thermal-dormancy guidance](care-for-endive.md#heat-dormancy); the upper shading threshold above is not the optimum germination range. Missing emergence alone does not diagnose a pathogen or prove dead seed. For wilting during hardening, inspect medium moisture before further reducing irrigation. The source does not prescribe a numeric irrigation dose, light schedule or seedling fertilizer recipe; obtain medium/product instructions rather than inventing them.

The nursery ends with hardened seedlings and a confirmed local field plan. Final transplant depth and row layout remain unresolved for this seed-raised route. The [Italian soil-block procedure](transplant-endive-blocks.md) concerns different purchased material and must not silently supply its planting depth. The [German guide](../guides/endive-germany.md) provides separate stage and seasonal observations, not a validated combined recipe.

[Crop hub](../crops/endive.md) · [Care](care-for-endive.md) · [Harvest](harvest-endive.md) · [Source scope](../sources/endive-research.md).


[^johnny-endive]: [Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html).

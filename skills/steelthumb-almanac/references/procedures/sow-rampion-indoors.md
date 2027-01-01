---
type: Procedure
title: Sow rampion indoors
description: Supplier seed-to-nursery-pot sequence with explicit readiness and later
  planting gaps.
status: draft
sources:
- id: chiltern-rampion
  title: Chiltern Seeds — Campanula rapunculus, catalogue 265J; undated
  resource: https://www.chilternseeds.co.uk/item_265j_campanula_rapunculus_seeds
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: surface
    kind: recommendation
    statement: Surface-sow on moist, well-drained seed compost; press lightly and
      leave uncovered for light.
    applicability:
      conditions: Chiltern Seeds catalogue 265J indoor nursery directions; supplier
        guidance, not an independently replicated food-yield trial.
    evidence:
    - source_id: chiltern-rampion
      relation: supports
      locator: Germination Instructions
  - id: temperature
    kind: recommendation
    statement: Use a germination temperature of 16–18°C.
    applicability:
      conditions: Chiltern Seeds catalogue 265J indoor nursery directions; supplier
        guidance, not an independently replicated food-yield trial.
    evidence:
    - source_id: chiltern-rampion
      relation: supports
      locator: Germination Instructions
    quantity:
      property: germination_temperature
      unit: °C
      basis: Supplier propagation environment; not an outdoor hardiness limit.
      min: 16
      max: 18
  - id: interval
    kind: descriptive
    statement: The supplier expects germination in 14–28 days.
    applicability:
      conditions: Chiltern Seeds catalogue 265J indoor nursery directions; supplier
        guidance, not an independently replicated food-yield trial.
    evidence:
    - source_id: chiltern-rampion
      relation: supports
      locator: Germination Instructions
    quantity:
      property: germination_time
      unit: day
      basis: Supplier expectation after sowing under its stated conditions, not a
        viability deadline.
      min: 14
      max: 28
  - id: air
    kind: recommendation
    statement: Admit air after germination to reduce damping-off risk.
    applicability:
      conditions: Chiltern Seeds catalogue 265J indoor nursery directions; supplier
        guidance, not an independently replicated food-yield trial.
    evidence:
    - source_id: chiltern-rampion
      relation: supports
      locator: Germination Instructions
  - id: pot
    kind: recommendation
    statement: Move handleable seedlings into 8 cm pots and continue growing in cooler
      conditions.
    applicability:
      conditions: Chiltern Seeds catalogue 265J indoor nursery directions; supplier
        guidance, not an independently replicated food-yield trial.
    evidence:
    - source_id: chiltern-rampion
      relation: supports
      locator: Germination Instructions
    quantity:
      property: nursery_pot_size
      unit: cm
      basis: Supplier pot designation; geometry and volume not specified, not mature
        root-production space.
      value: 8
  relations:
  - predicate: applies_to
    target: /crops/rampion.md
---

# Sow rampion indoors

## Before sowing

Use identified [rampion](../crops/rampion.md) seed with lot records and supplier directions. Prepare a labeled container with moist, draining seed compost, a lighted propagation location, temperature measurement and nursery pots. Resolve local water and cover/ventilation arrangements before starting; the source gives no irrigation volume, light intensity or cover specification. This task ends with seedlings growing on in nursery pots.

## Sow and raise seedlings

1. <a id="surface"></a>Surface-sow on moist, well-drained seed compost; press lightly and leave uncovered for light.[^chiltern-rampion]
2. <a id="temperature"></a>Use a germination temperature of 16–18°C.[^chiltern-rampion] Record the measured conditions rather than assume room temperature matches the target.
3. <a id="interval"></a>The supplier expects germination in 14–28 days.[^chiltern-rampion] Keep seed-lot and sowing records; this range is an observation window, not a guarantee that every seed will emerge.
4. <a id="air"></a>Admit air after germination to reduce damping-off risk.[^chiltern-rampion] If a cover was used, adjust ventilation at this stage; the source does not specify an aperture or timed schedule.
5. <a id="pot"></a>Move handleable seedlings into 8 cm pots and continue growing in cooler conditions.[^chiltern-rampion] Resolve the actual cooler growing-on environment with the supplier; no numerical aftercare temperature is supplied. Prepare the receiving compost before transfer and move seedlings carefully. These handling details are editorial implementation, not evidence of a tested root-yield response.

## Follow-up

If emergence is missing beyond the supplier's usual interval, check seed burial, measured temperature, surface moisture and seed-lot history before resowing. If emerged seedlings collapse, record where and when collapse began, review moisture/drainage and airflow, and seek a nursery assessment; collapse alone does not diagnose damping off. Keep any change and subsequent survival as separate records.

Select the outdoor season, hardening plan, plant spacing and root-crop management before moving beyond nursery pots. The [regional decision guide](../guides/rampion-regional-decisions.md) preserves the current timing and spacing uncertainties. No mature container yield, food readiness or storage route is inferred. [Source limits](../sources/rampion-research.md) remain part of this task.


[^chiltern-rampion]: [Chiltern Seeds — Campanula rapunculus, catalogue 265J; undated](https://www.chilternseeds.co.uk/item_265j_campanula_rapunculus_seeds).

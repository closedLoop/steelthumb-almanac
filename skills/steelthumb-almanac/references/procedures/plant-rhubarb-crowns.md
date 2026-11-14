---
type: Procedure
title: Plant rhubarb crowns
description: UK crown establishment, with planting depth kept separate from Minnesota instructions.
status: draft
sources:
- id: rhs-rhubarb
  title: RHS Advice Team — How to grow rhubarb
  resource: https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant bare-root crowns promptly in November–March; spring or autumn suits potted plants,
      avoiding hot, dry weather.
    applicability:
      conditions: RHS UK home-garden crown/potted planting branch; outdoor soil, culinary rhubarb.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Planting — Planting crowns
  - id: plant
    kind: recommendation
    statement: Use a hole slightly wider than the roots; keep the crown tip just above soil, backfill,
      firm and water. Space plants 75–90 cm apart.
    applicability:
      conditions: RHS UK home-garden crown/potted planting branch; outdoor soil, culinary rhubarb.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Planting — Planting crowns
    quantity:
      property: plant_spacing
      unit: cm
      min: 75
      max: 90
      basis: RHS UK crown planting; crown tip just above soil surface.
  relations:
  - predicate: applies_to
    target: /crops/rhubarb.md
---

# Plant rhubarb crowns

## Purpose and prerequisites

Establish labeled culinary [rhubarb](../crops/rhubarb.md). Record stock identity, bare-root versus potted form, acquisition date and source. Have a spade, water and a spacing measure. Select and prepare the site using the [care page](care-for-rhubarb.md#site); resolve soil amendment needs before planting. The site/care additions are explicitly from Minnesota guidance, not a single tested combined protocol.

## Plant

<a id="season"></a>
Plant bare-root crowns promptly in November–March; spring or autumn suits potted plants, avoiding hot, dry weather.[^rhs-rhubarb]

<a id="plant"></a>
Use a hole slightly wider than the roots; keep the crown tip just above soil, backfill, firm and water. Space plants 75–90 cm apart.[^rhs-rhubarb]

Do not translate the UK purchase calendar directly to another hemisphere or a warm-winter climate. Confirm local planting season and stock suitability with the nursery. The [source record](../sources/rhubarb-research.md) preserves the different Minnesota crown-depth wording; do not combine both into a new numerical depth.

## Follow-up

Record final crown position, watering and emergence. Check whether establishment failure preceded or followed emergence; inspect drainage and physical crown condition before assigning a cause. Continue [care](care-for-rhubarb.md) and apply the [harvest age gate](harvest-rhubarb.md#age). A plant producing stalks is not automatically eligible for picking. Pot geometry, bag exposure and seed propagation are separate unresolved setup decisions.


[^rhs-rhubarb]: [RHS Advice Team — How to grow rhubarb](https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own).

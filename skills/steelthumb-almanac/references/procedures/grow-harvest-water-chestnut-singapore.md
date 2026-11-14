---
type: Procedure
title: Grow and lift water chestnut in Singapore
description: Loam-based shallow-water establishment, care and manual harvest from NParks, with setup gaps
  retained.
status: draft
sources:
- id: sg-waterchestnut
  title: NParks GardeningSG — Water Chestnut, 18 August 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/water-chestnut/
- id: flora-waterchestnut
  title: NParks Flora & Fauna Web — Eleocharis dulcis, updated 17 September 2026
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/4/5462
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: light
    kind: recommendation
    statement: Choose a site receiving 4–8 hours of direct sunlight.
    applicability:
      conditions: NParks Singapore home-garden guidance for Eleocharis dulcis in containers or ground
        ponds; unspecified cultivar and soil fertility.
    evidence:
    - source_id: sg-waterchestnut
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: direct_sunlight
      unit: h/day
      min: 4
      max: 8
      basis: Singapore growing site.
  - id: sprout
    kind: recommendation
    statement: Sprout corms in loamy soil and grow them to about 20 cm tall before transplanting into
      water.
    applicability:
      conditions: NParks Singapore home-garden guidance for Eleocharis dulcis in containers or ground
        ponds; unspecified cultivar and soil fertility.
    evidence:
    - source_id: sg-waterchestnut
      relation: supports
      locator: Propagation
    quantity:
      property: transplant_height
      unit: cm
      value: 20
      basis: Source says leaves up to 20 cm tall; transition target, not planting depth.
  - id: water
    kind: recommendation
    statement: Keep soil flooded beneath 100–300 mm of water during growth.
    applicability:
      conditions: NParks Eleocharis dulcis care; Singapore shallow-water culture.
    evidence:
    - source_id: flora-waterchestnut
      relation: supports
      locator: 'Plant Care and Propagation: Water Preference'
    quantity:
      property: water_depth_above_soil
      unit: mm
      min: 100
      max: 300
      basis: Water above flooded soil, not substrate or total container depth.
  - id: fertility
    kind: recommendation
    statement: NParks says this crop generally needs no fertilizing in its Singapore garden context.
    applicability:
      conditions: NParks Singapore home-garden guidance for Eleocharis dulcis in containers or ground
        ponds; unspecified cultivar and soil fertility.
    evidence:
    - source_id: sg-waterchestnut
      relation: supports
      locator: Growing
  - id: harvest
    kind: recommendation
    statement: Around 7 months after initial planting, gently hold the stem base and pull up the whole
      plant to harvest its storage organs.
    applicability:
      conditions: NParks Singapore home-garden guidance for Eleocharis dulcis in containers or ground
        ponds; unspecified cultivar and soil fertility.
    evidence:
    - source_id: sg-waterchestnut
      relation: supports
      locator: Harvesting
    quantity:
      property: approximate_harvest_interval
      unit: month
      value: 7
      basis: From initial planting; source does not define whether that event precedes nursery sprouting
        or means final transplanting.
  - id: snails
    kind: recommendation
    statement: Inspect regularly for aquatic snails and remove them by hand when found.
    applicability:
      conditions: NParks Singapore home-garden guidance for Eleocharis dulcis in containers or ground
        ponds; unspecified cultivar and soil fertility.
    evidence:
    - source_id: sg-waterchestnut
      relation: supports
      locator: Common problems & solutions
  relations:
  - predicate: applies_to
    target: /crops/chinese-water-chestnut.md
---

# Grow and lift water chestnut in Singapore

## Scope and prerequisites

For identified [Chinese water chestnut](../crops/chinese-water-chestnut.md), loamy soil and a managed container or ground pond in Singapore conditions. Before starting, resolve corm burial, spacing, substrate depth and vessel capacity with the stock provider or a local cultivation guide. These are missing from this source, so this is not a complete pond-construction or nursery protocol. Keep a record of both sprouting and final transplant dates because the harvest clock's starting event is incompletely defined.

<a id="light"></a>
Choose a site receiving 4–8 hours of direct sunlight.[^sg-waterchestnut]

<a id="sprout"></a>
Sprout corms in loamy soil and grow them to about 20 cm tall before transplanting into water.[^sg-waterchestnut]

<a id="water"></a>
Keep soil flooded beneath 100–300 mm of water during growth.[^flora-waterchestnut]

<a id="fertility"></a>
NParks says this crop generally needs no fertilizing in its Singapore garden context.[^sg-waterchestnut]

<a id="harvest"></a>
Around 7 months after initial planting, gently hold the stem base and pull up the whole plant to harvest its storage organs.[^sg-waterchestnut]

<a id="snails"></a>
Inspect regularly for aquatic snails and remove them by hand when found.[^sg-waterchestnut]

## Observe, distinguish and follow up

Editorial checks: record whether foliage is actually eaten and whether snails are present. Photograph damage before removal and compare new damage at later inspections. Snail absence does not prove a nutrient problem; unexplained decline needs local plant-health advice and the water/medium history. The general no-fertilizer statement does not establish nutrient sufficiency in a new inert or depleted substrate.

At harvest, record actual planting events, organ condition and recovered edible mass. If pulling meets substantial resistance or tears the stems, stop and obtain a substrate-appropriate lifting method; the source does not document a repair technique for compacted soil. The approximate calendar is not proof of maturity for every cultivar or climate.

Follow the [freshwater-food cooking qualification](../crops/chinese-water-chestnut.md#cook). Postharvest washing, storage duration, a tested cooking endpoint and propagation-stock storage require further evidence. The [Australian route](grow-water-chestnut-australia.md) has different flooding and seasonal-draining stages; keep those instructions as a separate alternative.


[^sg-waterchestnut]: [NParks GardeningSG — Water Chestnut, 18 August 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/water-chestnut/).
[^flora-waterchestnut]: [NParks Flora & Fauna Web — Eleocharis dulcis, updated 17 September 2026](https://www.nparks.gov.sg/florafaunaweb/flora/5/4/5462).

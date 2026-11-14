---
type: Guide
title: 'Water chestnut: choose nursery season and day length'
description: Stage-specific interpretation of historical Australian temperature and light guidance.
status: draft
sources:
- id: rirdc2001
  title: Kleinhenz, Lodge and Midmore — A Grower’s Guide to Cultivating Chinese Waterchestnut in Australia
    (February 2001)
  resource: https://agrifutures.com.au/wp-content/uploads/publications/00-166.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sprout-temperature
    kind: recommendation
    statement: The manual recommends planting corms when minimum soil temperature exceeds 13.6°C.
    applicability:
      conditions: Australian February 2001 RIRDC manual; corm-derived nursery transplants of Eleocharis
        dulcis, especially temperate southern Australia. No named stock or universal greenhouse recipe.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.3.4, printed p. 14
    quantity:
      property: minimum_soil_temperature_threshold
      unit: degC
      value: 13.6
      basis: Strictly above; source recommendation for planting corms, not a greenhouse air setpoint.
  - id: nursery-light
    kind: descriptive
    statement: For an early-September southern Australian nursery, it proposes extending day length to
      14–16 hours during September to favor vegetative growth.
    applicability:
      conditions: Australian February 2001 RIRDC manual; corm-derived nursery transplants of Eleocharis
        dulcis, especially temperate southern Australia. No named stock or universal greenhouse recipe.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.7.2, printed p. 22
    quantity:
      property: proposed_nursery_photoperiod
      unit: h/day
      min: 14
      max: 16
      basis: Early southern Australian nursery; historical proposal, not measured light intensity or all-season
        prescription.
  - id: short-day
    kind: descriptive
    statement: The manual reports that shortening days experimentally advanced early corm yield in Victoria,
      while the economic benefit remained unconfirmed.
    applicability:
      conditions: Australian February 2001 RIRDC manual; corm-derived nursery transplants of Eleocharis
        dulcis, especially temperate southern Australia. No named stock or universal greenhouse recipe.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.7.2, printed p. 22
  - id: calendar
    kind: descriptive
    statement: 'Its southern nursery examples differ: section 2.3.3 describes mid-August starting, while
      section 2.7.2 discusses early September.'
    applicability:
      conditions: Australian February 2001 RIRDC manual; corm-derived nursery transplants of Eleocharis
        dulcis, especially temperate southern Australia. No named stock or universal greenhouse recipe.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Sections 2.3.3 and 2.7.2, printed pp. 14 and 22
---

# Water chestnut: choose nursery season and day length

For [Chinese water chestnut](../crops/chinese-water-chestnut.md), separate getting plants established from inducing the food-storage organs. The manual's climate and lighting examples are regional; they are not current local frost forecasts or proof that every greenhouse can finish a crop.

<a id="sprout-temperature"></a>
The manual recommends planting corms when minimum soil temperature exceeds 13.6°C.[^rirdc2001]

<a id="nursery-light"></a>
For an early-September southern Australian nursery, it proposes extending day length to 14–16 hours during September to favor vegetative growth.[^rirdc2001]

<a id="short-day"></a>
The manual reports that shortening days experimentally advanced early corm yield in Victoria, while the economic benefit remained unconfirmed.[^rirdc2001]

<a id="calendar"></a>
Its southern nursery examples differ: section 2.3.3 describes mid-August starting, while section 2.7.2 discusses early September.[^rirdc2001]

## Apply the evidence to a decision

Editorial workflow:

1. Name the stock, location, intended planting stage and harvest purpose. Select a regional nursery window and a frost-safe transplant window instead of copying an Australian month into another hemisphere.
2. Measure minimum soil temperature where corms will sit. The source later also discusses mean temperature and illustrates monthly ambient means; those are different quantities and cannot confirm that the nursery minimum meets the planting criterion. Sensor position, observation interval and an operational monitoring protocol still need to be defined locally.
3. For a nursery needing supplemental light, distinguish duration from light intensity. The inspected section supplies no complete lamp spectrum, photon-flux target or electrical design. Obtain a crop-specific setup before using the historical duration as an instruction.
4. Keep a nursery light-extension plan separate from any later corm-induction plan. Do not extend the proposed nursery day throughout the production season by default. The historical blackout result does not establish an optimum home-garden schedule or acceptable temperature beneath a cover.
5. Use the [nursery/transplant task](../procedures/raise-water-chestnut-transplants.md) for root handling and the [harvest procedure](../procedures/harvest-water-chestnut-by-hand.md) for corm maturity checks. Record actual corm development rather than treating tall foliage as proof of harvest readiness.

## What remains unresolved

The controlled-photoperiod journal article cited by the manual has not been read in full; no new experimental threshold is inferred from its search summary. The manual's nursery advice, its light-manipulation experiments and the [Vietnam seasonal container comparison](water-chestnut-vietnam-container-evidence.md) answer different questions. The latter does not isolate photoperiod causally.

A complete cold-climate route still needs cultivar response, nursery and production temperatures, daily light quantity, frost management, nutrient supply, harvest timing and actual yield evidence. Greenhouse, aquaponic and aeroponic control settings are not supplied by the day-length range alone.

[Source inspection record](../sources/chinese-water-chestnut-research.md).


[^rirdc2001]: [Kleinhenz, Lodge and Midmore — A Grower’s Guide to Cultivating Chinese Waterchestnut in Australia (February 2001)](https://agrifutures.com.au/wp-content/uploads/publications/00-166.pdf).

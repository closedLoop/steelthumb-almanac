---
type: Procedure
title: Grow water chestnut through the Australian season
description: Seasonal planting, water transitions and pre-harvest draining; final lifting and full container
  design require a continuation.
status: draft
sources:
- id: gh-waterchestnut
  title: Green Harvest — Waterchestnut Growing Information
  resource: https://greenharvest.com.au/blogs/growing-information/waterchestnut-growing-information
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: plant
    kind: recommendation
    statement: Plant corms in early spring at 5 cm depth.
    applicability:
      conditions: Green Harvest Australian guidance for Eleocharis dulcis corms in soil-based waterproof
        containers or paddies; no named cultivar or comparative trial.
    evidence:
    - source_id: gh-waterchestnut
      relation: supports
      locator: Planting Details, first paragraph
    quantity:
      property: planting_depth
      unit: cm
      value: 5
      basis: Source does not specify corm top/base as the depth datum; confirm with stock provider.
  - id: density
    kind: recommendation
    statement: Use 2 starting corms per square metre.
    applicability:
      conditions: Green Harvest Australian guidance for Eleocharis dulcis corms in soil-based waterproof
        containers or paddies; no named cultivar or comparative trial.
    evidence:
    - source_id: gh-waterchestnut
      relation: supports
      locator: Planting Details, second paragraph
    quantity:
      property: starting_corm_density
      unit: corms/m2
      value: 2
      basis: Initial planting per soil surface area; not final shoot count or a proven optimum.
  - id: start
    kind: recommendation
    statement: Keep corms watered until shoots are about 10 cm tall before flooding.
    applicability:
      conditions: Green Harvest Australian guidance for Eleocharis dulcis corms in soil-based waterproof
        containers or paddies; no named cultivar or comparative trial.
    evidence:
    - source_id: gh-waterchestnut
      relation: supports
      locator: Planting Details, second paragraph
    quantity:
      property: shoot_height_before_flooding
      unit: cm
      value: 10
      basis: Approximate height at flooding transition.
  - id: flood
    kind: recommendation
    statement: After that transition, maintain floodwater 7–10 cm deep through the growing season.
    applicability:
      conditions: Green Harvest Australian guidance for Eleocharis dulcis corms in soil-based waterproof
        containers or paddies; no named cultivar or comparative trial.
    evidence:
    - source_id: gh-waterchestnut
      relation: supports
      locator: Planting Details, second paragraph
    quantity:
      property: floodwater_depth
      unit: cm
      min: 7
      max: 10
      basis: Flooding over planted soil after shoots reach the stated stage; not total vessel depth.
  - id: season
    kind: recommendation
    statement: Allow at least 7 frost-free months for the growing season.
    applicability:
      conditions: Green Harvest Australian guidance for Eleocharis dulcis corms in soil-based waterproof
        containers or paddies; no named cultivar or comparative trial.
    evidence:
    - source_id: gh-waterchestnut
      relation: supports
      locator: Planting Details, second paragraph
    quantity:
      property: minimum_frost_free_season
      unit: month
      value: 7
      basis: At least; Australian seasonal cultivation requirement, not days to harvest.
  - id: drain
    kind: recommendation
    statement: When tops brown in late autumn, drain completely and leave corms to mature for 3–5 weeks.
    applicability:
      conditions: Green Harvest Australian guidance for Eleocharis dulcis corms in soil-based waterproof
        containers or paddies; no named cultivar or comparative trial.
    evidence:
    - source_id: gh-waterchestnut
      relation: supports
      locator: Planting Details, third paragraph
    quantity:
      property: post_drain_maturation
      unit: week
      min: 3
      max: 5
      basis: After complete draining at late-autumn browning.
  relations:
  - predicate: applies_to
    target: /crops/chinese-water-chestnut.md
---

# Grow water chestnut through the Australian season

## Scope and prerequisites

For identified [Chinese water chestnut](../crops/chinese-water-chestnut.md) stock. Arrange a soil-based waterproof growing vessel or managed paddy that can be drained, with sufficient loam and a locally suitable fertility plan. Confirm medium depth, corm placement datum and vessel size with the provider before setup. The source discusses a deep waterproof container but supplies no numeric soil-depth design. Its fertility suggestions lack application doses; do not invent a manure or fertilizer rate.

Follow the stages in order:

<a id="plant"></a>
Plant corms in early spring at 5 cm depth.[^gh-waterchestnut]

<a id="density"></a>
Use 2 starting corms per square metre.[^gh-waterchestnut]

<a id="start"></a>
Keep corms watered until shoots are about 10 cm tall before flooding.[^gh-waterchestnut]

<a id="flood"></a>
After that transition, maintain floodwater 7–10 cm deep through the growing season.[^gh-waterchestnut]

<a id="season"></a>
Allow at least 7 frost-free months for the growing season.[^gh-waterchestnut]

<a id="drain"></a>
When tops brown in late autumn, drain completely and leave corms to mature for 3–5 weeks.[^gh-waterchestnut]

## Check and continue

Editorial monitoring: record planting date, shoot height at first flooding, water depth relative to the soil surface and the date draining begins. Compare premature foliage loss with actual seasonal browning; inspect for [snails and damage](grow-harvest-water-chestnut-singapore.md#snails) before assuming maturity. If growth fails, retain photographs and stock/medium/water history for the provider rather than increasing fertility without a diagnosis.

This task ends after the source's maturation interval. Continue with [maturity sampling and hand harvest](harvest-water-chestnut-by-hand.md), now supported by an Australian production manual. Combining the supplier's seasonal stages with that manual's harvest method is an editorial synthesis, not a tested combined protocol. Inspect actual corm maturity and damage; do not treat elapsed draining time or Singapore's calendar as proof of readiness.

Read the crop's [cooking boundary](../crops/chinese-water-chestnut.md#cook) before food use. Cold storage, overwintering planting stock, yield and protected-cropping climate controls remain unresolved.


[^gh-waterchestnut]: [Green Harvest — Waterchestnut Growing Information](https://greenharvest.com.au/blogs/growing-information/waterchestnut-growing-information).

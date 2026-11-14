---
type: Procedure
title: Care for sweet peppers and investigate flower loss
description: Moisture, container feeding, structural support and heat checks.
status: draft
sources:
- id: rhs-sweet-pepper
  title: RHS Advice Team — How to grow sweet peppers
  resource: https://www.rhs.org.uk/vegetables/peppers/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: moisture
    kind: recommendation
    statement: Maintain even root-zone moisture; drying can cause flower-bud loss.
    applicability:
      conditions: RHS sweet peppers in beds and containers; adjust irrigation to actual conditions.
    evidence:
    - source_id: rhs-sweet-pepper
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Feed container peppers weekly with high-potassium liquid fertilizer from flowering.
    applicability:
      conditions: RHS container branch; product label supplies dilution.
    evidence:
    - source_id: rhs-sweet-pepper
      relation: supports
      locator: Feeding
    quantity:
      property: feeding_interval
      unit: d
      value: 7
      basis: From flowering; container plants, product-specific dilution.
  - id: support
    kind: recommendation
    statement: Tie growing stems to canes and add support under heavily laden branches.
    applicability:
      conditions: RHS sweet pepper support guidance.
    evidence:
    - source_id: rhs-sweet-pepper
      relation: supports
      locator: Pruning and Training
  - id: heat
    kind: recommendation
    statement: Temperatures above 30°C can reduce fruiting; ventilate and shade the greenhouse in summer.
    applicability:
      conditions: RHS UK protected crop; not a universal failure threshold.
    evidence:
    - source_id: rhs-sweet-pepper
      relation: supports
      locator: Temperature and humidity
    quantity:
      property: heat_fruiting_threshold
      unit: degC
      value: 30
      basis: Air temperature above which source warns of reduced fruiting.
  relations:
  - predicate: applies_to
    target: /crops/sweet-pepper.md
---

# Care for sweet peppers and investigate flower loss

For [sweet peppers](../crops/sweet-pepper.md), start with [planted stock](plant-sweet-pepper.md), cultivar and fertilizer labels, and records of irrigation and growing conditions.

<a id="moisture"></a>
Maintain even root-zone moisture; drying can cause flower-bud loss.[^rhs-sweet-pepper]

<a id="feed"></a>
Feed container peppers weekly with high-potassium liquid fertilizer from flowering.[^rhs-sweet-pepper]

<a id="support"></a>
Tie growing stems to canes and add support under heavily laden branches.[^rhs-sweet-pepper]

<a id="heat"></a>
Temperatures above 30°C can reduce fruiting; ventilate and shade the greenhouse in summer.[^rhs-sweet-pepper]

Check pots regularly during hot weather; use medium moisture and drainage rather than an automatic fixed water volume. Account for fertilizer already present in the medium. Bed nutrition needs soil-specific guidance; the container interval is not a field fertilizer rate. Routine topping is not prescribed by this task.

## Investigate poor fruit set

When buds or flowers fall, inspect root-zone moisture, then daytime and night conditions, and separately inspect shoot tips and leaf undersides for pests. Restore steady moisture if drying occurred; relieve greenhouse overheating with ventilation/shade. Neither observation proves a single cause. Avoid adding fertilizer or treating pollination as the automatic explanation.

Compare new flowers and fruit set after changes; lost flowers will not recover. Persistent problems, lesions or distorted growth need local diagnosis. Check ties and branch loads as fruit enlarges. [Harvest](harvest-sweet-pepper.md) · [Evidence scope](../sources/sweet-pepper-research.md). Complete humidity management, precise protected-crop climate control and nutrient-solution recipes remain open.


[^rhs-sweet-pepper]: [RHS Advice Team — How to grow sweet peppers](https://www.rhs.org.uk/vegetables/peppers/grow-your-own).

---
type: Procedure
title: Train young cobnut and filbert bushes
description: RHS UK formative pruning from a young whip, with separate seasonal steps
  and stock boundaries.
status: draft
sources:
- id: rhs-hazel
  title: RHS Advice Team — Cobnuts and filberts; undated, inspected 2026-12-31
  resource: https://www.rhs.org.uk/nuts/cobnuts-filberts
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: first-winter
    kind: recommendation
    statement: After planting, shorten the leader to 45 cm in winter.
    applicability:
      conditions: RHS UK formative training of young own-root nut-purpose C. avellana
        or C. maxima whips; not mature or grafted trees.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Pruning and training — Pruning new plants, step 1
    quantity:
      property: initial_leader_height
      unit: cm
      value: 45
      basis: Remaining leader height, not length removed.
  - id: summer
    kind: recommendation
    statement: Next summer, remove low or poorly placed shoots; shorten suitable laterals
      by one-third.
    applicability:
      conditions: RHS UK formative training of young own-root nut-purpose C. avellana
        or C. maxima whips; not mature or grafted trees.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Pruning and training — Pruning new plants, step 2
  - id: second-winter
    kind: recommendation
    statement: Next winter, remove excessively vigorous upright growth and tip-prune
      sideshoots.
    applicability:
      conditions: RHS UK formative training of young own-root nut-purpose C. avellana
        or C. maxima whips; not mature or grafted trees.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Pruning and training — Pruning new plants, step 3
  - id: framework
    kind: recommendation
    statement: Develop an open centre with at most 8–10 leaders; at 1.8–2.1 m, shorten
      main laterals to a bud or weak lateral.
    applicability:
      conditions: RHS UK formative training of young own-root nut-purpose C. avellana
        or C. maxima whips; not mature or grafted trees.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Pruning and training — Pruning new plants, step 4 and step 5
    quantity:
      property: main_lateral_height_for_stopping
      unit: m
      min: 1.8
      max: 2.1
      basis: Height trigger, not annual extension length.
  relations:
  - predicate: applies_to
    target: /crops/european-hazelnut.md
  - predicate: applies_to
    target: /crops/corylus-maxima.md
---

# Train young cobnut and filbert bushes

Use this task for newly planted, healthy, own-root nursery whips of [European hazelnut](../crops/european-hazelnut.md) or [Corylus maxima filbert](../crops/corylus-maxima.md). A whip is the young, unbranched starting form here. Confirm age, propagation method and any previous cuts with the supplier. A grafted tree, an already formed bush or a declining plant needs a different assessment before cutting.

Start after the [planting task](plant-european-hazelnut-uk.md). Have sharp pruning tools appropriate to the shoot size, a measuring tape and a record of the planted stem. Identify the leader and buds before cutting. If the intended cut or the stock’s structure is unclear, have the nursery demonstrate it first. This is a UK seasonal sequence; obtain local phenology advice before transferring it elsewhere.

## Build the framework over time

<a id="first-winter"></a>
After planting, shorten the leader to 45 cm in winter.[^rhs-hazel]

<a id="summer"></a>
Next summer, remove low or poorly placed shoots; shorten suitable laterals by one-third.[^rhs-hazel]

Choose the laterals that will form the framework before removing competing shoots. Record which were retained; do not apply all seasonal steps in one visit.

<a id="second-winter"></a>
Next winter, remove excessively vigorous upright growth and tip-prune sideshoots.[^rhs-hazel]

<a id="framework"></a>
Develop an open centre with at most 8–10 leaders; at 1.8–2.1 m, shorten main laterals to a bud or weak lateral.[^rhs-hazel]

The final step depends on actual development, not a promised year of growth. The source supplies no universal amount for tip-pruning; ask for stock-specific help if choosing a cut would remove the intended framework.

## Inspect the response

Editorial follow-up: photograph the retained structure, record cuts and look for new growth at the next growth period. If a shoot dies back rather than extending, inspect the cut, physical damage and [root-zone moisture](plant-european-hazelnut-uk.md#water) before further pruning or feeding. Seek nursery diagnosis for persistent decline; do not assume repeated shortening is a remedy.

This task ends with a developing open framework. Mature-bush renewal, summer branch-breaking treatments, coppicing for wood, crop-load decisions and disease pruning are separate tasks. The procedure does not establish yield, bearing age or pollen compatibility. [Source scope and next work](../sources/corylus-maxima-research.md#formative-training).

[^rhs-hazel]: [RHS, Cobnuts and filberts — Pruning new plants](https://www.rhs.org.uk/nuts/cobnuts-filberts).

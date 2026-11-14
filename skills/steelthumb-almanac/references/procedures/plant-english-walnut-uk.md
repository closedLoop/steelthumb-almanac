---
type: Procedure
title: Plant an English walnut in a UK garden
description: Nursery-tree placement with material-specific preparation and root-flare checks.
status: draft
sources:
- id: rhs-walnut
  title: RHS Advice Team — Walnuts
  resource: https://www.rhs.org.uk/nuts/walnuts
- id: rhs-trees
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose full sun outside frost pockets and exposed windy sites.
    applicability:
      conditions: UK English walnut.
    evidence:
    - source_id: rhs-walnut
      relation: supports
      locator: Cultivation
  - id: season
    kind: recommendation
    statement: Plant in autumn or winter, avoiding pot-bound nursery stock and protecting the taproot.
    applicability:
      conditions: Young English-walnut nursery tree; UK seasonal context.
    evidence:
    - source_id: rhs-walnut
      relation: supports
      locator: Cultivation
  - id: prepare
    kind: recommendation
    statement: Water container stock before removing its pot; soak bare roots for about 30 minutes.
    applicability:
      conditions: Separate starting-material branches for UK tree planting.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Guide to planting
    quantity:
      property: bare_root_soaking_time
      unit: min
      value: 30
      basis: Approximate preplant soak, bare-root branch only.
  - id: position
    kind: recommendation
    statement: Spread roots in a hole no deeper than them; place the first root flare at the finished
      soil surface.
    applicability:
      conditions: Nursery tree with identifiable root flare; not graft-union depth.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Guide to planting
  - id: finish
    kind: recommendation
    statement: Refill around roots, firm gently and water in; add no fertilizer at planting.
    applicability:
      conditions: UK tree establishment.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Site preparation; Guide to planting
  - id: moisture
    kind: recommendation
    statement: Check soil beside the roots before adding water when moisture status is uncertain.
    applicability:
      conditions: Overwatering can resemble drought; surface moisture alone is insufficient.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: 'Aftercare: Watering'
  relations:
  - predicate: applies_to
    target: /crops/english-walnut.md
---

# Plant an English walnut in a UK garden

## Prerequisites

Select verified [English walnut](../crops/english-walnut.md), resolve mature space and pollen arrangements, and obtain a nursery stake/tie plan. RHS walnut-specific guidance calls for staking newly planted trees; its general tree page makes staking conditional. Use the stock-specific plan. Do not proceed in frozen or waterlogged soil, or when the root flare cannot be identified; resolve the site or ask the nursery first.

## Establish the tree

<a id="site"></a>
Choose full sun outside frost pockets and exposed windy sites.[^rhs-walnut]

<a id="season"></a>
Plant in autumn or winter, avoiding pot-bound nursery stock and protecting the taproot.[^rhs-walnut]

<a id="prepare"></a>
Water container stock before removing its pot; soak bare roots for about 30 minutes.[^rhs-trees]

<a id="position"></a>
Spread roots in a hole no deeper than them; place the first root flare at the finished soil surface.[^rhs-trees]

<a id="finish"></a>
Refill around roots, firm gently and water in; add no fertilizer at planting.[^rhs-trees]

<a id="moisture"></a>
Check soil beside the roots before adding water when moisture status is uncertain.[^rhs-trees]

Editorial follow-up: inspect settlement, visible root flare, stability and ties after planting and windy weather. Record soil moisture and irrigation; revisit unexplained wilt with the nursery instead of repeatedly adding water. This is a ground route, not pot-to-pot culture. Training, mulch layout, annual feeding and irrigation amounts need local guidance; [care decisions](../guides/english-walnut-care-and-cropping.md) and [source differences](../sources/english-walnut-research.md) explain scope.


[^rhs-walnut]: [RHS Advice Team — Walnuts](https://www.rhs.org.uk/nuts/walnuts).
[^rhs-trees]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

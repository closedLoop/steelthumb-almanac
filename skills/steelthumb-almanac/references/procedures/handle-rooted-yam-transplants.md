---
type: Procedure
title: Select and handle rooted yam transplants
description: Readiness and root-ball handling for protected-nursery yam plantlets moving to a prepared
  field.
status: draft
sources:
- id: iita-lbc
  title: 'B. A. Aighewi and coauthors — Rapid propagation of yam using leaf-bud cuttings: A manual, IITA,
    January 2025'
  resource: https://prossiva.iita.org/wp-content/uploads/2025/05/Manual_Beatrice-et-al.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Select well-developed plantlets with healthy white roots and four to seven open leaves.
    applicability:
      conditions: Screenhouse-rooted yam leaf-bud plantlets destined for field seed-yam production; not
        tuber setts or direct-planted unrooted cuttings.
    evidence:
    - source_id: iita-lbc
      relation: supports
      locator: Printed page 44, Transplanting of rooted seedlings, first paragraph
    quantity:
      property: open_leaf_count
      unit: leaf
      min: 4
      max: 7
      basis: Readiness description together with root condition; not a calendar-only threshold.
  - id: exclude
    kind: recommendation
    statement: Avoid transplanting plants that have begun tuberizing or have congested, tangled roots.
    applicability:
      conditions: Screenhouse-rooted yam leaf-bud plantlets destined for field seed-yam production; not
        tuber setts or direct-planted unrooted cuttings.
    evidence:
    - source_id: iita-lbc
      relation: supports
      locator: Printed page 44, final paragraph; Figure 30.2 on page 45
  - id: water
    kind: recommendation
    statement: Water plantlets one to two hours before removal; the destination soil should also be moist.
    applicability:
      conditions: Screenhouse-rooted yam leaf-bud plantlets destined for field seed-yam production; not
        tuber setts or direct-planted unrooted cuttings.
    evidence:
    - source_id: iita-lbc
      relation: supports
      locator: Printed page 44, second paragraph
    quantity:
      property: pre_removal_watering_interval
      unit: h
      min: 1
      max: 2
      basis: Interval before taking plantlet out of its nursery container.
  - id: ball
    kind: recommendation
    statement: Move the roots and adhering substrate together, minimizing root disturbance.
    applicability:
      conditions: Screenhouse-rooted yam leaf-bud plantlets destined for field seed-yam production; not
        tuber setts or direct-planted unrooted cuttings.
    evidence:
    - source_id: iita-lbc
      relation: supports
      locator: Printed page 44, second paragraph; Figure 30.1 on page 45
  - id: weather
    kind: recommendation
    statement: Prefer cool, cloudy, calm conditions in the morning or late afternoon, and maintain adequate
      moisture after transplanting.
    applicability:
      conditions: Screenhouse-rooted yam leaf-bud plantlets destined for field seed-yam production; not
        tuber setts or direct-planted unrooted cuttings.
    evidence:
    - source_id: iita-lbc
      relation: supports
      locator: Printed page 44, final paragraph
  - id: field-water
    kind: recommendation
    statement: During field establishment, avoid both inadequate watering and waterlogging, which can
      rot roots.
    applicability:
      conditions: Screenhouse-rooted yam leaf-bud plantlets destined for field seed-yam production; not
        tuber setts or direct-planted unrooted cuttings.
    evidence:
    - source_id: iita-lbc
      relation: supports
      locator: Printed page 46, Water application
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-rotundata.md
---

# Select and handle rooted yam transplants

Use plantlets from the [prepared-cutting rooting route](root-yam-leaf-bud-cuttings.md), with the [mother-stock health history](../guides/yam-food-and-seed-production.md#virus) retained. Confirm species, cultivar, nursery age, physiological stage and intended seed-tuber output. This task selects and handles transplants; it does not design the receiving field.

Before removing plants, have a prepared moist field, water supply, labels and a locally resolved planting layout, root-ball placement depth, nutrient plan and acclimatization arrangement. The manual's direct planting of unrooted cuttings under shade is a different branch; its spacing and shade-removal schedule are not silently assigned here. If these destination inputs remain unresolved, keep the plants under appropriate nursery care while resolving them, and continue monitoring readiness.

## Select, prepare and transfer

<a id="ready"></a>
Select well-developed plantlets with healthy white roots and four to seven open leaves.[^iita-lbc]

<a id="exclude"></a>
Avoid transplanting plants that have begun tuberizing or have congested, tangled roots.[^iita-lbc]

<a id="water"></a>
Water plantlets one to two hours before removal; the destination soil should also be moist.[^iita-lbc]

<a id="ball"></a>
Move the roots and adhering substrate together, minimizing root disturbance.[^iita-lbc]

<a id="weather"></a>
Prefer cool, cloudy, calm conditions in the morning or late afternoon, and maintain adequate moisture after transplanting.[^iita-lbc]

Editorial execution: check a representative plant before moving the batch. Support the substrate ball while taking a plant from its container, transport it without crushing the foliage, and place it according to the agreed local field instructions. Keep each cultivar/batch labeled. If removing the plant breaks up the ball, record the disturbance and reassess handling before continuing.

## Monitor establishment

<a id="field-water"></a>
During field establishment, avoid both inadequate watering and waterlogging, which can rot roots.[^iita-lbc]

Editorial check: after transfer, record leaf condition, moisture near the root ball, drainage, weather and any subsequent new growth. If a plant wilts, distinguish dry surrounding soil from a persistently wet planting site before changing irrigation. Check for root-ball damage and abrupt exposure changes; wilting alone is not a diagnosis. Refer progressive decay, lesions or continuing decline to the nursery or local crop adviser rather than declaring normal transplant shock.

The task ends with a handled, labeled batch and an establishment monitoring plan. Resume the local seed-yam care program when establishment and growth resume. This is neither a guaranteed establishment outcome nor a complete field seed-yam production route. [Seed-tuber harvest](harvest-leaf-bud-yam-seed-tubers.md) has a separate field readiness branch. Nutrition, storage and later food-crop planting remain unresolved tasks.

[White Guinea yam](../crops/yam-dioscorea-rotundata.md) · [Route selection](../guides/yam-food-and-seed-production.md) · [Source scope](../sources/white-yam-research.md).


[^iita-lbc]: [B. A. Aighewi and coauthors — Rapid propagation of yam using leaf-bud cuttings: A manual, IITA, January 2025](https://prossiva.iita.org/wp-content/uploads/2025/05/Manual_Beatrice-et-al.pdf).

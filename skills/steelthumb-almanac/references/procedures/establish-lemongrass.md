---
type: Procedure
title: Establish lemongrass from rooted stock
description: Divide known culinary clumps or plant nursery stock into a pot or field.
status: draft
sources:
- id: rhs-lemongrass
  title: RHS Advice Team — How to Grow Lemon Grass
  resource: https://www.rhs.org.uk/herbs/lemongrass/grow-your-own
- id: uc-lemongrass
  title: Shufang Tian and colleagues — Lemongrass Production Guidelines for Small-scale Growers in California,
    September 2026
  resource: https://ucanr.edu/program/uc-small-farms-network/article/lemongrass
- id: usu-lemongrass
  title: Terra Linse and Dan Drost — How to Grow Lemongrass in Your Garden, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/lemongrass-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: divide
    kind: recommendation
    statement: In spring, divide a lemongrass root ball with a knife or sharp spade, retaining roots and
      several strong stems on each piece; pot each division and water well.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: Propagating
  - id: pot
    kind: recommendation
    statement: Move a rooted lemongrass plant into a slightly wider and deeper pot with peat-free multipurpose
      compost; keep its previous growing level, firm and water in.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: 'Planting: To plant in a container'
  - id: field
    kind: recommendation
    statement: Plant divisions after the last frost with the crown at or slightly above soil level; the
      California guide uses 2–3 feet between plants for single-row production.
    applicability:
      conditions: Culinary lemongrass, predominantly Cymbopogon citratus, UC California small-farm guidance.
    evidence:
    - source_id: uc-lemongrass
      relation: supports
      locator: Production, Propagation, and Planting
    quantity:
      property: plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Single-row California production; not a pot count.
  - id: site
    kind: recommendation
    statement: Lemongrass needs moist, well-drained soil and a warm, bright, sunny position; avoid waterlogged
      soil.
    applicability:
      conditions: Cymbopogon citratus, USU Utah home-garden guidance.
    evidence:
    - source_id: usu-lemongrass
      relation: supports
      locator: Soils; Planting and Spacing
  relations:
  - predicate: applies_to
    target: /crops/lemongrass.md
---

# Establish lemongrass from rooted stock

Have labeled Cymbopogon citratus nursery stock or an established clump, a cutting tool for division, and the chosen growing site. For pots, confirm drainage holes and space to move the container indoors as editorial setup checks. Choose the regional route before allocating field space.

<a id="divide"></a>
In spring, divide a lemongrass root ball with a knife or sharp spade, retaining roots and several strong stems on each piece; pot each division and water well.[^rhs-lemongrass]

<a id="pot"></a>
Move a rooted lemongrass plant into a slightly wider and deeper pot with peat-free multipurpose compost; keep its previous growing level, firm and water in.[^rhs-lemongrass]

<a id="field"></a>
Plant divisions after the last frost with the crown at or slightly above soil level; the California guide uses 2–3 feet between plants for single-row production.[^uc-lemongrass]

<a id="site"></a>
Lemongrass needs moist, well-drained soil and a warm, bright, sunny position; avoid waterlogged soil.[^usu-lemongrass]

The rooted-plant pot route is relative to the current root ball; it does not specify a final mature volume. One division per pot follows the RHS division instruction, not an optimum density trial. Exact pot progression and the fertilizer product/rate still require decisions as growth proceeds. For outdoor transfer from indoors, gradually acclimatize first, as RHS advises.[^rhs-lemongrass] No fixed hardening duration is established.

The California spacing is a commercial branch. RHS lists a smaller minimum ground spacing and Utah a wider spacing; do not average them into a universal layout. For nursery transplants on the field route, inspect the crown position before backfilling, then water in and monitor rooting/new growth. Water-in implementation for that field branch is editorial; ongoing moisture is owned by [care](care-for-lemongrass.md).

RHS discourages food-shop stalk propagation because of plant-health risks, while USU describes rooting grocery stalks. That source difference is retained in [source notes](../sources/lemongrass-research.md); this procedure begins with nursery or known divided stock. Seed temperature/depth and new unrooted-stalk propagation are not completed here. Plan [winter handling](overwinter-lemongrass.md) before committing a retained perennial to the site.

[Crop](../crops/lemongrass.md).


[^rhs-lemongrass]: [RHS Advice Team — How to Grow Lemon Grass](https://www.rhs.org.uk/herbs/lemongrass/grow-your-own).
[^uc-lemongrass]: [Shufang Tian and colleagues — Lemongrass Production Guidelines for Small-scale Growers in California, September 2026](https://ucanr.edu/program/uc-small-farms-network/article/lemongrass).
[^usu-lemongrass]: [Terra Linse and Dan Drost — How to Grow Lemongrass in Your Garden, May 2020](https://extension.usu.edu/yardandgarden/research/lemongrass-in-the-garden).

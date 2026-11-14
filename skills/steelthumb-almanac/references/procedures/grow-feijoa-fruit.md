---
type: Procedure
title: Grow nursery feijoa for fruit
description: Choose fruiting material, plant small nursery stock and monitor establishment and cropping.
status: draft
sources:
- id: tui-feijoa
  title: Tui — Feijoa Growing Guide
  resource: https://www.tuigarden.co.nz/how-to-guide/feijoa-growing-guide/
- id: ifas-feijoa
  title: Kevin M. Folta, Dustin Huff and Ali Sarkhosh — Growing Feijoa Fruit in Florida; UF/IFAS HS1424,
    December 2021, reviewed August 2024
  resource: https://ask.ifas.ufl.edu/publication/HS1424
- id: rhs-plant
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pair
    kind: recommendation
    statement: Plant at least two different feijoa varieties for cross-pollination.
    applicability:
      conditions: Tui New Zealand garden guidance; regional season and nursery-grown stock.
    evidence:
    - source_id: tui-feijoa
      relation: supports
      locator: 5 Steps; Choose a variety
  - id: self-fertility
    kind: descriptive
    statement: 'The IFAS table qualifies its self-fertility labels: except Unique, listed varieties are
      at best partially self-fertile.'
    applicability:
      conditions: UF/IFAS Florida-oriented feijoa guidance; not universal cultivar performance.
    evidence:
    - source_id: ifas-feijoa
      relation: supports
      locator: Table 1, footnote, PDF p. 5
  - id: site
    kind: recommendation
    statement: Choose a sunny position with freely draining soil.
    applicability:
      conditions: Tui New Zealand garden guidance; regional season and nursery-grown stock.
    evidence:
    - source_id: tui-feijoa
      relation: supports
      locator: Planting feijoas in the garden
  - id: season
    kind: recommendation
    statement: In much of New Zealand, plant in autumn; in cold snowy areas, wait until spring soil warms
      and frosts weaken.
    applicability:
      conditions: Tui New Zealand garden guidance; regional season and nursery-grown stock.
    evidence:
    - source_id: tui-feijoa
      relation: supports
      locator: Prepare
  - id: water-pot
    kind: recommendation
    statement: Water the nursery container before removing the plant.
    applicability:
      conditions: General RHS shrub planting, explicitly adapted to small container-grown feijoa.
    evidence:
    - source_id: rhs-plant
      relation: supports
      locator: Guide to planting
  - id: hole
    kind: recommendation
    statement: Dig no deeper than the roots, ideally at least three times their diameter.
    applicability:
      conditions: General RHS shrub planting, explicitly adapted to small container-grown feijoa.
    evidence:
    - source_id: rhs-plant
      relation: supports
      locator: Guide to planting
    quantity:
      property: planting_hole_width_factor
      unit: ratio
      value: 3
      basis: General RHS preferred minimum relative to root-system diameter; not orchard spacing.
  - id: level
    kind: recommendation
    statement: Position the first root flare at finished soil level.
    applicability:
      conditions: General RHS shrub planting, explicitly adapted to small container-grown feijoa.
    evidence:
    - source_id: rhs-plant
      relation: supports
      locator: Guide to planting
  - id: backfill
    kind: recommendation
    statement: Backfill, gently firm without hard compaction, and water in.
    applicability:
      conditions: General RHS shrub planting, explicitly adapted to small container-grown feijoa.
    evidence:
    - source_id: rhs-plant
      relation: supports
      locator: Guide to planting
  - id: moisture
    kind: recommendation
    statement: Inspect soil beside the rootball before watering; excessive and insufficient water can
      cause similar decline.
    applicability:
      conditions: General RHS shrub planting, explicitly adapted to small container-grown feijoa.
    evidence:
    - source_id: rhs-plant
      relation: supports
      locator: Aftercare — Watering
  - id: dry-drop
    kind: descriptive
    statement: Prolonged dry periods can cause leaf and fruit drop.
    applicability:
      conditions: UF/IFAS Florida-oriented feijoa guidance; not universal cultivar performance.
    evidence:
    - source_id: ifas-feijoa
      relation: supports
      locator: Growing Conditions
  - id: roots
    kind: recommendation
    statement: Avoid cultivation around feijoa because its roots are shallow.
    applicability:
      conditions: UF/IFAS Florida-oriented feijoa guidance; not universal cultivar performance.
    evidence:
    - source_id: ifas-feijoa
      relation: supports
      locator: Spacing, Training, Pruning
  - id: pruning
    kind: recommendation
    statement: Heavy hedge shearing reduces flower and fruit production.
    applicability:
      conditions: Tui New Zealand garden guidance; regional season and nursery-grown stock.
    evidence:
    - source_id: tui-feijoa
      relation: supports
      locator: Tui Tips — Pruning
  relations:
  - predicate: applies_to
    target: /crops/feijoa.md
---

# Grow nursery feijoa for fruit

Use botanically identified, small container-grown nursery plants, labels, a spade, water and a site assessed for local feijoa fruiting. Ask the nursery about flowering overlap, expected mature spread and local performance before placing plants. This task does not select a universal orchard spacing: hedge and individual-tree layouts differ. Large top-heavy specimens needing a staking design are outside this initial route.

## Material and site

<a id="pair"></a>
Plant at least two different feijoa varieties for cross-pollination.[^tui-feijoa]

<a id="self-fertility"></a>
The IFAS table qualifies its self-fertility labels: except Unique, listed varieties are at best partially self-fertile.[^ifas-feijoa]

<a id="site"></a>
Choose a sunny position with freely draining soil.[^tui-feijoa]

<a id="season"></a>
In much of New Zealand, plant in autumn; in cold snowy areas, wait until spring soil warms and frosts weaken.[^tui-feijoa]

Do not turn a “self-fertile” sales label into a crop guarantee. Two seedlings from an unnamed source do not provide known cultivar identity or flowering overlap. Where space permits only one plant, obtain local evidence for the actual cultivar and rootstock, rather than assuming the table transfers to every site.

## Plant

<a id="water-pot"></a>
Water the nursery container before removing the plant.[^rhs-plant]

<a id="hole"></a>
Dig no deeper than the roots, ideally at least three times their diameter.[^rhs-plant]

<a id="level"></a>
Position the first root flare at finished soil level.[^rhs-plant]

<a id="backfill"></a>
Backfill, gently firm without hard compaction, and water in.[^rhs-plant]

These physical steps are a disclosed adaptation of general RHS shrub instructions, not a feijoa planting trial. Avoid frozen or saturated soil. Locate the root flare before digging and uncover it if nursery medium hides it. Remove the container, retain a sound non-potbound rootball, and obtain nursery correction for severe circling/damaged roots. Refill with excavated soil as an editorial implementation of backfilling. Recheck grade after watering and settlement. Do not equate a deeper preparation hole in a product guide with burying the stem.

## Maintain

<a id="moisture"></a>
Inspect soil beside the rootball before watering; excessive and insufficient water can cause similar decline.[^rhs-plant]

<a id="dry-drop"></a>
Prolonged dry periods can cause leaf and fruit drop.[^ifas-feijoa]

<a id="roots"></a>
Avoid cultivation around feijoa because its roots are shallow.[^ifas-feijoa]

<a id="pruning"></a>
Heavy hedge shearing reduces flower and fruit production.[^tui-feijoa]

Editorial follow-up: inspect moisture during establishment and fruit development, water a drying root zone and allow drainage. No fixed irrigation volume or interval is supplied. Remove weeds carefully by hand and keep any mulch clear of stems. Nutrient requirements depend on soil and product: arrange soil assessment and a labeled fruit-tree feed plan locally. The Florida source explicitly notes limited nutrient research; no universal fertilizer rate is selected here. Retain access to fruit and light within the canopy; obtain cultivar-specific pruning advice before major cuts.

<a id="investigate"></a>
## Investigate and follow up

If no fruit forms, first distinguish no flowers from flowers without set, and later fruit drop from either. Record cultivar labels, flowering dates and whether the other variety flowered at the same time. For absent flowers, review local climate suitability and recent heavy pruning with the nursery. For poor set, investigate overlap and pollinator access before assigning a nutrient cause. For later drop, inspect root-zone moisture, wind exposure and damaged fruit; immature dropped fruit is not the harvest cue. Correct an observed site/moisture problem and compare the next flowering/set or fruit retention. Persistent damage or unexplained failure needs local diagnosis; no pesticide is prescribed from a symptom alone.

Record actual establishment and later cropping separately. Follow the [harvest task](harvest-feijoa.md) when sound fruit reaches maturity. Mature pots, greenhouse controls and soilless systems remain open. [Crop](../crops/feijoa.md) · [Source boundaries](../sources/feijoa-research.md).


[Material, flowering overlap and layout planning](../guides/feijoa-material-and-layout.md) gives scoped spacing context and nursery selection checks.

[^tui-feijoa]: [Tui — Feijoa Growing Guide](https://www.tuigarden.co.nz/how-to-guide/feijoa-growing-guide/).
[^ifas-feijoa]: [Kevin M. Folta, Dustin Huff and Ali Sarkhosh — Growing Feijoa Fruit in Florida; UF/IFAS HS1424, December 2021, reviewed August 2024](https://ask.ifas.ufl.edu/publication/HS1424).
[^rhs-plant]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

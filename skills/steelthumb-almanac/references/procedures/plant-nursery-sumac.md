---
type: Procedure
title: Plant nursery-grown sumac
description: A disclosed general shrub-planting adaptation for small container-grown Rhus coriaria.
status: draft
sources:
- id: rhs-tree-planting
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: Postpone planting while ground is frozen or waterlogged.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: When to plant trees and shrubs
  - id: water-pot
    kind: recommendation
    statement: Water the nursery pot thoroughly before removing the plant.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Guide to planting
  - id: roots
    kind: recommendation
    statement: Leave a non-potbound rootball intact; potbound roots need correction before planting.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Guide to planting
  - id: hole
    kind: recommendation
    statement: Make the hole no deeper than the roots and ideally at least three times the root-system
      diameter.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Guide to planting
    quantity:
      property: planting_hole_width_factor
      unit: ratio
      value: 3
      basis: RHS preferred minimum relative to root-system diameter; not plant spacing.
  - id: flare
    kind: recommendation
    statement: Set the first root flare at finished soil level, uncovering it if nursery compost hides
      it.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Guide to planting
  - id: backfill
    kind: recommendation
    statement: Backfill around the roots, gently firm the soil without hard compaction, and water in.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Guide to planting
  - id: feed
    kind: recommendation
    statement: Do not add fertilizer at planting.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Site preparation; Feeding
  - id: check-moisture
    kind: recommendation
    statement: Check soil beside the rootball before watering; wet and dry roots can cause similar decline.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Aftercare — Watering
  - id: weeds
    kind: recommendation
    statement: Keep competing vegetation away from the newly planted shrub using non-chemical weed control.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Aftercare — Weeding and mulching
  - id: mulch-gap
    kind: recommendation
    statement: If mulching, leave a 10 cm clear collar around the woody stems.
    applicability:
      conditions: General RHS tree/shrub planting instructions, explicitly adapted to small container-grown
        Rhus coriaria nursery stock; not a sumac field trial.
    evidence:
    - source_id: rhs-tree-planting
      relation: supports
      locator: Aftercare — Weeding and mulching
    quantity:
      property: mulch_stem_clearance
      unit: cm
      value: 10
      basis: Unmulched collar around woody stems in general RHS planting advice.
  relations:
  - predicate: applies_to
    target: /crops/sumac-culinary-species.md
---

# Plant nursery-grown sumac

## Applicability and prerequisites

Use a small, identified Rhus coriaria nursery plant with a sound container rootball, in an outdoor ground site confirmed suitable by a local nursery. The [crop hub](../crops/sumac-culinary-species.md) supplies food identity, and the [regional field guide](../guides/sumac-turkish-field-evidence.md#site) supplies the sunny, drained-site preference. Obtain expected local spread and room for root shoots before choosing its permanent location. This task plants one specimen; it does not choose orchard spacing or establish fruit set.

For a spice crop, also resolve the [fruiting-stock and pollinizer questions](../guides/sumac-fruiting-and-selection.md) with the nursery. Retain the plant label, propagation method, sex/fruiting history where known, and food-growing treatment history. Do not substitute an unidentified wild shoot or newly cut unrooted stem.

The physical planting and aftercare instructions below come from RHS guidance expressly applicable to trees and shrubs. Applying them to this crop is an editorial adaptation, not a sumac-specific trial. Choose a locally appropriate planting season; the RHS UK calendar is not transferred worldwide. Have water, a spade, a trowel and access to nursery advice for malformed roots.

## Plant

<a id="soil"></a>
Postpone planting while ground is frozen or waterlogged.[^rhs-tree-planting]

<a id="water-pot"></a>
Water the nursery pot thoroughly before removing the plant.[^rhs-tree-planting]

<a id="roots"></a>
Leave a non-potbound rootball intact; potbound roots need correction before planting.[^rhs-tree-planting]

<a id="hole"></a>
Make the hole no deeper than the roots and ideally at least three times the root-system diameter.[^rhs-tree-planting]

<a id="flare"></a>
Set the first root flare at finished soil level, uncovering it if nursery compost hides it.[^rhs-tree-planting]

<a id="backfill"></a>
Backfill around the roots, gently firm the soil without hard compaction, and water in.[^rhs-tree-planting]

<a id="feed"></a>
Do not add fertilizer at planting.[^rhs-tree-planting]

Before digging, locate the root flare and check the actual rootball depth. Remove the container when ready to place the plant. If severely circling, damaged or poorly developed roots prevent sound planting, return to the nursery for correction or replacement rather than burying the problem. This procedure intentionally excludes large/top-heavy specimens needing a staking plan.

Use the excavated soil for backfilling as the practical implementation of the source's refill step. Check the root flare again after watering and settlement. Do not confuse a deep soil-preparation pit in a restoration project with a direction to bury the stem deeper.

## Establish and investigate

<a id="check-moisture"></a>
Check soil beside the rootball before watering; wet and dry roots can cause similar decline.[^rhs-tree-planting]

<a id="weeds"></a>
Keep competing vegetation away from the newly planted shrub using non-chemical weed control.[^rhs-tree-planting]

<a id="mulch-gap"></a>
If mulching, leave a 10 cm clear collar around the woody stems.[^rhs-tree-planting]

Keep a record of planting date and site. Editorial follow-up: inspect the rootball and adjacent soil during establishment, especially as weather changes; water when the inspected root zone is drying and allow drainage. Surface appearance alone is not the check. No fixed litres-per-plant or irrigation interval is supplied by this adaptation. The Turkish mature/field watering description must not automatically control newly planted stock.

If growth declines, compare root-zone moisture, drainage and root-flare position before responding. Dry soil calls for watering; persistently wet soil calls for correcting drainage/site suitability rather than adding more water. If the plant has settled too deeply or remains unhealthy despite suitable moisture, obtain nursery or local horticultural help and document the observed condition. Compare subsequent new growth and continued survival; planting is not evidence of successful establishment.

## Completion and remaining work

This task ends with a planted, watered specimen and an active establishment check. Continue monitoring spreading root shoots through the [regional care evidence](../guides/sumac-turkish-field-evidence.md). The source's no-fertilizer-at-planting advice does not resolve later sumac nutrient needs. Full fruit-production pruning, spacing, local winter suitability, harvest maturity, physical picking, food drying and mature pot/soilless culture remain research tasks. [Source inspection](../sources/sumac-research.md#nursery-planting-adaptation).


[^rhs-tree-planting]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

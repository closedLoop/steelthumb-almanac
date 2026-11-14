---
type: Procedure
title: Plant a nursery apple tree
description: Minnesota ground-planting route for a selected grafted tree, with establishment checks.
status: draft
sources:
- id: umn-apple
  title: Marissa Schuh, Emily E. Hoover, Emily S. Tepe, Annie Klodd and Doug Foulk — Growing apples in
    the home garden; reviewed 2026
  resource: https://extension.umn.edu/fruit/growing-apples
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant bare-root trees when soil is workable; plant potted trees after frost risk.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Care through the seasons — April/May; May/June
  - id: soil
    kind: recommendation
    statement: Test soil and follow its amendment recommendations.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Preparing for planting — Test your soil
  - id: hole
    kind: recommendation
    statement: Make the hole no deeper than the root ball and about twice as wide.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Planting — Dig a hole
    quantity:
      property: planting_hole_width_factor
      unit: ratio
      value: 2
      basis: Approximate width relative to nursery root ball; not planting depth.
  - id: roots
    kind: recommendation
    statement: Straighten or cut circling woody roots; spread bare roots without bending.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Look at the roots; Put the tree in the hole
  - id: union
    kind: recommendation
    statement: Keep the graft union about 4 inches above soil.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Put the tree in the hole
    quantity:
      property: graft_union_height
      unit: in
      value: 4
      basis: Approximate height above soil line for grafted nursery apple.
  - id: backfill
    kind: recommendation
    statement: Backfill, firm gently and water thoroughly.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Put the tree in the hole
  - id: ties
    kind: recommendation
    statement: Use broad, nonabrasive support ties.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Watering, weeding, fertilizing and staking trees — Support
  - id: water
    kind: recommendation
    statement: Water the root zone thoroughly during growing-season dry spells.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Watering
  - id: mulch
    kind: recommendation
    statement: Keep mulch away from the trunk.
    applicability:
      conditions: Minnesota outdoor planting of nursery-grown grafted apples; local cultivar/rootstock
        and support plan prerequisites.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Weeding
  relations:
  - predicate: applies_to
    target: ../crops/apple.md
---

# Plant a nursery apple tree

## Purpose and prerequisites

Establish a nursery-grown [apple](../crops/apple.md) in the ground. Complete the [material and site decisions](../guides/apple-material-selection.md) first: identified cultivar/rootstock, locally appropriate pollination partner, available mature-tree space and a supplier-specified support arrangement. Obtain the soil test, amendments it calls for, water access, digging tool and support materials before planting. This procedure is not a rootstock-production or grafting task.

The source's calendars are Minnesota calendars. Use the seasonal conditions below in that setting; do not transfer the month names to another hemisphere or infer low-chill suitability. For an unusual root configuration, damaged stock or unclear graft union, resolve nursery instructions before setting depth.

## Plant

<a id="season"></a>
Plant bare-root trees when soil is workable; plant potted trees after frost risk.[^umn-apple]

<a id="soil"></a>
Test soil and follow its amendment recommendations.[^umn-apple]

Have the supplier confirm the intended planting stations for the actual cultivar/rootstock combination before digging. Generic size labels do not complete a layout.

<a id="hole"></a>
Make the hole no deeper than the root ball and about twice as wide.[^umn-apple]

<a id="roots"></a>
Straighten or cut circling woody roots; spread bare roots without bending.[^umn-apple]

<a id="union"></a>
Keep the graft union about 4 inches above soil.[^umn-apple]

<a id="backfill"></a>
Backfill, firm gently and water thoroughly.[^umn-apple]

The root-ball hole rule applies directly to potted stock. For bare-root stock, fit the spread roots without folding them and retain the stated union position. This combination follows the source's separate stock-form instructions; it is not a single fixed hole dimension. If root fit and union position cannot both be achieved, stop and seek nursery guidance rather than burying the union.

## Support and establishment

Install the preselected support arrangement and check its fit after watering. The [M.9 support requirement](../guides/apple-material-selection.md#support) remains in force; temporary staking is not a substitute for that rootstock's long-term plan.

<a id="ties"></a>
Use broad, nonabrasive support ties.[^umn-apple]

<a id="water"></a>
Water the root zone thoroughly during growing-season dry spells.[^umn-apple]

<a id="mulch"></a>
Keep mulch away from the trunk.[^umn-apple]

Editorial follow-up: record the planting date, labels, planting level, support and initial watering. Recheck settling, tree lean, tie abrasion and root-zone moisture. Correct loose support using its installation instructions; seek nursery help if the tree cannot remain upright or the graft position is uncertain. A leaning tree and wilted foliage require different checks; neither observation alone proves a nutrient deficiency.

The soil report supplies local amendment decisions; this task supplies no universal fertilizer dose or irrigation volume. Confirm local ongoing moisture management before leaving a newly planted tree unattended. Pruning/training, winter protection, fruit thinning and specific pest diagnosis remain separate research tasks. [Source audit](../sources/apple-research.md).


[^umn-apple]: [Marissa Schuh, Emily E. Hoover, Emily S. Tepe, Annie Klodd and Doug Foulk — Growing apples in the home garden; reviewed 2026](https://extension.umn.edu/fruit/growing-apples).

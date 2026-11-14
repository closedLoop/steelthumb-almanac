---
type: Procedure
title: Make the first cut on an unbranched apple maiden
description: Initial UK bush-form pruning of a dormant unfeathered maiden, with M27 exception and next-stage
  handoff.
status: draft
sources:
- id: rhs-apple-new
  title: 'RHS Advice Team — Apple and pears: pruning newly planted trees'
  resource: https://www.rhs.org.uk/fruit/apples/pruning-new-trees
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: descriptive
    statement: An unfeathered maiden is a one-year-old tree without side-shoots.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Before you start — Your young tree
  - id: timing
    kind: recommendation
    statement: Prune after planting while dormant; for spring/summer-planted leafy trees, wait until winter.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: When to prune new apple and pear trees
  - id: cut
    kind: recommendation
    statement: Cut just above a bud, sloping away from it.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: How to prune new apple and pear trees
  - id: height
    kind: recommendation
    statement: For this bush-training route, cut the unbranched stem at about 75 cm above ground.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training. Excludes M27 exception below.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 1
    quantity:
      property: initial_heading_height
      unit: cm
      value: 75
      basis: Approximate stem cut height above ground, not mature tree height.
  - id: m27
    kind: recommendation
    statement: For M27-rooted trees, use 60 cm instead.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training. M27 rootstock only.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 1
    quantity:
      property: initial_heading_height
      unit: cm
      value: 60
      basis: M27 exception, replacing the 75 cm setting.
  - id: buds
    kind: recommendation
    statement: Retain three or four healthy buds below the cut.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 1
    quantity:
      property: healthy_buds_below_cut
      unit: bud
      min: 3
      max: 4
      basis: Required healthy buds below initial stem cut.
  - id: support
    kind: recommendation
    statement: Replace the nursery cane with a stake.
    applicability:
      conditions: UK unfeathered apple maiden for a free-standing bush form; initial pruning only, not
        central-leader or restricted-form training.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 2
  relations:
  - predicate: applies_to
    target: ../crops/apple.md
---

# Make the first cut on an unbranched apple maiden

## Purpose and prerequisites

Begin the RHS bush-tree framework on a newly planted [apple](../crops/apple.md). Confirm the nursery age, rootstock and intended training form. Have sharp secateurs and an installed or ready-to-install stake/support arrangement appropriate to that stock. The first cut does not establish the tree's entire future framework.

<a id="stock"></a>
An unfeathered maiden is a one-year-old tree without side-shoots.[^rhs-apple-new]

<a id="timing"></a>
Prune after planting while dormant; for spring/summer-planted leafy trees, wait until winter.[^rhs-apple-new]

Editorial eligibility check: inspect the actual tree before using its nursery label as a shortcut. A tree already carrying side branches or a previously headed stem needs the branched-tree instructions instead. Confirm that the intended design is a bush form; do not remove a leader selected for a central-leader system using this task.

## Make the initial cut

Identify the rootstock branch below, locate healthy buds and mark the proposed cut before using the secateurs.

<a id="cut"></a>
Cut just above a bud, sloping away from it.[^rhs-apple-new]

<a id="height"></a>
For this bush-training route, cut the unbranched stem at about 75 cm above ground.[^rhs-apple-new]

<a id="m27"></a>
For M27-rooted trees, use 60 cm instead.[^rhs-apple-new]

<a id="buds"></a>
Retain three or four healthy buds below the cut.[^rhs-apple-new]

If the required healthy buds cannot be found near the stated height, obtain nursery guidance before cutting. Do not treat dried or damaged buds as eligible merely to meet a count.

<a id="support"></a>
Replace the nursery cane with a stake.[^rhs-apple-new]

Stake dimensions, installation and tie adjustment remain a supplier/site input; complete that arrangement before leaving the cut tree unsupported. Existing [rootstock support requirements](../guides/apple-material-selection.md#support) still apply.

## Observe and hand off

Editorial record: photograph the stem and buds, record cut height and rootstock, and observe which buds develop into side shoots. If buds fail to grow, distinguish absent growth from later broken shoots and inspect establishment conditions with the nursery before repeating a lower cut. A failed first cut is not evidence for a universal lower height.

The following dormant season, continue with [branched-stock framework training](train-apple-bush-framework.md). Confirm the actual resulting shoots before proceeding. Do not jump directly to the [established-tree routine](prune-established-apple.md). First cropping decisions and adaptations outside the UK remain open.


[^rhs-apple-new]: [RHS Advice Team — Apple and pears: pruning newly planted trees](https://www.rhs.org.uk/fruit/apples/pruning-new-trees).

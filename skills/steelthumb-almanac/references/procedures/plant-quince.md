---
type: Procedure
title: Plant a quince tree in the ground
description: UK dormant planting with general tree-depth guidance explicitly applied to common quince.
status: draft
sources:
- id: rhs-quince
  title: RHS Advice Team — How to grow quinces
  resource: https://www.rhs.org.uk/fruit/quince/grow-your-own
- id: rhs-tree-plant
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a sunny, warm, sheltered site with moisture-retentive soil; plant dormant trees in
      the UK winter.
    applicability:
      conditions: RHS UK common-quince guidance; outdoor ground route, with cultivar/rootstock selected
        for the site.
    evidence:
    - source_id: rhs-quince
      relation: supports
      locator: Planting
  - id: conditions
    kind: recommendation
    statement: Avoid frozen or waterlogged ground.
    applicability:
      conditions: General RHS tree planting applied to quince.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: When to plant trees and shrubs
  - id: prepare
    kind: recommendation
    statement: Soak bare roots for about 30 minutes; water potted trees before removing their containers.
    applicability:
      conditions: General RHS tree planting applied to quince.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
    quantity:
      property: bare_root_soak
      unit: min
      value: 30
      basis: Approximate preplant soak; not a watering interval.
  - id: roots
    kind: recommendation
    statement: Spread bare roots; trim potbound roots, leaving other rootballs undisturbed.
    applicability:
      conditions: General RHS tree planting applied to quince.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
  - id: hole
    kind: recommendation
    statement: Dig no deeper than the roots and ideally at least three times their diameter.
    applicability:
      conditions: General RHS tree planting applied to quince.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
    quantity:
      property: hole_width_factor
      unit: ratio
      value: 3
      basis: Ideal minimum hole diameter relative to root-system diameter.
  - id: depth
    kind: recommendation
    statement: Position the first root flare at finished soil level.
    applicability:
      conditions: General RHS tree planting applied to quince.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
  - id: backfill
    kind: recommendation
    statement: Backfill around the roots, firm gently and water in.
    applicability:
      conditions: General RHS tree planting applied to quince.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
  - id: stake
    kind: recommendation
    statement: Support the newly planted tree with a sturdy stake.
    applicability:
      conditions: RHS UK common-quince guidance; outdoor ground route, with cultivar/rootstock selected
        for the site.
    evidence:
    - source_id: rhs-quince
      relation: supports
      locator: Planting
  relations:
  - predicate: applies_to
    target: /crops/quince.md
---

# Plant a quince tree in the ground

Start with a nursery [common quince](../crops/quince.md), its cultivar/rootstock labels, a planting site sized for its mature spread, water, spade, stake and suitable tree tie. Resolve rootstock, eventual spread and local winter suitability with the nursery before buying; pear spacing on quince rootstocks is not quince-tree spacing.

<a id="site"></a>
Use a sunny, warm, sheltered site with moisture-retentive soil; plant dormant trees in the UK winter.[^rhs-quince]

<a id="conditions"></a>
Avoid frozen or waterlogged ground.[^rhs-tree-plant]

<a id="prepare"></a>
Soak bare roots for about 30 minutes; water potted trees before removing their containers.[^rhs-tree-plant]

<a id="roots"></a>
Spread bare roots; trim potbound roots, leaving other rootballs undisturbed.[^rhs-tree-plant]

<a id="hole"></a>
Dig no deeper than the roots and ideally at least three times their diameter.[^rhs-tree-plant]

<a id="depth"></a>
Position the first root flare at finished soil level.[^rhs-tree-plant]

<a id="backfill"></a>
Backfill around the roots, firm gently and water in.[^rhs-tree-plant]

<a id="stake"></a>
Support the newly planted tree with a sturdy stake.[^rhs-quince]

Identify the first roots separately from the graft swelling. If the root flare is obscured or the nursery configuration is unusual, resolve it with the nursery before setting depth. This route assumes a suitable existing soil; shallow/light-soil amendment design remains a separate decision. Do not bury organic material beneath the roots to manufacture depth.

Place the support without displacing the root system or changing the finished level; obtain the nursery’s support arrangement for the actual tree size. Record label, planting date, final root flare, support and initial moisture. Recheck settling, lean and tie fit after planting. Continue with [ground care and moisture checks](../guides/quince-ground-care.md).

This procedure does not supply a container layout, mature-tree transplant method or pruning plan. A wilted newly planted tree is not automatically dry: investigate its actual root zone before repeated irrigation. [Source scope](../sources/quince-research.md).


[^rhs-quince]: [RHS Advice Team — How to grow quinces](https://www.rhs.org.uk/fruit/quince/grow-your-own).
[^rhs-tree-plant]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

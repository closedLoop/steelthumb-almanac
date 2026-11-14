---
type: Procedure
title: Plant a European pear in the ground
description: UK quince-rooted free-standing pear establishment with explicit general-tree adaptations.
status: draft
sources:
- id: rhs-pear
  title: RHS Advice Team — How to grow pears
  resource: https://www.rhs.org.uk/fruit/pears/grow-your-own
- id: rhs-tree-plant
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose sun and shelter, avoiding late-frost pockets.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting — opening paragraph
  - id: season
    kind: recommendation
    statement: Prefer dormant planting; avoid frozen, waterlogged or hot, dry conditions.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting — timing paragraph
  - id: quince-a
    kind: recommendation
    statement: Space Quince A pears 3.5–5.5 m apart.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. Quince A only.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting — spacing paragraph
    quantity:
      property: tree_spacing
      unit: m
      min: 3.5
      max: 5.5
      basis: Free-standing ground trees, not cordons or container count.
  - id: quince-c
    kind: recommendation
    statement: Space Quince C or Quince Eline pears 2.5–3.5 m apart.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. Quince C or Eline only.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting — spacing paragraph
    quantity:
      property: tree_spacing
      unit: m
      min: 2.5
      max: 3.5
      basis: Free-standing ground trees, not trained wall forms.
  - id: prepare
    kind: recommendation
    statement: Water potted stock before removal; soak bare roots for about 30 minutes.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. General tree guidance adapted to pear.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting — prewatering
    quantity:
      property: bare_root_soak_duration
      unit: minute
      value: 30
      basis: Approximate preplant soak; not potted-stock immersion.
  - id: roots
    kind: recommendation
    statement: Spread bare roots; trim potbound roots, leaving non-potbound rootballs undisturbed.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. General tree guidance adapted to pear.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting — roots
  - id: hole
    kind: recommendation
    statement: Dig no deeper than the roots and ideally at least three times their diameter.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. General tree guidance adapted to pear.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting — planting hole
    quantity:
      property: preferred_minimum_hole_width_factor
      unit: ratio
      value: 3
      basis: Relative to root-system diameter, not tree spacing or depth.
  - id: flare
    kind: recommendation
    statement: Set the first root flare at finished soil level.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. General tree guidance adapted to pear.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting — placement
  - id: fill
    kind: recommendation
    statement: Backfill around the roots, firm gently and water in.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route. General tree guidance adapted to pear.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting — refill and firm
  - id: support
    kind: recommendation
    statement: Install stakes for free-standing pears at planting.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting — spacing and support paragraph
  - id: aftercare
    kind: recommendation
    statement: Water new pears regularly during dry spells and keep mulch off the trunk.
    applicability:
      conditions: UK free-standing European pears on identified quince rootstocks; regional home-garden
        ground route.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Plant Care — Watering and Mulching
  relations:
  - predicate: applies_to
    target: ../crops/pear-european.md
---

# Plant a European pear in the ground

## Scope and prerequisites

Use an identified [European pear](../crops/pear-european.md) with a locally suitable cultivar/rootstock combination and a resolved [pollination partner](../guides/pear-material-and-harvest-type.md#partner). Confirm that the rootstock is one of the spacing branches below. Seedling, OHxF, unknown stock and wall-trained forms need their own layout evidence.

Have water, digging tools, nursery rootstock information and a suitable stake/tie arrangement ready. Resolve any soil amendment requirement locally before planting. Support dimensions and attachment details depend on stock and site; this task does not construct an engineered support.

## Choose the site and layout

<a id="site"></a>
Choose sun and shelter, avoiding late-frost pockets.[^rhs-pear]

<a id="season"></a>
Prefer dormant planting; avoid frozen, waterlogged or hot, dry conditions.[^rhs-pear]

<a id="quince-a"></a>
Space Quince A pears 3.5–5.5 m apart.[^rhs-pear]

<a id="quince-c"></a>
Space Quince C or Quince Eline pears 2.5–3.5 m apart.[^rhs-pear]

The spacing ranges are regional planning guidance. Select the actual planting stations with the nursery using mature size and access needs; do not average the two rootstock branches.

## Prepare and plant

<a id="prepare"></a>
Water potted stock before removal; soak bare roots for about 30 minutes.[^rhs-tree-plant]

<a id="roots"></a>
Spread bare roots; trim potbound roots, leaving non-potbound rootballs undisturbed.[^rhs-tree-plant]

<a id="hole"></a>
Dig no deeper than the roots and ideally at least three times their diameter.[^rhs-tree-plant]

<a id="flare"></a>
Set the first root flare at finished soil level.[^rhs-tree-plant]

<a id="fill"></a>
Backfill around the roots, firm gently and water in.[^rhs-tree-plant]

The hole, root handling and flare instructions are general RHS tree guidance applied to pear. Identify the root flare separately from the graft swelling; have the nursery resolve obscured landmarks or an unusual graft configuration before setting depth. Do not substitute the pot rim or a buried nursery soil line for an identified root flare.

<a id="support"></a>
Install stakes for free-standing pears at planting.[^rhs-pear]

<a id="aftercare"></a>
Water new pears regularly during dry spells and keep mulch off the trunk.[^rhs-pear]

Install the chosen support without changing the finished planting level. Record the cultivar/rootstock labels, date, tree spacing, root flare and initial watering.

## Follow up

Editorial checks: revisit settling, lean, tie fit and root-zone moisture. Compare a wilted plant's actual root-zone condition with its watering history before adding more water; surface appearance alone is an incomplete check. If the root flare has sunk, support is failing or root condition remains uncertain, obtain nursery help before covering more trunk or repeatedly watering.

Continue observing new growth and survival separately from later flowering and harvest. Poor growth is not by itself a fertilizer diagnosis. Detailed nutrition, irrigation volumes, pear training and pest diagnosis still need additional evidence. The eventual [harvest task](harvest-european-pears.md) applies only after its identity and maturity prerequisites are met.

[Source audit](../sources/pear-establishment-research.md). This ground route does not establish pot, fabric-bag, greenhouse or nutrient-solution performance.


[^rhs-pear]: [RHS Advice Team — How to grow pears](https://www.rhs.org.uk/fruit/pears/grow-your-own).
[^rhs-tree-plant]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

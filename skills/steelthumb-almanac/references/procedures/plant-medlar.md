---
type: Procedure
title: Plant and establish a medlar tree
description: UK ground planting and early care with general tree-depth guidance clearly identified.
status: draft
sources:
- id: rhs-medlar
  title: RHS Advice Team — How to grow medlars
  resource: https://www.rhs.org.uk/fruit/medlars/grow-your-own
- id: rhs-tree-plant
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Plant dormant trees in a sheltered sunny site with deep, fertile, well-drained soil.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Planting
  - id: clearance
    kind: recommendation
    statement: RHS advises at least 5 m clearance from other trees or buildings.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Planting
    quantity:
      property: minimum_clearance
      unit: m
      value: 5
      basis: UK canopy planning distance, not a container dimension or universal orchard spacing.
  - id: prepare
    kind: recommendation
    statement: Soak bare roots about 30 minutes; water potted stock before removal.
    applicability:
      conditions: General RHS tree planting applied explicitly to a nursery medlar; ground route.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
    quantity:
      property: bare_root_soak
      unit: min
      value: 30
      basis: Preplant soak, not repeat irrigation.
  - id: roots
    kind: recommendation
    statement: Spread bare roots; trim potbound roots and leave other rootballs undisturbed.
    applicability:
      conditions: General RHS tree planting applied explicitly to a nursery medlar; ground route.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
  - id: hole
    kind: recommendation
    statement: Dig no deeper than the roots and ideally at least three times their diameter.
    applicability:
      conditions: General RHS tree planting applied explicitly to a nursery medlar; ground route.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
    quantity:
      property: hole_width_factor
      unit: ratio
      value: 3
      basis: Ideal minimum diameter relative to root-system diameter.
  - id: depth
    kind: recommendation
    statement: Set the first root flare at finished soil level.
    applicability:
      conditions: General RHS tree planting applied explicitly to a nursery medlar; ground route.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
  - id: backfill
    kind: recommendation
    statement: Backfill around roots, firm gently and water in.
    applicability:
      conditions: General RHS tree planting applied explicitly to a nursery medlar; ground route.
    evidence:
    - source_id: rhs-tree-plant
      relation: supports
      locator: Guide to planting
  - id: support
    kind: recommendation
    statement: Install a sturdy stake at planting.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Staking
  - id: water
    kind: recommendation
    statement: Water during dry spells in the first growing season and prolonged dry spells in the following
      two years.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Plant Care — Watering
  - id: mulch
    kind: recommendation
    statement: Apply 5–7.5 cm organic mulch in late winter or early spring, keeping the trunk clear.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Plant Care — Mulching
    quantity:
      property: mulch_depth
      unit: cm
      min: 5
      max: 7.5
      basis: Surface mulch layer, not planting depth.
  relations:
  - predicate: applies_to
    target: /crops/medlar.md
---

# Plant and establish a medlar tree

Start with an identified [medlar](../crops/medlar.md), suitable nursery rootstock/cultivar, water, spade, stake and tree tie. Resolve eventual canopy spread and tree-specific support before laying out the site. Use suitable unfrozen, non-waterlogged ground; this route does not remediate an unsuitable soil or transplant a mature tree.

<a id="site"></a>
Plant dormant trees in a sheltered sunny site with deep, fertile, well-drained soil.[^rhs-medlar]

<a id="clearance"></a>
RHS advises at least 5 m clearance from other trees or buildings.[^rhs-medlar]

<a id="prepare"></a>
Soak bare roots about 30 minutes; water potted stock before removal.[^rhs-tree-plant]

<a id="roots"></a>
Spread bare roots; trim potbound roots and leave other rootballs undisturbed.[^rhs-tree-plant]

<a id="hole"></a>
Dig no deeper than the roots and ideally at least three times their diameter.[^rhs-tree-plant]

**Depth decision:** an older MSU medlar bulletin reports buried-graft advice that has not been reconciled with this general root-flare approach. Resolve the actual scion/rootstock and planting landmarks with the nursery before performing this step. See [regional evidence](../guides/medlar-regional-decisions.md#graft-conflict) and the [current supplier comparison](../guides/medlar-regional-decisions.md#whiffletree-own-roots): deliberate scion rooting and an above-ground graft are different intended routes.

<a id="depth"></a>
Set the first root flare at finished soil level.[^rhs-tree-plant]

<a id="backfill"></a>
Backfill around roots, firm gently and water in.[^rhs-tree-plant]

<a id="support"></a>
Install a sturdy stake at planting.[^rhs-medlar]

<a id="water"></a>
Water during dry spells in the first growing season and prolonged dry spells in the following two years.[^rhs-medlar]

<a id="mulch"></a>
Apply 5–7.5 cm organic mulch in late winter or early spring, keeping the trunk clear.[^rhs-medlar]

The general RHS tree instructions supply root handling and planting depth. Distinguish root flare from graft swelling; ask the nursery to identify obscured landmarks before planting. Do not copy a graft height from another fruit. Select support without changing the final root level, and retain access for inspection.

## Observe establishment

Editorial follow-up: record label, planting date, root flare, support, moisture and new growth. Recheck settling, lean and tie fit. Distinguish wet lower soil from a dry rootball before responding to wilt; an apparently dry surface is insufficient evidence. Refer persistent decline or unexplained dieback for diagnosis.

Formative pruning and nutrition remain separate decisions. Do not infer a fertilizer deficit from slow establishment alone. Obtain a tree-specific pruning plan before removing framework growth. The eventual [harvest/bletting task](harvest-and-blet-medlars.md) begins only when fruit meets its stage cues; no first-harvest year is promised. Container and controlled-system establishment remain unreviewed. [Evidence scope](../sources/medlar-research.md).


[^rhs-medlar]: [RHS Advice Team — How to grow medlars](https://www.rhs.org.uk/fruit/medlars/grow-your-own).
[^rhs-tree-plant]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

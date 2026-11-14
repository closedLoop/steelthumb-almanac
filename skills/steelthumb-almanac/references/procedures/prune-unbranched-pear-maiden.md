---
type: Procedure
title: Make the first cut on an unbranched pear maiden
description: Initial dormant bush-form heading and handoff to pear framework training.
status: draft
sources:
- id: rhs-new
  title: 'RHS Advice Team — Apples and pears: pruning new trees'
  resource: https://www.rhs.org.uk/fruit/apples/pruning-new-trees
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: Prune dormant newly planted stock; defer leafy spring/summer stock until winter.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: When to prune new apple and pear trees
  - id: cut
    kind: recommendation
    statement: Cut above a bud, sloping away.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: How to prune new apple and pear trees
  - id: height
    kind: recommendation
    statement: Head the unbranched stem at approximately 75 cm.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 1
    quantity:
      property: initial_heading_height
      unit: cm
      value: 75
      basis: Above ground; bush-form stem cut, not mature height
  - id: buds
    kind: recommendation
    statement: Keep 3–4 healthy buds below the cut.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 1
    quantity:
      property: buds_below_cut
      unit: bud
      min: 3
      max: 4
      basis: Healthy retained buds below stem cut
  - id: stake
    kind: recommendation
    statement: Replace the nursery cane with a stake.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Pruning an unfeathered maiden — step 2
  relations:
  - predicate: applies_to
    target: ../crops/pear-european.md
---

# Make the first cut on an unbranched pear maiden

## Entry decision

Use for an identified [European pear](../crops/pear-european.md) sold as an unbranched maiden and intended for a bush form. Inspect the actual stock: already branched or previously headed trees need the [framework task](train-pear-bush-framework.md). Confirm nursery history and intended design before removing a stem selected for another training system. Have sharp secateurs, a height measure and a stock-appropriate support plan ready.

<a id="timing"></a>
Prune dormant newly planted stock; defer leafy spring/summer stock until winter.[^rhs-new]

<a id="cut"></a>
Cut above a bud, sloping away.[^rhs-new]

<a id="height"></a>
Head the unbranched stem at approximately 75 cm.[^rhs-new]

<a id="buds"></a>
Keep 3–4 healthy buds below the cut.[^rhs-new]

<a id="stake"></a>
Replace the nursery cane with a stake.[^rhs-new]

Editorial execution check: mark the proposed cut and identify the retained healthy buds before cutting. If these conditions cannot be met on the actual tree, seek nursery guidance; do not invent a lower cut to satisfy a count. Stake dimensions, installation and ties remain stock/site inputs and must be resolved before leaving the tree unsupported.

## Follow-up

Record cut height, stock identity, buds and support. Observe which buds develop, distinguishing absent growth from later damage. If the expected shoots fail, investigate establishment before repeating the cut. In the next dormant season assess the tree for [framework training](train-pear-bush-framework.md). The [established routine](prune-established-pear.md) is a later task.

[Evidence scope](../sources/pear-young-training-research.md). No guaranteed shoot response, quantified yield or global climate transfer is claimed.


[^rhs-new]: [RHS Advice Team — Apples and pears: pruning new trees](https://www.rhs.org.uk/fruit/apples/pruning-new-trees).

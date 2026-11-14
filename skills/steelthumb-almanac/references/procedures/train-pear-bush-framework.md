---
type: Procedure
title: Train a young pear bush framework
description: Successive dormant stages for branched pear stock and previously headed maidens.
status: draft
sources:
- id: rhs-new
  title: 'RHS Advice Team — Apples and pears: pruning new trees'
  resource: https://www.rhs.org.uk/fruit/apples/pruning-new-trees
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Select 3–4 strong, spaced, outward, wide-angled laterals.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 1 pruning — step 1
    quantity:
      property: initial_laterals
      unit: shoot
      min: 3
      max: 4
      basis: Total selected laterals in initial branched stage
  - id: height
    kind: recommendation
    statement: Place the uppermost selection around 75 cm above ground.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 1 pruning — step 1
    quantity:
      property: upper_lateral_height
      unit: cm
      value: 75
      basis: Approximate attachment height
  - id: leader
    kind: recommendation
    statement: Cut the leader or replacement upright above that uppermost lateral.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 1 pruning — step 2
  - id: shorten
    kind: recommendation
    statement: Remove half to two-thirds of selected laterals; cut above outward buds.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 1 pruning — step 3
    quantity:
      property: lateral_length_removed
      unit: fraction
      min: 0.5
      max: 0.6666666666666666
      basis: Fraction removed at first branched stage, not retained
  - id: clear
    kind: recommendation
    statement: Clear additional laterals below the selected framework.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 1 pruning — step 4
  - id: count-next
    kind: recommendation
    statement: 'Next dormant stage: select 8–10 spaced framework shoots.'
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 2 pruning — step 1
    quantity:
      property: framework_shoots
      unit: shoot
      min: 8
      max: 10
      basis: Total selected shoots, not per original branch
  - id: shorten-next
    kind: recommendation
    statement: Remove one-third to half; use outward buds, or upward buds on drooping shoots.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 2 pruning — step 2
    quantity:
      property: framework_length_removed
      unit: fraction
      min: 0.3333333333333333
      max: 0.5
      basis: Second-stage shoot fraction removed
  - id: clear-next
    kind: recommendation
    statement: Remove crowded/unneeded shoots and strong central uprights.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 2 pruning — steps 3–5
  - id: third
    kind: recommendation
    statement: 'Third stage: remove one-quarter of last season’s main-branch extension.'
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 3 pruning — step 1
    quantity:
      property: extension_removed
      unit: fraction
      value: 0.25
      basis: Previous-season extension only
  - id: laterals
    kind: recommendation
    statement: Retain other laterals except inward, crowded or rubbing shoots.
    applicability:
      conditions: UK young European pear for a free-standing open-centred bush; not central-leader, standard
        or restricted-form training.
    evidence:
    - source_id: rhs-new
      relation: supports
      locator: Year 3 pruning — step 2
  relations:
  - predicate: applies_to
    target: ../crops/pear-european.md
---

# Train a young pear bush framework

## Prerequisites and stage selection

Use an identified [European pear](../crops/pear-european.md) intended for a bush form. Confirm stock history, support, healthy buds and the actual developed branches. Have sharp secateurs and a height measure. Enter with suitable branched nursery stock, or return after the [unbranched first cut](prune-unbranched-pear-maiden.md). Apply its [dormancy rule](prune-unbranched-pear-maiden.md#timing).

Stages describe completed training work, not simply years since purchase. Record the previous stage before choosing the next. This is not a central-leader, cordon, espalier, fan or taller-standard recipe.

## First branched stage

<a id="select"></a>
Select 3–4 strong, spaced, outward, wide-angled laterals.[^rhs-new]

<a id="height"></a>
Place the uppermost selection around 75 cm above ground.[^rhs-new]

<a id="leader"></a>
Cut the leader or replacement upright above that uppermost lateral.[^rhs-new]

<a id="shorten"></a>
Remove half to two-thirds of selected laterals; cut above outward buds.[^rhs-new]

<a id="clear"></a>
Clear additional laterals below the selected framework.[^rhs-new]

Editorial interpretation: count the uppermost selected lateral within the total retained below the leader cut. The source's two count phrases are not diagram-verified here. If the available branches cannot meet the intended arrangement, resolve the selection with a nursery or practical demonstration before cutting; do not force a count by retaining damaged or poorly positioned growth.

## Following dormant stage

<a id="count-next"></a>
Next dormant stage: select 8–10 spaced framework shoots.[^rhs-new]

<a id="shorten-next"></a>
Remove one-third to half; use outward buds, or upward buds on drooping shoots.[^rhs-new]

<a id="clear-next"></a>
Remove crowded/unneeded shoots and strong central uprights.[^rhs-new]

Inspect what actually developed before advancing. Weak establishment or damaged framework calls for investigation, not an automatic second round of shortening.

## Third stage and handoff

<a id="third"></a>
Third stage: remove one-quarter of last season’s main-branch extension.[^rhs-new]

<a id="laterals"></a>
Retain other laterals except inward, crowded or rubbing shoots.[^rhs-new]

Proceed to [established pear pruning](prune-established-pear.md) when the framework and stage fit that task. Its canopy percentage does not replace these formative fractions.

## Observation record

Photograph selected branches and record stage, stock, removed fractions and tie condition. Compare subsequent shoots with the planned framework at the next dormant inspection. Record failures as well as successful branching. This sequence does not diagnose dieback or prescribe nutrient rescue. Early fruit retention, restricted forms and regional adaptations remain separate questions.

[Source scope and unavailable figures](../sources/pear-young-training-research.md).


[^rhs-new]: [RHS Advice Team — Apples and pears: pruning new trees](https://www.rhs.org.uk/fruit/apples/pruning-new-trees).

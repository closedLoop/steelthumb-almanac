---
type: Procedure
title: Train a young apple bush framework
description: Staged UK framework selection for branched nursery apples and previously headed maidens.
status: draft
sources:
- id: rhs-apple-new
  title: 'RHS Advice Team — Apple and pears: pruning newly planted trees'
  resource: https://www.rhs.org.uk/fruit/apples/pruning-new-trees
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: 'First branched stage: select 3–4 strong, evenly spaced, wide-angled outward laterals.'
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 1 pruning, step 1
    quantity:
      property: selected_laterals
      unit: shoot
      min: 3
      max: 4
      basis: Total initial selected laterals.
  - id: height
    kind: recommendation
    statement: The uppermost selected lateral should be about 75 cm above ground.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms. Non-M27 stock.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 1 pruning, step 1
    quantity:
      property: uppermost_selected_lateral_height
      unit: cm
      value: 75
      basis: Approximate attachment height for bush training.
  - id: m27
    kind: recommendation
    statement: On M27, use 60 cm instead.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms. M27 stock.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 1 pruning, step 1
    quantity:
      property: uppermost_selected_lateral_height
      unit: cm
      value: 60
      basis: M27 alternative attachment height.
  - id: leader
    kind: recommendation
    statement: Cut the main stem, or replacement upright, just above the uppermost selected lateral.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 1 pruning, step 2
  - id: shorten-first
    kind: recommendation
    statement: Remove half to two-thirds of each selected lateral, cutting above an outward-facing bud.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 1 pruning, step 3
    quantity:
      property: lateral_fraction_removed
      unit: fraction
      min: 0.5
      max: 0.6666666666666666
      basis: Initial selected lateral length removed.
  - id: clear
    kind: recommendation
    statement: Remove additional side-shoots below the selected framework.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 1 pruning, step 4
  - id: second-count
    kind: recommendation
    statement: 'Next dormant stage: select 8–10 well-spaced framework shoots.'
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 2 pruning, step 1
    quantity:
      property: framework_shoots
      unit: shoot
      min: 8
      max: 10
      basis: Second training stage; not shoots per original branch.
  - id: second-cut
    kind: recommendation
    statement: Shorten those shoots by one-third to half; use outward buds, or upward buds on drooping
      shoots.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 2 pruning, step 2
    quantity:
      property: framework_fraction_removed
      unit: fraction
      min: 0.3333333333333333
      max: 0.5
      basis: Second-stage shoot length removed.
  - id: second-clear
    kind: recommendation
    statement: Remove crowded or unneeded shoots and any strong central upright.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 2 pruning, steps 3–5
  - id: third-cut
    kind: recommendation
    statement: 'Third stage: remove one-quarter of last season’s main-branch extension.'
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 3 pruning, step 1
    quantity:
      property: extension_fraction_removed
      unit: fraction
      value: 0.25
      basis: Previous-season main-branch growth only.
  - id: third-laterals
    kind: recommendation
    statement: Keep main-branch laterals unless inward-growing, crowded or rubbing.
    applicability:
      conditions: UK RHS young apple bush training; branched stock and subsequent dormant stages, not
        central-leader or restricted forms.
    evidence:
    - source_id: rhs-apple-new
      relation: supports
      locator: Year 3 pruning, step 2
  relations:
  - predicate: applies_to
    target: ../crops/apple.md
---

# Train a young apple bush framework

## Entry and equipment

Use this task for an [apple](../crops/apple.md) intended to become a free-standing bush tree with an open centre. Identify rootstock and nursery history first. Sharp secateurs, a height measure, stock-appropriate support and the ability to identify healthy buds are prerequisites. This is not a central-leader, cordon or espalier method.

Enter the first branched stage with a feathered maiden or suitable partly trained two-year-old tree. For an unbranched maiden, complete the [initial cut](prune-unbranched-apple-maiden.md) and return the following winter after lateral shoots have developed. Apply the [dormant timing rule](prune-unbranched-apple-maiden.md#timing); do not prune newly planted leafy stock as if it were dormant.

The numbered stages below follow the source’s training sequence. They are not interchangeable with nursery age or a universal count of calendar years since purchase. Record completed work before advancing.

## First branched stage

<a id="select"></a>
First branched stage: select 3–4 strong, evenly spaced, wide-angled outward laterals.[^rhs-apple-new]

<a id="height"></a>
The uppermost selected lateral should be about 75 cm above ground.[^rhs-apple-new]

<a id="m27"></a>
On M27, use 60 cm instead.[^rhs-apple-new]

<a id="leader"></a>
Cut the main stem, or replacement upright, just above the uppermost selected lateral.[^rhs-apple-new]

<a id="shorten-first"></a>
Remove half to two-thirds of each selected lateral, cutting above an outward-facing bud.[^rhs-apple-new]

<a id="clear"></a>
Remove additional side-shoots below the selected framework.[^rhs-apple-new]

Interpret the initial selection count as the total retained laterals below the stem cut, including the uppermost one. This is an editorial reading of steps 1–2 together, not a diagram-verified measurement. If existing growth cannot form that framework near the stated height, obtain nursery advice rather than forcing unsuitable shoots into the count.

## Following dormant stage

<a id="second-count"></a>
Next dormant stage: select 8–10 well-spaced framework shoots.[^rhs-apple-new]

<a id="second-cut"></a>
Shorten those shoots by one-third to half; use outward buds, or upward buds on drooping shoots.[^rhs-apple-new]

<a id="second-clear"></a>
Remove crowded or unneeded shoots and any strong central upright.[^rhs-apple-new]

Inspect the actual developed framework before selection; do not advance solely because another year elapsed. If growth is weak or damaged, record the missing framework and resolve establishment or injury before applying another round of shortening.

## Third stage and handoff

<a id="third-cut"></a>
Third stage: remove one-quarter of last season’s main-branch extension.[^rhs-apple-new]

<a id="third-laterals"></a>
Keep main-branch laterals unless inward-growing, crowded or rubbing.[^rhs-apple-new]

After this formative sequence, move to the [established-tree winter routine](prune-established-apple.md) when the tree’s form and condition fit that procedure. Its canopy-removal percentage is not a replacement for these formative cuts.

## Checks and outcomes

Editorial follow-up: photograph selected branches, mark the training stage and record the rootstock and cuts. During growth, observe new laterals, central upright regrowth, rubbing and damage at ties. At the next dormant inspection, compare that record with the actual structure before selecting cuts. Unexpected dieback or failed establishment needs diagnosis; this sequence does not prescribe fertilizer or disease surgery.

[Source inspection and unavailable illustrations](../sources/apple-young-training-research.md). Fruit retention during establishment, support construction, regional adaptations and comparative performance require further evidence.


[^rhs-apple-new]: [RHS Advice Team — Apple and pears: pruning newly planted trees](https://www.rhs.org.uk/fruit/apples/pruning-new-trees).

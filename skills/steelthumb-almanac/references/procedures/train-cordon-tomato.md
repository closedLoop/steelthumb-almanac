---
type: Procedure
title: Train a tomato as a cordon
description: Support and side-shoot removal with an explicit determinate-plant boundary.
status: draft
sources:
- id: rhs-tomato
  title: How to grow tomatoes — RHS
  resource: https://www.rhs.org.uk/vegetables/tomatoes/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: support
    kind: recommendation
    statement: Tie the main stem to a sturdy cane as it grows, or gently wind an anchored support string
      around the growing stem.
    applicability:
      conditions: RHS UK single-stem cordon method, in a greenhouse or outdoors; not every indeterminate
        training system.
    evidence:
    - source_id: rhs-tomato
      relation: supports
      locator: 'Cordons: training up supports'
  - id: sides
    kind: recommendation
    statement: For cordons, pinch or snap off side shoots emerging between the leaf and main stem.
    applicability:
      conditions: RHS UK single-stem cordon method, in a greenhouse or outdoors; not every indeterminate
        training system.
    evidence:
    - source_id: rhs-tomato
      relation: supports
      locator: 'Cordons: removing side-shoots'
  - id: bush
    kind: recommendation
    statement: Leave bush-tomato side shoots intact; support heavily loaded branches when needed.
    applicability:
      conditions: RHS UK determinate/bush branch; not cordon pruning.
    evidence:
    - source_id: rhs-tomato
      relation: supports
      locator: Pruning and Training — bush tomatoes
  relations:
  - predicate: applies_to
    target: /crops/tomato.md
---

# Train a tomato as a cordon

## Prerequisites

Confirm the [tomato](../crops/tomato.md) label identifies a cordon/indeterminate cultivar and select a single-main-stem system. Install a stable cane or purpose-built overhead string support at planting. Check structure and anchoring for the mature load; this task provides plant training, not engineering for hanging a crop from an unassessed roof.

<a id="support"></a>
Tie the main stem to a sturdy cane as it grows, or gently wind an anchored support string around the growing stem.[^rhs-tomato]

<a id="sides"></a>
For cordons, pinch or snap off side shoots emerging between the leaf and main stem.[^rhs-tomato]

<a id="bush"></a>
Leave bush-tomato side shoots intact; support heavily loaded branches when needed.[^rhs-tomato]

Check plants when watering. Identify the leaf, main stem and axillary side shoot before removal; a flower truss is not a side shoot. Loosen ties as the stem thickens and keep the support stable. Stop if the habit is unknown or the support is failing; identify the plant or secure support before further training.

This task does not prescribe universal topping, leaf stripping or truss thinning. RHS gives UK indoor/outdoor stopping rules, but long-season protected crops need separate decisions. After work, observe stem condition, tie pressure and continued growth. Record accidental breaks and retained branches. [Growing routes](../guides/tomato-growing-routes.md) · [Sources](../sources/tomato-research.md).


[^rhs-tomato]: [How to grow tomatoes — RHS](https://www.rhs.org.uk/vegetables/tomatoes/grow-your-own).

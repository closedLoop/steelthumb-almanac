---
type: Procedure
title: Harvest mizuna or mibuna leaves or rosettes
description: Physical picking methods with different retained growth points.
status: draft
sources:
- id: rhs-mizuna
  title: RHS Advice Team — How to grow mizuna and mibuna
  resource: https://www.rhs.org.uk/vegetables/mizuna-mibuna/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: At 8–10 cm plant height, pick a few outer leaves per plant and retain the rest for continued
      growth.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Harvesting
    quantity:
      property: initial_picking_plant_height
      unit: cm
      min: 8
      max: 10
      basis: Height of actively growing plants, not detached leaf length.
  - id: cut
    kind: recommendation
    statement: For whole-rosette cutting, RHS advises a knife or scissors about 5 cm above ground to allow
      resprouting.
    applicability:
      conditions: RHS alternate whole-rosette harvest; distinct from individual outer-leaf picking.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Harvesting
    quantity:
      property: cut_height
      unit: cm
      value: 5
      basis: Above ground; not a root-level cut.
  relations:
  - predicate: applies_to
    target: /crops/mizuna.md
  - predicate: applies_to
    target: /crops/mibuna.md
---

# Harvest mizuna or mibuna leaves or rosettes

Identify an established [mizuna](../crops/mizuna.md) or [mibuna](../crops/mibuna.md) crop, then choose either outer-leaf picking or elevated rosette cutting. These are alternatives, not consecutive steps.

<a id="pick"></a>
At 8–10 cm plant height, pick a few outer leaves per plant and retain the rest for continued growth.[^rhs-mizuna]

<a id="cut"></a>
For whole-rosette cutting, RHS advises a knife or scissors about 5 cm above ground to allow resprouting.[^rhs-mizuna]

Editorial follow-up: record retained growth, new leaves, texture and flowering before another harvest. Resprouting is the source's expectation, not a guaranteed number of cuts. [Kyomizore](../cultivars/mizuna-kyomizore.md) carries separate supplier harvest sizes; do not substitute that target into the UK small-leaf route without labeling the change.

Continue [care](care-for-mizuna.md). Market handling, storage and preparation protocols remain unresearched here. [Sources](../sources/mizuna-research.md).


[^rhs-mizuna]: [RHS Advice Team — How to grow mizuna and mibuna](https://www.rhs.org.uk/vegetables/mizuna-mibuna/grow-your-own).


Shared RHS instructions apply to [mibuna](../crops/mibuna.md) as well as mizuna. Any Takii or Kyomizore context on this page remains under its separately recorded mizuna scope.

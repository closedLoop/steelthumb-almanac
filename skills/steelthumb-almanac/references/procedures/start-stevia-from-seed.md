---
type: Procedure
title: Start stevia from seed
description: Supplier-scoped indoor sowing before an annual transplant crop.
status: draft
sources:
- id: jss-stevia
  title: Johnny’s Selected Seeds — Stevia, product 2305
  resource: https://www.johnnyseeds.com/herbs/stevia/stevia-herb-seed-2305.html
- id: uky-stevia
  title: Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky
  resource: https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow shallowly indoors 6–8 weeks before the expected last frost.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Sowing
    quantity:
      property: sowing_lead_time
      unit: week
      min: 6
      max: 8
      basis: Before expected last frost; nursery planning interval.
  - id: germination
    kind: recommendation
    statement: The supplier gives 7–21 days for germination at 68–75°F.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Days to Germination
    quantity:
      property: germination_temperature
      unit: degF
      min: 68
      max: 75
      basis: Supplier germination conditions; not mature-plant outdoor air tolerance.
  - id: prick
    kind: recommendation
    statement: Move seedlings to cell flats when large enough to handle; avoid overwatering.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Sowing
  - id: seed-limit
    kind: recommendation
    statement: Poor germination makes direct field sowing an unreliable starting route.
    applicability:
      conditions: Kentucky 2017 extension synthesis; underlying cited trials not independently inspected.
    evidence:
    - source_id: uky-stevia
      relation: supports
      locator: p. 2, Field-Grown
  relations:
  - predicate: applies_to
    target: /crops/stevia.md
---

# Start stevia from seed

Use fresh identified seed, drained nursery containers, a suitable seed-starting medium, water and a way to monitor germination conditions. Record lot and sowing date. The supplier says shallow sowing without an exact depth; use the actual packet if it supplies a more precise instruction.

<a id="sow"></a>
Sow shallowly indoors 6–8 weeks before the expected last frost.[^jss-stevia]

<a id="germination"></a>
The supplier gives 7–21 days for germination at 68–75°F.[^jss-stevia]

<a id="prick"></a>
Move seedlings to cell flats when large enough to handle; avoid overwatering.[^jss-stevia]

<a id="seed-limit"></a>
Poor germination makes direct field sowing an unreliable starting route.[^uky-stevia]

Editorial sequence: moisten the medium, sow shallowly without burying seed deeply, label the lot and maintain suitable moisture while checking drainage. Handle seedlings gently when transferring them to cells, and record emergence rather than treating the supplier interval as a guarantee. Protect young plants while they establish before [planting out](grow-stevia-transplants.md).

## Investigate poor emergence

Check lot age/storage, recorded temperature, sowing depth and whether the medium dried out or stayed saturated. Kentucky reports poor germination and variable seedlings; that does not prove an individual failure was genetic. Correct a documented nursery mismatch and compare emergence in a new labeled batch, or obtain reliable plugs if the planting season would otherwise be missed. Do not infer a complete germination-light or disease-control protocol from this short supplier instruction.

A clonal propagation route requires its own cutting or tissue-culture guidance. [Stevia](../crops/stevia.md) · [Sources](../sources/stevia-research.md).


[^jss-stevia]: [Johnny’s Selected Seeds — Stevia, product 2305](https://www.johnnyseeds.com/herbs/stevia/stevia-herb-seed-2305.html).
[^uky-stevia]: [Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky](https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf).

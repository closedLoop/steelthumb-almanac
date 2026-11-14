---
type: Cultivar
title: Joi Choi F1 pak choi
description: Supplier-scoped full-rosette selection with an explicit maturity-clock qualification.
status: draft
sources:
- id: johnny-joi
  title: Johnny’s Selected Seeds — Joi Choi F1, product 507
  resource: https://www.johnnyseeds.com/vegetables/greens/pac-choi-bok-choy/joi-choi-f1-green-seed-507.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Johnny’s describes Joi Choi F1 as a white-petioled, dark-green-leaved selection reaching
      12–15 inches tall.
    applicability:
      conditions: Johnny’s Joi Choi F1 supplier instructions; full rosettes, not a universal seed recipe.
    evidence:
    - source_id: johnny-joi
      relation: supports
      locator: Product description and Hybrid Status
    quantity:
      property: plant_height
      unit: in
      min: 12
      max: 15
      basis: Supplier description; not a guaranteed size.
  - id: spacing
    kind: recommendation
    statement: Space Joi Choi plants 10–12 inches apart.
    applicability:
      conditions: Johnny’s Joi Choi F1 supplier instructions; full rosettes, not a universal seed recipe.
    evidence:
    - source_id: johnny-joi
      relation: supports
      locator: Product description
    quantity:
      property: plant_spacing
      unit: in
      min: 10
      max: 12
      basis: Named supplier full-rosette layout.
  - id: maturity
    kind: descriptive
    statement: Johnny’s lists 50 days for Joi Choi; its crop-specific directions measure maturity from
      emergence after direct seeding.
    applicability:
      conditions: Johnny’s Joi Choi F1 supplier instructions; full rosettes, not a universal seed recipe.
    evidence:
    - source_id: johnny-joi
      relation: supports
      locator: Quick Facts; Growing Information — Days to Maturity
    quantity:
      property: time_after_emergence
      unit: day
      value: 50
      basis: Crop-specific clock; generic site popup instead describes seeding date.
  relations:
  - predicate: cultivar_of
    target: /crops/pak-choi.md
---

# Joi Choi F1 pak choi

<a id="selection"></a>
Johnny’s describes Joi Choi F1 as a white-petioled, dark-green-leaved selection reaching 12–15 inches tall.[^johnny-joi]

<a id="spacing"></a>
Space Joi Choi plants 10–12 inches apart.[^johnny-joi]

<a id="maturity"></a>
Johnny’s lists 50 days for Joi Choi; its crop-specific directions measure maturity from emergence after direct seeding.[^johnny-joi]

Use labeled seed and its current packet. The supplier's generic maturity popup and crop-specific instructions use different starting events; this page retains the crop-specific definition and records the disagreement. A calendar expectation does not override observable [harvest readiness](../procedures/harvest-pak-choi.md).

The supplier recommends another cultivar for its baby-leaf program; this page does not assert Joi Choi as its chosen repeated-leaf route. A hydroponic marketing badge is not a nutrient or environmental operating method. Trial results, heat/cold superiority, seed saving and local availability are not established here.

[Crop](../crops/pak-choi.md) · [Sow](../procedures/sow-pak-choi.md) · [Care](../procedures/care-for-pak-choi.md) · [Source notes](../sources/pak-choi-research.md).


[^johnny-joi]: [Johnny’s Selected Seeds — Joi Choi F1, product 507](https://www.johnnyseeds.com/vegetables/greens/pac-choi-bok-choy/joi-choi-f1-green-seed-507.html).

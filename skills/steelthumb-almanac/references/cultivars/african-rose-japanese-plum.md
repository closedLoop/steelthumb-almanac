---
type: Cultivar
title: African Rose Japanese plum
description: South African dessert cultivar with model-specific chilling and linked pollination evidence.
status: draft
sources:
- id: culdevco-rose
  title: Culdevco — African Rose cultivar information
  resource: https://culdevco.co.za/plums-cultivar-info-african-rose/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: African Rose, selection PR00-01, is an ARC Infruitec-Nietvoorbij dessert plum.
    applicability:
      conditions: South African cultivar account; nursery identity and local suitability still required.
    evidence:
    - source_id: culdevco-rose
      relation: supports
      locator: General
  - id: chill
    kind: descriptive
    statement: Culdevco lists African Rose at 200–400 Infruitec Chilling Units.
    applicability:
      conditions: Source prints 400–200; endpoints reordered only, with original model retained.
    evidence:
    - source_id: culdevco-rose
      relation: supports
      locator: Tree Characteristics — Chilling requirement
    quantity:
      property: chilling_requirement
      unit: Infruitec Chilling Unit
      min: 200
      max: 400
      basis: Culdevco cultivar range, not hours below a temperature or chill portions.
  - id: self
    kind: descriptive
    statement: Culdevco lists African Rose itself as its pollinator.
    applicability:
      conditions: Cultivar advisory; not proof that pollinator access never matters.
    evidence:
    - source_id: culdevco-rose
      relation: supports
      locator: Production Characteristics — Pollinator
  - id: thin
    kind: recommendation
    statement: Culdevco calls for fruit thinning in African Rose.
    applicability:
      conditions: No cultivar-specific timing, retained load or spacing supplied.
    evidence:
    - source_id: culdevco-rose
      relation: supports
      locator: General; Production Characteristics
  relations:
  - predicate: cultivar_of
    target: /crops/japanese-plum.md
---

# African Rose Japanese plum

<a id="origin"></a>
African Rose, selection PR00-01, is an ARC Infruitec-Nietvoorbij dessert plum.[^culdevco-rose]

<a id="chill"></a>
Culdevco lists African Rose at 200–400 Infruitec Chilling Units.[^culdevco-rose]

<a id="self"></a>
Culdevco lists African Rose itself as its pollinator.[^culdevco-rose]

<a id="thin"></a>
Culdevco calls for fruit thinning in African Rose.[^culdevco-rose]

Use the [Japanese plum hub](../crops/japanese-plum.md). Confirm the nursery's cultivar and rootstock and obtain local climate assessment in the same chilling model before purchase. Do not compare the range with chilling hours or chill portions without a documented model and local calculation. The source's evaluated rootstock does not establish a universal stock recommendation.

The [pollination evidence guide](../guides/african-rose-pollination-evidence.md) distinguishes self-compatibility from observed self-pollination. Generic [California thinning guidance](../procedures/thin-japanese-plums-california.md) remains a separate advisory; its spacing has not been validated here for African Rose.

For poor set, record bloom, frost, pollen access and root-zone conditions before assigning a cause. For crowding, obtain locally supported crop-load settings and follow remaining fruit and limb condition after intervention. Named planting, training, pot, winter and harvest-readiness procedures remain incomplete. No Southern Hemisphere calendar is exported worldwide. [Source review](../sources/japanese-plum-african-rose-research.md).


[^culdevco-rose]: [Culdevco — African Rose cultivar information](https://culdevco.co.za/plums-cultivar-info-african-rose/).

## Interpreting the climate requirement

Use the [chilling-model comparison guide](../guides/interpret-fruit-tree-chilling-models.md) before comparing this requirement with local weather totals. Model implementation and accumulation dates still need confirmation from the cultivar and climate-data providers.

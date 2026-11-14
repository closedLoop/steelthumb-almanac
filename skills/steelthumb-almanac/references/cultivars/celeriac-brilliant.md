---
type: Cultivar
title: Celeriac Brilliant
description: Named celeriac selection with a supplier maturity estimate.
status: draft
sources:
- id: johnny-brilliant-celeriac
  title: Johnny’s Selected Seeds — Brilliant Celeriac Seed, 245 (undated)
  resource: https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celeriac-celery-root/brilliant-celeriac-seed-245.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Johnny’s lists Brilliant celeriac as open-pollinated.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: Quick Facts — Hybrid Status
  - id: maturity
    kind: descriptive
    statement: Brilliant’s listed maturity is 100 days from transplanting.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: Quick Facts; DAYS TO MATURITY
    quantity:
      property: days_to_maturity
      unit: day
      value: 100
      basis: Supplier estimate from transplant date, not sowing.
  relations:
  - predicate: cultivar_of
    target: /crops/celeriac.md
---

# Celeriac Brilliant

<a id="selection"></a>
Johnny’s lists Brilliant celeriac as open-pollinated.[^johnny-brilliant-celeriac]

<a id="maturity"></a>
Brilliant’s listed maturity is 100 days from transplanting.[^johnny-brilliant-celeriac]

A selection of [celeriac](../crops/celeriac.md), researched through Johnny’s product 245. Retain seed form and lot; this reference does not assume pelleted and unpelleted seed are interchangeable in nursery equipment.

[Establishment](../procedures/sow-and-plant-celeriac.md) uses the product-page nursery directions with a disclosed UK field-layout transfer. [Care](../procedures/care-for-celeriac.md) and [harvest](../procedures/harvest-celeriac.md) provide the maintained actions. The generic growing directions are not unique genetic traits. The maturity estimate is a planning reference; inspect actual size and quality rather than harvesting by elapsed days alone.

Supplier pithiness/hollow-heart performance, comparative yield and storage ability were not independently reviewed. Named regional performance and protected/container layouts remain open. [Source notes](../sources/celeriac-research.md).


[^johnny-brilliant-celeriac]: [Johnny’s Selected Seeds — Brilliant Celeriac Seed, 245 (undated)](https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celeriac-celery-root/brilliant-celeriac-seed-245.html).

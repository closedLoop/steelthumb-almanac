---
type: Cultivar
title: Celery Tango
description: Named open-pollinated stalk celery with supplier seedling instructions and maturity basis.
status: draft
sources:
- id: johnny-tango
  title: Johnny’s Selected Seeds — Tango Organic Celery Seed, 647G (undated)
  resource: https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celery/tango-organic-celery-seed-647G.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Johnny’s lists Tango as open-pollinated Apium graveolens.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: Quick Facts — Latin Name and Hybrid Status
  - id: maturity
    kind: descriptive
    statement: Johnny’s lists 80 days to maturity from transplanting.
    applicability:
      conditions: Johnny’s Tango 647G product-page celery instructions; nursery-to-outdoor transplant
        route, not a trial or global climate guarantee.
    evidence:
    - source_id: johnny-tango
      relation: supports
      locator: Quick Facts; DAYS TO MATURITY
    quantity:
      property: days_to_maturity
      unit: day
      value: 80
      basis: Supplier estimate from transplant date, not seed sowing or a guaranteed date.
  relations:
  - predicate: cultivar_of
    target: /crops/celery.md
---

# Celery Tango

A named selection of [stalk celery](../crops/celery.md). Retain supplier, seed form and lot; this branch uses Johnny’s 647G page. General celery instructions printed on that product page are not unique genetic traits.

<a id="identity"></a>
Johnny’s lists Tango as open-pollinated Apium graveolens.[^johnny-tango]

<a id="maturity"></a>
Johnny’s lists 80 days to maturity from transplanting.[^johnny-tango]

| Decision | Guidance |
| --- | --- |
| Start seed | [Lead time](../procedures/raise-celery-seedlings.md#lead-time), [depth and density](../procedures/raise-celery-seedlings.md#sow) |
| Nursery | [Temperature and moisture](../procedures/raise-celery-seedlings.md#germinate), [post-emergence conditions](../procedures/raise-celery-seedlings.md#grow-on), [potting stage](../procedures/raise-celery-seedlings.md#pot-on) |
| Transition | [Harden without chilling](../procedures/raise-celery-seedlings.md#harden) |
| Layout | [Johnny’s field spacing](../procedures/raise-celery-seedlings.md#field-layout); separate from the UK block layout |
| Plant depth / care | [Container-level planting](../procedures/plant-celery.md#depth); [care](../procedures/care-for-celery.md) |
| Harvest | [Observable endpoints and actions](../procedures/harvest-celery.md); maturity estimate above is only a planning aid |

Heat/moisture-stress performance, winter suitability and yield have not been independently evaluated here. No superiority claim is adopted. Named local climate and container protocols remain open. [Inspected sources](../sources/celery-research.md).


[^johnny-tango]: [Johnny’s Selected Seeds — Tango Organic Celery Seed, 647G (undated)](https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celery/tango-organic-celery-seed-647G.html).

---
type: Cultivar
title: Bulb fennel Orazio F1
description: Named hybrid with explicit direct-sown maturity basis and a conditional coastal-winter example.
status: draft
sources:
- id: johnny-orazio-fennel
  title: Johnny’s Selected Seeds — Orazio F1 Fennel, product 3273.56
  resource: https://www.johnnyseeds.com/vegetables/fennel/orazio-f1-fennel-seed-3273.56.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Johnny’s lists Orazio as an F1 hybrid bulb fennel.
    applicability:
      conditions: Named Orazio product 3273.56.
    evidence:
    - source_id: johnny-orazio-fennel
      relation: supports
      locator: Title; Hybrid Status
  - id: maturity
    kind: descriptive
    statement: Orazio is listed at 50 days for baby harvest and 80 days for full size, measured from direct
      sowing.
    applicability:
      conditions: Supplier planning estimates for Orazio; not transplant intervals or guaranteed local
        performance.
    evidence:
    - source_id: johnny-orazio-fennel
      relation: supports
      locator: Quick Facts; DAYS TO MATURITY
    quantity:
      property: full_size_maturity
      unit: day
      value: 80
      basis: From direct sowing; baby estimate is 50 days.
  - id: coastal-window
    kind: descriptive
    statement: The supplier describes January transplanting for April harvest in mild-winter areas such
      as coastal California.
    applicability:
      conditions: Conditional Orazio seasonal example, not a frost guarantee or an Oakland site assessment.
    evidence:
    - source_id: johnny-orazio-fennel
      relation: supports
      locator: Product description
  relations:
  - predicate: cultivar_of
    target: /crops/bulb-fennel.md
---

# Bulb fennel Orazio F1

<a id="identity"></a>
Johnny’s lists Orazio as an F1 hybrid bulb fennel.[^johnny-orazio-fennel]

<a id="maturity"></a>
Orazio is listed at 50 days for baby harvest and 80 days for full size, measured from direct sowing.[^johnny-orazio-fennel]

<a id="coastal-window"></a>
The supplier describes January transplanting for April harvest in mild-winter areas such as coastal California.[^johnny-orazio-fennel]

A selection of [bulb fennel](../crops/bulb-fennel.md). Retain the seed lot and seed form; the cited product is distinct from the supplier’s separately offered pelleted version. The California example is a research starting point for Oakland and other coastal sites, not proof of suitability at a particular elevation, exposure or winter minimum. Confirm a local planting window before scheduling nursery work.

Use the [nursery procedure](../procedures/raise-bulb-fennel-transplants.md) for seedlings. The existing [UK direct-sown route](../procedures/sow-bulb-fennel.md) is a regional alternative, not an Orazio trial. Generic directions on the product page are not genetic traits unique to Orazio. Supplier yield-superiority claims were not independently investigated and are not adopted.

Continue the maintained [care](../procedures/care-for-bulb-fennel.md) and [harvest](../procedures/harvest-bulb-fennel.md) guidance with their stated regional transfers. No exact Orazio harvest diameter, container layout, local yield or protected/soilless performance has been verified. [Source notes](../sources/bulb-fennel-research.md).


[^johnny-orazio-fennel]: [Johnny’s Selected Seeds — Orazio F1 Fennel, product 3273.56](https://www.johnnyseeds.com/vegetables/fennel/orazio-f1-fennel-seed-3273.56.html).

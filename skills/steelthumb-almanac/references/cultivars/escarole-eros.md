---
type: Cultivar
title: Escarole Eros
description: Named compact escarole with a transplant-based supplier maturity estimate.
status: draft
sources:
- id: johnny-eros
  title: Johnny’s Selected Seeds — Eros Escarole, 2811G
  resource: https://www.johnnyseeds.com/vegetables/chicory/escarole/eros-organic-escarole-seed-2811G.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: type
    kind: descriptive
    statement: Johnny’s lists Eros as an open-pollinated escarole with a compact habit and dense heads.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-eros
      relation: supports
      locator: Title; Hybrid Status; product description
  - id: maturity
    kind: descriptive
    statement: Eros is listed at 45 days from transplanting.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-eros
      relation: supports
      locator: Quick Facts; Growing Information — DAYS TO MATURITY
    quantity:
      property: supplier_maturity
      unit: day
      value: 45
      basis: Full-head transplant-based supplier estimate.
  - id: direct-adjustment
    kind: descriptive
    statement: The Eros page adds 14–21 days for direct sowing.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-eros
      relation: supports
      locator: Growing Information — DAYS TO MATURITY
    quantity:
      property: direct_sown_maturity_adjustment
      unit: day
      min: 14
      max: 21
      basis: Supplier adjustment to its transplant-based estimate.
  relations:
  - predicate: cultivar_of
    target: /crops/endive.md
---

# Escarole Eros

<a id="type"></a>
Johnny’s lists Eros as an open-pollinated escarole with a compact habit and dense heads.[^johnny-eros]

<a id="maturity"></a>
Eros is listed at 45 days from transplanting.[^johnny-eros]

<a id="direct-adjustment"></a>
The Eros page adds 14–21 days for direct sowing.[^johnny-eros]

A broad-leaved selection within [Cichorium endivia](../crops/endive.md). Retain the seed form and lot. Compact habit does not determine an optimum pot depth or count, and an early supplier estimate does not prove winter hardiness at the reader’s site. “Earliest” and comparative leaf-colour marketing are not treated as independently established rankings.

Use the [UK direct-sown route](../procedures/sow-endive.md) only with its disclosed regional transfer, or obtain a complete local transplant route. The product-specific maturity basis is explicit here; do not use the generic Quick Facts tooltip to relabel it as sowing-based. Continue maintained [care](../procedures/care-for-endive.md), [optional blanching](../procedures/blanch-endive.md) and [harvest](../procedures/harvest-endive.md), inspecting actual head formation and quality instead of relying on elapsed days alone.

Local seasonal trials, transplant depth/row layout, container and greenhouse/soilless performance remain open. No yield or disease-resistance assurance is supplied. [Source notes](../sources/endive-research.md).


[^johnny-eros]: [Johnny’s Selected Seeds — Eros Escarole, 2811G](https://www.johnnyseeds.com/vegetables/chicory/escarole/eros-organic-escarole-seed-2811G.html).

Generic [flat-sown nursery guidance](../procedures/raise-endive-transplants.md) is now available. Retain the cultivar packet’s instructions where they differ; field planting depth and layout remain open for this seed-raised route.

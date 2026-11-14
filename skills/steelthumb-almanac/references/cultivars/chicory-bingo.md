---
type: Cultivar
title: Forcing chicory Bingo
description: Named supplier selection with root maturity separated from chicon harvest.
status: draft
sources:
- id: johnny-bingo
  title: Johnny’s Selected Seeds — Bingo Belgian Endive, 4899.56
  resource: https://www.johnnyseeds.com/vegetables/chicory/belgian-endive-witloof/bingo-endive-seed-4899.56.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Johnny’s lists Bingo as an open-pollinated Belgian endive of Cichorium intybus.
    applicability:
      conditions: Johnny’s Bingo product 4899.56; supplier description for forcing chicory, not independent
        cultivar performance.
    evidence:
    - source_id: johnny-bingo
      relation: supports
      locator: Quick Facts — Latin Name and Hybrid Status; product description
  - id: root-maturity
    kind: recommendation
    statement: Bingo is listed at 115 days from sowing to root harvest, before storage and forcing.
    applicability:
      conditions: Johnny’s Bingo product 4899.56; supplier description for forcing chicory, not independent
        cultivar performance.
    evidence:
    - source_id: johnny-bingo
      relation: supports
      locator: Quick Facts — Days To Maturity, 115 root harvest; Growing Information — PLANTING
    quantity:
      property: root_maturity_interval
      unit: day
      value: 115
      basis: Seed-to-root harvest estimate; excludes storage and chicon forcing.
  - id: forcing-season
    kind: descriptive
    statement: The supplier describes an early-to-intermediate forcing season, after October/November
      root harvest through March.
    applicability:
      conditions: Johnny’s Bingo product 4899.56; supplier description for forcing chicory, not independent
        cultivar performance.
    evidence:
    - source_id: johnny-bingo
      relation: supports
      locator: Product description, final paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/chicory-forcing.md
---

# Forcing chicory Bingo

<a id="identity"></a>
Johnny’s lists Bingo as an open-pollinated Belgian endive of Cichorium intybus.[^johnny-bingo]

<a id="root-maturity"></a>
Bingo is listed at 115 days from sowing to root harvest, before storage and forcing.[^johnny-bingo]

<a id="forcing-season"></a>
The supplier describes an early-to-intermediate forcing season, after October/November root harvest through March.[^johnny-bingo]

The product description’s “shortly after” harvest is not a quantified chilling duration. Its generic Growing Information gives the [supplier storage interval](../sources/chicory-forcing-research.md#supplier-cold); obtain cultivar/lot clarification before scheduling earlier forcing. No disease resistance, comparative superiority over Totem, stock availability or yield guarantee is adopted.

[Crop hub](../crops/chicory-forcing.md) · [Root growing](../procedures/grow-forcing-chicory-roots.md) · [Supplier root storage](../procedures/store-chicory-roots.md) · [Home forcing](../procedures/force-chicory-chicons.md). The UK growing and home forcing routes retain their regional/source scope; using them for Bingo is a disclosed transfer, not a named trial.

The [Pennsylvania report](../guides/chicory-forcing-pennsylvania-evidence.md) did not test Bingo. Its open-pollinated entry’s marketability failure does not establish Bingo performance. Local planting season, root-size response, storage length and water-forcing performance need cultivar-specific evidence.


[^johnny-bingo]: [Johnny’s Selected Seeds — Bingo Belgian Endive, 4899.56](https://www.johnnyseeds.com/vegetables/chicory/belgian-endive-witloof/bingo-endive-seed-4899.56.html).

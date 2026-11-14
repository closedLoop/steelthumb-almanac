---
type: Cultivar
title: Quarantina cima di rapa — Ingegnoli
description: Named supplier stock with retained calendar and unresolved cutting branches.
status: draft
sources:
- id: ingegnoli-quarantina
  title: Fratelli Ingegnoli — Cima di rapa Quarantina, product 1089
  resource: https://www.ingegnoli.it/ita/sementi/sementi-da-orto/cime-di-rapa/cima-di-rapa-quarantina.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Ingegnoli offers the named cima di rapa selection Quarantina as product 1089.
    applicability:
      conditions: Ingegnoli product 1089, Italian supplier directions; no finer climatic subregion supplied.
    evidence:
    - source_id: ingegnoli-quarantina
      relation: supports
      locator: Title
  - id: sow
    kind: recommendation
    statement: Its instructions specify sowing in place July–October, with 25–30 cm between rows and 15–20
      cm between plants.
    applicability:
      conditions: Ingegnoli product 1089, Italian supplier directions; no finer climatic subregion supplied.
    evidence:
    - source_id: ingegnoli-quarantina
      relation: supports
      locator: Semina and Distanza
    quantity:
      property: plant_spacing
      unit: cm
      min: 15
      max: 20
      basis: Named supplier layout; rows 25–30 cm.
  - id: cuts
    kind: descriptive
    statement: The product description cuts plants at the base before flowering finishes; its advice section
      instead cuts leaves a few centimetres above the root when buds first appear, for regrowth.
    applicability:
      conditions: Ingegnoli product 1089, Italian supplier directions; no finer climatic subregion supplied.
    evidence:
    - source_id: ingegnoli-quarantina
      relation: supports
      locator: Product description; Consigli
  relations:
  - predicate: cultivar_of
    target: /crops/broccoli-raab.md
---

# Quarantina cima di rapa — Ingegnoli

<a id="selection"></a>
Ingegnoli offers the named cima di rapa selection Quarantina as product 1089.[^ingegnoli-quarantina]

<a id="sow"></a>
Its instructions specify sowing in place July–October, with 25–30 cm between rows and 15–20 cm between plants.[^ingegnoli-quarantina]

<a id="cuts"></a>
The product description cuts plants at the base before flowering finishes; its advice section instead cuts leaves a few centimetres above the root when buds first appear, for regrowth.[^ingegnoli-quarantina]

A selection of [broccoli raab](../crops/broccoli-raab.md). Supplier attribution limits this record: no equivalence of all stocks sold as Quarantina is established.

## Before growing

The two cutting descriptions are retained as source descriptions, not combined into an executable repeat-cut prescription. Obtain clarification of the intended edible part, cutting height and retained regrowth points. The cultivar name is not a guaranteed maturity clock. Seed depth, local nutrient/water plan and regional suitability also need packet or local guidance.

Compare the [regional route](../guides/raab-italian-seasonal-routes.md), keeping its calendar separate. The [general harvest page](../procedures/harvest-broccoli-raab.md) is a different source branch and does not resolve this supplier ambiguity. [Sources](../sources/broccoli-raab-research.md#italy).


[^ingegnoli-quarantina]: [Fratelli Ingegnoli — Cima di rapa Quarantina, product 1089](https://www.ingegnoli.it/ita/sementi/sementi-da-orto/cime-di-rapa/cima-di-rapa-quarantina.html).

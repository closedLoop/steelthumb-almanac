---
type: Cultivar
title: Sessantina cima di rapa — Franchi
description: Named supplier selection with a separately scoped sowing calendar.
status: draft
sources:
- id: franchi-sessantina
  title: Franchi Sementi — Cima di rapa Sessantina, VXO 41/4
  resource: https://franchisementi.it/prodotto/cima-di-rapa-sessantina-a-foglia-riccia-_-vxo_41-4/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Franchi identifies VXO 41/4 as Sessantina cima di rapa, a mid-early selection.
    applicability:
      conditions: Franchi product VXO 41/4; supplier page calendar without a specified climatic subregion.
    evidence:
    - source_id: franchi-sessantina
      relation: supports
      locator: Product title, code and Italiano description
  - id: season
    kind: recommendation
    statement: The product page lists May–August as its indicated sowing period.
    applicability:
      conditions: Franchi product VXO 41/4; supplier page calendar without a specified climatic subregion.
    evidence:
    - source_id: franchi-sessantina
      relation: supports
      locator: Periodo semina indicato
  relations:
  - predicate: cultivar_of
    target: /crops/broccoli-raab.md
---

# Sessantina cima di rapa — Franchi

<a id="selection"></a>
Franchi identifies VXO 41/4 as Sessantina cima di rapa, a mid-early selection.[^franchi-sessantina]

<a id="season"></a>
The product page lists May–August as its indicated sowing period.[^franchi-sessantina]

A selection of [broccoli raab](../crops/broccoli-raab.md). This supplier-specific record does not establish that every stock called Sessantina is identical. Nor does it assign a universal climate to the listed months.

The English description gives a days-to-harvest figure without an explicit starting event; this collection does not turn the name or figure into a sowing-to-harvest guarantee. Obtain depth, layout, local fertility and physical harvest directions before treating this as a complete packet route. [Italian route comparison](../guides/raab-italian-seasonal-routes.md) and [source limits](../sources/broccoli-raab-research.md#italy).


[^franchi-sessantina]: [Franchi Sementi — Cima di rapa Sessantina, VXO 41/4](https://franchisementi.it/prodotto/cima-di-rapa-sessantina-a-foglia-riccia-_-vxo_41-4/).

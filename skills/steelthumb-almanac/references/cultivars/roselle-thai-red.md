---
type: Cultivar
title: Roselle Thai Red
description: Named roselle selection with supplier-scoped seasonal and nursery evidence.
status: draft
sources:
- id: sese-roselle-culture
  title: Roselle Culture — Southern Exposure Seed Exchange
  resource: https://www.southernexposure.com/growing-guides/roselle-culture.pdf
- id: hawaii-thai-red
  title: Thai Red Roselle — Hawai‘i Seed Growers Network, Molokai-grown seed
  resource: https://www.hawaiiseedgrowersnetwork.com/product-page/roselle-thai-red
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: virginia-flowering
    kind: descriptive
    statement: Southern Exposure reports Thai Red beginning to flower from late July to mid-August on
      its Central Virginia farm.
    applicability:
      conditions: Southern Exposure Central Virginia supplier guidance, including its Thai Red selection;
        not a controlled cultivar comparison.
    evidence:
    - source_id: sese-roselle-culture
      relation: supports
      locator: PDF p. 1, Central Virginia paragraph
  - id: hawaii-flowering
    kind: descriptive
    statement: The Hawai‘i supplier describes its Thai Red as apparently insensitive to day length and
      flowering year-round locally.
    applicability:
      conditions: Hawai‘i Seed Growers Network Thai Red, seed grown in Molokai; supplier instructions.
    evidence:
    - source_id: hawaii-thai-red
      relation: supports
      locator: Product description
  relations:
  - predicate: cultivar_of
    target: /crops/roselle.md
---

# Roselle Thai Red

<a id="virginia-flowering"></a>
Southern Exposure reports Thai Red beginning to flower from late July to mid-August on its Central Virginia farm.[^sese-roselle-culture]

<a id="hawaii-flowering"></a>
The Hawai‘i supplier describes its Thai Red as apparently insensitive to day length and flowering year-round locally.[^hawaii-thai-red]

Both suppliers use the name Thai Red for [Hibiscus sabdariffa](../crops/roselle.md); this does not establish genetic identity of their seed lots. Retain supplier, lot, season and actual flowering date. “Apparently” remains part of the Hawai‘i assertion; no controlled photoperiod experiment was inspected.

[Plant](../procedures/plant-roselle.md) · [Care](../procedures/care-for-roselle.md) · [Harvest](../procedures/harvest-roselle.md) · [Regional comparisons](../guides/roselle-regional-evidence.md) · [Sources](../sources/roselle-research.md).

The linked nursery and field settings belong to their individual sources. Combining a Hawai‘i nursery depth with Virginia field management is a disclosed adaptation, not a tested end-to-end seed-lot protocol. No universal days-to-maturity, cold tolerance or yield is assigned. Resolve local calyx maturity before promoting this selection for Ontario, Sweden or another short-season location.


[^sese-roselle-culture]: [Roselle Culture — Southern Exposure Seed Exchange](https://www.southernexposure.com/growing-guides/roselle-culture.pdf).
[^hawaii-thai-red]: [Thai Red Roselle — Hawai‘i Seed Growers Network, Molokai-grown seed](https://www.hawaiiseedgrowersnetwork.com/product-page/roselle-thai-red).

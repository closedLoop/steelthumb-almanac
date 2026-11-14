---
type: Cultivar
title: Jade Gem lettuce
description: Named supplier selection for small whole-head harvest, with unresolved container layout.
status: draft
sources:
- id: renee-jade-gem
  title: Renee's Garden — Heirloom Container Lettuce, Jade Gem Organic, SKU 3037
  resource: https://www.reneesgarden.com/collections/lettuces/products/lettuce-container-organic-jade-gem
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Renee’s Garden sells Jade Gem as a compact heirloom lettuce with mini-romaine-like rosettes.
    applicability:
      conditions: Renee's Garden Jade Gem seed, supplier outdoor growing instructions; no assumed equivalence
        with Little Gem or other seed lots.
    evidence:
    - source_id: renee-jade-gem
      relation: supports
      locator: Product description
  relations:
  - predicate: cultivar_of
    target: /crops/head-lettuce.md
---

# Jade Gem lettuce

<a id="identity"></a>
Renee’s Garden sells Jade Gem as a compact heirloom lettuce with mini-romaine-like rosettes.[^renee-jade-gem]

A selection within [head lettuce](../crops/head-lettuce.md). Keep supplier, cultivar and lot details with the planting record. Similar appearance does not establish identity with Little Gem.

| Decision | Reference |
| --- | --- |
| Start / spacing | [Supplier outdoor sowing route](../procedures/grow-jade-gem-lettuce.md#sow) |
| Moisture / heat | [Care](../procedures/grow-jade-gem-lettuce.md#water) |
| Feed | [Product-label input and supplier interval](../procedures/grow-jade-gem-lettuce.md#feed) |
| Harvest / bolting | [Whole-head cue](../procedures/grow-jade-gem-lettuce.md#ready) |
| Containers | [Unresolved count-versus-spacing relationship](../sources/head-lettuce-research.md#jade-layout) |

No quantitative yield, disease resistance, guaranteed maturity date or head-specific soilless performance is established. The cultivar is a named option, not an independently ranked recommendation.


[^renee-jade-gem]: [Renee's Garden — Heirloom Container Lettuce, Jade Gem Organic, SKU 3037](https://www.reneesgarden.com/collections/lettuces/products/lettuce-container-organic-jade-gem).

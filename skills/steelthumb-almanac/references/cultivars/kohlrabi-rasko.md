---
type: Cultivar
title: Kohlrabi Rasko
description: Named supplier selection with separate outdoor and greenhouse layouts.
status: draft
sources:
- id: bingenheimer-rasko
  title: Bingenheimer Saatgut — Kohlrabi Rasko, G229 (undated)
  resource: https://www.bingenheimersaatgut.de/de/bio-saatgut/gemuese/kohl/kohlrabi/rasko-g229
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Bingenheimer identifies Rasko as a medium-early kohlrabi for outdoor and early protected
      cultivation.
    applicability:
      conditions: Bingenheimer Rasko product and its general kohlrabi instructions in German; not independent
        trial results or year-round outdoor suitability everywhere.
    evidence:
    - source_id: bingenheimer-rasko
      relation: supports
      locator: Product description, SKU G229
  - id: germination
    kind: descriptive
    statement: The product page specifies 18–20°C for germination.
    applicability:
      conditions: Bingenheimer Rasko product and its general kohlrabi instructions in German; not independent
        trial results or year-round outdoor suitability everywhere.
    evidence:
    - source_id: bingenheimer-rasko
      relation: supports
      locator: Anbauhinweise für Kohlrabi
    quantity:
      property: germination_temperature
      unit: degC
      min: 18
      max: 20
      basis: Seedling production; measurement position unspecified.
  - id: seed-depth
    kind: descriptive
    statement: The product page gives approximately 1 cm sowing depth.
    applicability:
      conditions: Bingenheimer Rasko product and its general kohlrabi instructions in German; not independent
        trial results or year-round outdoor suitability everywhere.
    evidence:
    - source_id: bingenheimer-rasko
      relation: supports
      locator: Anbauhinweise für Kohlrabi
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Approximate seed depth.
  - id: field-spacing
    kind: descriptive
    statement: Its outdoor layout is approximately 30 × 30 cm.
    applicability:
      conditions: Bingenheimer Rasko product and its general kohlrabi instructions in German; not independent
        trial results or year-round outdoor suitability everywhere.
    evidence:
    - source_id: bingenheimer-rasko
      relation: supports
      locator: Anbauhinweise für Kohlrabi
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: Same stated distance between rows; approximate layout.
  - id: glass-spacing
    kind: descriptive
    statement: Its greenhouse layout is approximately 25 × 25 cm.
    applicability:
      conditions: Bingenheimer Rasko product and its general kohlrabi instructions in German; not independent
        trial results or year-round outdoor suitability everywhere.
    evidence:
    - source_id: bingenheimer-rasko
      relation: supports
      locator: Anbauhinweise für Kohlrabi
    quantity:
      property: plant_spacing
      unit: cm
      value: 25
      basis: Same stated distance between rows; greenhouse, not container geometry.
  - id: post-germination
    kind: descriptive
    statement: After germination, the supplier advises cooler conditions but not below 12°C during seedling
      raising.
    applicability:
      conditions: Bingenheimer Rasko product and its general kohlrabi instructions in German; not independent
        trial results or year-round outdoor suitability everywhere.
    evidence:
    - source_id: bingenheimer-rasko
      relation: supports
      locator: Gewusst wie!
    quantity:
      property: minimum_seedling_temperature
      unit: degC
      value: 12
      basis: Post-germination raising; not a frost-tolerance rating.
  relations:
  - predicate: cultivar_of
    target: /crops/kohlrabi.md
---

# Kohlrabi Rasko

A named selection of [kohlrabi](../crops/kohlrabi.md). Retain the supplier packet and lot. The following are supplier descriptions and instructions, not comparative performance findings. Settings under the product page’s general kohlrabi heading are reported as product-page guidance, not unique genetic traits.

<a id="selection"></a>
Bingenheimer identifies Rasko as a medium-early kohlrabi for outdoor and early protected cultivation.[^bingenheimer-rasko]

<a id="germination"></a>
The product page specifies 18–20°C for germination.[^bingenheimer-rasko]

<a id="seed-depth"></a>
The product page gives approximately 1 cm sowing depth.[^bingenheimer-rasko]

<a id="field-spacing"></a>
Its outdoor layout is approximately 30 × 30 cm.[^bingenheimer-rasko]

<a id="glass-spacing"></a>
Its greenhouse layout is approximately 25 × 25 cm.[^bingenheimer-rasko]

<a id="post-germination"></a>
After germination, the supplier advises cooler conditions but not below 12°C during seedling raising.[^bingenheimer-rasko]

| Decision | Source-owned setting |
| --- | --- |
| Seed | [Approximate depth](#seed-depth), [germination temperature](#germination) |
| Seedlings | [Post-germination lower limit](#post-germination); [raising and transplanting](../procedures/transplant-kohlrabi-german.md) |
| Outdoor layout | [30 × 30 cm](#field-spacing); this differs from the generic UK direct-sown route |
| Protected layout | [25 × 25 cm](#glass-spacing); ventilation, irrigation, fertility and seasonal control remain unfinished |
| Care and harvest | [Maintained care](../procedures/care-for-kohlrabi.md); [ordinary-size harvest reference](../procedures/harvest-kohlrabi.md), with cultivar endpoint still to confirm |

The source’s outdoor marketing language is not a promise of winter harvest in every climate. No calendar was decoded from the page’s graphic. Obtain the current packet’s local sowing/planting window and harvest cue before scheduling a crop. A greenhouse spacing alone does not establish hydroponic, aquaponic or aeroponic compatibility. See [inspection notes](../sources/kohlrabi-research.md).


[^bingenheimer-rasko]: [Bingenheimer Saatgut — Kohlrabi Rasko, G229 (undated)](https://www.bingenheimersaatgut.de/de/bio-saatgut/gemuese/kohl/kohlrabi/rasko-g229).

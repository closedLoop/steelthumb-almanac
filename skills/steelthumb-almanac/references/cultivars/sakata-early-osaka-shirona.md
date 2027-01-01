---
type: Cultivar
title: Sakata early Osaka shirona
description: Supplier-specific seed temperature and spacing for the early named selection.
status: draft
sources:
- id: sakata-early-shirona
  title: Sakata — ツケナ 早生大阪しろな
  resource: https://sakata-netshop.com/shop/g/g11100098/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-temperature
    kind: descriptive
    statement: Sakata lists a germination soil temperature of 20–30 °C for its early
      Osaka shirona.
    applicability:
      conditions: Supplier product; soil temperature, not air temperature or a germination-time
        guarantee.
    evidence:
    - source_id: sakata-early-shirona
      relation: supports
      locator: 商品詳細 / 発芽地温
  - id: spacing
    kind: descriptive
    statement: Sakata lists plant spacing of 5 cm for its early Osaka shirona.
    applicability:
      conditions: Supplier product; row spacing and container dimensions not specified.
    evidence:
    - source_id: sakata-early-shirona
      relation: supports
      locator: 商品詳細 / 株間
  relations:
  - predicate: cultivar_of
    target: /crops/osaka-shirona.md
---

# Sakata early Osaka shirona

This is the supplier's **早生大阪しろな** within the [Osaka shirona crop](../crops/osaka-shirona.md). Keep the product and seed-lot label; a shared crop name does not make other suppliers' early or late selections equivalent.

<a id="seed-temperature"></a>
Sakata gives **20–30 °C soil temperature** for germination.[^sakata-early-shirona] Do not turn this into an air-temperature setting, a universal optimum or a promised emergence interval.

<a id="spacing"></a>
Its listed plant spacing is **5 cm**.[^sakata-early-shirona] Row layout, sowing depth, medium, watering, feeding and container dimensions still need the packet or supplier's complete instructions. Plant spacing alone cannot establish plants per square metre.

For uneven emergence, use the [evidence review](../guides/osaka-shirona-emergence.md) to separate temperature, seed-lot and covering questions. The crop's [thinning and harvest task](../procedures/thin-harvest-osaka-shirona.md) is general home-garden guidance, not a performance trial of this product. No yield, resistance advantage or global season is claimed. The [autumn soil method](../procedures/sow-osaka-shirona-autumn.md) is Hattori guidance, not Sakata product testing; confirm compatibility with the packet before adopting it. Current availability must be checked separately.

[^sakata-early-shirona]: [Sakata — ツケナ 早生大阪しろな](https://sakata-netshop.com/shop/g/g11100098/).

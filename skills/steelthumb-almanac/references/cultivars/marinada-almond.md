---
type: Cultivar
title: Marinada almond
description: IRTA almond selection with cultivar-specific flowering and fertility guidance.
status: draft
sources:
- id: irta2009
  title: Vargas, Romero, Clavé, Alegre and Miarnau — Variedades de almendro IRTA; manuscript June 2009
  resource: https://repositori.irta.cat/bitstream/handle/20.500.12327/4267/Vargas_2009.pdf?isAllowed=y&sequence=1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fertility
    kind: descriptive
    statement: IRTA identifies Marinada as self-compatible and self-fertile.
    applicability:
      conditions: Named cultivar; breeder report, not a guarantee of local fruit set.
    evidence:
    - source_id: irta2009
      relation: supports
      locator: Printed pages 3–4, pollination prose and Table 3
  - id: flowering
    kind: descriptive
    statement: At Mas de Bover, IRTA classifies Marinada as very late-flowering.
    applicability:
      conditions: Relative flowering category in the reported Catalan context; no universal calendar.
    evidence:
    - source_id: irta2009
      relation: supports
      locator: Printed page 3, flowering paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/almond.md
---

# Marinada almond

<a id="fertility"></a>
IRTA identifies Marinada as self-compatible and self-fertile.[^irta2009]

<a id="flowering"></a>
At Mas de Bover, IRTA classifies Marinada as very late-flowering.[^irta2009]

Retain the exact nursery cultivar and rootstock label. Resolve local winter/chilling conditions, bloom weather, soil, water supply, mature layout and training before ordering. The relative flowering category does not establish frost immunity or production in a different climate.

Use the [IRTA pollination guide](../guides/irta-almond-pollination.md) to select pollen arrangements and interpret the conflicting overview. The [almond crop hub](../crops/almond.md) links separately scoped planting, harvest and postharvest tasks; it does not establish this cultivar's performance in California or Utah. The [Spanish rootstock trial](../guides/almond-rootstock-trial-spain.md) adds scion-specific evidence. No pot dimensions, numeric chilling requirement, yield promise or propagation rights are inferred. [Source inspection](../sources/irta-almond-research.md).


[^irta2009]: [Vargas, Romero, Clavé, Alegre and Miarnau — Variedades de almendro IRTA; manuscript June 2009](https://repositori.irta.cat/bitstream/handle/20.500.12327/4267/Vargas_2009.pdf?isAllowed=y&sequence=1).

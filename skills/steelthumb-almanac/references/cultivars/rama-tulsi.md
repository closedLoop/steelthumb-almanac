---
type: Cultivar
title: Rama Tulsi — supplier-scoped selection
description: Rama planting material and distinctions from other tulsi labels.
status: draft
sources:
- id: sms-rama
  title: Strictly Medicinal Seeds — Rama Tulsi, SEEDTULSRA
  resource: https://strictlymedicinalseeds.com/product/tulsi-rama-holy-basil-ocimum-sanctum-packet-of-50-seeds-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rama-lot
    kind: descriptive
    statement: Strictly Medicinal Seeds sells its Rama Tulsi as Ocimum tenuiflorum with green leaves and
      purple stems.
    applicability:
      conditions: Named supplier selection; color alone is not species authentication.
    evidence:
    - source_id: sms-rama
      relation: supports
      locator: Product title and description
  relations:
  - predicate: cultivar_of
    target: /crops/holy-basil.md
---

# Rama Tulsi — supplier-scoped selection

<a id="rama-lot"></a>
Strictly Medicinal Seeds sells its Rama Tulsi as Ocimum tenuiflorum with green leaves and purple stems.[^sms-rama]

This selection belongs to [holy basil](../crops/holy-basil.md). Cultivar is the Almanac navigation convention for this named selection, not proof of a registered uniform cultivar. Do not equate every Rama-labeled packet or every green tulsi with this supplier lot.

Use the [named planting route](../procedures/establish-rama-tulsi.md) and [leaf harvest](../procedures/harvest-holy-basil-leaves.md). The supplier's individual Rama page and its mixed tulsi seed-set page disagree on spacing; this route selects the individual page and records the difference. The site's chemistry comparison of Amrita and Rama is not adopted as proof that all plants sold under those names are identical.

Lot-specific temperature, feeding, pot geometry, cold tolerance and a defined first-harvest measurement remain open. [Source review](../sources/holy-basil-research.md).


[^sms-rama]: [Strictly Medicinal Seeds — Rama Tulsi, SEEDTULSRA](https://strictlymedicinalseeds.com/product/tulsi-rama-holy-basil-ocimum-sanctum-packet-of-50-seeds-organic/).

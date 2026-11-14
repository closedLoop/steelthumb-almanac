---
type: Procedure
title: Pick holy-basil leaves and plan repeated cuts
description: Separate light picking, Rama cutback and another supplier’s full-cut method.
status: draft
sources:
- id: johnny-holy
  title: Johnny’s — Holy Basil, 898.11
  resource: https://www.johnnyseeds.com/herbs/basil/holy-basil/holy-basil-seed-898.11.html
- id: sms-rama
  title: Strictly Medicinal Seeds — Rama Tulsi, SEEDTULSRA
  resource: https://strictlymedicinalseeds.com/product/tulsi-rama-holy-basil-ocimum-sanctum-packet-of-50-seeds-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: Johnny’s holy-basil instructions begin light harvesting after establishment and advise
      gentle handling in cool morning conditions.
    applicability:
      conditions: Product 898.11; applying the general leaf-picking approach to Rama is an editorial transfer.
    evidence:
    - source_id: johnny-holy
      relation: supports
      locator: Growing Information — Harvest
  - id: rama-cut
    kind: recommendation
    statement: For repeated Rama cutback, Richo Cech advises cutting only one-third of the way down.
    applicability:
      conditions: Strictly Medicinal Seeds Rama Tulsi SEEDTULSRA; supplier-specific directions, not all
        tulsi lots. Supplier advice rather than a replicated cut-height trial.
    evidence:
    - source_id: sms-rama
      relation: supports
      locator: Supplier reply to George Heston, June 26, 2021
  - id: other-lot-cut
    kind: recommendation
    statement: Johnny’s specifies a preflowering full cut leaving 4–6 inches above ground for its holy-basil
      product.
    applicability:
      conditions: Product 898.11; alternative to Rama proportional cutback, not a combined rule.
    evidence:
    - source_id: johnny-holy
      relation: supports
      locator: Growing Information — Harvest
    quantity:
      property: retained_stem_height
      unit: in
      min: 4
      max: 6
      basis: Full harvest of product 898.11 before flowering.
  relations:
  - predicate: applies_to
    target: /crops/holy-basil.md
  - predicate: applies_to
    target: /cultivars/rama-tulsi.md
---

# Pick holy-basil leaves and plan repeated cuts

<a id="start"></a>
Johnny’s holy-basil instructions begin light harvesting after establishment and advise gentle handling in cool morning conditions.[^johnny-holy]

<a id="rama-cut"></a>
For repeated Rama cutback, Richo Cech advises cutting only one-third of the way down.[^sms-rama]

<a id="other-lot-cut"></a>
Johnny’s specifies a preflowering full cut leaving 4–6 inches above ground for its holy-basil product.[^johnny-holy]

Editorial physical method for [Rama](../cultivars/rama-tulsi.md): once the plant is established and producing new leaves, snip a small leafy shoot portion with clean scissors, retaining foliage. For a larger cut, follow the proportional Rama advice rather than imposing another lot's fixed stubble height. Record the cut position, remaining leaves and later regrowth. No promised recovery interval or yield is established.

TNAU's full-bloom herbage collection addresses an aromatic/oil-production context. It is not adopted as the optimum stage for fresh culinary leaves. If the goal changes to oil, seed or dried herb, obtain a procedure for that endpoint.

Inspect leaves and stems before collection. Unexpected rolling or decline belongs in the [care investigation](establish-rama-tulsi.md). Keep identity labels through handling; culinary use does not establish medicinal dosing. Measured drying, storage life and specific culinary preparations remain separate research tasks. [Holy-basil hub](../crops/holy-basil.md) · [Source notes](../sources/holy-basil-research.md).


[^johnny-holy]: [Johnny’s — Holy Basil, 898.11](https://www.johnnyseeds.com/herbs/basil/holy-basil/holy-basil-seed-898.11.html).
[^sms-rama]: [Strictly Medicinal Seeds — Rama Tulsi, SEEDTULSRA](https://strictlymedicinalseeds.com/product/tulsi-rama-holy-basil-ocimum-sanctum-packet-of-50-seeds-organic/).

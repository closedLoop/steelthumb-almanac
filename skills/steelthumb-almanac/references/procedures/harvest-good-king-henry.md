---
type: Procedure
title: Pick Good King Henry leaves and young shoots
description: Selective picking with first-year restraint and explicit recovery uncertainty.
status: draft
sources:
- id: rhs-gkh
  title: RHS — Blitum bonus-henricus
  resource: https://www.rhs.org.uk/plants/525046/blitum-bonus-henricus/details
- id: hampshire-gkh
  title: Hampshire Seed Company — Good King Henry
  resource: https://www.thehampshireseedco.com/product-page/good-king-henry
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: light
    kind: recommendation
    statement: Pick only lightly in the first year after planting.
    applicability:
      conditions: RHS UK guidance for established identity; light has no specified numerical fraction.
    evidence:
    - source_id: rhs-gkh
      relation: supports
      locator: Pruning
  - id: young
    kind: recommendation
    statement: Select young leaves in spring and early summer, and cut tender shoots at 10–15 cm tall.
    applicability:
      conditions: Hampshire supplier UK guidance; leaf and shoot uses, with local season transfer unresolved.
    evidence:
    - source_id: hampshire-gkh
      relation: supports
      locator: HARVESTING
    quantity:
      property: shoot_harvest_height
      unit: cm
      min: 10
      max: 15
      basis: Tender shoot height, not a cut-stump height or leaf length.
  relations:
  - predicate: applies_to
    target: /crops/good-king-henry.md
---

# Pick Good King Henry leaves and young shoots

## Prerequisites

Start with correctly labeled [Good King Henry](../crops/good-king-henry.md) and known planting history. Have clean snips and a container. Weak, newly disturbed or drought-stressed plants need recovery before picking; this is an editorial stop condition, not a quantified harvest trial.

<a id="light"></a>
Pick only lightly in the first year after planting.[^rhs-gkh]

<a id="young"></a>
Select young leaves in spring and early summer, and cut tender shoots at 10–15 cm tall.[^hampshire-gkh]

Editorial handling: detach selected young leaves individually without uprooting the plant; snip selected tender shoots while avoiding the crown and leaving unharvested growth. The supplier gives shoot readiness but no exact cut height or removal fraction. Do not interpret the stated height as an instruction to scalp the whole plant.

Keep records of leaves versus shoots removed. Stop when vigor declines, allow foliage to regrow and observe its condition before further picking. First-year restraint does not guarantee a full crop in the second year: [Nordic reports](../guides/good-king-henry-growing.md#establishment) describe a longer establishment period in some contexts. No sustainable repeated-cut interval has been established.

For yellowing, check moisture and recent removal before diagnosing a deficiency; for spots or persistent decline seek local diagnosis. Do not turn reported possible rust into a confirmed diagnosis. Culinary preparation, raw-use limits, storage and seed-food processing need separate evidence; this task ends with picking. [Sources](../sources/good-king-henry-research.md).


[^rhs-gkh]: [RHS — Blitum bonus-henricus](https://www.rhs.org.uk/plants/525046/blitum-bonus-henricus/details).
[^hampshire-gkh]: [Hampshire Seed Company — Good King Henry](https://www.thehampshireseedco.com/product-page/good-king-henry).

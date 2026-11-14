---
type: Cultivar
title: Mâche Vit
description: Named rosette selection with a supplier sowing-based maturity estimate.
status: draft
sources:
- id: johnny-vit
  title: Johnny’s Selected Seeds — Vit, 419.11
  resource: https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: form
    kind: descriptive
    statement: Johnny’s describes Vit as open-pollinated, with long oval glossy green leaves forming tight
      rosettes.
    applicability:
      conditions: Vit 419.11 supplier cultivar description.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: Quick Facts — Hybrid Status; product description
  - id: maturity
    kind: recommendation
    statement: Vit is listed at 50 days from sowing.
    applicability:
      conditions: Vit supplier planning estimate for the direct-sown crop.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: Quick Facts — Days To Maturity; DIRECT SEEDING
    quantity:
      property: maturity_interval
      unit: day
      value: 50
      basis: From sowing; use actual harvest stage rather than a guaranteed deadline.
  relations:
  - predicate: cultivar_of
    target: /crops/mache.md
---

# Mâche Vit

<a id="form"></a>
Johnny’s describes Vit as open-pollinated, with long oval glossy green leaves forming tight rosettes.[^johnny-vit]

<a id="maturity"></a>
Vit is listed at 50 days from sowing.[^johnny-vit]

[Crop hub](../crops/mache.md) · [Sowing alternatives](../procedures/sow-mache.md) · [Whole-rosette harvest](../procedures/harvest-mache.md#whole). The WCS density and depth are an explicitly disclosed supplier transfer; Vit’s own layout remains separate. Mildew-resistance marketing is not adopted as a quantified or independently tested claim. Local seasonal trials, container dimensions and protected/soilless performance remain open.


[^johnny-vit]: [Johnny’s Selected Seeds — Vit, 419.11](https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html).

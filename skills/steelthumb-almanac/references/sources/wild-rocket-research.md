---
type: Source
title: Wild rocket research sources
description: Lifecycle labels, garden versus dense-cutting layouts and retained system gaps.
status: draft
sources:
- id: rhs-wild-rocket
  title: RHS Advice Team — How to grow rocket
  resource: https://www.rhs.org.uk/vegetables/rocket/grow-your-own
- id: johnnys-sylvetta
  title: Johnny’s Selected Seeds — Sylvetta Wild Arugula, product 398
  resource: https://www.johnnyseeds.com/vegetables/greens/arugula-roquette/sylvetta-wild-arugula-seed-398.11.html
- id: rhs-shop-wild
  title: RHS Plants — Rocket wild, seed product SD30000205
  resource: https://www.rhsplants.co.uk/plants/_/rocket-wild/classid.2000007332/
- id: bonasia-rocket2017
  title: Bonasia, Lazzizera, Elia and Conversa (2017) — Nutritional, Biophysical and Physiological Characteristics
    of Wild Rocket Genotypes As Affected by Soilless Cultivation System, Salinity Level of Nutrient Solution
    and Growing Period
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2017.00300/full
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dense
    kind: descriptive
    statement: Johnny’s Sylvetta page sows ⅛ inch deep at five seeds per inch in rows at least two inches
      apart.
    applicability:
      conditions: Supplier arugula leaf-production block on Sylvetta page; separate from RHS spaced garden
        plants.
    evidence:
    - source_id: johnnys-sylvetta
      relation: supports
      locator: Growing Information — Direct Seeding
    quantity:
      property: sowing_depth
      unit: in
      value: 0.125
      basis: Five seeds/in and rows at least 2 in; not mature-plant spacing.
  - id: cut
    kind: descriptive
    statement: Its harvest block cuts 3–6-inch leaves with a knife about one inch above soil, staying
      above the basal plate.
    applicability:
      conditions: Supplier dense leaf-cutting route, not individual-leaf picking.
    evidence:
    - source_id: johnnys-sylvetta
      relation: supports
      locator: Growing Information — Harvest
    quantity:
      property: cut_height
      unit: in
      value: 1
      basis: Approximate height above soil, with basal plate preserved; leaf length 3–6 in.
---

# Wild rocket research sources

Inspected 2026-09-28: RHS original Choosing What To Grow, Sowing, Plant Care and Harvesting; Johnny’s Sylvetta original identity/lifecycle and Growing Information; RHS Plants wild rocket sowing and care passages. Dates unspecified. No linked trials, packet images or videos inspected.

[Crop](../crops/wild-rocket.md) · [Garden sowing](../procedures/sow-wild-rocket.md) · [Leaf picking](../procedures/harvest-wild-rocket.md).

<a id="dense"></a>
Johnny’s Sylvetta page sows ⅛ inch deep at five seeds per inch in rows at least two inches apart.[^johnnys-sylvetta]

<a id="cut"></a>
Its harvest block cuts 3–6-inch leaves with a knife about one inch above soil, staying above the basal plate.[^johnnys-sylvetta]

Sylvetta’s species field is Diplotaxis tenuifolia but its lifecycle field says annual, whereas RHS explicitly describes the species as perennial. Whether the supplier label describes production practice is unresolved. Its generic day-count definition and specific emergence-based maturity block are not used to promise a harvest date. Hydroponic marketing is not a nutrient/oxygen/climate protocol.

The retail page thins to 10 cm, versus RHS advice’s 15 cm. These are retained as source-specific differences; the maintained garden route follows the advice page. Repeated-sowing and fixed-cut-count marketing are not treated as limits on perennial biology. Crown-preserving retail picking is compatible with the maintained leaf task but does not validate the dense-cutting route. Nutrient, container and regional winter evidence remains incomplete. No field efficacy or outcome inferred.


[^rhs-wild-rocket]: [RHS Advice Team — How to grow rocket](https://www.rhs.org.uk/vegetables/rocket/grow-your-own).
[^johnnys-sylvetta]: [Johnny’s Selected Seeds — Sylvetta Wild Arugula, product 398](https://www.johnnyseeds.com/vegetables/greens/arugula-roquette/sylvetta-wild-arugula-seed-398.11.html).
[^rhs-shop-wild]: [RHS Plants — Rocket wild, seed product SD30000205](https://www.rhsplants.co.uk/plants/_/rocket-wild/classid.2000007332/).


<a id="soilless-trial"></a>
## Primary soilless methods

Inspected 2026-09-28: original article’s Materials and methods, Crop and treatments and sampling text. Published 9 March 2017, DOI 10.3389/fpls.2017.00300. The [methods guide](../guides/wild-rocket-soilless-evidence.md) owns the adopted claims and formula ambiguity.[^bonasia-rocket2017]

Table 1 was subsequently inspected in the original HTML, including both seasonal sections, fresh/dry yield columns, main effects, interactions and statistical footnotes. The guide now records only the supported yield comparisons. Other outcome tables, figures, supplementary climate data and cited earlier studies remain unreviewed. No source artwork reproduced. This is documentary evidence, not a user field report or a verified local growing procedure. Nutrient-formula clarification, remaining outcome review and an independently reproducible production route are the next evidence steps.

[^bonasia-rocket2017]: [Bonasia, Lazzizera, Elia and Conversa (2017) — Nutritional, Biophysical and Physiological Characteristics of Wild Rocket Genotypes As Affected by Soilless Cultivation System, Salinity Level of Nutrient Solution and Growing Period](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2017.00300/full).

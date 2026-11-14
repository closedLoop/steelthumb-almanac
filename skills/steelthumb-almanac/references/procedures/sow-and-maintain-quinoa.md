---
type: Procedure
title: Sow and maintain quinoa for seed
description: Regional garden establishment and a seed-set investigation with climate limits.
status: draft
sources:
- id: usu-quinoa
  title: Quinoa for Utah — Kristine Buckland, Earl Creech, Jennifer Reeve, Grant Cardon and Mike Pace,
    USU Extension, December 2017
  resource: https://extension.usu.edu/crops/research/quinoa-in-utah
- id: wsu-quinoa-home
  title: 'Grains: Growing Quinoa in Home Gardens, FS258E — Julianne A. Kellogg and Kevin M. Murphy, WSU
    Extension, May 2017'
  resource: https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-3670-sku-FS258E.pdf
- id: inia-quinoa362
  title: El cultivo de la quínoa en Chile, Boletín INIA 362 — Iván Matus Tejos (ed.), INIA Rayentué, 2015;
    CIREN copy
  resource: https://bibliotecadigital.ciren.cl/server/api/core/bitstreams/0ba118b8-49c6-43c1-8568-60a1729e27b3/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use well-drained ground; waterlogging reduces quinoa performance and can increase root
      disease.
    applicability:
      conditions: USU December 2017 Utah guidance and reported local trials; not universal quinoa behavior.
    evidence:
    - source_id: usu-quinoa
      relation: supports
      locator: Site Selection
  - id: season
    kind: recommendation
    statement: In Utah, sow when spring soil is workable, ideally near the average last spring frost.
    applicability:
      conditions: USU December 2017 Utah guidance and reported local trials; not universal quinoa behavior.
    evidence:
    - source_id: usu-quinoa
      relation: supports
      locator: Planting
  - id: light
    kind: recommendation
    statement: Choose full sun.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 5, Planting Guidelines
  - id: depth
    kind: recommendation
    statement: Sow about ½ inch deep and cover lightly.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 4, Planting Guidelines
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: WSU direct-sown garden route.
  - id: rate
    kind: recommendation
    statement: Sow 5–8 g per 100 square feet.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 4, Planting Guidelines
    quantity:
      property: seed_rate
      unit: g/100 ft²
      min: 5
      max: 8
      basis: WSU direct-sown garden area; not per row length.
  - id: rows
    kind: recommendation
    statement: Space rows 8–24 inches apart.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 4, Planting Guidelines
    quantity:
      property: row_spacing
      unit: in
      min: 8
      max: 24
      basis: WSU direct-sown garden rows.
  - id: thin
    kind: recommendation
    statement: Two weeks after emergence, thin plants to 3–5 inches apart.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: pp. 4–5, Planting Guidelines
    quantity:
      property: plant_spacing
      unit: in
      min: 3
      max: 5
      basis: WSU direct-sown plants, thinning two weeks after emergence, not sowing.
  - id: water
    kind: recommendation
    statement: Use short, frequent water applications for establishment unless timely rain supplies that
      moisture.
    applicability:
      conditions: USU December 2017 Utah guidance and reported local trials; not universal quinoa behavior.
    evidence:
    - source_id: usu-quinoa
      relation: supports
      locator: Irrigation, first paragraph
  - id: weed
    kind: recommendation
    statement: Hand-weed or hoe within and between rows.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 8, weed management prose
  - id: heat-failure
    kind: descriptive
    statement: USU reports seed-set failures during excessive heat even in fully irrigated Logan trials.
    applicability:
      conditions: USU December 2017 Utah guidance and reported local trials; not universal quinoa behavior.
    evidence:
    - source_id: usu-quinoa
      relation: supports
      locator: Variety Selection, final paragraph
  - id: chile-season
    kind: descriptive
    statement: For coastal central Chile, the bulletin describes October–November sowing.
    applicability:
      conditions: INIA Chile 2015 synthesis; individual regions and chapter authors retained. Historical
        guidance, not a current survey or community-authored account.
    evidence:
    - source_id: inia-quinoa362
      relation: supports
      locator: Chapter 1, printed p. 11, Sistemas tradicionales de cultivo
  - id: chile-soil-temperature
    kind: recommendation
    statement: For central Chile, Pinto describes suitable sowing dates when daytime mean soil temperature
      at 5 cm is at least 15°C.
    applicability:
      conditions: INIA Chile 2015 synthesis; individual regions and chapter authors retained. Historical
        guidance, not a current survey or community-authored account.
    evidence:
    - source_id: inia-quinoa362
      relation: supports
      locator: Chapter 3, Manuel Pinto C., printed p. 35, continuation of 1. Emergencia
    quantity:
      property: sowing_soil_temperature
      unit: °C
      value: 15
      basis: Lower criterion for daytime mean soil temperature measured at 5 cm in central Chile; sampling
        schedule unspecified. Not sowing depth.
  - id: chile-water-stage
    kind: descriptive
    statement: Felmer identifies flowering and fruiting as stages with greater water demand.
    applicability:
      conditions: INIA Chile 2015 synthesis; individual regions and chapter authors retained. Historical
        guidance, not a current survey or community-authored account.
    evidence:
    - source_id: inia-quinoa362
      relation: supports
      locator: Chapter 5, Sofía Felmer E., printed p. 65
  relations:
  - predicate: applies_to
    target: /crops/quinoa.md
---

# Sow and maintain quinoa for seed

## Select a feasible season and seed lot

Start with identified [quinoa](../crops/quinoa.md), cultivar instructions and a local plan for flowering-season conditions. Have a seedbed, labeled rows, water supply and soil-test-based nutrient plan. The Utah timing is a separate regional reference; it is not automatically the correct calendar for a Pacific Northwest or Southern Hemisphere garden.

<a id="site"></a>
Use well-drained ground; waterlogging reduces quinoa performance and can increase root disease.[^usu-quinoa]

<a id="season"></a>
In Utah, sow when spring soil is workable, ideally near the average last spring frost.[^usu-quinoa]

<a id="light"></a>
Choose full sun.[^wsu-quinoa-home]

## Central Chile: seasonal context, incomplete local route

<a id="chile-season"></a>
For coastal central Chile, the bulletin describes October–November sowing.[^inia-quinoa362]

<a id="chile-soil-temperature"></a>
For central Chile, Pinto describes suitable sowing dates when daytime mean soil temperature at 5 cm is at least 15°C.[^inia-quinoa362]

<a id="chile-water-stage"></a>
Felmer identifies flowering and fruiting as stages with greater water demand.[^inia-quinoa362]

The calendar description and physiological criterion come from different chapters; they are not a tested combined planting recipe. Soil-measurement depth is not seed-covering depth. Confirm cultivar, actual rainfall, soil temperature and a local sowing density/depth before using this branch. Do not import the WSU layout and call it a Chilean trial protocol. The water-stage statement does not determine irrigation volume or interval. Obtain local soil-water and equipment guidance before scheduling irrigation.

## Direct-sown garden branch

<a id="depth"></a>
Sow about ½ inch deep and cover lightly.[^wsu-quinoa-home]

<a id="rate"></a>
Sow 5–8 g per 100 square feet.[^wsu-quinoa-home]

<a id="rows"></a>
Space rows 8–24 inches apart.[^wsu-quinoa-home]

<a id="thin"></a>
Two weeks after emergence, thin plants to 3–5 inches apart.[^wsu-quinoa-home]

Record seed lot, date, actual depth and row layout. The WSU transplant branch has different distances and is not represented by these direct-sowing values. Obtain locally appropriate timing before transferring the garden method beyond its source context.

## Maintain and inspect

<a id="water"></a>
Use short, frequent water applications for establishment unless timely rain supplies that moisture.[^usu-quinoa]

<a id="weed"></a>
Hand-weed or hoe within and between rows.[^wsu-quinoa-home]

Check actual soil wetness and drainage; frequency alone does not define irrigation volume. Obtain a local irrigation amount and nutrient recommendation for the chosen soil/cultivar rather than adding an unrelated trial recipe. Mark sown rows and ask an experienced grower to identify uncertain seedlings before removing them. Record emergence, losses and weed pressure and revisit areas that remain sparse.

## Investigate plants that flower but fail to fill seed

<a id="heat-failure"></a>
USU reports seed-set failures during excessive heat even in fully irrigated Logan trials.[^usu-quinoa]

Editorial investigation: open representative heads and distinguish developing seed from empty flowers. Compare flowering dates with recorded local heat, seed-lot/cultivar information, moisture history and visible plant injury. Heat is a candidate explanation, not a diagnosis from an empty head. Consult local variety-trial or extension evidence before selecting another cultivar or shifting the next sowing window; do not assume extra irrigation alone repairs a failed crop. Record later seed filling and compare the next planting without calling one comparison proof of cause.

Proceed to [harvest](harvest-and-clean-quinoa.md) only after examining readiness. Container dimensions, protected cultivation and soilless inputs are unresolved. [Source notes](../sources/quinoa-research.md) explain the boundaries.


[^usu-quinoa]: [Quinoa for Utah — Kristine Buckland, Earl Creech, Jennifer Reeve, Grant Cardon and Mike Pace, USU Extension, December 2017](https://extension.usu.edu/crops/research/quinoa-in-utah).
[^wsu-quinoa-home]: [Grains: Growing Quinoa in Home Gardens, FS258E — Julianne A. Kellogg and Kevin M. Murphy, WSU Extension, May 2017](https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-3670-sku-FS258E.pdf).

[^inia-quinoa362]: [El cultivo de la quínoa en Chile, Boletín INIA 362 — Iván Matus Tejos (ed.), INIA Rayentué, 2015; CIREN copy](https://bibliotecadigital.ciren.cl/server/api/core/bitstreams/0ba118b8-49c6-43c1-8568-60a1729e27b3/content).

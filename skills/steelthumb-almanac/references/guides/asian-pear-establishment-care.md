---
type: Guide
title: Care for newly planted Asian pears
description: Maryland moisture, mulch and nutrient decisions with young-tree crop-load boundaries.
status: draft
sources:
- id: umd-start
  title: Jon Traunfeld — Starting a Home Fruit Garden; updated 9 February 2026
  resource: https://extension.umd.edu/resource/starting-home-fruit-garden
- id: umd-care
  title: University of Maryland Extension — Fruit Plant Care; updated 16 May 2024
  resource: https://extension.umd.edu/resource/fruit-plant-care
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water deeply during the first year as needed to supplement rain.
    applicability:
      conditions: Maryland outdoor ground planting of dormant bare-root Asian pear; general fruit-tree
        directions applied to the crop explicitly included by UMD.
    evidence:
    - source_id: umd-start
      relation: supports
      locator: Planting fruit — Aftercare
  - id: mulch
    kind: recommendation
    statement: Apply a three-inch organic mulch layer, tapering to none at the trunk.
    applicability:
      conditions: Maryland outdoor ground planting of dormant bare-root Asian pear; general fruit-tree
        directions applied to the crop explicitly included by UMD.
    evidence:
    - source_id: umd-start
      relation: supports
      locator: Planting fruit — Aftercare
    quantity:
      property: mulch_depth
      unit: inch
      value: 3
      basis: Layer away from trunk; tapers to zero at trunk
  - id: feed
    kind: recommendation
    statement: Base fertilizer decisions on soil-test results and plant needs.
    applicability:
      conditions: Maryland fruit-plant guidance applied to ground Asian pear.
    evidence:
    - source_id: umd-care
      relation: supports
      locator: Fertilizing
  - id: label
    kind: recommendation
    statement: Follow fertilizer label directions.
    applicability:
      conditions: Maryland Asian pear input selection; formulation/dose not inferred.
    evidence:
    - source_id: umd-care
      relation: supports
      locator: Fertilizing — Using fertilizers
  - id: dry-years
    kind: recommendation
    statement: During dry periods, irrigate tree fruit through the first 3–5 years.
    applicability:
      conditions: Maryland tree-fruit establishment guidance, not fixed irrigation frequency.
    evidence:
    - source_id: umd-care
      relation: supports
      locator: Watering
    quantity:
      property: establishment_irrigation_years
      unit: year
      min: 3
      max: 5
      basis: First years after planting during dry periods
  - id: fruit
    kind: recommendation
    statement: Do not let fruit trees bear before their third season after planting.
    applicability:
      conditions: Maryland establishment policy applied to Asian pear; not a promise of third-season yield.
    evidence:
    - source_id: umd-start
      relation: supports
      locator: Planting fruit — Aftercare
    quantity:
      property: earliest_allowed_fruiting_season
      unit: season
      value: 3
      basis: Ordinal season after planting in this source policy
---

# Care for newly planted Asian pears

## Set up the care record

Use with [bare-root planting](../procedures/plant-asian-pear.md). Record cultivar/rootstock, planting level, soil-test recommendations, product labels, support and recent rainfall. These regional directions do not establish a universal irrigation volume.

<a id="water"></a>
Water deeply during the first year as needed to supplement rain.[^umd-start]

<a id="mulch"></a>
Apply a three-inch organic mulch layer, tapering to none at the trunk.[^umd-start]

Editorial moisture check: inspect the root zone and drainage as well as rainfall. Record whether water infiltrates, pools or bypasses the roots. Check trunk contact when replenishing mulch. If the tree declines, compare moisture history with planting level, root condition and visible injury before deciding the remedy.

## Resolve feeding before application

<a id="feed"></a>
Base fertilizer decisions on soil-test results and plant needs.[^umd-care]

<a id="label"></a>
Follow fertilizer label directions.[^umd-care]

The planting source also directs a complete liquid fertilizer after planting. The care source conditions fertilizer on soil results and need. Resolve that input with local advice before application, especially if phosphorus/potassium are already adequate. Do not invent a concentration or automatically add complete fertilizer to an already corrected soil. Record existing amendments and any nearby lawn fertilizer in the decision.

## Continue beyond the planting season

<a id="dry-years"></a>
During dry periods, irrigate tree fruit through the first 3–5 years.[^umd-care]

<a id="fruit"></a>
Do not let fruit trees bear before their third season after planting.[^umd-start]

A physical first-season blossom/fruit removal task is still needed; the [bearing-tree thinning task](../procedures/thin-asian-pear-fruit.md) is not an instruction to retain a crop on newly planted stock. Training, disease diagnosis and stock-specific support are also open. Record establishment separately from eventual [harvest](../procedures/harvest-asian-pears.md).

[Evidence comparison](../sources/asian-pear-establishment-research.md) · [Crop hub](../crops/asian-pear.md). No reported garden outcomes or guaranteed establishment.


[^umd-start]: [Jon Traunfeld — Starting a Home Fruit Garden; updated 9 February 2026](https://extension.umd.edu/resource/starting-home-fruit-garden).
[^umd-care]: [University of Maryland Extension — Fruit Plant Care; updated 16 May 2024](https://extension.umd.edu/resource/fruit-plant-care).

---
type: Crop
title: Pomegranate
description: Fruiting Punica granatum with a ground route and regional climate limits.
status: draft
sources:
- id: uf-pomegranate
  title: Sarkhosh and Williamson — The Pomegranate, UF/IFAS HS44
  resource: https://ask.ifas.ufl.edu/publication/MG056
- id: uc-pomegranate-ipm
  title: UC IPM — Pomegranate
  resource: https://ipm.ucanr.edu/home-and-landscape/pomegranate/
- id: usu-pomegranate
  title: Heflebower and Morris — Pomegranate, Fruit of the Desert (2013)
  resource: https://extension.usu.edu/yardandgarden/research/pomegranate-fruit-of-the-desert
- id: uc-pomegranate-production
  title: UCCE Central Sierra — Pomegranate Production
  resource: https://www.ucanr.edu/site/ucce-central-sierra-agriculture/pomegranate-production
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Pomegranate is Punica granatum; its juicy arils are the edible fruit portion.
    applicability:
      conditions: Fruiting pomegranate selections, not a wild-plant identification key.
    evidence:
    - source_id: uf-pomegranate
      relation: supports
      locator: Scientific Name; Description
  - id: fruiting-selection
    kind: recommendation
    statement: Choose a fruit-bearing selection; ornamental pomegranates are not equivalent fruit crops.
    applicability:
      conditions: Named nursery pomegranate material.
    evidence:
    - source_id: uc-pomegranate-ipm
      relation: supports
      locator: Plant Description
  - id: pollination
    kind: descriptive
    statement: Pomegranates can self-pollinate, although insects can transfer pollen.
    applicability:
      conditions: Crop-level description, not a guarantee of fruit set.
    evidence:
    - source_id: usu-pomegranate
      relation: supports
      locator: Description
  - id: climate
    kind: descriptive
    statement: California interior valleys with hot, dry summers suit fruit production; cool coastal summers
      can limit it.
    applicability:
      conditions: California regional production guidance, not proof for every Mediterranean climate.
    evidence:
    - source_id: uc-pomegranate-production
      relation: supports
      locator: Where Pomegranates May be Planted
---

# Pomegranate

<a id="identity"></a>
Pomegranate is Punica granatum; its juicy arils are the edible fruit portion.[^uf-pomegranate]

<a id="fruiting-selection"></a>
Choose a fruit-bearing selection; ornamental pomegranates are not equivalent fruit crops.[^uc-pomegranate-ipm]

<a id="pollination"></a>
Pomegranates can self-pollinate, although insects can transfer pollen.[^usu-pomegranate]

<a id="climate"></a>
California interior valleys with hot, dry summers suit fruit production; cool coastal summers can limit it.[^uc-pomegranate-production]

## Quick reference

| Decision | Supported entry point |
| --- | --- |
| Material | Named fruiting nursery plant; retain cultivar and propagation label; ornamental and seedling material are not interchangeable |
| Light and soil | [Full sun and drainage](../procedures/plant-pomegranate-ground.md#site) |
| Ground spacing | [Southwestern home-garden example](../procedures/plant-pomegranate-ground.md#spacing); resolve cultivar size and chosen form first |
| Planting level | [Root crown at or slightly above surrounding soil](../procedures/plant-pomegranate-ground.md#level), using general woody-plant guidance |
| Water and failure check | [Regular moisture and splitting investigation](../guides/pomegranate-ground-care.md#water) |
| Harvest | [Multiple maturity clues and stem clipping](../procedures/harvest-pomegranates.md) |
| Winter / maturity interval | Cultivar, dormancy and site matter; no universal minimum temperature or harvest age assigned |
| Containers / protected systems | Volume, medium, feeding, pruning and winter handling need a complete named route; no hydroponic/aquaponic/aeroponic settings established |

## Choose a regional route

Start with [ground planting](../procedures/plant-pomegranate-ground.md), then [care and investigation](../guides/pomegranate-ground-care.md). This is an explicitly combined western-US advisory route, not a tested protocol. Florida's humid production constraints are retained in the guide. Mediterranean, West/South Asian and African cultivar/practice sources remain priorities; resemblance of climate alone is not local validation.

Training form, nutrient plan, full pest diagnosis, propagation, storage and food-preservation procedures remain incomplete. [Source review](../sources/pomegranate-research.md) records disagreements and uninspected leads. No yield estimate, medicinal effect or garden outcome is asserted.


[^uf-pomegranate]: [Sarkhosh and Williamson — The Pomegranate, UF/IFAS HS44](https://ask.ifas.ufl.edu/publication/MG056).
[^uc-pomegranate-ipm]: [UC IPM — Pomegranate](https://ipm.ucanr.edu/home-and-landscape/pomegranate/).
[^usu-pomegranate]: [Heflebower and Morris — Pomegranate, Fruit of the Desert (2013)](https://extension.usu.edu/yardandgarden/research/pomegranate-fruit-of-the-desert).
[^uc-pomegranate-production]: [UCCE Central Sierra — Pomegranate Production](https://www.ucanr.edu/site/ucce-central-sierra-agriculture/pomegranate-production).

## Indian regional guidance

[Planting material and seasons](../guides/pomegranate-india-material-and-seasons.md), [TNAU postharvest pruning](../procedures/prune-pomegranate-after-harvest-tamil-nadu.md), and [Bhagwa maturity context](../cultivars/bhagwa-pomegranate.md). These narrow the regional/pruning gaps; they do not complete propagation, juvenile training or protected production.

## Turkish regional guidance

[Growing decisions from Alata](../guides/pomegranate-turkey-growing-decisions.md) cover cultivar purpose, season and plant form. [Harvest additions](../procedures/harvest-pomegranates.md#calyx) retain cultivar-dependent calyx cues and packing instructions.

## Spanish cultivar trial

[Castellón trial interpretation](../guides/pomegranate-castellon-trial-evidence.md) and [Iliana](../cultivars/iliana-pomegranate.md) preserve the observed region and trial limits. Conflicting numerical summaries are not promoted to cultivar performance recommendations.

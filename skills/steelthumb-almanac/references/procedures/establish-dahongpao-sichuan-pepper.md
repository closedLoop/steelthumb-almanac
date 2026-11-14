---
type: Procedure
title: Establish Dahongpao Sichuan pepper
description: Regional nursery-tree field route with drainage and planting-window decisions.
status: draft
sources:
- id: guizhou-summary
  title: Hunan Forestry — Guizhou cultivation guidance, 2020
  resource: https://lyj.hunan.gov.cn/lyj/xxgk_71167/gzdt/gndt/202005/t20200512_12097410.html
- id: baoji-july28
  title: Baoji Forestry — Pepper harvest-season guidance, 28 July 2026
  resource: https://www.baoji.gov.cn/bmpd/bjslyj/xwdt/lydt/202607/t20260728_1288595.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Guizhou guidance places Dahongpao on sunny middle or lower slopes with sandy loam.
    applicability:
      conditions: Regional site recommendation; avoid hazardous or water-collecting positions.
    evidence:
    - source_id: guizhou-summary
      relation: supports
      locator: 花椒栽培管理技术 — 造林地选择
  - id: timing
    kind: recommendation
    statement: Plant dry mountain sites in the rainy season; irrigated sites may use spring bud swelling
      or autumn after leaf fall and before soil freezes.
    applicability:
      conditions: Choose the matching local moisture and dormancy branch.
    evidence:
    - source_id: guizhou-summary
      relation: supports
      locator: 花椒栽培管理技术 — 栽植时间
  - id: density
    kind: recommendation
    statement: The Guizhou Dahongpao recommendation is 45–85 trees per mu, depending on site and management.
    applicability:
      conditions: Orchard density range, not pot size or a fixed row layout.
    evidence:
    - source_id: guizhou-summary
      relation: supports
      locator: 花椒栽培管理技术 — 栽植密度
    quantity:
      property: field_tree_density
      unit: tree/mu
      min: 45
      max: 85
      basis: Chinese mu, approximately 666.7 square metres; source density range.
  - id: drainage
    kind: recommendation
    statement: Keep drainage routes clear and remove standing water after heavy rain.
    applicability:
      conditions: Baoji field-care guidance; rainfall ponding threatens roots.
    evidence:
    - source_id: baoji-july28
      relation: supports
      locator: 一（二）加强雨涝防范
  relations:
  - predicate: applies_to
    target: /crops/sichuan-pepper.md
---

# Establish Dahongpao Sichuan pepper

Start with healthy identified nursery trees, water access and a local site/soil assessment. Record original selection name, species, propagation route and rootstock if grafted. Resolve local fruiting-stock requirements with the nursery before committing a small fruit-production planting. This task does not supply a seed dormancy or grafting protocol.

<a id="site"></a>
Guizhou guidance places Dahongpao on sunny middle or lower slopes with sandy loam.[^guizhou-summary]

<a id="timing"></a>
Plant dry mountain sites in the rainy season; irrigated sites may use spring bud swelling or autumn after leaf fall and before soil freezes.[^guizhou-summary]

<a id="density"></a>
The Guizhou Dahongpao recommendation is 45–85 trees per mu, depending on site and management.[^guizhou-summary]

<a id="drainage"></a>
Keep drainage routes clear and remove standing water after heavy rain.[^baoji-july28]

Editorial establishment: choose a layout within the locally appropriate density that leaves space for access and mature branching. Mark positions, prepare holes suited to intact root systems, remove nursery containers and set plants at their prior medium level. Keep graft unions above ground, backfill and water to settle. No unsupported numerical pit or collar-burial depth is inferred from density.

Check moisture and new growth during establishment. Water when the root zone dries, while ensuring runoff does not pool around roots. Neither a drought-tolerance description nor a rain-season planting date eliminates irrigation assessment. Choose amendments and fertilizer from the actual soil and product; fruiting-tree foliar mixtures are not seedling or container recipes.

Observe branch growth, root/collar condition, leaf symptoms, pests and fruit loss separately. Persistent decline or fruit shedding requires diagnosis; excess water, drought, nutrition and pests are not interchangeable explanations. Record responses and subsequent outcomes. Full canopy training and nutrient schedules remain open.

Green Jiuyeqing and Dingtan are separate branches in the source. Do not transfer this red-type density, maturity color or untested cold tolerance to them. [Red harvest](harvest-red-sichuan-pepper.md) · [Crop](../crops/sichuan-pepper.md).


[^guizhou-summary]: [Hunan Forestry — Guizhou cultivation guidance, 2020](https://lyj.hunan.gov.cn/lyj/xxgk_71167/gzdt/gndt/202005/t20200512_12097410.html).
[^baoji-july28]: [Baoji Forestry — Pepper harvest-season guidance, 28 July 2026](https://www.baoji.gov.cn/bmpd/bjslyj/xwdt/lydt/202607/t20260728_1288595.html).

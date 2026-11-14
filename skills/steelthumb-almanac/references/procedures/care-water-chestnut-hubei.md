---
type: Procedure
title: Care for established water chestnut in the Hubei field route
description: Regional water-stage management and hand weeding, with local fertility and diagnosis inputs
  required.
status: draft
sources:
- id: hubei2020
  title: 湖北省农业农村厅 — 疫情形势下水生蔬菜管理技术要点（荸荠）, 5 March 2020
  resource: https://nyt.hubei.gov.cn/bmdt/yw/ywtz/sscbgs_9006/202003/t20200305_2173354.shtml
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Maintain about 5 cm of water during field growth.
    applicability:
      conditions: Hubei agricultural guidance dated 5 March 2020, credited to 湖北省水生蔬菜研究所 and 国家特色蔬菜产业技术体系;
        regional established-field water chestnut production, not universal climate or current pesticide
        guidance.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.4.1 水分管理
    quantity:
      property: field_water_depth
      unit: cm
      value: 5
      basis: Approximate standing-water depth in the regional established-field route; not burial or soil
        depth.
  - id: late-stage
    kind: recommendation
    statement: During middle-to-late corm enlargement, allow water to recede naturally after each irrigation.
    applicability:
      conditions: Hubei agricultural guidance dated 5 March 2020, credited to 湖北省水生蔬菜研究所 and 国家特色蔬菜产业技术体系;
        regional established-field water chestnut production, not universal climate or current pesticide
        guidance.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.4.1 水分管理
  - id: preharvest
    kind: recommendation
    statement: Drain before harvest but keep the field moist.
    applicability:
      conditions: Hubei agricultural guidance dated 5 March 2020, credited to 湖北省水生蔬菜研究所 and 国家特色蔬菜产业技术体系;
        regional established-field water chestnut production, not universal climate or current pesticide
        guidance.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.4.1 水分管理
  - id: weed
    kind: recommendation
    statement: Hand-remove weeds between transplanting and canopy closure.
    applicability:
      conditions: Hubei agricultural guidance dated 5 March 2020, credited to 湖北省水生蔬菜研究所 and 国家特色蔬菜产业技术体系;
        regional established-field water chestnut production, not universal climate or current pesticide
        guidance.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.4.3 中耕除草
  - id: harvest-window
    kind: descriptive
    statement: The regional article places harvest from December through the following March, using manual
      or high-pressure-water recovery.
    applicability:
      conditions: Hubei agricultural guidance dated 5 March 2020, credited to 湖北省水生蔬菜研究所 and 国家特色蔬菜产业技术体系;
        regional established-field water chestnut production, not universal climate or current pesticide
        guidance.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.5 采收
  relations:
  - predicate: applies_to
    target: /crops/chinese-water-chestnut.md
---

# Care for established water chestnut in the Hubei field route

## Inputs and scope

For an established [Chinese water chestnut](../crops/chinese-water-chestnut.md) field with controllable irrigation and drainage, in the regional season described by the source. Confirm cultivar, transplant date, actual corm-development stage and a locally supported nutrient/plant-health plan. This task does not construct a paddy, raise stock or prescribe fertilizer products. It is not a container, hydroponic or aquaponic route.

For field placement from prepared nursery tillers, use [the Hubei transplant task](transplant-water-chestnut-hubei.md).

## Water and weed management

<a id="water"></a>
Maintain about 5 cm of water during field growth.[^hubei2020]

<a id="late-stage"></a>
During middle-to-late corm enlargement, allow water to recede naturally after each irrigation.[^hubei2020]

<a id="preharvest"></a>
Drain before harvest but keep the field moist.[^hubei2020]

<a id="weed"></a>
Hand-remove weeds between transplanting and canopy closure.[^hubei2020]

Editorial checks: mark the soil-surface reference for water measurements and record irrigation, rain and drawdown. Ask local support to confirm corm enlargement if it is uncertain; do not change the water regime based solely on a month copied from a different climate. If drainage fails or the field dries beyond the intended moist condition, inspect the water-control system and restore the selected stage's regime. Record the interruption rather than treating the procedure as followed without deviation.

The source associates the later irrigation transition with its regional autumn enlargement period. These are field-growth instructions; its separate advice for holding unharvested corms during disrupted sales is a different purpose and is not substituted here.

## Harvest continuation and plant-health check

<a id="harvest-window"></a>
The regional article places harvest from December through the following March, using manual or high-pressure-water recovery.[^hubei2020]

For a small plot, the [hand-harvest procedure](harvest-water-chestnut-by-hand.md) supplies tool handling, maturity inspection and damage screening. Combining it with this Hubei care sequence is an editorial cross-source adaptation; the article itself gives no detailed hand-tool method. Its harvest calendar is not a guarantee of readiness or a storage-life promise. High-pressure equipment design is outside this task.

If stems decline prematurely, distinguish chewed tissue, insects and the distribution of discoloration from expected seasonal dieback. Photograph affected and unaffected areas and refer unexplained damage to local crop-health support. These are editorial investigation steps, not a diagnosis. The article's pesticide table has not been checked against current labels and is not reproduced as treatment instructions. Its compound fertilizer composition is unspecified, so the article's field doses are not converted into a home-garden recipe.

Continue with the crop's [food-handling qualification](../crops/chinese-water-chestnut.md#cook). No raw consumption or preservation method is established by these field steps.


[^hubei2020]: [湖北省农业农村厅 — 疫情形势下水生蔬菜管理技术要点（荸荠）, 5 March 2020](https://nyt.hubei.gov.cn/bmdt/yw/ywtz/sscbgs_9006/202003/t20200305_2173354.shtml).

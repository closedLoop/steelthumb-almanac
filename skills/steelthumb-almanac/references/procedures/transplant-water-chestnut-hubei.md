---
type: Procedure
title: Transplant water chestnut in the Hubei field route
description: Select nursery tillers, prepare final field layout and transition to established-field care.
status: draft
sources:
- id: hubei2020
  title: 湖北省农业农村厅 — 疫情形势下水生蔬菜管理技术要点（荸荠）, 5 March 2020
  resource: https://nyt.hubei.gov.cn/bmdt/yw/ywtz/sscbgs_9006/202003/t20200305_2173354.shtml
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a level sandy-loam field rich in organic matter with convenient irrigation and drainage.
    applicability:
      conditions: Hubei 2020 regional field-transplant route using nursery-grown water chestnut tillers,
        not direct corm planting or container spacing.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.2 大田准备
  - id: prepare
    kind: recommendation
    statement: Cultivate the field to 20 cm before planting and level it.
    applicability:
      conditions: Hubei 2020 regional field-transplant route using nursery-grown water chestnut tillers,
        not direct corm planting or container spacing.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.2 大田准备
    quantity:
      property: field_cultivation_depth
      unit: cm
      value: 20
      basis: Field preparation depth, not transplant insertion or container soil-depth requirement.
  - id: season
    kind: recommendation
    statement: The source schedules final field transplanting for mid-to-late July.
    applicability:
      conditions: Hubei 2020 regional field-transplant route using nursery-grown water chestnut tillers,
        not direct corm planting or container spacing.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.3 大田定植
  - id: select
    kind: recommendation
    statement: Select vigorous nursery plants, trim the tops, lift carefully and divide by basal tillers;
      reject mother plants, diseased or weak plants and abnormal slender, excessively clustered growth.
    applicability:
      conditions: Hubei 2020 regional field-transplant route using nursery-grown water chestnut tillers,
        not direct corm planting or container spacing.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.3 大田定植
  - id: spacing
    kind: recommendation
    statement: Place plants 40–50 cm apart in rows 50–60 cm apart, with one basal tiller plant per planting
      hole.
    applicability:
      conditions: Hubei 2020 regional field-transplant route using nursery-grown water chestnut tillers,
        not direct corm planting or container spacing.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.3 大田定植
    quantity:
      property: within_row_transplant_spacing
      unit: cm
      min: 40
      max: 50
      basis: Final field layout; row spacing 50–60 cm and one basal tiller plant per hole are retained
        in statement.
  - id: depth
    kind: recommendation
    statement: Insert the transplants approximately 10 cm deep.
    applicability:
      conditions: Hubei 2020 regional field-transplant route using nursery-grown water chestnut tillers,
        not direct corm planting or container spacing.
    evidence:
    - source_id: hubei2020
      relation: supports
      locator: 3.3 大田定植
    quantity:
      property: transplant_insertion_depth
      unit: cm
      value: 10
      basis: Approximate insertion of nursery-derived tiller plants; source does not specify anatomical
        depth datum. Not corm burial.
  relations:
  - predicate: applies_to
    target: /crops/chinese-water-chestnut.md
---

# Transplant water chestnut in the Hubei field route

## Inputs and scope

For [Chinese water chestnut](../crops/chinese-water-chestnut.md) nursery plants ready for final field placement. Obtain labeled stock, a prepared irrigation/drainage system, tools for lifting and trimming, and a locally specified basal-fertility plan. The source's compound-fertilizer formulation is not identified, so its fertilizer mass alone is not a complete recipe. Resolve that input before field preparation.

This task begins after nursery multiplication. It does not replace the article's separate dryland and water-field nursery stages. An [Australian nursery route](raise-water-chestnut-transplants.md) exists, but combining it with this final layout is a transfer that requires local confirmation.

## Prepare and plant

<a id="site"></a>
Choose a level sandy-loam field rich in organic matter with convenient irrigation and drainage.[^hubei2020]

<a id="prepare"></a>
Cultivate the field to 20 cm before planting and level it.[^hubei2020]

<a id="season"></a>
The source schedules final field transplanting for mid-to-late July.[^hubei2020]

<a id="select"></a>
Select vigorous nursery plants, trim the tops, lift carefully and divide by basal tillers; reject mother plants, diseased or weak plants and abnormal slender, excessively clustered growth.[^hubei2020]

<a id="spacing"></a>
Place plants 40–50 cm apart in rows 50–60 cm apart, with one basal tiller plant per planting hole.[^hubei2020]

<a id="depth"></a>
Insert the transplants approximately 10 cm deep.[^hubei2020]

The article specifies trimming tops but not the amount removed. Confirm that detail and the insertion-depth datum with the nursery/provider before handling stock. Do not borrow a pruning fraction or direct-corm depth from an unrelated route. July is the source's regional calendar, not a transplant recommendation for another hemisphere or climate.

## Establish and follow up

Continue with [Hubei water management and hand weeding](care-water-chestnut-hubei.md). Editorial checks: record the cultivar label, planting date, tiller count, layout and any lifting damage. Inspect whether the planted material remains seated and compare new growth with older cut or damaged stems. If plants float, fail to establish or decline, review actual insertion, water control and stock condition with local support; do not diagnose nutrient deficiency from poor growth alone.

The endpoint is final field placement with a supported care continuation. The source provides no universal establishment deadline. Its calendar and dimensions do not prove cultivar-specific yield or container suitability. [Hand harvest](harvest-water-chestnut-by-hand.md) supplies a later physical task as a disclosed cross-source adaptation. Nursery multiplication, fertility specification and complete plant-health diagnosis remain separate decisions.


[^hubei2020]: [湖北省农业农村厅 — 疫情形势下水生蔬菜管理技术要点（荸荠）, 5 March 2020](https://nyt.hubei.gov.cn/bmdt/yw/ywtz/sscbgs_9006/202003/t20200305_2173354.shtml).

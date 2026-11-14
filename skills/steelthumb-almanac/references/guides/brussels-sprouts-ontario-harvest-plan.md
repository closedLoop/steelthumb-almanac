---
type: Guide
title: Plan Brussels sprout nursery, spacing and harvest in Ontario
description: Ontario nursery settings and commercial field guidance separating repeated picking from a
  single harvest.
status: draft
sources:
- id: omafra839-2024
  title: Ontario Ministry of Agriculture, Food and Rural Affairs — Publication 839, Guide to Vegetable
    Crop Production in Ontario (2024), pp. 108, 111
  resource: https://onvegetables.com/wp-content/uploads/2023/11/OMAFRA-PUB-839E_HR_Optimized.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layout
    kind: recommendation
    statement: Ontario lists rows 75–90 cm apart and plants 45–60 cm apart within rows.
    applicability:
      conditions: Ontario commercial field Brussels sprouts; harvest-purpose branches, not container or
        nutrient-solution settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 108, Table 7–19, Brussels sprouts row
    quantity:
      property: row_spacing
      unit: cm
      min: 75
      max: 90
      basis: General field layout; within-row interval retained in statement.
  - id: single-layout
    kind: recommendation
    statement: For once-over harvest or smaller sprouts for freezing, Ontario gives square layouts of
      60 × 60 cm or 53 × 53 cm.
    applicability:
      conditions: Ontario commercial field Brussels sprouts; harvest-purpose branches, not container or
        nutrient-solution settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 108, Table 7–19, footnote 2
    quantity:
      property: square_layout_option
      unit: cm
      value: 60
      basis: First listed option on both axes; 53 cm is an alternative, not a range endpoint.
  - id: repeated
    kind: recommendation
    statement: For repeated picking, harvest firm, well-formed sprouts; upper sprouts continue developing
      as lower ones are picked.
    applicability:
      conditions: Ontario commercial field Brussels sprouts; harvest-purpose branches, not container or
        nutrient-solution settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 111, Table 7–24, multi-pick row
  - id: topping
    kind: recommendation
    statement: For single harvest, Ontario places topping at a lower-sprout diameter of about 12–20 mm.
    applicability:
      conditions: Ontario commercial field Brussels sprouts; harvest-purpose branches, not container or
        nutrient-solution settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 111, Table 7–24, single-harvest row
    quantity:
      property: lower_sprout_diameter_at_topping
      unit: mm
      min: 12
      max: 20
      basis: Printed metric cue; source inch equivalent is inconsistent.
  - id: leaves
    kind: recommendation
    statement: For the single-harvest branch, do not remove leaves more than one day before harvest.
    applicability:
      conditions: Ontario commercial field Brussels sprouts; harvest-purpose branches, not container or
        nutrient-solution settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 111, Table 7–24, single-harvest row
    quantity:
      property: maximum_preharvest_deleafing_interval
      unit: day
      value: 1
      basis: Conditional timing if removing leaves; not a command to defoliate a repeatedly picked crop.
  - id: nursery-depth
    kind: recommendation
    statement: Ontario lists a Brussels sprout sowing depth of 0.6 cm.
    applicability:
      conditions: Ontario Publication 839, Brussels sprout transplant-production row; controlled nursery
        values, not field hardiness or hydroponic mature-crop settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 107, Table 7–18, Brussels sprouts row
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.6
      basis: Transplant-production table, metric value.
  - id: nursery-germination
    kind: recommendation
    statement: The table gives 27 °C for germination and five days to germination under optimum conditions.
    applicability:
      conditions: Ontario Publication 839, Brussels sprout transplant-production row; controlled nursery
        values, not field hardiness or hydroponic mature-crop settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 107, Table 7–18, Brussels sprouts row and footnotes 1–2
    quantity:
      property: germination_temperature
      unit: degC
      value: 27
      basis: Listed optimum; five days is a conditional estimate, not an emergence guarantee.
  - id: nursery-growing
    kind: recommendation
    statement: For growing Brussels sprout transplants, Ontario lists 16–21 °C by day and 10–16 °C at
      night.
    applicability:
      conditions: Ontario Publication 839, Brussels sprout transplant-production row; controlled nursery
        values, not field hardiness or hydroponic mature-crop settings.
    evidence:
    - source_id: omafra839-2024
      relation: supports
      locator: Printed p. 107, Table 7–18, Optimum Growing Temperature columns
    quantity:
      property: nursery_day_temperature
      unit: degC
      min: 16
      max: 21
      basis: Day range; separate night range retained in statement.
---

# Plan Brussels sprout nursery, spacing and harvest in Ontario

Choose the intended harvest method for [Brussels sprouts](../crops/brussels-sprouts.md) before laying out the field. This guide extracts Ontario's decision points, not a complete transplant-production protocol. Cultivar and local planting date still require selection.

## Nursery reference settings

<a id="nursery-depth"></a>
Ontario lists a Brussels sprout sowing depth of 0.6 cm.[^omafra839-2024]

<a id="nursery-germination"></a>
The table gives 27 °C for germination and five days to germination under optimum conditions.[^omafra839-2024]

<a id="nursery-growing"></a>
For growing Brussels sprout transplants, Ontario lists 16–21 °C by day and 10–16 °C at night.[^omafra839-2024]

These values describe a transplant nursery. They do not supply plug-cell size, medium, lighting, irrigation, feeding, hardening or a complete field-setting task. Match actual seed-lot and nursery instructions before starting; record emergence and seedling condition instead of treating the stated germination interval as a deadline for discarding seed.

The [Swedish supplier branch](../procedures/start-brussels-sprouts-sweden.md#nursery) cautions against prolonged temperatures below 14 °C. Ontario's night range extends below that value. Duration, cultivar and production context have not been reconciled; do not average the two or present either as a universal minimum. Keep the selected nursery method and temperature record together when investigating poor growth or premature development.

## Layout follows harvest purpose

<a id="layout"></a>
Ontario lists rows 75–90 cm apart and plants 45–60 cm apart within rows.[^omafra839-2024]

<a id="single-layout"></a>
For once-over harvest or smaller sprouts for freezing, Ontario gives square layouts of 60 × 60 cm or 53 × 53 cm.[^omafra839-2024]

These are distinct source layouts; the square alternatives do not redefine the general row recommendation. They are not pot diameters or hydroponic planting-hole distances. No comparative yield advantage is claimed here.

## Repeated versus single harvest

<a id="repeated"></a>
For repeated picking, harvest firm, well-formed sprouts; upper sprouts continue developing as lower ones are picked.[^omafra839-2024]

<a id="topping"></a>
For single harvest, Ontario places topping at a lower-sprout diameter of about 12–20 mm.[^omafra839-2024]

<a id="leaves"></a>
For the single-harvest branch, do not remove leaves more than one day before harvest.[^omafra839-2024]

The printed topping cue pairs 12–20 mm with ½–1 inch; the upper limits are not equivalent. This guide preserves the metric text and leaves that discrepancy unresolved, rather than silently expanding it to 25.4 mm. The [Swedish guide](brussels-sprouts-sweden-harvest.md) retains its own cue and winter-hardiness caution. Neither document proves the other region's cultivar response.

For individual picking, follow the physical action in the [existing harvest procedure](../procedures/harvest-brussels-sprouts.md), an explicit cross-source continuation. A complete single-stem harvest task still needs a supported stem-cutting/handling method; this guide does not invent one. Topping means removing the growing tip, not stripping all leaves. Do not turn the conditional de-leafing limit into a routine repeated-picking step.

## Record and investigate

Editorial record: cultivar, planting layout, intended harvest method, lower-sprout diameter, topping and leaf-removal dates, actual harvest condition. Compare observed uniformity and continued bud formation; these are proposed observations, not supplied trial outcomes. For loose or poorly formed sprouts use the [care investigation](../procedures/tend-brussels-sprouts.md), reviewing temperature, water and nutrients before assigning a cause.

Complete nursery operation, local timing, soil-test/product-specific nutrients, winter protection and controlled systems remain open. The manual's maturity and storage columns are not used as guaranteed harvest dates or a storage procedure. [Source notes](../sources/brussels-sprouts-research.md).


[^omafra839-2024]: [Ontario Ministry of Agriculture, Food and Rural Affairs — Publication 839, Guide to Vegetable Crop Production in Ontario (2024), pp. 108, 111](https://onvegetables.com/wp-content/uploads/2023/11/OMAFRA-PUB-839E_HR_Optimized.pdf).

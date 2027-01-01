---
type: Procedure
title: Lift and hold ground-grown horseradish roots
description: Minnesota hand digging and trimming, with separately scoped intact-root refrigeration
  and Iowa storage conditions.
status: draft
sources:
- id: umn-horseradish
  title: University of Minnesota Extension — Growing horseradish in home gardens, reviewed 2024;
    inspected 31 December 2026
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-horseradish
- id: isu-horseradish
  title: Iowa State University Extension — When should I harvest horseradish?, updated 22 December
    2021
  resource: https://yardandgarden.extension.iastate.edu/faq/when-should-i-harvest-horseradish
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: trench
    kind: recommendation
    statement: Dig a trench 12–24 inches deep beside one side of the row.
    applicability:
      conditions: Minnesota ground-grown culinary horseradish harvested for roots; annual-management
        branch, not the RHS partial-container harvest.
    evidence:
    - source_id: umn-horseradish
      relation: supports
      locator: Harvesting, digging paragraph
    quantity:
      property: harvest_trench_depth
      unit: in
      min: 12
      max: 24
      basis: Along one side of the row; not a planting depth.
  - id: lift
    kind: recommendation
    statement: From the other side, loosen roots with a shovel or spading fork and use the tops to
      pull the roots sideways out of the soil.
    applicability:
      conditions: Minnesota ground-grown culinary horseradish harvested for roots; annual-management
        branch, not the RHS partial-container harvest.
    evidence:
    - source_id: umn-horseradish
      relation: supports
      locator: Harvesting, digging paragraph
  - id: trim
    kind: recommendation
    statement: Leave one inch of green top and trim away side and bottom roots.
    applicability:
      conditions: Minnesota ground-grown culinary horseradish harvested for roots; annual-management
        branch, not the RHS partial-container harvest.
    evidence:
    - source_id: umn-horseradish
      relation: supports
      locator: Harvesting, trimming paragraph
    quantity:
      property: retained_green_top
      unit: in
      value: 1
      basis: After lifting, not planting depth or root length.
  - id: wrap
    kind: recommendation
    statement: For later fresh grinding, refrigerate roots in dark plastic wrapping and protect them
      from light.
    applicability:
      conditions: Minnesota ground-grown culinary horseradish harvested for roots; annual-management
        branch, not the RHS partial-container harvest.
    evidence:
    - source_id: umn-horseradish
      relation: supports
      locator: Storage and use, first paragraph
  - id: storage-temperature
    kind: recommendation
    statement: Iowa State specifies 32–40°F for refrigerator or root-cellar storage of intact roots.
    applicability:
      conditions: Iowa home-garden guidance for intact horseradish roots; not grated sauce or a quantified
        shelf-life trial.
    evidence:
    - source_id: isu-horseradish
      relation: supports
      locator: Answer, second paragraph
    quantity:
      property: intact_root_storage_temperature
      unit: degF
      min: 32
      max: 40
      basis: Storage environment for intact roots; no duration established.
  - id: storage-humidity
    kind: recommendation
    statement: Iowa State specifies 90–95% relative humidity for intact-root storage.
    applicability:
      conditions: Iowa home-garden guidance for intact horseradish roots; not grated sauce or a quantified
        shelf-life trial.
    evidence:
    - source_id: isu-horseradish
      relation: supports
      locator: Answer, second paragraph
    quantity:
      property: intact_root_storage_relative_humidity
      unit: '%'
      min: 90
      max: 95
      basis: Relative humidity of storage environment, not root moisture content.
  relations:
  - predicate: applies_to
    target: /crops/horseradish.md
---

# Lift and hold ground-grown horseradish roots

Use this task for identified culinary [horseradish](../crops/horseradish.md) in ground beds. Arrange tools, a clean receiving surface, trimming knife and either prompt food preparation or a monitored storage place before digging. The [Minnesota seasonal branch](harvest-horseradish-containers.md#annual-ground) places lifting before soil freezes or in spring when new growth appears if suitable winter storage is unavailable. It differs from both the UK pot-retention route and [Polish market-purpose windows](../guides/polish-horseradish-purposes.md).

## Lift and trim

<a id="trench"></a>
Dig a trench 12–24 inches deep beside one side of the row.[^umn-horseradish]

<a id="lift"></a>
From the other side, loosen roots with a shovel or spading fork and use the tops to pull the roots sideways out of the soil.[^umn-horseradish]

<a id="trim"></a>
Leave one inch of green top and trim away side and bottom roots.[^umn-horseradish]

Work from the soil surface with stable footing and suitable tools; this is a garden digging task. Editorial check: if roots break repeatedly, stop pulling and loosen the surrounding soil before continuing. Keep collected roots and loose fragments visible on the receiving surface. The [crop persistence warning](../crops/horseradish.md#persistence) explains why leaving fragments matters; lifting does not guarantee eradication.

Separate food roots from material intended for propagation. Minnesota also describes selecting and marking long root cuttings, but this task does not establish their complete storage-to-replant route. Suspected decay or unidentified damage needs assessment before food use or propagation. Do not assume that trimming away visible damage makes a lot acceptable.

## Hold intact roots

<a id="wrap"></a>
For later fresh grinding, refrigerate roots in dark plastic wrapping and protect them from light.[^umn-horseradish]

That is Minnesota’s refrigerated fresh-grinding branch. Iowa State provides a separate set of storage-environment values:

<a id="storage-temperature"></a>
Iowa State specifies 32–40°F for refrigerator or root-cellar storage of intact roots.[^isu-horseradish]

<a id="storage-humidity"></a>
Iowa State specifies 90–95% relative humidity for intact-root storage.[^isu-horseradish]

Use a thermometer and humidity measurement suited to the storage location before relying on those conditions. The sources do not demonstrate that dark wrapping by itself produces Iowa’s humidity range; this combination is an editorial monitoring plan, not a tested package design. Check the stored roots and conditions periodically, retain dates and observations, and seek food-storage advice for deterioration or uncertain temperature history. No fixed inspection interval or storage duration is established here.

## Next use

For sound food roots, [prepare refrigerated horseradish sauce](prepare-refrigerated-horseradish-sauce.md). Intact-root storage conditions do not become a grated-sauce shelf life. Record planting identity, harvest date, damage, chosen storage branch and later condition. Root quality by age/cultivar, complete winter planting-stock storage and local Polish hand-harvest performance remain open. [Source boundaries](../sources/horseradish-harvest-food-research.md).


[^umn-horseradish]: [University of Minnesota Extension — Growing horseradish in home gardens, reviewed 2024; inspected 31 December 2026](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-horseradish).

[^isu-horseradish]: [Iowa State University Extension — When should I harvest horseradish?, updated 22 December 2021](https://yardandgarden.extension.iastate.edu/faq/when-should-i-harvest-horseradish).

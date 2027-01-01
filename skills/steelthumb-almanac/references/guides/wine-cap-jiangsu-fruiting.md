---
type: Guide
title: 'Wine-cap fruiting controls: Jiangsu seasonal beds'
description: Regional environmental targets, conditional shed ventilation and a separate frost response.
status: draft
sources:
- id: jiangsu-winecap-2024
  title: Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程
  resource: https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: recommendation
    statement: Maintain fruiting ambient temperature at 12–25°C.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap bed cultivation, fruiting stage; not spawn
        incubation, Johnny’s containers or a universal species optimum.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.6.2, printed p. 3
    quantity:
      property: fruiting_ambient_temperature
      min: 12
      max: 25
      unit: °C
      basis: Ambient fruiting environment; not colonizing substrate temperature.
  - id: humidity
    kind: recommendation
    statement: Maintain fruiting air at 85–90% relative humidity.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap bed cultivation, fruiting stage; not spawn
        incubation, Johnny’s containers or a universal species optimum.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.6.1, printed p. 3
    quantity:
      property: fruiting_relative_humidity
      min: 85
      max: 90
      unit: '%'
      basis: Air relative humidity; not substrate moisture content.
  - id: ventilation
    kind: recommendation
    statement: With abundant fruitbodies, ventilate the growing shed for 2–3 hours daily.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 growing-shed beds when abundant fruitbodies occur; not a fan
        duty cycle for arbitrary rooms or a container specification.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.6.3, printed p. 4
    quantity:
      property: daily_ventilation_duration
      min: 2
      max: 3
      unit: hour/day
      basis: Duration stated for growing sheds with abundant fruitbodies; airflow and equipment not specified.
  - id: carbon-dioxide
    kind: recommendation
    statement: Keep environmental CO₂ below 0.15% during that stage.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 growing-shed beds when abundant fruitbodies occur; not a fan
        duty cycle for arbitrary rooms or a container specification.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.6.3, printed p. 4
    quantity:
      property: fruiting_co2_upper_boundary
      value: 0.15
      unit: '%'
      basis: Strictly below this boundary; not an exact target, an occupational limit or a specified measurement
        method.
  - id: light
    kind: recommendation
    statement: Maintain fruiting light intensity at 300–500 lux.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap bed cultivation, fruiting stage; not spawn
        incubation, Johnny’s containers or a universal species optimum.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.6.4, printed p. 4
    quantity:
      property: fruiting_illuminance
      min: 300
      max: 500
      unit: lux
      basis: Illuminance; source provides no photoperiod in this clause.
  - id: frost
    kind: recommendation
    statement: During overwintering frost, increase covering and stop spraying water.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap beds during overwintering frost; not a minimum
        survival temperature or an instruction for all dry or cold conditions.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.6.2, printed p. 3
---

# Wine-cap fruiting controls: Jiangsu seasonal beds

Use this guide to interpret environmental targets for an already established [wine-cap](../crops/wine-cap.md) bed following the Jiangsu route. Retain strain, substrate, casing, bed design, site and actual stage. These targets alone do not authorize starting a crop: resolve the matching establishment and room-control plan first.

## Fruiting measurements

<a id="temperature"></a>
Maintain fruiting ambient temperature at 12–25°C.[^jiangsu-winecap-2024]

<a id="humidity"></a>
Maintain fruiting air at 85–90% relative humidity.[^jiangsu-winecap-2024]

<a id="ventilation"></a>
With abundant fruitbodies, ventilate the growing shed for 2–3 hours daily.[^jiangsu-winecap-2024]

<a id="carbon-dioxide"></a>
Keep environmental CO₂ below 0.15% during that stage.[^jiangsu-winecap-2024]

<a id="light"></a>
Maintain fruiting light intensity at 300–500 lux.[^jiangsu-winecap-2024]

Keep air measurements separate from substrate measurements in the garden record. Do not replace a substrate-temperature instruction with the ambient range here, or equate relative humidity with water content. Retain instrument units and placement; resolve a compatible calibration and sampling plan before using readings for control.

Daily ventilation duration does not determine fan capacity, air changes, vent area or the distribution of ventilation through the day. It is not proof that a closed household room remains within the stated CO₂ boundary. Commission the actual arrangement with a competent grower or equipment provider; record readings and observed conditions before and after adjustments. Illuminance likewise supplies no timer schedule or lamp spectrum.

## Winter decision

<a id="frost"></a>
During overwintering frost, increase covering and stop spraying water.[^jiangsu-winecap-2024]

Apply that instruction only to its stated overwintering condition. It does not specify covering material/thickness, frost duration, a guaranteed survival limit or a restart criterion. Obtain these decisions for the actual bed and weather before relying on a covering. Do not convert this into a rule to withhold all water whenever fruiting is absent.

## Investigate and complete the route

For stalled fruiting, first distinguish an unestablished bed from one already at the fruiting stage. Check the planting record, substrate/casing condition, air measurements and actual ventilation operation. If readings disagree, resolve sensor placement and calibration before changing multiple controls. Persistent failure needs assessment of stock and bed condition; environmental targets alone cannot diagnose contamination or authenticate a mushroom.

This is an editorial investigation sequence, not a tested remedy. Record the adjustment and subsequent observation separately. The [Jiangsu harvest task](../procedures/harvest-wine-cap-jiangsu.md) now supplies physical removal and fresh-product handling; its storage life and cooking endpoints remain unresolved. Continue with the [between-flush sequence](../procedures/reset-wine-cap-jiangsu.md) only after a flush finishes and its operating prerequisites are resolved.

The [Johnny’s container guide](wine-cap-container-planning.md) and [North Spore bed care](../procedures/care-for-wine-cap-bed.md) remain distinct. Their missing vessel, dose and winter decisions are not filled by copying these bed controls. Matching substrate preparation, casing treatment, establishment and the missing between-flush operating inputs remain research priorities. [Source inspection and next evidence](../sources/wine-cap-jiangsu-research.md).

[^jiangsu-winecap-2024]: [Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程](https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1).

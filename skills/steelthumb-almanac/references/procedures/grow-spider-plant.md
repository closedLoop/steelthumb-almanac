---
type: Procedure
title: Grow spider plant (leaf vegetable) for leaves
description: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
  not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
status: draft
sources:
- id: wrc-alv-2012
  title: Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse
    and Slabbert; WRC TT 536/12 (2012)
  resource: https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Grow in the warm season; the manual reports poor growth below 15 °C.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 18, Management
    quantity:
      property: poor_growth_below_temperature
      unit: degC
      value: 15
      basis: Ambient growing-season context; source does not define a calibrated air/soil measurement
        method.
  - id: soil
    kind: recommendation
    statement: Choose soil rich in organic matter; the manual favors sandy loam and advises weeding between
      the rows.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 18, Management
  - id: spacing
    kind: recommendation
    statement: Set plants 15 cm apart in rows 25–50 cm apart, taking care not to damage the taproots during
      transplanting.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 18, Transplant/thinning
    quantity:
      property: plant_spacing
      unit: cm
      value: 15
      basis: Within-row distance; separate row distance is 25–50 cm.
  - id: moisture
    kind: recommendation
    statement: Transplant into wet soil and provide water through growth, adjusting irrigation for stage,
      soil and weather.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed pp. 18–19, Water requirements
  - id: harvest
    kind: recommendation
    statement: Harvest individual leaves or growing tips; the cutback alternative leaves shoots 10–40
      cm above the ground to produce side shoots.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 19, Harvesting
    quantity:
      property: cutback_height
      unit: cm
      min: 10
      max: 40
      basis: Alternative cutback range above soil; source does not assign one height to every cultivar
        or stage.
  - id: bagrada
    kind: recommendation
    statement: Bagrada bugs feed on young leaves; inspect white puncture patches beginning near leaf edges
      for aggregations of adults or nymphs.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 19, Pest and disease
  - id: response
    kind: recommendation
    statement: Monitor frequently, remove old crop debris and weeds, and handpick confirmed bagrada bugs
      to reduce damage, especially on young plants.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 19, Control pests and diseases
  relations:
  - predicate: applies_to
    target: /crops/spider-plant.md
---

# Grow spider plant (leaf vegetable) for leaves

Start with identified Cleome gynandra vegetable seedlings, an organic-rich soil bed, water and a small lifting tool. “Spider plant” alone is insufficient material identification: this procedure only applies to the scientific identity named here. Do not use it as an identification guide for a wild or ornamental plant. Obtain seedlings locally or obtain a crop-specific propagation protocol before attempting the separate seed route.

<a id="season"></a>
Grow in the warm season; the manual reports poor growth below 15 °C.[^wrc-alv-2012]

<a id="soil"></a>
Choose soil rich in organic matter; the manual favors sandy loam and advises weeding between the rows.[^wrc-alv-2012]

<a id="spacing"></a>
Set plants 15 cm apart in rows 25–50 cm apart, taking care not to damage the taproots during transplanting.[^wrc-alv-2012]

<a id="moisture"></a>
Transplant into wet soil and provide water through growth, adjusting irrigation for stage, soil and weather.[^wrc-alv-2012]

<a id="harvest"></a>
Harvest individual leaves or growing tips; the cutback alternative leaves shoots 10–40 cm above the ground to produce side shoots.[^wrc-alv-2012]

<a id="bagrada"></a>
Bagrada bugs feed on young leaves; inspect white puncture patches beginning near leaf edges for aggregations of adults or nymphs.[^wrc-alv-2012]

<a id="response"></a>
Monitor frequently, remove old crop debris and weeds, and handpick confirmed bagrada bugs to reduce damage, especially on young plants.[^wrc-alv-2012]

## Actions and follow-up

The [source review records conflicting transplant guidance](../sources/african-leafy-vegetables-research.md#spider-transplant-conflict). Confirm the WRC transplant approach with a local supplier familiar with the actual seedlings; if that input is unavailable, this establishment branch remains unresolved and needs a researched direct-sowing alternative.

Use the [shared transplant steps](transplant-african-leafy-vegetables.md), preserving the taproots. Begin leaf/tip harvest when plants are growing well. Cutback is an alternative; the source’s broad height range is not evidence of one optimum. Observe renewed side growth before repeating cuts rather than assuming a fixed harvest count.

For scorched-looking leaves, distinguish dry soil from visible puncture patches and actual insects. The bagrada response is for confirmed bugs; an unexplained scorch needs local diagnosis. Record bug presence and new damage before and after handpicking and inspect new leaves at the next check. Do not infer a pest from damage alone.

## Inputs and unresolved routes

Before planting, resolve nutrient inputs through soil assessment and local vegetable fertilizer instructions; no universal fertilizer dose is established here. Daily liters per square metre from the historic source are not adopted as a climate-independent schedule. Seed sowing depth, emergence conditions and transplant survival by seedling age need additional regional evidence; this route starts with established seedlings. Exact temperature measurement basis, named varieties, local season, nutrition and harvest interval remain unresolved. Containers, hydroponics, aquaponics, aeroponics, recipes and other Cleome species are not covered.

[Crop card](../crops/spider-plant.md) · [Source scope and irrigation conflict](../sources/african-leafy-vegetables-research.md).

[^wrc-alv-2012]: [Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse and Slabbert; WRC TT 536/12 (2012)](https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf).

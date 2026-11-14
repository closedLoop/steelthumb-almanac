---
type: Procedure
title: Care for turnips and investigate poor roots
description: Moisture, fertility and distinguishing observations for soil-grown turnips.
status: draft
sources:
- id: umn-turnip
  title: Marissa Schuh and Jill MacKenzie — Growing turnips and rutabagas in home gardens (reviewed 2024)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-turnips-and-rutabagas
- id: rhs-turnip
  title: RHS Advice Team — How to Grow Turnips (undated)
  resource: https://www.rhs.org.uk/vegetables/turnips/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: feed
    kind: recommendation
    statement: Use soil-test phosphorus and potassium advice; Minnesota turnips need no fertilizer beyond
      preplant inputs.
    applicability:
      conditions: University of Minnesota home-garden turnips; soil-grown root crop, not rutabaga.
    evidence:
    - source_id: umn-turnip
      relation: supports
      locator: Soil testing and fertilizer
  - id: water
    kind: recommendation
    statement: Minnesota guidance supplies 1 inch weekly from rain plus irrigation.
    applicability:
      conditions: University of Minnesota home-garden turnips; soil-grown root crop, not rutabaga.
    evidence:
    - source_id: umn-turnip
      relation: supports
      locator: Watering
    quantity:
      property: weekly_water_depth
      unit: in/week
      value: 1
      basis: Combined rainfall and irrigation; local soil/weather adjustment required.
  - id: drought
    kind: descriptive
    statement: Drought can make turnip roots bitter or woody.
    applicability:
      conditions: University of Minnesota home-garden turnips; soil-grown root crop, not rutabaga.
    evidence:
    - source_id: umn-turnip
      relation: supports
      locator: Watering
  - id: insect-clues
    kind: descriptive
    statement: Flea beetles make small leaf holes; cabbage maggots tunnel in roots.
    applicability:
      conditions: University of Minnesota home-garden turnips; soil-grown root crop, not rutabaga.
    evidence:
    - source_id: umn-turnip
      relation: supports
      locator: Managing pests and diseases, Insects
  - id: weed
    kind: recommendation
    statement: Hand-weed near turnips to avoid hoe damage to root tops.
    applicability:
      conditions: RHS UK outdoor turnips for roots; calendar is regional, not global.
    evidence:
    - source_id: rhs-turnip
      relation: supports
      locator: Plant Care, Weeding
  relations:
  - predicate: applies_to
    target: /crops/turnip.md
---

# Care for turnips and investigate poor roots

Use after [sowing](sow-turnip.md). The water/fertility branch below is Minnesota guidance transferred explicitly to the UK establishment sequence; measure rainfall and inspect the actual soil rather than applying it as a climate-independent schedule. Fertilizer amounts require the soil report and product label, not an invented universal dose.

<a id="feed"></a>
Use soil-test phosphorus and potassium advice; Minnesota turnips need no fertilizer beyond preplant inputs.[^umn-turnip]

<a id="water"></a>
Minnesota guidance supplies 1 inch weekly from rain plus irrigation.[^umn-turnip]

<a id="drought"></a>
Drought can make turnip roots bitter or woody.[^umn-turnip]

<a id="insect-clues"></a>
Flea beetles make small leaf holes; cabbage maggots tunnel in roots.[^umn-turnip]

<a id="weed"></a>
Hand-weed near turnips to avoid hoe damage to root tops.[^rhs-turnip]

Keep the bed under observation through root swelling. Separate a woody root without obvious injury from leaves with holes or a root with tunnels. Record root size, crop age, weather, moisture history and visible damage. A symptom is a lead, not sufficient proof of one pest or cause.

For moisture stress, adjust irrigation against soil wetness and rainfall and compare subsequent roots; existing woody tissue is not claimed to recover. For unexplained holes, tunnels, wilting or distorted roots, retain photographs and seek local identification before choosing pest treatment. No pesticide or clubroot cure is prescribed here.

Check the [harvest cues](harvest-turnip.md) rather than waiting for a universal maturity date. Retain unsuccessful outcomes and changes for the next sowing; no field report is implied.

[Crop hub](../crops/turnip.md) · [Sources](../sources/turnip-research.md).


[^umn-turnip]: [Marissa Schuh and Jill MacKenzie — Growing turnips and rutabagas in home gardens (reviewed 2024)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-turnips-and-rutabagas).
[^rhs-turnip]: [RHS Advice Team — How to Grow Turnips (undated)](https://www.rhs.org.uk/vegetables/turnips/grow-your-own).

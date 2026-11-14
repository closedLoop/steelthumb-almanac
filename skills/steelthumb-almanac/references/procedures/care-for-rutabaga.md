---
type: Procedure
title: Care for rutabaga and investigate root quality
description: Fertility, soil moisture and a conservative diagnostic workflow.
status: draft
sources:
- id: umn-turnip-rutabaga
  title: Marissa Schuh and Jill MacKenzie — Growing turnips and rutabagas in home gardens (reviewed 2024)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-turnips-and-rutabagas
- id: iowa-turnip-rutabaga
  title: Aaron Steil and Richard Jauron — Growing Turnips and Rutabagas in the Home Garden (reviewed July
    2024)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-turnips-and-rutabagas-home-garden
- id: rhs-swede
  title: RHS Advice Team — How to Grow Swedes (undated)
  resource: https://www.rhs.org.uk/vegetables/swede/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil-test
    kind: recommendation
    statement: Use a soil test to determine phosphorus and potassium inputs.
    applicability:
      conditions: Minnesota soil-grown rutabagas; explicitly transferred into the Iowa establishment route.
    evidence:
    - source_id: umn-turnip-rutabaga
      relation: supports
      locator: Soil testing and fertilizer
  - id: side-dress
    kind: recommendation
    statement: Minnesota side-dresses rutabagas one month after planting with ½ cup of 46-0-0 per 100
      feet of row.
    applicability:
      conditions: Minnesota soil-grown rutabagas; explicitly transferred into the Iowa establishment route.
    evidence:
    - source_id: umn-turnip-rutabaga
      relation: supports
      locator: Soil testing and fertilizer
    quantity:
      property: fertilizer_product_volume
      unit: cup/100ft-row
      value: 0.5
      basis: 46-0-0 product example one month after planting; volume is product, not elemental nitrogen.
  - id: water
    kind: recommendation
    statement: Iowa supplies 1–1½ inches of water weekly from rain plus irrigation.
    applicability:
      conditions: Iowa soil-grown rutabaga home-garden guidance; calendar not transferable to all climates.
    evidence:
    - source_id: iowa-turnip-rutabaga
      relation: supports
      locator: Care
    quantity:
      property: weekly_water_depth
      unit: in/week
      min: 1
      max: 1.5
      basis: Combined rainfall/irrigation guidance; adjust to soil moisture and weather.
  - id: weeds
    kind: recommendation
    statement: Cultivate shallowly and avoid damaging the near-surface roots.
    applicability:
      conditions: Minnesota soil-grown rutabagas; explicitly transferred into the Iowa establishment route.
    evidence:
    - source_id: umn-turnip-rutabaga
      relation: supports
      locator: Controlling weeds
  - id: dryness
    kind: descriptive
    statement: RHS links drying soil with bitter or split swede roots.
    applicability:
      conditions: RHS UK swede guidance; not turnip or a worldwide production recommendation.
    evidence:
    - source_id: rhs-swede
      relation: supports
      locator: Problem Solving
  relations:
  - predicate: applies_to
    target: /crops/rutabaga.md
---

# Care for rutabaga and investigate root quality

Follow [sowing](sow-rutabaga.md). This route uses an Iowa water example, a Minnesota fertilizer example and UK root-quality guidance as disclosed transfers. Keep a rain record and inspect soil wetness; numeric weekly water is not a command to irrigate already saturated ground.

<a id="soil-test"></a>
Use a soil test to determine phosphorus and potassium inputs.[^umn-turnip-rutabaga]

<a id="side-dress"></a>
Minnesota side-dresses rutabagas one month after planting with ½ cup of 46-0-0 per 100 feet of row.[^umn-turnip-rutabaga]

<a id="water"></a>
Iowa supplies 1–1½ inches of water weekly from rain plus irrigation.[^iowa-turnip-rutabaga]

<a id="weeds"></a>
Cultivate shallowly and avoid damaging the near-surface roots.[^umn-turnip-rutabaga]

<a id="dryness"></a>
RHS links drying soil with bitter or split swede roots.[^rhs-swede]

For the side-dress example, confirm the exact product analysis and label. Do not substitute the same volume of another fertilizer. If that product is unavailable or the soil report calls for a different program, use a locally specified alternative; this document supplies no density-based conversion. The example is not a fertilizer optimization trial.

Investigate a bitter or split root by recording root size, crop age, rainfall and dry-to-wet transitions. Separate a quality change without visible injury from holes, tunnels, unusual swellings or general wilting. Moisture history alone does not identify a pathogen or prove the cause. Adjust care for remaining plants when a moisture problem is observed; retain photographs and seek local diagnosis for unexplained injury. Do not describe damaged roots as repaired.

Compare the next harvest and preserve both improvements and failures. [Harvest](harvest-rutabaga.md) · [Crop hub](../crops/rutabaga.md) · [Sources](../sources/rutabaga-research.md).


[^umn-turnip-rutabaga]: [Marissa Schuh and Jill MacKenzie — Growing turnips and rutabagas in home gardens (reviewed 2024)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-turnips-and-rutabagas).
[^iowa-turnip-rutabaga]: [Aaron Steil and Richard Jauron — Growing Turnips and Rutabagas in the Home Garden (reviewed July 2024)](https://yardandgarden.extension.iastate.edu/how-to/growing-turnips-and-rutabagas-home-garden).
[^rhs-swede]: [RHS Advice Team — How to Grow Swedes (undated)](https://www.rhs.org.uk/vegetables/swede/grow-your-own).

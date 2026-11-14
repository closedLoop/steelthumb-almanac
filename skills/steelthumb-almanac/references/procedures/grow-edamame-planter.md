---
type: Procedure
title: Grow edamame in a planter
description: Takii container route with illustrated sowing and disclosed geometry limits.
status: draft
sources:
- id: takii-2021
  title: 'Takii — Planter gardening: Edamame, 13 May 2021'
  resource: https://www.takii.co.jp/info/news_210513.html
- id: takii-planter
  title: 'Takii — Beginner planter cultivation: Edamame, undated, including illustrated steps'
  resource: https://shop.takii.co.jp/simages/shop/selection/planter1403_03.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: container
    kind: descriptive
    statement: Takii’s 2021 article specifies a planter about 25 cm deep with a stated 65 cm horizontal
      dimension, labeled diameter in its text.
    applicability:
      conditions: Source wording retained; shape/usable internal dimensions need confirmation.
    evidence:
    - source_id: takii-2021
      relation: supports
      locator: 用意するもの, プランター
    quantity:
      property: planter_depth
      unit: cm
      value: 25
      basis: Approximate container depth, not sowing depth.
  - id: medium
    kind: recommendation
    statement: Use prepared vegetable potting medium containing basal nutrients.
    applicability:
      conditions: Supplier planter route; actual formulation remains a product input.
    evidence:
    - source_id: takii-2021
      relation: supports
      locator: 用意するもの, 培養土
  - id: stations
    kind: recommendation
    statement: The 2021 example uses three sowing stations with 3–4 seeds at each.
    applicability:
      conditions: Supplier planter example, not an optimal population trial.
    evidence:
    - source_id: takii-2021
      relation: supports
      locator: 栽培方法, タネまき
    quantity:
      property: sowing_stations
      unit: station
      value: 3
      basis: Stations per source planter.
  - id: spacing
    kind: recommendation
    statement: The illustrated Takii guide gives about 20 cm between stations and 2 cm of soil over the
      seeds.
    applicability:
      conditions: Separate Takii planter illustration, visually inspected.
    evidence:
    - source_id: takii-planter
      relation: supports
      locator: Step 1 illustration fig01.jpg
    quantity:
      property: station_spacing
      unit: cm
      value: 20
      basis: Approximate; 2 cm soil cover also retained.
  - id: thin
    kind: recommendation
    statement: In the 2021 planter route, retain two sturdy seedlings at each station and cut extras at
      the base.
    applicability:
      conditions: Actual source count; other Takii guide allows one or two.
    evidence:
    - source_id: takii-2021
      relation: supports
      locator: 栽培方法, 間引き
    quantity:
      property: retained_plants_per_station
      unit: plant
      value: 2
      basis: 2021 branch.
  relations:
  - predicate: applies_to
    target: /crops/edamame.md
---

# Grow edamame in a planter

Use a labeled compact edamame selection, drainage-capable container, vegetable medium, water and scissors. The [Beer Friend description](../cultivars/edamame-beer-friend.md) is one supplier option, not a guarantee. Confirm local outdoor light/season with the seed instructions.

<a id="container"></a>
Takii’s 2021 article specifies a planter about 25 cm deep with a stated 65 cm horizontal dimension, labeled diameter in its text.[^takii-2021]

<a id="medium"></a>
Use prepared vegetable potting medium containing basal nutrients.[^takii-2021]

<a id="stations"></a>
The 2021 example uses three sowing stations with 3–4 seeds at each.[^takii-2021]

<a id="spacing"></a>
The illustrated Takii guide gives about 20 cm between stations and 2 cm of soil over the seeds.[^takii-planter]

<a id="thin"></a>
In the 2021 planter route, retain two sturdy seedlings at each station and cut extras at the base.[^takii-2021]

The 2021 article calls the horizontal size a diameter, while planter illustrations show a rectangular arrangement. Do not silently reinterpret that number as verified internal length or infer volume. Confirm the container geometry before using its three-station example. Combining the illustrated spacing/depth with the later article is a disclosed editorial synthesis, not a single dated packet.

Fill with the selected medium while leaving room for watering and later soil support; sow and cover according to the selected settings. Water after sowing, then inspect moisture and emergence. Takii emphasizes preventing drying through growth and especially reproductive development.[^takii-2021] Check actual moisture and drainage before watering; no fixed daily volume is supplied. Thin as specified. The earlier illustrated guide brings soil to the cotyledons for support, but its final count differs; retain the chosen branch rather than combining counts.[^takii-planter]

Feeding depends on the medium's existing nutrient charge and actual labeled product. An unspecified compound-fertilizer mass is not converted into a nutrient dose. [Care](care-for-edamame.md) supplies investigation steps; [harvest](harvest-edamame.md) owns readiness and physical picking. Fabric bags, greenhouse transfer and water-based systems require additional evidence. [Crop](../crops/edamame.md).


[^takii-2021]: [Takii — Planter gardening: Edamame, 13 May 2021](https://www.takii.co.jp/info/news_210513.html).
[^takii-planter]: [Takii — Beginner planter cultivation: Edamame, undated, including illustrated steps](https://shop.takii.co.jp/simages/shop/selection/planter1403_03.html).

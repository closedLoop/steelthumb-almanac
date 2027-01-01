---
type: Procedure
title: Sow white dry beans in Ontario ground rows
description: Hand-sowing adaptation of the Ontario 53-cm row branch, with seed-quality
  and local-season prerequisites.
status: draft
sources:
- id: ontario-planting
  title: Field Crop News Team — Planting Dry Beans, 2 April 2025
  resource: https://fieldcropnews.com/2025/04/planting-dry-beans/
- id: ontario-site
  title: Field Crop News Team — Site Selection and Crop Rotation, 2 April 2025
  resource: https://fieldcropnews.com/2025/04/site-selection-and-crop-rotation/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: habit
    kind: recommendation
    statement: Select upright white-bean varieties for this narrow-row layout.
    applicability:
      conditions: Ontario narrow-row white dry-bean field layout; not climbing garden
        pole beans.
    evidence:
    - source_id: ontario-planting
      relation: supports
      locator: Row Width, narrow-row white bean variety selection
  - id: soil
    kind: recommendation
    statement: Choose loamy, uncompacted ground with good drainage.
    applicability:
      conditions: Ontario white dry common-bean planting; 53-cm field-row branch adapted
        to hand sowing. Confirm cultivar maturity and actual seed-lot quality.
    evidence:
    - source_id: ontario-site
      relation: supports
      locator: Soil Type and Structure
  - id: temperature
    kind: recommendation
    statement: The planting guide identifies 15°C or above as ideal for germination.
    applicability:
      conditions: Ontario white dry common-bean planting; 53-cm field-row branch adapted
        to hand sowing. Confirm cultivar maturity and actual seed-lot quality.
    evidence:
    - source_id: ontario-planting
      relation: supports
      locator: Planting Date
    quantity:
      property: lower end of stated ideal germination temperature
      value: 15
      unit: °C
      basis: germination conditions, not a universal frost-safe planting threshold
  - id: rows
    kind: recommendation
    statement: Use the table’s 53-cm row-spacing branch.
    applicability:
      conditions: Ontario white dry common-bean planting; 53-cm field-row branch adapted
        to hand sowing. Confirm cultivar maturity and actual seed-lot quality.
    evidence:
    - source_id: ontario-planting
      relation: supports
      locator: Table 2, 53-cm (21-in.) row column
    quantity:
      property: row spacing
      value: 53
      unit: cm
      basis: distance between row centres; white/black bean field table
  - id: count
    kind: recommendation
    statement: That branch lists 11.5–15 seeds per metre of row.
    applicability:
      conditions: Ontario white dry common-bean planting; 53-cm field-row branch adapted
        to hand sowing. Confirm cultivar maturity and actual seed-lot quality.
    evidence:
    - source_id: ontario-planting
      relation: supports
      locator: Table 2, 53-cm row column, seeds/m row
    quantity:
      property: seeding count per row length
      min: 11.5
      max: 15
      unit: seeds/m
      basis: not final plants per metre; adjust for actual seed quality
  - id: assumptions
    kind: descriptive
    statement: Table 2 assumes 90% germination and 90% emergence as separate factors.
    applicability:
      conditions: Ontario white dry common-bean planting; 53-cm field-row branch adapted
        to hand sowing. Confirm cultivar maturity and actual seed-lot quality.
    evidence:
    - source_id: ontario-planting
      relation: supports
      locator: Table 2, note above heading
    quantity:
      property: assumed germination and emergence percentages
      value: 90
      unit: '%'
      basis: each factor separately; not combined establishment percentage
  - id: depth
    kind: recommendation
    statement: The guide’s normal sowing depth is 4–6 cm.
    applicability:
      conditions: Ontario white dry common-bean planting; 53-cm field-row branch adapted
        to hand sowing. Confirm cultivar maturity and actual seed-lot quality.
    evidence:
    - source_id: ontario-planting
      relation: supports
      locator: Seeding Depth
    quantity:
      property: normal sowing depth
      min: 4
      max: 6
      unit: cm
      basis: soil-surface depth for dry edible bean sowing; must reach suitable moisture
  relations:
  - predicate: applies_to
    target: /crops/dry-common-bean.md
---

# Sow white dry beans in Ontario ground rows

For labeled white/navy [dry common-bean](../crops/dry-common-bean.md) seed in an Ontario soil bed. This is a hand-sowing adaptation of field guidance, not a container protocol. Have a measured bed, ruler, row markers, soil thermometer, water access and the actual seed-lot germination information. Resolve local soil-test fertility and weed management before sowing; neither fertilizer dose nor a universal irrigation volume is established here.

Confirm the cultivar, growth habit, harvest method and planting window with the seed supplier. Check the local frost outlook and expected dry-seed maturity before committing the bed. The [complete regional trial comparisons](../sources/dry-bean-ontario-planting-research.md) help frame that choice; an early pod-harvest date for snap beans is not a dry-seed date. A planned planting date alone does not establish fit soil.

<a id="habit"></a>
Select upright white-bean varieties for this narrow-row layout.[^ontario-planting]

## Prepare the site and layout

<a id="soil"></a>
Choose loamy, uncompacted ground with good drainage.[^ontario-site]

<a id="temperature"></a>
The planting guide identifies 15°C or above as ideal for germination.[^ontario-planting]

Editorial check: measure in the proposed seed zone and record soil moisture and the weather outlook. Proceed only when the local planting window, moisture and soil condition fit the crop. Do not equate a warm afternoon reading with a settled seasonal window.

<a id="rows"></a>
Use the table’s 53-cm row-spacing branch.[^ontario-planting]

<a id="count"></a>
That branch lists 11.5–15 seeds per metre of row.[^ontario-planting]

<a id="assumptions"></a>
Table 2 assumes 90% germination and 90% emergence as separate factors.[^ontario-planting]

Mark row centres and measure the total row length. Choose the count with the supplier using the actual lot and field risk; the source's assumptions are not a measured result for purchased seed. Fractional seeds per metre describe a rate across a row, not a demand to divide a seed. Count whole seeds across the measured length and distribute them evenly. Do not turn the field layout into a pots-per-area or mature-root-volume rule.

## Place seed and follow establishment

<a id="depth"></a>
The guide’s normal sowing depth is 4–6 cm.[^ontario-planting]

Check the intended depth in the actual bed before making the row. This branch requires suitable seed-zone moisture within the stated normal depth; if only deeper soil is moist, resolve a local sowing/moisture plan rather than silently making a deeper planting. Editorial hand technique: form the measured row, place the selected count without crushing seed, cover to the measured depth and label the cultivar, lot and date. Confirm depth in a small section before completing the bed.

Track rain and root-zone moisture under the agreed local watering plan. Record emergence across marked row lengths without interpreting every delay as seed failure. Use the [Ontario emergence inspection task](check-dry-bean-emergence-ontario.md) if patches stall or seedlings are damaged; it covers seed handling, crust and root comparisons. Record the resulting stand and any intervention separately from the planned rate.

The task ends with a documented sowing and an establishment follow-up route. For nutrient concerns, use the [tissue/soil sampling task](sample-dry-bean-tissue-ontario.md). Fertilizer dosing, irrigation through pod fill, local hand harvest and drying still need a complete Ontario protocol. The [existing harvest task](harvest-and-shell-dry-common-bean.md) remains separately sourced, and [food preparation](../guides/dry-common-bean-food-preparation.md) is a distinct endpoint.

[^ontario-planting]: [Field Crop News Team, Planting Dry Beans (2025), Table 2 and planting sections](https://fieldcropnews.com/2025/04/planting-dry-beans/).
[^ontario-site]: [Field Crop News Team, Site Selection and Crop Rotation (2025)](https://fieldcropnews.com/2025/04/site-selection-and-crop-rotation/).

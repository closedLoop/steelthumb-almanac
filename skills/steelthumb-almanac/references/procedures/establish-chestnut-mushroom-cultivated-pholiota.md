---
type: Procedure
title: Set up a prepared chestnut mushroom block
status: draft
sources:
- id: ff-block
  title: Field & Forest Products — How to Grow Chestnut Mushrooms from Ready-to-fruit Blocks; undated
  resource: https://fieldforest.net/how-to-grow-chestnut-mushrooms-from-ready-to-fruit-blocks/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/chestnut-mushroom-cultivated-pholiota.md
  claims:
  - id: ff-air
    kind: recommendation
    statement: Use 55–65°F air.
    applicability:
      conditions: Field & Forest ready-to-fruit cultivated chestnut blocks in a controlled growing space;
        retain supplier species/strain and lot. Not raw-substrate manufacture, another supplier’s block
        or a wild collection.
    evidence:
    - source_id: ff-block
      relation: supports
      locator: At a glance; introductory growing-room paragraph
    quantity:
      property: fruiting_air_temperature
      unit: degF
      basis: Room air.
      min: 55
      max: 65
  - id: ff-rh
    kind: recommendation
    statement: Maintain 70–85% RH.
    applicability:
      conditions: Field & Forest ready-to-fruit cultivated chestnut blocks in a controlled growing space;
        retain supplier species/strain and lot. Not raw-substrate manufacture, another supplier’s block
        or a wild collection.
    evidence:
    - source_id: ff-block
      relation: supports
      locator: Step 1
    quantity:
      property: fruiting_relative_humidity
      unit: '%'
      basis: Growing space.
      min: 70
      max: 85
  - id: ff-light
    kind: recommendation
    statement: Provide indirect light for at least 8–12 hours daily.
    applicability:
      conditions: Field & Forest ready-to-fruit cultivated chestnut blocks in a controlled growing space;
        retain supplier species/strain and lot. Not raw-substrate manufacture, another supplier’s block
        or a wild collection.
    evidence:
    - source_id: ff-block
      relation: supports
      locator: Step 1
    quantity:
      property: daily_light_duration
      unit: h/day
      basis: Source minimum band, not a tested optimum.
      min: 8
      max: 12
  - id: ff-open
    kind: recommendation
    statement: Slit the front diagonally; fold excess plastic, expel trapped air and orient the cut upward.
    applicability:
      conditions: Field & Forest ready-to-fruit cultivated chestnut blocks in a controlled growing space;
        retain supplier species/strain and lot. Not raw-substrate manufacture, another supplier’s block
        or a wild collection.
    evidence:
    - source_id: ff-block
      relation: supports
      locator: Step 2; Figure 1
  - id: ff-mist
    kind: recommendation
    statement: Mist blocks when humidity is below the recommended range.
    applicability:
      conditions: Field & Forest ready-to-fruit cultivated chestnut blocks in a controlled growing space;
        retain supplier species/strain and lot. Not raw-substrate manufacture, another supplier’s block
        or a wild collection.
    evidence:
    - source_id: ff-block
      relation: supports
      locator: Step 3
  - id: ff-trapped
    kind: recommendation
    statement: Free trapped pins by opening the plastic above them.
    applicability:
      conditions: Field & Forest ready-to-fruit cultivated chestnut blocks in a controlled growing space;
        retain supplier species/strain and lot. Not raw-substrate manufacture, another supplier’s block
        or a wild collection.
    evidence:
    - source_id: ff-block
      relation: supports
      locator: Step 3; Figures 3–4
description: Field & Forest ready-to-fruit setup with source-specific controls and observed follow-up.
---

# Set up a prepared chestnut mushroom block

Use a Field & Forest ready-to-fruit [cultivated chestnut](../crops/chestnut-mushroom-cultivated-pholiota.md) block and its matching instructions. Have a clean shelf, sharp knife, thermometer, hygrometer, misting equipment, controllable lighting and ventilation. Confirm that the actual room can maintain the required conditions before opening the bag. A culture syringe, grain spawn or uncolonized substrate cannot enter at this step.

## Prepare the growing space

<a id="ff-air"></a>
Use 55–65°F air.[^ff-block]

<a id="ff-rh"></a>
Maintain 70–85% RH.[^ff-block]

<a id="ff-light"></a>
Provide indirect light for at least 8–12 hours daily.[^ff-block]

Record conditions near the block rather than relying only on a distant room thermostat. Keep equipment and surfaces clean, allow room-air renewal, and keep water away from electrical connections. These are implementation checks; no measured air-exchange rate, CO₂ target, lamp intensity or mist volume is supplied for this route. Obtain equipment-specific ventilation instructions if the space cannot be commissioned with those limits.

## Open and observe

<a id="ff-open"></a>
Slit the front diagonally; fold excess plastic, expel trapped air and orient the cut upward.[^ff-block]

Support the block securely and keep your hand out of the blade path. Retain the label in your records if the opening crosses it.

<a id="ff-mist"></a>
Mist blocks when humidity is below the recommended range.[^ff-block]

<a id="ff-trapped"></a>
Free trapped pins by opening the plastic above them.[^ff-block]

Inspect developing clusters without repeatedly handling them. Record opening date, actual conditions and growth. There is no additional refrigerator-induction step in this selected block procedure; omission from these instructions is not proof that cooling can never help another strain.

## Investigate before changing the recipe

<a id="checks"></a>
If pins fail to develop, first check that the block was actually supplied ready to fruit, that the bag opening is accessible and that measured room conditions match the instructions. For dry-looking growth, compare humidity and airflow records; for persistent wetness or suspected mold, separate the suspect block and ask the supplier for diagnosis and handling instructions before continuing. Do not use color alone to certify a block or harvest as sound.

Record the distinguishing observation and any change, then compare subsequent growth. Avoid opening a suspected contaminated bag merely to smell it. A numerical humidity reading is not a diagnosis or a food-safety test. Proceed to [harvest and continuation](harvest-chestnut-mushroom-cultivated-pholiota.md) when the physical cue is reached.

<a id="establish-pholiota-substrate"></a>
<a id="establish-pholiota-colonization-maturation"></a>
<a id="establish-pholiota-logs"></a>

For raw substrate and outdoor logs, use the [production planning comparison](../guides/chestnut-mushroom-route-comparison.md#production) to identify the missing inputs. This prepared-block task does not manufacture or colonize substrate.


[^ff-block]: [Field & Forest Products — How to Grow Chestnut Mushrooms from Ready-to-fruit Blocks; undated](https://fieldforest.net/how-to-grow-chestnut-mushrooms-from-ready-to-fruit-blocks/).

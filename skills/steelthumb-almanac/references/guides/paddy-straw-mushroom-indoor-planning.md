---
type: Guide
title: Plan an indoor paddy straw mushroom crop
description: Stage-specific reference conditions and unresolved controls for a warm-room crop.
status: draft
sources:
- id: nrcm-paddy2007
  title: O. P. Ahlawat and R. P. Tewari — Cultivation Technology of Paddy Straw Mushroom, NRCM (ICAR),
    2007
  resource: https://dmrsolan.res.in/Bull_PSM.pdf
- id: dmr-paddy-faq
  title: ICAR Directorate of Mushroom Research — FAQs on Paddy straw mushroom cultivation; date unspecified
  resource: https://dmrsolan.res.in/FAQ_Paddy_Straw_Mushroom.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spawn-run
    kind: recommendation
    statement: The bulletin’s indoor method specifies room temperature of 32–34 °C during spawn running.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: nrcm-paddy2007
      relation: supports
      locator: Printed p. 23, indoor method, paragraph continuing Spawning
    quantity:
      property: spawn_run_room_temperature
      unit: degC
      min: 32
      max: 34
      basis: Indoor compost method; not bed-core temperature or a general survival range.
  - id: fruiting
    kind: recommendation
    statement: For indoor fruiting, the bulletin gives 30 °C, 80% relative humidity, fluorescent light
      and intermittent fresh air.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: nrcm-paddy2007
      relation: supports
      locator: Printed p. 23, Fructification and Crop Management
    quantity:
      property: fruiting_room_temperature
      unit: degC
      value: 30
      basis: Indoor method reference; RH/light/air conditions retained in statement.
  - id: water
    kind: recommendation
    statement: The indoor method warns that watering compost can cool it and suffocate tiny primordia.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: nrcm-paddy2007
      relation: supports
      locator: Printed p. 23, Fructification and Crop Management
  - id: competitors
    kind: descriptive
    statement: The FAQ associates competitor problems with inadequate substrate pasteurization, excessive
      nitrogen additions or excessive watering.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: dmr-paddy-faq
      relation: supports
      locator: PDF p. 2, question 8
---

# Plan an indoor paddy straw mushroom crop

Use this guide to scope an indoor [paddy straw mushroom](../crops/paddy-straw-mushroom.md) installation. The [prepared-compost treatment and inoculation task](../procedures/treat-paddy-straw-mushroom-compost.md) now records the same indoor method; initial compost preparation and process controls remain prerequisites.

<a id="spawn-run"></a>
The bulletin’s indoor method specifies room temperature of 32–34 °C during spawn running.[^nrcm-paddy2007]

<a id="fruiting"></a>
For indoor fruiting, the bulletin gives 30 °C, 80% relative humidity, fluorescent light and intermittent fresh air.[^nrcm-paddy2007]

The source uses a composted-substrate indoor method. Do not attach these settings to an arbitrary untreated straw bed and call it the same method. Light intensity/photoperiod, measured air exchange, room loading and the temperature measurement position need specification. Humidity is room-air RH, not substrate water content.

## Water and poor development

<a id="water"></a>
The indoor method warns that watering compost can cool it and suffocate tiny primordia.[^nrcm-paddy2007]

<a id="competitors"></a>
The FAQ associates competitor problems with inadequate substrate pasteurization, excessive nitrogen additions or excessive watering.[^dmr-paddy-faq]

Editorial investigation: distinguish slow colonization, stalled pinheads and visible competing growth before changing conditions. Review treatment records, actual substrate and room temperatures, water additions, nutrient supplementation and ventilation. These signs alone do not identify a contaminant or establish that a crop is edible. Obtain qualified diagnosis and a crop-specific contamination response before reuse or corrective chemical treatment; no pesticide recipe is supplied.

The FAQ's broad climate paragraph also gives a lower RH range and a separate ideal RH range. Those contexts are not resolved here and are not averaged into a new target. Traditional bundle, circular and composted indoor methods in the bulletin use different preparation and management; keep method identity with measurements.

## What must be resolved to start

Obtain one complete, current spawn/substrate treatment method with quantities, treatment endpoints, cooling and inoculation controls. Specify cleaning, water quality, crop inspection and contaminated-material handling. Then define room controls and local energy/season constraints. The [harvest task](../procedures/harvest-paddy-straw-mushroom.md) supplies a picking endpoint, not missing cultivation steps. No local crop trial or yield is reported. [Source notes](../sources/paddy-straw-mushroom-research.md).


[^nrcm-paddy2007]: [O. P. Ahlawat and R. P. Tewari — Cultivation Technology of Paddy Straw Mushroom, NRCM (ICAR), 2007](https://dmrsolan.res.in/Bull_PSM.pdf).
[^dmr-paddy-faq]: [ICAR Directorate of Mushroom Research — FAQs on Paddy straw mushroom cultivation; date unspecified](https://dmrsolan.res.in/FAQ_Paddy_Straw_Mushroom.pdf).

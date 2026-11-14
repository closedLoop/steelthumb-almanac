---
type: Procedure
title: 'Plant and earth up ulluco: INIA Andean route'
description: Conservation-field physical operations with nutrition and full layout unresolved.
status: draft
sources:
- id: inia-ulluco2023
  title: Guisela Enciso-Pillco and Luis A. Tumpay-Sucno — Manual de manejo agronómico del olluco para
    conservación ex situ, INIA, November 2023
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/9da01c75-e75b-4820-8ac9-256b98ac560f/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: orientation
    kind: recommendation
    statement: Place planting tubers at the furrow bottom with sprouts upward.
    applicability:
      conditions: INIA 2023 ex situ conservation guidance, EEA Andenes, Cusco, Peru; not a universal cultivar
        or protected-system prescription.
    evidence:
    - source_id: inia-ulluco2023
      relation: supports
      locator: Printed p. 28, Siembra y primera fertilización
  - id: group
    kind: recommendation
    statement: The illustrated planting places four tubers per station.
    applicability:
      conditions: INIA 2023 ex situ conservation guidance, EEA Andenes, Cusco, Peru; not a universal cultivar
        or protected-system prescription.
    evidence:
    - source_id: inia-ulluco2023
      relation: supports
      locator: Printed p. 29, Figure 8 caption, D
    quantity:
      property: tubers_per_station
      unit: tuber
      value: 4
      basis: Illustrated grouped planting; station spacing not supplied here.
  - id: cover
    kind: recommendation
    statement: Cover the tubers with 15–20 cm of soil.
    applicability:
      conditions: INIA 2023 ex situ conservation guidance, EEA Andenes, Cusco, Peru; not a universal cultivar
        or protected-system prescription.
    evidence:
    - source_id: inia-ulluco2023
      relation: supports
      locator: Printed p. 28, final paragraph
    quantity:
      property: soil_cover
      unit: cm
      min: 15
      max: 20
      basis: Soil layer above tubers, not furrow depth.
  - id: earth
    kind: recommendation
    statement: Earth up around plants at 60–70 days after planting, when they are 20–25 cm tall.
    applicability:
      conditions: INIA 2023 ex situ conservation guidance, EEA Andenes, Cusco, Peru; not a universal cultivar
        or protected-system prescription.
    evidence:
    - source_id: inia-ulluco2023
      relation: supports
      locator: Printed p. 31, Aporques
    quantity:
      property: first_earthing_time
      unit: day
      min: 60
      max: 70
      basis: After planting; source additionally requires 20–25 cm plant height.
  - id: second
    kind: recommendation
    statement: Repeat earthing up 20–25 days after the first operation.
    applicability:
      conditions: INIA 2023 ex situ conservation guidance, EEA Andenes, Cusco, Peru; not a universal cultivar
        or protected-system prescription.
    evidence:
    - source_id: inia-ulluco2023
      relation: supports
      locator: Printed p. 31, Aporques
    quantity:
      property: second_earthing_interval
      unit: day
      min: 20
      max: 25
      basis: Elapsed since first earthing, not since planting.
  - id: rain
    kind: recommendation
    statement: Sufficient rainfall may remove the need for irrigation.
    applicability:
      conditions: INIA 2023 ex situ conservation guidance, EEA Andenes, Cusco, Peru; not a universal cultivar
        or protected-system prescription.
    evidence:
    - source_id: inia-ulluco2023
      relation: supports
      locator: Printed p. 31, Riego
  relations:
  - predicate: applies_to
    target: /crops/ulluco.md
---

# Plant and earth up ulluco: INIA Andean route

Use identified [ulluco](../crops/ulluco.md) planting stock in an appropriate local field program. Resolve stock health and local plant-health advice first, including the crop hub’s UK qualification. Obtain a site-specific season, prepared drained bed, irrigation plan and corrected soil/nutrient program before applying these physical operations.

<a id="orientation"></a>
Place planting tubers at the furrow bottom with sprouts upward.[^inia-ulluco2023]

<a id="group"></a>
The illustrated planting places four tubers per station.[^inia-ulluco2023]

<a id="cover"></a>
Cover the tubers with 15–20 cm of soil.[^inia-ulluco2023]

<a id="earth"></a>
Earth up around plants at 60–70 days after planting, when they are 20–25 cm tall.[^inia-ulluco2023]

<a id="second"></a>
Repeat earthing up 20–25 days after the first operation.[^inia-ulluco2023]

<a id="rain"></a>
Sufficient rainfall may remove the need for irrigation.[^inia-ulluco2023]

## Inputs still needed

This is a partial establishment task. Obtain the within-row station spacing, tuber-size specification and local planting season from INIA or the stock supplier; do not substitute the maritime individual-plant spacing into the grouped layout. Do not infer plant density from tuber count alone. The specified cover is explicitly above tubers and remains separate from the maritime depth description.

The printed fertilizer units require correction before use. No conversion or guessed replacement rate is authorized by this page. The manual also gives differing irrigation intervals in separate sections; the rain-dependent principle above does not supply a fixed watering schedule. Use local soil-moisture and weather assessment with regional advice.

## Monitor and follow up

Editorial checks: record emergence, plant height, moisture, earthing dates and any accidental tuber/stolon exposure. Distinguish plants that have not emerged from emerged plants that subsequently wilt; inspect moisture and stock condition before repeating irrigation or adding fertilizer. Refer unexplained decline to local crop diagnostics. Record the later response.

At the appropriate stage, use the [regional harvest and sorting task](harvest-ulluco-andes.md). [Source notes](../sources/ulluco-research.md) retain the incomplete nutrient evidence. Container, greenhouse and soilless transfer remain unassessed.


[^inia-ulluco2023]: [Guisela Enciso-Pillco and Luis A. Tumpay-Sucno — Manual de manejo agronómico del olluco para conservación ex situ, INIA, November 2023](https://repositorio.inia.gob.pe/server/api/core/bitstreams/9da01c75-e75b-4820-8ac9-256b98ac560f/content).

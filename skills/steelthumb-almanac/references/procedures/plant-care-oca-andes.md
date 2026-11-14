---
type: Procedure
title: Plant and care for oca in the INIA conservation-field route
description: Grouped-tuber planting and physical crop care from the Andean conservation manual.
status: draft
sources:
- id: inia-oca2023
  title: Mary Zuniga-Bernal and Luis A. Tumpay-Sucno — Guía de manejo agronómico de oca para conservación
    ex situ, INIA, November 2023
  resource: https://repositorio.inia.gob.pe/bitstreams/47ed8e78-c3b0-405f-911f-56e47d6047ac/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drain
    kind: recommendation
    statement: Choose drained ground and address water accumulation under heavy rainfall.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed pages 17 and 21, Elección del terreno and Construcción de drenajes
  - id: groups
    kind: recommendation
    statement: Place three seed tubers together at each planting station in the furrow.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 21, Siembra y primera fertilización
    quantity:
      property: tubers_per_station
      unit: tuber
      value: 3
      basis: Tubers per golpe, not one plant per station.
  - id: rows
    kind: recommendation
    statement: Space furrows 0.95 m apart.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 21, Siembra y primera fertilización
    quantity:
      property: furrow_spacing
      unit: m
      value: 0.95
      basis: Grouped-tuber conservation-field layout.
  - id: stations
    kind: recommendation
    statement: Space planting stations 0.35 m apart within the furrow.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 21, Siembra y primera fertilización
    quantity:
      property: planting_station_spacing
      unit: m
      value: 0.35
      basis: Distance between grouped planting positions.
  - id: cover
    kind: recommendation
    statement: Cover tubers with approximately 15–20 cm of soil; deeper cover can reduce emergence.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 23, Tapado
    quantity:
      property: soil_cover_depth
      unit: cm
      min: 15
      max: 20
      basis: Thickness of soil above the tubers; not furrow-bottom depth.
  - id: earth
    kind: recommendation
    statement: Earth up when plants reach 15–20 cm tall.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 25, Aporques y segunda fertilización
    quantity:
      property: first_earthing_plant_height
      unit: cm
      min: 15
      max: 20
      basis: First earthing-up stage; local development rather than a universal date.
  - id: repeat
    kind: recommendation
    statement: Repeat earthing up 25–35 days after the first operation.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 25, Aporques y segunda fertilización
    quantity:
      property: second_earthing_interval
      unit: day
      min: 25
      max: 35
      basis: Days after first earthing up.
  - id: weed
    kind: recommendation
    statement: Later weeding should avoid tools that break the earthing-up mound and damage stolons.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 25, Deshierbo
  - id: rain
    kind: recommendation
    statement: Rainfall may reduce or remove the need for supplementary irrigation.
    applicability:
      conditions: INIA 2023 ex situ oca conservation field practice, informed by Andenes, Cusco; not the
        maritime route or a cultivar-specific optimum.
    evidence:
    - source_id: inia-oca2023
      relation: supports
      locator: Printed page 27, Riegos
  relations:
  - predicate: applies_to
    target: /crops/oca.md
---

# Plant and care for oca in the INIA conservation-field route

Use labeled [oca](../crops/oca.md) planting tubers and a locally suitable prepared field. Retain accession/cultivar and stock-health records. Resolve the local planting season, nutrient program and water supply before planting; this task does not choose them for an unspecified site. Have digging/earthing tools, labels and measuring equipment ready.

The manual's fertilizer passages contain unresolved rate and population-basis issues recorded in the [source notes](../sources/oca-research.md). Obtain a locally checked soil/nutrient plan instead of combining those quantities. This procedure supplies the physical planting and care tasks, not a complete reproduction of the manual's input program.

## Establish the field

<a id="drain"></a>
Choose drained ground and address water accumulation under heavy rainfall.[^inia-oca2023]

<a id="groups"></a>
Place three seed tubers together at each planting station in the furrow.[^inia-oca2023]

<a id="rows"></a>
Space furrows 0.95 m apart.[^inia-oca2023]

<a id="stations"></a>
Space planting stations 0.35 m apart within the furrow.[^inia-oca2023]

<a id="cover"></a>
Cover tubers with approximately 15–20 cm of soil; deeper cover can reduce emergence.[^inia-oca2023]

Editorial sequence: prepare workable soil, mark the furrows and stations, place the labeled groups, and apply the stated soil coverage. Preserve accession separation. The source allows sprouted or unsprouted tubers; record their actual state rather than expecting simultaneous emergence. Do not combine this cover depth with the [maritime layout](plant-care-oca-maritime.md) as if they were interchangeable prescriptions.

## Care through development

<a id="earth"></a>
Earth up when plants reach 15–20 cm tall.[^inia-oca2023]

<a id="repeat"></a>
Repeat earthing up 25–35 days after the first operation.[^inia-oca2023]

<a id="weed"></a>
Later weeding should avoid tools that break the earthing-up mound and damage stolons.[^inia-oca2023]

<a id="rain"></a>
Rainfall may reduce or remove the need for supplementary irrigation.[^inia-oca2023]

Editorial monitoring: check emergence, soil moisture and drainage together. If emergence is poor, compare actual cover depth and sprouting state before assuming disease. Inspect a representative station for decay or physical obstruction and seek local diagnosis when the cause remains unclear. If water pools, resolve drainage before applying more water. Record response after any change.

At earthing up, move loose soil around the plant bases without injuring stems or exposed stolons. Retain the original station labels. The manual's fixed irrigation intervals are not adopted as a universal timer; irrigation volume and timing require local rainfall, soil and crop assessment. This page supplies no pesticide treatment or nutrient dose.

Continue to the [Andean harvest route](harvest-oca-andes.md), which includes the weevil-related reason not to wait for fully dry stems. The [INIA 407 cultivar leaflet](../cultivars/oca-inia407-keny-rojo.md) has a different historical layout; applying this conservation method to that cultivar remains an adaptation requiring local review. Containers and soilless culture are not established by these field settings.


[^inia-oca2023]: [Mary Zuniga-Bernal and Luis A. Tumpay-Sucno — Guía de manejo agronómico de oca para conservación ex situ, INIA, November 2023](https://repositorio.inia.gob.pe/bitstreams/47ed8e78-c3b0-405f-911f-56e47d6047ac/download).
